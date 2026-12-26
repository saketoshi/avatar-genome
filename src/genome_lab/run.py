"""Pilot runner. A model is any callable model(prompt, tag) -> (text, input_tokens, output_tokens).

tag identifies the trial for the mock model. An API adapter must ignore it, so that the arm never
reaches the model. This package contains no API adapter.
"""
import hashlib
import json
import random
import re
from pathlib import Path

from . import transition
from .arms import appraise_prompt, build, pad
from .history import histories

MATCHED = ("T1", "S1", "G1")
STOP_AT = 80  # percent of the approved budget


class BudgetReached(RuntimeError):
    pass


class Journal:
    """Append-only JSONL. Calls already recorded are never made again, which gives both resume and replay."""

    def __init__(self, path, model_id, budget_usd=0, price=(0, 0), replay=False):
        self.path, self.model_id, self.replay = Path(path), model_id, replay
        self.limit = round(budget_usd * 10**12) * STOP_AT // 100
        self.price = [round(p * 10**6) for p in price]  # USD per million tokens, held as 1e-12 USD per token
        self.rows, self.spent, self.largest = {}, 0, 0
        if self.path.exists():
            data = self.path.read_bytes()
            whole = data[:data.rfind(b"\n") + 1]
            if len(whole) != len(data) and not replay:  # a crash cut the last line short
                with self.path.open("r+b") as f:
                    f.truncate(len(whole))
            for line in whole.decode().splitlines():
                self._add(json.loads(line))
        elif replay:
            raise FileNotFoundError(path)

    def _add(self, row):
        if row["model"] != self.model_id:
            raise ValueError(f"journal was made with {row['model']}, not {self.model_id}")
        self.rows[row["tag"]] = row
        cost = row["input_tokens"] * self.price[0] + row["output_tokens"] * self.price[1]
        self.spent += cost
        self.largest = max(self.largest, cost)

    def call(self, model, prompt, tag, **extra):
        digest = hashlib.sha256(prompt.encode()).hexdigest()
        row = self.rows.get(tag)
        if row:
            if row["prompt_sha256"] != digest:
                raise ValueError(f"prompt for {tag} differs from the journal")
            return row["output"]
        if self.replay:
            raise KeyError(f"{tag} is not in the journal")
        if self.price != [0, 0] and self.spent + self.largest > self.limit:
            raise BudgetReached(f"stopped at {self.spent / 10**12:.4f} USD")
        text, used_in, used_out = model(prompt, tag)
        row = {"tag": tag, "model": self.model_id, "prompt_sha256": digest, "prompt": prompt, "output": text,
               "input_tokens": used_in, "output_tokens": used_out, **extra}
        with self.path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
        self._add(row)
        return text


def parse_json(text):
    found = re.search(r"\{.*\}", text, re.S)
    try:
        value = json.loads(found.group()) if found else None
    except json.JSONDecodeError:
        return None
    return value if isinstance(value, dict) else None


def parse_choice(text, n):
    mark = (parse_json(text) or {}).get("choice")
    return "ABCDE".index(mark) if isinstance(mark, str) and len(mark) == 1 and mark in "ABCDE"[:n] else None


def parse_appraisal(text):
    value = parse_json(text)
    if value is None or not isinstance(value.get("needs"), dict):
        return None
    numbers = [value.get("valence"), *value["needs"].values()]
    return value if all(type(x) is int for x in numbers) else None


def ask(journal, model, prompt, tag, parse, **extra):
    """One retry for a malformed answer, then None."""
    for attempt in (1, 2):
        value = parse(journal.call(model, prompt, f"{tag}#{attempt}", **extra))
        if value is not None:
            return value
    return None


def live_through(journal, model, persona, events, tag):
    """A malformed appraisal counts as no reaction; the raw answers stay in the journal."""
    state = transition.initial()
    for i, event in enumerate(events):
        got = ask(journal, model, appraise_prompt(persona, event), f"observe/{tag}/{i}", parse_appraisal)
        state = transition.observe(state, event, got or {"valence": 0, "needs": {}})
    return state


def prompts_for(scene, order, persona, events, own, other, count=len):
    """All persona arms of one trial. T1, S1 and G1 are padded to the longest of the three."""
    kinds = [o["kind"] for o in scene["options"]]
    out = {"B1": build("B1", scene, order, persona),
           "T1": build("T1", scene, order, persona, events),
           "S1": build("S1", scene, order, persona, events, transition.summary(other, kinds)),
           "G1": build("G1", scene, order, persona, events, transition.summary(own, kinds))}
    target = max(count(out[a]) for a in MATCHED)
    return out | {a: pad(out[a], target, count) for a in MATCHED}


def shuffled(scene, *key):
    """Same option order for every arm and both members of a pair, so order cancels out of the differences."""
    order = list(range(len(scene["options"])))
    random.Random("/".join(map(str, key))).shuffle(order)
    return order


def run(journal, model, scenes, personas, texts, reps=5, seed=0, count=len):
    """Return one result row per decision."""
    results = []

    def decide(prompt, arm, scene, order, rep, persona=None):
        who = persona["id"] if persona else "-"
        at = ask(journal, model, prompt, f"choose/{arm}/{who}/{scene['id']}/{rep}",
                 lambda t: parse_choice(t, len(order)), order=order)
        results.append({"arm": arm, "scene": scene["id"], "trait": scene["trait"], "rep": rep,
                        "pair": persona and persona["pair_id"], "level": persona and persona["level"],
                        "position": at, "choice": None if at is None else scene["options"][order[at]]["option_id"]})

    for rep in range(reps):
        for scene in scenes:
            order = shuffled(scene, seed, "B0", scene["id"], rep)
            decide(build("B0", scene, order), "B0", scene, order, rep)
        for persona in personas:
            h1, h3 = histories(persona["pair_id"], texts, seed)
            own = live_through(journal, model, persona, h1, f"{persona['id']}/h1/{rep}")
            other = live_through(journal, model, persona, h3, f"{persona['id']}/h3/{rep}")
            for scene in scenes:
                if scene["trait"] != persona["trait"]:
                    continue
                order = shuffled(scene, seed, persona["pair_id"], scene["id"], rep)
                for arm, prompt in prompts_for(scene, order, persona, h1, own, other, count).items():
                    decide(prompt, arm, scene, order, rep, persona)
    return results

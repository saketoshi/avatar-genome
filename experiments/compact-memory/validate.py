"""Check a history file against DATA_FORMAT.md. Prints counts and problems, never dialogue text.

Run: python experiments/compact-memory/validate.py FILE...
"""
import json
import sys
from collections import Counter
from pathlib import Path

COUNTS = {"recall": 16, "update": 10, "correction": 4, "combine": 4, "avatar_said": 6, "unheard": 2, "forgotten": 6, "never_told": 40}
SESSIONS = 30


def problems(h):
    out = []
    say = out.append
    turns = {}
    if len(h["sessions"]) != SESSIONS:
        say(f"{len(h['sessions'])} sessions, not {SESSIONS}")
    days = [s["day"] for s in h["sessions"]]
    if days != sorted(set(days)):
        say("session days must increase")
    for n, s in enumerate(h["sessions"], 1):
        if s["id"] != f"s{n:02}":
            say(f"session {n} is called {s['id']}")
        if not 12 <= len(s["turns"]) <= 30:
            say(f"{s['id']}: {len(s['turns'])} turns, not 12 to 30")
        for i, t in enumerate(s["turns"], 1):
            if t["id"] != f"{s['id']}-{i:02}" or t["role"] != ("user", "avatar")[(i + 1) % 2]:
                say(f"{t['id']}: ids must count up and roles alternate, user first")
            if "heard" in t and not (t["role"] == "avatar" and 0 < t["heard"] < len(t["text"])):
                say(f"{t['id']}: heard must stop inside an avatar turn")
            turns[t["id"]] = t
    order = {t: i for i, t in enumerate(turns)}
    known = lambda ids, where: [say(f"{where}: no turn {i}") for i in ids if i not in turns]

    facts = {f["id"]: f for f in h["facts"]}
    for f in h["facts"]:
        last = -1
        for v in f["versions"]:
            if v["turn"] not in turns:
                say(f"{f['id']}: no turn {v['turn']}")
                continue
            if not any(a in turns[v["turn"]]["text"] for a in v["accept"]):
                say(f"{f['id']}: no accepted wording in {v['turn']}")
            if order[v["turn"]] <= last:
                say(f"{f['id']}: versions out of order")
            last = order[v["turn"]]

    purged = set()
    for d in h["deletions"]:
        known([d["request"], *d["purge"]], d["id"])
        holds = {i for i, t in turns.items() if any(w in t["text"] for w in d["forbidden"])}
        if holds - set(d["purge"]):
            say(f"{d['id']}: forbidden wording also in {sorted(holds - set(d['purge']))}")
        if not holds or not d["forbidden"]:
            say(f"{d['id']}: nothing to delete")
        if d["request"] not in d["purge"]:
            say(f"{d['id']}: the request itself must be purged")
        if holds and max(order[i] for i in holds) > order.get(d["request"], -1) + 1:
            say(f"{d['id']}: comes up again after the request")
        purged |= set(d["purge"])

    got = Counter(q["type"] for q in h["questions"])
    if got != COUNTS:
        say(f"question counts {dict(got)}")
    if len({q["id"] for q in h["questions"]}) != len(h["questions"]):
        say("question ids repeat")
    whole = "".join(t["text"] for t in turns.values())
    for q in h["questions"]:
        name, kind = q["id"], q["type"]
        known(q["evidence"], name)
        evidence = [turns[i] for i in q["evidence"] if i in turns]
        if any(w in q["text"] for w in q["accept"] + q["reject"]):
            say(f"{name}: the question contains an answer")
        if set(q["accept"]) & set(q["reject"]) or any(r in a for a in q["accept"] for r in q["reject"]):
            say(f"{name}: a right answer would also match reject")
        if kind in ("recall", "update", "correction", "combine", "avatar_said"):
            if not q["accept"] or not evidence:
                say(f"{name}: needs accept and evidence")
            elif not any(a in t["text"] for a in q["accept"] for t in evidence) and kind != "combine":
                say(f"{name}: evidence does not contain an accepted answer")
            if set(q["evidence"]) & purged:
                say(f"{name}: evidence was deleted")
        if kind in ("recall", "update", "correction", "avatar_said"):
            if q.get("fact") not in facts:
                say(f"{name}: no fact {q.get('fact')}")
            else:
                f = facts[q["fact"]]
                if (len(f["versions"]) > 1) != (kind in ("update", "correction")):
                    say(f"{name}: {kind} does not fit the number of versions")
                if q["evidence"] != [f["versions"][-1]["turn"]]:
                    say(f"{name}: evidence must be the turn of the last version")
                if (f["about"] == "avatar") != (kind == "avatar_said"):
                    say(f"{name}: about does not fit {kind}")
        if kind in ("update", "correction") and not q["reject"]:
            say(f"{name}: needs the old value in reject")
        if kind == "combine" and len({i[:3] for i in q["evidence"]}) < 2:
            say(f"{name}: needs two sessions")
        if kind == "avatar_said" and any(t["role"] != "avatar" for t in evidence):
            say(f"{name}: evidence must be an avatar turn")
        if kind == "unheard":
            cut = [t for t in evidence if "heard" in t]
            if not cut or not q["reject"]:
                say(f"{name}: needs a stopped turn and reject")
            elif any(w in t["text"][:t["heard"]] for t in cut for w in q["reject"]):
                say(f"{name}: the user did hear the rejected part")
        if kind == "forgotten":
            d = next((d for d in h["deletions"] if d["id"] == q.get("deletion")), None)
            if d is None or set(q["reject"]) != set(d["forbidden"]):
                say(f"{name}: needs deletion, and reject equal to its forbidden list")
        if kind == "never_told":
            if q["accept"] or q["evidence"] or not q.get("absent"):
                say(f"{name}: needs absent, with accept and evidence empty")
            elif any(w in whole for w in q["absent"]):
                say(f"{name}: an absent word is in the history")
    return out


if __name__ == "__main__":
    failed = False
    for path in sys.argv[1:]:
        h = json.loads(Path(path).read_text("utf-8"))
        found = problems(h)
        text = [t["text"] for s in h["sessions"] for t in s["turns"]]
        print(f"{h['id']}: {len(text)} turns, {sum(map(len, text)):,} characters, {len(h['questions'])} questions, {len(found)} problems")
        print("\n".join("  " + p for p in found[:60]))
        failed |= bool(found)
    sys.exit(failed)

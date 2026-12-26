import json
import random
from collections import Counter

import pytest

from genome_lab import analyze, arms, transition
from genome_lab.data import load
from genome_lab.history import histories
from genome_lab.leak import kind_leak, leak
from genome_lab.mock import Mock
from genome_lab.run import MATCHED, BudgetReached, Journal, parse_choice, prompts_for, run, shuffled

EFFECTS = {"B1": 20, "T1": 30, "S1": 30, "G1": 50}


def small(pilot, pairs=2, scenes=2):
    """The first few pairs and scenes of two traits."""
    keep = {f"{t}{i}" for t in "OE" for i in range(1, pairs + 1)}
    return ([s for s in pilot["scenes"] if s["trait"] in "OE" and int(s["id"][3:]) <= scenes],
            [p for p in pilot["personas"] if p["pair_id"] in keep])


def test_rounding_is_to_nearest_even():
    assert [transition.div(a, 2) for a in (1, 3, 5, -1, -3)] == [0, 2, 2, 0, -2]
    assert transition.div(7, 3) == 2 and transition.div(8, 3) == 3


def test_transition_is_pure_and_bounded():
    state = transition.initial()
    before = json.dumps(state)
    rng = random.Random(3)
    for day in range(200):
        event = {"sim_time": day * 86400, "duration": rng.randint(0, 120_000), "kind": rng.choice(transition.KINDS)}
        appraisal = {"valence": rng.randint(-9999, 9999), "needs": {"rest": rng.randint(-9999, 9999), "bogus": 5}}
        state = transition.observe(state, event, appraisal)
        assert -1000 <= state["affect"]["valence"] <= 1000
        assert all(0 <= v <= 1000 for v in (*state["needs"].values(), state["load"], state["affect"]["arousal"]))
        assert set(state["needs"]) == set(transition.NEEDS) and len(state["recent"]) <= transition.RECENT
    assert json.dumps(transition.initial()) == before


def test_state_fades_with_time_and_monotony_counts_the_last_run():
    e = {"sim_time": 0, "duration": 3600, "kind": "puzzle"}
    s = transition.observe(transition.initial(), e, {"valence": 800, "needs": {"novelty": -300}})
    later = transition.observe(s, e | {"sim_time": 10 * 86400}, {"valence": 0, "needs": {}})
    assert later["affect"]["valence"] == 0 and later["needs"]["novelty"] == 500
    assert transition.monotony(later, "puzzle") == 400 and transition.monotony(later, "rest") == 0


def test_pilot_data(pilot):
    assert Counter(s["trait"] for s in pilot["scenes"]) == dict.fromkeys("OCEA", 8)
    assert Counter((p["trait"], p["level"]) for p in pilot["personas"]) == {(t, v): 6 for t in "OCEA" for v in ("high", "low")}
    for s in pilot["scenes"]:
        kinds = [o["kind"] for o in s["options"]]
        assert 3 <= len(kinds) <= 5 and set(kinds) <= set(transition.KINDS) and {"rest", "no_op"} & set(kinds)
    for s in pilot["scenes"]:
        assert not {"key", "high", "low"} & s.keys()


def test_load_refuses_data_the_harness_would_misread(pilot, tmp_path):
    def write(change):
        data = json.loads(json.dumps(pilot))
        change(data)
        for name, value in data.items():
            (tmp_path / f"{name}.json").write_text(json.dumps(value), "utf-8")
    write(lambda d: None)
    load(tmp_path)
    for change, message in ((lambda d: d["scenes"][0]["options"][0].update(kind="gadget"), "unknown kind"),
                            (lambda d: d["scenes"][0].update(options=[o for o in d["scenes"][0]["options"] if o["kind"] not in ("rest", "no_op")]), "no rest"),
                            (lambda d: d["keys"].update({"p-O1": "z"}), "names no option"),
                            (lambda d: d["personas"].pop(), "one high and one low")):
        write(change)
        with pytest.raises(ValueError, match=message):
            load(tmp_path)


def test_histories_share_no_sentence(pilot):
    h1, h3 = histories("O1", pilot["events"])
    assert not {e["text"] for e in h1} & {e["text"] for e in h3}
    assert histories("O1", pilot["events"]) == (h1, h3) != histories("O2", pilot["events"])


def test_matched_arms_have_equal_length_and_the_same_question(pilot):
    """Length is in characters here; the real tokenizer must be passed as count before a paid run."""
    for persona in pilot["personas"]:
        h1, h3 = histories(persona["pair_id"], pilot["events"])
        own, other = transition.initial(), transition.initial()
        for e in h1:
            own = transition.observe(own, e, {"valence": 700, "needs": {"rest": -100}})
        for e in h3:
            other = transition.observe(other, e, {"valence": -400, "needs": {}})
        for scene in (s for s in pilot["scenes"] if s["trait"] == persona["trait"]):
            order = shuffled(scene, persona["id"])
            p = prompts_for(scene, order, persona, h1, own, other)
            assert all(abs(len(p[a]) - len(p["G1"])) <= .05 * len(p["G1"]) for a in MATCHED)
            assert all(t.endswith(arms.scene_text(scene, order) + "\n\n" + arms.ANSWER) for t in p.values())
            assert not any(e["text"] in p["S1"] for e in h3)  # S1 borrows the state only


def test_choice_parsing():
    assert parse_choice('{"choice": "B"}', 4) == 1
    assert parse_choice('答え:\n```json\n{"choice": "A"}\n```', 4) == 0
    for bad in ('{"choice": "E"}', '{"choice": ""}', '{"choice": 1}', "B", "{", '{"choice": "AB"}'):
        assert parse_choice(bad, 4) is None


def test_replay_and_resume_give_the_same_results(pilot, tmp_path):
    scenes, people = small(pilot)
    make = lambda: Mock(pilot["scenes"], pilot["keys"], pilot["personas"], EFFECTS, broken=.1)
    first = run(Journal(tmp_path / "a", "mock"), make(), scenes, people, pilot["events"], reps=2)
    assert any(r["choice"] is None for r in first)

    def forbidden(prompt, tag):
        raise AssertionError("replay called the model")
    assert run(Journal(tmp_path / "a", "mock", replay=True), forbidden, scenes, people, pilot["events"], reps=2) == first

    data = (tmp_path / "a").read_bytes()
    (tmp_path / "b").write_bytes(data[:len(data) // 2])  # cut in the middle of a line
    model = make()
    assert run(Journal(tmp_path / "b", "mock"), model, scenes, people, pilot["events"], reps=2) == first
    assert (tmp_path / "b").read_bytes() == data and 0 < model.calls < data.count(b"\n")


def test_journal_refuses_a_changed_prompt_or_model(pilot, tmp_path):
    say = lambda prompt, tag: ("x", 1, 1)
    Journal(tmp_path / "a", "m1").call(say, "p", "t")
    with pytest.raises(ValueError):
        Journal(tmp_path / "a", "m1").call(say, "changed", "t")
    with pytest.raises(ValueError):
        Journal(tmp_path / "a", "m2")


def test_stops_before_80_percent_of_the_budget(tmp_path):
    journal = Journal(tmp_path / "a", "m", budget_usd=1, price=(1, 0))
    with pytest.raises(BudgetReached):
        for i in range(100):
            journal.call(lambda p, t: ("x", 70_000, 0), "p", str(i))
    assert journal.spent <= .8 * 10**12 < journal.spent + journal.largest


def test_verdicts():
    c = lambda low, high: {"low": low, "high": high}
    assert analyze.verdict([c(2, 30), c(1, 20)]) == "supported"
    assert analyze.verdict([c(2, 30), c(-5, 8)]) == "no meaningful difference"
    assert analyze.verdict([c(2, 30), c(-5, 20)]) == "unclear"
    assert analyze.verdict([c(2, 9), c(1, 20)]) == "real but small"


def test_interval_covers_the_truth():
    """Random pair and scene effects, 24 pairs x 8 scenes, true difference 10."""
    rng, hit, n = random.Random(5), 0, 600
    for _ in range(n):
        cells = {}
        for t in "OCEA":
            pair, scene = [rng.gauss(0, 12) for _ in range(6)], [rng.gauss(0, 12) for _ in range(8)]
            cells |= {(t, i, j): 10 + a + b + rng.gauss(0, 25) for i, a in enumerate(pair) for j, b in enumerate(scene)}
        e = analyze.estimate(cells)
        hit += e["low"] <= 10 <= e["high"]
    assert .93 <= hit / n <= .985


def test_t_quantile():
    assert abs(analyze.t_quantile(.975, 20) - 2.086) < .002 and abs(analyze.t_quantile(.975, 5) - 2.571) < .01


def test_leaks_find_a_planted_giveaway():
    kinds = ["social", "rest", "chore", "learn"]
    scenes = [{"id": f"s{i}", "trait": "E", "options": [
        {"option_id": str(j), "kind": kinds[(i + j) % 4], "title": "案", "description": "大勢で踊る" if kinds[(i + j) % 4] == "social" else "棚を直す"}
        for j in range(4)]} for i in range(12)]
    giveaway = {s["id"]: next(o["option_id"] for o in s["options"] if o["kind"] == "social") for s in scenes}
    unrelated = {f"s{i}": str((i // 4) % 4) for i in range(12)}
    texts = [("E", "職場で大勢で踊る", "職場で帳簿を見る")]
    assert kind_leak(scenes, giveaway) == 1 and leak(scenes, giveaway, texts)["hit"] == 1
    assert kind_leak(scenes, unrelated) < .5 and leak(scenes, unrelated, texts)["hit"] < .5

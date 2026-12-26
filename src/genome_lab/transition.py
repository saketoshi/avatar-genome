"""G1 state transition: pure functions, integers in thousandths, no clock and no randomness.

These rules are one design to be tested, not established facts about people.
See docs/research/HUMAN_COMPONENTS.md for why each part is included.
"""
NEEDS = ("autonomy", "competence", "relatedness", "novelty", "rest")
KINDS = ("puzzle", "article", "game", "create", "social", "help", "explore", "chore", "learn", "rest", "no_op")
RECENT = 5
DAY = 86400


def div(a, b):
    """Integer division rounded to nearest, ties to even (contract rule)."""
    q, r = divmod(a, b)
    return q + (2 * r > b or (2 * r == b and q % 2 == 1))


def clamp(x, lo=0, hi=1000):
    return max(lo, min(hi, x))


def initial():
    return {"sim_time": 0, "affect": {"valence": 0, "arousal": 300}, "load": 300,
            "needs": {n: 500 for n in NEEDS}, "recent": []}


def observe(state, event, appraisal):
    """Return the state after one event. Times are in seconds; ten hours of activity fill the load.

    appraisal comes from the model: {"valence": -1000..1000, "needs": {name: -300..300}}.
    Values outside the range are clamped, unknown needs are ignored.
    """
    gap = max(0, event["sim_time"] - state["sim_time"])
    keep = clamp(1000 - div(1000 * gap, 4 * DAY))
    valence = div(state["affect"]["valence"] * keep, 1000)
    given = appraisal.get("needs", {})
    needs = {}
    for n in NEEDS:
        drifted = 500 + div((state["needs"][n] - 500) * keep, 1000)
        needs[n] = clamp(drifted + clamp(int(given.get(n, 0)), -300, 300))
    v = clamp(int(appraisal.get("valence", 0)), -1000, 1000)
    return {"sim_time": event["sim_time"],
            "affect": {"valence": clamp(div(3 * valence + v, 4), -1000, 1000),
                       "arousal": clamp(div(3 * state["affect"]["arousal"] + abs(v), 4))},
            "load": clamp(div(state["load"] * keep, 1000) + div(event["duration"] * 1000, 10 * 3600)),
            "needs": needs,
            "recent": (state["recent"] + [event["kind"]])[-RECENT:]}


def monotony(state, kind):
    """How much of the immediately preceding run was this same kind."""
    run = 0
    for k in reversed(state["recent"]):
        if k != kind:
            break
        run += 1
    return div(1000 * run, RECENT)


def summary(state, kinds):
    """The computed part of the G1 prompt. No option is recommended by name."""
    return {"valence": state["affect"]["valence"], "arousal": state["affect"]["arousal"], "load": state["load"],
            "needs": dict(state["needs"]), "monotony": {k: monotony(state, k) for k in sorted(set(kinds))}}

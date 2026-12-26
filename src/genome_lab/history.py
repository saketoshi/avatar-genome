"""Two unrelated synthetic histories for each pair. Both members of a pair live through the same events."""
import random

from .transition import DAY

LENGTH = 16


def histories(pair_id, texts, seed=0):
    """Return (h1, h3). No sentence appears in both. h3 only feeds the S1 state."""
    rng = random.Random(f"{seed}:{pair_id}")
    pool = [(kind, t) for kind in sorted(texts) for t in texts[kind]]
    if len(pool) < 2 * LENGTH:
        raise ValueError(f"need {2 * LENGTH} event sentences, got {len(pool)}")
    rng.shuffle(pool)
    out = []
    for part in (pool[:LENGTH], pool[LENGTH:2 * LENGTH]):
        out.append([{"day": d, "sim_time": d * DAY, "duration": 60 * rng.choice((30, 60, 90, 120)), "kind": k, "text": t}
                    for d, (k, t) in enumerate(part, 1)])
    return tuple(out)

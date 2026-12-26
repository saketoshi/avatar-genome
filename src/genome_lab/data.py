"""Load one set of synthetic data and refuse anything the harness would misread."""
import json
from pathlib import Path

from .transition import KINDS


def load(folder):
    """Return (scenes, events, personas, keys)."""
    scenes, events, personas, keys = (json.loads((Path(folder) / f"{n}.json").read_text("utf-8"))
                                      for n in ("scenes", "events", "personas", "keys"))
    wrong = []
    for s in scenes:
        kinds = {o["kind"] for o in s["options"]}
        ids = [o["option_id"] for o in s["options"]]
        if kinds - set(KINDS):
            wrong.append(f"{s['id']}: unknown kind {sorted(kinds - set(KINDS))}")
        if not kinds & {"rest", "no_op"}:
            wrong.append(f"{s['id']}: no rest or no_op option")
        if not 3 <= len(ids) <= 5 or len(set(ids)) != len(ids):
            wrong.append(f"{s['id']}: needs 3 to 5 options with different ids")
        if any(type(o[f]) is not int or o[f] < 0 for o in s["options"] for f in ("cost", "duration")):
            wrong.append(f"{s['id']}: cost and duration must be non-negative integers")
        if s["id"] in keys and keys[s["id"]] not in ids:
            wrong.append(f"{s['id']}: the key names no option")
    wrong += [f"events: unknown kind {k}" for k in events if k not in KINDS]
    wrong += [f"keys: no scene {k}" for k in keys.keys() - {s["id"] for s in scenes}]
    levels = {}
    for p in personas:
        levels.setdefault((p["trait"], p["pair_id"]), []).append(p["level"])
    wrong += [f"{pair}: needs one high and one low member" for (_, pair), v in levels.items() if sorted(v) != ["high", "low"]]
    for name, ids in (("scene", [s["id"] for s in scenes]), ("persona", [p["id"] for p in personas])):
        if len(set(ids)) != len(ids):
            wrong.append(f"{name} ids are not unique")
    if wrong:
        raise ValueError(f"{len(wrong)} problems in {folder}:\n" + "\n".join(wrong[:20]))
    return scenes, events, personas, keys

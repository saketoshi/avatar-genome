"""Everything about the pilot that can be checked without an API: leaks, prompt length, and known-answer runs.

Run: python experiments/pilot/check.py [data directory]
The mock results show that the program works. They say nothing about how a real model behaves.
"""
import json
import sys
import tempfile
import time
from pathlib import Path
from statistics import mean

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent.parent / "src"))

from genome_lab.analyze import report  # noqa: E402
from genome_lab.arms import trait_text  # noqa: E402
from genome_lab.data import load  # noqa: E402
from genome_lab.leak import kind_leak, leak  # noqa: E402
from genome_lab.mock import Mock  # noqa: E402
from genome_lab.run import Journal, run  # noqa: E402

# Planted differences in points, and the G1 verdict the analysis should reach.
CASES = {
    "no difference": ({"B1": 0, "T1": 0, "S1": 0, "G1": 0}, 0),
    "only the persona works": ({"B1": 30, "T1": 30, "S1": 30, "G1": 30}, 0),
    "G1 is 20 points above": ({"B1": 20, "T1": 25, "S1": 25, "G1": 45}, 5),
    "G1 beats only S1": ({"B1": 20, "T1": 45, "S1": 25, "G1": 45}, 5),
}


def main(data=HERE):
    scenes, texts, personas, keys = load(data)
    used = [s for s in scenes if s["id"] in keys]
    print(f"scenes: using {len(used)} of {len(scenes)}, those on which the 2 raters' keys agree. {len(personas)} people")

    by = {}
    for p in personas:
        by.setdefault(p["pair_id"], {})[p["level"]] = p
    plain = [(v["high"]["trait"], v["high"]["description"], v["low"]["description"]) for v in by.values()]
    full = [(v["high"]["trait"], *(v[x]["description"] + trait_text(v[x]) for x in ("high", "low"))) for v in by.values()]
    for name, pairs in (("persona", plain), ("persona and trait levels", full)):
        r = leak(used, keys, pairs)
        print(f"leak (share of keys guessed from word overlap with {name}): {r['hit']:.1%}, chance {r['chance']:.1%}, p={r['p']:.3f}")

    print(f"share of keys guessed from kind alone (learned from the other scenes): {kind_leak(used, keys):.1%}")

    for name, (effects, spread) in CASES.items():
        with tempfile.TemporaryDirectory() as tmp:
            path, start = Path(tmp) / "journal.jsonl", time.time()
            model = Mock(used, keys, personas, effects, spread)
            rep = report(run(Journal(path, "mock"), model, used, personas, texts), keys)
            if name == "no difference":
                rows = [json.loads(line) for line in path.open(encoding="utf-8")]
                size = {a: [len(r["prompt"]) for r in rows if r["tag"].startswith(f"choose/{a}/")] for a in ("B0", "B1", "T1", "S1", "G1")}
                print("mean characters:", {a: round(mean(v)) for a, v in size.items()})
                gap = max(abs(a / g - 1) for x in ("T1", "S1") for a, g in zip(size[x], size["G1"]))
                print(f"length difference of T1 and S1 from G1: at most {gap:.1%} (within the same trial)")
                print(f"calls: {sum(map(len, size.values())):,} choices, {sum(r['tag'].startswith('observe/') for r in rows):,} event appraisals")
        print(f"\n[{name}] planted differences {effects}  {model.calls:,} calls, {time.time() - start:.0f} s")
        for a, e in rep["trait_difference"].items():
            print(f"  {a} trait difference {e['mean']:5.1f} [{e['low']:5.1f}, {e['high']:5.1f}]")
        for b, e in rep["g1_minus"].items():
            print(f"  G1−{b}   {e['mean']:5.1f} [{e['low']:5.1f}, {e['high']:5.1f}]")
        print("  H2 verdict:", rep["h2"])


if __name__ == "__main__":
    main(*map(Path, sys.argv[1:2]))

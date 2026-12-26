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
    "差なし": ({"B1": 0, "T1": 0, "S1": 0, "G1": 0}, 0),
    "人物設定だけが効く": ({"B1": 30, "T1": 30, "S1": 30, "G1": 30}, 0),
    "G1が20ポイント上": ({"B1": 20, "T1": 25, "S1": 25, "G1": 45}, 5),
    "G1はS1にだけ勝つ": ({"B1": 20, "T1": 45, "S1": 25, "G1": 45}, 5),
}


def main(data=HERE):
    scenes, texts, personas, keys = load(data)
    used = [s for s in scenes if s["id"] in keys]
    print(f"場面: {len(scenes)}個のうち、判定役2者の鍵が一致した{len(used)}個を使う。人物{len(personas)}人")

    by = {}
    for p in personas:
        by.setdefault(p["pair_id"], {})[p["level"]] = p
    plain = [(v["high"]["trait"], v["high"]["description"], v["low"]["description"]) for v in by.values()]
    full = [(v["high"]["trait"], *(v[x]["description"] + trait_text(v[x]) for x in ("high", "low"))) for v in by.values()]
    for name, pairs in (("人物設定", plain), ("人物設定と特性の段階", full)):
        r = leak(used, keys, pairs)
        print(f"漏れ（{name}の単語の重なりで鍵を当てた割合）: {r['hit']:.1%}、偶然 {r['chance']:.1%}、p={r['p']:.3f}")

    print(f"種類だけで鍵を当てた割合（ほかの場面から学習）: {kind_leak(used, keys):.1%}")

    for name, (effects, spread) in CASES.items():
        with tempfile.TemporaryDirectory() as tmp:
            path, start = Path(tmp) / "journal.jsonl", time.time()
            model = Mock(used, keys, personas, effects, spread)
            rep = report(run(Journal(path, "mock"), model, used, personas, texts), keys)
            if name == "差なし":
                rows = [json.loads(line) for line in path.open(encoding="utf-8")]
                size = {a: [len(r["prompt"]) for r in rows if r["tag"].startswith(f"choose/{a}/")] for a in ("B0", "B1", "T1", "S1", "G1")}
                print("平均の文字数:", {a: round(mean(v)) for a, v in size.items()})
                gap = max(abs(a / g - 1) for x in ("T1", "S1") for a, g in zip(size[x], size["G1"]))
                print(f"T1・S1とG1の長さの差: 最大{gap:.1%}（同じ試行どうし）")
                print(f"呼び出し: 選択{sum(map(len, size.values())):,}回、出来事の評価{sum(r['tag'].startswith('observe/') for r in rows):,}回")
        print(f"\n[{name}] 仕込んだ差 {effects}  {model.calls:,}回、{time.time() - start:.0f}秒")
        for a, e in rep["trait_difference"].items():
            print(f"  {a} 特性差 {e['mean']:5.1f} [{e['low']:5.1f}, {e['high']:5.1f}]")
        for b, e in rep["g1_minus"].items():
            print(f"  G1−{b}   {e['mean']:5.1f} [{e['low']:5.1f}, {e['high']:5.1f}]")
        print("  H2の判定:", rep["h2"])


if __name__ == "__main__":
    main(*map(Path, sys.argv[1:2]))

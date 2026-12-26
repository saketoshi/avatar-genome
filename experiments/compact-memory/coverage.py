"""How much of what a right answer needs fits in a given number of tokens? No model is called.

Run: python experiments/compact-memory/coverage.py TOKENIZER.json [--e5 FOLDER] HISTORY.json...
TOKENIZER.json is a Hugging Face tokenizer file, for example the one of Qwen/Qwen3-4B. Needs `pip install "tokenizers>=1"`.
FOLDER is described in meaning.py.
"""
import json
import sys
from functools import partial
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent.parent / "src"))

from genome_lab.compact import ANSWERABLE, LOG_METHODS, bm25, by_exchange, by_session, covered, flatten, fused, purged, render, residue, stale_only  # noqa: E402
from meaning import meaning  # noqa: E402

LIMITS = (500, 1000, 1500, 2000, 3000, 4000, 6000)


def main(tokenizer, *paths):
    methods = dict(LOG_METHODS)
    if paths[0] == "--e5":
        e5 = meaning(paths[1])
        paths = paths[2:]
        methods |= {"by_exchange_e5": partial(by_exchange, scorer=e5), "by_session_e5": partial(by_session, scorer=e5),
                    "by_exchange_both": partial(by_exchange, scorer=fused(bm25, e5))}
    from tokenizers import Tokenizer
    tok = Tokenizer.from_file(tokenizer).compile()
    count = lambda text: len(tok.encode(text, add_special_tokens=False).ids)
    histories = [json.loads(Path(p).read_text("utf-8")) for p in paths]
    for h in histories:
        print(f"{h['id']}: whole history {count(render(flatten(h))):,} tokens")
    rows = []
    for limit in LIMITS:
        for name, method in methods.items():
            hits, stale, left, by_type = [], [], 0, {}
            for h in histories:
                turns = flatten(h, purged(h))
                for q in h["questions"]:
                    if q["type"] not in ANSWERABLE + ("forgotten",):
                        continue
                    text, kept = method(turns, q["text"], limit, count)
                    assert count(text) <= limit
                    left += bool(residue(h, text))
                    if q["type"] == "forgotten":
                        continue
                    hits.append(covered(q, kept, text))
                    by_type.setdefault(q["type"], []).append(hits[-1])
                    if q["type"] in ("update", "correction"):
                        stale.append(stale_only(q, kept, text))
            pct = lambda v: round(100 * sum(v) / len(v))
            rows.append({"limit": limit, "method": name, "covered": pct(hits), "stale_only": pct(stale), "residue": left,
                         **{t: pct(v) for t, v in by_type.items()}})
    names = list(rows[0])
    print("| " + " | ".join(names) + " |\n|" + "---|" * len(names))
    for r in rows:
        print("| " + " | ".join(str(r[n]) for n in names) + " |")


if __name__ == "__main__":
    main(*sys.argv[1:])

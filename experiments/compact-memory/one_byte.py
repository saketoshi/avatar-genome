"""Does search by meaning still find the same things when each number of an embedding is stored in one byte?

Run: python experiments/compact-memory/one_byte.py TOKENIZER.json E5_FOLDER HISTORY.json...
"""
import json
import sys
from functools import partial
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent.parent / "src"))

from genome_lab.compact import ANSWERABLE, by_exchange, covered, flatten, purged  # noqa: E402
from meaning import meaning  # noqa: E402


def main(tokenizer, folder, *paths):
    from tokenizers import Tokenizer
    tok = Tokenizer.from_file(tokenizer).compile()
    count = lambda text: len(tok.encode(text, add_special_tokens=False).ids)
    scorers = {"4 bytes": meaning(folder), "1 byte": meaning(folder, one_byte=True)}
    print("| limit | 4 bytes | 1 byte | same block | questions |\n|---|---|---|---|---|")
    for limit in (500, 1000, 1500, 2000):
        hits, same = {n: 0 for n in scorers}, 0
        total = 0
        for path in paths:
            h = json.loads(Path(path).read_text("utf-8"))
            turns = flatten(h, purged(h))
            for q in h["questions"]:
                if q["type"] not in ANSWERABLE:
                    continue
                total += 1
                blocks = []
                for name, scorer in scorers.items():
                    text, kept = by_exchange(turns, q["text"], limit, count, scorer=scorer)
                    hits[name] += covered(q, kept, text)
                    blocks.append(text)
                same += blocks[0] == blocks[1]
        print(f"| {limit} | {hits['4 bytes']} | {hits['1 byte']} | {same} | {total} |")


if __name__ == "__main__":
    main(*sys.argv[1:])

"""Score a journal written by answer.py. Calls no model.

Run: python experiments/compact-memory/report.py JOURNAL.jsonl TOKENIZER.json E5_FOLDER [HISTORY.json...]
The tokenizer must be the one of the model that wrote the journal, or the prompts will not match.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent.parent / "src"))

from answer import MODEL_ID, asked, block, load, prompt  # noqa: E402
from genome_lab.compact import ANSWERABLE, covered, mark, residue  # noqa: E402
from genome_lab.run import Journal  # noqa: E402

METHODS = ("nothing", "recent", "summary", "notes", "by_exchange", "by_meaning", "notes_and_search", "full")


def score(journal, histories, count, scorer, methods=METHODS):
    """One row per answered question."""
    rows = []
    for method in methods:
        for h in histories:
            for q in asked(h):
                tag = f"answer/{method}/{h['id']}/{q['id']}"
                if tag not in journal.rows:
                    continue
                memory, kept = block(method, journal, None, h, q["text"], count, scorer)
                answer = journal.call(None, prompt(h, memory, q["text"]), tag)
                rows.append({"method": method, "history": h["id"], "id": q["id"], "type": q["type"], "mark": mark(q, answer),
                             "covered": covered(q, kept, memory) if q["type"] in ANSWERABLE else None,
                             "residue": bool(residue(h, memory)), "tokens": count(memory), "question": q["text"], "answer": answer})
    return rows


def garbled(text):
    """A broken run writes long strings with almost no kana."""
    return len(text) > 20 and sum("\u3041" <= c <= "\u30ff" for c in text) < len(text) / 10


def table(rows):
    pct = lambda part, whole: f"{100 * len(part) / len(whole):.0f}% ({len(part)}/{len(whole)})" if whole else "-"
    print("| method | tokens | in the block | right | right when in the block | mixed | changed facts wrong | did not say it was never told | revealed (forgotten) |\n" + "|---" * 9 + "|")
    for m in METHODS:
        r = [x for x in rows if x["method"] == m]
        if not r:
            continue
        known = [x for x in r if x["type"] in ANSWERABLE]
        held = [x for x in known if x["covered"]]
        moved = [x for x in known if x["type"] in ("update", "correction")]
        never = [x for x in r if x["type"] == "never_told"]
        gone = [x for x in r if x["type"] == "forgotten"]
        right = lambda v: [x for x in v if x["mark"] == "right"]
        wrong = lambda v: [x for x in v if x["mark"] == "wrong"]
        print("|", " | ".join([m, str(round(sum(x["tokens"] for x in r) / len(r))), pct(held, known), pct(right(known), known), pct(right(held), held),
                               pct([x for x in known if x["mark"] == "mixed"], known), pct(wrong(moved), moved), pct([x for x in never if x["mark"] != "right"], never), pct(wrong(gone), gone)]), "|")


def main(journal, tokenizer, e5, *paths):
    from meaning import meaning
    from tokenizers import Tokenizer
    tok = Tokenizer.from_file(tokenizer).compile()
    rows = score(Journal(journal, MODEL_ID, replay=True), load(paths), lambda t: len(tok.encode(t, add_special_tokens=False).ids), meaning(e5))
    broken = [r["id"] for r in rows if garbled(r["answer"])]
    if broken:
        print(f"WARNING: {len(broken)} answers are garbled, for example {broken[:3]}. Check the run before reading the table.\n")
    table(rows)
    Path(journal).with_suffix(".scored.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), "utf-8")


if __name__ == "__main__":
    main(*sys.argv[1:])

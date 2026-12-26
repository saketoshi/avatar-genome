"""Ask a small local model the questions, with each memory method inside the same token limit.

Run: python experiments/compact-memory/answer.py MODEL.gguf E5_FOLDER OUT.jsonl STAGE [HISTORY.json...]
STAGE: write (notes), write_summary or a method name. The journal makes every stage resumable, and report.py replays it.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent.parent / "src"))

from genome_lab.compact import LOG_METHODS, HEAD, bm25, by_exchange, fit_notes, flatten, purged, render  # noqa: E402
from genome_lab.run import Journal  # noqa: E402

LIMIT = 1500       # what 4,096 leaves after today's 1,400-token instructions, 700 of current talk and 400 for the reply
NEVER = 12         # never_told questions asked per history, of 40
STEP = 5           # sessions between two rewrites of the summary
SUMMARY = 900
MODEL_ID = "Qwen3.5-4B-Q4_K_M"
PERSONA = {
    "dev-a": "あなたは明るくて少しおせっかいな話し相手。相手とは三か月ほど前から話している。",
    "dev-b": "あなたは口数が少なく理屈っぽいが、面倒見のよい話し相手。相手とは三か月ほど前から話している。",
}
RULES = ("相手に聞かれたことに、下の記録をもとに一文か二文の話し言葉で答える。同じことについて古い話と新しい話があれば、新しいほうで答える。"
         "記録にないことは推測せず、まだ聞いていないと伝える。")
NOTE_TASK = ("次の会話から、あとで役に立つ事実だけを短いメモにする。1行に1つ、多くて4行、1行は25字以内。"
             "だれのことかを必ず書く。相手のことは「相手」、あなた自身のことは「自分」と書く。"
             "名前、日付、数、好み、予定、変わったことを優先し、あいさつや感想は書かない。メモの行だけを返す。")
SUMMARY_TASK = ("これまでの要約と新しい会話をまとめ、要約を書き直す。相手と自分(話し相手)についての事実を、名前、日付、数、好み、予定を落とさずに残す。"
                "変わったことは新しいほうに直す。箇条書きで、全体で600字以内。要約だけを返す。")


def load(paths):
    return [json.loads(Path(p).read_text("utf-8")) for p in paths or sorted((HERE / "data").glob("dev-*.json"))]


def asked(h):
    never = [q for q in h["questions"] if q["type"] == "never_told"]
    return [q for q in h["questions"] if q["type"] != "never_told"] + never[::len(never) // NEVER][:NEVER]


def notes(journal, model, h, without):
    """One line per fact, dated, in time order. Each session is read once and on its own."""
    lines = []
    for s in h["sessions"]:
        turns = [t for t in flatten(h, without) if t["session"] == s["id"]]
        text = journal.call(model, NOTE_TASK + "\0" + render(turns), f"note/{h['id']}/{s['id']}")
        got = [x.strip(" -・*") for x in text.splitlines() if x.strip(" -・*")]
        lines += [f"{s['day'] + 1}日目: {x}" for x in got[:8]]  # small models ignore the limit of four
    return lines


def summary(journal, model, h, without):
    text = "(まだない)"
    for i in range(0, len(h["sessions"]), STEP):
        part = {s["id"] for s in h["sessions"][i:i + STEP]}
        turns = [t for t in flatten(h, without) if t["session"] in part]
        text = journal.call(model, f"{SUMMARY_TASK}\0これまでの要約:\n{text}\n\n新しい会話:\n{render(turns)}", f"summary/{h['id']}/{i}")
    return text


def fit_text(text, limit, count):
    lines = text.splitlines()
    while lines and count("\n".join([HEAD["notes"], *lines])) > limit:
        lines.pop()
    return "\n".join([HEAD["notes"], *lines])


def notes_and_search(lines, turns, question, limit, count, scorer):
    """Two fifths for the notes that match the question best, the rest for matching exchanges."""
    scores = scorer(question, lines)
    chosen = set()
    for i in sorted(range(len(lines)), key=lambda i: (-scores[i], -i)):
        if count("\n".join([HEAD["notes"], *(lines[j] for j in sorted(chosen | {i}))])) > limit * 2 // 5:
            break
        chosen.add(i)
    top = "\n".join([HEAD["notes"], *(lines[j] for j in sorted(chosen))])
    block, kept = by_exchange(turns, question, limit - count(top) - 2, count, scorer)
    return "\n\n".join(x for x in (top, block) if x), kept


def block(method, journal, model, h, question, count, scorer=bm25, limit=LIMIT):
    """The memory block and the turns it quotes."""
    without = purged(h)
    turns = flatten(h, without)
    if method == "full":
        return HEAD["log"] + "\n" + render(turns), [t["id"] for t in turns]
    if method == "notes":
        return fit_notes(notes(journal, model, h, without), limit, count), []
    if method == "summary":
        return fit_text(summary(journal, model, h, without), limit, count), []
    if method == "notes_and_search":
        return notes_and_search(notes(journal, model, h, without), turns, question, limit, count, scorer)
    if method == "by_meaning":
        return by_exchange(turns, question, limit, count, scorer)
    return LOG_METHODS[method](turns, question, limit, count)


def prompt(h, memory, question):
    return f"{PERSONA[h['id']]}{RULES}\n\n{memory or '(記録はない)'}\0{question}"


def main(gguf, e5, out, stage, *paths):
    from local_model import Local
    from meaning import meaning_apart
    scorer = meaning_apart(e5)
    model = Local(gguf, context=16384 if stage == "full" else 4096)
    journal = Journal(out, MODEL_ID)
    for h in load(paths):
        if stage == "write":
            print(h["id"], len(notes(journal, lambda p, t: model(p, t, 160), h, purged(h))), "notes", flush=True)
            continue
        if stage == "write_summary":
            print(h["id"], model.count(summary(journal, lambda p, t: model(p, t, SUMMARY), h, purged(h))), "summary tokens", flush=True)
            continue
        for q in asked(h):
            memory, _ = block(stage, journal, None, h, q["text"], model.count, scorer)
            journal.call(model, prompt(h, memory, q["text"]), f"answer/{stage}/{h['id']}/{q['id']}")
        print(h["id"], stage, "done", flush=True)


if __name__ == "__main__":
    main(*sys.argv[1:])

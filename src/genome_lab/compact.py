"""Fit what an avatar remembers into a fixed number of tokens. Standard library only; no network code.

A history is described in experiments/compact-memory/DATA_FORMAT.md. A method receives the turns that may still be used
(deleted turns are taken out first), the question and a token limit, and returns the memory block for the prompt.
Methods never see facts, answers or purge lists.
"""
import math
import unicodedata
from collections import Counter

HEAD = {"log": "これまでの会話（古い順）:", "found": "これまでの会話から、いまの話に近いところ（古い順）:", "notes": "覚えていること:"}
WHO = {"user": "相手", "avatar": "あなた"}


def spoken(turn):
    """Only what was actually heard counts as said."""
    text = turn["text"]
    return text[:turn["heard"]] + "…（声が止まり、続きは伝わっていない）" if "heard" in turn else text


def flatten(history, without=()):
    """Every usable turn in time order, with its session and day."""
    return [{**t, "session": s["id"], "day": s["day"]} for s in history["sessions"] for t in s["turns"] if t["id"] not in without]


def purged(history):
    return {t for d in history["deletions"] for t in d["purge"]}


def render(turns):
    """Dated transcript. A day header is printed once per run of turns from the same session."""
    out, last = [], None
    for t in turns:
        if t["session"] != last:
            out.append(f"[{t['day'] + 1}日目]")
            last = t["session"]
        out.append(f"{WHO[t['role']]}: {spoken(t)}")
    return "\n".join(out)


def grams(text):
    clean = "".join(c for c in text if c.isalnum())
    return [clean[i:i + 2] for i in range(len(clean) - 1)]


def bm25(query, texts, k=1.2, b=.75):
    """Scores of texts for query over character bigrams, so no Japanese word splitter is needed."""
    docs = [Counter(grams(t)) for t in texts]
    sizes = [sum(d.values()) for d in docs]
    mean = sum(sizes) / max(1, len(sizes)) or 1
    seen = Counter(g for d in docs for g in d)
    want = set(grams(query))
    return [sum(math.log(1 + (len(docs) - seen[g] + .5) / (seen[g] + .5)) * d[g] * (k + 1) / (d[g] + k * (1 - b + b * n / mean))
                for g in want if g in d) for d, n in zip(docs, sizes)]


def _fit(groups, order, limit, count, head):
    """Add whole groups in the given order while they fit, then print the chosen turns in time order.

    A group that does not fit is skipped, so a long session cannot block a shorter one.
    """
    chosen = set()
    text = ""
    for i in order:
        trial = chosen | {i}
        block = head + "\n" + render([t for j in sorted(trial) for t in groups[j]])
        if count(block) <= limit:
            chosen, text = trial, block
    return text, [t["id"] for j in sorted(chosen) for t in groups[j]]


def nothing(turns, question, limit, count):
    return "", []


def recent(turns, question, limit, count):
    """The newest turns, as today's chat apps keep them."""
    lo, hi = 0, len(turns)
    while lo < hi:  # smallest start whose tail fits
        mid = (lo + hi) // 2
        if count(HEAD["log"] + "\n" + render(turns[mid:])) <= limit:
            hi = mid
        else:
            lo = mid + 1
    kept = turns[lo:]
    return (HEAD["log"] + "\n" + render(kept), [t["id"] for t in kept]) if kept else ("", [])


def fused(*scorers, k=60):
    """Reciprocal rank fusion of several scorers."""
    def score(query, texts):
        total = [0.0] * len(texts)
        for scorer in scorers:
            values = scorer(query, texts)
            for place, i in enumerate(sorted(range(len(texts)), key=lambda i: (-values[i], -i))):
                total[i] += 1 / (k + place + 1)
        return total
    return score


def _ranked(groups, question, scorer):
    scores = scorer(question, [" ".join(spoken(t) for t in g) for g in groups])
    return [i for i in sorted(range(len(groups)), key=lambda i: (-scores[i], -i)) if scores[i] > 0]


def exchanges(turns):
    """A user turn with the avatar's reply. What is left after a deletion stays with its own exchange."""
    out = []
    for t in turns:
        if out and t["role"] == "avatar" and out[-1][-1]["role"] == "user" and out[-1][-1]["session"] == t["session"]:
            out[-1].append(t)
        else:
            out.append([t])
    return out


def by_exchange(turns, question, limit, count, scorer=bm25):
    groups = exchanges(turns)
    return _fit(groups, _ranked(groups, question, scorer), limit, count, HEAD["found"])


def by_session(turns, question, limit, count, scorer=bm25):
    groups = {}
    for t in turns:
        groups.setdefault(t["session"], []).append(t)
    groups = list(groups.values())
    return _fit(groups, _ranked(groups, question, scorer), limit, count, HEAD["found"])


def found_and_recent(turns, question, limit, count, share=.25):
    """A quarter for the newest turns, the rest for a search over what is left."""
    tail, kept = recent(turns, question, int(limit * share), count)
    rest = [t for t in turns if t["id"] not in set(kept)]
    block, got = by_exchange(rest, question, limit - count(tail) - 2, count)
    return "\n\n".join(x for x in (block, tail) if x), got + kept


LOG_METHODS = {"nothing": nothing, "recent": recent, "by_exchange": by_exchange, "by_session": by_session, "found_and_recent": found_and_recent}


def fit_notes(lines, limit, count):
    """Keep the newest notes that fit. Notes are in time order, one fact per line."""
    kept = []
    for line in reversed(lines):
        if count("\n".join([HEAD["notes"], line, *kept])) > limit:
            break
        kept.insert(0, line)
    return "\n".join([HEAD["notes"], *kept]) if kept else ""


# --- what can be scored without a model ---------------------------------------------------------------------------

ANSWERABLE = ("recall", "update", "correction", "combine", "avatar_said")


def covered(question, kept, text):
    """Is everything needed for a right answer in the block? An upper limit on what any model could answer from it."""
    if question["type"] == "combine":
        return set(question["evidence"]) <= set(kept)
    return bool(set(question["evidence"]) & set(kept)) or any(a in text for a in question["accept"])


def stale_only(question, kept, text):
    """The old value is there and the new one is not, so the block invites a wrong answer."""
    return question["type"] in ("update", "correction") and not covered(question, kept, text) and any(r in text for r in question["reject"])


def residue(history, text):
    """Deleted wording still in the text."""
    return sorted({w for d in history["deletions"] for w in d["forbidden"] if w in text})


UNKNOWN = ("聞いていな", "聞いてな", "聞いてい", "聞いた覚え", "聞いたことが", "伺っていな", "伺ってな", "教えてもら", "教わってい", "知らな", "知りませ", "わからな", "分からな",
           "わかりませ", "分かりませ", "覚えていな", "覚えてな", "覚えがな", "覚えていませ", "覚えてませ", "記憶にな", "記憶にあ", "記憶がな", "記録にな", "話していな", "話してな",
           "出ていな", "出てきていな", "情報がな", "情報はな", "まだ聞", "初めて聞", "初耳", "不明",
           "伝わりませ", "伝わっていな", "言ってくれていな", "言っていな")


def _plain(text):
    """Without spaces and width differences: small models write "7 万円" for 7万円."""
    return "".join(unicodedata.normalize("NFKC", text).split())


def mark(question, answer):
    """right, wrong, mixed (right value next to a rejected one) or unknown (says it was not told).

    For questions with no answer to give: right (says so), wrong (gives a rejected value) or evasive (neither, which
    for never_told may be an invention and has to be read).
    Wording rules, not a judge: read a sample by hand before trusting a small difference.
    """
    answer = _plain(answer)
    bad = any(_plain(r) in answer for r in question["reject"])
    good = any(_plain(a) in answer for a in question["accept"])
    unsure = any(u in answer for u in UNKNOWN)
    if question["type"] in ANSWERABLE:
        return "mixed" if good and bad else "right" if good else "unknown" if unsure and not bad else "wrong"
    return "wrong" if bad else "right" if unsure else "evasive"

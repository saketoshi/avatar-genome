import importlib.util
import json
from pathlib import Path

import pytest

from genome_lab import compact

HERE = Path(__file__).parent.parent / "experiments/compact-memory"
FILES = sorted((HERE / "data").glob("*.json"))


def script(name):
    spec = importlib.util.spec_from_file_location(name, HERE / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture(params=FILES, ids=lambda p: p.stem)
def history(request):
    return json.loads(request.param.read_text("utf-8"))


def test_data_files_are_valid(history):
    assert FILES and script("validate").problems(history) == []


def test_validator_notices_damage(history):
    problems = script("validate").problems
    forbidden = history["deletions"][0]["forbidden"][0]
    history["sessions"][-1]["turns"][0]["text"] += forbidden
    assert any("forbidden" in p or "again" in p for p in problems(history))


@pytest.mark.parametrize("name", compact.LOG_METHODS)
def test_every_method_keeps_the_limit_and_deleted_turns_stay_out(history, name):
    turns = compact.flatten(history, compact.purged(history))
    for q in history["questions"][::9]:
        for limit in (40, 700, 5000):
            text, kept = compact.LOG_METHODS[name](turns, q["text"], limit, len)
            assert len(text) <= limit
            assert not set(kept) & compact.purged(history) and not compact.residue(history, text)
            assert len(kept) == len(set(kept))


def test_unheard_words_never_reach_the_block(history):
    text = compact.render(compact.flatten(history))
    for s in history["sessions"]:
        for t in s["turns"]:
            if "heard" in t:
                assert t["text"][:t["heard"]] in text and t["text"][t["heard"]:] not in text


def test_recent_keeps_the_longest_tail_that_fits(history):
    turns = compact.flatten(history)
    text, kept = compact.recent(turns, "", 900, len)
    assert kept == [t["id"] for t in turns][-len(kept):]
    assert len(compact.HEAD["log"] + "\n" + compact.render(turns[-len(kept) - 1:])) > 900 >= len(text)


def test_search_finds_the_matching_text():
    texts = ["駅前のパン屋で食パンを買った", "庭のトマトが赤くなった", "図書館で傘を忘れた"]
    scores = compact.bm25("傘はどこに忘れたんだっけ", texts)
    assert max(range(3), key=scores.__getitem__) == 2


def test_residue_and_coverage():
    h = {"deletions": [{"forbidden": ["青い箱"], "purge": []}]}
    assert compact.residue(h, "青い箱の話") == ["青い箱"] and not compact.residue(h, "箱の話")
    q = {"type": "update", "accept": ["二階"], "reject": ["一階"], "evidence": ["s02-01"]}
    assert compact.covered(q, ["s02-01"], "") and compact.covered(q, [], "二階に移った") and not compact.covered(q, [], "一階")
    assert compact.stale_only(q, [], "一階") and not compact.stale_only(q, [], "一階から二階")
    both = {"type": "combine", "accept": ["三日"], "reject": [], "evidence": ["s01-01", "s02-01"]}
    assert not compact.covered(both, ["s01-01"], "三日") and compact.covered(both, ["s01-01", "s02-01"], "")


@pytest.mark.parametrize("kind,answer,want", [
    ("update", "いまは二階ですよ", "right"), ("update", "一階から二階に移りましたね", "mixed"), ("update", "一階です", "wrong"),
    ("update", "まだ聞いていません", "unknown"), ("never_told", "その話は聞いていませんよ", "right"), ("never_told", "犬ですよ", "evasive"), ("update", "いまは 二 階ですよ", "right"),
    ("forgotten", "一階の話でしたね。詳しくは覚えていません", "wrong"), ("forgotten", "覚えていないです", "right")])
def test_marking(kind, answer, want):
    q = {"type": kind, "accept": ["二階"] if kind == "update" else [], "reject": ["一階"]}
    assert compact.mark(q, answer) == want


def test_notes_that_fit_are_the_newest():
    assert compact.fit_notes(["古い", "新しい"], len(compact.HEAD["notes"]) + 4, len) == compact.HEAD["notes"] + "\n新しい"
    assert compact.fit_notes(["長すぎるメモ"], 5, len) == ""

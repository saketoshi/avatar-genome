import json
from pathlib import Path

import pytest

jsonschema = pytest.importorskip("jsonschema")
ROOT = Path(__file__).parent.parent
SCHEMA = json.loads((ROOT / "schemas/draft/genome-contract.draft-0.schema.json").read_text("utf-8"))
VALID = jsonschema.Draft202012Validator(SCHEMA).is_valid


def fixture(name):
    return json.loads((ROOT / f"fixtures/draft-0/{name}.json").read_text("utf-8"))


@pytest.mark.parametrize("path", sorted((ROOT / "fixtures/draft-0").glob("*.json")), ids=lambda p: p.stem)
def test_fixtures_are_valid(path):
    assert VALID(fixture(path.stem))


def test_a_statement_names_its_speaker():
    memory = fixture("memory")
    memory["provenance"] = {"kind": "stated"}
    assert not VALID(memory)
    memory["provenance"]["speaker"] = "user-1"
    assert VALID(memory)


def test_outcome_status():
    outcome = fixture("outcome")
    assert VALID(outcome | {"status": "unknown"}) and not VALID(outcome | {"status": "maybe"})
    for status in ("denied", "unknown"):
        assert not VALID(outcome | {"status": status, "effect_id": None})

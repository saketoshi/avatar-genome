import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT / "src"))


@pytest.fixture(scope="session")
def pilot():
    return {n: json.loads((ROOT / "experiments/pilot" / f"{n}.json").read_text("utf-8")) for n in ("scenes", "events", "personas", "keys")}

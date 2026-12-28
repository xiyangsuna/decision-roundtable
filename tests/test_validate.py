import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

from validate import validate  # noqa: E402


def test_repo_structure_valid():
    assert validate() == []


def test_missing_skill_reported(tmp_path):
    errors = validate(tmp_path)
    assert errors and "missing" in errors[0]

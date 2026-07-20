from pathlib import Path

from yqp.governance.transition import validate_repository_structure


def test_standard_repository_structure_exists() -> None:
    repository_root = Path(__file__).resolve().parents[2]
    result = validate_repository_structure(repository_root)

    assert result["repository_foundation"] is True
    assert "src/yqp" in result["required_directories"]
    assert "tests/contract" in result["required_directories"]
    assert result["missing_directories"] == ()

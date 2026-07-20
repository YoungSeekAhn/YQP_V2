from pathlib import Path

from yqp.governance.transition import validate_task_200_entry


def test_task_200_entry_structure_and_limitation_preservation() -> None:
    repository_root = Path(__file__).resolve().parents[2]
    result = validate_task_200_entry(repository_root)
    assert result.missing_files == ()
    assert result.preserved_task_118_status is True
    assert result.ready is True

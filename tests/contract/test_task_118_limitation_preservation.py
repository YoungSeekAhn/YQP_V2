from pathlib import Path

from yqp.governance.transition import validate_task_118_limitation


def test_task_118_limitation_is_preserved() -> None:
    repository_root = Path(__file__).resolve().parents[2]
    result = validate_task_118_limitation(repository_root)

    assert result["preserved"] is True
    assert result["status"] == "BLOCKED_TEMPORAL_ALIGNMENT"

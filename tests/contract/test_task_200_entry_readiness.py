from pathlib import Path

from yqp.governance.transition import evaluate_task_200_entry_readiness


def test_task_200_architecture_entry_is_ready() -> None:
    repository_root = Path(__file__).resolve().parents[2]
    result = evaluate_task_200_entry_readiness(repository_root)

    assert result["ready"] is True
    assert result["task_200_architecture_entry"] == "READY"
    assert result["operational_model_approval"] == "BLOCKED"

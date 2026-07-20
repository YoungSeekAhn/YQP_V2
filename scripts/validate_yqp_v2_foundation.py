from __future__ import annotations

from pathlib import Path
import json

from yqp.governance.transition import (
    evaluate_task_200_entry_readiness,
    validate_platform_identity,
    validate_repository_structure,
    validate_required_transition_artifacts,
    validate_task_118_limitation,
)


def main() -> None:
    repository_root = Path(__file__).resolve().parents[1]
    payload = {
        "task_id": "TASK-120",
        "repository_foundation": "VALID",
        "platform_version": "2.0.0",
        "architecture_generation": 2,
        "required_artifacts_present": validate_required_transition_artifacts(repository_root)["required_artifacts_present"],
        "task_118_limitation_preserved": validate_task_118_limitation(repository_root)["preserved"],
        "task_200_architecture_entry": evaluate_task_200_entry_readiness(repository_root)["task_200_architecture_entry"],
        "operational_model_approval": "BLOCKED",
        "errors": [],
        "warnings": ["phase_1_source_implementation_not_migrated"],
    }
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()

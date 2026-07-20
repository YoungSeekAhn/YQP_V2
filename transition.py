from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml


@dataclass(frozen=True)
class EntryGateResult:
    ready: bool
    missing_files: tuple[str, ...]
    preserved_task_118_status: bool


def validate_task_200_entry(repository_root: Path) -> EntryGateResult:
    required_files = (
        "docs/architecture/YQP_V2_PROJECT_CHARTER.md",
        "docs/architecture/YQP_V2_ARCHITECTURE_VISION.md",
        "docs/architecture/YQP_V2_PHASE_ROADMAP.md",
        "registry/artifacts/YQP_V2_ARTIFACT_ADOPTION_REGISTER.yaml",
        "migrations/PHASE1_SOURCE_TARGET_MANIFEST.yaml",
        "contracts/governance/YQP_V2_ENTRY_GATE_CHECKLIST.yaml",
    )
    missing = tuple(path for path in required_files if not (repository_root / path).is_file())

    register_path = repository_root / "registry/artifacts/YQP_V2_ARTIFACT_ADOPTION_REGISTER.yaml"
    preserved = False
    if register_path.is_file():
        payload: dict[str, Any] = yaml.safe_load(register_path.read_text(encoding="utf-8"))
        task_118 = next(
            (item for item in payload.get("artifacts", []) if item.get("artifact_id") == "TASK-118"),
            {},
        )
        preserved = task_118.get("operational_status") == "BLOCKED_TEMPORAL_ALIGNMENT"

    return EntryGateResult(
        ready=not missing and preserved,
        missing_files=missing,
        preserved_task_118_status=preserved,
    )

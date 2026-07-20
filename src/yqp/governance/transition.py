from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml


def validate_repository_structure(repository_root: Path) -> dict[str, Any]:
    required_directories = (
        "src/yqp",
        "src/yqp/governance",
        "scripts",
        "tests/contract",
        "tests/acceptance",
        "docs/architecture",
        "registry/artifacts",
        "migrations",
        "reports/workspace",
        "legacy_reference",
    )
    missing = tuple(path for path in required_directories if not (repository_root / path).is_dir())
    return {
        "repository_foundation": not missing,
        "required_directories": required_directories,
        "missing_directories": missing,
    }


def validate_required_transition_artifacts(repository_root: Path) -> dict[str, Any]:
    required_files = (
        "README.md",
        "YQP_V2_PROJECT_CHARTER.md",
        "YQP_V2_ARCHITECTURE_VISION.md",
        "YQP_V2_PHASE_ROADMAP.md",
        "YQP_V2_VERSIONING_POLICY.md",
        "YQP_V2_ARTIFACT_ADOPTION_REGISTER.yaml",
        "YQP_V2_TASK_PHASE_MAPPING.yaml",
        "PHASE1_ARTIFACT_MIGRATION_PLAN.md",
        "PHASE1_SOURCE_TARGET_MANIFEST.yaml",
        "YQP_V2_ENTRY_GATE_CHECKLIST.yaml",
    )
    missing = tuple(path for path in required_files if not (repository_root / path).is_file())
    return {
        "required_artifacts_present": not missing,
        "missing_artifacts": missing,
    }


def validate_platform_identity(repository_root: Path) -> dict[str, Any]:
    pyproject_path = repository_root / "pyproject.toml"
    platform_version = "2.0.0"
    architecture_generation = 2
    if not pyproject_path.is_file():
        return {
            "identity_valid": False,
            "platform_version": None,
            "architecture_generation": None,
        }
    content = pyproject_path.read_text(encoding="utf-8")
    version_declared = "version = \"2.0.0\"" in content
    identity_valid = version_declared and "requires-python" in content
    return {
        "identity_valid": identity_valid,
        "platform_version": platform_version if version_declared else None,
        "architecture_generation": architecture_generation,
    }


def validate_task_118_limitation(repository_root: Path) -> dict[str, Any]:
    register_path = repository_root / "YQP_V2_ARTIFACT_ADOPTION_REGISTER.yaml"
    if not register_path.is_file():
        return {"preserved": False, "status": None}
    payload: dict[str, Any] = yaml.safe_load(register_path.read_text(encoding="utf-8")) or {}
    target = next(
        (item for item in payload.get("artifacts", []) if item.get("artifact_id") == "TASK-118"),
        {},
    )
    status = target.get("operational_status")
    return {"preserved": status == "BLOCKED_TEMPORAL_ALIGNMENT", "status": status}


def evaluate_task_200_entry_readiness(repository_root: Path) -> dict[str, Any]:
    structure = validate_repository_structure(repository_root)
    artifacts = validate_required_transition_artifacts(repository_root)
    task_118 = validate_task_118_limitation(repository_root)
    ready = structure["repository_foundation"] and artifacts["required_artifacts_present"] and task_118["preserved"]
    return {
        "ready": ready,
        "task_200_architecture_entry": "READY" if ready else "BLOCKED",
        "operational_model_approval": "BLOCKED",
        "repository_foundation": structure["repository_foundation"],
        "required_artifacts_present": artifacts["required_artifacts_present"],
        "task_118_limitation_preserved": task_118["preserved"],
    }

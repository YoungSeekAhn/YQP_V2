from pathlib import Path

from yqp.governance.transition import validate_platform_identity


def test_platform_identity_is_declared_as_v2() -> None:
    repository_root = Path(__file__).resolve().parents[2]
    result = validate_platform_identity(repository_root)

    assert result["platform_version"] == "2.0.0"
    assert result["architecture_generation"] == 2
    assert result["identity_valid"] is True

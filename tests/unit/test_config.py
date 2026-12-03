import pytest
from pydantic import ValidationError

from voyentra_api.core.config import Settings


def test_development_environment_is_valid() -> None:
    settings = Settings(_env_file=None, environment="development")

    assert settings.is_development
    assert not settings.is_production
    assert not settings.is_test


def test_production_environment_is_valid() -> None:
    settings = Settings(_env_file=None, environment="production")

    assert settings.is_production
    assert not settings.debug


def test_test_environment_is_valid() -> None:
    settings = Settings(_env_file=None, environment="test")

    assert settings.is_test


def test_environment_is_required(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("VOYENTRA_ENV", raising=False)
    with pytest.raises(ValidationError):
        Settings(_env_file=None)


def test_invalid_environment_is_rejected() -> None:
    with pytest.raises(ValidationError):
        Settings(_env_file=None, environment="staging")


def test_production_debug_mode_is_rejected() -> None:
    with pytest.raises(ValidationError):
        Settings(_env_file=None, environment="production", debug=True)


def test_production_debug_disabled_is_accepted() -> None:
    settings = Settings(
        _env_file=None,
        environment="production",
        debug=False,
    )

    assert settings.is_production
    assert not settings.debug

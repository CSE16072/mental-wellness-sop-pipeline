
import pytest

from providers.factory import get_provider
from providers.mock_provider import MockProvider


def test_factory_returns_mock_provider(monkeypatch):
    monkeypatch.setenv("LLM_PROVIDER", "mock")

    provider = get_provider()

    assert isinstance(provider, MockProvider)


def test_factory_rejects_unknown_provider(monkeypatch):
    monkeypatch.setenv("LLM_PROVIDER", "unknown")

    with pytest.raises(ValueError):
        get_provider()

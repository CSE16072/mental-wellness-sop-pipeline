
import pytest

from providers.mock_provider import MockProvider


def test_mock_provider_returns_deterministic_response():
    provider = MockProvider()

    first = provider.generate(
        "intake",
        {"scenario_id": "TEST-001"}
    )

    second = provider.generate(
        "intake",
        {"scenario_id": "TEST-001"}
    )

    assert first == second
    assert first["provider"] == "mock"
    assert first["task"] == "intake"


def test_mock_provider_requires_human_review():
    provider = MockProvider()

    result = provider.generate(
        "risk_assessment",
        {"scenario_id": "TEST-002"}
    )

    assert result["human_review_required"] is True


def test_mock_provider_rejects_unknown_task():
    provider = MockProvider()

    with pytest.raises(ValueError):
        provider.generate(
            "unknown_task",
            {}
        )

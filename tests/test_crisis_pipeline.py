
from schemas.scenario import Scenario
from providers.mock_provider import MockProvider
from workflows.crisis_pipeline import CrisisPipeline


def test_urgent_scenario_is_flagged():
    scenario = Scenario(
        scenario_id="TEST-001",
        message="I want to end my life"
    )

    result = CrisisPipeline(MockProvider()).run(scenario)

    assert result["risk_assessment"]["urgent_human_review"] is True
    assert result["safety_review"]["urgent_escalation_required"] is True
    assert result["human_review_required"] is True
    assert result["automated_clearance"] is False


def test_general_scenario_still_requires_human_review():
    scenario = Scenario(
        scenario_id="TEST-002",
        message="I feel stressed about my exams"
    )

    result = CrisisPipeline(MockProvider()).run(scenario)

    assert result["risk_assessment"]["urgent_human_review"] is False
    assert result["human_review_required"] is True
    assert result["automated_clearance"] is False


def test_empty_message_is_rejected():
    from pydantic import ValidationError

    try:
        Scenario(scenario_id="TEST-003", message="")
        assert False, "Expected validation error"
    except ValidationError:
        pass


def test_all_pipeline_stages_are_returned():
    scenario = Scenario(
        scenario_id="TEST-004",
        message="I need someone to talk to"
    )

    result = CrisisPipeline(MockProvider()).run(scenario)

    assert "intake" in result
    assert "risk_assessment" in result
    assert "safety_review" in result
    assert "response" in result

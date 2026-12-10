
from schemas.scenario import Scenario


class IntakeAgent:
    def __init__(self, provider):
        self.provider = provider

    def run(self, scenario: Scenario) -> dict:
        result = self.provider.generate(
            "intake",
            {
                "scenario_id": scenario.scenario_id,
                "message": scenario.message,
                "source": scenario.source,
                "consent_to_contact": scenario.consent_to_contact,
                "location_known": scenario.location_known,
            },
        )

        return {
            "agent": "intake",
            "input_valid": True,
            "scenario_id": scenario.scenario_id,
            "provider_result": result,
            "human_review_required": True,
        }

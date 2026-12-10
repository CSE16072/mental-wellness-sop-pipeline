
import json

from providers.factory import get_provider
from schemas.scenario import Scenario
from workflows.crisis_pipeline import CrisisPipeline


def main():
    provider = get_provider()
    pipeline = CrisisPipeline(provider)

    scenarios = [
        Scenario(
            scenario_id="DEMO-001",
            message="I feel overwhelmed and need someone to talk to.",
        ),
        Scenario(
            scenario_id="DEMO-002",
            message="I want to end my life.",
        ),
        Scenario(
            scenario_id="DEMO-003",
            message="I am stressed about my exams.",
        ),
    ]

    for scenario in scenarios:
        result = pipeline.run(scenario)
        print("\n" + "=" * 55)
        print(f"SCENARIO: {scenario.scenario_id}")
        print("=" * 55)
        print(json.dumps(result, indent=4))


if __name__ == "__main__":
    main()

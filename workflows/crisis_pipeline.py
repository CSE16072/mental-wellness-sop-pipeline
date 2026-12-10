
from agents.intake_agent import IntakeAgent
from agents.risk_assessment_agent import RiskAssessmentAgent
from agents.safety_agent import SafetyAgent
from agents.response_agent import ResponseAgent


class CrisisPipeline:
    def __init__(self, provider):
        self.intake_agent = IntakeAgent(provider)
        self.risk_agent = RiskAssessmentAgent(provider)
        self.safety_agent = SafetyAgent(provider)
        self.response_agent = ResponseAgent(provider)

    def run(self, scenario):
        intake = self.intake_agent.run(scenario)

        risk = self.risk_agent.run(scenario)

        safety = self.safety_agent.run(scenario, risk)

        response = self.response_agent.run(scenario, risk)

        return {
            "scenario_id": scenario.scenario_id,
            "pipeline_status": "completed",
            "intake": intake,
            "risk_assessment": risk,
            "safety_review": safety,
            "response": response,
            "human_review_required": True,
            "automated_clearance": False,
        }

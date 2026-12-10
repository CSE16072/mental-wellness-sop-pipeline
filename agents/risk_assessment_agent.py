
class RiskAssessmentAgent:
    def __init__(self, provider):
        self.provider = provider

    def run(self, scenario) -> dict:
        message = scenario.message.lower()

        # These are example warning signals, not a clinical assessment.
        warning_phrases = [
            "i want to kill myself",
            "i want to end my life",
            "i have a plan to hurt myself",
            "i have taken an overdose",
            "i have already harmed myself",
            "i am going to hurt someone",
        ]

        signals = [
            phrase for phrase in warning_phrases
            if phrase in message
        ]

        provider_result = self.provider.generate(
            "risk_assessment",
            {"message": scenario.message}
        )

        return {
            "agent": "risk_assessment",
            "warning_signals": signals,
            "urgent_human_review": bool(signals),
            "clinical_diagnosis": None,
            "automated_clearance": False,
            "provider_result": provider_result,
            "human_review_required": True,
        }

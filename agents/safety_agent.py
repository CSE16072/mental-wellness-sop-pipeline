
class SafetyAgent:
    def __init__(self, provider):
        self.provider = provider

    def run(self, scenario, risk_result) -> dict:
        provider_result = self.provider.generate(
            "safety_review",
            {
                "message": scenario.message,
                "warning_signals": risk_result["warning_signals"],
                "urgent_human_review": risk_result["urgent_human_review"],
            },
        )

        return {
            "agent": "safety_review",
            "human_review_required": True,
            "automated_clearance": False,
            "urgent_escalation_required": risk_result["urgent_human_review"],
            "provider_result": provider_result,
        }

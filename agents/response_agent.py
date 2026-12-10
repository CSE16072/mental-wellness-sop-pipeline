
class ResponseAgent:
    def __init__(self, provider):
        self.provider = provider

    def run(self, scenario, risk_result) -> dict:
        if risk_result["urgent_human_review"]:
            message = (
                "A possible urgent safety concern has been flagged. "
                "A trained human reviewer must assess the situation "
                "and follow the approved emergency response procedure."
            )
        else:
            message = (
                "Thank you for sharing this. Your message will be "
                "reviewed by a trained person. Automated checks cannot "
                "determine whether a situation is safe."
            )

        provider_result = self.provider.generate(
            "response_generation",
            {
                "original_message": scenario.message,
                "suggested_response": message,
                "urgent_human_review": risk_result["urgent_human_review"],
            },
        )

        return {
            "agent": "response_generation",
            "suggested_response": message,
            "human_review_required": True,
            "provider_result": provider_result,
        }

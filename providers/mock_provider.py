
from typing import Any

from providers.base import BaseProvider


class MockProvider(BaseProvider):
    """
    Deterministic offline provider.

    This provider does not make clinical or crisis-risk decisions.
    It returns predictable responses for development and testing.
    """

    def generate(
        self,
        task: str,
        context: dict[str, Any]
    ) -> dict[str, Any]:

        supported_tasks = {
            "intake",
            "risk_assessment",
            "safety_review",
            "response_generation",
        }

        if task not in supported_tasks:
            raise ValueError(f"Unsupported task: {task}")

        return {
            "provider": "mock",
            "task": task,
            "status": "mock_response",
            "input_received": bool(context),
            "message": (
                f"Deterministic mock response generated for {task}."
            ),
            "human_review_required": True,
        }

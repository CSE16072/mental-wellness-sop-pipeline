
import json
import os
from typing import Any

from google import genai
from providers.base import BaseProvider


class GeminiProvider(BaseProvider):
    """Google Gemini LLM provider."""

    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("GEMINI_API_KEY is missing.")

        self.client = genai.Client(api_key=api_key)
        self.model = os.getenv(
            "GEMINI_MODEL",
            "gemini-2.5-flash"
        )

    def generate(
        self,
        task: str,
        context: dict[str, Any]
    ) -> dict[str, Any]:

        prompt = f"""
        You are a component in a safety-oriented
        mental wellness SOP pipeline.

        Task: {task}

        Input:
        {json.dumps(context, indent=2)}

        Rules:
        - Do not diagnose mental health conditions.
        - Do not make unsupported risk predictions.
        - Do not replace trained human professionals.
        - Flag uncertainty and recommend human review.
        - Return valid JSON only.

        Return a JSON object with:
        summary, concerns, recommended_action,
        human_review_required.
        """

        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
            config={
                "response_mime_type": "application/json"
            }
        )

        try:
            result = json.loads(response.text)
        except (json.JSONDecodeError, TypeError) as exc:
            raise ValueError(
                "Gemini returned invalid JSON."
            ) from exc

        if not isinstance(result, dict):
            raise ValueError("Expected a JSON object.")

        result["provider"] = "gemini"
        result["task"] = task

        return result

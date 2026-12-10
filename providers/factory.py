
import os

from dotenv import load_dotenv

from providers.mock_provider import MockProvider
from providers.gemini_provider import GeminiProvider


def get_provider():
    load_dotenv()

    provider_name = os.getenv(
        "LLM_PROVIDER", "mock"
    ).lower()

    if provider_name == "mock":
        return MockProvider()

    if provider_name == "gemini":
        return GeminiProvider()

    raise ValueError(
        f"Unsupported LLM provider: {provider_name}"
    )

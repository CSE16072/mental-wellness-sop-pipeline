
from abc import ABC, abstractmethod
from typing import Any


class BaseProvider(ABC):
    """Common interface for all LLM providers."""

    @abstractmethod
    def generate(
        self,
        task: str,
        context: dict[str, Any]
    ) -> dict[str, Any]:
        """
        Generate a structured response.

        Args:
            task: Name of the operation.
            context: Input data for the operation.

        Returns:
            Structured dictionary response.
        """
        pass

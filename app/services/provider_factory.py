
import os

from app.services.ai_service import GroqService
from app.services.gemini_service import GeminiService


def get_ai_service(provider: str = None):
    """Return the selected AI service."""

    if provider is None:
        provider = os.getenv("AI_PROVIDER", "groq")

    provider = provider.strip().lower()

    if provider == "groq":
        return GroqService()

    elif provider == "gemini":
        return GeminiService()

    else:
        raise ValueError(
            f"Unsupported AI provider: {provider}"
        )

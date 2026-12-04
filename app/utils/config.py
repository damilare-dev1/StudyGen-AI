import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Retrieve API keys
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Select the AI provider
AI_PROVIDER = os.getenv("AI_PROVIDER", "groq").lower()


def get_api_key(provider: str) -> str:
    """Retrieve the API key for the selected AI provider."""

    if provider == "groq":
        api_key = GROQ_API_KEY

    elif provider == "gemini":
        api_key = GEMINI_API_KEY

    else:
        raise ValueError(f"Unsupported AI provider: {provider}")

    if not api_key:
        raise ValueError(f"API key for {provider} is missing.")

    return api_key

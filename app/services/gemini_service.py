
import os

from google import genai
from google.genai import types

from app.utils.config import get_api_key


class GeminiService:
    """Handles communication with the Google Gemini API."""

    def __init__(self):
        self.client = genai.Client(
            api_key=get_api_key("gemini")
        )

        self.model = os.getenv(
            "GEMINI_MODEL",
            "gemini-3.8-flash"
        )

    def generate_response(self, prompt: str) -> str:
        """Generate an AI response using Gemini."""

        if not prompt.strip():
            raise ValueError("Prompt cannot be empty.")

        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction=(
                    "You are StudyGen-AI, an educational "
                    "assistant. Explain concepts clearly, "
                    "accurately, and step by step."
                ),
                max_output_tokens=1500
            )
        )

        if not response.text:
            raise RuntimeError("Gemini returned an empty response.")

        return response.text

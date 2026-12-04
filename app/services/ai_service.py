from groq import Groq

from app.utils.config import get_api_key
import os

class GroqService:
    """Handles communication with the Groq AI API."""

    def __init__(self):
        self.client = Groq(
            api_key=get_api_key("groq")
        )

        self.model = os.getenv(
            "GROQ_MODEL",
            "openai/gpt-oss-20b"
        )

    def generate_response(self, prompt: str) -> str:
        """Generate an AI response from a user prompt."""

        if not prompt.strip():
            raise ValueError("Prompt cannot be empty.")

        completion = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are StudyGen-AI, an educational "
                        "assistant. Explain concepts clearly, "
                        "accurately, and step by step."
                    )
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            max_completion_tokens=1500
        )

        return completion.choices[0].message.content
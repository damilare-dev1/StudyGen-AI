
from app.services.gemini_service import GeminiService


def main():
    print("Initializing StudyGen-AI with Gemini...")

    ai = GeminiService()

    prompt = (
        "Explain what an API is to a beginner. "
        "Use a simple real-world example."
    )

    print("\nSending prompt to Gemini...\n")

    response = ai.generate_response(prompt)

    print("=" * 50)
    print("STUDYGEN-AI GEMINI RESPONSE")
    print("=" * 50)

    print(response)

    print("\nGemini generation completed successfully!")


if __name__ == "__main__":
    main()

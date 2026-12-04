
from app.services.ai_service import GroqService


def main():
    print("Initializing StudyGen-AI...")

    ai = GroqService()

    prompt = "Explain what an API is to a beginner using a simple real-world example."

    print("\nSending prompt to Groq...\n")

    response = ai.generate_response(prompt)

    print("=" * 50)
    print("STUDYGEN-AI RESPONSE")
    print("=" * 50)

    print(response)

    print("\n" + "=" * 50)
    print("AI generation completed successfully!")


if __name__ == "__main__":
    main()

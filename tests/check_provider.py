
from app.services.provider_factory import get_ai_service


def main():

    for provider in ["groq", "gemini"]:

        ai = get_ai_service(provider)

        print(
            f"{provider.upper()}: "
            f"{ai.__class__.__name__}"
        )


if __name__ == "__main__":
    main()

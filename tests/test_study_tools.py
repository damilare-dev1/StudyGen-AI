
import pytest

from app.services.study_tools import generate_explanation
from app.services.provider_factory import get_ai_service

from app.services.study_tools import (
    generate_explanation,
    generate_study_notes,
    summarize_text,
    generate_quiz
)

def test_empty_topic():
    ai = get_ai_service("groq")

    with pytest.raises(ValueError):
        generate_explanation(ai, "")


def test_generate_explanation():
    ai = get_ai_service("groq")

    response = generate_explanation(
        ai_service=ai,
        topic="Python functions",
        difficulty="Beginner"
    )

    assert isinstance(response, str)
    assert len(response.strip()) > 0

    print(response)


from app.services.study_tools import generate_study_notes


def test_generate_study_notes():

    ai = get_ai_service("groq")

    response = generate_study_notes(
        ai_service=ai,
        topic="Python Dictionaries",
        detail_level="Comprehensive"
    )

    assert isinstance(response, str)
    assert len(response.strip()) > 0

    print("\nGENERATED STUDY NOTES\n")
    print(response)

def test_summarize_text():

    ai = get_ai_service("groq")

    sample_text = """
    Python is a high-level, interpreted programming language.
    It was created by Guido van Rossum and first released in 1991.

    Python is widely used in web development, data science,
    artificial intelligence, automation, and software development.

    One of Python's major advantages is its readable syntax.
    It also has a large standard library and a strong developer
    community.
    """

    summary = summarize_text(
        ai_service=ai,
        text=sample_text,
        summary_length="Short"
    )

    assert isinstance(summary, str)
    assert len(summary.strip()) > 0

    print("\nGENERATED SUMMARY\n")
    print(summary)

def test_generate_quiz():

    ai = get_ai_service("groq")

    quiz = generate_quiz(
        ai_service=ai,
        topic="Python Functions",
        number_of_questions=5,
        difficulty="Beginner"
    )

    assert isinstance(quiz, str)
    assert len(quiz.strip()) > 0

    print("\nGENERATED QUIZ\n")
    print(quiz)

def test_empty_quiz_topic():

    with pytest.raises(ValueError):
        generate_quiz(
            ai_service=None,
            topic=""
        )


def test_invalid_quiz_question_count():

    with pytest.raises(ValueError):
        generate_quiz(
            ai_service=None,
            topic="Python",
            number_of_questions=25
        )
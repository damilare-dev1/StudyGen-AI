
def generate_explanation(
    ai_service,
    topic: str,
    difficulty: str = "Beginner"
) -> str:
    """
    Generate a structured explanation of a study topic.
    """

    if not topic.strip():
        raise ValueError("Study topic cannot be empty.")

    prompt = f"""
    You are StudyGen-AI, an expert educational tutor.

    Explain the following topic:

    TOPIC: {topic}

    DIFFICULTY LEVEL: {difficulty}

    Follow these instructions:

    1. Start with a clear definition.
    2. Explain the concept step by step.
    3. Use simple, beginner-friendly language.
    4. Include practical examples.
    5. Include relevant code examples where appropriate.
    6. Explain the code line by line where applicable.
    7. Highlight important points to remember.
    8. End with a short knowledge check.

    Use clear headings and well-structured Markdown.

    Ensure the explanation is accurate and educational.
    """

    response = ai_service.generate_response(prompt)

    return response


def generate_study_notes(
    ai_service,
    topic: str,
    detail_level: str = "Comprehensive"
) -> str:
    """
    Generate structured revision notes for a study topic.
    """

    if not topic.strip():
        raise ValueError("Study topic cannot be empty.")

    prompt = f"""
    You are StudyGen-AI, an expert academic tutor.

    Generate structured study notes on:

    TOPIC: {topic}

    DETAIL LEVEL: {detail_level}

    Organize the notes using these sections:

    1. Topic Overview
    2. Important Definitions
    3. Core Concepts
    4. Syntax and Rules (where applicable)
    5. Practical Examples
    6. Common Mistakes
    7. Key Points to Remember
    8. Revision Questions

    Requirements:

    - Use clear headings and subheadings.
    - Explain technical terms.
    - Use bullet points where appropriate.
    - Include practical examples.
    - Use tables when they improve understanding.
    - Avoid unnecessary repetition.
    - Ensure technical accuracy.

    Make the notes suitable for academic revision.
    """

    response = ai_service.generate_response(prompt)

    return response

def summarize_text(
    ai_service,
    text: str,
    summary_length: str = "Medium"
) -> str:
    """
    Summarize a given text while preserving its key information.
    """

    if not text.strip():
        raise ValueError("Text to summarize cannot be empty.")

    prompt = f"""
    You are StudyGen-AI, an expert academic summarization assistant.

    Summarize the following text:

    TEXT:
    {text}

    SUMMARY LENGTH:
    {summary_length}

    Instructions:

    1. Identify the central idea of the text.
    2. Extract the most important information.
    3. Preserve important facts, definitions, and terminology.
    4. Remove unnecessary repetition and irrelevant details.
    5. Use clear and understandable language.
    6. Organize the summary with headings and bullet points where appropriate.
    7. Do not introduce information that is absent from the original text.
    8. Ensure the summary is shorter than the original text.

    Produce an accurate academic summary.
    """

    response = ai_service.generate_response(prompt)

    return response

def generate_quiz(
    ai_service,
    topic: str,
    number_of_questions: int = 5,
    difficulty: str = "Beginner"
) -> str:
    """
    Generate multiple-choice quiz questions on a study topic.
    """

    if not topic.strip():
        raise ValueError("Quiz topic cannot be empty.")

    if number_of_questions < 1 or number_of_questions > 20:
        raise ValueError(
            "Number of questions must be between 1 and 20."
        )

    prompt = f"""
    You are StudyGen-AI, an expert educational assessment assistant.

    Generate a multiple-choice quiz on:

    TOPIC: {topic}

    NUMBER OF QUESTIONS: {number_of_questions}

    DIFFICULTY: {difficulty}

    Instructions:

    1. Generate exactly the requested number of questions.
    2. Give each question four options: A, B, C, and D.
    3. Ensure only one option is correct.
    4. Clearly identify the correct answer.
    5. Explain why the answer is correct.
    6. Make questions relevant to the specified topic.
    7. Avoid ambiguous questions.
    8. Use clear and understandable language.

    Format the quiz using Markdown.

    End with a short performance guide explaining how
    students can use their results to improve.

    Ensure all answers are technically accurate.
    """

    response = ai_service.generate_response(prompt)

    return response
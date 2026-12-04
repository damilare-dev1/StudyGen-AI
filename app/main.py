import streamlit as st

from app.services.provider_factory import get_ai_service

from app.services.study_tools import (
    generate_explanation,
    generate_study_notes,
    summarize_text,
    generate_quiz
)


# Page configuration
st.set_page_config(
    page_title="StudyGen-AI",
    page_icon="📚",
    layout="centered"
)


# Application heading
st.title("📚 StudyGen-AI")

st.write(
    "Your personal AI-powered study assistant. "
    "Learn concepts, create revision notes, "
    "summarize materials, and test your knowledge."
)

st.divider()


# AI provider selection
st.subheader("AI Configuration")

provider = st.selectbox(
    "Choose your AI provider",
    options=["groq", "gemini"],
    format_func=lambda x: x.capitalize()
)


st.divider()


# Study tool selection
st.subheader("Choose a Study Tool")

study_tool = st.selectbox(
    "What would you like to do?",
    options=[
        "Explanation Generator",
        "Study Notes Generator",
        "Text Summarizer",
        "Quiz Generator"
    ]
)


# Input configuration
st.subheader("Study Input")

if study_tool == "Text Summarizer":

    user_input = st.text_area(
        "Paste the text you want to summarize:",
        height=250,
        placeholder="Paste your lecture notes or study material here..."
    )

else:

    user_input = st.text_input(
        "Enter your study topic:",
        placeholder="Example: Python Functions"
    )


# Additional settings
difficulty = "Beginner"

if study_tool in [
    "Explanation Generator",
    "Quiz Generator"
]:

    difficulty = st.selectbox(
        "Difficulty Level",
        options=["Beginner", "Intermediate", "Advanced"]
    )


if study_tool == "Study Notes Generator":

    detail_level = st.selectbox(
        "Notes Detail Level",
        options=["Brief", "Moderate", "Comprehensive"]
    )


if study_tool == "Text Summarizer":

    summary_length = st.selectbox(
        "Summary Length",
        options=["Short", "Medium", "Detailed"]
    )


if study_tool == "Quiz Generator":

    number_of_questions = st.slider(
        "Number of Questions",
        min_value=1,
        max_value=20,
        value=5
    )


st.divider()


# Generate study content
if st.button("Generate", type="primary"):

    if not user_input.strip():

        st.warning("Please provide the required input.")

    else:

        try:

            with st.spinner("StudyGen-AI is working..."):

                ai = get_ai_service(provider)

                if study_tool == "Explanation Generator":

                    response = generate_explanation(
                        ai_service=ai,
                        topic=user_input,
                        difficulty=difficulty
                    )

                elif study_tool == "Study Notes Generator":

                    response = generate_study_notes(
                        ai_service=ai,
                        topic=user_input,
                        detail_level=detail_level
                    )

                elif study_tool == "Text Summarizer":

                    response = summarize_text(
                        ai_service=ai,
                        text=user_input,
                        summary_length=summary_length
                    )

                elif study_tool == "Quiz Generator":

                    response = generate_quiz(
                        ai_service=ai,
                        topic=user_input,
                        number_of_questions=number_of_questions,
                        difficulty=difficulty
                    )

            st.session_state["study_result"] = response
            st.session_state["result_tool"] = study_tool

            st.success("Content generated successfully!")

        except Exception as error:

            st.error(f"Something went wrong: {error}")


# Display generated content
if (
    "study_result" in st.session_state
    and st.session_state.get("result_tool") == study_tool
):

    st.divider()

    st.subheader("Your Generated Content")

    st.markdown(st.session_state["study_result"])


st.divider()

st.caption(
    "StudyGen-AI | Powered by Groq and Google Gemini"
)
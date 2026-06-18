from modules.pdf_reader import extract_text
import os
from modules.summarizer import generate_summary
from modules.explainer import explain_topic
from modules.quiz_generator import generate_quiz
from modules.flashcard_generator import generate_flashcards
from modules.rag import (
    create_vector_store,
    search_chunks,
    answer_question
)
from database import (
    create_tables,
    save_score,
    get_scores
)

create_tables()

from modules.auth import (
    register_user,
    login_user
)

import streamlit as st

st.set_page_config(
    page_title="AI Study Buddy",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 AI Powered Study Buddy")

menu = st.sidebar.selectbox(
    "Select Module",
    [
        "Dashboard",
        "Register",
        "Login",
        "Upload Notes",
        "Summarize",
        "Explain Topic",
        "Quiz",
        "Flashcards",
        "Ask PDF",
        "Progress"
    ]
)

# Dashboard Page
if menu == "Dashboard":

    st.header("📚 Student Dashboard")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Notes Uploaded", "0")

    with col2:
        st.metric("Quizzes Taken", "0")

    with col3:
        st.metric("Average Score", "0%")

    st.markdown("---")

    st.subheader("🚀 Features")

    st.write("✅ Upload Notes")
    st.write("✅ AI Summarization")
    st.write("✅ AI Concept Explanation")
    st.write("✅ Quiz Generation")
    st.write("✅ Flashcard Generation")
    st.write("✅ PDF Question Answering")

elif menu == "Upload Notes":

    st.header("📄 Upload Study Notes")

    uploaded_file = st.file_uploader(
        "Upload PDF File",
        type=["pdf"]
    )

    if uploaded_file is not None:

        os.makedirs("uploads", exist_ok=True)

        file_path = os.path.join(
            "uploads",
            uploaded_file.name
        )

        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

        st.success("PDF Uploaded Successfully!")

        text = extract_text(uploaded_file)

        st.subheader("Extracted Text")

        st.text_area(
            "Content",
            text,
            height=300
        )

elif menu == "Summarize":

    st.header("📝 Notes Summarizer")

    uploaded_file = st.file_uploader(
        "Upload PDF",
        type=["pdf"]
    )

    if uploaded_file:

        text = extract_text(uploaded_file)

        if st.button("Generate Summary"):

            with st.spinner("Generating Summary..."):

                summary = generate_summary(text)

            st.subheader("Summary")

            st.write(summary)

elif menu == "Explain Topic":

    st.header("🎓 AI Concept Explainer")

    topic = st.text_input(
        "Enter a Topic"
    )

    if st.button("Explain"):

        if topic:

            with st.spinner("Generating Explanation..."):

                explanation = explain_topic(topic)

            st.subheader("Explanation")

            st.markdown(explanation)

        else:

            st.warning(
                "Please enter a topic."
            )            

elif menu == "Quiz":

    st.header("📝 AI Quiz Generator")

    uploaded_file = st.file_uploader(
        "Upload PDF",
        type=["pdf"],
        key="quiz_pdf"
    )

    if uploaded_file:

        text = extract_text(uploaded_file)

        if st.button("Generate Quiz"):

            with st.spinner("Generating Quiz..."):

                quiz = generate_quiz(text)

            st.subheader("Generated Quiz")

            st.text_area(
                "Quiz",
                quiz,
                height=500
            )   
            st.markdown("---")

        score = st.number_input(
            "Enter Your Quiz Score",
            min_value=0,
            max_value=10
        )

        if st.button("Save Score"):

            if "user" in st.session_state:

                save_score(
                    st.session_state["user"],
                    "General Topic",
                    score
                )

                st.success(
                    "Score Saved Successfully"
                )

            else:

                st.warning(
                    "Please Login First"
                )    

elif menu == "Flashcards":

    st.header("📚 AI Flashcard Generator")

    uploaded_file = st.file_uploader(
        "Upload PDF",
        type=["pdf"],
        key="flashcard_pdf"
    )

    if uploaded_file:

        text = extract_text(uploaded_file)

        if st.button("Generate Flashcards"):

            with st.spinner("Generating Flashcards..."):

                flashcards = generate_flashcards(text)

            st.subheader("Generated Flashcards")

            st.text_area(
                "Flashcards",
                flashcards,
                height=500
            )                 

elif menu == "Ask PDF":

    st.header(
        "🤖 Ask Questions From PDF"
    )

    uploaded_file = st.file_uploader(
        "Upload PDF",
        type=["pdf"],
        key="rag_pdf"
    )

    if uploaded_file:

        text = extract_text(
            uploaded_file
        )

        index, chunks = create_vector_store(
            text
        )

        question = st.text_input(
            "Ask a Question"
        )

        if st.button("Get Answer"):

            context = search_chunks(
                question,
                index,
                chunks
            )

            answer = answer_question(
                question,
                context
            )

            st.subheader("Answer")

            st.write(answer)  

elif menu == "Register":

    st.header("📝 Register")

    name = st.text_input(
        "Name"
    )

    email = st.text_input(
        "Email"
    )

    password = st.text_input(
        "Password",
        type="password"
    )

    if st.button("Register"):

        register_user(
            name,
            email,
            password
        )

        st.success(
            "Registration Successful"
        )

elif menu == "Login":

    st.header("🔑 Login")

    email = st.text_input(
        "Email"
    )

    password = st.text_input(
        "Password",
        type="password"
    )

    if st.button("Login"):

        user = login_user(
            email,
            password
        )

        if user:

            st.session_state[
                "user"
            ] = email

            st.success(
                "Login Successful"
            )

        else:

            st.error(
                "Invalid Credentials"
            )    

elif menu == "Progress":

    st.header(
        "📈 Learning Progress"
    )

    if "user" not in st.session_state:

        st.warning(
            "Please Login First"
        )

    else:

        data = get_scores(
            st.session_state["user"]
        )

        if len(data) == 0:

            st.info(
                "No quiz records found."
            )

        else:

            scores = []

            for row in data:

                scores.append(
                    row[3]
                )

            total_quizzes = len(scores)

            avg_score = (
                sum(scores)
                /
                total_quizzes
            )

            col1, col2 = st.columns(2)

            with col1:

                st.metric(
                    "Total Quizzes",
                    total_quizzes
                )

            with col2:

                st.metric(
                    "Average Score",
                    round(avg_score,2)
                )

            st.subheader(
                "Quiz History"
            )

            st.write(data)                          
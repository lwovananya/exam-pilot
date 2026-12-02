import streamlit as st
from pypdf import PdfReader
import google.generativeai as genai
from config import API_KEY
genai.configure(
    api_key=API_KEY
)

model = genai.GenerativeModel("gemini-3.8-flash")

st.title("Exam-Pilot")

st.write(
    "AI study assistant that turns PDF notes into summaries, quizzes, and study plans."
)

uploaded_file = st.file_uploader(
    "Upload PDF Notes",
    type=["pdf"]
)

if uploaded_file:

    st.success("Notes uploaded successfully!")

    reader = PdfReader(uploaded_file)
    num_pages = len(reader.pages)
    st.metric(
    "Pages",
    num_pages)

    text = ""
    st.markdown("---")
    st.subheader("Available Actions")

    for page in reader.pages:
        text += page.extract_text()

    if st.button("View Notes"):
            st.text_area(
                "Extracted Notes",
                text,
                height=500)

    if st.button("Generate Summary"):
        with st.spinner("Generating summary..."):
            response = model.generate_content(f"Summarize these study notes:\n{text[:3000]}")
            st.subheader("Summary")
            st.write(response.text)
        
    if st.button("Extract Important Topics"):
        with st.spinner("Finding important topics..."):
            response = model.generate_content(f"""
            From these study notes,
            identify the 10 most important
            exam topics.
            {text[:3000]}
            """)
            st.subheader("Important Topics")
            st.write(response.text)
    if st.button("Generate MCQs"):
        with st.spinner("Creating MCQs..."):
            response = model.generate_content(f"""
            From these study notes,
            generate 10 multiple-choice questions.

            Include:
            - Question
            - 4 options
            - Correct answer

            {text[:3000]}
            """)
            st.subheader("Practice MCQs")
            st.write(response.text)
    
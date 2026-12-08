
#IMPORTS
import streamlit as st
from pypdf import PdfReader
import google.generativeai as genai

#PAGE CONFIG
st.set_page_config(
    page_title="Exam-Pilot",
    
    layout="wide"
)

#CSS STYLING
st.markdown("""<style>

/* Main background */
.stApp {
    background: linear-gradient(
        180deg,
        #fff8fc 0%,
        #fff1f8 100%
    );
}

/* Buttons */
.stButton > button {
    background: linear-gradient(
        90deg,
        #ff7eb3,
        #ff4fa3
    );
    color: white;
    border: none;
    border-radius: 12px;
    padding: 0.6rem 1rem;
    font-weight: bold;
}

/* Text area */
textarea {
    border-radius: 12px !important;
}

/* Metric cards */
[data-testid="stMetric"] {
    background-color: white;
    padding: 12px;
    border-radius: 12px;
    box-shadow: 0px 3px 10px rgba(0,0,0,0.08);
}

</style>
""", unsafe_allow_html=True)

#API KEY CONFIG
from config import API_KEY
genai.configure(
    api_key=API_KEY
)

#GENAI MODEL CONFIG
model = genai.GenerativeModel("gemini-3.8-flash")

#APP HEADER
st.markdown("""
<h1 style="
text-align:center;
color:#ff4fa3;
font-size:55px;">
Exam-Pilot
</h1>
""", unsafe_allow_html=True)

st.markdown("""
<h4 style="
text-align:center;
color:#777;">
Your AI Exam Preparation Companion
</h4>
""", unsafe_allow_html=True)

st.write(
    "AI study assistant that turns PDF notes into summaries, quizzes, and study plans."
)

#SIDEBAR
st.sidebar.title("Exam-Pilot")

st.sidebar.markdown("---")

st.sidebar.subheader("Features")
st.sidebar.write("View Notes")
st.sidebar.write("Generate Summary")
st.sidebar.write("Extract Important Topics")
st.sidebar.write("Generate MCQs")
st.sidebar.write("Study Planner")

st.sidebar.markdown("---")

st.sidebar.success("Ready to study? Upload your notes and let Exam-Pilot assit you!")

#UPLOADED PDF NOTES
uploaded_file = st.file_uploader(
    "Upload PDF Notes",
    type=["pdf"]
)
#PROCESSING UPLOADED FILE
if uploaded_file:

    st.success("Notes uploaded successfully!")

    reader = PdfReader(uploaded_file)
    num_pages = len(reader.pages)
    st.metric(
    "Total Pages:",
    num_pages)

    text = ""
    for page in reader.pages:
            text += page.extract_text()

    #AVAILABLE ACTIONS        
    st.markdown("---")
    st.subheader("Available Actions")

    #VIEW NOTES
    if st.button("View Notes"):
            st.text_area(
                "Extracted Notes",
                text,
                height=500)
            
    #GENERATE SUMMARY
    if st.button("Generate Summary"):
        with st.spinner("Generating summary..."):
            response = model.generate_content(f"Summarize these study notes:\n{text[:1500]}")
            st.subheader("Summary")
            st.write(response.text)

    #EXTRACT IMPORTANT TOPICS    
    if st.button("Extract Important Topics"):
        with st.spinner("Finding important topics..."):
            response = model.generate_content(f"""
            From these study notes,
            identify the 10 most important
            exam topics.
            {text[:1500]}
            """)
            st.subheader("Important Topics")
            st.write(response.text)

    #GENERATE MCQs        
    if st.button("Generate MCQs"):
        with st.spinner("Creating MCQs..."):
             response = model.generate_content(f"""
             Generate 3 multiple choice questions.
             IMPORTANT:
             Format EXACTLY like this:
             Question: What is DBMS?
             A) Option A
             B) Option B
             C) Option C
             D) Option D
             Answer: B
             ------------------
             Question: Next Question
             A) ...
             B) ...
             C) ...
             D) ...
             Answer: A
             Generate ONLY in this format.
             {text[:1500]}""")

             st.text(response.text)

    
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

st.markdown("""
<div style="
background-color:#ffe6f2;
padding:20px;
border-radius:15px;
text-align:center;
">

<h3 style="color:#ff4fa3;">
Welcome to Exam-Pilot
</h3>

<p style="color:#444;">
Upload your notes and let we'll help you with:
<br><br>
Summaries • Important Topics • Quiz Practice • Study Plans
</p>

</div>
""", unsafe_allow_html=True)

#SIDEBAR
st.sidebar.title("Exam-Pilot")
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
    st.markdown("---")

    #AVAILABLE ACTIONS  
    st.subheader("Available Actions")      
    st.markdown("---")
    col1, col2 = st.columns(2)
    with col1:
         st.page_link("pages/Notes.py",label="Notes")
    with col2:
         st.page_link("pages/Summary.py",label="Summary")
    col3, col4 = st.columns(2)
    with col3:
         st.page_link("pages/Important Topics.py",label="Important Topics")
    with col4:
         st.page_link("pages/Quiz.py",label="Quiz")
    col5, col6 = st.columns(2)
    with col5:
         st.page_link("pages/Study Plan.py",label="Study Plan")

    #PAGE NUMBER
    reader = PdfReader(uploaded_file)
    num_pages = len(reader.pages)
    st.metric(
    "Total Pages:",
    num_pages)

    #SESSION STATES
    text = ""
    for page in reader.pages:
            text += page.extract_text()
    st.session_state["Notes"] = text
    st.session_state["Summary"] = text
    st.session_state["Important Topics"] = text
    st.session_state["Quiz"] = text
    st.session_state["Study Plan"] = text      

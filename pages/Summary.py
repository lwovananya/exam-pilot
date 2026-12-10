import streamlit as st
import google.generativeai as genai
from config import API_KEY

genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-3.8-flash")
st.title("Summary")
if "Summary" not in st.session_state:
    st.warning("Please upload a PDF from Home first.")
else:
    if st.button("Generate Summary"):
        with st.spinner("Generating summary..."):
            response = model.generate_content(f"""
                Summarize these study notes.

                Format EXACTLY like this:

                OVERVIEW

                <short summary>

                KEY CONCEPTS

                • Point 1

                • Point 2

                • Point 3

                QUICK REVISION

                <important revision points>

                {st.session_state["Summary"][:1500]}
                """
            )
        st.subheader("Summary")
        st.write(response.text)
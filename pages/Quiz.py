import streamlit as st

st.title("Quiz")

if "Quiz" not in st.session_state:

    st.warning(
        "Please upload a PDF from the Home page first."
    )

else:

    st.write(
        "Click below to generate a Quiz."
    )

    if st.button("Generate Quiz"):

        st.write(
            "Quiz:"
        )
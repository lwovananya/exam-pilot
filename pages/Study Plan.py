import streamlit as st

st.title("Study Plan")

if "Study Plan" not in st.session_state:

    st.warning(
        "Please upload a PDF from the Home page first."
    )

else:

    st.write(
        "Click below to generate a study plan."
    )

    if st.button("Generate Study Plan"):

        st.write(
            "Study Plan:"
        )
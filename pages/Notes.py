import streamlit as st

st.title("Notes")

if "Notes" in st.session_state:
    st.write("Click below to view your extracted notes.")

    st.text_area(
        "Extracted Notes:",
        st.session_state["Notes"],
        height=500
    )

else:

    st.warning(
        "Please upload a PDF from the Home page first."
    )
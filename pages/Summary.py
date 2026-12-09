import streamlit as st

st.title("Summary")

if "Summary" not in st.session_state:

    st.warning(
        "Please upload a PDF from the Home page first."
    )

else:

    st.write(
        "Click below to generate a summary."
    )

    if st.button("Generate Summary"):

        st.write(
            "Summary:"
        )
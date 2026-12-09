import streamlit as st

st.title("Important Topics")

if "Important Topics" not in st.session_state:

    st.warning(
        "Please upload a PDF from the Home page first."
    )

else:

    st.write(
        "Click below to generate important topics."
    )

    if st.button("Generate Important Topics"):

        st.write(
            "Important Topics:"
        )
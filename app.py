
import streamlit as st

st.set_page_config(
    page_title="AI Manufacturing Communication Assistant",
    layout="centered"
)

st.title("AI Manufacturing Communication Assistant")

st.write(
    "Generate professional English messages "
    "for precision manufacturing."
)

recipient = st.selectbox(
    "Recipient",
    ["Customer", "Supplier", "Internal Team"]
)

purpose = st.selectbox(
    "Communication Purpose",
    [
        "Acknowledge RFQ",
        "Request Missing Drawings",
        "Technical Clarification",
        "Supplier Coordination",
        "Delivery Update"
    ]
)

notes = st.text_area(
    "Enter your requirements in Chinese or English",
    height=180
)

if st.button("Generate Message"):
    if not notes.strip():
        st.warning("Please enter your requirements.")
    else:
        st.info("AI integration will be added in the next phase.")


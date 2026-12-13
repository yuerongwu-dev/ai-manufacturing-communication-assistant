
import os
import streamlit as st
from dotenv import load_dotenv
from google import genai
from prompts import build_prompt

load_dotenv()

st.set_page_config(
    page_title="AI Manufacturing Communication Assistant"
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
        "Clarify Technical Requirements",
        "Request Quotation",
        "Delivery Update",
        "Quality Communication",
        "Other"
    ]
)

user_input = st.text_area(
    "Enter your requirements in Chinese or English",
    height=180
)

st.caption("Use fictional examples only. Do not enter confidential information.")

if "generated_message" not in st.session_state:
    st.session_state.generated_message = ""

if st.button("Generate Message"):
    api_key = os.getenv("GEMINI_API_KEY")

    if not user_input.strip():
        st.warning("Please enter your requirements.")
    elif not api_key:
        st.error("API key is not configured.")
    else:
        try:
            with st.spinner("Generating message..."):
                client = genai.Client(api_key=api_key)

                prompt = build_prompt(
                    recipient, purpose, user_input
                )

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt
                )

                st.session_state.generated_message = (
                    response.text or ""
                )

        except Exception:
            st.error("Unable to generate message. Please check API access or quota.")

if st.session_state.generated_message:
    st.subheader("Generated Message")

    st.text_area(
        "Review, edit and copy your message",
        key="generated_message",
        height=250
    )

    st.caption(
        "Please review all technical details before sending."
    )

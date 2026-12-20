
import os
import json
import streamlit as st
from dotenv import load_dotenv
from google import genai
from prompts import build_prompt

load_dotenv()

st.set_page_config(
    page_title="AI Manufacturing Communication Assistant"
)

st.title("AI Manufacturing Communication Assistant")
st.caption("Version 0.3")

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

col1, col2 = st.columns(2)

with col1:
    message_format = st.selectbox(
        "Message Format",
        ["Professional Email", "Short Business Message"]
    )

with col2:
    message_length = st.selectbox(
        "Message Length",
        ["Concise", "Standard", "Detailed"],
        index=1
    )

user_input = st.text_area(
    "Enter your requirements in Chinese or English",
    height=180
)

st.caption(
    "Use fictional examples only. "
    "Do not enter confidential information."
)

if "generated_message" not in st.session_state:
    st.session_state.generated_message = ""

if "generated_subject" not in st.session_state:
    st.session_state.generated_subject = ""

if "generated_format" not in st.session_state:
    st.session_state.generated_format = ""

if st.button("Generate Message"):
    api_key = os.getenv("GEMINI_API_KEY")

    st.session_state.generated_message = ""
    st.session_state.generated_subject = ""
    st.session_state.generated_format = ""

    if not user_input.strip():
        st.warning("Please enter your requirements.")

    elif not api_key:
        st.error("API key is not configured.")

    else:
        try:
            with st.spinner("Generating message..."):
                client = genai.Client(api_key=api_key)

                prompt = build_prompt(
                    recipient,
                    purpose,
                    user_input,
                    message_format,
                    message_length
                )

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt,
                    config={
                        "response_mime_type": "application/json"
                    }
                )

                result = json.loads(response.text or "")

                if not isinstance(result, dict):
                    raise ValueError("Invalid response format.")

                message = result.get("message", "")
                subject = result.get("subject", "")

                if not isinstance(message, str) or not message.strip():
                    raise ValueError("Invalid message.")

                if message_format == "Professional Email":
                    if not isinstance(subject, str) or not subject.strip():
                        raise ValueError("Missing email subject.")
                else:
                    subject = ""

                st.session_state.generated_message = message.strip()
                st.session_state.generated_subject = subject.strip()
                st.session_state.generated_format = message_format

        except (ValueError, TypeError) as e:
            st.error(
                "The AI returned an unexpected response. "
                "Please try again."
            )
            st.error(f"Error type: {type(e).__name__}")

        except Exception as e:
            st.error("Unable to generate message.")
            st.error(f"Error type: {type(e).__name__}")
            st.error(
                f"Status code: {getattr(e, 'code', 'Unknown')}"
            )

if st.session_state.generated_message:

    if st.session_state.generated_format == "Professional Email":
        st.subheader("Generated Email Subject")

        st.text_input(
            "Review, edit and copy your email subject",
            key="generated_subject"
        )

    st.subheader("Generated Message")

    st.text_area(
        "Review, edit and copy your message",
        key="generated_message",
        height=250
    )

    st.caption(
        "Please review all technical details before sending."
    )

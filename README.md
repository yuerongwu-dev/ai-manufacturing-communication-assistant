
# AI-Powered Communication Assistant for Precision Manufacturing

## Project Overview

This project is developed as part of the CSTU Capstone Project. It helps precision manufacturing professionals generate clear, concise, and professional English business messages from Chinese or English input.

## Main Features

- RFQ acknowledgment and clarification
- Technical requirement clarification
- Supplier and customer communication
- Production and delivery updates
- Chinese-to-English message generation
- Editable AI-generated messages with human review

## Technology Stack

- Python 3.13
- Streamlit
- Google Gemini API (Gemini 3.5 Flash-Lite)
- Prompt Engineering
- Git and GitHub
- Streamlit Community Cloud

## Live Application

https://ai-manufacturing-communication-assistant.streamlit.app

## Local Installation

1. Clone this repository.
2. Create and activate a Python virtual environment.
3. Install the required dependencies:

   pip install -r requirements.txt

4. Create a local .env file and configure your Gemini API key:

   GEMINI_API_KEY=your_api_key

5. Run the application:

   python -m streamlit run app.py

## Initial Testing

| Test Case | Scenario | Result |
|---|---|---|
| Test 01 | RFQ and missing engineering drawings | Pass |
| Test 02 | Supplier delivery follow-up | Pass |
| Test 03 | Chinese-to-English technical communication | Pass |

## Responsible AI and Data Privacy

- Use fictional manufacturing scenarios only.
- Do not enter confidential customer or company information.
- Review all AI-generated messages before sending.
- The application does not automatically send messages, calculate quotations, or make delivery commitments.
- API keys must not be uploaded to GitHub.

## Project Status

Working prototype completed and deployed online. Further user evaluation and documentation are in progress.

## Author

Yuerong Wu (Cathy)

California Science and Technology University

Fall 2026 Capstone Project

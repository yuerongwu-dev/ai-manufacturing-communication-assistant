

\# AI-Powered Communication Assistant for Precision Manufacturing



\## Project Information



\- Student: Yuerong Wu (Cathy)

\- Student ID: 261050

\- Institution: California Science and Technology University (CSTU)

\- Course: CSE/MB 598 Capstone Internship

\- Advisor: Wei Li

\- Version: 0.3



\## Project Overview



This capstone project introduces an AI-powered communication

assistant designed for the precision manufacturing industry.



The application converts Chinese or English user input into

clear, structured, and professional English business messages.



It supports manufacturing professionals in communicating

with customers, suppliers, and internal teams, particularly

in RFQ clarification, technical requirements, quality issues,

and delivery coordination.



\## Live Application



https://ai-manufacturing-communication-assistant.streamlit.app



\## GitHub Repository



https://github.com/yuerongwu-dev/ai-manufacturing-communication-assistant



\## Target Users



\- Manufacturing operations managers

\- Sales and purchasing professionals

\- Manufacturing engineers

\- Project coordinators

\- Non-native English-speaking professionals



\## Core Features



\- Chinese and English input

\- Professional English message generation

\- Recipient selection

\- Manufacturing-specific communication categories

\- Message format selection

\- Message length customization

\- Automatic email subject generation

\- Separate editable subject and message fields

\- Input validation and error handling

\- Human review before sending



\## Supported Communication Categories



\- Acknowledge RFQ

\- Request Missing Drawings

\- Clarify Technical Requirements

\- Request Quotation

\- Delivery Update

\- Quality Communication

\- Other



\## Message Customization



Message formats:



\- Professional Email

\- Short Business Message



Message lengths:



\- Concise

\- Standard

\- Detailed



\## Technology Stack



| Component | Technology |

|---|---|

| Programming Language | Python |

| User Interface | Streamlit |

| AI Integration | Google Gemini API |

| AI Model | gemini-3.5-flash-lite |

| Prompt Engineering | Manufacturing-specific prompts |

| Response Processing | JSON |

| Environment Configuration | python-dotenv |

| Version Control | Git and GitHub |

| Cloud Deployment | Streamlit Community Cloud |



\## System Architecture



User Input

&#x20;   -> Streamlit User Interface

&#x20;   -> Manufacturing-Specific Prompt

&#x20;   -> Gemini API

&#x20;   -> JSON Response Processing

&#x20;   -> Editable Email Subject and Message

&#x20;   -> Human Review



\## Project Structure



&#x20;   ai-manufacturing-communication-assistant/

&#x20;   |

&#x20;   |-- app.py

&#x20;   |-- prompts.py

&#x20;   |-- requirements.txt

&#x20;   |-- README.md

&#x20;   |-- .gitignore



\- app.py: Main application and user interface.

\- prompts.py: Manufacturing-specific prompt generation.

\- requirements.txt: Required Python dependencies.

\- README.md: Project documentation and setup instructions.

\- .gitignore: Files excluded from version control.



\## Local Installation and Setup



\### 1. Clone the repository



&#x20;   git clone https://github.com/yuerongwu-dev/ai-manufacturing-communication-assistant.git



&#x20;   cd ai-manufacturing-communication-assistant



\### 2. Create a Python virtual environment



&#x20;   python -m venv .venv



\### 3. Install dependencies (Windows)



&#x20;   .\\.venv\\Scripts\\python.exe -m pip install -r requirements.txt



\### 4. Configure the Gemini API key



Obtain a valid Gemini API key from Google AI Studio:



https://aistudio.google.com/



Create a file named .env in the project directory.



Add the following configuration:



&#x20;   GEMINI\_API\_KEY=your\_own\_api\_key



Replace the placeholder with your own API key.



Never upload or share your API key.



\### 5. Run the application



&#x20;   .\\.venv\\Scripts\\python.exe -m streamlit run app.py



Open the application in a web browser:



&#x20;   http://localhost:8501



\## How to Use



1\. Select the recipient.

2\. Select the communication purpose.

3\. Select the preferred message format.

4\. Select the preferred message length.

5\. Enter communication requirements in Chinese or English.

6\. Click Generate Message.

7\. Review and edit the generated subject and message.

8\. Copy the final message for external use.



\## Development History



\### Version 0.1 - Initial Prototype



\- Developed the basic Streamlit interface.

\- Established the project repository.

\- Defined manufacturing communication categories.



\### Version 0.2 - AI Integration



\- Integrated the Google Gemini API.

\- Implemented manufacturing-specific prompt engineering.

\- Enabled bilingual input and English message generation.

\- Deployed the application to Streamlit Cloud.

\- Conducted initial functional testing.



\### Version 0.3 - System Refinement



\- Added message format selection.

\- Added message length customization.

\- Implemented automatic email subject generation.

\- Introduced separate editable output fields.

\- Implemented structured JSON response processing.

\- Enhanced error diagnostics.

\- Updated the GitHub repository.



\## Testing and Evaluation



Five initial functional test cases were completed:



\- TC01: Missing engineering drawings

\- TC02: Chinese input and technical clarification

\- TC03: Supplier delivery communication

\- TC04: Quality issue communication

\- TC05: Empty input validation



A preliminary manual versus AI-assisted communication

comparison was also conducted.



Version 0.3 validation confirmed successful email subject

generation and message format selection. Message length

customization was implemented, but a complete independent

comparison was not conducted.



\## Responsible AI and Data Privacy



\- Use fictional or non-confidential examples only.

\- Do not enter proprietary customer or company information.

\- Review all generated technical details before sending.

\- The application does not automatically send messages.

\- The application does not calculate quotations or make

&#x20; unauthorized delivery commitments.

\- API keys are excluded from the source code repository.



\## Limitations



\- AI-generated content may require technical correction.

\- API availability and usage quotas may affect performance.

\- The application requires an internet connection.

\- The system does not integrate with ERP or email platforms.

\- Evaluation is limited to a small number of test scenarios.



\## Future Development



\- Additional manufacturing communication templates

\- Improved technical terminology handling

\- Multilingual output options

\- More extensive user evaluation

\- Potential enterprise system integration



\## Author



Yuerong Wu (Cathy)



California Science and Technology University



Capstone Project, 2026




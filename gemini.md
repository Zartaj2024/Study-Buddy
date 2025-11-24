Project Overview
App Name: StudyBuddy Agent

Goal: An educational assistant that summarizes PDFs and generates quizzes based on full document context.

Stack: Streamlit, OpenAgents SDK, PyPDF, Gemini CLI, Context7 MCP.

1. Recommended Directory Structure
Give this structure to the agent so it knows where to put the files.

Plaintext

study-buddy-agent/
│
├── .env                     # Stores GEMINI_API_KEY and OPENAGENTS secrets
├── requirements.txt         # Dependencies list
├── main.py                  # Entry point (Streamlit UI)
├── utils.py                 # Helper functions (PyPDF extraction)
└── agent_logic.py           # OpenAgents SDK & Context7 setup
2. The "Master Prompt" for the Builder Agent
Copy and paste the text below into your AI coding assistant.

Role: You are a Senior Python AI Engineer specializing in Agentic workflows.

Objective: Build a "Study Notes Summarizer & Quiz Generator" application.

Tech Stack:

Frontend: Streamlit (for the UI).

Agent Framework: OpenAgents SDK.

LLM: Google Gemini (via Gemini CLI/API).

Tooling/Context: Context7 MCP (Model Context Protocol) for tool provisioning.

PDF Processing: pypdf.

Functional Requirements:

A. PDF Extraction (utils.py)

Create a function extract_text_from_pdf(file_object) using pypdf.

Ensure it handles errors effectively and returns clean string text.

B. Agent Configuration (agent_logic.py)

Initialize the OpenAgents SDK.

Configure the agent to use Gemini as the backbone LLM.

Integrate Context7 MCP as the tool provider.

Define two distinct capabilities/functions for the agent:

summarize_content(text): Produce a clean, structured summary (bullet points, key concepts).

generate_quiz(text, quiz_type): Read the original full text and generate a quiz (Multiple Choice or Mixed Style) with an answer key at the bottom.

C. User Interface (main.py - Streamlit)

Title: "Study Notes & Quiz Agent".

Upload Section: Allow user to upload a PDF.

Session State: Store the extracted text in st.session_state so we don't re-process the PDF when switching between Summary and Quiz modes.

Flow:

User uploads PDF -> App extracts text.

Button 1: "Generate Study Notes": Calls the agent's summarizer. Display result in a styled container/card.

Button 2: "Create Quiz": Only appears after text is loaded. Calls the agent's quiz generator using the original text. Display result in an expandable block (st.expander).

Specific Coding Instructions:

Use st.markdown to render the agent's output nicely.

Ensure API keys are loaded from os.getenv.

Handle edge cases (e.g., empty PDF, API limits).

Write clean, commented code.

Generate the full project code (main.py, agent_logic.py, utils.py, requirements.txt) now.
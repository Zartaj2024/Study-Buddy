import streamlit as st
import os
from dotenv import load_dotenv # type: ignore
from utils import extract_text_from_pdf
from agent_logic import agent

# Load environment variables from .env file
load_dotenv()

st.set_page_config(page_title="Study Buddy Agent", layout="wide")

st.title("Study Buddy🤖 & Quiz Agent 📚")

# Sidebar for API Key Input
st.sidebar.header("Configuration")
api_key = st.sidebar.text_input("Enter your Gemini API Key", type="password")

if api_key:
    os.environ["GEMINI_API_KEY"] = api_key
    st.sidebar.success("API Key loaded successfully!")

# Initialize session state
if 'pdf_text' not in st.session_state:
    st.session_state.pdf_text = ""

uploaded_file = st.file_uploader("Upload your PDF document", type="pdf")

if uploaded_file is not None:
    with st.spinner("Extracting text from PDF..."):
        st.session_state.pdf_text = extract_text_from_pdf(uploaded_file)
    st.success("PDF processed successfully! You can now generate notes or a quiz.")

if st.session_state.pdf_text:
    st.header("Choose an action:")
    
    col1, col2 = st.columns(2)

    with col1:
        if st.button("Generate Study Notes"):
            if not os.getenv("GEMINI_API_KEY"):
                st.error("Please enter your Gemini API Key in the sidebar.")
            else:
                with st.spinner("Generating study notes..."):
                    summary = agent.get_summary(st.session_state.pdf_text)
                    st.markdown("### Your Study Notes:")
                    st.markdown(summary)

    with col2:
        if st.button("Create a Quiz"):
            if not os.getenv("GEMINI_API_KEY"):
                st.error("Please enter your Gemini API Key in the sidebar.")
            else:
                with st.spinner("Creating your quiz..."):
                    # Adding a selection for quiz type
                    quiz_type = st.radio("Select Quiz Style", ["Multiple Choice"], index=0)
                    quiz = agent.create_quiz(st.session_state.pdf_text, quiz_type)
                    with st.expander("View Your Quiz", expanded=True):
                        st.markdown(quiz)
else:
    st.info("Please upload a PDF file to get started.")
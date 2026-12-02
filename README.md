# Study Buddy

A Streamlit app that turns a PDF into study notes and a multiple-choice quiz using Google Gemini.

## Features

- Upload a PDF and extract its text with pypdf
- Generate structured study notes (bullet points and key concepts)
- Generate a multiple-choice quiz with an answer key
- Keep the extracted PDF text in session state so switching actions does not re-upload the file
- Optional API key field in the sidebar so each user can bring their own Gemini key

## Tech stack

- Python 3.12+
- Streamlit
- Google Generative AI (Gemini)
- pypdf
- python-dotenv

## Run locally

1. Create and activate a virtual environment:

        python -m venv .venv
        .venv\Scripts\activate

2. Install dependencies:

        pip install -r requirements.txt

3. Optional: copy `.env.example` to `.env` and add your Gemini API key. You can also paste the key into the app sidebar instead.

4. Start the app:

        streamlit run main.py

Then open http://localhost:8501.

Get a Gemini API key from https://aistudio.google.com/app/apikey.

## Deploy on Streamlit Community Cloud

1. Push this repository to GitHub.
2. Go to https://share.streamlit.io and create a new app.
3. Select this repository and set the main file to `main.py`.
4. Optionally add `GEMINI_API_KEY` under the app's Secrets settings.
5. Deploy. Visitors can also enter their own key in the sidebar.

## Important notes

- Never commit a real API key. `.env` is ignored by Git.
- The model used is `gemini-2.5-flash`.
- PDFs that contain only scanned images need OCR before text extraction will work.
- Extracted text is kept only for the current browser session.
- Large PDFs may hit Gemini token limits; try a smaller document or a shorter excerpt.

## Project structure

    .
    |-- main.py            # Streamlit UI
    |-- agent_logic.py     # Gemini summary and quiz generation
    |-- utils.py           # PDF text extraction
    |-- requirements.txt
    |-- .env.example
    `-- README.md

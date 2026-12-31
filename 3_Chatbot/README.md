# Chatbot
**Name:** Adedoja Adebusola T.  
**Matric No:** 24AG034833  
**Program:** Fintech

**Live demo:** https://csc311-project-7oxzoewv4nhxqjd67zrcby.streamlit.app/

## What it does
A chatbot that holds a conversation and remembers recent messages.

## How it works
Your message and the last few turns are sent to Google's Gemini API, which writes the reply.

## How to run
    pip install -r requirements.txt
    streamlit run app.py

Add `GEMINI_API_KEY` to the app Secrets (or `.streamlit/secrets.toml` locally). Never upload the key.

## Limitations
It can give wrong answers and forgets the chat when the page is refreshed.

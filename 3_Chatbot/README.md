# Nova Chat: Chatbot
**Name:** Adedoja Adebusola T.  
**Matric No:** 24AG034833  
**Program:** Fintech

**Live demo:** https://csc311-project-7oxzoewv4nhxqjd67zrcby.streamlit.app/

## What it does
A chatbot that remembers recent messages.

## How it works
Recent messages are sent to Google's pre-trained Gemini model, which writes the reply.

## How to run
    pip install -r requirements.txt
    streamlit run app.py

Add `GEMINI_API_KEY` in the app's Secrets. Never upload the key.

## Limitations
Results can be wrong. Do not upload private information.

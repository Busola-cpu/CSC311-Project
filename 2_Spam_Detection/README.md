# SpamShield: Spam Detection
**Name:** Adedoja Adebusola T.  
**Matric No:** 24AG034833  
**Program:** Fintech

**Live demo:** https://csc311-project-odiegpeaunucgfmj9ckwvc.streamlit.app/

## What it does
Detects spam in emails, text messages and screenshots.

## How it works
Google's pre-trained Gemini model reads the content and its context, then gives a spam score, reasons and advice.

## How to run
    pip install -r requirements.txt
    streamlit run app.py

Add `GEMINI_API_KEY` in the app's Secrets. Never upload the key.

## Limitations
Results can be wrong. Do not upload private information.

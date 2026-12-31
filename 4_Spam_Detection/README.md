# Spam Detection
**Name:** Adedoja Adebusola T.  
**Matric No:** 24AG034833  
**Program:** Fintech

**Live demo:** PASTE-LINK-HERE

## What it does
Detects whether a text message is spam.

## How it works
A TF-IDF and Naive Bayes model is trained on a public SMS Spam Collection dataset when the app first runs.

## How to run
    pip install -r requirements.txt
    streamlit run app.py

## Limitations
It learned from English SMS messages, so it can miss newer or Nigerian-style scams.

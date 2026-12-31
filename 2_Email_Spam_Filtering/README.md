# Email Spam Filtering
**Name:** Adedoja Adebusola T.  
**Matric No:** 24AG034833  
**Program:** Fintech

**Live demo:** https://csc311-project-hnxebkhihfojzhfo4sx5on.streamlit.app/

## What it does
Sorts an email into Inbox or Spam using its sender, subject and body.

## How it works
The email is sent to Google's Gemini API, a pre-trained model, which picks the folder and explains why.

## How to run
    pip install -r requirements.txt
    streamlit run app.py

Add `GEMINI_API_KEY` to the app Secrets (or `.streamlit/secrets.toml` locally). Never upload the key.

## Limitations
It can be wrong and does not connect to a real mailbox. Do not paste private information.

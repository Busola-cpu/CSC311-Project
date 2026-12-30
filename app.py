import re

import pandas as pd
import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline

st.set_page_config(page_title="CSC311 AI Projects")
st.title("CSC311 AI Projects")
st.caption("Adedoja Adebusola T. | 24AG034833 | Fintech")

FILLERS = [
    "It is important to note that", "It's important to note that",
    "It is worth noting that", "It's worth noting that",
    "In today's fast-paced world,", "In today's digital age,",
    "Moreover,", "Furthermore,", "Additionally,", "In conclusion,",
]

SIMPLER = {
    "delve into": "explore", "delves into": "explores",
    "utilize": "use", "utilizes": "uses", "utilized": "used", "utilizing": "using",
    "in order to": "to", "due to the fact that": "because",
    "a plethora of": "many", "pivotal": "key",
}


def match_case(old, new):
    return new[0].upper() + new[1:] if old[0].isupper() else new


def clean(text):
    text = text.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
    text = re.sub(r"\*\*(.*?)\*\*", r"\1", text)
    text = re.sub(r"(?m)^#{1,6}[ \t]*", "", text)
    text = re.sub(r"(?<=\d)[ \t]*–[ \t]*(?=\d)", "-", text)
    text = re.sub(r"(?m)^[ \t]*(?:—|–|--+)[ \t]*|[ \t]*(?:—|–|--+)[ \t]*$", "", text)
    text = re.sub(r"[ \t]*(?:—|–|--)[ \t]*", ", ", text)
    for phrase in FILLERS:
        pattern = r"(?im)(^|[.!?][ \t]+)" + re.escape(phrase) + r"[ \t]*(\w)"
        text = re.sub(pattern, lambda m: m.group(1) + m.group(2).upper(), text)
    for old, new in SIMPLER.items():
        pattern = r"(?i)\b" + re.escape(old) + r"\b"
        text = re.sub(pattern, lambda m: match_case(m.group(0), new), text)
    text = re.sub(r",[ \t]*([.,!?;:])", r"\1", text)
    text = re.sub(r"[ \t]{2,}", " ", text)
    return text.strip()


@st.cache_resource
def spam_model():
    url = "https://raw.githubusercontent.com/justmarkham/pycon-2016-tutorial/master/data/sms.tsv"
    data = pd.read_csv(url, sep="\t", header=None, names=["label", "message"])
    model = make_pipeline(TfidfVectorizer(), MultinomialNB(alpha=0.1))
    return model.fit(data["message"], data["label"])


emotion_tab, qa_tab, cleaner_tab, spam_tab = st.tabs(
    ["Emotion", "Q&A", "Text Cleaner", "Spam"]
)

with emotion_tab:
    st.subheader("Image Emotion Detection")
    source = st.radio("Photo source", ["Upload", "Camera"], horizontal=True)
    if source == "Upload":
        photo = st.file_uploader("Upload a face photo", type=["jpg", "jpeg", "png"])
    else:
        photo = st.camera_input("Take a photo")

    if photo and st.button("Detect emotion"):
        with st.spinner("Loading the model..."):
            import numpy as np
            from deepface import DeepFace
            from PIL import Image, ImageOps

            image = ImageOps.exif_transpose(Image.open(photo)).convert("RGB")
            image.thumbnail((1000, 1000))
            bgr = np.array(image)[:, :, ::-1].copy()
            try:
                face = DeepFace.analyze(img_path=bgr, actions=["emotion"])[0]
            except ValueError:
                face = None

        st.image(image)
        if face is None:
            st.error("No face found. Try a clearer, front-facing photo.")
        else:
            st.success(f"Emotion: {face['dominant_emotion'].title()}")
            st.bar_chart({k: float(v) for k, v in face["emotion"].items()})

with qa_tab:
    st.subheader("Question Answering System")
    question = st.text_area("Your question")
    if st.button("Get answer") and question.strip():
        try:
            from google import genai

            client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])
            with st.spinner("Thinking..."):
                response = client.models.generate_content(
                    model="gemini-3.8-flash", contents=question
                )
            st.markdown(response.text)
        except Exception:
            st.error("The AI could not answer right now. Please try again later.")

with cleaner_tab:
    st.subheader("AI Text Cleaner (NLP)")
    text = st.text_area("Paste your AI-written text", height=200)
    if st.button("Clean text") and text.strip():
        st.code(clean(text), language=None, wrap_lines=True)

with spam_tab:
    st.subheader("Spam Detection")
    message = st.text_area("Paste a message")
    if st.button("Check message") and message.strip():
        model = spam_model()
        scores = dict(zip(model.classes_, model.predict_proba([message])[0]))
        score = round(scores["spam"] * 100)
        if score >= 50:
            st.error(f"Likely spam. Spam score: {score}/100")
        else:
            st.success(f"Likely not spam. Spam score: {score}/100")

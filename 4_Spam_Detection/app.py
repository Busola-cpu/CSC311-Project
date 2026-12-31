import pandas as pd
import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline

URL = "https://raw.githubusercontent.com/justmarkham/pycon-2016-tutorial/master/data/sms.tsv"


@st.cache_resource
def load_model():
    data = pd.read_csv(URL, sep="\t", header=None, names=["label", "message"])
    model = make_pipeline(TfidfVectorizer(), MultinomialNB(alpha=0.1))
    return model.fit(data["message"], data["label"])


st.title("SMS Spam Detection")
message = st.text_area("Paste a message")
if st.button("Check message") and message.strip():
    model = load_model()
    scores = dict(zip(model.classes_, model.predict_proba([message])[0]))
    score = round(scores["spam"] * 100)
    if score >= 50:
        st.error(f"Likely spam. Spam score: {score}/100")
    else:
        st.success(f"Likely not spam. Spam score: {score}/100")

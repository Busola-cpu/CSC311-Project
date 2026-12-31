import re

import streamlit as st

st.set_page_config(page_title="CleanWrite", page_icon="🧼")
st.markdown("""<style>
.hero{background:linear-gradient(135deg,#11998e,#6a3093);padding:2.2rem 1.5rem;border-radius:22px;color:#fff;text-align:center;box-shadow:0 14px 35px #11998e55;margin-bottom:1.5rem}
.hero h1{color:#fff;margin:0;padding:0;font-size:2.1rem}
.hero p{margin:.5rem 0 0;opacity:.92}
.stButton>button{width:100%;background:linear-gradient(135deg,#11998e,#6a3093);color:#fff;border:0;border-radius:14px;padding:.75rem;font-weight:700}
.stButton>button:hover{color:#fff;transform:translateY(-2px);box-shadow:0 8px 20px #11998e66}
</style>
<div class="hero"><h1>🧼 CleanWrite</h1><p>Remove dashes, stars and robotic phrases from AI text</p></div>""", unsafe_allow_html=True)
st.sidebar.markdown("### About\n**Adedoja Adebusola T.**\n\n24AG034833 · Fintech")

FILLERS = ["It is important to note that", "It's important to note that", "It is worth noting that",
           "Moreover,", "Furthermore,", "Additionally,", "In conclusion,"]
SIMPLER = {"delve into": "explore", "utilize": "use", "utilizes": "uses", "utilized": "used",
           "in order to": "to", "due to the fact that": "because", "a plethora of": "many", "pivotal": "key"}


def clean(text):
    text = re.sub(r"\*\*(.*?)\*\*", r"\1", text.replace("\u2019", "'"))
    text = re.sub(r"(?m)^#{1,6}[ \t]*", "", text)
    text = re.sub(r"(?<=\d)[ \t]*–[ \t]*(?=\d)", "-", text)
    text = re.sub(r"(?m)^[ \t]*(?:—|–|--+)[ \t]*|[ \t]*(?:—|–|--+)[ \t]*$", "", text)
    text = re.sub(r"[ \t]*(?:—|–|--)[ \t]*", ", ", text)
    for phrase in FILLERS:
        pattern = r"(?im)(^|[.!?][ \t]+)" + re.escape(phrase) + r"[ \t]*(\w)"
        text = re.sub(pattern, lambda m: m.group(1) + m.group(2).upper(), text)
    for old, new in SIMPLER.items():
        text = re.sub(r"(?i)\b" + old + r"\b",
                      lambda m: new.capitalize() if m.group(0)[0].isupper() else new, text)
    text = re.sub(r",[ \t]*([.,!?;:])", r"\1", text)
    return re.sub(r"[ \t]{2,}", " ", text).strip()


text = st.text_area("Paste your AI-written text", height=220)
if st.button("🧼 Clean it up") and text.strip():
    result = clean(text)
    left, right = st.columns(2)
    left.metric("Words before", len(text.split()))
    right.metric("Words after", len(result.split()))
    st.subheader("Cleaned text")
    st.code(result, language=None, wrap_lines=True)
    st.download_button("⬇️ Download", result, "cleaned.txt")

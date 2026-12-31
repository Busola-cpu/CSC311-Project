import streamlit as st
from google import genai

st.set_page_config(page_title="Nova Chat", page_icon="🤖")
st.markdown("""<style>
.hero{background:linear-gradient(135deg,#ff6a00,#ee0979);padding:2.2rem 1.5rem;border-radius:22px;color:#fff;text-align:center;box-shadow:0 14px 35px #ff6a0055;margin-bottom:1.5rem}
.hero h1{color:#fff;margin:0;padding:0;font-size:2.1rem}
.hero p{margin:.5rem 0 0;opacity:.92}
.stButton>button{width:100%;background:linear-gradient(135deg,#ff6a00,#ee0979);color:#fff;border:0;border-radius:14px;padding:.75rem;font-weight:700}
.stButton>button:hover{color:#fff;transform:translateY(-2px);box-shadow:0 8px 20px #ff6a0066}
</style>
<div class="hero"><h1>🤖 Nova Chat</h1><p>Your friendly AI assistant</p></div>""", unsafe_allow_html=True)
st.sidebar.markdown("### About\n**Adedoja Adebusola T.**\n\n24AG034833 · Fintech")

if "messages" not in st.session_state:
    st.session_state.messages = []
if st.sidebar.button("🗑️ New chat"):
    st.session_state.messages = []

prompt = st.chat_input("Type your message")
if not st.session_state.messages and not prompt:
    for column, idea in zip(st.columns(3), ["Explain inflation", "Give me study tips", "Tell me a joke"]):
        if column.button(idea):
            prompt = idea

for m in st.session_state.messages:
    st.chat_message(m["role"]).markdown(m["text"])

if prompt:
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role": "user", "text": prompt})
    history = "\n".join(f"{m['role']}: {m['text']}" for m in st.session_state.messages[-10:])
    try:
        client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])
        with st.spinner("Thinking..."):
            reply = client.models.generate_content(
                model="gemini-3.8-flash",
                contents="Continue this chat as a helpful assistant.\n" + history,
            ).text
        st.chat_message("assistant").markdown(reply)
        st.session_state.messages.append({"role": "assistant", "text": reply})
    except Exception:
        st.error("The chatbot could not reply. Please try again later.")

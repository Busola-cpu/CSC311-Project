import streamlit as st
from google import genai

st.title("AI Chatbot")
if "messages" not in st.session_state:
    st.session_state.messages = []

for m in st.session_state.messages:
    st.chat_message(m["role"]).markdown(m["text"])

prompt = st.chat_input("Type your message")
if prompt:
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role": "user", "text": prompt})
    history = "\n".join(f"{m['role']}: {m['text']}" for m in st.session_state.messages[-10:])
    try:
        client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])
        reply = client.models.generate_content(
            model="gemini-3.8-flash",
            contents="Continue this chat as the helpful assistant.\n" + history,
        ).text
        st.chat_message("assistant").markdown(reply)
        st.session_state.messages.append({"role": "assistant", "text": reply})
    except Exception:
        st.error("The chatbot could not reply right now. Try again later.")

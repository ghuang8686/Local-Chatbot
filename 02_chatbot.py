import streamlit as st
from openai import OpenAI
import os

client = OpenAI(
    api_key=os.environ["GROQ_API_KEY"],
    base_url="https://api.groq.com/openai/v1",
)

st.title("Local Groq Chatbot")

if "history" not in st.session_state:
    st.session_state.history = []

user = st.chat_input("Say something...")

if user:
    st.session_state.history.append(("You", user))

    response = client.responses.create(
        model="openai/gpt-oss-20b",
        input=user
    )

    bot_reply = response.output_text
    st.session_state.history.append(("Bot", bot_reply))

for sender, msg in st.session_state.history:
    st.write(f"**{sender}:** {msg}")

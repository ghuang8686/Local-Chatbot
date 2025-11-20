import streamlit as st
from openai import OpenAI
import os

client = OpenAI(
    api_key=os.environ["GROQ_API_KEY"],
    base_url="https://api.groq.com/openai/v1",
)

st.title("Local Groq Chatbot with Short Memory")

# Store conversation history as (sender, text)
if "history" not in st.session_state:
    st.session_state.history = []

# Get user input
user = st.chat_input("Say something...")

if user:
    # Save this user message
    st.session_state.history.append(("You", user))

    # Keep only last 10 messages
    recent_history = st.session_state.history[-10:]

    # Convert history to a single string
    conversation_text = ""
    for sender, msg in recent_history:
        conversation_text += f"{sender}: {msg}\n"

    # Add the new user message at end
    conversation_text += f"You: {user}\n: "

    # Call Groq
    response = client.responses.create(
        model="openai/gpt-oss-20b",
        input=conversation_text
    )

    bot_reply = response.output_text.strip()

    # Save reply
    st.session_state.history.append(("Bot", bot_reply))

# Display history
for sender, msg in st.session_state.history:
    st.write(f"**{sender}:** {msg}")

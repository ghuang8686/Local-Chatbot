from openai import OpenAI
import os
from typing import List, Dict


class Summarizer:
    def __init__(self):
        self.client = OpenAI(
            api_key=os.environ.get("GROQ_API_KEY"),
            base_url="https://api.groq.com/openai/v1"
        )

    def summarize(self, messages: List[Dict]):
        """Summaries older messages to shrink memory."""
        text = ""
        for msg in messages:
            role = msg["role"]
            content = msg["content"]
            text += f"{role.upper()}: {content}\n"

        prompt = f"""
        Summarize the following conversation into a concise memory.
        Focus on user preferences, facts, background, and useful context.
        Do NOT include greetings or unimportant chit-chat.

        Conversation:
        {text}

        Summary:
        """

        response = self.client.responses.create(
            model="llama3-8b-8192",
            input=prompt
        )

        return response.output_text

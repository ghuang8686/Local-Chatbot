from openai import OpenAI
import os

client = OpenAI(
    api_key=os.environ["GROQ_API_KEY"],
    base_url="https://api.groq.com/openai/v1",
)

def chat():
    print("Chatbot ready! Type 'exit' to quit.\n")
    while True:
        user = input("You: ")
        if user.lower() == "exit":
            break

        response = client.responses.create(
            model="openai/gpt-oss-20b",
            input=user
        )

        print("Bot:", response.output_text)

if __name__ == "__main__":
    chat()

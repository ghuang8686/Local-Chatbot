from flask import Flask, render_template, request, jsonify
from openai import OpenAI
import os

client = OpenAI(
    api_key=os.environ["GROQ_API_KEY"],
    base_url="https://api.groq.com/openai/v1",
)

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json["message"]

    response = client.responses.create(
        model="openai/gpt-oss-20b",
        input=user_input
    )

    return jsonify({"reply": response.output_text})

if __name__ == "__main__":
    app.run(debug=True)

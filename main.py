import faiss
import pandas as pd
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
from openai import OpenAI
import os
from pathlib import Path
import streamlit as st

# ----------------------------
# 1. Initialize embeddings + Groq client
# ----------------------------
embed_model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
client = OpenAI(
    api_key=os.environ.get("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)


## 1. Load the documents
from src.loaders.document_loader import load_documents

docs = load_documents("./data/docs")

print(f"Loaded {len(docs)} documents")

chunks = []
def chunk_file(docs):
    for doc in docs:
        if doc['type']=='txt':
            queries = doc['content'].split("-- START QUERY")
            for query in queries:
                if query.strip():
                    chunks.append("-- START QUERY" + query)  # Keep marker
        
        if doc['type'] == 'pptx':
            # Convert each slide (list) to a string
            for slide in doc['content']:  # Iterate through each slide
                slide_string = "\n".join(slide)  # Join the list into a string
                chunks.append(slide_string)  # Add the string to chunks
    return chunks

# ----------------------------
# 5. Build FAISS index
# ----------------------------
def build_index(chunks):
    embeddings = embed_model.encode(chunks)
    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(embeddings)
    return index, embeddings


chunks = chunk_file(docs)
index, _ = build_index(chunks)

def ask_rag(question, chunks, index, k=3):
    q_emb = embed_model.encode([question])
    distances, indices = index.search(q_emb, k)

    retrieved_chunks = [chunks[i] for i in indices[0]]

    context = "\n\n".join(retrieved_chunks)

    prompt = f"""
You are an expert assistant for SQL and GCP BigQuery.

Use ONLY the information in the context.
If the answer is not in the context, say:
"I don't have information on that."

Context:
{context}

Question:
{question}

Answer:
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
    )

    return response.choices[0].message.content

st.title("📄 Document Q&A with RAG")
st.caption("Ask questions about your SQL & GCP documents")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Show chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User input
if user_question := st.chat_input("Ask a question..."):
    st.session_state.messages.append(
        {"role": "user", "content": user_question}
    )
    with st.chat_message("user"):
        st.markdown(user_question)

    with st.chat_message("assistant"):
        answer = ask_rag(
            question=user_question,
            chunks=chunks,
            index=index,
        )
        st.markdown(answer)

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )

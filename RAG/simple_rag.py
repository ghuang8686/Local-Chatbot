import faiss
import pandas as pd
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
from openai import OpenAI
import os
from pathlib import Path

# ----------------------------
# 1. Initialize embeddings + Groq client
# ----------------------------
embed_model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
client = OpenAI(
    api_key=os.environ.get("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

# ---------------------------------------
# Load ALL CSV files under a given folder
# ---------------------------------------
def load_all_csv(folder_path):
    folder = Path(folder_path)
    csv_files = list(folder.glob("*.csv"))
    print(csv_files)

    all_text_chunks = []

    for csv_file in csv_files:
        df = pd.read_csv(csv_file)

        # Convert each row -> "col1 | col2 | col3" text
        rows = df.astype(str).agg(" | ".join, axis=1).tolist()

        # Add a file header to distinguish sources
        file_text = f"### FILE: {csv_file.name}\n" + "\n".join(rows)
        all_text_chunks.append(file_text)

    return "\n\n".join(all_text_chunks)


# ----------------------------
# 2. Load PDF text
# ----------------------------
def load_pdf(path):
    reader = PdfReader(path)
    text = ""
    for page in reader.pages:
        text += page.extract_text() + "\n"
    return text

# ----------------------------
# 3. Load CSV (convert rows to readable text)
# ----------------------------
def load_csv(path):
    df = pd.read_csv(path)
    rows = df.astype(str).agg(" | ".join, axis=1).tolist()
    return "\n".join(rows)

# ----------------------------
# 4. Chunk text
# ----------------------------
def chunk_text(text, chunk_size=500):
    words = text.split()
    return [" ".join(words[i:i+chunk_size]) for i in range(0, len(words), chunk_size)]

# ----------------------------
# 5. Build FAISS index
# ----------------------------
def build_index(chunks):
    embeddings = embed_model.encode(chunks)
    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(embeddings)
    return index, embeddings

# ----------------------------
# 6. Query RAG
# ----------------------------
def ask_rag(question, chunks, index):
    q_emb = embed_model.encode([question])
    top_k = index.search(q_emb, 3)
    retrieved_chunks = [chunks[i] for i in top_k[1][0]]

    context = "\n\n".join(retrieved_chunks)

    prompt = f"""
You are a helpful assistant. Use ONLY the info below.

Context:
{context}

Question: {question}
Answer:
"""
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content

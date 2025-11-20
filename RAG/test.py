from simple_rag import *

# Load files
# pdf_text = load_pdf("sample.pdf")
csv_text = load_all_csv("/workspace/data/")

print("Here is the result", csv_text)
# Combine documents
# full_text = pdf_text + "\n" + csv_text

# Chunk + index
chunks = chunk_text(csv_text)
index, _ = build_index(chunks)

# # Ask a question
# answer = ask_rag("What is the main purpose of this document?", chunks, index)
answer = ask_rag("Do you know the info about the car with vin '7SAYGDEE6P'?", chunks, index)
print(answer)

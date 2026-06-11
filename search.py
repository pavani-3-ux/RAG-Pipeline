import faiss
import numpy as np
import pickle
from sentence_transformers import SentenceTransformer

# load model
model = SentenceTransformer('all-MiniLM-L6-v2')

# load data
with open("embeddings.pkl", "rb") as f:
    data = pickle.load(f)

chunks = data["chunks"]
embeddings = np.array(data["embeddings"])

# load vector db (rebuild here for safety)
dimension = embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(embeddings)

# ask question
query = input("Ask your question: ")

# step 1: query embedding
query_vec = model.encode([query])

# step 2: search top resultsw
D, I = index.search(np.array(query_vec), k=1)  # more search space

seen = set()
relevant_chunks = []

for i in I[0]:
    if i < len(chunks) and i not in seen:
        relevant_chunks.append(chunks[i])
        seen.add(i)

# 👉 LIMIT ONLY 3 FINAL RESULTS
relevant_chunks = relevant_chunks[:3]

# Context Build
context = "\n\n".join(relevant_chunks)

print("\n===== CONTEXT =====\n")
print(context)

# step 3: remove duplicates properly
seen = set()
relevant_chunks = []

for i in I[0]:
    if i < len(chunks) and i not in seen:
        relevant_chunks.append(chunks[i])
        seen.add(i)

# step 4: show + save clean output
print("\n🔍 TOP MATCHED ANSWERS:\n")

with open("search_output.txt", "w", encoding="utf-8") as f:
    f.write("USER QUESTION:\n")
    f.write(query + "\n\n")
    f.write("TOP MATCHED ANSWERS:\n\n")

    for chunk in relevant_chunks:
        print("----------------------")
        print(chunk)

        f.write("----------------------\n")
        f.write(chunk + "\n")

print("\n✔ Output saved to search_output.txt")
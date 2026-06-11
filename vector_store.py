import faiss
import numpy as np
import pickle

with open("embeddings.pkl", "rb") as f:
    data = pickle.load(f)

embeddings = np.array(data["embeddings"])

dimension = embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(embeddings)

# 🔥 SAVE VECTOR DB TO FILE
faiss.write_index(index, "vector_db.index")

print("✔ Vector DB saved as vector_db.index")
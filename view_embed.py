import pickle

with open("embeddings.pkl", "rb") as f:
    data = pickle.load(f)

chunks = data["chunks"]
embeddings = data["embeddings"]

print("Total chunks:", len(chunks))

print("\nFirst chunk:")
print(chunks[0])

print("\nFirst embedding (vector):")
print(embeddings[0])
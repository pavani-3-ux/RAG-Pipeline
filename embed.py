from sentence_transformers import SentenceTransformer

model = SentenceTransformer('all-MiniLM-L6-v2')

with open("clean_text.txt", "r", encoding="utf-8") as f:
    text = f.read()

chunks = text.split(". ")

embeddings = model.encode(chunks)

# save to readable file
with open("embeddings_output.txt", "w", encoding="utf-8") as f:
    for i, (chunk, emb) in enumerate(zip(chunks, embeddings)):
        f.write(f"\n====================\n")
        f.write(f"CHUNK {i+1}\n")
        f.write(f"====================\n")
        f.write(chunk + "\n\n")
        f.write("EMBEDDING:\n")
        f.write(str(emb.tolist()))  # convert numpy → list
        f.write("\n")

print("✔ embeddings_output.txt created")
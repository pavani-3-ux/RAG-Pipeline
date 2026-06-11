def chunk_text(text, chunk_size=200):
    words = text.split()
    return [" ".join(words[i:i+chunk_size]) for i in range(0, len(words), chunk_size)]


# read file
with open("clean_text.txt", "r", encoding="utf-8") as f:
    text = f.read()

# create chunks
chunks = chunk_text(text)

# save output file
with open("chunks_output.txt", "w", encoding="utf-8") as f:
    for i, chunk in enumerate(chunks):
        f.write(f"\n====================\n")
        f.write(f"CHUNK {i+1}\n")
        f.write(f"====================\n")
        f.write(chunk)
        f.write("\n")

print("Chunking done ✔ - check chunks_output.txt file")
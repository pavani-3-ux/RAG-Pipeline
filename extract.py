import pdfplumber
print("library imported sucessfully")

pdf = pdfplumber.open(
    "Complete_AI_Fundamentals_Study_Material.pdf"
)
print(pdf)

print(len(pdf.pages))

print(pdf.pages[0].extract_text())

all_text = ""

with pdfplumber.open(
    "Complete_AI_Fundamentals_Study_Material.pdf"
) as pdf:

    for page in pdf.pages:
        text = page.extract_text()

        if text:
            all_text += text + "\n"

print(all_text)

with open(
    "extracted_text.txt",
    "w",
    encoding="utf-8"
) as f:
    f.write(all_text)
    print("done")












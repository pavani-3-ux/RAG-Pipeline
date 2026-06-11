import re

with open(
    "extracted_text.txt",
    "r",
    encoding="utf-8"
) as f:

    text = f.read()

# Extra blank lines remove
clean_text = re.sub(
    r'\n\s*\n+',
    '\n\n',
    text
)

# Extra spaces remove
clean_text = re.sub(
    r'[ \t]+',
    ' ',
    clean_text
)

with open(
    "clean_text.txt",
    "w",
    encoding="utf-8"
) as f:

    f.write(clean_text)

print("Cleaning Complete")
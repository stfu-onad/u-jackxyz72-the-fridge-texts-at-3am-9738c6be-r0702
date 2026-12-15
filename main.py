import os

LINE = (
    "3am. We need to talk about the cheese: it outlived your last relationship, "
    "and you only visit me when you're sad. We're both still here, though."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)

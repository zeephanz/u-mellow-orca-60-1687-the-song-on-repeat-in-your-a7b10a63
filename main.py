import os

LINE = (
    "Jeff Buckley's \"Hallelujah\" — I replay the audible breath "
    "before the first word, like someone about to tell me "
    "the truth gently."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)

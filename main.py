import os

SENTENCE = "Thank you for smiling at a stranger today — you have no idea how far that one smile just travelled."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(SENTENCE + "\n")

# ==========================================
# FILE HANDLING + JSON
# ==========================================
# Variables are lost when the program ends. Data saved in a file stays.

import json
from pathlib import Path

# The files will be created in the same folder as this .py file
FOLDER = Path(__file__).parent
notes_file = FOLDER / "notes.txt"
user_file = FOLDER / "user.json"


# ---------- 1. Write: "w" ----------
# "with" closes the file automatically when the work is done.
with open(notes_file, "w", encoding="utf-8") as file:
    file.write("First line\n")  # \n = new line
    file.write("Second line\n")


# ---------- 2. Add at the end: "a" (append) ----------
with open(notes_file, "a", encoding="utf-8") as file:
    file.write("Third line\n")


# ---------- 3. Read everything: "r" ----------
with open(notes_file, "r", encoding="utf-8") as file:
    print(file.read())


# ---------- 4. Read line by line ----------
with open(notes_file, "r", encoding="utf-8") as file:
    for line in file:
        print("->", line.strip())  # strip() removes the \n
# -> First line
# -> Second line
# -> Third line


# ==========================================
# JSON (save a dictionary or list in a file)
# ==========================================

# ---------- 5. Python <-> JSON text ----------
user = {"name": "Umar", "age": 22, "is_student": True}

text = json.dumps(user)  # JavaScript: JSON.stringify
print(text)              # {"name": "Umar", "age": 22, "is_student": true}

data = json.loads(text)  # JavaScript: JSON.parse
print(data["name"])      # Umar


# ---------- 6. Python <-> JSON file ----------
# dump/load   -> work with a file
# dumps/loads -> work with text (s = string)
with open(user_file, "w", encoding="utf-8") as file:
    json.dump(user, file, indent=2)

with open(user_file, "r", encoding="utf-8") as file:
    loaded = json.load(file)
print(loaded["age"])  # 22


# ---------- 7. Clean up ----------
# This deletes the practice files. To open and see them, comment out these two lines.
notes_file.unlink()
user_file.unlink()


# ---------- REMEMBER ----------
# "w" DELETES the old content. Use "a" if you want to keep it.
# "r" gives a FileNotFoundError if the file does not exist (see exceptions.py).


# ---------- PRACTICE ----------
# 1. Write the names of 3 friends in a file, then read and print them with numbers.
# 2. Save a product dictionary in a JSON file and read it back.

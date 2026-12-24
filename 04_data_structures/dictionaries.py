# ==========================================
# DICTIONARIES + DICTIONARY METHODS
# ==========================================
# A dictionary is like a JavaScript Object. It stores pairs of key: value.


# ---------- 1. Create and read ----------
user = {
    "name": "Umar",  # text keys need quotes
    "age": 22,
    "city": "Pune",
}
print(user["name"])  # Umar
# user.name does not work. This is different from JavaScript.


# ---------- 2. get() = the safe way ----------
# user["email"] gives an error (KeyError), because this key does not exist.
print(user.get("email"))           # None
print(user.get("email", "N/A"))    # N/A -> used when the key is missing


# ---------- 3. Add, change, remove ----------
user["email"] = "umar@example.com"  # add a new key
user["age"] = 23                    # change an old value
user.update({"city": "Delhi", "job": "Developer"})  # change or add many at once
job = user.pop("job")               # remove a key and get its value
print(job)   # Developer
print(user)  # {'name': 'Umar', 'age': 23, 'city': 'Delhi', 'email': 'umar@example.com'}


# ---------- 4. Check if a key exists ----------
print("name" in user)   # True
print("phone" in user)  # False


# ---------- 5. keys, values, items ----------
marks = {"Math": 90, "Science": 80}
print(list(marks.keys()))    # ['Math', 'Science']
print(list(marks.values()))  # [90, 80]
print(sum(marks.values()))   # 170

for subject, mark in marks.items():
    print(f"{subject}: {mark}")
# Math: 90
# Science: 80


# ---------- 6. A list of dictionaries (very common in real apps) ----------
products = [
    {"name": "Pen", "price": 10},
    {"name": "Book", "price": 50},
]
for product in products:
    print(product["name"], product["price"])
# Pen 10
# Book 50


# ---------- 7. Count things (very common) ----------
counts = {}
for letter in "banana":
    counts[letter] = counts.get(letter, 0) + 1
print(counts)  # {'b': 1, 'a': 3, 'n': 2}


# ---------- REMEMBER: which one should I use? ----------
# list  [ ]    -> items in order, can change
# tuple ( )    -> items in order, cannot change
# set   { }    -> only unique items
# dict  {k: v} -> find a value by its name


# ---------- PRACTICE ----------
# 1. Make a dictionary for your phone: brand, model, price. Then change the price.
# 2. Count how many times each letter appears in "hello world".

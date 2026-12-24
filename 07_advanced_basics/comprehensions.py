# ==========================================
# COMPREHENSIONS (make a list in one line)
# ==========================================
# This is Python's way to do what map and filter do in JavaScript.
#
# Formula:  [ what_you_want  for item in list  if condition ]


# ---------- 1. Loop vs comprehension ----------
numbers = [1, 2, 3, 4, 5]

# The long way
squares = []
for n in numbers:
    squares.append(n * n)
print(squares)  # [1, 4, 9, 16, 25]

# The short way, same answer
squares = [n * n for n in numbers]
print(squares)  # [1, 4, 9, 16, 25]


# ---------- 2. Filter (with if) ----------
evens = [n for n in numbers if n % 2 == 0]
print(evens)  # [2, 4]


# ---------- 3. With if-else ----------
# if-else goes at the BEGINNING
labels = ["even" if n % 2 == 0 else "odd" for n in numbers]
print(labels)  # ['odd', 'even', 'odd', 'even', 'odd']


# ---------- 4. Real example ----------
products = [
    {"name": "Pen", "price": 10},
    {"name": "Bag", "price": 500},
    {"name": "Shoes", "price": 900},
]
expensive = [p["name"] for p in products if p["price"] > 100]
print(expensive)  # ['Bag', 'Shoes']


# ---------- 5. Dictionary and set comprehension ----------
square_map = {n: n * n for n in range(1, 4)}
print(square_map)  # {1: 1, 2: 4, 3: 9}

lengths = {len(word) for word in ["hi", "ok", "hello"]}
print(lengths)  # {2, 5}


# ---------- REMEMBER ----------
# If a comprehension is hard to read, write a normal loop. That is perfectly fine.


# ---------- PRACTICE ----------
# 1. Change ["umar", "ali", "sara"] to UPPERCASE in one line.
# 2. In one line, find the numbers from 1 to 50 that can be divided by 7.

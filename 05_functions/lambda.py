# ==========================================
# LAMBDA FUNCTIONS
# ==========================================
# A lambda is a small one-line function without a name.
#
# JavaScript:  (x) => x * 2
# Python:      lambda x: x * 2


# ---------- 1. Normal function vs lambda ----------
def double(x):
    return x * 2


double_lambda = lambda x: x * 2  # only to explain; if it needs a name, use def

print(double(5))         # 10
print(double_lambda(5))  # 10


# ---------- 2. Real use: sorting ----------
products = [
    {"name": "Book", "price": 50},
    {"name": "Pen", "price": 10},
    {"name": "Bag", "price": 500},
]
products.sort(key=lambda product: product["price"])  # sort by price
for product in products:
    print(product["name"], product["price"])
# Pen 10
# Book 50
# Bag 500


# ---------- 3. With max and min ----------
most_expensive = max(products, key=lambda product: product["price"])
print(most_expensive["name"])  # Bag


# ---------- 4. map and filter ----------
numbers = [1, 2, 3, 4]
print(list(map(lambda n: n * 10, numbers)))         # [10, 20, 30, 40]
print(list(filter(lambda n: n % 2 == 0, numbers)))  # [2, 4]
# In Python, people usually use a list comprehension for this
# (see 07_advanced_basics/comprehensions.py).


# ---------- REMEMBER ----------
# A lambda can have only one expression, and you do not write 'return'.
# If the work needs two lines, use def.


# ---------- PRACTICE ----------
# 1. Sort ["banana", "fig", "apple"] by length using a lambda.

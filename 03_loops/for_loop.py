# ==========================================
# FOR LOOP + RANGE
# ==========================================
# A loop repeats the same work many times.
# Use a for loop when you know how many times to repeat, or have a list to go through.


# ---------- 1. Loop over a list ----------
# JavaScript: for (const fruit of fruits) { ... }
fruits = ["Apple", "Mango", "Banana"]
for fruit in fruits:
    print(fruit)
# Apple
# Mango
# Banana


# ---------- 2. range() = a series of numbers ----------
# range(5) -> 0, 1, 2, 3, 4   (5 is NOT included)
for i in range(5):
    print(i, end=" ")  # 0 1 2 3 4
print()  # move to a new line

# range(start, stop)
for i in range(1, 6):
    print(i, end=" ")  # 1 2 3 4 5
print()

# range(start, stop, step)
for i in range(0, 11, 2):
    print(i, end=" ")  # 0 2 4 6 8 10
print()

# Count backwards
for i in range(5, 0, -1):
    print(i, end=" ")  # 5 4 3 2 1
print()


# ---------- 3. Loop over text ----------
for letter in "Hi!":
    print(letter, end="-")  # H-i-!-
print()


# ---------- 4. enumerate() = get the number and the value ----------
for position, fruit in enumerate(fruits, start=1):
    print(f"{position}. {fruit}")
# 1. Apple
# 2. Mango
# 3. Banana


# ---------- 5. Find a total (very common) ----------
prices = [10, 20, 30]
total = 0
for price in prices:
    total += price
print(total)  # 60


# ---------- 6. A loop inside a loop ----------
for row in range(1, 4):
    for star in range(row):
        print("*", end="")
    print()
# *
# **
# ***


# ---------- REMEMBER ----------
# The last number of range is not included. For 1 to 10, write range(1, 11).


# ---------- PRACTICE ----------
# 1. Print the table of 5: 5 x 1 = 5 ... 5 x 10 = 50
# 2. Find the sum of all numbers from 1 to 100. (Answer: 5050)

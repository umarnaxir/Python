# ==========================================
# TUPLES
# ==========================================
# A tuple is like a list, but you CANNOT change it after you create it.
# A list uses [ ], a tuple uses ( ).


# ---------- 1. Create and read ----------
days = ("Mon", "Tue", "Wed")
print(days[0])    # Mon
print(days[-1])   # Wed
print(len(days))  # 3
print(days[:2])   # ('Mon', 'Tue')


# ---------- 2. You cannot change it ----------
# days[0] = "Sun"  -> gives a TypeError


# ---------- 3. Unpacking = take out all values at once ----------
# JavaScript: const [x, y] = point
point = (10, 20)
x, y = point
print(x, y)  # 10 20


# ---------- 4. Get two values from a function ----------
def min_max(numbers):
    return min(numbers), max(numbers)  # this is a tuple


smallest, biggest = min_max([4, 1, 9])
print(smallest, biggest)  # 1 9


# ---------- 5. A tuple with one value ----------
print(type((5)))   # <class 'int'>   -> not a tuple!
print(type((5,)))  # <class 'tuple'> -> the comma is needed


# ---------- REMEMBER ----------
# List  -> for things that will change (todo list, shopping cart)
# Tuple -> for things that stay fixed (days of the week, x-y position, RGB color)


# ---------- PRACTICE ----------
# 1. Store your date of birth as a tuple (day, month, year), unpack it and print it.

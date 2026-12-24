# ==========================================
# SETS
# ==========================================
# A set keeps only unique values. Duplicates are removed automatically.
# A set has no fixed order, so set[0] does not work.


# ---------- 1. Create a set ----------
numbers = {1, 2, 2, 3, 3, 3}
print(numbers)  # {1, 2, 3}


# ---------- 2. Most common use: remove duplicates from a list ----------
names = ["Ali", "Sara", "Ali", "Umar"]
unique_names = set(names)
print(len(unique_names))     # 3
print(sorted(unique_names))  # ['Ali', 'Sara', 'Umar']


# ---------- 3. Add and remove ----------
colors = {"red", "green"}
colors.add("blue")
colors.discard("green")  # no error if the item is missing (remove() gives an error)
print(sorted(colors))    # ['blue', 'red']
print("red" in colors)   # True


# ---------- 4. Compare two sets ----------
cricket = {"Ali", "Umar", "Sara"}
football = {"Umar", "Zoya"}
print(sorted(cricket | football))  # ['Ali', 'Sara', 'Umar', 'Zoya'] -> everyone
print(cricket & football)          # {'Umar'}          -> in both sets
print(sorted(cricket - football))  # ['Ali', 'Sara']   -> only in cricket


# ---------- REMEMBER ----------
# {} is an empty dictionary, not a set. For an empty set, write set().
print(type({}))     # <class 'dict'>
print(type(set()))  # <class 'set'>


# ---------- PRACTICE ----------
# 1. How many unique numbers are in [1, 2, 2, 5, 5, 9]? (Answer: 4)
# 2. Make one set of your favourite movies and one of a friend's. Find the common ones.

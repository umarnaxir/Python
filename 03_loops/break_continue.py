# ==========================================
# BREAK, CONTINUE, PASS
# ==========================================
# break    -> stop the whole loop
# continue -> skip this round and go to the next one
# pass     -> do nothing (fills an empty place)


# ---------- 1. break ----------
for i in range(1, 10):
    if i == 4:
        break
    print(i, end=" ")  # 1 2 3
print()


# ---------- 2. continue ----------
for i in range(1, 6):
    if i == 3:
        continue
    print(i, end=" ")  # 1 2 4 5   (3 was skipped)
print()


# ---------- 3. Real example: search ----------
names = ["Ali", "Sara", "Umar", "Zoya"]
for name in names:
    if name == "Umar":
        print("Found!")
        break  # we found it, so there is no need to look further


# ---------- 4. Real example: skip bad data ----------
marks = [80, -1, 65, -1, 90]  # -1 means absent
total = 0
for mark in marks:
    if mark == -1:
        continue
    total += mark
print(total)  # 235


# ---------- 5. pass ----------
# An empty block gives an error in Python, so we write pass.
for i in range(3):
    pass  # I will write this code later


# ---------- REMEMBER ----------
# With a loop inside a loop, break stops only the loop it is written in.


# ---------- PRACTICE ----------
# 1. Print 1 to 20, but skip the multiples of 5 (5, 10, 15, 20).
# 2. In [3, 8, 12, 5, 20], find the first number bigger than 10 and stop. (Answer: 12)

# ==========================================
# OPERATORS
# ==========================================
# An operator is a symbol or word that does some work: + - * / == and or


# ---------- 1. Math ----------
a = 10
b = 3
print(a + b)   # 13
print(a - b)   # 7
print(a * b)   # 30
print(a / b)   # 3.3333333333333335 -> division always gives a float
print(a // b)  # 3    -> only the whole part
print(a % b)   # 1    -> the remainder
print(a ** b)  # 1000 -> power: 10 x 10 x 10

# A common use of %: check if a number is even or odd
print(8 % 2)  # 0 -> even
print(7 % 2)  # 1 -> odd


# ---------- 2. Compare (the answer is True or False) ----------
print(5 == 5)    # True  -> are they equal?
print(5 != 3)    # True  -> are they different?
print(5 > 3)     # True
print(5 <= 3)    # False
print(5 == "5")  # False -> works like === in JavaScript. Python has no ===.


# ---------- 3. Logic ----------
# JavaScript:  &&   ||   !
# Python:      and  or   not
age = 20
has_id = True
print(age >= 18 and has_id)  # True  -> both must be true
print(age < 18 or has_id)    # True  -> at least one must be true
print(not has_id)            # False -> gives the opposite


# ---------- 4. Short form ----------
score = 10
score += 5   # same as: score = score + 5
print(score)  # 15
score -= 3
print(score)  # 12
# Python does NOT have score++. Write score += 1.


# ---------- 5. in = "is it inside?" ----------
print("a" in "apple")      # True
print(3 in [1, 2, 3])      # True
print(9 not in [1, 2, 3])  # True


# ---------- REMEMBER ----------
# =  stores a value       ->  age = 20
# == compares two values  ->  age == 20


# ---------- PRACTICE ----------
# 1. Divide 17 by 5 using /, // and %. Guess all three answers first, then run it.
# 2. Check if 45 is between 10 and 50 (use and).

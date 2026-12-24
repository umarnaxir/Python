# ==========================================
# VARIABLES
# ==========================================
# A variable is a box with a name. You keep a value inside it.
# JavaScript:  let name = "Umar";
# Python:      name = "Umar"      (no let/const, no semicolon)


# ---------- 1. Create a variable ----------
name = "Umar"
age = 22
print(name)  # Umar
print(age)   # 22


# ---------- 2. Change the value ----------
age = 23
print(age)  # 23


# ---------- 3. Many variables in one line ----------
x, y, z = 1, 2, 3
print(x, y, z)  # 1 2 3


# ---------- 4. Swap two variables ----------
a = 10
b = 20
a, b = b, a
print(a, b)  # 20 10


# ---------- 5. Rules for names ----------
first_name = "Ali"   # correct: Python uses snake_case
user2 = "Sara"       # correct: a number can come at the end
# 2user = "Sara"     # wrong: a name cannot start with a number
# first-name = "A"   # wrong: a dash (-) is not allowed
# class = "10th"     # wrong: 'class' is a word reserved by Python
print(first_name, user2)  # Ali Sara

# Capital and small letters are different: age and Age are two variables.


# ---------- 6. Constants (values that should not change) ----------
# Python has no 'const'. We write the name in CAPITALS
# to tell everyone: please do not change this.
PI = 3.14
print(PI)  # 3.14


# ---------- REMEMBER ----------
# "=" does not mean "is equal to".
# It means "store the value on the right in the name on the left".


# ---------- PRACTICE ----------
# 1. Store your name, city and age in variables and print them.
# 2. Create two variables and swap their values.

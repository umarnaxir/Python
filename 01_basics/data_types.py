# ==========================================
# DATA TYPES + TYPE CONVERSION
# ==========================================
# A data type tells what kind of value we have (number, text, true/false).


# ---------- 1. The four basic types ----------
age = 22            # int   -> whole number
price = 99.5        # float -> number with a decimal point
name = "Umar"       # str   -> text (inside quotes)
is_student = True   # bool  -> True or False (capital T and F!)


# ---------- 2. Check the type with type() ----------
print(type(age))         # <class 'int'>
print(type(price))       # <class 'float'>
print(type(name))        # <class 'str'>
print(type(is_student))  # <class 'bool'>


# ---------- 3. None = "nothing here yet" ----------
# Similar to null in JavaScript.
result = None
print(result)  # None


# ==========================================
# TYPE CONVERSION (changing one type to another)
# ==========================================

# ---------- 4. Text to number ----------
text = "10"
print(text + "5")     # 105  -> both are text, so they are joined
print(int(text) + 5)  # 15   -> now it is a number, so they are added
print(float("3.5"))   # 3.5


# ---------- 5. Number to text ----------
marks = 90
print("Marks: " + str(marks))  # Marks: 90
# "Marks: " + marks  gives a TypeError.
# JavaScript converts automatically, Python does not.


# ---------- 6. float to int ----------
print(int(9.99))  # 9 -> the decimal part is removed, it is not rounded
print(round(9.99))  # 10 -> use round() when you want rounding


# ---------- 7. Convert to bool ----------
# Zero, None and empty things are False. Almost everything else is True.
print(bool(0))      # False
print(bool(""))     # False
print(bool([]))     # False -> careful: in JavaScript [] is true
print(bool("hi"))   # True
print(bool(5))      # True


# ---------- REMEMBER ----------
# int("abc") gives an error, because "abc" cannot become a number.


# ---------- PRACTICE ----------
# 1. Convert "25" and "30" (both text) to numbers and add them. Answer: 55
# 2. Use int() and round() on 7.8 and see the difference.

# ==========================================
# COMMENTS
# ==========================================
# A comment is a note for people. Python does not run it.


# ---------- 1. Single-line comment ----------
# JavaScript: // comment
# Python:     # comment
print("Hello")  # you can also write a comment at the end of a line


# ---------- 2. Comment on many lines ----------
# Put # in front of every line.
# VS Code shortcut: select the lines and press Cmd + / (Mac) or Ctrl + / (Windows)


# ---------- 3. Docstring ----------
# The first line inside a function, written in """ """, explains what it does.
def add(a, b):
    """Return the sum of two numbers."""
    return a + b


print(add(2, 3))    # 5
print(add.__doc__)  # Return the sum of two numbers.
# (def creates a function. You will learn it in 05_functions.)


# ---------- 4. Turn off some code for a while ----------
# print("This line will not run")


# ---------- 5. Good and bad comments ----------
# Bad: repeats what the code already shows
price = 100  # set price to 100

# Good: explains WHY
total = price * 1.18  # 18% tax must be added to every bill
print(total)  # 118.0


# ---------- PRACTICE ----------
# 1. Turn one of the print lines above into a comment and run the file again.

# ==========================================
# IF, ELIF, ELSE
# ==========================================
# Use these to make decisions in your code.
#
# JavaScript:  if (age >= 18) { ... }
# Python:      if age >= 18:
#                  ...
#
# Python does not use { }. The lines inside start with 4 spaces (indentation).
# These spaces tell Python which lines belong to the 'if'.


# ---------- 1. if ----------
age = 20
if age >= 18:
    print("You can vote")  # this runs


# ---------- 2. if + else ----------
number = 7
if number % 2 == 0:
    print("Even")
else:
    print("Odd")  # this runs


# ---------- 3. if + elif + else ----------
# elif is the same as else if in JavaScript
marks = 75
if marks >= 90:
    print("Grade A")
elif marks >= 70:
    print("Grade B")  # this runs
elif marks >= 50:
    print("Grade C")
else:
    print("Fail")
# Python checks from top to bottom. The first true condition runs, the rest are skipped.


# ---------- 4. if-else in one line ----------
# JavaScript: age >= 18 ? "Adult" : "Child"
status = "Adult" if age >= 18 else "Child"
print(status)  # Adult


# ---------- 5. Check if something is empty ----------
name = ""
if name:
    print(f"Hello {name}")
else:
    print("Name is empty")  # this runs, because "" counts as False


# ---------- REMEMBER ----------
# 1. Always put a colon (:) at the end of if, elif and else lines.
# 2. Start the inside lines with 4 spaces, or you get an IndentationError.


# ---------- PRACTICE ----------
# 1. Take a number and print whether it is positive, negative or zero.
# 2. Take a temperature: above 35 print "Hot", 20 to 35 "Nice", below 20 "Cold".

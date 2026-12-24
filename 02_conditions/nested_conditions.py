# ==========================================
# NESTED CONDITIONS (an if inside another if)
# ==========================================
# Use this when the second check matters ONLY if the first one is true.


# ---------- 1. Basic example ----------
age = 20
has_ticket = True

if age >= 18:
    if has_ticket:
        print("You can watch the movie")  # this runs
    else:
        print("Please buy a ticket first")
else:
    print("This movie is for adults only")


# ---------- 2. Login example ----------
username = "admin"
password = "wrong"

if username == "admin":
    if password == "1234":
        print("Login successful")
    else:
        print("Wrong password")  # this runs
else:
    print("User not found")


# ---------- 3. When NOT to nest ----------
# If you do not need a different message for each case, one if with 'and' is enough:
if age >= 18 and has_ticket:
    print("Come in")  # this runs


# ---------- REMEMBER ----------
# Each inner if moves 4 more spaces to the right.
# More than 2 levels is hard to read. Try 'and' or elif instead.


# ---------- PRACTICE ----------
# 1. ATM: first check if the PIN is correct. If it is, check if the balance is enough.
#    Use three messages: "Wrong PIN", "Not enough balance", "Cash withdrawn".

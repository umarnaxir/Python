# ==========================================
# PARAMETERS, ARGUMENTS, DEFAULT ARGUMENTS
# ==========================================
# Parameter = the name used when you create the function  -> def greet(name)
# Argument  = the value given when you call the function  -> greet("Umar")


# ---------- 1. Give values in order ----------
def introduce(name, age):
    print(f"{name} is {age} years old")


introduce("Umar", 22)  # Umar is 22 years old


# ---------- 2. Give values by name (order does not matter) ----------
introduce(age=30, name="Sara")  # Sara is 30 years old


# ---------- 3. Default argument ----------
# The default is used when you do not give a value.
def greet(name, message="Hello"):
    print(f"{message} {name}")


greet("Ali")             # Hello Ali
greet("Ali", "Welcome")  # Welcome Ali
# Parameters with a default value come after the ones without.


# ---------- 4. *args = any number of values ----------
# JavaScript: (...numbers)
def add_all(*numbers):
    return sum(numbers)  # numbers is a tuple


print(add_all(1, 2))        # 3
print(add_all(1, 2, 3, 4))  # 10


# ---------- 5. **kwargs = any number of named values ----------
def show_profile(**details):
    for key, value in details.items():  # details is a dictionary
        print(f"{key}: {value}")


show_profile(name="Umar", city="Pune")
# name: Umar
# city: Pune


# ---------- REMEMBER: do not use a list as a default ----------
# def add_item(item, cart=[])  -> wrong! Every call shares the same list.
def add_item(item, cart=None):  # correct way
    if cart is None:
        cart = []
    cart.append(item)
    return cart


print(add_item("Pen"))   # ['Pen']
print(add_item("Book"))  # ['Book']


# ---------- PRACTICE ----------
# 1. Write power(number, exp=2). power(5) -> 25, power(2, 3) -> 8
# 2. Write average(*numbers). average(10, 20, 30) -> 20.0

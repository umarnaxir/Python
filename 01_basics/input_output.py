# ==========================================
# INPUT AND OUTPUT
# ==========================================
# print() = show something on the screen   (JavaScript: console.log)
# input() = ask the user for something     (JavaScript: prompt)
#
# This file asks you questions: type the answer in the terminal and press Enter.


# ---------- 1. print ----------
print("Hello")
print("Apple", "Mango", "Banana")           # Apple Mango Banana
print("Apple", "Mango", sep=" | ")          # Apple | Mango
print("Loading", end="... ")                # end= stops print from starting a new line
print("Done")                               # the screen shows: Loading... Done


# ---------- 2. f-string (the most useful way) ----------
# JavaScript: `Hello ${name}`
# Python:     f"Hello {name}"
item = "Pen"
price = 10
print(f"The price of a {item} is {price} rupees")  # The price of a Pen is 10 rupees
print(f"2 pens = {price * 2}")                     # 2 pens = 20
print(f"{3.14159:.2f}")                            # 3.14 -> only 2 decimal places


# ---------- 3. input ----------
name = input("What is your name? ")
print(f"Hello {name}!")


# ---------- 4. Use int() when you need a number ----------
# input() ALWAYS gives text (str), even if the user types 22.
age = int(input("How old are you (in numbers)? "))
print(f"Next year you will be {age + 1}")


# ---------- REMEMBER ----------
# Without int(), age + 1 gives an error, because Python cannot add text and a number.


# ---------- PRACTICE ----------
# 1. Ask the user for two numbers and print their sum.
# 2. Ask for a name and a city, then print both in one line using an f-string.

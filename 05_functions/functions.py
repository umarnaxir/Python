# ==========================================
# FUNCTIONS + RETURN + SCOPE
# ==========================================
# A function is a piece of code with a name. Write it once, use it many times.
#
# JavaScript:  function greet() { ... }
# Python:      def greet():
#                  ...


# ---------- 1. Create and call ----------
def greet():
    print("Hello, welcome!")


greet()  # Hello, welcome!
greet()  # call it as many times as you want


# ---------- 2. return = give back an answer ----------
def add(a, b):
    return a + b


result = add(5, 3)
print(result)       # 8
print(result * 10)  # 80 -> you can use the answer again


# ---------- 3. print vs return (this confuses most beginners) ----------
def with_print(a, b):
    print(a + b)  # only shows the answer on the screen


def with_return(a, b):
    return a + b  # gives the answer back


x = with_print(2, 3)   # shows 5 on the screen
print(x)               # None -> nothing was given back
y = with_return(2, 3)
print(y)               # 5


# ---------- 4. return ends the function ----------
def check_age(age):
    if age < 18:
        return "Child"
    return "Adult"  # no else needed


print(check_age(15))  # Child
print(check_age(25))  # Adult


# ==========================================
# SCOPE (where a variable can be used)
# ==========================================

# ---------- 5. Local and global ----------
city = "Pune"  # global: created outside, can be read everywhere


def show():
    food = "Biryani"  # local: exists only inside this function
    print(city, food)


show()  # Pune Biryani
# print(food)  -> NameError, because food does not exist outside the function


# ---------- 6. A local variable does not change the global one ----------
score = 10


def change():
    score = 99  # this is a NEW local variable
    print("Inside:", score)


change()                 # Inside: 99
print("Outside:", score)  # Outside: 10

# You can write 'global score' to change the outside variable, but avoid it.
# Better: pass the value as a parameter and return the new value.


# ---------- PRACTICE ----------
# 1. Write is_even(number) that returns True or False.
# 2. Write area(length, width) that returns the area of a rectangle.

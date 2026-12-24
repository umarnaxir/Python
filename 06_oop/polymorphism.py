# ==========================================
# POLYMORPHISM (one name, different work)
# ==========================================
# Classes can have a method with the same name, and each does it in its own way.


# ---------- 1. Python already does this ----------
print(len("Hello"))    # 5 -> counts letters
print(len([1, 2, 3]))  # 3 -> counts items
print(2 + 3)           # 5  -> adds numbers
print("2" + "3")       # 23 -> joins text


# ---------- 2. In your own classes ----------
class Shape:
    def area(self):
        return 0


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius ** 2


# Benefit: the loop does not need to know which shape it has.
shapes = [Rectangle(4, 5), Circle(10)]
for shape in shapes:
    print(shape.area())
# 20
# 314.0


# ---------- 3. It works without inheritance too ----------
# Python only checks if the object has the method (this is called duck typing).
class Card:
    def pay(self, amount):
        print(f"Paid {amount} by card")


class Cash:
    def pay(self, amount):
        print(f"Paid {amount} in cash")


def checkout(method, amount):
    method.pay(amount)


checkout(Card(), 500)  # Paid 500 by card
checkout(Cash(), 200)  # Paid 200 in cash


# ---------- REMEMBER: OOP in short ----------
# Class         -> the plan
# Object        -> a thing made from the plan
# Encapsulation -> keep data safe inside
# Inheritance   -> get things from a parent
# Polymorphism  -> one name, different work


# ---------- PRACTICE ----------
# 1. Make Cat, Dog and Cow classes, each with a speak() method. Call them all in a loop.

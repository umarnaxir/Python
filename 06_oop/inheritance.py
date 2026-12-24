# ==========================================
# INHERITANCE
# ==========================================
# A child class gets everything from its parent class.
# Benefit: you do not write the same code again.
#
# JavaScript:  class Dog extends Animal
# Python:      class Dog(Animal):


# ---------- 1. Basic ----------
class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f"{self.name} is eating")


class Dog(Animal):  # Dog gets everything from Animal
    def bark(self):
        print(f"{self.name}: Woof!")


dog = Dog("Tommy")
dog.eat()   # Tommy is eating -> from the parent
dog.bark()  # Tommy: Woof!    -> its own method


# ---------- 2. super() = use the parent's method ----------
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def show(self):
        print(f"{self.name}, salary {self.salary}")


class Developer(Employee):
    def __init__(self, name, salary, language):
        super().__init__(name, salary)  # the parent sets name and salary
        self.language = language        # the child adds its own data

    def show(self):  # replace the parent's method (this is called overriding)
        super().show()
        print(f"Language: {self.language}")


dev = Developer("Umar", 50000, "Python")
dev.show()
# Umar, salary 50000
# Language: Python


# ---------- 3. isinstance() = which class does it belong to? ----------
print(isinstance(dev, Developer))  # True
print(isinstance(dev, Employee))   # True -> a Developer is also an Employee


# ---------- REMEMBER ----------
# Use inheritance only when "is a" sounds right:
# A Dog IS an Animal (correct).  A Car IS an Engine (wrong, a Car HAS an engine).


# ---------- PRACTICE ----------
# 1. Make a Vehicle class (brand). Then make a Bike class from it with an extra 'has_gear'.

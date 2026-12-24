# ==========================================
# CLASSES, __init__ (CONSTRUCTOR), SELF
# ==========================================
# Class  = a plan (blueprint)          -> the design of a house
# Object = a thing made from that plan -> the real house
# You can build many houses from one design.


# ---------- 1. Your first class ----------
class Student:
    # __init__ runs automatically when an object is created.
    # JavaScript: constructor(name, marks) { this.name = name; }
    def __init__(self, name, marks):
        self.name = name    # self is like 'this' in JavaScript
        self.marks = marks

    # A function inside a class is called a method
    def show(self):
        print(f"{self.name}: {self.marks}")

    def has_passed(self):
        return self.marks >= 40


# ---------- 2. Create objects ----------
# JavaScript needs 'new', Python does not.
student1 = Student("Umar", 85)
student2 = Student("Ali", 30)

student1.show()               # Umar: 85
student2.show()               # Ali: 30
print(student1.has_passed())  # True
print(student2.has_passed())  # False


# ---------- 3. What is self? ----------
# self means "the object that called the method".
# student1.show()  -> self is student1
# student2.show()  -> self is student2
# Behind the scenes, Python does this:
Student.show(student1)  # Umar: 85


# ---------- REMEMBER ----------
# 1. The first parameter of these methods is always self.
# 2. You do not pass self when calling: student1.show()
# 3. __init__ has TWO underscores on each side.
# 4. Class names start with a capital letter: Student, BankAccount


# ---------- PRACTICE ----------
# 1. Make a Car class with brand and speed. Add a method accelerate()
#    that increases the speed by 10.

# ==========================================
# OBJECTS + ENCAPSULATION
# ==========================================


# ---------- 1. Every object has its own data ----------
class Dog:
    sound = "Woof"  # class variable: shared by all dogs

    def __init__(self, name):
        self.name = name  # instance variable: each dog has its own

    # Decides what print(dog) shows
    def __str__(self):
        return f"Dog: {self.name}"


dog1 = Dog("Tommy")
dog2 = Dog("Bruno")
print(dog1.name, dog1.sound)  # Tommy Woof
print(dog2.name, dog2.sound)  # Bruno Woof
print(dog1)                   # Dog: Tommy


# ---------- 2. Change the data of an object ----------
dog1.name = "Rocky"
print(dog1.name)  # Rocky
print(dog2.name)  # Bruno -> the other dog did not change


# ---------- 3. A list of objects ----------
for dog in [dog1, dog2]:
    print(dog)
# Dog: Rocky
# Dog: Bruno


# ==========================================
# ENCAPSULATION (keeping data safe)
# ==========================================
# Think of an ATM: you cannot take the cash directly. The machine checks first,
# then gives it to you. In the same way, we change data through methods.


# ---------- 4. Bank account ----------
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner        # public: anyone can use it
        self.__balance = balance  # private: __ means do not touch it from outside

    def deposit(self, amount):
        if amount <= 0:
            print("Invalid amount")
            return
        self.__balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid amount")
            return
        if amount > self.__balance:
            print("Not enough balance")
            return
        self.__balance -= amount

    def get_balance(self):
        return self.__balance


account = BankAccount("Umar", 1000)
account.deposit(500)
account.withdraw(5000)        # Not enough balance
account.withdraw(200)
print(account.get_balance())  # 1300
# print(account.__balance)    -> AttributeError, it is hidden from outside


# ---------- REMEMBER ----------
# name    -> public, anyone can use it
# _name   -> "please do not touch" (only a hint, Python does not stop you)
# __name  -> cannot be used directly from outside


# ---------- PRACTICE ----------
# 1. Make a Mobile class with __battery. Add the methods charge() and use().
#    The battery must never go below 0 or above 100.

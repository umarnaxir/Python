# ==========================================
# MODULES, IMPORTS, PIP, VIRTUAL ENVIRONMENT
# ==========================================
# A module is any .py file whose code you can use in another file.


# ---------- 1. Modules that come with Python ----------
import math
import random
from datetime import date  # import only one thing
import statistics as stats  # give it a short name

print(math.sqrt(25))            # 5.0
print(math.ceil(4.2))           # 5
print(random.randint(1, 6))     # any number from 1 to 6 (can change on every run)
print(random.choice(["A", "B"]))  # A or B
print(date.today())             # today's date
print(stats.mean([10, 20, 30]))  # 20


# ---------- 2. Import your own file ----------
# Suppose the same folder has helper.py with a function add():
#
#   import helper
#   print(helper.add(2, 3))
#
#   from helper import add
#   print(add(2, 3))


# ---------- 3. if __name__ == "__main__" ----------
# It means: "run this code only when this file is run directly,
# not when another file imports it."
def main():
    print("This file was run directly")


if __name__ == "__main__":
    main()  # This file was run directly


# ==========================================
# PIP (like npm in JavaScript)
# ==========================================
# pip installs code (packages) written by other people.
# Type these commands in the TERMINAL, not in a Python file:
#
#   pip install requests              -> install a package
#   pip list                          -> see what is installed
#   pip uninstall requests            -> remove a package
#   pip freeze > requirements.txt     -> save the list (like package.json)
#   pip install -r requirements.txt   -> install everything from the list


# ==========================================
# VIRTUAL ENVIRONMENT (like node_modules in JavaScript)
# ==========================================
# It keeps the packages of each project separate, so they do not conflict.
# In the terminal, inside your project folder:
#
#   python3 -m venv .venv         -> 1. create it (only once)
#   source .venv/bin/activate     -> 2. turn it on (Mac/Linux)
#   .venv\Scripts\activate        ->    turn it on (Windows)
#   pip install requests          -> 3. now install packages
#   deactivate                    -> 4. turn it off
#
# When it is on, you see (.venv) at the start of the terminal line.


# ---------- REMEMBER ----------
# 1. Turn on the virtual environment first, THEN use pip install.
# 2. Do not name your own file random.py or math.py. It can hide the real module.


# ---------- PRACTICE ----------
# 1. Use random to create a 6-digit OTP.
# 2. Create helper.py in this folder, write a function in it and import it here.

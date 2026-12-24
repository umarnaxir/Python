# ==========================================
# EXCEPTION HANDLING (dealing with errors)
# ==========================================
# When an error happens, the program stops. With try/except you can handle the error.
#
# JavaScript:  try { } catch (e) { }
# Python:      try:  except Exception as e:


# ---------- 1. Basic ----------
try:
    number = int("abc")
    print(number)
except ValueError:
    print("This is not a number")  # this runs

print("The program is still running")  # it did not stop


# ---------- 2. Different errors, different answers ----------
def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Cannot divide by zero"
    except TypeError:
        return "Please give numbers only"


print(divide(10, 2))    # 5.0
print(divide(10, 0))    # Cannot divide by zero
print(divide(10, "a"))  # Please give numbers only


# ---------- 3. See the error message ----------
try:
    print([1, 2, 3][10])
except IndexError as error:
    print("Error:", error)  # Error: list index out of range


# ---------- 4. else and finally ----------
try:
    result = 10 / 2
except ZeroDivisionError:
    print("There was an error")
else:
    print("All good:", result)  # All good: 5.0 -> runs only when there is no error
finally:
    print("I always run")  # I always run -> error or no error


# ---------- 5. raise = create an error yourself ----------
def set_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative")
    return age


try:
    set_age(-5)
except ValueError as error:
    print(error)  # Age cannot be negative


# ---------- COMMON ERRORS AND THEIR MEANING ----------
# SyntaxError       -> a writing mistake (missing colon or bracket)
# IndentationError  -> wrong spaces at the start of a line
# NameError         -> the variable does not exist, or the spelling is wrong
# TypeError         -> wrong type ("5" + 5)
# ValueError        -> right type, wrong value (int("abc"))
# IndexError        -> the list does not have that many items
# KeyError          -> the dictionary does not have that key
# FileNotFoundError -> the file does not exist
#
# How to read an error: read the LAST line first. It tells you the real reason.


# ---------- REMEMBER ----------
# Do not write 'except:' alone, because it hides every error. Name the error you expect.


# ---------- PRACTICE ----------
# 1. Ask the user for a number. If it is wrong, show "Please type a valid number".
# 2. Try to open a file that does not exist and handle the FileNotFoundError.

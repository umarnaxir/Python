# ==========================================
# PROJECT 1: CALCULATOR
# ==========================================
# Topics used: functions, while loop, if/elif, input, exceptions
# Run it:      python3 08_projects/calculator.py


def calculate(a, operator, b):
    """Take two numbers and an operator, and return the answer."""
    if operator == "+":
        return a + b
    elif operator == "-":
        return a - b
    elif operator == "*":
        return a * b
    elif operator == "/":
        return a / b
    raise ValueError("The operator must be + - * or /")


def ask_number(message):
    """Keep asking until the user types a valid number."""
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Please type a valid number, like 10 or 2.5")


def main():
    print("=== CALCULATOR ===")

    while True:
        first = ask_number("First number: ")
        operator = input("Operator (+ - * /): ").strip()
        second = ask_number("Second number: ")

        try:
            answer = calculate(first, operator, second)
            # :.10g shows 5 instead of 5.0, with up to 10 digits
            print(f"Answer: {first:.10g} {operator} {second:.10g} = {answer:.10g}")
        except ZeroDivisionError:
            print("Cannot divide by zero")
        except ValueError as error:
            print(error)

        again = input("Calculate again? (y/n): ").strip().lower()
        if again != "y":
            print("Bye!")
            break


if __name__ == "__main__":
    main()


# ---------- TRY IT YOURSELF ----------
# 1. Add the % and ** operators.
# 2. Save all answers in a list and show the history at the end.

# ==========================================
# CALCULATOR IN THE BROWSER
# ==========================================
# Run all projects:  streamlit run 08_projects/app.py
# Run only this one: streamlit run 08_projects/calculator_app.py
#
# HOW IT WORKS
# We keep the sum as a list of small texts: ["4840", "+", "120", "/", "30"]
# Every key changes this list. Then Streamlit runs the file again
# and shows the new list on the screen.

import streamlit as st

from calculator import calculate  # we reuse the function from calculator.py
from style import load_css

OPERATORS = {"+": "+", "-": "−", "*": "×", "/": "÷"}  # what we save: what we show
MAX_DIGITS = 15

# session_state is Streamlit's memory. Normal variables are lost on every run.
memory = st.session_state
if "tokens" not in memory:
    memory.tokens = []        # the sum
    memory.finished = False   # True after "=" was pressed
    memory.error = ""
    memory.history = []
    memory.dark = False


# ---------- Math ----------
def solve(tokens):
    """Find the answer. Like in school, x and ÷ come before + and -."""
    # Step 1: do only * and /
    parts = [float(tokens[0])]
    for i in range(1, len(tokens), 2):
        operator, number = tokens[i], float(tokens[i + 1])
        if operator in "*/":
            parts[-1] = calculate(parts[-1], operator, number)
        else:
            parts += [operator, number]

    # Step 2: do + and - from left to right
    answer = parts[0]
    for i in range(1, len(parts), 2):
        answer = calculate(answer, parts[i], parts[i + 1])

    if abs(answer) == float("inf"):
        raise OverflowError
    return f"{answer:.10g}"  # up to 10 digits, 5 instead of 5.0


# ---------- Text for the screen ----------
def with_commas(number):
    """Change "4840.5" to "4,840.5"."""
    if "e" in number or number == "-":  # very big numbers look like 1e+20
        return number.replace("-", "−")
    sign = "−" if number.startswith("-") else ""
    whole, dot, decimals = number.lstrip("-").partition(".")
    return f"{sign}{int(whole):,}{dot}{decimals}"


def as_text(tokens):
    return " ".join(OPERATORS.get(t) or with_commas(t) for t in tokens)


# ---------- Keys ----------
def ends_with_number():
    return bool(memory.tokens) and memory.tokens[-1] not in OPERATORS


def press_digit(digit):
    if memory.finished:  # a new sum starts after "="
        clear()
    tokens = memory.tokens
    if tokens == ["-"]:  # a minus at the start makes a negative number
        tokens[0] = "-" + digit
    elif not ends_with_number():
        tokens.append(digit)
    elif tokens[-1] in ("0", "-0"):  # 0 then 5 is 5, not 05
        tokens[-1] = tokens[-1].replace("0", digit)
    elif len(tokens[-1]) < MAX_DIGITS:
        tokens[-1] += digit


def press_dot():
    if memory.finished or not ends_with_number():
        press_digit("0")
    if "." not in memory.tokens[-1]:
        memory.tokens[-1] += "."


def press_operator(operator):
    memory.finished = False
    if ends_with_number():
        memory.tokens.append(operator)
    elif len(memory.tokens) > 1:  # change the last operator
        memory.tokens[-1] = operator
    elif operator == "-":
        memory.tokens = ["-"]


def press_percent():
    if ends_with_number():
        memory.tokens[-1] = f"{float(memory.tokens[-1]) / 100:.10g}"


def press_back():
    if memory.finished:
        clear()
    elif memory.tokens:
        shorter = memory.tokens[-1][:-1]
        if "e" in shorter or shorter == "-" and len(memory.tokens) > 1:
            shorter = ""
        if shorter:
            memory.tokens[-1] = shorter
        else:
            memory.tokens.pop()


def press_equals():
    if len(memory.tokens) < 3 or not ends_with_number():
        return  # the sum is not complete yet
    try:
        answer = solve(memory.tokens)
    except ZeroDivisionError:
        memory.error = "Cannot divide by zero"
    except OverflowError:
        memory.error = "The number is too big"
    else:
        memory.history.insert(0, f"{as_text(memory.tokens)} = {with_commas(answer)}")
        memory.tokens = [answer]
        memory.finished = True


def clear():
    memory.tokens = []
    memory.finished = False


def press(action, *values):
    """Every key comes here first. It removes the old error, then does its work."""
    memory.error = ""
    action(*values)


def change_theme():
    memory.dark = not memory.dark


# ---------- Page ----------
load_css("common", "calculator")
if memory.dark:
    load_css("calculator_dark")

with st.container(key="tools", horizontal=True, horizontal_alignment="distribute"):
    with st.popover("History", icon=":material/history:"):
        if memory.history:
            for line in memory.history[:10]:
                st.text(line)
        else:
            st.write("Your answers will appear here.")
    st.button(
        "Light" if memory.dark else "Dark",
        icon=":material/light_mode:" if memory.dark else ":material/dark_mode:",
        on_click=change_theme,
    )

# The small line shows the sum, the big line shows the answer
expression, answer = "", as_text(memory.tokens) or "0"
if memory.error:
    expression, answer = answer, memory.error
elif memory.finished:
    expression = memory.history[0].split(" = ")[0]
    answer = "= " + answer
elif len(memory.tokens) >= 3 and ends_with_number():
    try:
        expression, answer = answer, "= " + with_commas(solve(memory.tokens))
    except (ZeroDivisionError, OverflowError):
        pass  # wait until the user presses "="

size = "long" if len(answer) > 14 else ""
st.html(
    f'<div class="screen"><div class="expression">{expression}</div>'
    f'<div class="answer {size}">{answer}</div></div>'
)


def key(label, name, action, *values, kind="secondary"):
    """Make one calculator key."""
    st.button(label, key=f"key_{name}", type=kind, on_click=press, args=(action, *values))


def operator_key(operator, name):
    key(OPERATORS[operator], name, press_operator, operator, kind="primary")


def digit_keys(digits):
    for digit in digits:
        key(digit, digit, press_digit, digit)


# CSS puts these keys in 4 columns, so the order here is the order on the screen
with st.container(key="keypad"):
    key("C", "clear", clear)
    key(":material/backspace:", "back", press_back)
    operator_key("/", "divide")
    operator_key("*", "multiply")
    digit_keys("789")
    operator_key("-", "minus")
    digit_keys("456")
    operator_key("+", "plus")
    digit_keys("123")
    key("=", "equals", press_equals, kind="primary")
    key("%", "percent", press_percent)
    digit_keys("0")
    key(".", "dot", press_dot)


# ---------- TRY IT YOURSELF ----------
# 1. Change the green colors in styles/calculator.css.
# 2. Add a "Clear history" button inside the History menu.

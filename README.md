# Learn Python: From Zero to Projects

A beginner-friendly Python course in small files. Each lesson has a short explanation, code you can run, and the output written next to it after a `#`.

You do not need to know any other language. If you know JavaScript, the comparisons will help you learn faster. If you don't, just skip them.

## Before you start

You need Python 3. Check it in the terminal:

```bash
python3 --version
```

If it is not installed, download it from [python.org](https://www.python.org/downloads/). On Windows, type `python` instead of `python3`.

## How to use this course

1. Follow the syllabus below **from top to bottom**.
2. Open a file and read it. **Guess the output** before you run it.
3. Run the file from this folder:

   ```bash
   python3 01_basics/variables.py
   ```

4. Change something in the code and run it again. This is the best way to learn.
5. Do the **PRACTICE** at the end of the file, then change `[ ]` to `[x]` below.

If a program gets stuck, press `Ctrl + C`.

## Syllabus (39 topics)

### Level 1: Python Fundamentals
- [ ] Variables: [variables.py](01_basics/variables.py)
- [ ] Data Types (int, float, str, bool): [data_types.py](01_basics/data_types.py)
- [ ] Type Conversion: [data_types.py](01_basics/data_types.py) (sections 4 to 7)
- [ ] Input and Output: [input_output.py](01_basics/input_output.py)
- [ ] Operators: [operators.py](01_basics/operators.py)
- [ ] Comments: [comments.py](01_basics/comments.py)
- [ ] Strings: [strings.py](04_data_structures/strings.py)

### Level 2: Logic Building
- [ ] If, Elif, Else: [if_else.py](02_conditions/if_else.py)
- [ ] Nested Conditions: [nested_conditions.py](02_conditions/nested_conditions.py)
- [ ] For Loop: [for_loop.py](03_loops/for_loop.py)
- [ ] Range: [for_loop.py](03_loops/for_loop.py) (section 2)
- [ ] While Loop: [while_loop.py](03_loops/while_loop.py)
- [ ] Break and Continue: [break_continue.py](03_loops/break_continue.py)

> Try running [calculator.py](08_projects/calculator.py) now. You will understand most of its code after Level 4, and the error handling after Level 6.

### Level 3: Data Structures
- [ ] Lists: [lists.py](04_data_structures/lists.py)
- [ ] List Methods: [lists.py](04_data_structures/lists.py) (sections 3 to 5)
- [ ] Slicing: [lists.py](04_data_structures/lists.py) (section 6)
- [ ] Tuples: [tuples.py](04_data_structures/tuples.py)
- [ ] Sets: [sets.py](04_data_structures/sets.py)
- [ ] Dictionaries: [dictionaries.py](04_data_structures/dictionaries.py)
- [ ] Dictionary Methods: [dictionaries.py](04_data_structures/dictionaries.py) (sections 2 to 5)

### Level 4: Functions
- [ ] Functions: [functions.py](05_functions/functions.py)
- [ ] Return Statement: [functions.py](05_functions/functions.py) (sections 2 to 4)
- [ ] Scope: [functions.py](05_functions/functions.py) (sections 5 and 6)
- [ ] Parameters and Arguments: [parameters.py](05_functions/parameters.py)
- [ ] Default Arguments: [parameters.py](05_functions/parameters.py) (section 3)
- [ ] Lambda Functions: [lambda.py](05_functions/lambda.py)

### Level 5: Object Oriented Programming
- [ ] Classes and Objects: [classes.py](06_oop/classes.py), [objects.py](06_oop/objects.py)
- [ ] Constructors (`__init__`): [classes.py](06_oop/classes.py) (section 1)
- [ ] Self Keyword: [classes.py](06_oop/classes.py) (section 3)
- [ ] Encapsulation: [objects.py](06_oop/objects.py) (section 4)
- [ ] Inheritance: [inheritance.py](06_oop/inheritance.py)
- [ ] Polymorphism: [polymorphism.py](06_oop/polymorphism.py)

### Level 6: Practical Python
- [ ] Modules and Imports: [modules.py](07_advanced_basics/modules.py)
- [ ] pip and Packages: [modules.py](07_advanced_basics/modules.py) (PIP part)
- [ ] Virtual Environments: [modules.py](07_advanced_basics/modules.py) (VIRTUAL ENVIRONMENT part)
- [ ] File Handling: [file_handling.py](07_advanced_basics/file_handling.py)
- [ ] JSON: [file_handling.py](07_advanced_basics/file_handling.py) (sections 5 and 6)
- [ ] Exception Handling: [exceptions.py](07_advanced_basics/exceptions.py)
- [ ] List Comprehensions: [comprehensions.py](07_advanced_basics/comprehensions.py)

## Projects

Run the project first, then read the code, then do the **TRY IT YOURSELF** tasks at the end of the file.

| Project | What it does | What you practise |
|---|---|---|
| [calculator.py](08_projects/calculator.py) | Does + - * / | functions, loops, exceptions |
| [todo.py](08_projects/todo.py) | Add, complete and delete tasks | lists, dictionaries, JSON files |
| [expense_tracker.py](08_projects/expense_tracker.py) | Tracks spending by category | classes, JSON files, lambda |

```bash
python3 08_projects/calculator.py
python3 08_projects/todo.py
python3 08_projects/expense_tracker.py
```

### Open the projects in the browser (Streamlit)

[Streamlit](https://streamlit.io) turns Python code into a web page. Type these commands in the terminal, from this folder.

**First time only** (create a virtual environment and install Streamlit):

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

**Every time:**

```bash
source .venv/bin/activate
streamlit run 08_projects/app.py
```

On Windows, use `.venv\Scripts\activate` instead of `source .venv/bin/activate`.

The page opens in your default browser. If it does not, open Chrome and go to `http://localhost:8501`. If the terminal asks for an email the first time, just press Enter. To stop the app, press `Ctrl + C` in the terminal.

| File | What it does |
|---|---|
| [app.py](08_projects/app.py) | The menu that opens all three projects |
| [calculator_app.py](08_projects/calculator_app.py) | Phone-style calculator with history and dark mode |
| [todo_app.py](08_projects/todo_app.py) | Tasks with dates, priorities, search and a calendar. Shares its tasks with `todo.py` |
| [expense_tracker_app.py](08_projects/expense_tracker_app.py) | Income, expenses, a monthly report and budgets. Shares its data with `expense_tracker.py` |
| [style.py](08_projects/style.py) and [styles/](08_projects/styles/) | The design (CSS). Change colors and sizes here |

**See it on your phone:** connect the phone to the same Wi-Fi as the computer. When the app starts, the terminal shows a `Network URL`. Open that address in the phone's browser. Anyone on the same Wi-Fi can open it too, so use it only on a network you trust.

Learn the terminal versions first. The browser versions import their code.

## JavaScript to Python Cheat Sheet

| JavaScript | Python |
|---|---|
| `let x = 5;` | `x = 5` |
| `console.log(x)` | `print(x)` |
| `` `Hi ${name}` `` | `f"Hi {name}"` |
| `true / false / null` | `True / False / None` |
| `&& / \|\| / !` | `and / or / not` |
| `===` | `==` |
| `x++` | `x += 1` |
| `if (x) { }` | `if x:` |
| `else if` | `elif` |
| `a ? b : c` | `b if a else c` |
| `for (const x of list)` | `for x in list:` |
| `arr.push(x)` | `arr.append(x)` |
| `arr.length` | `len(arr)` |
| `arr.map(x => x * 2)` | `[x * 2 for x in arr]` |
| `obj.name` | `obj["name"]` |
| `function f() { }` | `def f():` |
| `x => x * 2` | `lambda x: x * 2` |
| `this` | `self` |
| `constructor()` | `__init__()` |
| `class A extends B` | `class A(B):` |
| `try / catch` | `try / except` |
| `JSON.stringify / JSON.parse` | `json.dumps / json.loads` |
| `npm install` | `pip install` |

## When you see an error

Read the **last line** of the error first. It tells you the real reason.

| Error | Meaning |
|---|---|
| `SyntaxError` | A writing mistake, like a missing colon `:` or bracket |
| `IndentationError` | Wrong spaces at the start of a line (use 4) |
| `NameError` | The variable does not exist, or the spelling is wrong |
| `TypeError` | Wrong types used together, like `"5" + 5` |
| `ValueError` | Right type but wrong value, like `int("abc")` |
| `KeyError` / `IndexError` | That key or index does not exist |

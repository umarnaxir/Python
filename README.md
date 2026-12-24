# Learn Python: From Zero to Projects

[![Python 3](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Built_with-Streamlit-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io)
![Topics](https://img.shields.io/badge/Topics-39-1d9350)
![Projects](https://img.shields.io/badge/Live_projects-3-7452e8)

A free, beginner-friendly Python course in small files. You learn 39 topics step by step, then see how they come together in three real apps that you can open right now.

| Try it live | What it is |
|---|---|
| **[Calculator](https://un-calculator.streamlit.app/)** | A phone-style calculator with history and dark mode |
| **[Todo List](https://un-todo.streamlit.app/)** | Tasks with dates, priorities, search and a calendar |
| **[Expense Tracker](https://un-expenses-tracker.streamlit.app/)** | Income, expenses, a monthly report and budgets |

> [!NOTE]
> This course has just started and it is still growing. New lessons and projects will be added, so press **Star** or **Watch** on GitHub to follow it.

## Contents

- [Projects](#projects)
- [Start here](#start-here)
- [How to study](#how-to-study)
- [Roadmap](#roadmap)
- [Syllabus](#syllabus)
- [Run the projects on your computer](#run-the-projects-on-your-computer)
- [Help](#help)
- [What comes next](#what-comes-next)

## Projects

All three apps are written in Python and deployed on [Streamlit Community Cloud](https://streamlit.io/cloud). Click a picture to open the app. They work on phones and computers.

> [!IMPORTANT]
> These are shared demos. Everyone sees the same data in the Todo List and Expense Tracker, and it can be deleted at any time. Please do not type private information.
>
> If an app is asleep, press **Yes, get this app back up!** and wait a moment.

### Calculator

<p>
  <a href="https://un-calculator.streamlit.app/"><img src="images/calculator-light.png" width="220" alt="Calculator in light mode showing 4,840 + 120 ÷ 30 = 4,844"></a>
  <a href="https://un-calculator.streamlit.app/"><img src="images/calculator-dark.png" width="220" alt="Calculator in dark mode"></a>
</p>

**[Open the calculator](https://un-calculator.streamlit.app/)**. Code: [calculator.py](08_projects/calculator.py), [calculator_app.py](08_projects/calculator_app.py)

**What you learn from it:** functions, loops, lists, dictionaries and handling errors, like dividing by zero.

### Todo List

<p>
  <a href="https://un-todo.streamlit.app/"><img src="images/todo-home.png" width="220" alt="Todo List home page with tasks grouped by day"></a>
  <a href="https://un-todo.streamlit.app/"><img src="images/todo-calendar.png" width="220" alt="Todo List calendar page showing one week"></a>
</p>

**[Open the todo list](https://un-todo.streamlit.app/)**. Code: [todo.py](08_projects/todo.py), [todo_app.py](08_projects/todo_app.py)

**What you learn from it:** lists of dictionaries, dates, sorting, searching and saving data in a JSON file.

### Expense Tracker

<p>
  <a href="https://un-expenses-tracker.streamlit.app/"><img src="images/expense-home.png" width="220" alt="Expense Tracker home page with balance and transactions"></a>
  <a href="https://un-expenses-tracker.streamlit.app/"><img src="images/expense-report.png" width="220" alt="Expense Tracker report with a chart of categories"></a>
  <a href="https://un-expenses-tracker.streamlit.app/"><img src="images/expense-budget.png" width="220" alt="Expense Tracker budgets with progress bars"></a>
</p>

**[Open the expense tracker](https://un-expenses-tracker.streamlit.app/)**. Code: [expense_tracker.py](08_projects/expense_tracker.py), [expense_tracker_app.py](08_projects/expense_tracker_app.py)

**What you learn from it:** classes, objects, default arguments, comprehensions and charts.

## Start here

You do not need any programming experience. If you know JavaScript, the lessons also compare it with Python. If you don't, just skip those lines.

**1. Check that you have Python 3**

```bash
python3 --version
```

If it is not installed, download it from [python.org](https://www.python.org/downloads/). On Windows, type `python` instead of `python3`.

**2. Get the course**

```bash
git clone https://github.com/umarnaxir/Python.git
cd Python
```

No Git? Press the green **Code** button on GitHub, choose **Download ZIP** and unzip it.

**3. Run your first lesson**

```bash
python3 01_basics/variables.py
```

Now open [variables.py](01_basics/variables.py) in your editor, for example [VS Code](https://code.visualstudio.com/), and compare the code with what you see in the terminal.

## How to study

1. **Read** one file. The output is written next to the code after a `#`.
2. **Guess** what the code prints. Cover the comments if you can.
3. **Run** it and check your guess.
4. **Change** something and run it again. This is where you learn the most.
5. **Practise** with the tasks at the end of the file.
6. **Tick** the topic in your own copy of this file: change `[ ]` to `[x]`.

If a program gets stuck, press `Ctrl + C`.

## Roadmap

```mermaid
flowchart TD
    A["Level 1: Python Fundamentals"] --> B["Level 2: Logic Building"]
    B --> C["Level 3: Data Structures"]
    C --> D["Level 4: Functions"]
    D --> E["Level 5: Object Oriented Programming"]
    E --> F["Level 6: Practical Python"]
    F --> G["Projects in the terminal"]
    G --> H["Projects in the browser"]
```

## Syllabus

There are 39 topics in 6 levels. Click a level to open it, and follow the order from top to bottom. Each level ends with a quick quiz.

<details open>
<summary><b>Level 1: Python Fundamentals</b> (7 topics)</summary>

<br>

**Goal:** Store values, talk to the user and do simple math.

- [ ] Variables: [variables.py](01_basics/variables.py)
- [ ] Data Types (int, float, str, bool): [data_types.py](01_basics/data_types.py)
- [ ] Type Conversion: [data_types.py](01_basics/data_types.py) (sections 4 to 7)
- [ ] Input and Output: [input_output.py](01_basics/input_output.py)
- [ ] Operators: [operators.py](01_basics/operators.py)
- [ ] Comments: [comments.py](01_basics/comments.py)
- [ ] Strings: [strings.py](04_data_structures/strings.py)

**Quick quiz:** what does this print?

```python
text = "10"
print(text + "5")
```

<details>
<summary>Show the answer</summary>

`105`. Both values are text, so Python joins them. To add them as numbers, write `int(text) + 5`.

</details>

</details>

<details>
<summary><b>Level 2: Logic Building</b> (6 topics)</summary>

<br>

**Goal:** Make decisions and repeat work.

- [ ] If, Elif, Else: [if_else.py](02_conditions/if_else.py)
- [ ] Nested Conditions: [nested_conditions.py](02_conditions/nested_conditions.py)
- [ ] For Loop: [for_loop.py](03_loops/for_loop.py)
- [ ] Range: [for_loop.py](03_loops/for_loop.py) (section 2)
- [ ] While Loop: [while_loop.py](03_loops/while_loop.py)
- [ ] Break and Continue: [break_continue.py](03_loops/break_continue.py)

**Quick quiz:** what does this print?

```python
for i in range(1, 4):
    print(i, end=" ")
```

<details>
<summary>Show the answer</summary>

`1 2 3`. The last number of `range` is not included.

</details>

</details>

<details>
<summary><b>Level 3: Data Structures</b> (7 topics)</summary>

<br>

**Goal:** Keep many values together and find them again.

- [ ] Lists: [lists.py](04_data_structures/lists.py)
- [ ] List Methods: [lists.py](04_data_structures/lists.py) (sections 3 to 5)
- [ ] Slicing: [lists.py](04_data_structures/lists.py) (section 6)
- [ ] Tuples: [tuples.py](04_data_structures/tuples.py)
- [ ] Sets: [sets.py](04_data_structures/sets.py)
- [ ] Dictionaries: [dictionaries.py](04_data_structures/dictionaries.py)
- [ ] Dictionary Methods: [dictionaries.py](04_data_structures/dictionaries.py) (sections 2 to 5)

**Quick quiz:** what does this print?

```python
a = [1, 2]
b = a
b.append(3)
print(a)
```

<details>
<summary>Show the answer</summary>

`[1, 2, 3]`. `b = a` does not make a copy. Both names point to the same list.

</details>

</details>

<details>
<summary><b>Level 4: Functions</b> (6 topics)</summary>

<br>

**Goal:** Write code once and use it many times.

- [ ] Functions: [functions.py](05_functions/functions.py)
- [ ] Return Statement: [functions.py](05_functions/functions.py) (sections 2 to 4)
- [ ] Scope: [functions.py](05_functions/functions.py) (sections 5 and 6)
- [ ] Parameters and Arguments: [parameters.py](05_functions/parameters.py)
- [ ] Default Arguments: [parameters.py](05_functions/parameters.py) (section 3)
- [ ] Lambda Functions: [lambda.py](05_functions/lambda.py)

**Quick quiz:** what does this print?

```python
def add(a, b):
    print(a + b)

x = add(2, 3)
print(x)
```

<details>
<summary>Show the answer</summary>

`5`, then `None`. The function prints the answer but does not `return` it, so `x` gets nothing.

</details>

</details>

<details>
<summary><b>Level 5: Object Oriented Programming</b> (6 topics)</summary>

<br>

**Goal:** Build your own types with data and actions.

- [ ] Classes and Objects: [classes.py](06_oop/classes.py), [objects.py](06_oop/objects.py)
- [ ] Constructors (`__init__`): [classes.py](06_oop/classes.py) (section 1)
- [ ] Self Keyword: [classes.py](06_oop/classes.py) (section 3)
- [ ] Encapsulation: [objects.py](06_oop/objects.py) (section 4)
- [ ] Inheritance: [inheritance.py](06_oop/inheritance.py)
- [ ] Polymorphism: [polymorphism.py](06_oop/polymorphism.py)

**Quick quiz:** what does this print?

```python
class Dog:
    def __init__(self, name):
        self.name = name

a = Dog("Tommy")
b = Dog("Bruno")
a.name = "Rocky"
print(b.name)
```

<details>
<summary>Show the answer</summary>

`Bruno`. Every object keeps its own data, so changing `a` does not change `b`.

</details>

</details>

<details>
<summary><b>Level 6: Practical Python</b> (7 topics)</summary>

<br>

**Goal:** Work with files, errors and packages, like in real projects.

- [ ] Modules and Imports: [modules.py](07_advanced_basics/modules.py)
- [ ] pip and Packages: [modules.py](07_advanced_basics/modules.py) (PIP part)
- [ ] Virtual Environments: [modules.py](07_advanced_basics/modules.py) (VIRTUAL ENVIRONMENT part)
- [ ] File Handling: [file_handling.py](07_advanced_basics/file_handling.py)
- [ ] JSON: [file_handling.py](07_advanced_basics/file_handling.py) (sections 5 and 6)
- [ ] Exception Handling: [exceptions.py](07_advanced_basics/exceptions.py)
- [ ] List Comprehensions: [comprehensions.py](07_advanced_basics/comprehensions.py)

**Quick quiz:** what does this print?

```python
numbers = [1, 2, 3, 4]
print([n * 10 for n in numbers if n % 2 == 0])
```

<details>
<summary>Show the answer</summary>

`[20, 40]`. The `if` keeps only the even numbers, then each one is multiplied by 10.

</details>

</details>

**Finished all six levels?** Run the terminal projects, read their code, then do the **TRY IT YOURSELF** tasks at the end of each file.

## Run the projects on your computer

Every project has two versions. Start with the terminal version, because it is shorter. The browser version uses its code again.

| Project | Terminal version | Browser version |
|---|---|---|
| Calculator | `python3 08_projects/calculator.py` | `streamlit run 08_projects/calculator_app.py` |
| Todo List | `python3 08_projects/todo.py` | `streamlit run 08_projects/todo_app.py` |
| Expense Tracker | `python3 08_projects/expense_tracker.py` | `streamlit run 08_projects/expense_tracker_app.py` |
| All three together | | `streamlit run 08_projects/app.py` |

The terminal versions need only Python. The browser versions need [Streamlit](https://streamlit.io), which turns Python code into a web page.

**Set up Streamlit (first time only)**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

**Start the apps (every time)**

```bash
source .venv/bin/activate
streamlit run 08_projects/app.py
```

On Windows, use `.venv\Scripts\activate` instead of `source .venv/bin/activate`.

The page opens in your browser. If it does not, go to `http://localhost:8501`. If the terminal asks for an email the first time, just press Enter. To stop the app, press `Ctrl + C` in the terminal.

<details>
<summary><b>See the apps on your phone</b></summary>

<br>

Connect the phone to the same Wi-Fi as the computer. When the app starts, the terminal shows a `Network URL`. Open that address in the phone's browser. Anyone on the same Wi-Fi can open it too, so use it only on a network you trust.

</details>

<details>
<summary><b>Change the design</b></summary>

<br>

Colors and sizes are in the [styles](08_projects/styles/) folder, and [style.py](08_projects/style.py) loads them. The font and main color are in [config.toml](08_projects/.streamlit/config.toml). Change a color, save the file and watch the page update.

</details>

<details>
<summary><b>Put your own app online for free</b></summary>

<br>

1. Fork this repository, or push your own code to GitHub.
2. Open [share.streamlit.io](https://share.streamlit.io) and sign in with GitHub.
3. Press **Create app** and choose your repository and branch.
4. Set the main file path, for example `08_projects/calculator_app.py`, and press **Deploy**.

</details>

## Help

<details>
<summary><b>I see an error. What does it mean?</b></summary>

<br>

Read the **last line** of the error first. It tells you the real reason.

| Error | Meaning |
|---|---|
| `SyntaxError` | A writing mistake, like a missing colon `:` or bracket |
| `IndentationError` | Wrong spaces at the start of a line (use 4) |
| `NameError` | The variable does not exist, or the spelling is wrong |
| `TypeError` | Wrong types used together, like `"5" + 5` |
| `ValueError` | Right type but wrong value, like `int("abc")` |
| `KeyError` / `IndexError` | That key or index does not exist |

</details>

<details>
<summary><b>JavaScript to Python cheat sheet</b></summary>

<br>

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

</details>

<details>
<summary><b>What is inside each folder?</b></summary>

<br>

| Folder | What is inside |
|---|---|
| [01_basics](01_basics/) | Variables, data types, input, operators, comments |
| [02_conditions](02_conditions/) | If, elif, else and nested conditions |
| [03_loops](03_loops/) | For, while, break and continue |
| [04_data_structures](04_data_structures/) | Strings, lists, tuples, sets, dictionaries |
| [05_functions](05_functions/) | Functions, parameters, lambda |
| [06_oop](06_oop/) | Classes, objects, inheritance, polymorphism |
| [07_advanced_basics](07_advanced_basics/) | Modules, files, exceptions, comprehensions |
| [08_projects](08_projects/) | The three projects, in terminal and browser versions |
| [images](images/) | Pictures used on this page |

</details>

## What comes next

- [x] 39 beginner topics with examples and practice tasks
- [x] Three projects for the terminal
- [x] Three projects in the browser, live on Streamlit
- [ ] More lessons and projects

Found a mistake or have an idea for a lesson? [Open an issue](https://github.com/umarnaxir/Python/issues). Questions from beginners are welcome.

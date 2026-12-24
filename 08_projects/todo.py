# ==========================================
# PROJECT 2: TODO LIST
# ==========================================
# Topics used: list of dictionaries, functions, JSON file, exceptions
# Run it:      python3 08_projects/todo.py
# Tasks are saved in todos.json, so they stay after you close the program.

import json
from pathlib import Path

DATA_FILE = Path(__file__).parent / "todos.json"


def load_todos():
    """Read the tasks from the file. Return an empty list if there is no file."""
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def save_todos(todos):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(todos, file, indent=2, ensure_ascii=False)


def show_todos(todos):
    if not todos:
        print("No tasks yet")
        return
    for number, todo in enumerate(todos, start=1):
        mark = "x" if todo["done"] else " "
        print(f"{number}. [{mark}] {todo['title']}")


def ask_index(todos):
    """Ask for a task number and return its list index, or None if it is not valid."""
    show_todos(todos)
    if not todos:
        return None
    try:
        number = int(input("Task number: "))
    except ValueError:
        print("Please type a number")
        return None
    if number < 1 or number > len(todos):
        print("There is no task with this number")
        return None
    return number - 1  # people count from 1, lists count from 0


def main():
    todos = load_todos()

    while True:
        print("\n=== TODO ===")
        print("1. Show  2. Add  3. Mark as done  4. Delete  5. Exit")
        choice = input("Choose (1-5): ").strip()

        if choice == "1":
            show_todos(todos)

        elif choice == "2":
            title = input("What do you need to do? ").strip()
            if title:
                todos.append({"title": title, "done": False})
                save_todos(todos)
                print("Task added")
            else:
                print("The task cannot be empty")

        elif choice == "3":
            index = ask_index(todos)
            if index is not None:
                todos[index]["done"] = True
                save_todos(todos)
                print("Well done! Task completed")

        elif choice == "4":
            index = ask_index(todos)
            if index is not None:
                removed = todos.pop(index)
                save_todos(todos)
                print(f"Deleted: {removed['title']}")

        elif choice == "5":
            print("Bye!")
            break

        else:
            print("Please choose from 1 to 5")


if __name__ == "__main__":
    main()


# ---------- TRY IT YOURSELF ----------
# 1. Add an option to edit the title of a task.
# 2. Add an option to show only the tasks that are not done.

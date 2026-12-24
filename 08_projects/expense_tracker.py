# ==========================================
# PROJECT 3: EXPENSE TRACKER
# ==========================================
# Topics used: classes, __init__, self, JSON file, lambda, modules
# Run it:      python3 08_projects/expense_tracker.py
# Expenses are saved in expenses.json.
# Income can be added in the browser version (expense_tracker_app.py).

import json
from datetime import date
from pathlib import Path

DATA_FILE = Path(__file__).parent / "expenses.json"


class ExpenseTracker:
    def __init__(self, data_file):
        self.data_file = data_file
        self.expenses = self.load()

    def load(self):
        try:
            with open(self.data_file, "r", encoding="utf-8") as file:
                return json.load(file)
        except FileNotFoundError:
            return []

    def save(self):
        with open(self.data_file, "w", encoding="utf-8") as file:
            json.dump(self.expenses, file, indent=2, ensure_ascii=False)

    def add(self, amount, category, note, kind="expense", day=None):
        """Save one entry. kind is "expense" or "income". No day means today."""
        expense = {
            "date": str(day or date.today()),
            "amount": amount,
            "category": category,
            "note": note,
            "type": kind,
        }
        self.expenses.append(expense)
        self.save()

    def select(self, kind, month=""):
        """Return the entries of one kind. A month looks like "2026-12"."""
        return [
            e for e in self.expenses
            if e.get("type", "expense") == kind and e["date"].startswith(month)
        ]

    def total(self, kind="expense", month=""):
        return sum(e["amount"] for e in self.select(kind, month))

    def by_category(self, kind="expense", month=""):
        """Return the total of each category: {'food': 300, 'travel': 100}"""
        totals = {}
        for e in self.select(kind, month):
            totals[e["category"]] = totals.get(e["category"], 0) + e["amount"]
        return totals

    def delete(self, index):
        removed = self.expenses.pop(index)
        self.save()
        return removed


def show_expenses(tracker):
    if not tracker.expenses:
        print("No expenses yet")
        return
    for number, e in enumerate(tracker.expenses, start=1):
        sign = "+" if e.get("type") == "income" else "-"
        print(f"{number}. {e['date']} | {e['category']} | {sign}Rs {e['amount']:.2f} | {e['note']}")
    print(f"Total spent: Rs {tracker.total():.2f}")


def add_expense(tracker):
    try:
        amount = float(input("How much did you spend? "))
    except ValueError:
        print("Please type the amount as a number")
        return
    if not 0 < amount < 1_000_000_000:  # this also stops nan and inf
        print("Please type a valid amount greater than 0")
        return
    category = input("Category (food/travel/...): ").strip().lower() or "other"
    note = input("Note (optional): ").strip()
    tracker.add(amount, category, note)
    print("Expense saved")


def show_summary(tracker):
    totals = tracker.by_category()
    if not totals:
        print("No expenses yet")
        return
    # Show the category with the highest total first
    for category, amount in sorted(totals.items(), key=lambda pair: pair[1], reverse=True):
        print(f"{category}: Rs {amount:.2f}")


def delete_expense(tracker):
    show_expenses(tracker)
    if not tracker.expenses:
        return
    try:
        number = int(input("Which one do you want to delete (number)? "))
    except ValueError:
        print("Please type a number")
        return
    if number < 1 or number > len(tracker.expenses):
        print("There is no expense with this number")
        return
    removed = tracker.delete(number - 1)
    print(f"Deleted: {removed['category']} Rs {removed['amount']:.2f}")


def main():
    tracker = ExpenseTracker(DATA_FILE)

    while True:
        print("\n=== EXPENSE TRACKER ===")
        print("1. Add  2. Show all  3. Category summary  4. Delete  5. Exit")
        choice = input("Choose (1-5): ").strip()

        if choice == "1":
            add_expense(tracker)
        elif choice == "2":
            show_expenses(tracker)
        elif choice == "3":
            show_summary(tracker)
        elif choice == "4":
            delete_expense(tracker)
        elif choice == "5":
            print("Bye!")
            break
        else:
            print("Please choose from 1 to 5")


if __name__ == "__main__":
    main()


# ---------- TRY IT YOURSELF ----------
# 1. Add an option to show only this month's expenses.
# 2. Set a monthly budget and show a warning when the total goes above it.

# ==========================================
# EXPENSE TRACKER IN THE BROWSER
# ==========================================
# Run all projects:  streamlit run 08_projects/app.py
# Run only this one: streamlit run 08_projects/expense_tracker_app.py
#
# It uses the same expenses.json file as expense_tracker.py.
# Budgets are saved in budgets.json.

import json
from datetime import date
from html import escape  # makes text typed by the user safe to put in HTML
from pathlib import Path

import altair as alt
import streamlit as st

from expense_tracker import DATA_FILE, ExpenseTracker  # we reuse our class
from style import load_css

BUDGET_FILE = Path(__file__).parent / "budgets.json"
MAX_AMOUNT = 999_999_999.0

# name: (icon, color). Find more icon names at https://fonts.google.com/icons
CATEGORIES = {
    "expense": {
        "food": ("restaurant", "#f2710c"),
        "groceries": ("shopping_cart", "#2a9d5c"),
        "travel": ("directions_car", "#2389e0"),
        "shopping": ("shopping_bag", "#d6409f"),
        "bills": ("receipt_long", "#b07d00"),
        "health": ("medication", "#d9363e"),
        "other": ("category", "#7452e8"),
    },
    "income": {
        "salary": ("work", "#2a9d5c"),
        "freelance": ("laptop_mac", "#2389e0"),
        "gift": ("redeem", "#d6409f"),
        "other": ("category", "#7452e8"),
    },
}

tracker = ExpenseTracker(DATA_FILE)


# ---------- Small helpers ----------
def money(amount):
    sign = "-" if amount < 0 else ""
    return f"{sign}Rs {abs(amount):,.2f}"


def look(kind, category):
    """Return the icon and color of a category."""
    return CATEGORIES[kind].get(category, ("sell", "#6a6775"))


def month_name(month):
    return date.fromisoformat(month + "-01").strftime("%B %Y")


def day_name(day):
    return date.fromisoformat(day).strftime("%A, %d %B")


def load_budgets():
    try:
        with open(BUDGET_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}


def save_budgets(budgets):
    with open(BUDGET_FILE, "w", encoding="utf-8") as file:
        json.dump(budgets, file, indent=2)


# ---------- Pieces of HTML ----------
def item_html(kind, category, title, subtitle, right):
    icon, color = look(kind, category)
    return (
        f'<div class="item"><div class="icon" style="color:{color};background:{color}1f" aria-hidden="true">{icon}</div>'
        f'<div class="words"><div class="name">{escape(title)}</div>'
        f'<div class="small">{escape(subtitle)}</div></div>'
        f'<div class="money">{right}</div></div>'
    )


def bar_html(percent, color):
    return f'<div class="bar"><i style="width:{min(percent, 100):.1f}%;background:{color}"></i></div>'


def show_empty(title, text):
    st.html(f'<div class="empty"><b>{title}</b>{text}</div>')


# ---------- Windows (dialogs) ----------
@st.dialog("Transaction", on_dismiss="rerun")
def transaction_window(index=None):
    """Add a new entry, or edit an old one when we get its index."""
    old = tracker.expenses[index] if index is not None else {}

    kind = st.segmented_control(
        "Type", ["expense", "income"], default=old.get("type", "expense"),
        format_func=str.capitalize, required=True, width="stretch",
    )
    amount = st.number_input(
        "Amount (Rs)", min_value=0.0, max_value=MAX_AMOUNT,
        value=float(old["amount"]) if old else None, placeholder="0.00",
    )
    names = list(CATEGORIES[kind])
    if old and old["category"] not in names and kind == old.get("type", "expense"):
        names.append(old["category"])  # a category made in the terminal version
    category = st.selectbox(
        "Category", names,
        index=names.index(old["category"]) if old and old["category"] in names else 0,
        format_func=str.capitalize,
    )
    day = st.date_input("Date", date.fromisoformat(old["date"]) if old else "today", required=True)
    note = st.text_input("Note (optional)", old.get("note", ""), max_chars=80).strip()

    if st.button("Save", type="primary", width="stretch"):
        if not amount:
            st.error("Type an amount greater than 0")
            return
        if old:
            old.update(amount=amount, category=category, note=note, type=kind, date=str(day))
            tracker.save()
        else:
            tracker.add(amount, category, note, kind, day)
        st.rerun()  # close the window and show the new data

    if old and st.button("Delete", icon=":material/delete:", width="stretch"):
        tracker.delete(index)
        st.rerun()


@st.dialog("Monthly budget", on_dismiss="rerun")
def budget_window():
    budgets = load_budgets()
    category = st.selectbox("Category", CATEGORIES["expense"], format_func=str.capitalize)
    limit = st.number_input(
        "Limit for one month (Rs)", min_value=0.0, max_value=MAX_AMOUNT,
        value=float(budgets.get(category, 0)), step=500.0, key=f"limit_{category}",
        help="Type 0 to remove the budget",
    )
    if st.button("Save", type="primary", width="stretch"):
        budgets.pop(category, None)
        if limit > 0:
            budgets[category] = limit
        save_budgets(budgets)
        st.rerun()


# ---------- Pages ----------
def choose_month():
    months = {e["date"][:7] for e in tracker.expenses}
    months.add(str(date.today())[:7])
    return st.selectbox(
        "Month", sorted(months, reverse=True), format_func=month_name,
        key="month", label_visibility="collapsed",
    )


def home_page():
    with st.container(key="hero"):
        month = choose_month()
        balance = tracker.total("income") - tracker.total("expense")
        st.html(f'<div class="balance">Current balance<strong>{money(balance)}</strong></div>')

    st.html(
        f'<div class="pair"><div><span class="small">Income</span>'
        f'<strong class="plus">{money(tracker.total("income", month))}</strong></div>'
        f'<div><span class="small">Expenses</span>'
        f'<strong class="minus">{money(tracker.total("expense", month))}</strong></div></div>'
    )

    st.subheader("Transactions", anchor=False)
    # Keep the index of every entry, because we need it to edit the right one
    entries = [(i, e) for i, e in enumerate(tracker.expenses) if e["date"].startswith(month)]
    entries.sort(key=lambda pair: (pair[1]["date"], pair[0]), reverse=True)  # newest first
    if not entries:
        show_empty("Nothing here yet", "Press + to add your first expense or income.")

    last_day = ""
    for index, e in entries:
        if e["date"] != last_day:
            last_day = e["date"]
            st.html(f'<div class="day small">{day_name(last_day)}</div>')

        kind = e.get("type", "expense")
        sign, style = ("+", "plus") if kind == "income" else ("-", "minus")
        name = e["category"].capitalize()
        with st.container(key=f"row_{index}", horizontal=True):
            st.html(item_html(
                kind, e["category"], e["note"] or name, name if e["note"] else "",
                f'<span class="{style}">{sign}{money(e["amount"])}</span>',
            ))
            if st.button("", key=f"edit_{index}", icon=":material/more_vert:",
                         type="tertiary", help="Edit or delete"):
                transaction_window(index)


def report_page():
    month = choose_month()
    kind = st.segmented_control(
        "Type", ["expense", "income"], default="expense", required=True, width="stretch",
        format_func={"expense": "Expenses", "income": "Income"}.get, label_visibility="collapsed",
    )
    totals = tracker.by_category(kind, month)
    if not totals:
        show_empty("No data for this month", "Press + to add something.")
        return

    total = sum(totals.values())
    ranked = sorted(totals.items(), key=lambda pair: pair[1], reverse=True)

    # Donut chart: one row of data for each category
    rows = [
        {"Category": name.capitalize(), "Amount": money(amount), "value": amount,
         "Share": f"{amount / total:.0%}", "color": look(kind, name)[1]}
        for name, amount in ranked
    ]
    donut = alt.Chart(alt.Data(values=rows)).mark_arc(
        innerRadius=82, outerRadius=122, cornerRadius=8, padAngle=0.03
    ).encode(
        theta=alt.Theta("value:Q", stack=True),
        order=alt.Order("value:Q", sort="descending"),
        color=alt.Color("color:N", scale=None),
        tooltip=["Category:N", "Amount:N", "Share:N"],
    )
    middle = alt.Chart(alt.Data(values=[{"text": money(total)}])).mark_text(
        fontSize=18, fontWeight=600, color="#1f1d2b", font="Poppins"
    ).encode(text="text:N")
    chart = (donut + middle).properties(height=270, background="transparent")
    st.altair_chart(chart, theme=None)

    for name, amount in ranked:
        share = amount / total * 100
        st.html(
            '<div class="box">'
            + item_html(kind, name, name.capitalize(), f"{share:.0f}% of total", money(amount))
            + bar_html(share, look(kind, name)[1]) + "</div>"
        )


def budget_page():
    month = choose_month()
    budgets = load_budgets()
    spent = tracker.by_category("expense", month)
    if not budgets:
        show_empty("No budgets yet", "Set a monthly limit and see how much you have left.")

    for name, limit in budgets.items():
        used = spent.get(name, 0)
        left = limit - used
        color = look("expense", name)[1] if left >= 0 else "#c9264b"
        if left >= 0:
            state = f'<div class="small state">{money(left)} left</div>'
        else:
            state = f'<div class="small state over">{money(-left)} over budget</div>'
        st.html(
            '<div class="box">'
            + item_html("expense", name, name.capitalize(),
                        f"{money(used)} of {money(limit)}", f"{used / limit:.0%}")
            + bar_html(used / limit * 100, color) + state + "</div>"
        )
    if st.button("Set a budget", icon=":material/savings:", width="stretch"):
        budget_window()


# ---------- Show the chosen page ----------
load_css("common", "expense_tracker")

PAGES = {
    "Home": (":material/home:", home_page),
    "Report": (":material/donut_large:", report_page),
    "Budget": (":material/savings:", budget_page),
}
page = st.session_state.get("expense_page", "Home")
PAGES[page][1]()  # call the function of this page

with st.container(key="nav", horizontal=True):
    st.segmented_control(
        "Menu", PAGES, default="Home", required=True, key="expense_page", width="stretch",
        format_func=lambda name: f"{PAGES[name][0]} {name}", label_visibility="collapsed",
    )
    if st.button("", key="add_button", icon=":material/add:", type="primary", help="Add a transaction"):
        transaction_window()


# ---------- TRY IT YOURSELF ----------
# 1. Add a new category, like "education", with its own icon and color.
# 2. On the Home page, add a text_input to search in the notes.

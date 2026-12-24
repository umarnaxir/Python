# ==========================================
# TODO LIST IN THE BROWSER
# ==========================================
# Run all projects:  streamlit run 08_projects/app.py
# Run only this one: streamlit run 08_projects/todo_app.py
#
# It uses the same todos.json file as todo.py,
# so your tasks appear in the terminal version too.

from datetime import date, datetime, time, timedelta
from html import escape  # makes text typed by the user safe to put in HTML

import streamlit as st

from style import load_css
from todo import load_todos, save_todos  # we reuse the functions from todo.py

PRIORITIES = ["High", "Medium", "Low"]
TAGS = ["Personal", "Work", "Study", "Shopping"]

today = date.today()
todos = load_todos()


# ---------- Work with tasks ----------
# Tasks from the terminal version have only a title,
# so we use .get(), which does not fail when something is missing.
def change_done(index):
    saved = load_todos()
    saved[index]["done"] = not saved[index]["done"]
    save_todos(saved)


def delete_done():
    save_todos([todo for todo in load_todos() if not todo["done"]])


def sort_key(pair):
    """Sort by date, then time. Tasks without a date come last."""
    todo = pair[1]
    return (todo.get("date") or "9999", todo.get("time") or "99")


def is_late(todo):
    return bool(todo.get("date")) and todo["date"] < str(today) and not todo["done"]


def group_name(todo):
    day = todo.get("date")
    if not day:
        return "No date"
    if is_late(todo):
        return "Late"
    if day == str(today):
        return "Today"
    if day == str(today + timedelta(days=1)):
        return "Tomorrow"
    return date.fromisoformat(day).strftime("%A, %d %B")


def when_text(todo):
    """Example: "Fri, 25 Dec at 08:00 AM"."""
    if not todo.get("date"):
        return ""
    text = date.fromisoformat(todo["date"]).strftime("%a, %d %b")
    if todo.get("time"):
        text += time.fromisoformat(todo["time"]).strftime(" at %I:%M %p")
    return text


# ---------- Window to add or edit a task ----------
@st.dialog("Task", on_dismiss="rerun")
def task_window(index=None, day=None):
    old = todos[index] if index is not None else {}
    if old.get("date"):
        day = date.fromisoformat(old["date"])

    title = st.text_input("What do you need to do?", old.get("title", ""), max_chars=120).strip()
    left, right = st.columns(2)
    day = left.date_input("Date (optional)", day)
    clock = right.time_input(
        "Time (optional)", time.fromisoformat(old["time"]) if old.get("time") else None,
        format="12h", disabled=day is None,
    )
    priority = st.segmented_control(
        "Priority", PRIORITIES, default=old.get("priority", "Medium"), required=True, width="stretch"
    )
    tag = st.selectbox("List", TAGS, index=TAGS.index(old.get("tag", "Personal")))
    note = st.text_area("Note (optional)", old.get("note", ""), height=90).strip()

    if st.button("Save", type="primary", width="stretch"):
        if not title:
            st.error("Type what you need to do")
            return
        task = {
            "title": title,
            "done": old.get("done", False),
            "date": str(day) if day else None,
            "time": clock.strftime("%H:%M") if day and clock else None,
            "priority": priority,
            "tag": tag,
            "note": note,
        }
        if index is None:
            todos.append(task)
        else:
            todos[index] = task
        save_todos(todos)
        st.rerun()  # close the window and show the new list

    if old and st.button("Delete", icon=":material/delete:", width="stretch"):
        todos.pop(index)
        save_todos(todos)
        st.rerun()


# ---------- Show tasks ----------
def show_task(index, todo):
    html = f'<div class="name {"done" if todo["done"] else ""}">{escape(todo["title"])}</div>'
    if when_text(todo):
        html += f'<div class="when {"late" if is_late(todo) else ""}">{when_text(todo)}</div>'
    if todo.get("note"):
        html += f'<div class="small">{escape(todo["note"])}</div>'
    if todo.get("tag"):
        html += f'<span class="tag">{escape(todo["tag"])}</span>'

    # The CSS reads the priority from this key and picks the color
    with st.container(key=f"row_{todo.get('priority', 'Medium')}_{index}", horizontal=True):
        # session_state is Streamlit's memory. Here it sets the tick from our saved data.
        key = f"done_{index}"
        st.session_state[key] = todo["done"]
        st.checkbox(f"Done: {todo['title']}", key=key, on_change=change_done, args=(index,),
                    label_visibility="collapsed")
        st.html(html)
        if st.button("", key=f"edit_{index}", icon=":material/more_vert:",
                     type="tertiary", help="Edit or delete"):
            task_window(index)


def show_empty(title, text):
    st.html(f'<div class="empty"><b>{title}</b>{text}</div>')


# ---------- Pages ----------
def home_page():
    hour = datetime.now().hour
    greeting = "Good morning" if hour < 12 else "Good afternoon" if hour < 17 else "Good evening"
    st.html(f'<div class="hello"><h1>{greeting}</h1>{today.strftime("%A, %d %B %Y")}</div>')

    search = st.text_input(
        "Search", placeholder="Search tasks", icon=":material/search:", label_visibility="collapsed"
    ).strip().lower()

    # Put open tasks in groups: {"Today": [(index, todo), ...], "Tomorrow": [...]}
    groups = {}
    for index, todo in sorted(enumerate(todos), key=sort_key):
        words = f"{todo['title']} {todo.get('note', '')} {todo.get('tag', '')}".lower()
        if not todo["done"] and search in words:
            groups.setdefault(group_name(todo), []).append((index, todo))

    if not groups and search:
        show_empty("No task found", "Try a different word.")
    elif not groups:
        show_empty("You are all done", "Press + to add a task.")

    for name, tasks in groups.items():
        st.html(f'<div class="group {"late" if name == "Late" else ""}">{name} ({len(tasks)})</div>')
        for index, todo in tasks:
            show_task(index, todo)


def go_to_day(day):
    st.session_state.day = day


def calendar_page():
    chosen = st.session_state.day
    monday = chosen - timedelta(days=chosen.weekday())
    week = [monday + timedelta(days=i) for i in range(7)]

    with st.container(key="month_row", horizontal=True):
        st.html(f'<div class="month">{chosen.strftime("%B %Y")}</div>')
        st.button("", key="last_week", icon=":material/chevron_left:", type="tertiary",
                  help="Last week", on_click=go_to_day, args=(chosen - timedelta(days=7),))
        st.button("Today", key="this_day", type="tertiary", on_click=go_to_day, args=(today,))
        st.button("", key="next_week", icon=":material/chevron_right:", type="tertiary",
                  help="Next week", on_click=go_to_day, args=(chosen + timedelta(days=7),))

    # Letters of the week, with a dot when a day has open tasks
    busy_days = {todo.get("date") for todo in todos if not todo["done"]}
    st.html('<div class="letters">' + "".join(
        f'<div>{day.strftime("%a")}<i class="{"busy" if str(day) in busy_days else ""}"></i></div>'
        for day in week
    ) + "</div>")

    with st.container(key="week"):
        for day in week:
            st.button(str(day.day), key=f"day_{day.weekday()}", on_click=go_to_day, args=(day,),
                      type="primary" if day == chosen else "tertiary")

    st.html(f'<div class="group">{chosen.strftime("%A, %d %B")}</div>')
    tasks = [pair for pair in enumerate(todos) if pair[1].get("date") == str(chosen)]
    if not tasks:
        show_empty("A free day", "Press + to add a task for this day.")
    for index, todo in sorted(tasks, key=sort_key):
        show_task(index, todo)


def done_page():
    finished = [pair for pair in enumerate(todos) if pair[1]["done"]]
    st.html(f'<div class="group">{len(finished)} of {len(todos)} tasks done</div>')
    if not finished:
        show_empty("Nothing finished yet", "Tick a task and it moves here.")
        return
    for index, todo in finished:
        show_task(index, todo)
    st.button("Delete all finished tasks", icon=":material/delete:", width="stretch",
              on_click=delete_done)


# ---------- Show the chosen page ----------
load_css("common", "todo")
if "day" not in st.session_state:
    st.session_state.day = today

PAGES = {
    "Home": (":material/home:", home_page),
    "Calendar": (":material/calendar_month:", calendar_page),
    "Done": (":material/task_alt:", done_page),
}
page = st.session_state.get("todo_page", "Home")
PAGES[page][1]()  # call the function of this page

with st.container(key="nav", horizontal=True):
    st.segmented_control(
        "Menu", PAGES, default="Home", required=True, key="todo_page", width="stretch",
        format_func=lambda name: f"{PAGES[name][0]} {name}", label_visibility="collapsed",
    )
    if st.button("", key="add_button", icon=":material/add:", type="primary", help="Add a task"):
        # On the Calendar page, the new task gets the chosen day
        task_window(day=st.session_state.day if page == "Calendar" else None)


# ---------- TRY IT YOURSELF ----------
# 1. Add a new list name to TAGS, like "Family".
# 2. On the Home page, add a selectbox to show only one list.

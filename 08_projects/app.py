# ==========================================
# ALL PROJECTS IN THE BROWSER (Streamlit)
# ==========================================
# Streamlit turns a Python file into a web page. No HTML, CSS or JavaScript needed.
#
# Run it:   streamlit run 08_projects/app.py
# Stop it:  press Ctrl + C in the terminal
#
# This file only makes the menu on the left. Each page is its own file.

import streamlit as st

st.set_page_config(page_title="My Python Projects", page_icon="🐍")

page = st.navigation([
    st.Page("calculator_app.py", title="Calculator", icon="🧮"),
    st.Page("todo_app.py", title="Todo List", icon="✅"),
    st.Page("expense_tracker_app.py", title="Expense Tracker", icon="💰"),
])
page.run()

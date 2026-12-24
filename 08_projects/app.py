# ==========================================
# ALL PROJECTS IN THE BROWSER (Streamlit)
# ==========================================
# Streamlit turns a Python file into a web page. No HTML, CSS or JavaScript needed.
#
# Run it:   streamlit run 08_projects/app.py
# Stop it:  press Ctrl + C in the terminal
#
# This file only makes the menu on the left. Each page is its own file.

# Icons come with Streamlit. Find more names at https://fonts.google.com/icons

import streamlit as st

st.set_page_config(page_title="My Python Projects", page_icon=":material/school:")

page = st.navigation([
    st.Page("calculator_app.py", title="Calculator", icon=":material/calculate:"),
    st.Page("todo_app.py", title="Todo List", icon=":material/checklist:"),
    st.Page("expense_tracker_app.py", title="Expense Tracker", icon=":material/account_balance_wallet:"),
])
page.run()

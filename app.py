import streamlit as st

from backend.data import DEFAULT_EXPENSES, DEFAULT_MEMBERS
from frontend.dashboard import render_dashboard
from frontend.sidebar import render_sidebar


st.set_page_config(
    page_title="Splitwise",
    page_icon=":material/account_balance_wallet:",
    layout="wide",
)

if "members" not in st.session_state:
    st.session_state.members = DEFAULT_MEMBERS.copy()

if "expenses" not in st.session_state:
    st.session_state.expenses = [
        expense.copy() for expense in DEFAULT_EXPENSES
    ]

render_sidebar()
render_dashboard()

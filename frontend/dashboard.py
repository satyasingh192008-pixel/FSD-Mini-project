import streamlit as st

from backend.services import (
    calculate_balances,
    calculate_settlements,
    calculate_total_expenses,
)
from frontend.expense_form import render_expense_form
from frontend.expense_table import render_expense_table


def render_dashboard():
    st.title("Expense overview", icon=":material/dashboard:")

    members = st.session_state.members
    expenses = st.session_state.expenses
    balances = calculate_balances(members, expenses)
    settlements = calculate_settlements(members, expenses)
    total_expenses = calculate_total_expenses(expenses)
    amount_to_settle = sum(item["amount"] for item in settlements)
    primary_member = members[0]
    primary_balance = balances.get(primary_member, 0)

    with st.container(horizontal=True):
        st.metric(
            "Total expenses",
            f"₹{total_expenses:,.2f}",
            border=True,
            chart_data=[240, 280, 260, 310, 295, total_expenses],
            chart_type="area",
        )
        st.metric(
            f"{primary_member}'s balance",
            f"₹{primary_balance:,.2f}",
            border=True,
            delta="Settled" if abs(primary_balance) < 0.005 else None,
        )
        st.metric(
            "To settle",
            f"₹{amount_to_settle:,.2f}",
            border=True,
        )

    left, right = st.columns([1.35, 1], gap="medium")

    with left:
        render_expense_form()

    with right:
        with st.container(border=True):
            st.subheader("Balances", icon=":material/groups:")

            for member in members:
                balance = balances[member]
                status = "Settled"
                icon = "payments"
                if balance > 0.005:
                    status = f"Gets back ₹{balance:,.2f}"
                    icon = "arrow_downward"
                elif balance < -0.005:
                    status = f"Owes ₹{abs(balance):,.2f}"
                    icon = "arrow_upward"

                row = st.container(horizontal=True, vertical_alignment="center")
                row.markdown(f":material/{icon}: **{member}**")
                row.markdown(status)

            st.subheader("Suggested settlements", icon=":material/swap_horiz:")
            if settlements:
                for item in settlements:
                    st.markdown(
                        f"**{item['from']}** pays **{item['to']}** "
                        f":green-badge[₹{item['amount']:,.2f}]"
                    )
            else:
                st.success(
                    "Everyone is settled up",
                    icon=":material/check_circle:",
                )

    render_expense_table()

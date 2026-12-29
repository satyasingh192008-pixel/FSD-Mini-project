import pandas as pd
import streamlit as st


def render_expense_table():
    with st.container(border=True):
        st.subheader("Recent expenses", icon=":material/receipt_long:")

        if st.session_state.expenses:
            expense_df = pd.DataFrame(st.session_state.expenses)
            expense_df["amount"] = expense_df["amount"].map(
                lambda value: float(value)
            )
            expense_df["Expense"] = expense_df["description"]
            expense_df["Paid by"] = expense_df["paid_by"]
            expense_df["Category"] = expense_df["category"]
            expense_df["Date"] = expense_df["date"]
            expense_df = expense_df[
                ["Expense", "Category", "Paid by", "Date", "amount"]
            ]

            st.dataframe(
                expense_df,
                key="expense_table",
                hide_index=True,
                column_config={
                    "amount": st.column_config.NumberColumn(
                        "Amount",
                        format="₹%.2f",
                    ),
                    "Category": st.column_config.TextColumn(),
                    "Paid by": st.column_config.TextColumn(),
                },
                alt="Recent shared expenses",
            )
        else:
            st.caption("No expenses yet.")

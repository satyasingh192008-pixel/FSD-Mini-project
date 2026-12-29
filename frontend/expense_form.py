import streamlit as st


EXPENSE_CATEGORIES = [
    "Dining",
    "Groceries",
    "Transport",
    "Accommodation",
    "Entertainment",
    "Other",
]


def render_expense_form():
    with st.container(border=True):
        st.subheader("Add an expense", icon=":material/add_card:")

        with st.form("expense_form", border=False):
            description = st.text_input(
                "Description",
                placeholder="What was it for?",
                key="expense_description",
            )
            amount = st.number_input(
                "Amount",
                min_value=0.01,
                step=1.0,
                format="%.2f",
                key="expense_amount",
            )

            category, paid_by = st.columns(2)
            with category:
                expense_category = st.selectbox(
                    "Category",
                    EXPENSE_CATEGORIES,
                )
            with paid_by:
                payer = st.selectbox("Paid by", st.session_state.members)

            expense_date = st.date_input("Date")
            submitted = st.form_submit_button(
                "Add expense",
                icon=":material/add:",
                type="primary",
                width="stretch",
                key="submit_expense",
            )

            if submitted:
                if description.strip() and amount > 0:
                    st.session_state.expenses.insert(
                        0,
                        {
                            "description": description.strip(),
                            "amount": float(amount),
                            "paid_by": payer,
                            "category": expense_category,
                            "date": expense_date.strftime("%Y-%m-%d"),
                        },
                    )
                    st.toast("Expense added")
                    st.rerun()
                else:
                    st.error("Enter a description and an amount greater than zero.")

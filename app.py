import pandas as pd
import streamlit as st


st.set_page_config(
    page_title="Splitwise",
    page_icon=":material/account_balance_wallet:",
    layout="wide",
)


if "members" not in st.session_state:
    st.session_state.members = ["Alex", "Sam", "Jordan", "Taylor"]

if "expenses" not in st.session_state:
    st.session_state.expenses = [
        {
            "description": "Weekend groceries",
            "amount": 84.50,
            "paid_by": "Alex",
            "category": "Groceries",
            "date": "2026-12-20",
        },
        {
            "description": "Dinner at La Piazza",
            "amount": 126.40,
            "paid_by": "Sam",
            "category": "Dining",
            "date": "2026-12-19",
        },
        {
            "description": "Cab to airport",
            "amount": 48.00,
            "paid_by": "Jordan",
            "category": "Transport",
            "date": "2026-12-18",
        },
    ]


def calculate_balances():
    balances = {member: 0.0 for member in st.session_state.members}

    for expense in st.session_state.expenses:
        amount = float(expense["amount"])
        payer = expense["paid_by"]
        split_members = st.session_state.members
        if split_members:
            share = amount / len(split_members)
            balances[payer] += amount
            for member in split_members:
                balances[member] -= share

    return balances


def calculate_settlements():
    balances = calculate_balances()
    debtors = []
    creditors = []

    for member, balance in balances.items():
        if balance < -0.005:
            debtors.append([member, -balance])
        elif balance > 0.005:
            creditors.append([member, balance])

    settlements = []
    debtor_index = 0
    creditor_index = 0

    while debtor_index < len(debtors) and creditor_index < len(creditors):
        debtor, debt = debtors[debtor_index]
        creditor, credit = creditors[creditor_index]
        amount = min(debt, credit)
        settlements.append({"from": debtor, "to": creditor, "amount": amount})

        debtors[debtor_index][1] -= amount
        creditors[creditor_index][1] -= amount

        if debtors[debtor_index][1] < 0.005:
            debtor_index += 1
        if creditors[creditor_index][1] < 0.005:
            creditor_index += 1

    return settlements


with st.sidebar:
    st.title("Splitwise", anchor=False)
    st.caption("Shared expenses, made simple")

    st.subheader("Group members")
    for member in st.session_state.members:
        col1, col2 = st.columns([4, 1])
        col1.write(member)
        if col2.button(
            ":material/delete:",
            key=f"remove_member_{member}",
            help=f"Remove {member}",
            width="content",
        ):
            if len(st.session_state.members) > 1:
                if any(expense["paid_by"] == member for expense in st.session_state.expenses):
                    st.toast(f"{member} has paid for an expense and cannot be removed")
                else:
                    st.session_state.members.remove(member)
                    st.rerun()

    with st.form("add_member", border=False):
        member_name = st.text_input(
            "Member name",
            placeholder="Add a member",
            label_visibility="collapsed",
        )
        added = st.form_submit_button(
            "Add member",
            icon=":material/person_add:",
            width="stretch",
            key="submit_member",
        )
        if added:
            name = member_name.strip()
            if name and name not in st.session_state.members:
                st.session_state.members.append(name)
                st.rerun()
            elif name:
                st.toast("That member is already in the group")

    st.caption("All expenses are split equally")


st.title("Expense overview", icon=":material/dashboard:")

total_expenses = sum(float(expense["amount"]) for expense in st.session_state.expenses)
balances = calculate_balances()
settlements = calculate_settlements()
amount_to_settle = sum(item["amount"] for item in settlements)

with st.container(horizontal=True):
    st.metric(
        "Total expenses",
        f"${total_expenses:,.2f}",
        border=True,
        chart_data=[240, 280, 260, 310, 295, total_expenses],
        chart_type="area",
    )
    st.metric(
        "Your balance",
        f"${balances.get('Alex', 0):,.2f}",
        border=True,
        delta="Settled" if abs(balances.get("Alex", 0)) < 0.005 else None,
    )
    st.metric(
        "To settle",
        f"${amount_to_settle:,.2f}",
        border=True,
    )

left, right = st.columns([1.35, 1], gap="medium")

with left:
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
                    ["Dining", "Groceries", "Transport", "Accommodation", "Entertainment", "Other"],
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

with right:
    with st.container(border=True):
        st.subheader("Balances", icon=":material/groups:")

        for member in st.session_state.members:
            balance = balances[member]
            status = "Settled"
            icon = "payments"
            if balance > 0.005:
                status = f"Gets back ${balance:,.2f}"
                icon = "arrow_downward"
            elif balance < -0.005:
                status = f"Owes ${abs(balance):,.2f}"
                icon = "arrow_upward"

            row = st.container(horizontal=True, vertical_alignment="center")
            row.markdown(f":material/{icon}: **{member}**")
            row.markdown(status)

        st.subheader("Suggested settlements", icon=":material/swap_horiz:")
        if settlements:
            for item in settlements:
                st.markdown(
                    f"**{item['from']}** pays **{item['to']}** "
                    f":green-badge[${item['amount']:,.2f}]"
                )
        else:
            st.success("Everyone is settled up", icon=":material/check_circle:")


with st.container(border=True):
    header_left, header_right = st.columns([4, 1])
    header_left.subheader("Recent expenses", icon=":material/receipt_long:")

    if st.session_state.expenses:
        expense_df = pd.DataFrame(st.session_state.expenses)
        expense_df["amount"] = expense_df["amount"].map(lambda value: float(value))
        expense_df["Expense"] = expense_df["description"]
        expense_df["Paid by"] = expense_df["paid_by"]
        expense_df["Category"] = expense_df["category"]
        expense_df["Date"] = expense_df["date"]
        expense_df = expense_df[["Expense", "Category", "Paid by", "Date", "amount"]]

        st.dataframe(
            expense_df,
            key="expense_table",
            hide_index=True,
            column_config={
                "amount": st.column_config.NumberColumn(
                    "Amount",
                    format="$%.2f",
                ),
                "Category": st.column_config.TextColumn(),
                "Paid by": st.column_config.TextColumn(),
            },
            alt="Recent shared expenses",
        )
    else:
        st.caption("No expenses yet.")

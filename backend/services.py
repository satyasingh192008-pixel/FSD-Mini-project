def calculate_balances(members, expenses):
    balances = {member: 0.0 for member in members}

    for expense in expenses:
        amount = float(expense["amount"])
        payer = expense["paid_by"]
        split_members = members

        if split_members:
            share = amount / len(split_members)
            if payer not in balances:
                balances[payer] = 0.0
            balances[payer] += amount
            for member in split_members:
                balances[member] -= share

    return balances


def calculate_settlements(members, expenses):
    balances = calculate_balances(members, expenses)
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


def calculate_total_expenses(expenses):
    return sum(float(expense["amount"]) for expense in expenses)

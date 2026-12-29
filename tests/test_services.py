from backend.services import (
    calculate_balances,
    calculate_settlements,
    calculate_total_expenses,
)


MEMBERS = ["A", "B"]
EXPENSES = [
    {
        "description": "Lunch",
        "amount": 100,
        "paid_by": "A",
        "category": "Dining",
        "date": "2026-12-25",
    }
]


def test_calculate_balances():
    assert calculate_balances(MEMBERS, EXPENSES) == {"A": 50.0, "B": -50.0}


def test_calculate_settlements():
    assert calculate_settlements(MEMBERS, EXPENSES) == [
        {"from": "B", "to": "A", "amount": 50.0}
    ]


def test_calculate_total_expenses():
    assert calculate_total_expenses(EXPENSES) == 100.0

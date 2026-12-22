from streamlit.testing.v1 import AppTest


def test_app_loads():
    at = AppTest.from_file("app.py").run(timeout=10)
    assert not at.exception
    assert len(at.metric) == 3
    assert at.title[0].value == "Expense overview"


def test_add_expense_updates_total():
    at = AppTest.from_file("app.py").run(timeout=10)
    at.text_input(key="expense_description").set_value("Movie tickets")
    at.number_input(key="expense_amount").set_value(40.00)
    at.form_submit_button(key="submit_expense").click().run()

    assert not at.exception
    assert at.metric[0].value == "$298.90"

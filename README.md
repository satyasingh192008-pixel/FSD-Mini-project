# Splitwise Expense Tracker

Splitwise is a Streamlit dashboard for tracking shared expenses, managing group members, calculating balances, and suggesting settlements.

## Features

- Add and remove group members
- Add expenses with a description, amount, payer, category, and date
- View total expenses, the current Alex balance, and the amount left to settle
- See which members are owed money or need to make payments
- Generate suggested settlement transactions
- Review recent expenses in a table
- Keep app data in the current Streamlit session

## Tech Stack

- Python
- Streamlit
- Pandas

## Project Structure

```text
.
|-- app.py                  # Streamlit entry point
|-- backend/
|   |-- __init__.py         # Backend exports
|   |-- data.py             # Default members and expenses
|   `-- services.py         # Balance and settlement calculations
|-- frontend/
|   |-- __init__.py
|   |-- sidebar.py          # Member controls
|   |-- expense_form.py     # Expense entry form
|   |-- expense_table.py    # Recent expenses table
|   `-- dashboard.py        # Dashboard layout and metrics
|-- tests/
|   |-- test_app.py         # Streamlit UI tests
|   `-- test_services.py    # Backend unit tests
|-- .streamlit/config.toml  # App theme
|-- requirements.txt
`-- README.md
```

## Getting Started

### Prerequisites

- Python 3.9 or later
- `pip`

### Installation

1. Clone the repository:

   ```bash
   git clone <repository-url>
   cd FSD-Mini-project
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   ```

   Windows:

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

   macOS/Linux:

   ```bash
   source .venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Running the App

From the project directory, run:

```bash
streamlit run app.py
```

Open the local URL shown in the terminal, usually `http://localhost:8501`.

## Running Tests

The project uses pytest with Streamlit's `AppTest` and direct backend unit tests.

```bash
python -m pytest tests
```

## How It Works

The app starts with default group members and example expenses stored in `st.session_state`. All expenses are split equally among the current group members.

For each expense:

- The payer receives credit for the full expense amount.
- Each group member has an equal share deducted from their balance.

The settlement calculation converts positive balances and negative balances into a list of recommended payments.

## Notes

- Data is stored only in Streamlit session state and resets when the session is restarted.
- The primary balance metric uses the first group member.
- A member who has paid at least one expense cannot be removed.

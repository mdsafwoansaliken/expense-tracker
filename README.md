# Expense Tracker

A simple interactive command-line expense tracker written in Python.

---

## Features

- Add expenses with category and date
- View all expenses
- View expenses by category
- View expenses by date
- Edit expenses
- Delete expenses
- Stores data locally using JSON

---

## Requirements

- Python 3.11+

---

## Installation

```bash
git clone https://github.com/mdsafwoansaliken/expense-tracker.git
cd expense-tracker
```

---

## Run

```bash
python main.py
```

---

## Example

```
=== Expense Tracker Action Menu ===
1: View Expenses
2: Add Expense
3: Edit Expense
4: Delete Expense
5: Exit

Enter the associated number to perform an action: 2

Amount: 500
Category: Food
Expenditure Date (YYYY-MM-DD): 2026-05-20

Expense added successfully!
```

```
=== Expense Tracker Action Menu ===
1: View Expenses
2: Add Expense
3: Edit Expense
4: Delete Expense
5: Exit

Enter the associated number to perform an action: 5

=== Expense Tracker Closed ===
```

---

## Project Structure

```
expense-tracker/
├── main.py
├── README.md
├── .gitignore
└── expense_data.json (auto-generated at runtime)
```

---

## Future Improvements

- Add date validation
- Show total spending
- Add category summaries
- Improve project structure (split into modules)
- Add search functionality

---

## Notes

- This is an interactive CLI application (menu-based).
- Data is stored locally in a JSON file.
- The JSON file is generated automatically after first use.
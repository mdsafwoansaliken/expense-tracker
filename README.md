# Expense Tracker

A simple interactive command-line expense tracker written in Python.

## Features

- Add expenses with category and date
- View all expenses
- View expenses by category
- View expenses by date
- Delete expenses
- Stores data locally

## Requirements

- Python 3.11+

## Installation

```bash
git clone https://github.com/mdsafwoansaliken/expense-tracker
cd expense_tracker
```

## Run

```bash
python main.py
```

## Example
===Expense Tracker Action Menu=== 
1: View Expenses, 2: Add Expense, 3: Edit Expense, 4: Delete Expense, 5: Exit
Enter the associated number to perform a action: 2
Amount: 500
Category: Food
Expenditure Date (YYYY-MM-DD): 2026-05-20
Expense added successfully!
===Expense Tracker Action Menu=== 
1: View Expenses, 2: Add Expense, 3: Edit Expense, 4: Delete Expense, 5: Exit
Enter the associated number to perform a action: 5
===Expense Tracker Closed===

## Project Structure

```
expense_tracker/
├── main.py
├── README.md
├── .gitignore
└── (expense_data.json gets created automatically when the app runs)

## Future Improvements

- Date validation
- Calculating total
- Modularizing structure

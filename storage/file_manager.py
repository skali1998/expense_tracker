import csv
from pathlib import Path
from datetime import datetime
from models.expense import Expense

DATA_FILE = Path("expenses.csv")

def save_expense(amount, category, note):
    expense = Expense(amount, category, note, datetime.now())
    with open(DATA_FILE, "a") as f:
        writer = csv.writer(f)
        writer.writerow([expense.amount, expense.category, expense.note, expense.timestamp.isoformat()])
    print("Expense saved.")

def load_expenses():
    expenses = []
    if not DATA_FILE.exists():
        return expenses
    with open(DATA_FILE) as f:
        reader = csv.reader(f)
        for row in reader:
            if not row:
                continue
            amount, category, note, timestamp = row
            expenses.append(Expense(float(amount), category, note, datetime.fromisoformat(timestamp)))
    return expenses

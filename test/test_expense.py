from models.expense import Expense
from datetime import datetime

def test_expense_str():
    e = Expense(100, "food", "lunch", datetime(2025, 11, 14))
    assert "food" in str(e)

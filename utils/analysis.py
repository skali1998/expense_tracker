from collections import defaultdict, Counter
from storage.file_manager import load_expenses
from datetime import datetime
import json

def generate_report(month: int, fmt: str):
    expenses = load_expenses()
    filtered = [e for e in expenses if e.timestamp.month == month]
    summary = defaultdict(float)
    for e in filtered:
        summary[e.category] += e.amount

    if fmt == "json":
        print(json.dumps(summary, indent=2))
    else:
        for cat, amt in summary.items():
            print(f"{cat}: ₹{amt}")

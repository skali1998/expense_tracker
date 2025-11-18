from dataclasses import dataclass
from datetime import datetime

@dataclass
class Expense:
    amount: float
    category: str
    note: str
    timestamp: datetime

    def __str__(self):
        return f"{self.timestamp.date()} - {self.category}: ₹{self.amount} ({self.note})"

    def __repr__(self):
        return f"Expense({self.amount}, '{self.category}', '{self.note}', {self.timestamp.isoformat()})"
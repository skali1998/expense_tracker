import csv
from pathlib import Path
from datetime import datetime, timedelta
import random

DATA_FILE = Path("expenses.csv")
CATEGORIES = ["food", "transport", "groceries", "entertainment", "utilities", "shopping"]
NOTES = [
    "Lunch at Paradise", "Uber to airport", "Big Bazaar haul", "Movie night", "Electricity bill", "Amazon order"
]

def generate_sample_expenses(n=50):
    now = datetime.now()
    with open(DATA_FILE, "w", newline="") as f:
        writer = csv.writer(f)
        for _ in range(n):
            amount = round(random.uniform(50, 500), 2)
            category = random.choice(CATEGORIES)
            note = random.choice(NOTES)
            days_ago = random.randint(0, 60)
            timestamp = now - timedelta(days=days_ago)
            writer.writerow([amount, category, note, timestamp.isoformat()])
    print(f"✅ Generated {n} sample expenses in {DATA_FILE}")

if __name__ == "__main__":
    generate_sample_expenses()
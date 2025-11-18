import os
import json
from pathlib import Path

CONFIG_PATH = Path("expenses.csv")

def get_config():
    if CONFIG_PATH.exists():
        with open(CONFIG_PATH) as f:
            return json.load(f)
    return {
        "currency": os.getenv("CURRENCY", "INR"),
        "default_cloud": os.getenv("DEFAULT_CLOUD", "aws")
    }

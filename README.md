🧾 Personal Expense Tracker (CLI-Based)
A Python-powered command-line tool to log, analyze, and sync your personal expenses. Built to demonstrate real-world use of Python fundamentals, OOP, functional tools, typing, concurrency, and more.

🚀 Features
Add expenses with category and notes
Generate monthly reports (text or JSON)
Sync data to mock cloud providers (AWS,AZure,Google Drive)
Store data in CSV format
Configurable via environment variables or JSON
Fully typed and testable
🧰 Tech Stack
Python 3.11+
Standard Library: csv, json, argparse, datetime, collections, pathlib, os, asyncio, concurrent.futures, re
Typing: TypedDict, Protocol, Optional, Union
Functional: map, filter, zip, functools, itertools
OOP: dataclass, composition, inheritance
CLI: argparse
Testing: pytest or unittest
📦 Installation
git clone https://github.com/yourusername/expense-tracker.git
cd expense-tracker
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt

import argparse

def parse_args():
    parser = argparse.ArgumentParser(description="Personal Expense Tracker")
    subparsers = parser.add_subparsers(dest="command")

    add = subparsers.add_parser("add")
    add.add_argument("--amount", type=float, required=True)
    add.add_argument("--category", type=str, required=True)
    add.add_argument("--note", type=str, default="")

    report = subparsers.add_parser("report")
    report.add_argument("--month", type=int, required=True)
    report.add_argument("--format", choices=["json", "text"], default="text")

    sync = subparsers.add_parser("sync")
    sync.add_argument("--cloud", type=str, choices=["aws", "gdrive"], default="aws")

    return parser.parse_args()

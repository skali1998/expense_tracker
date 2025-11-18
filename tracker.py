from utils.cli_args import parse_args
from storage.file_manager import save_expense, load_expenses
from utils.analysis import generate_report
from storage.cloud_sync import sync_to_cloud
import config

def main():
    args = parse_args()
    if args.command == "add":
        save_expense(args.amount, args.category, args.note)
    elif args.command == "report":
        generate_report(args.month, args.format)
    elif args.command == "sync":
        sync_to_cloud(args.cloud)
    else:
        print("Unknown command")

if __name__ == "__main__":
    main()

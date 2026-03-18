from src.expense_tracker import ExpenseTracker
from src.cli import run_menu

if __name__ == "__main__":
    run_menu(ExpenseTracker(data_file="expenses.json"))

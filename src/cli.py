from src.expense_tracker import ExpenseTracker

TABLE_WIDTH = 60


def prompt_add_expense(tracker: ExpenseTracker) -> None:
    """Prompt the user for expense details and add it to the tracker."""
    try:
        amount = float(input("Amount: $"))
    except ValueError:
        print("Invalid amount.")
        return

    category = input("Category (e.g. Food, Transport, Entertainment): ").strip()
    description = input("Description: ").strip()

    expense = tracker.add(amount, category, description)
    print(f"Added: ${expense.amount:.2f} for {expense.category}")


def display_expenses(tracker: ExpenseTracker) -> None:
    """Print all expenses in a formatted table."""
    expenses = tracker.all_expenses()
    if not expenses:
        print("No expenses recorded.")
        return

    print(f"\n{'ID':<5} {'Date':<12} {'Amount':<10} {'Category':<15} Description")
    print("-" * TABLE_WIDTH)
    for e in expenses:
        print(f"{e.id:<5} {e.date:<12} ${e.amount:<9.2f} {e.category:<15} {e.description}")
    print()


def display_totals(tracker: ExpenseTracker) -> None:
    """Print total spending and a breakdown by category."""
    if not tracker.all_expenses():
        print("No expenses recorded.")
        return

    print(f"\nTotal spending: ${tracker.total():.2f}")
    print("\nBy category:")
    for category, amount in tracker.by_category().items():
        print(f"  {category:<20} ${amount:.2f}")
    print()


def run_menu(tracker: ExpenseTracker) -> None:
    """Run the interactive CLI menu loop."""
    menu = {
        "1": ("Add expense", prompt_add_expense),
        "2": ("View all expenses", display_expenses),
        "3": ("Total spending", display_totals),
        "4": ("Quit", None),
    }

    while True:
        print("\n--- Expense Tracker ---")
        for key, (label, _) in menu.items():
            print(f"  {key}. {label}")

        choice = input("Choose an option: ").strip()

        if choice == "4":
            print("Goodbye!")
            break
        elif choice in menu:
            _, action = menu[choice]
            action(tracker)
        else:
            print("Invalid choice.")

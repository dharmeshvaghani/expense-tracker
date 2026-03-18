import json
import os
from collections import defaultdict
from typing import Dict, List

from src.expense import Expense


class ExpenseTracker:
    """Manages a collection of expenses with JSON-backed persistence."""

    def __init__(self, data_file: str = "expenses.json") -> None:
        """Initialize the tracker and load existing expenses from disk.

        Args:
            data_file: Path to the JSON file used for persistence.
        """
        self.data_file = data_file
        self.expenses: List[Expense] = self._load()

    def _load(self) -> List[Expense]:
        """Load expenses from the data file.

        Returns:
            List of Expense objects, or an empty list if the file does not exist.
        """
        if os.path.exists(self.data_file):
            with open(self.data_file, "r") as f:
                return [Expense.from_dict(e) for e in json.load(f)]
        return []

    def save(self) -> None:
        """Persist all expenses to the data file as JSON."""
        with open(self.data_file, "w") as f:
            json.dump([e.to_dict() for e in self.expenses], f, indent=2)

    def add(self, amount: float, category: str, description: str) -> Expense:
        """Add a new expense and persist it to disk.

        Args:
            amount: Expense amount in dollars.
            category: Category label (e.g. Food, Transport).
            description: Short description of the expense.

        Returns:
            The newly created Expense object.
        """
        next_id = len(self.expenses) + 1
        expense = Expense.create(next_id, amount, category, description)
        self.expenses.append(expense)
        self.save()
        return expense

    def all_expenses(self) -> List[Expense]:
        """Return all recorded expenses.

        Returns:
            List of all Expense objects in insertion order.
        """
        return self.expenses

    def total(self) -> float:
        """Calculate the total amount spent across all expenses.

        Returns:
            Sum of all expense amounts, or 0.0 if there are none.
        """
        return sum(e.amount for e in self.expenses)

    def by_category(self) -> Dict[str, float]:
        """Summarize total spending per category, sorted highest first.

        Returns:
            Dictionary mapping category name to total amount, sorted descending.
        """
        totals: Dict[str, float] = defaultdict(float)
        for expense in self.expenses:
            totals[expense.category] += expense.amount
        return dict(sorted(totals.items(), key=lambda item: item[1], reverse=True))

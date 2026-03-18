import tempfile
import os
from datetime import datetime

from src.expense import Expense
from src.expense_tracker import ExpenseTracker


def make_tracker():
    """Return an ExpenseTracker backed by a fresh temp file."""
    tmp = tempfile.NamedTemporaryFile(suffix=".json", delete=False)
    tmp.close()
    os.unlink(tmp.name)  # remove so _load() sees a missing file
    return ExpenseTracker(data_file=tmp.name), tmp.name


# --- Expense dataclass ---

def test_expense_create_sets_today():
    e = Expense.create(1, 9.99, "Food", "Lunch")
    assert e.date == datetime.now().strftime("%Y-%m-%d")
    assert e.id == 1
    assert e.amount == 9.99
    assert e.category == "Food"
    assert e.description == "Lunch"


def test_expense_round_trip():
    e = Expense.create(2, 5.50, "Transport", "Bus")
    assert Expense.from_dict(e.to_dict()) == e


# --- ExpenseTracker ---

def test_load_missing_file_returns_empty():
    tracker, path = make_tracker()
    assert tracker.expenses == []
    # cleanup not needed — file was never created


def test_save_and_reload():
    tracker, path = make_tracker()
    try:
        tracker.add(10.0, "Food", "Pizza")
        tracker.add(5.0, "Transport", "Bus")

        reloaded = ExpenseTracker(data_file=path)
        assert len(reloaded.expenses) == 2
        assert reloaded.expenses[0].amount == 10.0
        assert reloaded.expenses[1].category == "Transport"
    finally:
        if os.path.exists(path):
            os.unlink(path)


def test_add_assigns_sequential_ids():
    tracker, path = make_tracker()
    try:
        e1 = tracker.add(1.0, "A", "first")
        e2 = tracker.add(2.0, "B", "second")
        e3 = tracker.add(3.0, "C", "third")
        assert e1.id == 1
        assert e2.id == 2
        assert e3.id == 3
    finally:
        if os.path.exists(path):
            os.unlink(path)


def test_total_sums_correctly():
    tracker, path = make_tracker()
    try:
        tracker.add(10.0, "Food", "a")
        tracker.add(5.0, "Food", "b")
        tracker.add(3.0, "Transport", "c")
        assert tracker.total() == 18.0
    finally:
        if os.path.exists(path):
            os.unlink(path)


def test_total_empty_returns_zero():
    tracker, path = make_tracker()
    assert tracker.total() == 0.0


def test_by_category_groups_and_sorts():
    tracker, path = make_tracker()
    try:
        tracker.add(5.0, "Transport", "bus")
        tracker.add(10.0, "Food", "pizza")
        tracker.add(3.0, "Food", "snack")
        result = tracker.by_category()
        assert list(result.keys()) == ["Food", "Transport"]
        assert result["Food"] == 13.0
        assert result["Transport"] == 5.0
    finally:
        if os.path.exists(path):
            os.unlink(path)


def test_by_category_empty_returns_empty_dict():
    tracker, path = make_tracker()
    assert tracker.by_category() == {}

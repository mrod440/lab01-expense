"""
Pure-logic expense manager module.

This module stores expenses in a module-level list and provides functions to
add expenses, filter them by category, and calculate the total amount.
"""

# Module-level list that persists across function calls.
expenses = []
# Counter for generating unique expense IDs.
_next_id = 1


def add_expense(amount, category, date):
    """
    Create and store a new expense item.

    Returns the created expense dictionary (including the generated ID).
    """
    global _next_id
    expense_id = _next_id
    _next_id += 1

    expense = {
        "id": expense_id,
        "amount": float(amount),
        "category": category,
        "date": date,
    }

    expenses.append(expense)
    return expense


def get_expenses_by_category(category):
    """
    Return a list of all expenses that match the given category.
    Returns an empty list if no expenses match.
    """
    matching_expenses = []

    for expense in expenses:
        if expense.get("category") == category:
            matching_expenses.append(expense)

    return matching_expenses


def calculate_total():
    """
    Return the sum total of all recorded expenses as a float.
    Returns 0.0 if there are no expenses.
    """
    total = 0.0

    for expense in expenses:
        total += float(expense.get("amount", 0.0))

    return total

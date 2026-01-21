# Expense Manager Spec

## Goal
Create a pure-logic Python module for an expense manager application. The
module must not contain any input or GUI code; only pure logic. This module
will be used by a mobile application and a web browser later on.

## Data Structure
An expense item is a dictionary with:
- ID (string): UUID identifier, auto-generated and unique per expense.
- amount (float): Cost of the expense.
- category (string): Category of the expense (e.g., "Food", "Utilities").
- date (string): Expense date formatted as `yyyy-mm-dd`.

All expenses are stored in a module-level list of dictionaries. This list is initialized as an empty list and persists across function calls.

## Functions
- add_expense(amount, category, date): Create and store a new expense item.
  Returns the created expense dictionary (including the generated ID).
- get_expenses_by_category(category): Return a list of all expenses that match
  the given category. Returns an empty list if no expenses match.
- calculate_total(): Return the sum total of all recorded expenses as a float.
  Returns 0.0 if there are no expenses.

## Constraints
- No UI code.
- No input handling.
- The list must be a list of dictionaries.
- Input validation is not required - assume valid inputs from calling code.
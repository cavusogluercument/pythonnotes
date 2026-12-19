# Mini projects / Mini projeler

## 1. Engineering calculator
[Source](engineering_calculator.py)

- Ohm's law: calculate current and power.
- Parallel resistor equivalent.
- Two-resistor voltage divider.
- Rejects invalid, non-finite or non-positive resistance values.

## 2. Expense tracker
[Source](expense_tracker.py)

- Exact money calculations with `Decimal`.
- Category totals and grand total.
- Remaining budget, including negative values when over budget.
- Stable text report and validation of categories/amounts.

## Run

From the repository root:

```bash
python projects/engineering_calculator.py
python projects/expense_tracker.py
python -m unittest tests.test_projects -v
```

Both projects are self-contained and use only the Python standard library.

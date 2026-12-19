"""Summarize expenses by category using exact decimal arithmetic."""
from decimal import Decimal


def totals(expenses: list[tuple[str, Decimal]]) -> dict[str, Decimal]:
    result: dict[str, Decimal] = {}
    for category, amount in expenses:
        if not amount.is_finite() or amount < 0:
            raise ValueError("Expense must be finite and nonnegative")
        result[category] = result.get(category, Decimal("0")) + amount
    return result


if __name__ == "__main__":
    print(totals([("Books", Decimal("12.50")), ("Books", Decimal("7.50"))]))

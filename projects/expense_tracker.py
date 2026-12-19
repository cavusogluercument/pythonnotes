"""Small in-memory expense tracker using exact Decimal arithmetic."""
from collections import defaultdict
from decimal import Decimal


def totals(expenses: list[tuple[str, Decimal]]) -> dict[str, Decimal]:
    """Aggregate nonnegative finite amounts by nonempty category."""
    result: dict[str, Decimal] = defaultdict(lambda: Decimal("0"))
    for category, amount in expenses:
        if not category.strip():
            raise ValueError("Category cannot be empty")
        if not amount.is_finite() or amount < 0:
            raise ValueError("Expense must be finite and nonnegative")
        result[category.strip()] += amount
    return dict(result)


def grand_total(expenses: list[tuple[str, Decimal]]) -> Decimal:
    """Return the sum of all expenses."""
    return sum(totals(expenses).values(), Decimal("0"))


def budget_remaining(budget: Decimal, expenses: list[tuple[str, Decimal]]) -> Decimal:
    """Return remaining budget; negative means the budget was exceeded."""
    if not budget.is_finite() or budget < 0:
        raise ValueError("Budget must be finite and nonnegative")
    return budget - grand_total(expenses)


def report(expenses: list[tuple[str, Decimal]]) -> str:
    """Build a stable, human-readable category summary."""
    grouped = totals(expenses)
    lines = [f"{category}: {amount:.2f}" for category, amount in sorted(grouped.items())]
    lines.append(f"TOTAL: {grand_total(expenses):.2f}")
    return "\n".join(lines)


if __name__ == "__main__":
    sample = [("Books", Decimal("12.50")), ("Books", Decimal("7.50")),
              ("Transport", Decimal("4.25"))]
    print(report(sample))
    print("Remaining from 50.00:", budget_remaining(Decimal("50.00"), sample))

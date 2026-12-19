"""Type annotations describe expected types."""
from collections.abc import Sequence


def average(values: Sequence[float]) -> float:
    if not values:
        raise ValueError("Expected at least one value")
    return sum(values) / len(values)


if __name__ == "__main__":
    print(average([1, 2, 3]))

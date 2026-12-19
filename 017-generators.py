"""Generators / Üreteçler."""
from collections.abc import Iterator


def squares(count: int) -> Iterator[int]:
    for number in range(count):
        yield number ** 2


if __name__ == "__main__":
    print(list(squares(5)))

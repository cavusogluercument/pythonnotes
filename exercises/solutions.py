"""Reference solutions for the practice exercises."""


def fahrenheit(celsius: float) -> float:
    return celsius * 9 / 5 + 32


def palindrome(text: str) -> bool:
    normalized = "".join(c.casefold() for c in text if c.isalnum())
    return normalized == normalized[::-1]


def word_counts(text: str) -> dict[str, int]:
    counts: dict[str, int] = {}
    for word in text.casefold().split():
        counts[word] = counts.get(word, 0) + 1
    return counts


def unique(values: list[int]) -> list[int]:
    return list(dict.fromkeys(values))


def average(values: list[float]) -> float:
    if not values:
        raise ValueError("Empty sequence")
    return sum(values) / len(values)


def fibonacci(n: int) -> list[int]:
    if n < 0:
        raise ValueError("n must be nonnegative")
    result = []
    a, b = 0, 1
    for _ in range(n):
        result.append(a)
        a, b = b, a + b
    return result


def count_even(values: list[int]) -> int:
    return sum(n % 2 == 0 for n in values)


def second_largest(values: list[int]) -> int:
    distinct = sorted(set(values))
    if len(distinct) < 2:
        raise ValueError("At least two distinct values required")
    return distinct[-2]

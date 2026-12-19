"""List, set and dictionary comprehensions."""
if __name__ == "__main__":
    numbers = range(1, 6)
    print([n ** 2 for n in numbers])
    print({n for n in numbers if n % 2 == 0})
    print({n: n ** 2 for n in numbers})

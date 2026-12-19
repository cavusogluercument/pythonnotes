"""Lambda, map and filter."""
if __name__ == "__main__":
    numbers = [1, 2, 3, 4]
    print(list(map(lambda n: n ** 2, numbers)))
    print(list(filter(lambda n: n % 2 == 0, numbers)))

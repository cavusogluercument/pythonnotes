"""Exception handling / Hata yönetimi."""

def parse_integer(value: str) -> int | None:
    """Return an integer, or None for invalid input."""
    try:
        return int(value)
    except ValueError:
        return None


if __name__ == "__main__":
    for value in ("42", "abc", "-5"):
        print(value, parse_integer(value))

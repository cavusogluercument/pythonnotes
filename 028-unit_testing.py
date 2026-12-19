"""Unit testing with the standard library."""
import unittest


def add(a: int, b: int) -> int:
    return a + b


class AdditionTests(unittest.TestCase):
    def test_positive(self):
        self.assertEqual(add(2, 3), 5)

    def test_negative(self):
        self.assertEqual(add(-2, 2), 0)


if __name__ == "__main__":
    unittest.main()

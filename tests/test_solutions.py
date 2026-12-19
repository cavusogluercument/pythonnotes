import unittest
from exercises import solutions as s


class SolutionTests(unittest.TestCase):
    def test_temperature(self):
        self.assertEqual(s.fahrenheit(0), 32)
        self.assertEqual(s.fahrenheit(-40), -40)

    def test_palindrome(self):
        self.assertTrue(s.palindrome("Never odd or even"))
        self.assertFalse(s.palindrome("Python"))

    def test_counts(self):
        self.assertEqual(s.word_counts("Ada ada"), {"ada": 2})

    def test_unique(self):
        self.assertEqual(s.unique([2, 1, 2]), [2, 1])

    def test_average(self):
        self.assertEqual(s.average([1, 3]), 2)
        with self.assertRaises(ValueError):
            s.average([])

    def test_fibonacci(self):
        self.assertEqual(s.fibonacci(6), [0, 1, 1, 2, 3, 5])
        self.assertEqual(s.fibonacci(0), [])
        with self.assertRaises(ValueError):
            s.fibonacci(-1)

    def test_even(self):
        self.assertEqual(s.count_even([0, 1, 2, -4]), 3)

    def test_second_largest(self):
        self.assertEqual(s.second_largest([3, 3, 2, 1]), 2)
        with self.assertRaises(ValueError):
            s.second_largest([1, 1])

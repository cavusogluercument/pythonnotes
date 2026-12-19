import unittest
from decimal import Decimal

from projects.engineering_calculator import circuit, parallel_resistance, voltage_divider
from projects.expense_tracker import totals, grand_total, budget_remaining, report


class EngineeringCalculatorTests(unittest.TestCase):
    def test_ohms_law_and_power(self):
        self.assertEqual(circuit(12, 6), (2, 24))

    def test_invalid_resistance(self):
        for value in (0, -1, float("inf"), float("nan")):
            with self.subTest(value=value), self.assertRaises(ValueError):
                circuit(12, value)

    def test_parallel_resistance(self):
        self.assertAlmostEqual(parallel_resistance(6, 3), 2)

    def test_parallel_rejects_empty_or_invalid(self):
        with self.assertRaises(ValueError):
            parallel_resistance()
        with self.assertRaises(ValueError):
            parallel_resistance(10, 0)

    def test_voltage_divider(self):
        self.assertEqual(voltage_divider(12, 1000, 1000), 6)


class ExpenseTrackerTests(unittest.TestCase):
    def setUp(self):
        self.items = [("Books", Decimal("12.50")), ("Books", Decimal("7.50")),
                      ("Transport", Decimal("4.25"))]

    def test_category_totals(self):
        self.assertEqual(totals(self.items), {
            "Books": Decimal("20.00"), "Transport": Decimal("4.25")})

    def test_grand_total_and_budget(self):
        self.assertEqual(grand_total(self.items), Decimal("24.25"))
        self.assertEqual(budget_remaining(Decimal("50"), self.items), Decimal("25.75"))

    def test_budget_can_be_exceeded(self):
        self.assertEqual(budget_remaining(Decimal("10"), self.items), Decimal("-14.25"))

    def test_invalid_expense(self):
        for amount in (Decimal("-1"), Decimal("NaN"), Decimal("Infinity")):
            with self.subTest(amount=amount), self.assertRaises(ValueError):
                totals([("Books", amount)])
        with self.assertRaises(ValueError):
            totals([(" ", Decimal("1"))])

    def test_report(self):
        result = report(self.items)
        self.assertIn("Books: 20.00", result)
        self.assertTrue(result.endswith("TOTAL: 24.25"))


if __name__ == "__main__":
    unittest.main()

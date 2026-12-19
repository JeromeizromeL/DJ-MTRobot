import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from openpyxl import load_workbook

from bom import Budget, SHEET, WORKBOOK, estimate


class BudgetTests(unittest.TestCase):
    def test_tracked_workbook(self):
        budget = estimate()
        self.assertEqual(budget, Budget(97, 515, 1000))
        self.assertAlmostEqual(budget.minutes, 99.03, places=2)
        self.assertFalse(budget.passed)
        self.assertIn("margin -20.97 min", budget.report())

    def test_battery_swap_changes_mass_and_runtime(self):
        budget = estimate(battery=(1200, 26))
        self.assertAlmostEqual(budget.grams, 101.4)
        self.assertAlmostEqual(budget.minutes, 118.83, places=2)
        self.assertFalse(budget.passed)

    def test_target_boundaries(self):
        self.assertTrue(Budget(99.9, 425, 1000).passed)
        self.assertFalse(Budget(100, 425, 1000).passed)

    def test_invalid_battery(self):
        for battery in [(0, 26), (1000, -1), (float("nan"), 26)]:
            with self.subTest(battery=battery), self.assertRaises(ValueError):
                estimate(battery=battery)

    def test_recalculate_from_edited_inputs(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "scenario.xlsx"
            book = load_workbook(WORKBOOK)
            sheet = book[SHEET]
            sheet["I5"] = 45  # Four motors each draw 25 mA less.
            book.save(path)
            self.assertEqual(estimate(path), Budget(97, 415, 1000))
            sheet["I5"] = None
            book.save(path)
            book.close()
            with self.assertRaisesRegex(ValueError, "I5"):
                estimate(path)


if __name__ == "__main__":
    unittest.main()

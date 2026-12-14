import unittest

from budget import budget_or_default


class BudgetTests(unittest.TestCase):
    def test_explicit_budget(self):
        self.assertEqual(budget_or_default(7), 7)

    def test_unspecified_budget(self):
        self.assertEqual(budget_or_default(None), 10)

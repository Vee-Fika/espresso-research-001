import csv
import unittest
from pathlib import Path
from economics import calculate

class WorkflowTests(unittest.TestCase):
    def setUp(self):
        with (Path(__file__).parent.parent / "field/example_workflows.csv").open() as f:
            self.rows = list(csv.DictReader(f))
    def test_baseline(self):
        result = calculate(self.rows[0])
        self.assertEqual(result["active_person_min"],112)
        self.assertAlmostEqual(result["ingredients"],107.2)
        self.assertAlmostEqual(result["total"],214.2)
    def test_time_is_not_payroll(self):
        self.assertEqual(calculate(self.rows[0])["paid_wage"],calculate(self.rows[2])["paid_wage"])
        self.assertLess(calculate(self.rows[2])["active_person_min"],calculate(self.rows[0])["active_person_min"])
    def test_invalid(self):
        row = dict(self.rows[0], orders="0")
        with self.assertRaises(ValueError): calculate(row)
        row = dict(self.rows[0], paid_roster_person_min="0")
        with self.assertRaises(ValueError): calculate(row)

if __name__ == "__main__":
    unittest.main()

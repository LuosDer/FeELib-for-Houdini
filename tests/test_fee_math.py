import runpy
import unittest
from pathlib import Path

valueType = runpy.run_path(str(Path(__file__).resolve().parents[1] / "scripts/python/fee_Math.py"))["valueType"]


class NumberTests(unittest.TestCase):
    def test_classification(self):
        for expected, cases in enumerate([
            ["01", " -12 ", "+0"],
            ["1.0", "1e2", "nan", "-inf"],
            ["", "1+2", "abc", None],
        ]):
            for value in cases:
                with self.subTest(value=value):
                    self.assertEqual(valueType(value), expected)

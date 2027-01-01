"""Tests for scripts/ohm.py."""
import math
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))
import ohm  # noqa: E402


class OhmTest(unittest.TestCase):
    def test_expected_power(self):
        self.assertAlmostEqual(ohm.expected_power(230, 10, 'mode2AC1p'), 2300.0)
        self.assertAlmostEqual(ohm.expected_power(230, 32, 'mode3AC3p'), math.sqrt(3) * 230 * 32)
        self.assertIsNone(ohm.expected_power(0, 10, 'mode2AC1p'))
        self.assertIsNone(ohm.expected_power('bad', 10, 'mode2AC1p'))
        self.assertIsNone(ohm.expected_power(float('nan'), 10, 'mode2AC1p'))


if __name__ == '__main__':
    unittest.main()

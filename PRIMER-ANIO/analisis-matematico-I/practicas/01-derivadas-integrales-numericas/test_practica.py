"""Pruebas de la práctica de cálculo numérico."""

import unittest

from practica import central_difference, trapezoidal_rule


class NumericalCalculusTests(unittest.TestCase):
    def test_central_difference_for_square(self):
        result = central_difference(lambda x: x**2, 3.0, 1e-3)
        self.assertAlmostEqual(result, 6.0, places=8)

    def test_central_difference_rejects_nonpositive_step(self):
        with self.assertRaises(ValueError):
            central_difference(lambda x: x**2, 3.0, 0.0)

    def test_central_difference_rejects_nonfinite_step(self):
        with self.assertRaises(ValueError):
            central_difference(lambda x: x**2, 3.0, float("inf"))

    def test_central_difference_rejects_nonfinite_point(self):
        with self.assertRaises(ValueError):
            central_difference(lambda x: x**2, float("nan"), 0.1)

    def test_trapezoidal_rule_converges_for_square(self):
        exact = 8.0 / 3.0
        coarse_error = abs(trapezoidal_rule(lambda x: x**2, 0.0, 2.0, 4) - exact)
        fine_error = abs(trapezoidal_rule(lambda x: x**2, 0.0, 2.0, 40) - exact)
        self.assertLess(fine_error, coarse_error)

    def test_trapezoidal_rule_constant_function(self):
        result = trapezoidal_rule(lambda x: 5.0, -2.0, 3.0, 7)
        self.assertAlmostEqual(result, 25.0, places=12)

    def test_trapezoidal_rule_rejects_nonpositive_intervals(self):
        with self.assertRaises(ValueError):
            trapezoidal_rule(lambda x: x, 0.0, 1.0, 0)

    def test_trapezoidal_rule_rejects_noninteger_intervals(self):
        with self.assertRaises(ValueError):
            trapezoidal_rule(lambda x: x, 0.0, 1.0, 2.5)

    def test_trapezoidal_rule_rejects_boolean_intervals(self):
        with self.assertRaises(ValueError):
            trapezoidal_rule(lambda x: x, 0.0, 1.0, True)

    def test_trapezoidal_rule_rejects_nonfinite_bounds(self):
        with self.assertRaises(ValueError):
            trapezoidal_rule(lambda x: x, 0.0, float("inf"), 10)

    def test_zero_width_interval(self):
        result = trapezoidal_rule(lambda x: x**2, 2.0, 2.0, 5)
        self.assertEqual(result, 0.0)


if __name__ == "__main__":
    unittest.main()

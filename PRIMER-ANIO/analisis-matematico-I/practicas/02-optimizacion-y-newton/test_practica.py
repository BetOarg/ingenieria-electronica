"""Pruebas de optimización y método de Newton."""

import unittest

from practica import newton_method, optimal_square_side, rectangle_area


class OptimizationAndNewtonTests(unittest.TestCase):
    def test_newton_approximates_square_root_two(self):
        result = newton_method(
            lambda x: x**2 - 2.0,
            lambda x: 2.0 * x,
            1.5,
            5,
        )
        self.assertAlmostEqual(result**2, 2.0, places=12)

    def test_newton_rejects_nonpositive_iterations(self):
        with self.assertRaises(ValueError):
            newton_method(lambda x: x, lambda x: 1.0, 1.0, 0)

    def test_newton_rejects_boolean_iterations(self):
        with self.assertRaises(ValueError):
            newton_method(lambda x: x, lambda x: 1.0, 1.0, True)

    def test_newton_rejects_nonfinite_initial_value(self):
        with self.assertRaises(ValueError):
            newton_method(lambda x: x, lambda x: 1.0, float("nan"), 1)

    def test_newton_rejects_nonfinite_function_value(self):
        with self.assertRaises(ValueError):
            newton_method(lambda _x: float("inf"), lambda _x: 1.0, 1.0, 1)

    def test_newton_rejects_nonfinite_derivative(self):
        with self.assertRaises(ValueError):
            newton_method(lambda x: x, lambda _x: float("nan"), 1.0, 1)

    def test_newton_rejects_zero_derivative(self):
        with self.assertRaises(ZeroDivisionError):
            newton_method(lambda x: 1.0, lambda x: 0.0, 1.0, 1)

    def test_square_maximizes_rectangle_area(self):
        side = optimal_square_side(20.0)
        self.assertAlmostEqual(side, 5.0, places=12)
        self.assertAlmostEqual(rectangle_area(side, 20.0), 25.0, places=12)

    def test_rectangle_rejects_invalid_side(self):
        with self.assertRaises(ValueError):
            rectangle_area(0.0, 20.0)

    def test_rectangle_rejects_nonfinite_perimeter(self):
        with self.assertRaises(ValueError):
            rectangle_area(2.0, float("inf"))

    def test_rectangle_rejects_nonfinite_side(self):
        with self.assertRaises(ValueError):
            rectangle_area(float("nan"), 20.0)


if __name__ == "__main__":
    unittest.main()

"""Pruebas automáticas de referencia para el Laboratorio 01."""

import unittest

import numpy as np
import sympy as sp
from scipy.linalg import solve


class TestLaboratorio01(unittest.TestCase):
    def test_raiz_del_polinomio(self) -> None:
        x = sp.symbols("x")
        polynomial = x**3 - 2 * x - 5
        root = sp.nsolve(polynomial, x, 2)
        self.assertAlmostEqual(float(root), 2.0945514815, places=9)
        self.assertLess(abs(float(polynomial.subs(x, root))), 1e-10)

    def test_sistema_lineal(self) -> None:
        matrix = np.array([[3.0, 1.0], [1.0, 2.0]])
        vector = np.array([9.0, 8.0])
        solution = solve(matrix, vector)
        np.testing.assert_allclose(solution, np.array([2.0, 3.0]), atol=1e-12)
        np.testing.assert_allclose(matrix @ solution, vector, atol=1e-12)


if __name__ == "__main__":
    unittest.main(verbosity=2)

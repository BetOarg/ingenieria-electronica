"""Actividad B: resolver Ax=b y calcular el residuo numérico."""

import numpy as np
from scipy.linalg import solve


def main() -> None:
    matrix = np.array([[3.0, 1.0], [1.0, 2.0]])
    vector = np.array([9.0, 8.0])

    solution = solve(matrix, vector)
    residual = matrix @ solution - vector

    print(f"Solución: {solution}")
    print(f"Residuo: {residual}")
    print(f"Norma del residuo: {np.linalg.norm(residual):.3e}")


if __name__ == "__main__":
    main()

"""Actividad A: resolver y comprobar una raíz de x**3 - 2*x - 5."""

import sympy as sp


def main() -> None:
    x = sp.symbols("x")
    polynomial = x**3 - 2 * x - 5
    approximation = sp.nsolve(polynomial, x, 2)
    residual = sp.N(polynomial.subs(x, approximation), 16)

    print(f"Polinomio: {polynomial}")
    print(f"Raíz real aproximada: {sp.N(approximation, 12)}")
    print(f"Comprobación (residuo): {residual}")


if __name__ == "__main__":
    main()

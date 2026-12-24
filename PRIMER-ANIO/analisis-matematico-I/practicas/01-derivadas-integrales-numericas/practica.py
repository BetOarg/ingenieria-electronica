"""Práctica de diferencias centrales y regla compuesta del trapecio.

Solo utiliza la biblioteca estándar de Python.
"""

from __future__ import annotations

from collections.abc import Callable
from math import isfinite


def central_difference(
    function: Callable[[float], float], x: float, step: float
) -> float:
    """Aproxima f'(x) con diferencias centrales."""
    if not isfinite(x):
        raise ValueError("x debe ser finito")
    if not isfinite(step) or step <= 0:
        raise ValueError("step debe ser positivo y finito")
    return (function(x + step) - function(x - step)) / (2.0 * step)


def trapezoidal_rule(
    function: Callable[[float], float], start: float, end: float, intervals: int
) -> float:
    """Aproxima la integral definida con la regla compuesta del trapecio."""
    if not isinstance(intervals, int) or isinstance(intervals, bool) or intervals <= 0:
        raise ValueError("intervals debe ser un entero positivo")
    if not isfinite(start) or not isfinite(end):
        raise ValueError("los extremos deben ser finitos")
    if start == end:
        return 0.0

    step = (end - start) / intervals
    total = 0.5 * (function(start) + function(end))
    for index in range(1, intervals):
        total += function(start + index * step)
    return total * step


def main() -> None:
    square = lambda value: value**2
    exact_derivative = 6.0
    exact_integral = 8.0 / 3.0

    print("Derivada de f(x)=x^2 en x=3 (valor exacto: 6)")
    for step in (1e-1, 1e-2, 1e-3):
        approximation = central_difference(square, 3.0, step)
        error = abs(approximation - exact_derivative)
        print(f"h={step:g}: aproximación={approximation:.10f}, error={error:.3e}")

    print("\nIntegral de x^2 entre 0 y 2 (valor exacto: 8/3)")
    for intervals in (4, 20, 100):
        approximation = trapezoidal_rule(square, 0.0, 2.0, intervals)
        error = abs(approximation - exact_integral)
        print(
            f"n={intervals}: aproximación={approximation:.10f}, "
            f"error={error:.3e}"
        )


if __name__ == "__main__":
    main()

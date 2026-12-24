"""Práctica de optimización elemental y método de Newton.

Solo utiliza la biblioteca estándar de Python.
"""

from __future__ import annotations

from collections.abc import Callable
from math import isfinite


def newton_method(
    function: Callable[[float], float],
    derivative: Callable[[float], float],
    initial: float,
    iterations: int,
) -> float:
    """Calcula iteraciones de Newton para aproximar una raíz."""
    if not isinstance(iterations, int) or isinstance(iterations, bool) or iterations <= 0:
        raise ValueError("iterations debe ser un entero positivo")
    if not isfinite(initial):
        raise ValueError("initial debe ser finito")

    current = initial
    for _ in range(iterations):
        value = function(current)
        slope = derivative(current)
        if not isfinite(value) or not isfinite(slope):
            raise ValueError("la función y su derivada deben producir valores finitos")
        if slope == 0:
            raise ZeroDivisionError("la derivada se anula durante la iteración")
        current -= value / slope
        if not isfinite(current):
            raise ValueError("la iteración produjo un valor no finito")
    return current


def rectangle_area(width: float, perimeter: float) -> float:
    """Área de un rectángulo de perímetro fijo y lado width."""
    if not isfinite(perimeter) or perimeter <= 0:
        raise ValueError("el perímetro debe ser positivo y finito")
    if not isfinite(width):
        raise ValueError("el lado debe ser finito")
    half_perimeter = perimeter / 2.0
    if not 0.0 < width < half_perimeter:
        raise ValueError("el lado debe estar entre 0 y la mitad del perímetro")
    return width * (half_perimeter - width)


def optimal_square_side(perimeter: float) -> float:
    """Halla el lado que maximiza el área con perímetro fijo."""
    if not isfinite(perimeter) or perimeter <= 0:
        raise ValueError("el perímetro debe ser positivo y finito")
    half_perimeter = perimeter / 2.0
    area_derivative = lambda width: half_perimeter - 2.0 * width
    area_second_derivative = lambda _width: -2.0
    return newton_method(
        area_derivative,
        area_second_derivative,
        half_perimeter / 3.0,
        2,
    )


def main() -> None:
    root = newton_method(
        lambda value: value**2 - 2.0,
        lambda value: 2.0 * value,
        1.5,
        2,
    )
    print(f"Raíz aproximada de 2: {root:.10f}")
    print(f"Residuo absoluto: {abs(root**2 - 2.0):.3e}")

    perimeter = 20.0
    side = optimal_square_side(perimeter)
    area = rectangle_area(side, perimeter)
    print(f"Rectángulo de área máxima para P={perimeter:g} m:")
    print(f"lado={side:.6f} m, área={area:.6f} m²")


if __name__ == "__main__":
    main()

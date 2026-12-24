# Práctica 02 — Optimización y método de Newton

> Actividad complementaria original; no es una práctica oficial de FIE/UNDEF. No requiere hardware, cuentas, API ni paquetes externos.

## Objetivos

- Aplicar derivadas a un problema de optimización con restricción.
- Usar el método de Newton para aproximar una raíz.
- Comprobar el resultado mediante el residuo y la interpretación del problema.
- Reconocer límites del método iterativo y validar las condiciones de entrada.

## Requisitos

- Python 3.10 o superior.
- Biblioteca estándar de Python.
- PC convencional; no requiere GPU ni conexión a Internet una vez descargado el repositorio.

## Archivos y ejecución

- `practica.py`: implementación y ejemplos ejecutables.
- `test_practica.py`: once pruebas automáticas, incluidas validaciones de parámetros no finitos e inválidos.

Desde esta carpeta:

```bash
python practica.py
python -m unittest -v
```

En Windows se puede utilizar `py` en lugar de `python`.

## Experimento A — Aproximar una raíz

Resolver numéricamente \(x^2-2=0\) con dos iteraciones desde \(x_0=1.5\). Comparar con el valor conocido \(\sqrt{2}\) y calcular el residuo \(|x_n^2-2|\). Repetir con más iteraciones y observar la convergencia.

La iteración utilizada es

\[
x_{n+1}=x_n-\frac{x_n^2-2}{2x_n}.
\]

No elegir un punto inicial donde la derivada sea cero. Newton no garantiza convergencia para cualquier dato inicial.

## Experimento B — Rectángulo de área máxima

Para un rectángulo de perímetro fijo \(P=20\,\text{m}\), expresar el área como

\[
A(x)=x\left(\frac{P}{2}-x\right).
\]

Derivar, hallar el punto crítico y comprobar que corresponde a un máximo mediante la segunda derivada. El código encuentra el punto crítico aplicando Newton a \(A'(x)=0\). Comparar con la solución analítica: el rectángulo óptimo es un cuadrado de lado \(P/4\).

## Resultados esperados

- La aproximación de \(\sqrt{2}\) debe dejar un residuo pequeño.
- Para \(P=20\,\text{m}\), el lado óptimo es 5 m y el área máxima es 25 m².
- La comprobación numérica complementa, pero no sustituye, la justificación analítica.

## Entrega sugerida

Presentar las iteraciones, el residuo final, el desarrollo de la función objetivo y una explicación de por qué el punto crítico es un máximo.

## Estado de validación

- Código y once pruebas automáticas incluidos.
- CI #119: las once pruebas de esta práctica finalizaron correctamente.
- Ejecución local en Windows: pendiente.

[Ejecución CI #119](https://github.com/BetOarg/ingenieria-electronica/actions/runs/51493913236).

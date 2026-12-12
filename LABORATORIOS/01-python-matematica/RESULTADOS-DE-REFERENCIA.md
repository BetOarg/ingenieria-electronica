# Resultados de referencia — Laboratorio 01

Estos valores son referencias matemáticas y numéricas calculadas para revisar la práctica. No constituyen evidencia de instalación o ejecución en el equipo del estudiante.

## Actividad A — raíz numérica

Para:

`f(x) = x^3 - 2x - 5`

la raíz real es aproximadamente:

`x = 2.0945514815`

Al sustituir la aproximación en el polinomio, el residuo debe ser muy próximo a cero. El valor exacto del residuo puede variar según precisión y versión de SymPy.

## Actividad B — sistema lineal

`A = [[3, 1], [1, 2]]`

`b = [9, 8]`

Solución:

`x = [2, 3]`

El residuo `A @ x - b` debe ser numéricamente próximo a `[0, 0]`. No exigir igualdad binaria exacta por el redondeo de punto flotante.

## Cómo reproducir

Desde este directorio, con el entorno virtual activo:

```bash
python simbolico.py
python sistema.py
python -m unittest -v
```

Registrar las versiones de Python, NumPy, SciPy y SymPy junto con el sistema operativo. Una reproducción queda acreditada únicamente cuando se conservan los logs del equipo donde se ejecutó.

# Laboratorio 01 — Matemática y programación científica con Python

- Área relacionada: matemática, métodos numéricos y programación científica.
- Nivel: inicial/intermedio.
- Estado: **PENDIENTE DE REPRODUCCIÓN**.
- Costo: cero; herramientas y bibliotecas de uso público.
- Hardware: PC convencional; no requiere GPU ni instrumental.

## Objetivos

1. Resolver una expresión simbólica y evaluar su resultado numérico.
2. Resolver un sistema lineal con SciPy.
3. Comparar la solución numérica con una solución conocida.
4. Registrar versiones y resultados para poder repetir el experimento.

## Herramientas

- Python 3, distribución pública: <https://www.python.org/>
- SymPy: <https://www.sympy.org/>
- SciPy: <https://scipy.org/>
- NumPy: <https://numpy.org/>

Instalar desde los canales oficiales. Las bibliotecas son gratuitas y de código abierto. No se necesitan cuentas, claves API ni servicios alojados.

## Preparación

Crear un entorno virtual:

```bash
python -m venv .venv
```

Activarlo:

- Windows PowerShell: `.venv\\Scripts\\Activate.ps1`
- Linux: `source .venv/bin/activate`

Instalar dependencias:

```bash
python -m pip install --upgrade pip
python -m pip install sympy scipy numpy
```

Registrar el entorno:

```bash
python --version
python -m pip show sympy scipy numpy
```

## Actividad A — cálculo simbólico

Crear `simbolico.py`:

```python
import sympy as sp

x = sp.symbols("x")
f = x**3 - 2*x - 5
raices = sp.solve(sp.Eq(f, 0), x)
aproximacion = sp.nsolve(f, 2)

print("Polinomio:", f)
print("Raíces simbólicas:", raices)
print("Raíz real aproximada:", aproximacion)
print("Comprobación:", sp.N(f.subs(x, aproximacion)))
```

Ejecutar:

```bash
python simbolico.py
```

Resultado de referencia: debe encontrarse una raíz real cercana a 2.09455 y la sustitución en el polinomio debe dar un residuo numérico próximo a cero. Las raíces simbólicas pueden expresarse en forma exacta y no necesariamente como radicales simples.

## Actividad B — sistema lineal

Crear `sistema.py`:

```python
import numpy as np
from scipy.linalg import solve

A = np.array([[3.0, 1.0], [1.0, 2.0]])
b = np.array([9.0, 8.0])

x = solve(A, b)
residuo = A @ x - b

print("Solución:", x)
print("Residuo:", residuo)
print("Norma del residuo:", np.linalg.norm(residuo))
```

Ejecutar:

```bash
python sistema.py
```

Resultado esperado: solución `[2. 3.]`; residuo y norma próximos a cero, con tolerancias de redondeo de punto flotante.

## Análisis

1. ¿Qué diferencia existe entre una solución simbólica y una aproximación numérica?
2. ¿Por qué se comprueba el residuo (Ax-b)?
3. ¿Qué sucede si las filas de la matriz son linealmente dependientes?
4. ¿Cómo influye el condicionamiento de una matriz en la precisión?

## Entregables

- Los dos scripts.
- Salida completa de ambos comandos.
- Versiones de Python, SymPy, SciPy y NumPy.
- Sistema operativo, arquitectura y fecha.
- Comentario sobre diferencias entre resultado esperado y obtenido.

## Criterio de aprobación

Los scripts deben ejecutarse sin errores y producir resultados compatibles con los valores de referencia. Si no se adjuntan logs del entorno real, mantener el estado pendiente.

## Fuentes

- <https://docs.sympy.org/>
- <https://docs.scipy.org/doc/scipy/>
- <https://numpy.org/doc/stable/>
- Licencias y condiciones: consultar los repositorios oficiales de cada dependencia.

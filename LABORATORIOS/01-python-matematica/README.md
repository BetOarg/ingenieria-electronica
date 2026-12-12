# Laboratorio 01 — Matemática y programación científica con Python

- Área relacionada: matemática, métodos numéricos y programación científica.
- Nivel: inicial/intermedio.
- Estado: **PENDIENTE DE REPRODUCCIÓN EN EQUIPOS DE REFERENCIA**.
- Costo: cero; herramientas y bibliotecas de uso público.
- Hardware: PC convencional; no requiere GPU ni instrumental.

## Objetivos

1. Resolver una expresión simbólica y evaluar su resultado numérico.
2. Resolver un sistema lineal con SciPy.
3. Comparar la solución numérica con una solución conocida.
4. Ejecutar pruebas automáticas y registrar versiones para repetir el experimento.

## Herramientas

- Python 3: <https://www.python.org/>
- SymPy: <https://www.sympy.org/>
- SciPy: <https://scipy.org/>
- NumPy: <https://numpy.org/>

Las herramientas y bibliotecas son gratuitas y de acceso público. No se necesitan cuentas, claves API ni servicios alojados. Consultar la política del repositorio para verificar las condiciones de cada dependencia.

## Archivos incluidos

| Archivo | Función |
|---|---|
| `requirements.txt` | Dependencias Python |
| `simbolico.py` | Resolución de una raíz con SymPy |
| `sistema.py` | Resolución de un sistema lineal con SciPy |
| `test_laboratorio.py` | Pruebas automáticas |
| `RESULTADOS-DE-REFERENCIA.md` | Valores de referencia y criterios |

## Preparación

Crear un entorno virtual desde este directorio:

```bash
python -m venv .venv
```

Activarlo:

- Windows PowerShell: `.venv\\Scripts\\Activate.ps1`
- Linux: `source .venv/bin/activate`

Instalar dependencias:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Registrar el entorno:

```bash
python --version
python -m pip show sympy scipy numpy
```

## Ejecución

Ejecutar las dos actividades:

```bash
python simbolico.py
python sistema.py
```

Ejecutar las pruebas automáticas:

```bash
python -m unittest -v
```

La prueba automática comprueba la raíz aproximada del polinomio, el residuo de sustitución y la solución del sistema lineal.

## Resultados esperados

**Actividad A:** para (f(x)=x^3-2x-5), la raíz real es aproximadamente 2.0945514815. El residuo de sustituirla debe ser muy próximo a cero.

**Actividad B:** para:

[
A=\begin{bmatrix}3&1\\1&2\end{bmatrix},\quad
b=\begin{bmatrix}9\\8\end{bmatrix}
]

la solución es (x=[2,3]). El residuo (Ax-b) debe ser numéricamente próximo a cero.

Los valores detallados están en [Resultados de referencia](RESULTADOS-DE-REFERENCIA.md). Por redondeo de punto flotante, no exigir igualdad binaria exacta.

## Análisis

1. ¿Qué diferencia existe entre una solución simbólica y una aproximación numérica?
2. ¿Por qué se comprueba el residuo (Ax-b)?
3. ¿Qué sucede si las filas de la matriz son linealmente dependientes?
4. ¿Cómo influye el condicionamiento de una matriz en la precisión?
5. ¿Por qué una prueba numérica usa tolerancias en lugar de igualdad exacta?

## Entregables

- Los archivos de código y pruebas.
- Salida completa de los tres comandos de ejecución.
- Versiones de Python, SymPy, SciPy y NumPy.
- Sistema operativo, arquitectura, CPU, RAM y fecha.
- Comentario sobre diferencias entre resultado esperado y obtenido.

## Criterio de aprobación

- Ambos scripts se ejecutan sin errores.
- Las pruebas automáticas terminan con resultado satisfactorio.
- Los resultados son compatibles con los valores de referencia.
- Se conserva evidencia del entorno real de ejecución.

La ejecución del CI en GitHub valida el entorno Linux definido en el workflow; no acredita todavía la instalación y ejecución en Windows ni en el equipo del estudiante. Mantener el estado pendiente hasta registrar esas pruebas locales.

## Fuentes

- <https://docs.sympy.org/>
- <https://docs.scipy.org/doc/scipy/>
- <https://numpy.org/doc/stable/>

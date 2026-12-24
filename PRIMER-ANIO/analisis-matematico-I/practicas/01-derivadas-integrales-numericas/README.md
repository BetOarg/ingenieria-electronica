# Práctica 01 — Derivadas e integrales numéricas

> Actividad complementaria original. No es una práctica oficial de FIE/UNDEF. No requiere hardware, cuenta, API ni conexión a Internet una vez descargado el repositorio.

## Objetivos

- Aproximar la derivada de una función mediante diferencias centrales.
- Aproximar una integral definida mediante la regla compuesta del trapecio.
- Comparar los resultados numéricos con valores analíticos conocidos.
- Observar cómo influye el tamaño de paso.

## Requisitos

- Python 3.10 o superior.
- Biblioteca estándar de Python; no requiere instalar paquetes externos.
- PC convencional. También puede ejecutarse en un entorno Python local liviano.

## Archivos

- `practica.py`: funciones numéricas y demostración ejecutable.
- `test_practica.py`: pruebas automáticas.

## Procedimiento

Desde esta carpeta:

```bash
python practica.py
python -m unittest -v
```

En Windows puede utilizarse `py` en lugar de `python` si ese es el lanzador configurado.

## Experimento A — Derivada

Se aproxima la derivada de \(f(x)=x^2\) en \(x=3\) mediante

\[
f'(x)\approx\frac{f(x+h)-f(x-h)}{2h}.
\]

El valor exacto es 6. Repetir con \(h=10^{-1},10^{-2},10^{-3}\) y comparar el error absoluto.

## Experimento B — Integral

Se aproxima \(\int_0^2 x^2 dx\) con la regla compuesta del trapecio. El valor exacto es \(8/3\). Repetir con 4, 20 y 100 subintervalos.

## Resultados esperados

- La diferencia central se aproxima a 6 al reducir el paso, hasta que los errores de redondeo pueden limitar la mejora.
- La regla del trapecio converge hacia \(8/3\) al aumentar la cantidad de subintervalos.
- La aproximación numérica no es una demostración del valor exacto.

## Entrega sugerida

Registrar una tabla con paso o cantidad de subintervalos, valor aproximado, error absoluto y una breve interpretación. No se exige captura de pantalla; el resultado de consola y la tabla son suficientes.

## Seguridad y límites

La práctica es puramente computacional y no interactúa con hardware ni sistemas externos.

## Estado de validación

- Código y pruebas incluidos.
- Ejecución local del usuario: pendiente.
- CI del repositorio: verificado en run 104; seis jobs del workflow finalizaron correctamente.

## Resultados de referencia observados en CI

La ejecución automatizada produjo estos valores para la integral de \(x^2\) entre 0 y 2:

| Subintervalos | Aproximación | Error absoluto |
|---:|---:|---:|
| 4 | 2.7500000000 | 8.333e-2 |
| 20 | 2.6700000000 | 3.333e-3 |
| 100 | 2.6668000000 | 1.333e-4 |

La versión inicial de seis pruebas unitarias terminó con resultado `OK` en el runner Ubuntu. Se añadieron cinco pruebas de validación de parámetros (11 en total); estas nuevas pruebas todavía requieren una ejecución CI sobre el HEAD actual. La evidencia anterior no equivale a una ejecución local en Windows. [Workflow 104](https://github.com/BetOarg/ingenieria-electronica/actions/runs/51464057189).

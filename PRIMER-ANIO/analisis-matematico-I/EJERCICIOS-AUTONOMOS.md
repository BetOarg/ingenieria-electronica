# Ejercicios autónomos — Análisis Matemático I

> Banco complementario original, no oficial. Está organizado según las seis unidades del programa provisional. Primero resolver sin consultar la clave; después justificar cada resultado y verificar las hipótesis utilizadas.

## Cómo trabajar con este banco

- Resolver cada problema por escrito, mostrando el procedimiento.
- Indicar dominio, intervalos y restricciones cuando correspondan.
- En teoremas, enumerar las hipótesis antes de aplicarlos.
- En problemas de aplicación, conservar unidades y explicar el significado del resultado.
- En cálculo numérico, distinguir valor aproximado, valor de referencia y error.
- La clave final permite autocorregir resultados, pero no reemplaza el desarrollo.

## Unidad 1 — Números reales y funciones

**1.1 — Dominio.** Determinar el dominio de
\[
f(x)=\frac{\sqrt{4-x}}{x-1}.
\]

**1.2 — Función inversa.** Hallar la inversa de \(f(x)=3x-5\). Verificar ambas composiciones.

**1.3 — Composición.** Sean \(f(x)=x^2+1\) y \(g(x)=2x-3\). Calcular \(f\circ g\) y \(g\circ f\). ¿Son iguales?

**1.4 — Paridad.** Determinar si \(h(x)=\frac{x}{x^2+1}\) es par, impar o ninguna. Justificar mediante la definición.

## Unidad 2 — Límites y continuidad

**2.1 — Factorización.** Calcular
\[
\lim_{x\to2}\frac{x^2-4}{x-2}.
\]

**2.2 — Límite al infinito.** Calcular
\[
\lim_{x\to+\infty}\frac{5x^2-3}{2x^2+x}.
\]

**2.3 — Continuidad por tramos.** Hallar el valor de \(a\) para que la función
\[
f(x)=\begin{cases}
x^2,&x\leq1,\\
ax+2,&x>1
\end{cases}
\]
sea continua en \(x=1\).

**2.4 — Asíntotas.** Determinar las asíntotas vertical y horizontal de
\[
f(x)=\frac{3x+1}{x-2}.
\]

## Unidad 3 — Derivada

**3.1 — Regla del producto.** Derivar \(f(x)=(x^2+1)e^x\).

**3.2 — Logaritmos y cadena.** Determinar el dominio y derivar \(g(x)=\ln(2x+1)\).

**3.3 — Derivación implícita.** Para la curva
\[
x^2+xy+y^2=7,
\]
hallar \(dy/dx\) y evaluarla en el punto \((1,2)\).

**3.4 — Recta tangente.** Hallar la recta tangente a \(f(x)=\sqrt{x}\) en \(x=4\).

## Unidad 4 — Aplicaciones de la derivada

**4.1 — Crecimiento y extremos locales.** Estudiar los intervalos de crecimiento y decrecimiento y los extremos locales de
\[
f(x)=x^3-3x.
\]

**4.2 — Extremos absolutos.** Hallar máximo y mínimo absolutos de \(f(x)=x^2-2x\) en \([0,3]\).

**4.3 — Teorema de Rolle.** Verificar las hipótesis de Rolle para \(f(x)=x^2-5x+6\) en \([2,3]\) y hallar el valor de \(c\) garantizado.

**4.4 — Razones relacionadas.** El radio de un círculo aumenta a razón de \(0.5\,\text{cm/s}\). ¿A qué ritmo aumenta el área cuando el radio vale \(4\,\text{cm}\)?

## Unidad 5 — Integral

**5.1 — Primitiva.** Calcular
\[
\int(6x^2-4x+3)\,dx.
\]

**5.2 — Integral definida.** Calcular
\[
\int_1^2(2x+1)\,dx.
\]

**5.3 — Sustitución.** Resolver
\[
\int 3x^2\cos(x^3)\,dx.
\]

**5.4 — Integral con signo.** Calcular \(\int_{-1}^{1}(x^2-1)\,dx\). Explicar por qué el resultado no es el área geométrica positiva.

## Unidad 6 — Aplicaciones e integración numérica

**6.1 — Área entre curvas.** Calcular el área encerrada entre \(y=4\) e \(y=x^2\) en \([-2,2]\).

**6.2 — Valor medio.** Calcular el valor medio de \(f(x)=x^2\) en \([1,3]\).

**6.3 — Regla compuesta del trapecio.** Aproximar \(\int_0^2x^2\,dx\) con cuatro subintervalos iguales. Comparar con el valor exacto y calcular el error absoluto.

**6.4 — Diferencias centrales.** Para \(f(x)=x^3\), aproximar \(f'(2)\) con paso \(h=0.1\). Comparar con la derivada exacta.

---

## Clave breve de autocorrección

Consultar esta sección después de resolver. Se indican resultados, no todos los pasos intermedios.

| Ejercicio | Resultado para verificar |
|---|---|
| 1.1 | \(( -\infty,1)\cup(1,4]\) |
| 1.2 | \(f^{-1}(x)=(x+5)/3\); ambas composiciones dan \(x\). |
| 1.3 | \((f\circ g)(x)=(2x-3)^2+1\); \((g\circ f)(x)=2x^2-1\). No son iguales. |
| 1.4 | Impar: \(h(-x)=-h(x)\). |
| 2.1 | \(4\). |
| 2.2 | \(5/2\). |
| 2.3 | \(a=-1\). |
| 2.4 | Vertical: \(x=2\). Horizontal: \(y=3\). |
| 3.1 | \(f'(x)=e^x(x+1)^2\). |
| 3.2 | Dominio: \(x>-1/2\). Derivada: \(2/(2x+1)\). |
| 3.3 | \(y'=-(2x+y)/(x+2y)\); en \((1,2)\), \(-4/5\). |
| 3.4 | \(y-2=(x-4)/4\). |
| 4.1 | Crece en \(( -\infty,-1)\) y \((1,+\infty)\); decrece en \((-1,1)\). Máximo local \((-1,2)\); mínimo local \((1,-2)\). |
| 4.2 | Mínimo absoluto \(-1\) en \(x=1\); máximo absoluto \(3\) en \(x=3\). |
| 4.3 | Hipótesis satisfechas; \(c=5/2\). |
| 4.4 | \(dA/dt=4\pi\,\text{cm}^2/\text{s}\). |
| 5.1 | \(2x^3-2x^2+3x+C\). |
| 5.2 | \(4\). |
| 5.3 | \(\sin(x^3)+C\). |
| 5.4 | Integral con signo: \(-4/3\). El área geométrica es \(4/3\). |
| 6.1 | \(32/3\) unidades cuadradas. |
| 6.2 | \(13/3\). |
| 6.3 | Trapecio: \(11/4=2.75\); exacta: \(8/3\); error: \(1/12\). |
| 6.4 | Aproximación: \(12.01\); derivada exacta: \(12\); error: \(0.01\). |

## Criterio de dominio del tema

Se recomienda considerar una unidad afianzada cuando se pueden resolver sus ejercicios sin mirar la clave, explicar por qué se aplica cada procedimiento y detectar al menos un error frecuente. Un resultado correcto sin justificación no demuestra por sí solo dominio conceptual.

## Estado

- 24 ejercicios nuevos: cuatro por unidad.
- Clave breve para autocorrección incluida.
- Material provisional: pendiente de cotejo con el programa analítico oficial y revisión académica externa.

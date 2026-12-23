# Ejercicios — Análisis Matemático I

> Guía complementaria original. No representa una guía oficial ni reproduce evaluaciones de la cátedra. Los ejercicios cubren el [programa provisional](PROGRAMA-PROPUESTO.md).

## A. Funciones y álgebra

### A1. Dominio

Determinar el dominio de \(f(x)=\frac{\sqrt{9-x^2}}{x-1}\).

**Solución.** La raíz exige \(-3\le x\le3\). El denominador exige \(x\ne1\). Por tanto, el dominio es \([-3,1)\cup(1,3]\).

### A2. Composición

Sean \(f(x)=2x+1\) y \(g(x)=x^2-3\). Calcular \(f(g(x))\) y \(g(f(x))\).

**Solución.** \(f(g(x))=2(x^2-3)+1=2x^2-5\). \(g(f(x))=(2x+1)^2-3=4x^2+4x-2\). En general, la composición no es conmutativa.

## B. Límites y continuidad

### B1. Factorización

Calcular \(\lim_{x\to3}\frac{x^2-9}{x-3}\).

**Solución.** Para \(x\ne3\), se factoriza \(x^2-9=(x-3)(x+3)\). El límite es \(3+3=6\).

### B2. Racionalización

Calcular \(\lim_{x\to0}\frac{\sqrt{1+x}-1}{x}\).

**Solución.** Multiplicando por el conjugado, queda \(\frac{1}{\sqrt{1+x}+1}\). El límite es \(1/2\).

### B3. Continuidad por tramos

Hallar \(k\) para que \(f(x)=\begin{cases}x^2,&x<2\\ kx+1,&x\ge2\end{cases}\) sea continua en \(x=2\).

**Solución.** El límite por izquierda vale 4. El valor en 2 es \(2k+1\). Igualando: \(2k+1=4\), luego \(k=3/2\).

## C. Derivadas

### C1. Definición

Usar la definición para derivar \(f(x)=x^2+2x\).

**Solución.** El cociente incremental es \(\frac{(x+h)^2+2(x+h)-x^2-2x}{h}=2x+h+2\). Al tomar \(h\to0\), \(f'(x)=2x+2\).

### C2. Regla de la cadena

Derivar \(y=(3x^2-1)^5\).

**Solución.** Con \(u=3x^2-1\), \(y'=5u^4(6x)=30x(3x^2-1)^4\).

### C3. Recta tangente

Encontrar la tangente a \(f(x)=x^2-1\) en \(x=2\).

**Solución.** \(f(2)=3\) y \(f'(x)=2x\), por lo que la pendiente es 4. La recta es \(y-3=4(x-2)\), es decir, \(y=4x-5\).

## D. Aplicaciones

### D1. Extremos

Encontrar los extremos de \(f(x)=x^2-4x+1\) en \([0,5]\).

**Solución.** \(f'(x)=2x-4\), punto crítico \(x=2\). Evaluaciones: \(f(0)=1\), \(f(2)=-3\), \(f(5)=6\). Mínimo absoluto -3 en 2; máximo absoluto 6 en 5.

### D2. Optimización

Un rectángulo tiene perímetro 20 m. Expresar su área en función de un lado \(x\) y hallar el área máxima.

**Solución.** Si los lados son \(x\) e \(10-x\), \(A(x)=x(10-x)\), con \(0<x<10\). \(A'(x)=10-2x=0\) da \(x=5\). Como \(A''=-2<0\), es máximo: área 25 m².

## E. Integrales

### E1. Integral indefinida

Calcular \(\int(4x^3-6x+2)dx\).

**Solución.** \(x^4-3x^2+2x+C\).

### E2. Integral definida

Calcular \(\int_0^2(3x^2+1)dx\).

**Solución.** Una primitiva es \(x^3+x\). Evaluando: \((8+2)-(0+0)=10\).

### E3. Sustitución

Calcular \(\int 2x\cos(x^2)dx\).

**Solución.** Con \(u=x^2\), \(du=2x dx\). Resulta \(\int\cos u\,du=\sin u+C=\sin(x^2)+C\).

## F. Integración numérica

### F1. Regla del trapecio

Aproximar \(\int_0^2 x^2 dx\) con dos subintervalos.

**Solución.** El paso es 1. Los valores son 0, 1 y 4. \(T_2=1[(0+4)/2+1]=3\). El valor exacto es \(8/3\); el error absoluto es \(1/3\).

## Criterios de autocorrección

Una solución completa debe:
1. Identificar dominio e hipótesis.
2. Mostrar los pasos algebraicos esenciales.
3. Justificar la regla o teorema aplicado.
4. Incluir unidades cuando corresponda.
5. Diferenciar valor exacto y aproximación numérica.


## G. Límites al infinito y asíntotas

### G1. Límite al infinito

Calcular \(\lim_{x\to+\infty}\frac{3x^2-x+1}{x^2+4}\).

**Solución.** Dividiendo numerador y denominador por \(x^2\), el cociente tiende a \(3/1=3\).

### G2. Asíntotas

Determinar las asíntotas de \(f(x)=\frac{2x+1}{x-3}\).

**Solución.** El denominador se anula en \(x=3\) y el numerador no, por lo que hay asíntota vertical \(x=3\). Reescribiendo \(f(x)=2+\frac{7}{x-3}\), el límite al infinito es 2: asíntota horizontal \(y=2\).

## H. Derivadas adicionales

### H1. Exponencial, logaritmo y trigonometría

Derivar \(f(x)=e^{2x}+\ln x+\sin x\), indicando el dominio.

**Solución.** El dominio es \(x>0\). Aplicando linealidad y cadena: \(f'(x)=2e^{2x}+1/x+\cos x\).

### H2. Derivación implícita

Para la circunferencia \(x^2+y^2=25\), hallar \(dy/dx\) y evaluarla en \((3,4)\).

**Solución.** Derivando: \(2x+2y y'=0\). Entonces \(y'=-x/y\), y en \((3,4)\) vale \(-3/4\).

### H3. Derivada segunda

Calcular \(f''(x)\) para \(f(x)=x^3-3x^2+2x\).

**Solución.** \(f'(x)=3x^2-6x+2\) y \(f''(x)=6x-6\).

## I. Teoremas y aplicaciones

### I1. Teorema de Rolle

Verificar las hipótesis de Rolle para \(f(x)=x^2-4x+3\) en \([1,3]\) y hallar un valor de \(c\).

**Solución.** Es un polinomio, por lo que es continuo y derivable; además \(f(1)=f(3)=0\). Como \(f'(x)=2x-4\), se obtiene \(c=2\), que pertenece a \((1,3)\).

### I2. Método de Newton

Usar dos iteraciones de Newton para aproximar \(\sqrt{2}\), con \(f(x)=x^2-2\) y \(x_0=1.5\).

**Solución.** La iteración es \(x_{n+1}=(x_n+2/x_n)/2\). Así, \(x_1=1.4166667\) y \(x_2\approx1.4142157\). La aproximación se debe contrastar sustituyendo en \(x^2-2\).

### I3. Razones relacionadas

El radio de un círculo crece a razón de \(0.2\,\text{m/s}\). ¿A qué ritmo aumenta el área cuando \(r=3\,\text{m}\)?

**Solución.** Como \(A=\pi r^2\), derivando respecto del tiempo: \(dA/dt=2\pi r\,dr/dt\). Sustituyendo: \(dA/dt=2\pi(3)(0.2)=1.2\pi\,\text{m}^2/\text{s}\).

## J. Aplicaciones de la integral

### J1. Área entre curvas

Calcular el área encerrada entre \(y=2x\) e \(y=x^2\) en el intervalo \([0,2]\).

**Solución.** En ese intervalo \(2x\ge x^2\). El área es \(\int_0^2(2x-x^2)dx=[x^2-x^3/3]_0^2=4/3\).

### J2. Valor medio

Calcular el valor medio de \(f(x)=x^2\) en \([0,2]\).

**Solución.** \(f_{medio}=\frac{1}{2}\int_0^2x^2dx=\frac12\cdot\frac83=\frac43\).

### J3. Interpretación del signo

Calcular \(\int_{-1}^{1}x\,dx\) y explicar por qué el área geométrica entre la curva y el eje horizontal no es cero.

**Solución.** La integral con signo es \([x^2/2]_{-1}^{1}=0\), porque las contribuciones positiva y negativa se cancelan. El área geométrica suma ambas magnitudes: \(1/2+1/2=1\).



## K. Funciones, continuidad y análisis de curvas

### K1. Función inversa

Hallar la inversa de \(f(x)=2x-1\) y comprobar la composición.

**Solución.** De \(y=2x-1\) se despeja \(x=(y+1)/2\), por lo que \(f^{-1}(x)=(x+1)/2\). Se verifica que \(f(f^{-1}(x))=x\) y \(f^{-1}(f(x))=x\).

### K2. Teorema del valor intermedio

Mostrar que \(f(x)=x^3-x-1\) tiene al menos una raíz entre 1 y 2.

**Solución.** Es un polinomio, luego es continuo. Además, \(f(1)=-1\) y \(f(2)=5\). Como hay cambio de signo, el teorema del valor intermedio garantiza al menos una raíz en \((1,2)\).

### K3. Análisis de una curva

Para \(f(x)=x^3-3x\), hallar puntos críticos, intervalos de crecimiento y decrecimiento, extremos locales y punto de inflexión.

**Solución.** \(f'(x)=3x^2-3=3(x-1)(x+1)\). La función crece en \(( -\infty,-1)\) y \((1,+\infty)\), y decrece en \((-1,1)\). Tiene máximo local en \((-1,2)\) y mínimo local en \((1,-2)\). Como \(f''(x)=6x\) cambia de signo en cero, hay inflexión en \((0,0)\).

## Autoevaluación breve

1. ¿Qué diferencia hay entre una integral definida y una indefinida?
2. ¿Por qué \(f'(a)=0\) no garantiza por sí solo un extremo?
3. ¿Qué hipótesis requiere el teorema del valor intermedio?
4. ¿Qué información aporta el signo de la segunda derivada?
5. ¿Por qué una aproximación numérica debe acompañarse de un error o residuo?

**Respuestas orientativas:** 1) La indefinida representa una familia de primitivas; la definida es un valor de acumulación en un intervalo. 2) Puede haber un punto estacionario sin extremo, como \(f(x)=x^3\) en cero. 3) Continuidad en un intervalo cerrado. 4) La concavidad, en los intervalos donde existe. 5) Para cuantificar la discrepancia respecto de una referencia o verificar la calidad de la aproximación.

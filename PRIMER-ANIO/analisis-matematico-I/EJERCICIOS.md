# Ejercicios — Análisis Matemático I

> Guía complementaria original. No representa una guía oficial ni reproduce evaluaciones de la cátedra. Los ejercicios cubren el [programa provisional](PROGRAMA-PROPUESTO.md).

## A. Funciones y álgebra

### A1. Dominio
Determinar el dominio de \\(f(x)=\\frac{\\sqrt{9-x^2}}{x-1}\\).

**Solución.** La raíz exige \\(-3\\le x\\le3\\). El denominador exige \\(x\\ne1\\). Por tanto, el dominio es \\([-3,1)\\cup(1,3]\\).

### A2. Composición
Sean \\(f(x)=2x+1\\) y \\(g(x)=x^2-3\\). Calcular \\(f(g(x))\\) y \\(g(f(x))\\).

**Solución.** \\(f(g(x))=2(x^2-3)+1=2x^2-5\\). \\(g(f(x))=(2x+1)^2-3=4x^2+4x-2\\). En general, la composición no es conmutativa.

## B. Límites y continuidad

### B1. Factorización
Calcular \\(\\lim_{x\\to3}\\frac{x^2-9}{x-3}\\).

**Solución.** Para \\(x\\ne3\\), se factoriza \\(x^2-9=(x-3)(x+3)\\). El límite es \\(3+3=6\\).

### B2. Racionalización
Calcular \\(\\lim_{x\\to0}\\frac{\\sqrt{1+x}-1}{x}\\).

**Solución.** Multiplicando por el conjugado, queda \\(\\frac{1}{\\sqrt{1+x}+1}\\). El límite es \\(1/2\\).

### B3. Continuidad por tramos
Hallar \\(k\\) para que \\(f(x)=\\begin{cases}x^2,&x<2\\\\ kx+1,&x\\ge2\\end{cases}\\) sea continua en \\(x=2\\).

**Solución.** El límite por izquierda vale 4. El valor en 2 es \\(2k+1\\). Igualando: \\(2k+1=4\\), luego \\(k=3/2\\).

## C. Derivadas

### C1. Definición
Usar la definición para derivar \\(f(x)=x^2+2x\\).

**Solución.** El cociente incremental es \\(\\frac{(x+h)^2+2(x+h)-x^2-2x}{h}=2x+h+2\\). Al tomar \\(h\\to0\\), \\(f'(x)=2x+2\\).

### C2. Regla de la cadena
Derivar \\(y=(3x^2-1)^5\\).

**Solución.** Con \\(u=3x^2-1\\), \\(y'=5u^4(6x)=30x(3x^2-1)^4\\).

### C3. Recta tangente
Encontrar la tangente a \\(f(x)=x^2-1\\) en \\(x=2\\).

**Solución.** \\(f(2)=3\\) y \\(f'(x)=2x\\), por lo que la pendiente es 4. La recta es \\(y-3=4(x-2)\\), es decir, \\(y=4x-5\\).

## D. Aplicaciones

### D1. Extremos
Encontrar los extremos de \\(f(x)=x^2-4x+1\\) en \\([0,5]\\).

**Solución.** \\(f'(x)=2x-4\\), punto crítico \\(x=2\\). Evaluaciones: \\(f(0)=1\\), \\(f(2)=-3\\), \\(f(5)=6\\). Mínimo absoluto -3 en 2; máximo absoluto 6 en 5.

### D2. Optimización
Un rectángulo tiene perímetro 20 m. Expresar su área en función de un lado \\(x\\) y hallar el área máxima.

**Solución.** Si los lados son \\(x\\) e \\(10-x\\), \\(A(x)=x(10-x)\\), con \\(0<x<10\\). \\(A'(x)=10-2x=0\\) da \\(x=5\\). Como \\(A''=-2<0\\), es máximo: área 25 m².

## E. Integrales

### E1. Integral indefinida
Calcular \\(\\int(4x^3-6x+2)dx\\).

**Solución.** \\(x^4-3x^2+2x+C\\).

### E2. Integral definida
Calcular \\(\\int_0^2(3x^2+1)dx\\).

**Solución.** Una primitiva es \\(x^3+x\\). Evaluando: \\((8+2)-(0+0)=10\\).

### E3. Sustitución
Calcular \\(\\int 2x\\cos(x^2)dx\\).

**Solución.** Con \\(u=x^2\\), \\(du=2x dx\\). Resulta \\(\\int\\cos u\\,du=\\sin u+C=\\sin(x^2)+C\\).

## F. Integración numérica

### F1. Regla del trapecio
Aproximar \\(\\int_0^2 x^2 dx\\) con dos subintervalos.

**Solución.** El paso es 1. Los valores son 0, 1 y 4. \\(T_2=1[(0+4)/2+1]=3\\). El valor exacto es \\(8/3\\); el error absoluto es \\(1/3\\).

## Criterios de autocorrección

Una solución completa debe:
1. Identificar dominio e hipótesis.
2. Mostrar los pasos algebraicos esenciales.
3. Justificar la regla o teorema aplicado.
4. Incluir unidades cuando corresponda.
5. Diferenciar valor exacto y aproximación numérica.

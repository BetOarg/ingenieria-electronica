# Apuntes de estudio — Análisis Matemático I

> Material original complementario. **No es apunte oficial de FIE/UNDEF** y su cobertura debe cotejarse con el programa analítico cuando esté disponible. Se organiza según el [programa complementario provisional](PROGRAMA-PROPUESTO.md).

## Convenciones

- Salvo indicación contraria, las funciones son reales de variable real.
- Los ángulos se expresan en radianes al usar límites y derivadas trigonométricas.
- Toda conclusión debe respetar el dominio de la función.
- Una aproximación numérica no reemplaza una demostración analítica.

## Unidad 1 — Números reales y funciones

### 1.1 Intervalos y valor absoluto

Los números reales se representan sobre una recta ordenada. Un intervalo describe un conjunto continuo de valores. Por ejemplo, \((a,b)\) excluye sus extremos, mientras que \([a,b]\) los incluye.

El valor absoluto mide distancia al cero: \(|x|=x\) si \(x\geq0\), y \(|x|=-x\) si \(x<0\). La desigualdad \(|x-a|<r\), con \(r>0\), equivale a \(a-r<x<a+r\): expresa que la distancia entre \(x\) y \(a\) es menor que \(r\).

### 1.2 Funciones

Una función \(f:A\to B\) asigna a cada elemento de \(A\) exactamente un elemento de \(B\). El dominio es el conjunto de entradas permitidas; la imagen contiene los valores efectivamente obtenidos.

Ejemplo: \(f(x)=\sqrt{4-x^2}\). Para que la raíz sea real se exige \(4-x^2\geq0\), por lo tanto el dominio es \([-2,2]\). Como la raíz es no negativa y alcanza 2 en \(x=0\), la imagen es \([0,2]\).

### 1.3 Composición e inversa

La composición se define por \((f\circ g)(x)=f(g(x))\), siempre que \(g(x)\) pertenezca al dominio de \(f\).

Una función tiene inversa si es biyectiva en los conjuntos considerados. Para hallar una inversa, se escribe \(y=f(x)\), se despeja \(x\) en función de \(y\) y se intercambian las variables, verificando dominios e imágenes.

Ejemplo: si \(f(x)=3x-2\), entonces \(y=3x-2\), \(x=(y+2)/3\) y \(f^{-1}(x)=(x+2)/3\).

### 1.4 Familias de funciones

- Polinómicas: combinaciones finitas de potencias enteras no negativas.
- Racionales: cocientes de polinomios, con denominador distinto de cero.
- Exponenciales: \(a^x\), con \(a>0\), \(a\ne1\).
- Logarítmicas: inversas de las exponenciales.
- Trigonométricas: seno, coseno y tangente, entre otras.

Para describir una función conviene estudiar dominio, ceros, signo, simetría, cortes con ejes y comportamiento en los extremos.

## Unidad 2 — Límites y continuidad

### 2.1 Idea de límite

Decir que \(\lim_{x\to a}f(x)=L\) significa que los valores de \(f(x)\) pueden hacerse tan cercanos a \(L\) como se quiera tomando \(x\) suficientemente cercano a \(a\), sin exigir que \(x=a\).

La definición formal establece que para todo \(\varepsilon>0\) existe \(\delta>0\) tal que, si \(0<|x-a|<\delta\), entonces \(|f(x)-L|<\varepsilon\).

### 2.2 Límites laterales y propiedades

El límite bilateral existe si y solo si existen los límites laterales y ambos coinciden. Si difieren, el límite no existe.

Cuando los límites existen, se pueden sumar, restar, multiplicar y dividir (si el límite del denominador no es cero) respetando las propiedades algebraicas.

Ejemplo: para \(x\ne2\), \(\frac{x^2-4}{x-2}=x+2\). Por tanto, \(\lim_{x\to2}\frac{x^2-4}{x-2}=4\), aunque la expresión original no esté definida en \(x=2\).

### 2.3 Técnicas elementales

- Factorizar y simplificar factores no nulos en un entorno perforado.
- Multiplicar por el conjugado en expresiones con radicales.
- Dividir por la mayor potencia de \(x\) para límites al infinito.
- Comparar límites laterales en funciones definidas por partes.

No se puede cancelar un factor en el punto si se pierde de vista que la igualdad vale en el dominio común y no necesariamente en el punto excluido.

### 2.4 Continuidad

Una función es continua en \(a\) si está definida en \(a\), existe el límite cuando \(x\to a\) y ese límite es igual a \(f(a)\).

Las discontinuidades removibles pueden corregirse redefiniendo el valor en el punto. Las discontinuidades de salto presentan límites laterales distintos. Las infinitas se asocian a crecimiento no acotado cerca del punto.

Los polinomios son continuos en todo \(\mathbb R\); las funciones racionales lo son donde su denominador no se anula.

## Unidad 3 — Derivada

### 3.1 Definición

La derivada de \(f\) en \(a\), si existe, es

\[
f'(a)=\lim_{h\to0}\frac{f(a+h)-f(a)}{h}.
\]

El cociente incremental representa una tasa media de cambio. Su límite representa la tasa instantánea y la pendiente de la recta tangente.

Ejemplo: para \(f(x)=x^2\),

\[
f'(x)=\lim_{h\to0}\frac{(x+h)^2-x^2}{h}
=\lim_{h\to0}(2x+h)=2x.
\]

### 3.2 Reglas de derivación

Si \(u\) y \(v\) son derivables:

- \((u+v)'=u'+v'\).
- \((cu)'=cu'\).
- \((uv)'=u'v+uv'\).
- \((u/v)'=(u'v-uv')/v^2\), para \(v\ne0\).
- Regla de la cadena: \((f(g(x)))'=f'(g(x))g'(x)\).

Derivadas básicas: \((x^n)'=nx^{n-1}\), \((e^x)'=e^x\), \((\ln x)'=1/x\) para \(x>0\), \((\sin x)'=\cos x\), \((\cos x)'=-\sin x\).

### 3.3 Tangente y aproximación lineal

La recta tangente a \(y=f(x)\) en \(x=a\) es

\[
y=f(a)+f'(a)(x-a).
\]

Cerca de \(a\), esta recta puede aproximar a la función. La aproximación es local; no debe extrapolarse lejos del punto sin analizar el error.

## Unidad 4 — Aplicaciones de la derivada

### 4.1 Crecimiento y extremos

Si \(f'(x)>0\) en un intervalo, la función es creciente allí; si \(f'(x)<0\), es decreciente. Los puntos interiores donde \(f'(x)=0\) o no existe son candidatos a extremos, pero deben analizarse.

Un máximo o mínimo absoluto en un intervalo cerrado puede aparecer en un punto crítico o en un extremo del intervalo. Por eso se evalúan todos los candidatos.

### 4.2 Concavidad

La segunda derivada ayuda a estudiar la concavidad: si \(f''>0\), la gráfica es cóncava hacia arriba; si \(f''<0\), hacia abajo. Un punto donde cambia la concavidad es un punto de inflexión. La condición \(f''(a)=0\) por sí sola no garantiza inflexión.

### 4.3 Optimización

1. Definir la variable y el intervalo físicamente admisible.
2. Expresar la magnitud a optimizar como función de una variable.
3. Calcular puntos críticos.
4. Comparar valores críticos y extremos del dominio.
5. Verificar unidades, restricciones y sentido físico.

### 4.4 Teorema del valor medio

Si \(f\) es continua en \([a,b]\) y derivable en \((a,b)\), existe al menos un \(c\in(a,b)\) tal que

\[
f'(c)=\frac{f(b)-f(a)}{b-a}.
\]

Relaciona una tasa instantánea con la tasa media del intervalo.

## Unidad 5 — Integral

### 5.1 Antiderivadas

Una antiderivada de \(f\) es una función \(F\) tal que \(F'=f\). La integral indefinida representa la familia \(F(x)+C\).

Ejemplos: \(\int x^n dx=\frac{x^{n+1}}{n+1}+C\) para \(n\ne-1\); \(\int e^x dx=e^x+C\); \(\int\cos x\,dx=\sin x+C\).

### 5.2 Integral definida

La integral definida se construye como límite de sumas de áreas orientadas. Si la función toma valores negativos, esas regiones contribuyen negativamente.

\[
\int_a^b f(x)\,dx
=\lim_{n\to\infty}\sum_{i=1}^n f(x_i^*)\Delta x,
\]

cuando el límite existe y la partición se refina adecuadamente.

### 5.3 Teorema fundamental del cálculo

Si \(f\) es continua en \([a,b]\) y \(F'=f\), entonces

\[
\int_a^b f(x)\,dx=F(b)-F(a).
\]

Ejemplo: \(\int_0^2 3x^2 dx=[x^3]_0^2=8\).

### 5.4 Sustitución

Si una integral contiene una función compuesta y su derivada, puede convenir usar \(u=g(x)\), \(du=g'(x)dx\). En integrales definidas también deben transformarse los límites o volver a la variable original antes de evaluar.

## Unidad 6 — Aplicaciones e integración numérica

### 6.1 Área y acumulación

La integral \(\int_a^b f(x)dx\) mide área con signo. El área geométrica entre la curva y el eje horizontal requiere separar intervalos donde la función cambia de signo. Entre dos curvas, se integra función superior menos función inferior, después de identificar sus intersecciones.

### 6.2 Regla del trapecio

Para una partición uniforme con paso \(h=(b-a)/n\), la regla compuesta del trapecio es

\[
T_n=h\left[\frac{f(a)+f(b)}2+\sum_{i=1}^{n-1}f(a+ih)\right].
\]

Es una aproximación. En funciones suficientemente suaves, el error disminuye al refinar la partición; la convergencia no implica que cualquier cantidad de subintervalos sea suficiente para una tolerancia dada.

### 6.3 Verificación computacional

Un programa puede aproximar derivadas mediante diferencias finitas e integrales mediante sumas. Conviene repetir con pasos más pequeños, comparar con una solución analítica y reportar error absoluto:

\[
E_{abs}=|valor_{aproximado}-valor_{referencia}|.
\]

## Ampliaciones conceptuales por unidad

Las siguientes secciones amplían temas del programa provisional que requieren estudio específico. Se presentan agrupadas por unidad para facilitar su consulta.

### Unidad 2 — Límites y continuidad

#### 2.5 Límites infinitos y al infinito

Un límite infinito describe un crecimiento sin cota cerca de un punto. Por ejemplo, \(\lim_{x\to0^+}1/x=+\infty\). El límite al infinito estudia el comportamiento cuando la variable crece en magnitud. Para cocientes de polinomios se comparan grados y coeficientes dominantes, siempre que el análisis algebraico sea válido.

#### 2.6 Asíntotas

- Vertical: la recta \(x=a\) es asíntota vertical si al menos uno de los límites laterales de la función tiende a infinito.
- Horizontal: \(y=L\) es asíntota horizontal si \(\lim_{x\to+\infty}f(x)=L\) o \(\lim_{x\to-\infty}f(x)=L\).
- Oblicua: puede aparecer cuando existe un comportamiento lineal \(mx+b\) al infinito; se estudia mediante los límites de \(f(x)/x\) y \(f(x)-mx\).

Una función puede tener asíntotas distintas en cada extremo y también puede cruzar una asíntota horizontal u oblicua.

#### 2.7 Teorema del valor intermedio

Si una función es continua en \([a,b]\), toma todos los valores comprendidos entre \(f(a)\) y \(f(b)\). En particular, si \(f(a)\) y \(f(b)\) tienen signos opuestos, existe al menos una raíz en \((a,b)\). El teorema garantiza existencia, no unicidad ni un método exacto para encontrar la raíz.

### Unidad 3 — Derivada

#### 3.4 Derivadas trigonométricas, exponenciales y logarítmicas

Para funciones derivables y argumentos expresados en radianes:

\[
(\sin x)'=\cos x,\quad (\cos x)'=-\sin x,
\quad (\tan x)'=\sec^2 x.
\]

Además, \((e^x)'=e^x\) y \((\ln x)'=1/x\) para \(x>0\). Si el argumento es una función \(u(x)\), se aplica la regla de la cadena; por ejemplo, \((e^{u(x)})'=e^{u(x)}u'(x)\).

#### 3.5 Derivación implícita

Cuando una relación entre \(x\) e \(y\) no está despejada como \(y=f(x)\), se deriva respecto de \(x\), tratando \(y\) como función de \(x\). Por ejemplo, de \(x^2+y^2=25\) se obtiene \(2x+2y y'=0\), por lo que \(y'=-x/y\) cuando \(y\ne0\).

#### 3.6 Derivadas de orden superior

La segunda derivada es la derivada de \(f'\), y se denota \(f''\). Puede describir concavidad o aceleración cuando la variable independiente es el tiempo. Se pueden definir derivadas sucesivas mientras existan. La notación debe distinguir la derivada respecto de la variable elegida.

### Unidad 4 — Aplicaciones de la derivada

#### 4.5 Teorema de Rolle

Si \(f\) es continua en \([a,b]\), derivable en \((a,b)\) y \(f(a)=f(b)\), existe al menos un \(c\in(a,b)\) tal que \(f'(c)=0\). Es un caso particular del teorema del valor medio. No afirma que haya un único punto con derivada nula.

#### 4.6 Razones relacionadas

Cuando dos o más magnitudes dependen del tiempo, se deriva la relación que las vincula respecto del tiempo. Por ejemplo, si \(A=\pi r^2\), entonces \(dA/dt=2\pi r\,dr/dt\). Se sustituyen los valores instantáneos después de derivar y se conservan las unidades.

#### 4.7 Método de Newton

Para aproximar una raíz de \(f(x)=0\), se puede iterar

\[
x_{n+1}=x_n-\frac{f(x_n)}{f'(x_n)}.
\]

La iteración requiere una derivada no nula en los puntos utilizados. La elección inicial importa: el método puede divergir o converger a otra raíz. El resultado debe verificarse evaluando el residuo \(|f(x_n)|\), no solo observando que dos iteraciones sean cercanas.

### Unidad 6 — Aplicaciones e integración numérica

#### 6.4 Valor medio de una función

Si \(f\) es integrable en \([a,b]\), su valor medio es

\[
f_{medio}=\frac{1}{b-a}\int_a^b f(x)\,dx,\qquad a<b.
\]

Representa el nivel constante que produciría la misma acumulación en el intervalo. Si \(f\) es continua, el teorema del valor medio para integrales garantiza que existe un punto donde la función toma ese valor.

## Errores frecuentes

- Cancelar términos de una suma como si fueran factores.
- Confundir \(f(a)\) con \(\lim_{x\to a}f(x)\).
- Usar grados en límites trigonométricos que requieren radianes.
- Olvidar la regla de la cadena.
- Declarar extremo por hallar \(f'=0\) sin analizar el signo o comparar candidatos.
- Omitir la constante \(C\) en integrales indefinidas.
- Confundir área geométrica con integral con signo.
- Presentar una salida de software como demostración.

## Bibliografía de consulta

Consultar las fuentes abiertas enlazadas en [programa provisional](PROGRAMA-PROPUESTO.md). Estos apuntes son originales y no reproducen literalmente los textos enlazados.

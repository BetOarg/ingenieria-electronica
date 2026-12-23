# Apuntes de estudio — Análisis Matemático I

> Material original complementario. **No es apunte oficial de FIE/UNDEF** y su cobertura debe cotejarse con el programa analítico cuando esté disponible. Se organiza según el [programa complementario provisional](PROGRAMA-PROPUESTO.md).

## Convenciones

- Salvo indicación contraria, las funciones son reales de variable real.
- Los ángulos se expresan en radianes al usar límites y derivadas trigonométricas.
- Toda conclusión debe respetar el dominio de la función.
- Una aproximación numérica no reemplaza una demostración analítica.

## Unidad 1 — Números reales y funciones

### 1.1 Intervalos y valor absoluto

Los números reales se representan sobre una recta ordenada. Un intervalo describe un conjunto continuo de valores. Por ejemplo, \\((a,b)\\) excluye sus extremos, mientras que \\([a,b]\\) los incluye.

El valor absoluto mide distancia al cero: \\(|x|=x\\) si \\(x\\geq0\\), y \\(|x|=-x\\) si \\(x<0\\). La desigualdad \\(|x-a|<r\\), con \\(r>0\\), equivale a \\(a-r<x<a+r\\): expresa que la distancia entre \\(x\\) y \\(a\\) es menor que \\(r\\).

### 1.2 Funciones

Una función \\(f:A\\to B\\) asigna a cada elemento de \\(A\\) exactamente un elemento de \\(B\\). El dominio es el conjunto de entradas permitidas; la imagen contiene los valores efectivamente obtenidos.

Ejemplo: \\(f(x)=\\sqrt{4-x^2}\\). Para que la raíz sea real se exige \\(4-x^2\\geq0\\), por lo tanto el dominio es \\([-2,2]\\). Como la raíz es no negativa y alcanza 2 en \\(x=0\\), la imagen es \\([0,2]\\).

### 1.3 Composición e inversa

La composición se define por \\((f\\circ g)(x)=f(g(x))\\), siempre que \\(g(x)\\) pertenezca al dominio de \\(f\\).

Una función tiene inversa si es biyectiva en los conjuntos considerados. Para hallar una inversa, se escribe \\(y=f(x)\\), se despeja \\(x\\) en función de \\(y\\) y se intercambian las variables, verificando dominios e imágenes.

Ejemplo: si \\(f(x)=3x-2\\), entonces \\(y=3x-2\\), \\(x=(y+2)/3\\) y \\(f^{-1}(x)=(x+2)/3\\).

### 1.4 Familias de funciones

- Polinómicas: combinaciones finitas de potencias enteras no negativas.
- Racionales: cocientes de polinomios, con denominador distinto de cero.
- Exponenciales: \\(a^x\\), con \\(a>0\\), \\(a\\ne1\\).
- Logarítmicas: inversas de las exponenciales.
- Trigonométricas: seno, coseno y tangente, entre otras.

Para describir una función conviene estudiar dominio, ceros, signo, simetría, cortes con ejes y comportamiento en los extremos.

## Unidad 2 — Límites y continuidad

### 2.1 Idea de límite

Decir que \\(\\lim_{x\\to a}f(x)=L\\) significa que los valores de \\(f(x)\\) pueden hacerse tan cercanos a \\(L\\) como se quiera tomando \\(x\\) suficientemente cercano a \\(a\\), sin exigir que \\(x=a\\).

La definición formal establece que para todo \\(\\varepsilon>0\\) existe \\(\\delta>0\\) tal que, si \\(0<|x-a|<\\delta\\), entonces \\(|f(x)-L|<\\varepsilon\\).

### 2.2 Límites laterales y propiedades

El límite bilateral existe si y solo si existen los límites laterales y ambos coinciden. Si difieren, el límite no existe.

Cuando los límites existen, se pueden sumar, restar, multiplicar y dividir (si el límite del denominador no es cero) respetando las propiedades algebraicas.

Ejemplo: para \\(x\\ne2\\), \\(\\frac{x^2-4}{x-2}=x+2\\). Por tanto, \\(\\lim_{x\\to2}\\frac{x^2-4}{x-2}=4\\), aunque la expresión original no esté definida en \\(x=2\\).

### 2.3 Técnicas elementales

- Factorizar y simplificar factores no nulos en un entorno perforado.
- Multiplicar por el conjugado en expresiones con radicales.
- Dividir por la mayor potencia de \\(x\\) para límites al infinito.
- Comparar límites laterales en funciones definidas por partes.

No se puede cancelar un factor en el punto si se pierde de vista que la igualdad vale en el dominio común y no necesariamente en el punto excluido.

### 2.4 Continuidad

Una función es continua en \\(a\\) si está definida en \\(a\\), existe el límite cuando \\(x\\to a\\) y ese límite es igual a \\(f(a)\\).

Las discontinuidades removibles pueden corregirse redefiniendo el valor en el punto. Las discontinuidades de salto presentan límites laterales distintos. Las infinitas se asocian a crecimiento no acotado cerca del punto.

Los polinomios son continuos en todo \\(\\mathbb R\\); las funciones racionales lo son donde su denominador no se anula.

## Unidad 3 — Derivada

### 3.1 Definición

La derivada de \\(f\\) en \\(a\\), si existe, es

\\[
f'(a)=\\lim_{h\\to0}\\frac{f(a+h)-f(a)}{h}.
\\]

El cociente incremental representa una tasa media de cambio. Su límite representa la tasa instantánea y la pendiente de la recta tangente.

Ejemplo: para \\(f(x)=x^2\\),

\\[
f'(x)=\\lim_{h\\to0}\\frac{(x+h)^2-x^2}{h}
=\\lim_{h\\to0}(2x+h)=2x.
\\]

### 3.2 Reglas de derivación

Si \\(u\\) y \\(v\\) son derivables:

- \\((u+v)'=u'+v'\\).
- \\((cu)'=cu'\\).
- \\((uv)'=u'v+uv'\\).
- \\((u/v)'=(u'v-uv')/v^2\\), para \\(v\\ne0\\).
- Regla de la cadena: \\((f(g(x)))'=f'(g(x))g'(x)\\).

Derivadas básicas: \\((x^n)'=nx^{n-1}\\), \\((e^x)'=e^x\\), \\((\\ln x)'=1/x\\) para \\(x>0\\), \\((\\sin x)'=\\cos x\\), \\((\\cos x)'=-\\sin x\\).

### 3.3 Tangente y aproximación lineal

La recta tangente a \\(y=f(x)\\) en \\(x=a\\) es

\\[
y=f(a)+f'(a)(x-a).
\\]

Cerca de \\(a\\), esta recta puede aproximar a la función. La aproximación es local; no debe extrapolarse lejos del punto sin analizar el error.

## Unidad 4 — Aplicaciones de la derivada

### 4.1 Crecimiento y extremos

Si \\(f'(x)>0\\) en un intervalo, la función es creciente allí; si \\(f'(x)<0\\), es decreciente. Los puntos interiores donde \\(f'(x)=0\\) o no existe son candidatos a extremos, pero deben analizarse.

Un máximo o mínimo absoluto en un intervalo cerrado puede aparecer en un punto crítico o en un extremo del intervalo. Por eso se evalúan todos los candidatos.

### 4.2 Concavidad

La segunda derivada ayuda a estudiar la concavidad: si \\(f''>0\\), la gráfica es cóncava hacia arriba; si \\(f''<0\\), hacia abajo. Un punto donde cambia la concavidad es un punto de inflexión. La condición \\(f''(a)=0\\) por sí sola no garantiza inflexión.

### 4.3 Optimización

1. Definir la variable y el intervalo físicamente admisible.
2. Expresar la magnitud a optimizar como función de una variable.
3. Calcular puntos críticos.
4. Comparar valores críticos y extremos del dominio.
5. Verificar unidades, restricciones y sentido físico.

### 4.4 Teorema del valor medio

Si \\(f\\) es continua en \\([a,b]\\) y derivable en \\((a,b)\\), existe al menos un \\(c\\in(a,b)\\) tal que

\\[
f'(c)=\\frac{f(b)-f(a)}{b-a}.
\\]

Relaciona una tasa instantánea con la tasa media del intervalo.

## Unidad 5 — Integral

### 5.1 Antiderivadas

Una antiderivada de \\(f\\) es una función \\(F\\) tal que \\(F'=f\\). La integral indefinida representa la familia \\(F(x)+C\\).

Ejemplos: \\(\\int x^n dx=\\frac{x^{n+1}}{n+1}+C\\) para \\(n\\ne-1\\); \\(\\int e^x dx=e^x+C\\); \\(\\int\\cos x\\,dx=\\sin x+C\\).

### 5.2 Integral definida

La integral definida se construye como límite de sumas de áreas orientadas. Si la función toma valores negativos, esas regiones contribuyen negativamente.

\\[
\\int_a^b f(x)\\,dx
=\\lim_{n\\to\\infty}\\sum_{i=1}^n f(x_i^*)\\Delta x,
\\]

cuando el límite existe y la partición se refina adecuadamente.

### 5.3 Teorema fundamental del cálculo

Si \\(f\\) es continua en \\([a,b]\\) y \\(F'=f\\), entonces

\\[
\\int_a^b f(x)\\,dx=F(b)-F(a).
\\]

Ejemplo: \\(\\int_0^2 3x^2 dx=[x^3]_0^2=8\\).

### 5.4 Sustitución

Si una integral contiene una función compuesta y su derivada, puede convenir usar \\(u=g(x)\\), \\(du=g'(x)dx\\). En integrales definidas también deben transformarse los límites o volver a la variable original antes de evaluar.

## Unidad 6 — Aplicaciones e integración numérica

### 6.1 Área y acumulación

La integral \\(\\int_a^b f(x)dx\\) mide área con signo. El área geométrica entre la curva y el eje horizontal requiere separar intervalos donde la función cambia de signo. Entre dos curvas, se integra función superior menos función inferior, después de identificar sus intersecciones.

### 6.2 Regla del trapecio

Para una partición uniforme con paso \\(h=(b-a)/n\\), la regla compuesta del trapecio es

\\[
T_n=h\\left[\\frac{f(a)+f(b)}2+\\sum_{i=1}^{n-1}f(a+ih)\\right].
\\]

Es una aproximación. En funciones suficientemente suaves, el error disminuye al refinar la partición; la convergencia no implica que cualquier cantidad de subintervalos sea suficiente para una tolerancia dada.

### 6.3 Verificación computacional

Un programa puede aproximar derivadas mediante diferencias finitas e integrales mediante sumas. Conviene repetir con pasos más pequeños, comparar con una solución analítica y reportar error absoluto:

\\[
E_{abs}=|valor_{aproximado}-valor_{referencia}|.
\\]

## Errores frecuentes

- Cancelar términos de una suma como si fueran factores.
- Confundir \\(f(a)\\) con \\(\\lim_{x\\to a}f(x)\\).
- Usar grados en límites trigonométricos que requieren radianes.
- Olvidar la regla de la cadena.
- Declarar extremo por hallar \\(f'=0\\) sin analizar el signo o comparar candidatos.
- Omitir la constante \\(C\\) en integrales indefinidas.
- Confundir área geométrica con integral con signo.
- Presentar una salida de software como demostración.

## Bibliografía de consulta

Consultar las fuentes abiertas enlazadas en [programa provisional](PROGRAMA-PROPUESTO.md). Estos apuntes son originales y no reproducen literalmente los textos enlazados.

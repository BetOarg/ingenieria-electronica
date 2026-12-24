# Estado del repositorio

**Fecha de revisión:** 23 de diciembre de 2026.

## Estado estructural

- Repositorio público, rama principal `main`.
- Mapa curricular RM 448/15 enlazado a la fuente institucional.
- Índices de cinco años y dos orientaciones.
- 61 fichas iniciales de asignaturas: 48 materias del recorrido común y 13 optativas de orientación.
- Catálogo de herramientas, repositorios y fuentes institucionales.
- Plantillas de asignatura, práctica de laboratorio y proyecto.
- Políticas de contribución, seguridad, derechos de autor y licencias.
- Workflow de GitHub Actions con seis jobs: lint de Markdown y enlaces internos, estructura curricular y verificaciones automatizadas de los cuatro laboratorios.

## Qué significa una ficha inicial

Las 61 fichas son estructuras de trabajo. No equivalen a 61 materias desarrolladas. En cada una quedan pendientes, según disponibilidad documental:

- Programa analítico oficial vigente.
- Objetivos y unidades con referencia de página.
- Correlatividades y carga horaria oficiales.
- Bibliografía obligatoria y complementaria validada.
- Ejercicios, simulaciones y prácticas originales.
- Ejecución local, evidencia y revisión por pares.

## Validación automática

El último workflow comprobado es el run 116, ID `51465059383`, asociado al PR #2 y con conclusión `success` sobre el commit anterior a la ampliación reciente de pruebas. Sus seis jobs finalizaron correctamente:

1. Markdown lint and links.
2. Curriculum structure.
3. Python laboratory tests.
4. ngspice RLC simulation.
5. Verilator full adder verification.
6. Synthetic signal processing tests.

Las pruebas de laboratorio se ejecutaron en runners Ubuntu de GitHub. El alcance de cada job está detallado en [LABORATORIOS/README.md](LABORATORIOS/README.md): en particular, el job de señales valida el algoritmo Python, no GNU Radio Companion; el job digital valida Verilator, no la interfaz gráfica de Logisim Evolution.

Las dos prácticas de Análisis Matemático I se ejecutaron en ese workflow; las once pruebas originales terminaron correctamente. La suite actual se amplió a 22 pruebas (11 por práctica), pero esa ampliación todavía no tiene una ejecución CI confirmada. Posteriormente se ampliaron a 22 pruebas (11 por práctica), pero esa ampliación aún no tiene una ejecución CI confirmada. Los resultados y procedimientos están registrados en las guías de [Práctica 01](PRIMER-ANIO/analisis-matematico-I/practicas/01-derivadas-integrales-numericas/README.md) y [Práctica 02](PRIMER-ANIO/analisis-matematico-I/practicas/02-optimizacion-y-newton/README.md). La validación local en Windows y la reproducción de los componentes gráficos pendientes todavía no están acreditadas. Consultar [Actions](https://github.com/BetOarg/ingenieria-electronica/actions) para ejecuciones posteriores a este registro.

## Restricciones

- No se presenta el repositorio como afiliado ni avalado por la FIE.
- No se redistribuye material de cátedra o documentos protegidos sin autorización.
- Las asociaciones entre herramientas y materias son propuestas independientes.
- Las prácticas de Guerra Electrónica se limitan a simulación, señales sintéticas o autorizadas y mediciones académicas; no incluyen interferencia ni afectación de sistemas reales.

## Fuentes principales

- [Plan oficial de Ingeniería Electrónica — RM 448/15](https://www.fie.undef.edu.ar/wp-content/uploads/2025/10/Plan-de-estudio-Electronica.pdf)
- [Página de Ingeniería Electrónica FIE](https://www.fie.undef.edu.ar/ingenieria-electronica/)
- [Campus Virtual FIE](https://campus.fie.undef.edu.ar/)

## Materia piloto en desarrollo

El PR #2 desarrolla Análisis Matemático I como primer modelo integral: programa complementario provisional, apuntes ampliados, 28 ejercicios resueltos y dos prácticas Python estándar (22 pruebas unitarias actuales; 11 por práctica). El programa oficial analítico no está disponible; por eso el contenido sigue identificado como no oficial. El PR permanece abierto y no se ha fusionado. [PR #2](https://github.com/BetOarg/ingenieria-electronica/pull/2).

La validación CI #116 terminó con seis jobs exitosos sobre el commit anterior a la ampliación de validaciones. Las 11 pruebas originales pasaron; la nueva suite de 22 pruebas está pendiente de CI. [Evidencia CI #116](https://github.com/BetOarg/ingenieria-electronica/actions/runs/51465059383).

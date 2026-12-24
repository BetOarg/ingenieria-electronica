# Estado del repositorio

**Fecha de revisión:** 24 de diciembre de 2026.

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

El último workflow completado y comprobado sobre el código de las prácticas es el run 119, ID `51493913236`, asociado al PR #2 y con conclusión `success`. Sus seis jobs finalizaron correctamente:

1. Markdown lint and links.
2. Curriculum structure.
3. Python laboratory tests.
4. ngspice RLC simulation.
5. Verilator full adder verification.
6. Synthetic signal processing tests.

El job Python ejecutó las dos prácticas de Análisis Matemático I y sus 22 pruebas unitarias (11 por práctica). Las pruebas ampliadas de validación de parámetros están, por tanto, verificadas en CI. [Evidencia CI #119](https://github.com/BetOarg/ingenieria-electronica/actions/runs/51493913236).

El run 121 está validando la documentación y el banco de ejercicios autónomos incorporados posteriormente; su resultado queda pendiente hasta que finalice. Las pruebas se ejecutan en runners Ubuntu de GitHub, no en Windows local.

El alcance de los otros jobs está detallado en [LABORATORIOS/README.md](LABORATORIOS/README.md): el job de señales valida el algoritmo Python, no GNU Radio Companion; el job digital valida Verilator, no la interfaz gráfica de Logisim Evolution.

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

El PR #2 desarrolla Análisis Matemático I como primer modelo integral: programa complementario provisional, apuntes ampliados, 28 ejercicios resueltos, 24 ejercicios autónomos (cuatro por unidad) y dos prácticas Python estándar con 22 pruebas unitarias. El programa oficial analítico no está disponible; por eso el contenido sigue identificado como no oficial. El PR permanece abierto y no se ha fusionado. [PR #2](https://github.com/BetOarg/ingenieria-electronica/pull/2).

Pendientes: CI del banco autónomo y documentación (run #121), ejecución local en Windows, revisión académica externa y cotejo con el programa oficial cuando esté disponible.

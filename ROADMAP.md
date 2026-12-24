# Roadmap y estado del repositorio

## Base estructural publicada

- [x] Repositorio público y README navegable.
- [x] Referencia curricular institucional RM 448/15.
- [x] Índices de los cinco años.
- [x] Índices y fichas de las dos orientaciones.
- [x] Fichas iniciales para las asignaturas identificadas en el plan.
- [x] Catálogo de herramientas y repositorios técnicos.
- [x] Fuentes institucionales y pautas de derechos de autor.
- [x] Plantillas de asignatura, laboratorio y proyecto.
- [x] Políticas de contribución y seguridad.
- [x] Licencias separadas para documentación y código.
- [x] Metadatos de citación.
- [x] Workflow de calidad documental.
- [x] Política obligatoria: herramientas gratuitas y de acceso público.
- [x] Primera auditoría documental del catálogo, con dictámenes y condiciones.
- [x] Plan de validación técnica reproducible publicado.
- [x] Cuatro guías de laboratorio iniciales: Python científico, ngspice, lógica digital y GNU Radio.
- [x] Laboratorio 01 ampliado con scripts ejecutables, dependencias, resultados de referencia y pruebas automáticas.
- [x] Laboratorio 02 ampliado con netlist RLC, verificador de mediciones y job de CI con ngspice en Ubuntu.
- [x] Simulación RLC ejecutada y verificada en GitHub Actions (ngspice 45.2): 1.000084 V a 19 ms y pico de 1.163038 V; [evidencia del run](https://github.com/BetOarg/ingenieria-electronica/actions/runs/48987974540).
- [x] Laboratorio 03 ampliado con módulo Verilog, testbench de ocho combinaciones y job de CI con Verilator en Ubuntu.
- [x] Testbench Verilog compilado y ejecutado en CI con Verilator 5.032; las ocho combinaciones pasaron ([evidencia](https://github.com/BetOarg/ingenieria-electronica/actions/runs/48988192852)).
- [x] Laboratorio 04 ampliado con referencia DSP Python, CSV, pruebas automáticas y job de CI; el flowgraph de GNU Radio Companion sigue pendiente de reproducción.
- [x] Referencia DSP ejecutada en CI: amplitud 1 kHz = 0.500000 y amplitud 8 kHz = 0.000836 ([evidencia](https://github.com/BetOarg/ingenieria-electronica/actions/runs/48988455465)).
- [x] Workflow ampliado a seis jobs: lint/enlaces, estructura curricular y pruebas automatizadas de los cuatro laboratorios.
- [x] Último CI post-merge comprobado: run 101, seis jobs exitosos en el commit de merge [73f1e09](https://github.com/BetOarg/ingenieria-electronica/commit/73f1e09e696135b95b772e2ec3ee9ab37e4f828b).

## Materia piloto — Análisis Matemático I

- [x] Seleccionar una materia de primer año como piloto.
- [x] Crear programa complementario provisional, claramente separado del programa oficial.
- [x] Desarrollar y ampliar apuntes para seis unidades propuestas, incorporando límites al infinito, asíntotas, teoremas, derivación implícita, Newton y valor medio.
- [x] Crear 28 ejercicios con soluciones explicadas para las seis unidades.
- [x] Implementar dos prácticas en Python estándar: derivadas/integración numérica y optimización/Newton, sin dependencias pagas ni hardware.
- [x] Ejecutar las dos prácticas y sus 22 pruebas unitarias (11 por práctica) en GitHub Actions; CI #116 verificó la versión anterior con once pruebas, la ampliación actual está pendiente.
- [ ] Revisar matemática y pedagogía por pares.
- [ ] Obtener el programa analítico oficial y contrastar objetivos, unidades, carga horaria, correlatividades y bibliografía.
- [ ] Ampliar ejercicios autónomos y prácticas hasta cubrir el programa oficial cuando se obtenga.
- [ ] Validar la ejecución de ambas prácticas en Windows local.

## Pendiente — no se puede completar responsablemente sin fuentes o ejecución real

- [ ] Confirmar con Secretaría Académica la vigencia del plan y la oferta actual de optativas.
- [ ] Obtener programas analíticos vigentes y autorizados de todas las materias.
- [ ] Incorporar objetivos, unidades, carga horaria, correlatividades y bibliografía con referencias exactas.
- [ ] Crear apuntes originales y ejercicios por unidad para las materias restantes.
- [ ] Ampliar las simulaciones con archivos fuente, instrucciones y resultados reproducibles.
- [ ] Reproducir los laboratorios en Windows y/o en equipos locales adicionales, adjuntar logs, versiones y evidencia, y revisar los resultados.
- [ ] Completar la reproducción visual de Logisim Evolution y GNU Radio Companion, con archivos nativos y capturas.
- [ ] Ejecutar prácticas en software/hardware real y adjuntar evidencia cuando el objetivo lo requiera.
- [ ] Revisión técnica y pedagógica por pares.
- [ ] Revalidar precios, términos, licencias y dependencias antes de cada ciclo académico.
- [ ] Sustituir o retirar cualquier recurso que no cumpla la política de gratuidad y acceso público.
- [ ] Automatizar o realizar revisiones periódicas de enlaces, versiones, precios y licencias.

## Criterio de calidad por materia

Una materia no se considera académicamente completa por existir una carpeta. Debe incluir programa analítico contrastado, bibliografía trazable, apuntes originales por unidad, ejercicios con soluciones, prácticas reproducibles, evaluación formativa y revisión técnica y pedagógica. Mientras no se disponga del programa oficial, el desarrollo se identifica como provisional y no se atribuye a la cátedra.

## Criterio de cierre

La estructura documental está publicada. El contenido académico solo podrá marcarse completo cuando se resuelvan los pendientes dependientes de fuentes oficiales, revisión humana y pruebas reales. No se declararán como ejecutados trabajos que no se hayan realizado.

Evidencia CI del piloto: [run 116 — seis jobs exitosos](https://github.com/BetOarg/ingenieria-electronica/actions/runs/51465059383). Verificó las dos prácticas y sus once pruebas originales. La suite actual se amplió a 22 pruebas (11 por práctica), pero aún no tiene CI confirmado. La ejecución previa se realizó en runners Ubuntu; Windows local y revisión académica externa siguen pendientes.

Evidencia CI #116: [seis jobs exitosos, incluidas las dos prácticas de Análisis Matemático I](https://github.com/BetOarg/ingenieria-electronica/actions/runs/51465059383).

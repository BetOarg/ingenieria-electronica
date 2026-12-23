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
- [x] Cuatro guías de laboratorio iniciales: Python científico, ngspice, lógica digital y procesamiento de señales.
- [x] Laboratorio 01 ampliado con scripts ejecutables, dependencias, resultados de referencia y pruebas automáticas.
- [x] Laboratorio 02 ampliado con netlist RLC, verificador de mediciones y job de CI con ngspice en Ubuntu.
- [x] Simulación RLC ejecutada y verificada en GitHub Actions (ngspice 45.2): 1.000084 V a 19 ms y pico de 1.163038 V; [evidencia del run](https://github.com/BetOarg/ingenieria-electronica/actions/runs/48987974540).
- [x] Laboratorio 03 ampliado con módulo Verilog, testbench de ocho combinaciones y job de CI con Verilator en Ubuntu.
- [x] Testbench Verilog compilado y ejecutado en CI con Verilator 5.032; las ocho combinaciones pasaron ([evidencia](https://github.com/BetOarg/ingenieria-electronica/actions/runs/48988192852)).
- [x] Laboratorio 04 ampliado con referencia DSP Python, CSV, pruebas automáticas y job de CI; el flowgraph de GNU Radio Companion sigue pendiente de reproducción.
- [x] Referencia DSP ejecutada en CI: amplitud 1 kHz = 0.500000 y amplitud 8 kHz = 0.000836 ([evidencia](https://github.com/BetOarg/ingenieria-electronica/actions/runs/48988455465)).
- [x] Workflow ampliado a seis jobs: lint/enlaces, estructura curricular y pruebas automatizadas de los cuatro laboratorios.
- [x] Último CI comprobado: run 99, seis de seis jobs exitosos ([evidencia](https://github.com/BetOarg/ingenieria-electronica/actions/runs/48988556589)). Las pruebas se ejecutaron en runners Ubuntu; no equivalen a validación local en Windows.

## Pendiente — no se puede completar responsablemente sin fuentes o ejecución real

- [ ] Confirmar con Secretaría Académica la vigencia del plan y la oferta actual de optativas.
- [ ] Obtener programas analíticos vigentes y autorizados de todas las materias.
- [ ] Incorporar objetivos, unidades, carga horaria, correlatividades y bibliografía con referencias exactas.
- [ ] Crear apuntes originales y ejercicios por unidad.
- [ ] Ampliar las simulaciones con archivos fuente, instrucciones y resultados reproducibles.
- [ ] Reproducir los laboratorios en Windows y/o en equipos locales adicionales, adjuntar logs, versiones y evidencia, y revisar los resultados.
- [ ] Completar la reproducción visual de Logisim Evolution y GNU Radio Companion, con archivos nativos y capturas.
- [ ] Ejecutar prácticas en software/hardware real y adjuntar evidencia cuando el objetivo lo requiera.
- [ ] Revisión técnica y pedagógica por pares.
- [x] Ejecutar y revisar el primer CI; corregir hallazgos reales (run 24: ambos jobs exitosos).
- [x] CI posterior al plan técnico: run 48, ambos jobs exitosos (Markdown lint/enlaces y estructura curricular).
- [ ] Revalidar precios, términos, licencias y dependencias antes de cada ciclo académico.
- [ ] Ejecutar y documentar las pruebas definidas en [PLAN-DE-VALIDACION-TECNICA.md](PLAN-DE-VALIDACION-TECNICA.md) en Windows y equipos de referencia adicionales.
- [ ] Sustituir o retirar cualquier recurso que no cumpla la política de gratuidad y acceso público.
- [ ] Automatizar o realizar revisiones periódicas de enlaces, versiones, precios y licencias.

## Criterio de calidad por materia

Una ficha no se considera académicamente completa por existir una carpeta. Debe incluir programa analítico contrastado, bibliografía trazable, materiales originales, actividades reproducibles y revisión técnica. Las fichas actuales son scaffolds organizativos y no cursos completos.

## Criterio de cierre

La estructura documental está publicada. El contenido académico solo podrá marcarse completo cuando se resuelvan los pendientes dependientes de fuentes oficiales, revisión humana y pruebas reales. No se declararán como ejecutados trabajos que no se hayan realizado.

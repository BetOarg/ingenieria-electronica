# Laboratorios reproducibles

Esta colección contiene prácticas originales complementarias al plan RM 448/15. No son guías oficiales de cátedra ni sustituyen los programas analíticos.

## Estado de validación

Los cuatro laboratorios cuentan con verificaciones automatizadas ejecutadas correctamente en runners Linux (Ubuntu) de GitHub Actions. Esto acredita únicamente los comandos, modelos y pruebas incluidos en cada job; no equivale a validar todos los programas gráficos ni a reproducir las prácticas en un equipo personal.

- **Laboratorio 01 — Python científico:** scripts y pruebas automatizadas ejecutados en Ubuntu con Python 3.12.
- **Laboratorio 02 — ngspice:** netlist RLC simulado y mediciones verificadas en Ubuntu con ngspice 45.2.
- **Laboratorio 03 — lógica digital:** módulo Verilog compilado y testbench ejecutado con Verilator. La prueba de CI no ejecuta Logisim Evolution; su actividad visual sigue pendiente.
- **Laboratorio 04 — señales:** algoritmo DSP de referencia ejecutado y probado en Python con NumPy/SciPy. La prueba de CI no ejecuta GNU Radio ni GNU Radio Companion; el flowgraph visual sigue pendiente.

La reproducción local en Windows y en equipos personales sigue pendiente de documentar con sistema operativo, versiones, comandos, logs y resultados propios. No atribuir a una herramienta gráfica o de hardware una validación realizada por otro programa.

Todas las herramientas de la ruta recomendada deben ser gratuitas y de acceso público. Consultar la [política de herramientas](../POLITICA-DE-HERRAMIENTAS.md) y el [plan de validación técnica](../PLAN-DE-VALIDACION-TECNICA.md).

## Recorrido

1. [Matemática y programación científica con Python](01-python-matematica/README.md) — incluye scripts, dependencias y pruebas automáticas.
2. [Análisis de circuitos RLC con ngspice](02-ngspice-circuitos/README.md) — incluye netlist y verificador automatizado.
3. [Lógica combinacional y verificación digital](03-logisim-verilator-digital/README.md) — incluye módulo Verilog y testbench exhaustivo.
4. [Procesamiento de señales sintéticas con GNU Radio](04-gnuradio-senales/README.md) — incluye referencia DSP Python y pruebas; el flowgraph de GNU Radio Companion queda pendiente.

## Cómo registrar una reproducción

Para cada práctica, registrar sistema operativo y arquitectura, CPU, RAM, versiones, fecha, comandos exactos, resultado esperado y obtenido, logs y capturas pertinentes. No marcar una práctica como reproducida por haber leído el procedimiento o por compilar sin ejecutar la prueba.

## Relación curricular orientativa

Las relaciones con áreas como análisis matemático, física, circuitos, electrónica digital, programación y señales son propuestas pedagógicas generales. Deben ajustarse a los programas analíticos vigentes cuando estén disponibles.

## Seguridad

Las prácticas utilizan simulación local y datos sintéticos. No requieren conexión a redes, emisión RF ni hardware externo.

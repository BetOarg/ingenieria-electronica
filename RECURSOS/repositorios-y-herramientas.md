# Repositorios y herramientas

Catálogo inicial de software, documentación y proyectos que pueden apoyar el estudio. La incorporación está sujeta a la [política de herramientas gratuitas y de acceso público](../POLITICA-DE-HERRAMIENTAS.md). La asociación con materias es una **propuesta pedagógica independiente**, no una recomendación oficial de la FIE.

## Estado de auditoría

La evaluación detallada está en [AUDITORIA-HERRAMIENTAS.md](../AUDITORIA-HERRAMIENTAS.md). Los recursos condicionales no deben convertirse en dependencias obligatorias. Se deben preferir rutas locales y de código abierto; el costo de hardware se informa por separado.

## Matemática y computación científica

| Recurso | Aplicación académica | Licencia / observación |
|---|---|---|
| [SymPy](https://github.com/sympy/sympy) | Álgebra simbólica, cálculo y resolución simbólica | BSD-3-Clause |
| [SciPy](https://github.com/scipy/scipy) | Métodos numéricos, optimización, estadística y señales | BSD-3-Clause |
| [GNU Octave](https://github.com/gnu-octave/octave) | Cálculo numérico y simulación | GPL; alternativa libre para cálculo técnico |

## Circuitos, electrónica y PCB

| Recurso | Aplicación académica | Licencia / observación |
|---|---|---|
| [ngspice](https://github.com/ngspice/ngspice) | Simulación SPICE de circuitos analógicos y mixtos | Espejo GitHub de un proyecto cuyo desarrollo oficial se aloja en SourceForge; revisar licencia y versión en la fuente oficial |
| [KiCad](https://www.kicad.org/) | Esquemáticos, diseño PCB y documentación de fabricación | Software libre; usar sitio y documentación oficial |
| [LTspice](https://www.analog.com/en/resources/design-tools-and-calculators/ltspice-simulator.html) | Simulación de circuitos analógicos | **Condicional:** gratuito y propietario. Licencia restringe modificación y redistribución; ngspice es la alternativa libre. |
| [Falstad Circuit Simulator](https://www.falstad.com/circuit/) | Exploración interactiva de circuitos | Acceso web gratuito; revisar disponibilidad y condiciones del sitio. |
| [atopile](https://github.com/atopile/atopile) | Diseño de hardware y PCB mediante código | MIT |
| [tscircuit](https://github.com/tscircuit/tscircuit) | Diseño de circuitos/PCB con TypeScript | MIT |

## Electrónica digital, RTL y verificación

| Recurso | Aplicación académica | Licencia |
|---|---|---|
| [Logisim Evolution](https://github.com/logisim-evolution/logisim-evolution) | Lógica combinacional, secuencial y arquitectura digital | GPL-3.0 |
| [Verilator](https://github.com/verilator/verilator) | Simulación y lint de Verilog/SystemVerilog | LGPL-3.0 o Perl Artistic 2.0; respetar la licencia aplicable. |
| [cocotb](https://github.com/cocotb/cocotb) | Verificación de diseños HDL mediante Python | BSD-3-Clause |
| [Yosys](https://github.com/YosysHQ/yosys) | Síntesis lógica RTL para FPGA/ASIC | ISC |

## Sistemas embebidos

| Recurso | Aplicación académica | Licencia |
|---|---|---|
| [FreeRTOS Kernel](https://github.com/FreeRTOS/FreeRTOS-Kernel) | Tareas, planificación, colas y sincronización | MIT |
| [Zephyr](https://github.com/zephyrproject-rtos/zephyr) | Sistemas operativos para dispositivos embebidos | Apache-2.0 |
| [pyOCD](https://github.com/pyocd/pyOCD) | Depuración y programación de microcontroladores ARM Cortex-M | Apache-2.0 |

## Señales, comunicaciones y radiofrecuencia

| Recurso | Aplicación académica | Licencia |
|---|---|---|
| [GNU Radio](https://github.com/gnuradio/gnuradio) | Procesamiento digital de señales y experimentación SDR | GPL-3.0 |
| [scikit-rf](https://github.com/scikit-rf/scikit-rf) | Análisis de redes RF y microondas en Python | BSD-3-Clause |
| [openEMS](https://github.com/thliebig/openEMS) | Simulación electromagnética 3D | GPL-3.0 |
| [pyadi-iio](https://github.com/analogdevicesinc/pyadi-iio) | Interfaz Python con hardware compatible de Analog Devices | BSD; biblioteca gratuita. Hardware compatible puede tener costo: ofrecer datos/señales sintéticas. |

## Recursos generales

- [awesome-electronics](https://github.com/kitspace/awesome-electronics): colección curada de recursos de electrónica (CC0-1.0).
- [Awesome Embedded](https://github.com/nhivp/Awesome-Embedded): recopilación de recursos de sistemas embebidos (Unlicense).
- [Embedded Engineering Roadmap](https://github.com/m3y54m/Embedded-Engineering-Roadmap): ruta de aprendizaje para ingeniería embebida (CC BY-SA 4.0).
- [Python](https://www.python.org/): lenguaje y entorno local gratuito; revisar las licencias de cada paquete instalado.
- [Wokwi](https://wokwi.com/): simulador web. **Condicional:** nivel gratuito con restricciones; Community se orienta a proyectos open source y públicos. Varias funciones y usos requieren planes pagos; no usar como requisito obligatorio.

## Recursos en evaluación

- [ROS 2](https://github.com/ros2/ros2): código público; **pendiente de evaluación** de distribución, paquetes, simuladores, requisitos y licencias de dependencias antes de recomendarlo en Control y Guiado.

## Mapeo pedagógico sugerido

| Etapa / área | Recursos para explorar |
|---|---|
| 1.º año — matemática, física y programación | Python, SymPy, SciPy, GNU Octave |
| 2.º año — fundamentos de electrónica y programación | ngspice, Falstad, SymPy, SciPy, Octave |
| 3.º año — circuitos, electrónica, digital y control | ngspice, KiCad, Logisim Evolution, SciPy, Octave |
| 3.º–4.º — comunicaciones y señales | GNU Radio, SciPy |
| 4.º año — mediciones, electrónica y electromagnetismo | KiCad, ngspice, scikit-rf, openEMS, Verilator, cocotb, Yosys |
| 5.º año — integración y sistemas embebidos | KiCad, FreeRTOS, Zephyr, pyOCD, atopile, tscircuit |
| Control y Guiado | SciPy, Octave, FreeRTOS, Zephyr; evaluar ROS 2 cuando se verifique su pertinencia curricular |
| Guerra Electrónica | GNU Radio, scikit-rf, openEMS y herramientas de medición, en prácticas académicas autorizadas |

## Criterios para mantener el catálogo

Antes de recomendar una herramienta en una guía específica, aplicar la [política de herramientas gratuitas y de acceso público](../POLITICA-DE-HERRAMIENTAS.md) y comprobar:

- Actividad reciente y estado de mantenimiento.
- Licencia del código, documentación, modelos y recursos descargables.
- Compatibilidad con Windows, Linux y hardware disponible.
- Requisitos de instalación y alternativas de bajo costo.
- Documentación oficial, ejemplos reproducibles y limitaciones conocidas.
- Que no se requiera pago, suscripción, prueba temporal ni créditos pagos para la función recomendada.
- Que el acceso sea público y que se informen las cuentas, cuotas y funciones premium.
- Que exista una alternativa gratuita cuando un servicio limite la función necesaria.
- Que el uso propuesto sea seguro, legal y adecuado al nivel de la materia.

**Nota:** la licencia puede variar entre repositorios, componentes, dependencias y versiones. Verificar el archivo LICENSE del proyecto antes de redistribuir o incorporar código.
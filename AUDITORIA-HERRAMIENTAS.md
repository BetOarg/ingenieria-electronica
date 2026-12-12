# Auditoría de gratuidad, acceso público y licencias

**Fecha de revisión:** 12 de diciembre de 2026  
**Alcance:** recursos nombrados en el catálogo de herramientas y en sus rutas pedagógicas.  
**Criterio:** costo cero para la función recomendada y acceso público. Se distingue software libre de software propietario gratuito.  
**Limitación:** esta es una revisión documental de fuentes públicas, no una prueba de instalación ni una auditoría legal exhaustiva de todas las dependencias, modelos, componentes y servicios de terceros.

## Resultado ejecutivo

- **Apto como base gratuita y pública:** SymPy, SciPy, GNU Octave, ngspice, KiCad, Falstad Circuit Simulator, atopile (CLI/código abierto), tscircuit (biblioteca/código abierto), Logisim Evolution, Verilator, cocotb, Yosys, FreeRTOS Kernel, Zephyr, pyOCD, GNU Radio, scikit-rf y openEMS.
- **Apto con condiciones explícitas:** LTspice, pyadi-iio, Wokwi y los catálogos/roadmaps comunitarios.
- **Pendiente de evaluación antes de recomendar:** ROS 2 (aparece solo como idea futura en el mapeo; no está incorporado como recurso validado).
- **No se detectó una herramienta de pago obligatoria en la ruta base del catálogo**, pero algunos recursos tienen funciones premium, licencias propietarias, requisitos de hardware o dependencias externas que deben explicarse.

## Matriz de revisión

| Recurso | Costo y acceso para el uso académico propuesto | Licencia / naturaleza | Dictamen y condiciones |
|---|---|---|---|
| [SymPy](https://github.com/sympy/sympy) | Gratuito; código y documentación públicos; uso local | BSD-3-Clause | **APTO.** No requiere servicio pago. |
| [SciPy](https://github.com/scipy/scipy) | Gratuito; código y documentación públicos; uso local | BSD-3-Clause | **APTO.** Instalable localmente. |
| [GNU Octave](https://www.gnu.org/software/octave/) | Gratuito; descarga y documentación públicas; uso local | GPL | **APTO.** Software libre. |
| [ngspice](https://ngspice.sourceforge.io/) | Gratuito; fuentes públicas; uso local | BSD (verificar avisos por archivo y distribución) | **APTO.** Usar la fuente oficial; el enlace de GitHub no debe tratarse como fuente primaria única. |
| [KiCad](https://www.kicad.org/) | Gratuito; instalador y documentación públicos; uso local | Mayoritariamente GPL-3.0 o posterior; componentes con licencias propias | **APTO.** Revisar por separado librerías, modelos y recursos de terceros. |
| [LTspice](https://www.analog.com/en/resources/design-tools-and-calculators/ltspice-simulator.html) | Descarga gratuita y simulación general sin pago | Propietario; licencia de Analog Devices | **CONDICIONAL.** No es software libre. La licencia limita modificación, redistribución y ciertos usos. No redistribuir instaladores. Mantener ngspice como alternativa libre. |
| [Falstad Circuit Simulator](https://www.falstad.com/circuit/) | Uso web gratuito; código público; también puede consultarse el código fuente | GPL (con componentes de terceros sujetos a sus avisos) | **APTO.** No depender exclusivamente del sitio: conservar alternativa local cuando sea posible. |
| [atopile](https://github.com/atopile/atopile) | CLI y código públicos; uso local | MIT | **APTO CON ALCANCE.** La herramienta local es la recomendada. No hacer obligatorios servicios externos, cuentas o funciones comerciales del ecosistema. |
| [tscircuit](https://github.com/tscircuit/tscircuit) | Biblioteca/código públicos; uso local posible | MIT | **APTO CON ALCANCE.** Recomendar la biblioteca y el flujo local. Verificar condiciones de cualquier servicio alojado separado. |
| [Logisim Evolution](https://github.com/logisim-evolution/logisim-evolution) | Gratuito; descarga y código públicos; uso local | GPL-3.0 | **APTO.** |
| [Verilator](https://github.com/verilator/verilator) | Gratuito; código y documentación públicos; uso local | LGPL-3.0 o Perl Artistic 2.0 | **APTO.** La licencia exacta aplicable debe respetarse al redistribuir. |
| [cocotb](https://github.com/cocotb/cocotb) | Gratuito; código y documentación públicos | BSD | **APTO.** Para ejecutar pruebas, elegir simuladores gratuitos como Verilator o Icarus Verilog; no exigir Questa, VCS, Xcelium u otros simuladores comerciales. |
| [Yosys](https://github.com/YosysHQ/yosys) | Gratuito; código público; uso local | ISC (verificar licencia de plugins y dependencias) | **APTO.** |
| [FreeRTOS Kernel](https://github.com/FreeRTOS/FreeRTOS-Kernel) | Gratuito; código y documentación públicos | MIT | **APTO.** Distinguir el kernel gratuito de ofertas comerciales de soporte, certificación o productos derivados. |
| [Zephyr](https://github.com/zephyrproject-rtos/zephyr) | Gratuito; código y documentación públicos | Apache-2.0, con componentes bajo avisos propios | **APTO.** Verificar módulos, toolchains y SDK de cada placa. |
| [pyOCD](https://github.com/pyocd/pyOCD) | Gratuito; código público; uso local | Apache-2.0 | **APTO.** La sonda de depuración y la placa física pueden tener costo; ofrecer simulación o ejercicios sin hardware cuando sea posible. |
| [GNU Radio](https://github.com/gnuradio/gnuradio) | Gratuito; código y documentación públicos; uso local | GPL-3.0 | **APTO.** El hardware SDR es opcional y puede tener costo; no exigirlo para las prácticas iniciales. |
| [scikit-rf](https://github.com/scikit-rf/scikit-rf) | Gratuito; código y documentación públicos; uso local | BSD-3-Clause | **APTO.** Puede utilizar datos de ejemplo y archivos Touchstone sin instrumental físico. |
| [openEMS](https://github.com/thliebig/openEMS) | Gratuito; código público; uso local | GPL-3.0 | **APTO.** Considerar requisitos de cómputo; no imponer servicios de cómputo pagos. |
| [pyadi-iio](https://github.com/analogdevicesinc/pyadi-iio) | Biblioteca pública y gratuita; uso local | BSD (consultar avisos vigentes del repositorio) | **CONDICIONAL.** La biblioteca no cuesta; el hardware compatible puede ser costoso. Las prácticas deben tener opción con datos o señales sintéticas. |
| [Wokwi](https://wokwi.com/) | Nivel gratuito disponible, con diferencias frente a planes pagos | Servicio propietario; términos de uso propios | **CONDICIONAL.** El plan Community gratuito se orienta a proyectos open source y proyectos públicos; funciones privadas, librerías personalizadas, gateways y otras capacidades requieren planes pagos. No usar como requisito general de cursada ni para material privado. Confirmar que el uso concreto está permitido por los términos. |
| [awesome-electronics](https://github.com/kitspace/awesome-electronics) | Repositorio público y gratuito | CC0-1.0 | **APTO COMO ÍNDICE.** Cada enlace que recomienda debe auditarse individualmente; CC0 del índice no licencia los recursos enlazados. |
| [Awesome Embedded](https://github.com/nhivp/Awesome-Embedded) | Repositorio público y gratuito | Unlicense | **APTO COMO ÍNDICE.** Cada recurso enlazado conserva su propia licencia y precio. |
| [Embedded Engineering Roadmap](https://github.com/m3y54m/Embedded-Engineering-Roadmap) | Repositorio público y gratuito | CC BY-SA 4.0 | **APTO COMO MATERIAL DE REFERENCIA.** Atribuir, enlazar licencia e indicar cambios; cada recurso enlazado debe auditarse aparte. |
| [Python](https://www.python.org/) | Gratuito; descarga y documentación públicas; uso local | PSF License | **APTO.** Preferir instalación local y paquetes de repositorios públicos. Revisar licencias de cada paquete instalado. |
| [ROS 2](https://github.com/ros2/ros2) | Código público y distribuciones disponibles sin pago; uso local | Apache-2.0 y licencias de dependencias | **PENDIENTE DE INCORPORACIÓN.** No forma parte del catálogo aprobado todavía. Auditar distribución, paquetes, simuladores y requisitos antes de recomendarlo en Control y Guiado. |

## Reglas de aplicación

1. El núcleo de las prácticas debe poder completarse sin suscripción, pago, crédito de API ni prueba temporal.
2. Las cuentas gratuitas deben declararse; se prefieren instalaciones locales que no exijan registro.
3. Los simuladores comerciales gratuitos, como LTspice, se identifican como propietarios y no reemplazan las alternativas libres.
4. Wokwi no será una dependencia obligatoria: sus funciones gratuitas, visibilidad pública y términos de uso condicionan el uso.
5. El costo del hardware se informa separado del costo del software. Toda práctica que necesite placa, sonda, SDR, VNA, antena o instrumental debe incluir alternativa gratuita con simulación o datos sintéticos cuando sea pedagógicamente válida.
6. En cocotb, la ruta documentada debe usar un simulador libre; no depender de licencias comerciales.
7. En recursos tipo «awesome» o roadmap, la licencia del listado no se extiende a los enlaces externos.
8. No se redistribuyen instaladores, bibliotecas, modelos, datasets o documentación de terceros sin autorización.

## Fuentes verificadas

- SymPy: <https://github.com/sympy/sympy>
- SciPy: <https://github.com/scipy/scipy.org/blob/main/LICENSE>
- KiCad: <https://www.kicad.org/about/licenses/>
- LTspice: <https://www.analog.com/en/resources/design-tools-and-calculators/ltspice-simulator.html>
- Acuerdo de licencia LTspice: <https://ltspice.analog.com/software/License.pdf>
- Falstad: <https://www.falstad.com/circuit/about.html>
- atopile: <https://github.com/atopile/atopile>
- Verilator: <https://github.com/verilator/verilator>
- cocotb: <https://www.cocotb.org/>
- FreeRTOS: <https://freertos.org/Documentation/02-Kernel/01-About-the-FreeRTOS-kernel/04-Licensing>
- Zephyr: <https://github.com/zephyrproject-rtos/zephyr>
- pyOCD: <https://github.com/pyocd/pyOCD>
- scikit-rf: <https://scikit-rf.org/about>
- Wokwi precios: <https://wokwi.com/pricing>
- Wokwi términos: <https://wokwi.com/legal/terms>
- awesome-electronics: <https://github.com/kitspace/awesome-electronics>
- Awesome Embedded: <https://github.com/nhivp/Awesome-Embedded>
- Embedded Engineering Roadmap: <https://github.com/m3y54m/Embedded-Engineering-Roadmap>

**Fecha de consulta de las fuentes web:** 12/12/2026. Los precios, términos y licencias pueden cambiar; verificar antes de cada curso o práctica.

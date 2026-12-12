# Plan de validación técnica de herramientas

## 1. Objetivo

Establecer un procedimiento reproducible para comprobar que las herramientas del catálogo pueden instalarse y utilizarse sin costo para las actividades académicas recomendadas, con acceso público y sin depender de funciones pagas.

Este documento define pruebas pendientes y criterios de aceptación. **No afirma que las instalaciones o pruebas ya se hayan ejecutado.**

## 2. Alcance y reglas

- Validar únicamente versiones, paquetes y funciones necesarias para las prácticas documentadas.
- Priorizar software libre, instalación local y documentación oficial.
- No exigir cuentas, suscripciones, créditos de API ni pruebas temporales.
- Informar por separado los costos de placas, sondas, SDR, VNA, sensores e instrumental.
- Cuando el hardware no sea indispensable para el objetivo de aprendizaje, proporcionar una alternativa con simulación o datos sintéticos.
- Registrar las licencias de la herramienta, sus dependencias, modelos, ejemplos y datasets.
- No utilizar señales, equipos o redes de terceros sin autorización. En Guerra Electrónica, limitar las pruebas a señales sintéticas, entornos controlados y mediciones autorizadas.

## 3. Entornos de referencia

La validación debe cubrir, cuando sea técnicamente posible:

| Entorno | Qué comprobar |
|---|---|
| Windows 10/11 de 64 bits | Instalación, dependencias, ejecución y exportación de archivos. |
| Ubuntu LTS de 64 bits | Instalación desde fuentes oficiales, ejecución y reproducibilidad. |
| Equipo de recursos limitados | Memoria, almacenamiento, tiempo de ejecución y posibilidad de reducir tamaño de los ejemplos. |
| Navegador actualizado | Solo para herramientas web; comprobar acceso público, límites y restricciones del nivel gratuito. |

Registrar versión exacta del sistema operativo, arquitectura, CPU, RAM, GPU si corresponde y espacio libre. No inferir compatibilidad por el solo hecho de que exista un instalador.

## 4. Protocolo por herramienta

Para cada herramienta:

1. Identificar sitio oficial, repositorio, versión estable y fecha de consulta.
2. Revisar licencia principal y avisos de dependencias.
3. Confirmar que la función académica necesaria está disponible sin pago.
4. Instalar siguiendo exclusivamente instrucciones oficiales.
5. Ejecutar un ejemplo mínimo documentado.
6. Repetir el ejemplo desde un entorno limpio o siguiendo instrucciones reproducibles.
7. Guardar comandos, versiones, entradas, salidas y errores.
8. Registrar limitaciones, requisitos de hardware y alternativa gratuita.
9. Revisar enlaces y condiciones de uso.
10. Emitir un dictamen: APROBADO, APROBADO CON CONDICIONES, FALLIDO o PENDIENTE.

## 5. Pruebas mínimas por familia

| Familia | Herramientas iniciales | Prueba mínima verificable |
|---|---|---|
| Matemática y cálculo | Python, SymPy, SciPy, GNU Octave | Resolver un problema numérico y simbólico; guardar script y salida. |
| Circuitos | ngspice, Falstad, KiCad; LTspice opcional | Simular un circuito RLC, contrastar resultados y guardar archivos fuente. |
| Diseño PCB | KiCad, atopile, tscircuit | Abrir o generar un diseño de ejemplo y exportar los archivos documentados. |
| Electrónica digital | Logisim Evolution, Verilator, cocotb, Yosys | Simular un circuito lógico y ejecutar una prueba automatizada con herramientas libres. |
| Sistemas embebidos | FreeRTOS, Zephyr, pyOCD | Compilar un ejemplo o ejecutar una simulación/entorno de prueba; identificar qué requiere placa física. |
| Señales y RF | GNU Radio, scikit-rf, openEMS | Procesar una señal sintética o dataset público y guardar parámetros y resultados. |
| Interfaz con hardware | pyadi-iio | Probar primero con datos sintéticos; separar la validación del software de la disponibilidad de hardware. |
| Simulación web | Wokwi | Verificar límites reales del nivel gratuito, visibilidad del proyecto y compatibilidad con los términos; nunca hacerlo obligatorio. |

La tabla es una guía de pruebas, no una declaración de compatibilidad ya comprobada.

## 6. Evidencias que deben conservarse

Cada prueba aprobada debe incluir:

- Nombre de herramienta y versión exacta.
- Sistema operativo y arquitectura.
- Fecha de ejecución.
- Enlace a documentación oficial y licencia.
- Método de instalación y comandos utilizados.
- Archivos fuente de la práctica.
- Datos de entrada y salida esperada/obtenida.
- Captura o log cuando aporte evidencia.
- Dependencias y sus versiones.
- Limitaciones y alternativa sin costo.
- Persona que ejecutó y revisó la prueba.

No incluir claves, tokens, datos personales ni información sensible en logs o capturas.

## 7. Criterios de aceptación

Una herramienta se considera validada para una práctica solo si:

- La instalación y la función requerida no implican pago.
- La fuente de descarga y la licencia están identificadas.
- La prueba mínima se ejecutó y produjo el resultado esperado.
- El procedimiento puede repetirse con la evidencia publicada.
- Los requisitos de hardware y sistema operativo están declarados.
- Las dependencias críticas también cumplen la política de gratuidad y acceso público.
- Existe una alternativa adecuada cuando la herramienta tiene restricciones.
- El contenido respeta seguridad, legalidad y derechos de autor.

Si falta evidencia, el estado debe permanecer PENDIENTE. Si la función necesaria requiere pago, debe retirarse de la ruta obligatoria o reemplazarse.

## 8. Plantilla de registro de prueba

Copiar este bloque por cada herramienta o versión:

| Campo | Registro |
|---|---|
| Herramienta / versión | Pendiente |
| URL oficial | Pendiente |
| Licencia y dependencias | Pendiente |
| Sistema operativo / arquitectura | Pendiente |
| Hardware | Pendiente |
| Fecha y responsable | Pendiente |
| Instalación | Pendiente |
| Prueba ejecutada | Pendiente |
| Resultado esperado | Pendiente |
| Resultado obtenido | Pendiente |
| Evidencia reproducible | Pendiente |
| Restricciones de costo/acceso | Pendiente |
| Alternativa gratuita | Pendiente |
| Dictamen | PENDIENTE |

## 9. Orden recomendado de validación

1. Python, SymPy, SciPy y GNU Octave.
2. ngspice, Falstad y KiCad.
3. Logisim Evolution, Verilator, cocotb y Yosys.
4. GNU Radio y scikit-rf.
5. FreeRTOS, Zephyr y pyOCD.
6. atopile, tscircuit y openEMS.
7. pyadi-iio y Wokwi, con sus condiciones particulares.
8. ROS 2 solo después de una auditoría específica de distribución, paquetes, simuladores y dependencias.

## 10. Estado

**Estado inicial: PENDIENTE.** Este plan está publicado para organizar la validación. Ninguna herramienta debe marcarse como técnicamente probada hasta incorporar evidencias de ejecución reales.

# Laboratorio 04 — Procesamiento de señales sintéticas con GNU Radio

- Área relacionada: señales y sistemas, procesamiento digital y comunicaciones.
- Nivel: inicial/intermedio.
- Estado: **REFERENCIA DSP AUTOMATIZADA; GNU RADIO COMPANION PENDIENTE DE REPRODUCCIÓN**.
- Costo: cero; herramientas y bibliotecas de acceso público.
- Hardware: no requiere SDR, antena ni transmisor.

## Objetivos

1. Generar una señal sinusoidal sintética.
2. Analizar dos componentes frecuenciales.
3. Aplicar un filtro pasabajos y medir la atenuación.
4. Comparar una referencia numérica Python con el flujo visual equivalente en GNU Radio Companion.
5. Registrar resultados y versiones.

## Archivos incluidos

| Archivo | Función |
|---|---|
| `requirements.txt` | NumPy y SciPy |
| `signal_processing.py` | Generación, filtrado, medición y exportación CSV |
| `test_signal_processing.py` | Pruebas automáticas de banda pasante y atenuada |
| `RESULTADOS-DE-REFERENCIA.md` | Parámetros y límites de aceptación |

## Señal de entrada

- Frecuencia de muestreo: (F_s=48\,kHz).
- Duración: 0.1 s.
- Componente útil: 1 kHz.
- Componente a atenuar: 8 kHz.
- Amplitud de cada seno: 0.5.
- Filtro de referencia: Butterworth pasabajos de orden 6, corte 3 kHz.

[
x(t)=0.5\sin(2\pi\,1000t)+0.5\sin(2\pi\,8000t)
]

Ambas componentes se generan localmente por software. No se utiliza antena ni hardware RF.

## Parte A — referencia numérica ejecutable

Instalar dependencias:

```bash
python -m pip install -r requirements.txt
```

Ejecutar:

```bash
python signal_processing.py
python -m unittest -v
```

El programa genera `signal-results.csv`, estima las amplitudes de 1 kHz y 8 kHz y comprueba automáticamente los límites. El workflow de CI ejecuta este mismo script y sus pruebas.

## Parte B — construcción visual en GNU Radio Companion

Instalar GNU Radio desde sus fuentes oficiales:

- <https://www.gnuradio.org/>
- <https://github.com/gnuradio/gnuradio>
- <https://wiki.gnuradio.org/>

Crear un flowgraph con estos bloques (los nombres pueden variar según versión):

1. Dos fuentes Signal Source configuradas como seno, a 1 kHz y 8 kHz.
2. Ajustar la amplitud de cada fuente a 0.5.
3. Un bloque Add para sumar las señales.
4. Una rama de visualización temporal (Time Sink).
5. Una rama de visualización espectral (Frequency Sink).
6. Un bloque Low Pass Filter con sample rate 48 kHz y cutoff 3 kHz.
7. Una visualización de la salida filtrada.

Configurar fuentes y filtro con el mismo tipo de dato y tasa de muestreo. Guardar el flowgraph y las capturas de entrada y salida.

**Importante:** el job automatizado comprueba la referencia numérica en Python, no ejecuta GNU Radio Companion. La parte visual sigue pendiente hasta adjuntar el archivo del flowgraph y evidencia de ejecución.

## Resultados esperados

- Antes del filtro, el espectro presenta componentes en torno a 1 kHz y 8 kHz.
- Después del filtro, la componente de 1 kHz debe conservarse con amplitud estimada entre 0.48 y 0.52.
- La componente de 8 kHz debe quedar con amplitud estimada inferior a 0.01.
- Se generan datos CSV para inspección y análisis.

## Análisis

1. ¿Qué determina la frecuencia de Nyquist?
2. ¿Por qué la componente de 8 kHz no debe confundirse con aliasing en este experimento?
3. ¿Qué compromiso existe entre orden del filtro y costo computacional?
4. ¿Qué efecto tiene la banda de transición?
5. ¿Por qué la práctica no necesita un SDR?

## Entregables

- CSV de entrada y salida filtrada.
- Salida del script y de las pruebas automáticas.
- Flowgraph de GNU Radio Companion.
- Capturas de espectro antes y después.
- Versiones, sistema operativo y parámetros completos.

## Seguridad y uso responsable

Esta práctica usa exclusivamente señales generadas por software dentro del equipo. No se utilizan antenas ni transmisores. No conectar transmisores ni emitir señales. Las actividades RF posteriores deben utilizar equipos y entornos autorizados y cumplir la normativa aplicable.

## Fuentes

- <https://www.gnuradio.org/>
- <https://wiki.gnuradio.org/>
- <https://github.com/gnuradio/gnuradio>
- <https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.butter.html>

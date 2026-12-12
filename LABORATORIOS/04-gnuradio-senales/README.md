# Laboratorio 04 — Procesamiento de señales sintéticas con GNU Radio

- Área relacionada: señales y sistemas, procesamiento digital y comunicaciones.
- Nivel: inicial/intermedio.
- Estado: **PENDIENTE DE REPRODUCCIÓN**.
- Costo: cero; GNU Radio es software libre.
- Hardware: no requiere SDR, antena ni transmisor.

## Objetivos

1. Generar una señal sinusoidal sintética.
2. Visualizarla en el dominio temporal y frecuencial.
3. Aplicar un filtro pasabajos.
4. Comparar entrada y salida sin emitir ni recibir señales RF.

## Herramienta

GNU Radio y GNU Radio Companion:

- Sitio: <https://www.gnuradio.org/>
- Código fuente: <https://github.com/gnuradio/gnuradio>
- Documentación: <https://wiki.gnuradio.org/>

Instalar mediante el método oficial recomendado para el sistema operativo. Registrar versión de GNU Radio, Python y dependencias. No se requiere cuenta ni API.

## Parámetros de la señal

- Frecuencia de muestreo: (F_s=48\,kHz).
- Duración: 0.1 s.
- Componente útil: 1 kHz.
- Componente interferente sintética: 8 kHz.
- Amplitud de cada seno: 0.5.
- Corte del filtro: 3 kHz (definir transición apropiada).

Señal de entrada:

[
x(t)=0.5\sin(2\pi\,1000t)+0.5\sin(2\pi\,8000t)
]

Ambas componentes se generan localmente por software. No se utiliza antena ni hardware RF.

## Construcción en GNU Radio Companion

Crear un flowgraph con estos bloques (los nombres pueden variar según versión):

1. Dos fuentes Signal Source configuradas como seno, a 1 kHz y 8 kHz.
2. Dos bloques Multiply Const con amplitud 0.5, si la amplitud no se configura directamente en las fuentes.
3. Un bloque Add para sumar las señales.
4. Una rama de visualización temporal (Time Sink).
5. Una rama de visualización espectral (Frequency Sink).
6. Un filtro Low Pass Filter con sample rate de 48 kHz y cutoff de 3 kHz.
7. Una visualización de la salida filtrada.

Configurar las fuentes para que compartan tipo de dato y tasa de muestreo. Ejecutar el flowgraph y observar las señales.

## Resultados esperados

- Antes del filtro, el espectro presenta componentes en torno a 1 kHz y 8 kHz.
- Después del filtro, la componente de 1 kHz debe conservarse y la de 8 kHz debe atenuarse.
- La atenuación efectiva depende de la ventana, orden, transición y parámetros del filtro.
- La forma temporal posterior debe aproximarse a una senoide de 1 kHz, con transitorios de inicio posibles.

No declarar una atenuación en dB concreta sin medirla y registrar los parámetros completos del filtro.

## Análisis

1. ¿Qué determina la frecuencia de Nyquist?
2. ¿Por qué la componente de 8 kHz no debe confundirse con aliasing en este experimento?
3. ¿Qué compromiso existe entre orden del filtro y costo computacional?
4. ¿Qué efecto tiene la banda de transición?
5. ¿Por qué la práctica no necesita un SDR?

## Entregables

- Archivo del flowgraph.
- Capturas de espectro antes y después.
- Parámetros completos del filtro.
- Versiones y entorno.
- Explicación cualitativa y, si se calcula, cuantitativa de la atenuación de 8 kHz.

## Seguridad y uso responsable

Esta práctica usa exclusivamente señales generadas por software dentro del equipo. No conectar transmisores ni emitir señales. Las actividades RF posteriores deben utilizar cargas, recintos o entornos autorizados y cumplir la normativa aplicable.

## Fuentes

- <https://www.gnuradio.org/>
- <https://wiki.gnuradio.org/>
- <https://github.com/gnuradio/gnuradio>

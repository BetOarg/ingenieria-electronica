# Laboratorio 02 — Análisis transitorio RLC con ngspice

- Área relacionada: circuitos eléctricos, transitorios y métodos de análisis.
- Nivel: inicial/intermedio.
- Estado: **PENDIENTE DE REPRODUCCIÓN EN EQUIPOS PERSONALES**.
- Costo: cero; ngspice es software libre.
- Hardware: no requiere componentes físicos.

## Objetivos

1. Simular la respuesta transitoria de un circuito RLC serie.
2. Identificar frecuencia natural y amortiguamiento.
3. Comparar las mediciones con el comportamiento teórico.
4. Ejecutar una verificación automática del resultado.

## Modelo y parámetros

Circuito serie con fuente escalón ideal de 1 V, resistencia (R=10\,\Omega), inductancia (L=10\,mH) y capacitancia (C=100\,\mu F). La salida se mide sobre el capacitor.

- Frecuencia natural: (\omega_0=1/\sqrt{LC}=1000\,rad/s).
- Amortiguamiento: (\alpha=R/(2L)=500\,s^{-1}).
- Razón de amortiguamiento: (\zeta=0.5), régimen subamortiguado.
- Frecuencia amortiguada: (\omega_d\approx866.03\,rad/s).

## Archivos incluidos

| Archivo | Función |
|---|---|
| `rlc-transitorio.cir` | Netlist ejecutable de ngspice |
| `verify_simulation.py` | Ejecuta la simulación y valida las mediciones |
| `RESULTADOS-DE-REFERENCIA.md` | Cálculos teóricos y límites de aceptación |

## Instalación

Obtener ngspice desde sus canales oficiales:

- <https://ngspice.sourceforge.io/>
- <https://github.com/ngspice/ngspice>

En Ubuntu/Debian puede instalarse desde los repositorios de la distribución:

```bash
sudo apt-get update
sudo apt-get install -y ngspice
```

En Windows, usar una distribución enlazada desde el sitio oficial y comprobar la versión:

```bash
ngspice --version
```

## Ejecución

Desde este directorio:

```bash
python verify_simulation.py
```

El script ejecuta el netlist en modo batch, guarda `ngspice-run.log`, extrae las mediciones y verifica los límites definidos. También puede abrirse la simulación de forma interactiva:

```bash
ngspice rlc-transitorio.cir
```

## Resultados esperados

- La tensión del capacitor parte de cero y tiende a 1 V.
- Se observa sobreimpulso y oscilación amortiguada.
- La tensión medida a 19 ms debe estar entre 0.98 V y 1.02 V.
- El pico medido entre 0 y 10 ms debe estar entre 1.05 V y 1.30 V.

Los límites son criterios de consistencia para este modelo ideal, no especificaciones de diseño físico.

## Análisis

1. ¿Cómo cambia la respuesta si se duplica R?
2. ¿Qué ocurre si se duplica C?
3. ¿Cómo se reconoce el régimen sobreamortiguado?
4. ¿Qué relación existe entre paso temporal y resolución de la curva?
5. ¿Por qué una simulación ideal no representa todas las pérdidas de un componente real?

## Entregables

- Netlist `.cir`.
- Log `ngspice-run.log`.
- Versión de ngspice y sistema operativo.
- Comparación con los valores teóricos.
- Respuestas a las preguntas de análisis.

## Criterio de aprobación

La simulación debe finalizar sin errores y las mediciones deben estar dentro de los límites automatizados. El CI ejecuta la prueba en Ubuntu; esto no acredita todavía la instalación y ejecución en Windows ni en el equipo del estudiante. Mantener pendiente la reproducción local hasta adjuntar evidencia.

## Seguridad y límites

La práctica es enteramente simulada. No conectar fuentes ni componentes reales basándose únicamente en este modelo. Una implementación física requiere diseño, revisión de límites eléctricos y supervisión.

## Fuentes

- <https://ngspice.sourceforge.io/docs.html>
- <https://github.com/ngspice/ngspice>

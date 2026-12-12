# Laboratorio 02 — Análisis transitorio de un circuito RLC con ngspice

- Área relacionada: circuitos eléctricos, transitorios y métodos de análisis.
- Nivel: inicial/intermedio.
- Estado: **PENDIENTE DE REPRODUCCIÓN**.
- Costo: cero; ngspice es software libre.
- Hardware: no requiere componentes físicos.

## Objetivos

1. Simular la respuesta transitoria de un circuito RLC serie.
2. Identificar frecuencia natural y amortiguamiento.
3. Comparar la respuesta temporal con el comportamiento teórico.
4. Guardar datos y reproducir la simulación.

## Modelo

Circuito serie con fuente escalón ideal de 1 V, resistencia (R=10\,\Omega), inductancia (L=10\,mH) y capacitancia (C=100\,\mu F). La salida se mide sobre el capacitor.

Valores de referencia:

- Frecuencia natural no amortiguada: (\omega_0=1/\sqrt{LC}=1000\,rad/s).
- Frecuencia natural: (f_0\approx159.15\,Hz).
- Factor de amortiguamiento serie: (\alpha=R/(2L)=500\,s^{-1}).
- Como (\alpha<\omega_0), la respuesta es subamortiguada.
- Frecuencia amortiguada: (\omega_d=\sqrt{\omega_0^2-\alpha^2}\approx866.03\,rad/s).

## Instalación

Descargar ngspice desde su sitio o repositorio oficial:

- <https://ngspice.sourceforge.io/>
- <https://github.com/ngspice/ngspice>

Usar paquetes de distribución o binarios oficiales disponibles para el sistema operativo. Registrar versión con `ngspice --version`. No descargar ejecutables de sitios no oficiales.

## Archivo de simulación

Crear `rlc-transitorio.cir`:

```text
* Respuesta transitoria RLC serie - salida sobre C
V1 in 0 PULSE(0 1 0 1u 1u 10m 20m)
R1 in n1 10
L1 n1 out 10m
C1 out 0 100u
.tran 10u 20m
.control
set noaskquit
run
wrdata rlc-transitorio.csv time v(out)
plot v(out)
.endc
.end
```

Ejecutar en el directorio del archivo:

```bash
ngspice -b rlc-transitorio.cir
```

Para inspección interactiva:

```bash
ngspice rlc-transitorio.cir
```

Si la versión instalada no acepta `wrdata` con ese formato o el nombre de salida, consultar la ayuda de esa versión y registrar el ajuste realizado. La exportación puede variar entre versiones.

## Resultados esperados

- La tensión del capacitor parte de cero y evoluciona hacia el valor final de 1 V.
- Se observa sobreimpulso y oscilación amortiguada.
- La envolvente de la oscilación decrece con el tiempo.
- La respuesta se estabiliza alrededor de 1 V.

No se fija un valor de pico exacto como criterio de aceptación sin contrastar la configuración de la fuente y el paso temporal usados.

## Análisis

1. ¿Cómo cambia la respuesta si se duplica R?
2. ¿Qué ocurre si se duplica C?
3. ¿Cómo se reconoce el régimen sobreamortiguado?
4. ¿Qué relación existe entre paso temporal y resolución de la curva?
5. ¿Por qué una simulación ideal no representa todas las pérdidas de un componente real?

## Entregables

- Archivo `.cir`.
- Archivo de datos exportado, si la versión lo permite.
- Captura de la curva o log de ejecución.
- Versión de ngspice y sistema operativo.
- Comparación con (\omega_0), (\alpha) y (\omega_d).

## Seguridad y límites

La práctica es enteramente simulada. No conectar fuentes ni componentes reales basándose únicamente en este modelo. Para una implementación física se requiere diseño, revisión de límites eléctricos y supervisión.

## Fuentes

- <https://ngspice.sourceforge.io/docs.html>
- <https://github.com/ngspice/ngspice>

# Resultados de referencia — Laboratorio 02

Modelo serie RLC:

- $R=10\,\Omega$
- $L=10\,mH=0.01\,H$
- $C=100\,\mu F=0.0001\,F$

Parámetros teóricos:

$$
\omega_0=\frac{1}{\sqrt{LC}}=1000\;rad/s
$$

$$
\alpha=\frac{R}{2L}=500\;s^{-1}
$$

$$
\zeta=\frac{\alpha}{\omega_0}=0.5
$$

Como $0<\zeta<1$, la respuesta es subamortiguada. La frecuencia amortiguada es:

$$
\omega_d=\sqrt{\omega_0^2-\alpha^2}\approx866.03\;rad/s
$$

La salida sobre el capacitor debe tender a 1 V, con sobreimpulso transitorio. Los límites automatizados son deliberadamente amplios para tolerar diferencias menores de implementación y paso temporal:

- Tensión a 19 ms: entre 0.98 V y 1.02 V.
- Pico entre 0 y 10 ms: entre 1.05 V y 1.30 V.

No utilizar estos valores como especificaciones de un circuito físico. Son criterios de consistencia para este modelo ideal.

## Reproducción

Desde este directorio, con ngspice instalado:

```bash
ngspice --version
python verify_simulation.py
```

El script genera `ngspice-run.log`, extrae las mediciones y falla si no se encuentran o quedan fuera de los límites.

La prueba de CI ejecuta el mismo netlist en Ubuntu. Para declarar validación en un equipo personal, registrar además sistema operativo, versión de ngspice y log obtenido localmente.

## Ejecución automatizada observada

En GitHub Actions, sobre Ubuntu 26.04 con ngspice 45.2, el flujo de trabajo ejecutó el netlist y obtuvo:

- Tensión del capacitor a 19 ms: **1.000084 V**.
- Pico de tensión: **1.163038 V**.
- Resultado del verificador: **PASS**.

Evidencia: [GitHub Actions — run 48987974540](https://github.com/BetOarg/ingenieria-electronica/actions/runs/48987974540).

Esta evidencia corresponde al runner Linux de GitHub. No acredita todavía la ejecución en Windows ni en el equipo del estudiante.

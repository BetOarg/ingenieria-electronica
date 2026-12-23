# Resultados de referencia — Laboratorio 04

Se genera una señal de 0.1 s a 48 kHz:

$$
x(t)=0.5\sin(2\pi\,1000t)+0.5\sin(2\pi\,8000t)
$$

Se aplica un filtro Butterworth pasabajos de orden 6 con frecuencia de corte de 3 kHz.

## Criterios automáticos

- La amplitud estimada a 1 kHz debe permanecer entre 0.48 y 0.52.
- La amplitud estimada a 8 kHz debe quedar por debajo de 0.01.
- Se descartan los primeros 20 ms al medir para reducir la influencia del transitorio inicial.
- Se genera `signal-results.csv` con tiempo, señal de entrada y salida filtrada.

Las amplitudes se estiman mediante proyección por mínimos cuadrados sobre seno y coseno de cada frecuencia. No se utiliza hardware RF.

## Reproducción

Desde este directorio:

```bash
python -m pip install -r requirements.txt
python signal_processing.py
python -m unittest -v
```

La práctica automatizada utiliza NumPy y SciPy como referencia numérica. El montaje equivalente en GNU Radio Companion es una actividad visual separada y requiere guardar el flowgraph y sus capturas para documentar esa reproducción.

El resultado de CI no debe presentarse como ejecución de GNU Radio Companion: valida el algoritmo DSP de referencia en Python.

## Ejecución automatizada observada

En GitHub Actions, con Python 3.12, NumPy y SciPy, la ejecución produjo:

- Amplitud estimada a 1 kHz: **0.500000**.
- Amplitud estimada a 8 kHz: **0.000836**.
- CSV generado: `signal-results.csv`.
- Resultado del verificador: **PASS**.

Evidencia: [GitHub Actions — run 48988455465](https://github.com/BetOarg/ingenieria-electronica/actions/runs/48988455465).

Esta evidencia valida la referencia DSP en Python. No acredita la ejecución de GNU Radio Companion ni de hardware SDR.

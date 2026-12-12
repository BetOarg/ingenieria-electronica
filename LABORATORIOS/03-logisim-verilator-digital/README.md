# Laboratorio 03 — Lógica combinacional y verificación digital

- Área relacionada: sistemas digitales, lógica y diseño de hardware.
- Nivel: inicial/intermedio.
- Estado: **PENDIENTE DE REPRODUCCIÓN EN EQUIPOS PERSONALES**.
- Costo: cero; herramientas de acceso público.
- Hardware: no requiere FPGA ni placa física.

## Objetivos

1. Diseñar un sumador completo de 1 bit.
2. Construir y verificar su tabla de verdad.
3. Describir el circuito en Verilog.
4. Ejecutar una prueba exhaustiva con Verilator.
5. Comparar la simulación HDL con el diseño visual de Logisim Evolution.

## Archivos incluidos

| Archivo | Función |
|---|---|
| `full_adder.v` | Descripción Verilog del sumador |
| `tb_full_adder.v` | Testbench para las ocho combinaciones |\n| `RESULTADOS-DE-REFERENCIA.md` | Tabla de verdad y evidencia de CI |
 
## Parte A — diseño visual con Logisim Evolution

Descargar Logisim Evolution desde su repositorio:

<https://github.com/logisim-evolution/logisim-evolution>

Crear un circuito con entradas A, B y Cin y salidas S y Cout. Implementar:

[
S=A\oplus B\oplus Cin
]

[
Cout=(A\land B)\lor(Cin\land(A\oplus B))
]

Probar las ocho combinaciones posibles. La tabla esperada es:

| A | B | Cin | S | Cout |
|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 1 | 0 |
| 0 | 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 1 | 1 |

Guardar el archivo nativo del proyecto y una captura de la tabla o circuito.

## Parte B — simulación Verilog con Verilator

Instalar Verilator desde su fuente oficial:

- <https://github.com/verilator/verilator>
- <https://verilator.org/guide/latest/>

Desde este directorio, compilar el módulo y el testbench:

```bash
verilator --binary --timing --top-module tb_full_adder --Mdir obj_dir full_adder.v tb_full_adder.v
```

Ejecutar el programa generado:

- Linux: `./obj_dir/Vtb_full_adder`
- Windows: `obj_dir\\Vtb_full_adder.exe` si la instalación y el generador configurado producen ese ejecutable.

Resultado esperado:

```text
PASS: all 8 input combinations
- tb_full_adder.v:...: Verilog $finish
```

El testbench comprueba las ocho combinaciones y termina con error si una salida no coincide con el resultado esperado. El workflow de CI instala Verilator en Ubuntu, compila y ejecuta exactamente estos archivos.

## Análisis

1. ¿Por qué un sumador completo necesita una entrada de acarreo?
2. ¿Qué diferencia existe entre asignación continua y asignación procedural?
3. ¿Qué detecta el operador de comparación case inequality `!==`?
4. ¿Por qué conviene verificar exhaustivamente un circuito con pocas entradas?
5. ¿Qué diferencias prácticas hay entre una simulación visual y una verificación HDL?

## Entregables

- Archivo nativo de Logisim Evolution.
- `full_adder.v` y `tb_full_adder.v`.
- Log de compilación y ejecución de Verilator.
- Versiones, sistema operativo y arquitectura.
- Evidencia de coincidencia entre simulación visual y HDL.

## Criterio de aprobación

La simulación Verilator debe compilar, ejecutar y verificar las ocho combinaciones. La prueba de CI acredita el flujo en Ubuntu, pero no acredita todavía Logisim ni la instalación en Windows o en el equipo del estudiante. Mantener esos puntos pendientes hasta adjuntar evidencia local.

## Seguridad

Simulación digital local. No requiere programador, FPGA ni hardware externo.

## Fuentes

- <https://github.com/logisim-evolution/logisim-evolution>
- <https://verilator.org/guide/latest/>
- <https://github.com/verilator/verilator>

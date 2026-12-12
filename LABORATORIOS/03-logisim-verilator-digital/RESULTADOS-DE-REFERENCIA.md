# Resultados de referencia — Laboratorio 03

## Tabla de verdad del sumador completo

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

## Ejecución automatizada observada

GitHub Actions instaló Verilator 5.032 en Ubuntu, compiló el módulo y ejecutó el testbench. Resultado observado:

```text
PASS: all 8 input combinations
- tb_full_adder.v:36: Verilog $finish
```

Evidencia: [GitHub Actions — run 48988192852](https://github.com/BetOarg/ingenieria-electronica/actions/runs/48988192852).

El resultado acredita el testbench Verilog en el runner Linux. No acredita todavía el armado manual del circuito en Logisim Evolution ni su ejecución en Windows o en el equipo del estudiante.

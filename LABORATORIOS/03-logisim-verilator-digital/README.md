# Laboratorio 03 — Lógica combinacional y verificación digital

- Área relacionada: sistemas digitales, lógica y diseño de hardware.
- Nivel: inicial/intermedio.
- Estado: **PENDIENTE DE REPRODUCCIÓN**.
- Costo: cero; herramientas de acceso público.
- Hardware: no requiere FPGA ni placa física.

## Objetivos

1. Diseñar un sumador completo de 1 bit.
2. Construir y verificar la tabla de verdad.
3. Describir el circuito en Verilog.
4. Ejecutar una prueba exhaustiva con Verilator.

## Parte A — diseño visual con Logisim Evolution

Descargar Logisim Evolution desde su repositorio:

<https://github.com/logisim-evolution/logisim-evolution>

Crear un circuito con entradas A, B y Cin y salidas S y Cout. Implementar:

- (S=A\oplus B\oplus Cin)
- (Cout=(A\land B)\lor(Cin\land(A\oplus B)))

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

## Parte B — descripción Verilog

Crear `full_adder.v`:

```verilog
module full_adder(
    input  wire a,
    input  wire b,
    input  wire cin,
    output wire sum,
    output wire cout
);
    assign sum  = a ^ b ^ cin;
    assign cout = (a & b) | (cin & (a ^ b));
endmodule
```

Crear `tb_full_adder.v`:

```verilog
module tb_full_adder;
    reg a, b, cin;
    wire sum, cout;
    integer i;

    full_adder dut(.a(a), .b(b), .cin(cin), .sum(sum), .cout(cout));

    initial begin
        for (i = 0; i < 8; i = i + 1) begin
            {a, b, cin} = i[2:0];
            #1;
            if ({cout, sum} !== (a + b + cin)) begin
                $display("FAIL a=%b b=%b cin=%b sum=%b cout=%b",
                         a, b, cin, sum, cout);
                $fatal(1);
            end
        end
        $display("PASS: all 8 input combinations");
        $finish;
    end
endmodule
```

## Parte C — ejecución con Verilator

Instalar Verilator desde la fuente oficial:

<https://github.com/verilator/verilator>

La disponibilidad de un simulador de testbench con `--binary --timing` depende de la versión de Verilator. Consultar la documentación de la versión instalada:

<https://verilator.org/guide/latest/>

Comando orientativo para versiones que soportan esta opción:

```bash
verilator --binary --timing --top-module tb_full_adder full_adder.v tb_full_adder.v
```

Ejecutar el binario generado en `obj_dir`:

- Linux: `./obj_dir/Vtb_full_adder`
- Windows: `obj_dir\\Vtb_full_adder.exe` si la instalación y el generador configurado producen ese ejecutable.

Resultado esperado: `PASS: all 8 input combinations`. Si la versión no admite el flujo de testbench indicado, documentar el método alternativo oficial; no considerar la compilación sola como prueba funcional.

## Preguntas

1. ¿Por qué un sumador completo necesita una entrada de acarreo?
2. ¿Qué diferencia existe entre asignación continua y asignación procedural?
3. ¿Qué detecta el operador de comparación case inequality `!==`?
4. ¿Por qué conviene verificar exhaustivamente un circuito con pocas entradas?

## Entregables

- Archivo nativo de Logisim.
- `full_adder.v` y `tb_full_adder.v`.
- Log de Verilator con las ocho combinaciones.
- Versiones, sistema operativo y método de instalación.
- Evidencia de coincidencia entre simulación visual y HDL.

## Seguridad

Simulación digital local. No requiere programador, FPGA ni hardware externo.

## Fuentes

- <https://github.com/logisim-evolution/logisim-evolution>
- <https://verilator.org/guide/latest/>
- <https://github.com/verilator/verilator>

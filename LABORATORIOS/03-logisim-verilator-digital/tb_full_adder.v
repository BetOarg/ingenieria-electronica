`timescale 1ns/1ps

module tb_full_adder;
    reg a;
    reg b;
    reg cin;
    reg [1:0] expected;
    wire sum;
    wire cout;
    integer i;

    full_adder dut(
        .a(a),
        .b(b),
        .cin(cin),
        .sum(sum),
        .cout(cout)
    );

    initial begin
        for (i = 0; i < 8; i = i + 1) begin
            {a, b, cin} = i[2:0];
            #1;
            expected = {1'b0, a} + {1'b0, b} + {1'b0, cin};

            if ({cout, sum} !== expected) begin
                $display(
                    "FAIL a=%b b=%b cin=%b expected=%b actual=%b",
                    a, b, cin, expected, {cout, sum}
                );
                $fatal(1);
            end
        end

        $display("PASS: all 8 input combinations");
        $finish;
    end
endmodule

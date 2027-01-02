`timescale 1ns / 1ps
module tb_blink;
    localparam HALF = 5;
    reg clk = 0, rst_n = 0; wire led_on;
    integer i, errors = 0;
    always #10 clk = ~clk;  // 50 MHz
    blink #(.HALF_PERIOD(HALF)) dut (.clk(clk), .rst_n(rst_n), .led_on(led_on));
    initial begin
        $dumpfile("build/tb_blink.vcd"); $dumpvars(0, tb_blink);
        repeat (3) @(negedge clk);
        if (led_on !== 1'b0) begin errors = errors + 1; $display("LOI: led_on khac 0 khi reset"); end
        rst_n = 1;
        for (i = 1; i <= 8*HALF; i = i + 1) begin
            @(negedge clk);
            if (led_on !== ((i / HALF) % 2)) begin
                errors = errors + 1; $display("LOI chu ky %0d: led_on=%b", i, led_on);
            end
        end
        if (errors == 0) $display("PASS"); else $display("FAIL: %0d loi", errors);
        $finish;
    end
endmodule

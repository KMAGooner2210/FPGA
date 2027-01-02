`timescale 1ns / 1ps
`default_nettype none
// Nhay LED: led_on dao trang thai moi HALF_PERIOD chu ky clock.
module blink #(
    parameter integer HALF_PERIOD = 25_000_000  // 0,5 s o 50 MHz
) (
    input  wire clk,
    input  wire rst_n,   // reset dong bo, tich cuc thap
    output reg  led_on
);
    reg [31:0] count;

    always @(posedge clk) begin
        if (!rst_n) begin
            count  <= 32'd0;
            led_on <= 1'b0;
        end else if (count == HALF_PERIOD - 1) begin
            count  <= 32'd0;
            led_on <= ~led_on;
        end else begin
            count  <= count + 32'd1;
        end
    end
endmodule
`default_nettype wire

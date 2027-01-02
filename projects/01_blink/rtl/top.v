`timescale 1ns / 1ps
// Clock 50 MHz lay tu PS (FCLK_CLK0) vi board khong co thach anh PL (X5).
module top (
    inout  wire [14:0] DDR_addr,
    inout  wire [2:0]  DDR_ba,
    inout  wire        DDR_cas_n, DDR_ck_n, DDR_ck_p, DDR_cke, DDR_cs_n,
    inout  wire [3:0]  DDR_dm,
    inout  wire [31:0] DDR_dq,
    inout  wire [3:0]  DDR_dqs_n, DDR_dqs_p,
    inout  wire        DDR_odt, DDR_ras_n, DDR_reset_n, DDR_we_n,
    inout  wire        FIXED_IO_ddr_vrn, FIXED_IO_ddr_vrp,
    inout  wire [53:0] FIXED_IO_mio,
    inout  wire        FIXED_IO_ps_clk, FIXED_IO_ps_porb, FIXED_IO_ps_srstb,
    output wire        led_green_n,
    output wire        led_red_n
);
    wire clk, rst_async_n, led_on;
    (* ASYNC_REG = "TRUE" *) reg [1:0] rst_sync = 2'b00;

    // Dong bo reset tu PS vao mien clk
    always @(posedge clk) rst_sync <= {rst_sync[0], rst_async_n};

    ps_wrapper u_ps (
        .DDR_addr(DDR_addr), .DDR_ba(DDR_ba), .DDR_cas_n(DDR_cas_n),
        .DDR_ck_n(DDR_ck_n), .DDR_ck_p(DDR_ck_p), .DDR_cke(DDR_cke),
        .DDR_cs_n(DDR_cs_n), .DDR_dm(DDR_dm), .DDR_dq(DDR_dq),
        .DDR_dqs_n(DDR_dqs_n), .DDR_dqs_p(DDR_dqs_p), .DDR_odt(DDR_odt),
        .DDR_ras_n(DDR_ras_n), .DDR_reset_n(DDR_reset_n), .DDR_we_n(DDR_we_n),
        .FIXED_IO_ddr_vrn(FIXED_IO_ddr_vrn), .FIXED_IO_ddr_vrp(FIXED_IO_ddr_vrp),
        .FIXED_IO_mio(FIXED_IO_mio), .FIXED_IO_ps_clk(FIXED_IO_ps_clk),
        .FIXED_IO_ps_porb(FIXED_IO_ps_porb), .FIXED_IO_ps_srstb(FIXED_IO_ps_srstb),
        .FCLK_CLK0(clk), .FCLK_RESET0_N(rst_async_n)
    );

    blink #(.HALF_PERIOD(25_000_000)) u_blink (
        .clk(clk), .rst_n(rst_sync[1]), .led_on(led_on)
    );

    // LED tich cuc thap: xanh va do sang luan phien
    assign led_green_n = ~led_on;
    assign led_red_n   =  led_on;
endmodule

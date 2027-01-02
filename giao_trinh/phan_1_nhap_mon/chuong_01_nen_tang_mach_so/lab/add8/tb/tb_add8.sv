`timescale 1ns/1ps
// In ket qua o ba cach doc: hex, khong dau, co dau.
// Chay kem +vet_can de thu du 65 536 phep cong.
module tb_add8;
  logic [7:0] a, b, s;
  logic       c, v;
  int         so_loi = 0;

  add8 dut (.i_a(a), .i_b(b), .o_s(s), .o_c(c), .o_v(v));

  // Dua so vao mach, roi so voi ket qua tinh bang so nguyen 32 bit
  task automatic kiem_tra(input logic [7:0] ta, input logic [7:0] tb);
    int khong_dau, co_dau;
    a = ta; b = tb; #10;
    khong_dau = int'(ta) + int'(tb);
    co_dau    = int'($signed(ta)) + int'($signed(tb));
    if (s !== khong_dau[7:0] || c !== (khong_dau > 255) || v !== (co_dau > 127 || co_dau < -128)) begin
      so_loi++;
      if (so_loi <= 5)
        $display("LOI: %h + %h -> s=%h C=%b V=%b", a, b, s, c, v);
    end
  endtask

  task automatic thu(input logic [7:0] ta, input logic [7:0] tb);
    kiem_tra(ta, tb);
    $display(" %h + %h = %h | %3d + %3d = %3d | %4d + %4d = %4d | C=%b V=%b",
             a, b, s, a, b, s, $signed(a), $signed(b), $signed(s), c, v);
  endtask

  initial begin
    $dumpfile("add8.vcd");
    $dumpvars(0, tb_add8);
    $display("     hex      |    khong dau    |       co dau       | co");
    thu(8'h10, 8'h20);
    thu(8'hF0, 8'h20);
    thu(8'h64, 8'h32);
    thu(8'h80, 8'h90);
    // Them phep cong cua nguoi hoc tai day:

    if ($test$plusargs("vet_can")) begin
      $dumpoff;
      for (int i = 0; i < 256; i++)
        for (int j = 0; j < 256; j++) kiem_tra(i[7:0], j[7:0]);
      $display("Da thu du 65536 phep cong");
    end
    $display("So loi: %0d", so_loi);
    $finish;
  end
endmodule

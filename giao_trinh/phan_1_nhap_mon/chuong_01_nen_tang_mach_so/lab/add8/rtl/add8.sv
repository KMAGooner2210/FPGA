// Bo cong 8 bit co co nho C va co tran V.
module add8 (
  input  logic [7:0] i_a,
  input  logic [7:0] i_b,
  output logic [7:0] o_s,
  output logic       o_c,
  output logic       o_v
);
  assign {o_c, o_s} = {1'b0, i_a} + {1'b0, i_b};       // cong 9 bit de lay bit nho
  assign o_v = (i_a[7] == i_b[7]) && (o_s[7] != i_a[7]); // hai so cung dau, ket qua khac dau
endmodule

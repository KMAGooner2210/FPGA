// Chuong 17: nhan - cong pipeline
module mac (input logic clk, input logic signed [17:0] a, b, input logic signed [47:0] c, output logic signed [47:0] p);
  logic signed [17:0] ar, br; logic signed [47:0] cr, cr2; logic signed [35:0] m;
  always_ff @(posedge clk) begin ar<=a; br<=b; cr<=c; cr2<=cr; m<=ar*br; p<=m+cr2; end
endmodule
// Chuong 20: FIR chuyen vi, 32 he so doi duoc
module fir #(parameter int N=32) (input logic clk, input logic signed [15:0] x, input logic signed [15:0] hin,
    input logic hwe, output logic signed [39:0] y);
  logic signed [15:0] h [N], xr; logic signed [31:0] m [N]; logic signed [39:0] s [N];
  always_ff @(posedge clk) begin
    xr <= x;
    if (hwe) begin h[0]<=hin; for (int i=1;i<N;i++) h[i]<=h[i-1]; end
    for (int i=0;i<N;i++) begin m[i] <= xr*h[i]; s[i] <= m[i] + (i==N-1 ? 40'sd0 : s[i+1]); end
  end
  assign y = s[0];
endmodule

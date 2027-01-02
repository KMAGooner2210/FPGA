// Thu cac tinh nang chuong 12-15 can: SVA, randomize, covergroup, UVM
`include "uvm_macros.svh"
import uvm_pkg::*;
class item extends uvm_sequence_item;
  rand bit [7:0] a; constraint c { a inside {[10:20]}; }
  `uvm_object_utils(item)
  function new(string name="item"); super.new(name); endfunction
endclass
class t extends uvm_test;
  `uvm_component_utils(t)
  bit [7:0] v; covergroup cg; cp: coverpoint v { bins b[] = {[10:20]}; } endgroup
  function new(string name, uvm_component parent); super.new(name,parent); cg = new; endfunction
  task run_phase(uvm_phase phase);
    item it; phase.raise_objection(this);
    repeat (300) begin
      it = item::type_id::create("it");
      if (!it.randomize()) `uvm_error("RND","randomize loi")
      if (!(it.a inside {[10:20]})) `uvm_error("CST","sai rang buoc")
      v = it.a; cg.sample(); #1;
    end
    `uvm_info("KQ", $sformatf("coverage = %0.1f", cg.get_inst_coverage()), UVM_LOW)
    phase.drop_objection(this);
  endtask
endclass
module tb;
  bit clk, req, ack; int sva_fail; always #5 clk = ~clk;
  a1: assert property (@(posedge clk) req |=> ack) else sva_fail++;
  initial begin
    @(negedge clk) req = 1; @(negedge clk) begin req = 0; ack = 1; end @(negedge clk) ack = 0; // dung
    @(negedge clk) req = 1; @(negedge clk) req = 0; repeat (2) @(negedge clk);                  // sai co y
    $display("SVA bat duoc %0d loi (ky vong 1)", sva_fail);
  end
  initial run_test("t");
endmodule

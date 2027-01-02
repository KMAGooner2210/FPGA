# vivado -mode batch -source thu.tcl -tclargs <top> <chu ky ns>
lassign $argv top per
read_verilog -sv thu.sv
synth_design -top $top -part xc7z010clg400-1 -mode out_of_context
create_clock -name clk -period $per [get_ports clk]
opt_design; place_design; phys_opt_design; route_design
puts "KETQUA $top [format %.0f [expr {1000.0/$per}]] MHz: WNS=[get_property SLACK [get_timing_paths -delay_type max]] WHS=[get_property SLACK [get_timing_paths -delay_type min]] DSP=[llength [get_cells -hier -filter {REF_NAME==DSP48E1}]]"
report_pulse_width -no_header

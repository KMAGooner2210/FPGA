# Chay: vivado -mode batch -source scripts/build.tcl
set root [file normalize [file join [file dirname [info script]] ..]]
set out  $root/build
create_project -force blink $out/vivado -part xc7z010clg400-1
add_files [glob $root/rtl/*.v]
add_files -fileset constrs_1 [glob $root/constraints/*.xdc]

# PS: DDR3 16-bit, UART1 o MIO24/25, FCLK_CLK0 = 50 MHz
create_bd_design ps
set ps [create_bd_cell -type ip -vlnv xilinx.com:ip:processing_system7 ps7]
apply_bd_automation -rule xilinx.com:bd_rule:processing_system7 \
    -config {make_external "FIXED_IO, DDR" Master Disable Slave Disable} $ps
set_property -dict [list \
    CONFIG.PCW_CRYSTAL_PERIPHERAL_FREQMHZ {33.333333} \
    CONFIG.PCW_UIPARAM_DDR_PARTNO {MT41K128M16 JT-125} \
    CONFIG.PCW_UIPARAM_DDR_BUS_WIDTH {16 Bit} \
    CONFIG.PCW_UART1_PERIPHERAL_ENABLE {1} \
    CONFIG.PCW_UART1_UART1_IO {MIO 24 .. 25} \
    CONFIG.PCW_USE_M_AXI_GP0 {0} \
    CONFIG.PCW_FPGA0_PERIPHERAL_FREQMHZ {50} \
] $ps
foreach {port pin type} {FCLK_CLK0 FCLK_CLK0 clk FCLK_RESET0_N FCLK_RESET0_N rst} {
    create_bd_port -dir O -type $type $port
    connect_bd_net [get_bd_pins ps7/$pin] [get_bd_ports $port]
}
validate_bd_design
save_bd_design
add_files [make_wrapper -files [get_files ps.bd] -top]
set_property top top [current_fileset]
update_compile_order -fileset sources_1

launch_runs impl_1 -to_step write_bitstream -jobs 4
wait_on_run impl_1
if {[get_property PROGRESS [get_runs impl_1]] ne "100%"} { error "Build that bai" }
open_run impl_1
report_timing_summary -file $out/timing.rpt
report_utilization    -file $out/utilization.rpt
report_drc            -file $out/drc.rpt
report_io             -file $out/io.rpt
puts "WNS = [get_property SLACK [get_timing_paths -delay_type max]] ns"
file copy -force $out/vivado/blink.runs/impl_1/top.bit $out/blink.bit
write_hw_platform -fixed -include_bit -force $out/blink.xsa
puts "BUILD OK"

# Nap qua JTAG (tam thoi, mat khi tat dien). Chay: xsdb scripts/program.tcl
set root  [file normalize [file join [file dirname [info script]] ..]]
set build $root/build
# Lay ps7_init.tcl (cau hinh clock, DDR, MIO) tu file .xsa
exec unzip -o -q $build/blink.xsa ps7_init.tcl -d $build/hw
source $build/hw/ps7_init.tcl

connect
after 2000
targets -set -nocase -filter {name =~ "APU*"}
rst -system
after 500
# Dung ca hai nhan de firmware trong NAND khong chay de len
foreach core {0 1} {
    targets -set -nocase -filter "name =~ \"*Cortex-A9*#$core*\""
    catch {stop}
}
targets -set -nocase -filter {name =~ "xc7z010*"}
fpga -file $build/blink.bit

targets -set -nocase -filter {name =~ "*Cortex-A9*#0*"}
ps7_init
ps7_post_config

proc rd {a} { return [format 0x%08X [mrd -force -value $a]] }
puts "PL DONE       : [expr {([rd 0xF800700C] >> 2) & 1}]"
puts "PLL_STATUS    : [rd 0xF800010C]"
puts "IO_PLL_CTRL   : [rd 0xF8000108]"
puts "FPGA0_CLK_CTRL: [rd 0xF8000170]"
puts "FPGA_RST_CTRL : [rd 0xF8000240]"
puts "LVL_SHFTR_EN  : [rd 0xF8000900]"
set bad 0
for {set i 0} {$i < 16} {incr i} { mwr -force [expr {0x00200000 + 4*$i}] [expr {0xA5A50000 ^ ($i * 0x01010101)}] }
for {set i 0} {$i < 16} {incr i} { if {[rd [expr {0x00200000 + 4*$i}]] != [expr {0xA5A50000 ^ ($i * 0x01010101)}]} {incr bad} }
puts "DDR loi       : $bad / 16"
puts [targets]
puts "NAP XONG"
exit

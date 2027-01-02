# LED tren board EBAZ4205 (LED6). Tich cuc muc THAP: 0 = sang, 1 = tat.
set_property -dict { PACKAGE_PIN W13 IOSTANDARD LVCMOS33 } [get_ports led_green_n]
set_property -dict { PACKAGE_PIN W14 IOSTANDARD LVCMOS33 } [get_ports led_red_n]

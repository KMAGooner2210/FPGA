#!/bin/bash
# Chay: ./run.sh   (file sinh ra nam trong build/)
source ~/Xilinx/2025.2/Vivado/settings64.sh; mkdir -p build && cd build
xvlog -sv -L uvm ../tb_uvm.sv && xelab tb -L uvm -timescale 1ns/1ps -s s && xsim s -R

#!/usr/bin/env bash
# Mo phong bo cong 8 bit. Dung: chay_mo_phong.sh [+vet_can]
set -euo pipefail
command -v iverilog >/dev/null || export PATH="$HOME/tools/oss-cad-suite/bin:$PATH"
cd "$(dirname "$0")/.."
mkdir -p build && cd build
iverilog -g2012 -Wall -Wno-timescale -o add8.vvp ../rtl/add8.sv ../tb/tb_add8.sv
vvp add8.vvp "$@"

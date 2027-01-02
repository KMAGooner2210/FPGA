# 01. Nháy LED

Hai LED xanh (W13) và đỏ (W14) của EBAZ4205 sáng luân phiên, đổi trạng thái mỗi 0,5 giây. Board không có thạch anh riêng cho PL (X5 trống), nên clock 50 MHz lấy từ PS qua `FCLK_CLK0`.

Chạy các lệnh sau trong thư mục này:

```bash
# Mô phỏng
mkdir -p build
iverilog -g2012 -o build/tb.vvp rtl/blink.v sim/tb_blink.v && vvp build/tb.vvp

# Build bitstream
source ~/Xilinx/2025.2/Vivado/settings64.sh
vivado -mode batch -nojournal -log build/build.log -source scripts/build.tcl

# Nạp qua JTAG: cắm nguồn cho board trước, rồi cắm cáp JTAG
xsdb scripts/program.tcl
```

Lệnh nạp chỉ ghi vào RAM: tắt điện là mất, không đụng tới NAND.

| Kết quả với Vivado 2025.2 | Giá trị |
|---|---|
| WNS / WHS | 15,007 ns / 0,131 ns |
| Tài nguyên | 8 LUT, 28 flip-flop |
| DRC | Không có vi phạm |
| Trên board | LED sáng |

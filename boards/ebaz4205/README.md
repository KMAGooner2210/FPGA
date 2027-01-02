# EBAZ4205 (XC7Z010CLG400-1)

| Mục | Giá trị |
|---|---|
| Part trong Vivado | `xc7z010clg400-1` |
| Clock PS | 33,333 MHz |
| Clock PL | X5 trống trên board này: dùng `FCLK_CLK0` từ PS |
| DDR3 | 256 MB, 16-bit; tài liệu manhbt chọn `MT41K128M16 JT-125` |
| LED xanh / đỏ | W13 / W14, sáng ở mức 0 |
| Nút S2 | nối PS (ball A17, MIO20), PL không đọc trực tiếp được |
| UART J7 | nối PS (ball A16 và F15, MIO24/25), mức 3.3V, 115200 |
| JTAG | J8, header 2x7 |
| Boot | R2584 = NAND, R2577 = SD |
| Nguồn | DATA1/2/3 dùng được ngay; J3/J4/J5 cần có diode D24 ở mặt sau |

**Cần tự kiểm tra ở mặt sau:** D24, R2584/R2577.

- `leds.xdc`: ràng buộc cho LED trên board
- `ref/`: schematic và XDC đầy đủ, lấy từ https://github.com/xjtuecho/EBAZ4205

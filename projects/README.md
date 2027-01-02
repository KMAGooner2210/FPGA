# Bài thực hành trên board

| Project | Nội dung | Trạng thái |
|---|---|---|
| [01_blink](01_blink/) | Nháy hai LED, clock lấy từ PS | Đã chạy trên board |

Tạo project mới: `cp -r _template NN_ten_bai`.

| Thư mục | Chứa gì |
|---|---|
| `rtl/` | Mã Verilog/SystemVerilog tổng hợp được |
| `sim/` | Testbench |
| `constraints/` | File XDC |
| `scripts/` | Tcl để build và nạp |
| `sw/` | Mã C chạy trên ARM |
| `build/` | File do công cụ sinh ra, không đưa vào git |

Đường dẫn không dùng dấu cách và dấu tiếng Việt. Tín hiệu tích cực mức thấp có đuôi `_n`.

# Giáo trình FPGA và Zynq SoC trên EBAZ4205

Giáo trình tiếng Việt tự học FPGA, đi từ bit và cổng logic đến một máy phân tích phổ chạy trên Zynq. Mỗi bài gồm lý thuyết, ví dụ, bài tập có lời giải và bài thực hành chạy được.

- **Board:** EBAZ4205 (Xilinx Zynq XC7Z010-CLG400-1)
- **Công cụ:** Vivado/Vitis 2025.2, Icarus Verilog, Verilator, GTKWave
- **Cần biết trước:** toán phổ thông và lập trình cơ bản

> Giáo trình đang được biên soạn. Hiện đã có bài 1.1 đến 1.3 (bản thảo) và project nháy LED.

## Bắt đầu

1. Xem [đề cương](giao_trinh/DE_CUONG.md) để biết lộ trình.
2. Học [bài 1.1 Hệ đếm và số nhị phân](giao_trinh/phan_1_nhap_mon/chuong_01_nen_tang_mach_so/bai_1_1_he_dem_va_so_nhi_phan.md).
3. Có board thì thử [project nháy LED](projects/01_blink/).

## Lộ trình

| Phần | Nội dung | Chương | Sản phẩm | Trạng thái |
|---|---|---|---|---|
| 1 | Nhập môn | 1–4 | Điều khiển độ sáng LED bằng PWM | Đang soạn |
| 2 | SystemVerilog cho thiết kế | 5–10 | PC điều khiển FPGA qua UART | Chưa soạn |
| 3 | Kiểm chứng cốt lõi | 11–12 | Testbench tự kiểm tra, assertion | Chưa soạn |
| 4 | Timing, CDC và DSP | 13–17 | Bộ lọc FIR 200 MHz | Chưa soạn |
| 5 | Zynq SoC | 18–24 | Hệ thống tự boot từ thẻ SD | Chưa soạn |
| 6 | Kiểm chứng nâng cao và VHDL | 25–28 | Môi trường UVM | Chưa soạn |
| 7 | Hệ điều hành và mạng | 29–32 | Linux, driver, Ethernet | Chưa soạn |
| 8 | Xử lý phổ và đồ án | 33–36 | Máy phân tích phổ | Chưa soạn |

Tiến độ từng bài: [giao_trinh/README.md](giao_trinh/README.md).

## Cấu trúc thư mục

| Thư mục | Nội dung |
|---|---|
| [`giao_trinh/`](giao_trinh/) | Bài giảng, bài tập, lời giải và lab mô phỏng, chia theo phần và chương |
| [`projects/`](projects/) | Bài thực hành chạy trên board, mỗi bài một thư mục |
| [`thi_nghiem/`](thi_nghiem/) | Thử nghiệm ngắn để kiểm chứng công cụ và số liệu |
| [`boards/ebaz4205/`](boards/ebaz4205/) | Thông tin board, sơ đồ nguyên lý, file ràng buộc chân |
| `ip/` | Module dùng lại ở nhiều bài (chưa có) |

## Cài công cụ

| Công cụ | Dùng cho |
|---|---|
| [OSS CAD Suite](https://github.com/YosysHQ/oss-cad-suite-build) | Mô phỏng, lint; đủ cho các lab không cần board |
| Vivado/Vitis 2025.2 Standard | Tổng hợp, nạp board, phần mềm cho ARM |

Các script giả định OSS CAD Suite ở `~/tools/oss-cad-suite` và Vivado ở `~/Xilinx/2025.2`. Nếu cài ở nơi khác, thêm công cụ vào `PATH` hoặc sửa đường dẫn trong script.

## Nguồn tham khảo

Sơ đồ nguyên lý và file XDC trong `boards/ebaz4205/ref/` lấy từ [xjtuecho/EBAZ4205](https://github.com/xjtuecho/EBAZ4205), giấy phép MIT.

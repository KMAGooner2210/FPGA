# Giáo trình FPGA và Zynq SoC trên EBAZ4205: sườn hoàn chỉnh

Bản 3, ngày 01/01/2027. Board: EBAZ4205 (XC7Z010-CLG400-1). Công cụ: Vivado/Vitis 2025.2.
Tiến độ soạn: xem [README](README.md). Quy ước trình bày: [QUY_UOC.md](QUY_UOC.md).

- **Đầu ra:** tự làm trọn một hệ thống Zynq: yêu cầu, SystemVerilog, kiểm chứng, đóng timing, IP AXI, phần mềm C, Linux nhúng.
- **Hướng tới:** kỹ sư FPGA/RTL hoặc SoC FPGA mới vào nghề.
- **Cần biết trước:** toán phổ thông và lập trình cơ bản.
- **Quy mô bắt buộc:** 8 phần, 36 chương, 137 bài, 570 đề mục (194 lý thuyết, 210 code, 81 lab, 85 bài tập), khoảng 578 giờ. Thêm 3 chương tự chọn, 38 giờ.

**Ký hiệu:** `[LT]` lý thuyết · `[CODE]` viết và phân tích code · `[LAB]` thực hành có nghiệm thu · `[BT]` bài tập có lời giải.

---

# KHUNG GIÁO TRÌNH

## 1. Các phần và mốc

| Phần | Tên | Chương | Giờ | Cộng dồn | Mốc để đi tiếp |
|---|---|---|---|---|---|
| 1 | Nhập môn | 1–4 | 63 | 63 | Viết, mô phỏng và nạp PWM không cần hướng dẫn |
| 2 | SystemVerilog cho thiết kế | 5–10 | 88 | 151 | Truyền vòng 1 triệu byte UART không lỗi |
| 3 | Kiểm chứng cốt lõi | 11–12 | 30 | 181 | Hồi quy một lệnh; assertion bắt được lỗi cài sẵn |
| 4 | Timing, CDC và DSP | 13–17 | 86 | 267 | FIR 200 MHz đạt timing, CDC sạch |
| 5 | Zynq SoC | 18–24 | 106 | 373 | Hệ tự boot từ SD, DMA không mất mẫu |
| 6 | Kiểm chứng nâng cao và VHDL | 25–28 | 70 | 443 | Thêm được test mới vào môi trường UVM; đọc, sửa được VHDL lạ |
| 7 | Hệ điều hành và mạng | 29–32 | 66 | 509 | Ứng dụng Linux gửi mẫu từ PL đến PC |
| 8 | Xử lý phổ và đồ án | 33–36 | 69 | 578 | Đạt mọi yêu cầu tự đặt ra; trình bày trong 15 phút |

**Điểm dừng hợp lý:** hết phần 5 đã có một hệ SoC tự boot, đủ làm sản phẩm trình bày khi ứng tuyển. Phần 6 và 7 đổi chỗ cho nhau được.

## 2. Thời gian

Số giờ là ước lượng, chưa đo. Kế hoạch cũ từng tăng khoảng gấp đôi khi viết chi tiết, nên dự trù theo cả hai cột:

| Giờ mỗi tuần | Đúng ước lượng | Nếu tăng gấp đôi |
|---|---|---|
| 11 | 53 tuần | 105 tuần |
| 20 | 29 tuần | 58 tuần |
| 30 | 19 tuần | 39 tuần |

Ghi giờ thật của phần 1, rồi nhân lại cho các phần sau.

## 3. Một thiết bị lớn dần

| Bản | Sau phần | Thiết bị làm được gì |
|---|---|---|
| v1 | 1 | Điều khiển độ sáng LED bằng PWM |
| v2 | 2 | PC đọc, ghi thanh ghi qua UART; có FIFO |
| v3 | 3 | Như v2, có testbench tự kiểm tra và assertion |
| v4 | 4 | Thêm nguồn tín hiệu NCO và bộ lọc FIR 200 MHz |
| v5 | 5 | ARM điều khiển qua AXI, dữ liệu vào DDR3 bằng DMA, tự boot từ thẻ SD |
| v6 | 6 | Như v5, IP có môi trường kiểm chứng UVM |
| v7 | 7 | Chạy Linux, truyền dữ liệu qua Ethernet |
| v8 | 8 | Máy phân tích phổ hoàn chỉnh |

## 4. Quan hệ giữa các chương

```
1 → 2 → ... → 10 → 11 → 12
11 → 13 → 14 → 15 → 16, 17          (timing, CDC, DSP)
16, 17 → 18 → 19 → ... → 24         (SoC)
12 → 25 → 26 → 27;   21 → 27      (kiểm chứng nâng cao)
17 → 28                                 (VHDL)
23 → 29 → 30;   24, 30 → 31 → 32    (RTOS, mạng, Linux)
17, 23 → 33;   32 → 34;   33, 34 → 35 → 36   (đồ án)
21 → T1;   21, 23 → T2;   21, T2 → T3      (tự chọn)
```

## 5. Quy tắc học

1. Đọc lý thuyết và làm lại ví dụ mẫu.
2. Dự đoán dạng sóng và tài nguyên trước khi chạy.
3. Mô phỏng PASS rồi mới nạp board.
4. Từ chương 4, mọi lab trên board đều ghi lại WNS và tài nguyên.
5. Đạt **điều kiện qua** mới sang chương sau.
6. **Học vượt:** nếu đã vững C hoặc FreeRTOS, làm trước bài tập của bài 20.1 hoặc 29.2. Đạt thì bỏ qua lý thuyết của bài đó.

## 6. Board thật và ảnh hưởng đến bài học

| Đặc điểm | Trạng thái trên board này | Ảnh hưởng |
|---|---|---|
| X5, clock riêng cho PL (N18) | Trống | PL lấy FCLK từ PS; phải khởi tạo PS rồi mới có clock |
| LED W13 xanh, W14 đỏ | Đã chạy | Sáng ở mức 0 |
| Khe TF, J7, J8 | Đã hàn | Không cần hàn ở chương 3 |
| JTAG | Đã nhận chip và nạp được | Dùng `projects/01_blink` làm khung mẫu cho chương 4 |
| Nút S2 (MIO20) | Có, thuộc PS | Dùng ở chương 20 và 22; nút cho PL phải gắn ngoài |
| Nút S3 | Trống | Không dùng |
| UART J7 | Thuộc PS | UART viết bằng logic cần cáp USB-UART thứ hai, nối vào DATA |
| PHY IP101GA | Nối qua PL | Phải nạp PL trước khi có mạng (chương 30, 31) |
| DATA1–3 | Bước chân 2,0 mm, mức 3,3 V | Cần dây chuyển; không đưa 5 V vào |
| D24, R2577/R2584 ở mặt sau | **Chưa kiểm tra** | Quyết định cổng nguồn và chế độ boot |

## 7. Dụng cụ

| Dụng cụ | Cần từ chương |
|---|---|
| Board, nguồn 5–12 V, cáp JTAG 3,3 V | 3 |
| Cáp USB-UART 3,3 V: một cho PS, một cho PL | 3, 10 |
| Đồng hồ vạn năng, dây chuyển 2,0 mm, mỏ hàn | 3 |
| Mạch phụ: 4 nút, 6 LED kèm điện trở | 3 |
| Analyzer logic (nên có) | 10 |
| Thẻ microSD | 24 |
| Cáp mạng | 30 |

## 8. Mức tin cậy

| Nội dung | Tình trạng |
|---|---|
| Clock từ PS, LED, JTAG, DDR3 (thử nhanh) | Đã chạy trên board |
| Assertion, coverage, UVM trên Vivado 2025.2 | Đã chạy |
| Nhân – cộng 250 MHz, FIR 200 MHz | Đạt khi thử từng khối riêng lẻ |
| Sao lưu và khôi phục NAND, boot SD, Ethernet, Linux, DFX | **Chưa thử**, phải thử trước khi soạn bài tương ứng |

---

# PHẦN 1. NHẬP MÔN

## Chương 1. Nền tảng mạch số
*17 giờ · cần trước: không*

- **Sản phẩm:** Bảng tính và mạch vẽ tay cho bộ cộng, bộ đếm, FSM
- **Điều kiện qua:** Đổi số bù 2 và tính F_max của mạch đơn giản không cần tra cứu

### Bài 1.1 Hệ đếm và số nhị phân
- 1.1.1 Bit và hệ đếm theo vị trí `[LT]`
  - 1.1.1.1 Tín hiệu số và bit
  - 1.1.1.2 Nhóm bit
  - 1.1.1.3 Hệ đếm theo vị trí
  - 1.1.1.4 Hệ quả của trọng số
- 1.1.2 Chuyển đổi hệ đếm `[LT]`
  - 1.1.2.1 Chuyển đổi nhị phân sang thập phân
  - 1.1.2.2 Chuyển đổi thập phân sang nhị phân
  - 1.1.2.3 Chuyển đổi nhị phân và hex
  - 1.1.2.4 Số bit cần thiết
  - 1.1.2.5 Hằng số trong SystemVerilog
- 1.1.3 Số không dấu và số có dấu `[LT]`
  - 1.1.3.1 Số không dấu
  - 1.1.3.2 Các phương pháp biểu diễn số âm
  - 1.1.3.3 Số bù 2
  - 1.1.3.4 Phép đổi dấu
  - 1.1.3.5 Hai cách hiểu của một mẫu bit
- 1.1.4 Phép cộng và phép trừ nhị phân `[LT]`
  - 1.1.4.1 Phép cộng nhị phân
  - 1.1.4.2 Phép trừ bằng số bù 2
  - 1.1.4.3 Cờ nhớ C
  - 1.1.4.4 Cờ tràn V
  - 1.1.4.5 Phân biệt cờ C và cờ V
  - 1.1.4.6 Các phương pháp xử lý tràn
- 1.1.5 Độ rộng của số `[LT]`
  - 1.1.5.1 Mở rộng số
  - 1.1.5.2 Thu hẹp số
  - 1.1.5.3 Độ rộng của kết quả
  - 1.1.5.4 Lỗi độ rộng thường gặp
- 1.1.6 Thực hành bộ cộng 8 bit `[LAB]`
- 1.1.7 Bài tập `[BT]`

### Bài 1.2 Logic tổ hợp
- 1.2.1 Cổng logic và bảng sự thật `[LT]`
  - 1.2.1.1 Mạch tổ hợp
  - 1.2.1.2 Các cổng logic cơ bản
  - 1.2.1.3 Bảng sự thật
  - 1.2.1.4 Biểu thức dạng tổng các tích
  - 1.2.1.5 Tín hiệu tích cực mức thấp
- 1.2.2 Rút gọn biểu thức logic `[LT]`
  - 1.2.2.1 Các quy tắc đại số Boole
  - 1.2.2.2 Định lý De Morgan
  - 1.2.2.3 Bìa Karnaugh
  - 1.2.2.4 Ô tùy chọn
- 1.2.3 Khối chọn, giải mã và so sánh `[LT]`
  - 1.2.3.1 Bộ chọn kênh
  - 1.2.3.2 Bộ giải mã
  - 1.2.3.3 Bộ so sánh bằng
- 1.2.4 Bộ cộng `[LT]`
  - 1.2.4.1 Bộ cộng đầy đủ
  - 1.2.4.2 Bộ cộng n bit
  - 1.2.4.3 Trễ của chuỗi nhớ
  - 1.2.4.4 So sánh lớn hơn và nhỏ hơn
- 1.2.5 Bài tập `[BT]`

### Bài 1.3 Logic tuần tự
- 1.3.1 Phần tử nhớ `[LT]`
  - 1.3.1.1 Tín hiệu clock
  - 1.3.1.2 Latch D
  - 1.3.1.3 Flip-flop D
  - 1.3.1.4 Phân biệt latch và flip-flop
- 1.3.2 Thanh ghi, bộ đếm và thanh ghi dịch `[LT]`
  - 1.3.2.1 Cấu trúc chung của mạch tuần tự
  - 1.3.2.2 Thanh ghi
  - 1.3.2.3 Bộ đếm
  - 1.3.2.4 Thanh ghi dịch
- 1.3.3 Reset và clock enable `[LT]`
  - 1.3.3.1 Tín hiệu reset
  - 1.3.3.2 Tín hiệu clock enable
  - 1.3.3.3 Thứ tự ưu tiên
  - 1.3.3.4 Xung tick
  - 1.3.3.5 Phân tích mạch nháy LED
- 1.3.4 Bài tập `[BT]`

### Bài 1.4 Máy trạng thái và thời gian
- 1.4.1 Máy trạng thái `[LT]`
  - 1.4.1.1 Khái niệm trạng thái
  - 1.4.1.2 Kiểu Moore
  - 1.4.1.3 Kiểu Mealy
  - 1.4.1.4 Phân biệt Moore và Mealy
  - 1.4.1.5 Quy trình xây dựng máy trạng thái
- 1.4.2 Thông số thời gian của flip-flop `[LT]`
  - 1.4.2.1 Thời gian thiết lập và thời gian giữ
  - 1.4.2.2 Trễ clock-to-Q
  - 1.4.2.3 Trạng thái metastable
  - 1.4.2.4 Điều kiện hold
- 1.4.3 Tần số hoạt động tối đa `[LT]`
  - 1.4.3.1 Đường dữ liệu giữa hai flip-flop
  - 1.4.3.2 Chu kỳ tối thiểu và F_max
  - 1.4.3.3 Slack setup
  - 1.4.3.4 Đường tới hạn
  - 1.4.3.5 Phương pháp chèn thanh ghi
- 1.4.4 Bài tập `[BT]`

## Chương 2. Bên trong Zynq-7010
*15 giờ · cần trước: chương 1*

- **Sản phẩm:** Bảng dự đoán tài nguyên cho 5 mạch mẫu
- **Điều kiện qua:** Giải thích được một mạch bất kỳ chiếm LUT, FF, BRAM hay DSP

### Bài 2.1 FPGA là gì
- 2.1.1 Nguyên lý logic lập trình được `[LT]`
  - 2.1.1.1 Khái niệm FPGA
  - 2.1.1.2 Bộ nhớ cấu hình
  - 2.1.1.3 Mạng định tuyến
  - 2.1.1.4 Nạp cấu hình trên EBAZ4205
- 2.1.2 Các nền tảng tính toán `[LT]`
  - 2.1.2.1 Xử lý tuần tự và xử lý song song
  - 2.1.2.2 Bảng so sánh các nền tảng
  - 2.1.2.3 Số khối nhân tối thiểu
  - 2.1.2.4 Sản lượng hòa vốn
- 2.1.3 Quy trình thiết kế FPGA `[LT]`
  - 2.1.3.1 Các bước từ mã nguồn đến bitstream
  - 2.1.3.2 File ràng buộc
  - 2.1.3.3 Ví dụ về mạch y = a·b + c
  - 2.1.3.4 Vị trí phát hiện lỗi
- 2.1.4 Bài tập `[BT]`

### Bài 2.2 Khối logic CLB
- 2.2.1 Bảng tra LUT6 `[LT]`
  - 2.2.1.1 Cấu tạo của LUT
  - 2.2.1.2 Khả năng của một LUT6
  - 2.2.1.3 Số LUT của hàm nhiều biến
  - 2.2.1.4 Mux rộng
- 2.2.2 Cấu trúc slice `[LT]`
  - 2.2.2.1 Thành phần của slice
  - 2.2.2.2 Chuỗi nhớ CARRY4
  - 2.2.2.3 Tập điều khiển
  - 2.2.2.4 Số slice tối thiểu
- 2.2.3 LUT dùng làm bộ nhớ `[LT]`
  - 2.2.3.1 SLICEL và SLICEM
  - 2.2.3.2 RAM phân tán
  - 2.2.3.3 Thanh ghi dịch SRL
  - 2.2.3.4 Trường hợp không dùng được SRL
- 2.2.4 Bài tập `[BT]`

### Bài 2.3 Khối chuyên dụng
- 2.3.1 Block RAM `[LT]`
  - 2.3.1.1 Khối nhớ 36 Kb
  - 2.3.1.2 Đọc đồng bộ
  - 2.3.1.3 Cấu hình độ sâu và độ rộng
  - 2.3.1.4 Số khối cần dùng
  - 2.3.1.5 Phân biệt RAM phân tán và Block RAM
- 2.3.2 Khối DSP48E1 `[LT]`
  - 2.3.2.1 Cấu tạo của DSP48E1
  - 2.3.2.2 Phép nhân – tích lũy
  - 2.3.2.3 Giới hạn của toán hạng
  - 2.3.2.4 Dùng lại DSP theo thời gian
  - 2.3.2.5 Thanh ghi pipeline bên trong
- 2.3.3 Tài nguyên clock `[LT]`
  - 2.3.3.1 Mạng clock toàn cục
  - 2.3.3.2 Khối MMCM và PLL
  - 2.3.3.3 Hệ số tần số
  - 2.3.3.4 Tín hiệu locked
- 2.3.4 Khối I/O và XADC `[LT]`
  - 2.3.4.1 Bank và nguồn VCCO
  - 2.3.4.2 Chuẩn I/O
  - 2.3.4.3 Khối XADC
  - 2.3.4.4 An toàn điện khi nối tín hiệu ngoài
- 2.3.5 Bài tập `[BT]`

### Bài 2.4 Tài nguyên XC7Z010
- 2.4.1 Mã chip `[LT]`
  - 2.4.1.1 Cấu trúc của mã chip
  - 2.4.1.2 Speed grade
  - 2.4.1.3 Cấp nhiệt độ
- 2.4.2 Tài nguyên và tỷ lệ sử dụng `[LT]`
  - 2.4.2.1 Bảng tài nguyên
  - 2.4.2.2 Tỷ lệ sử dụng
  - 2.4.2.3 Tài nguyên giới hạn
  - 2.4.2.4 Mức dự trữ
- 2.4.3 Tài liệu kỹ thuật của AMD `[LT]`
  - 2.4.3.1 Hai loại tài liệu chính
  - 2.4.3.2 Danh mục tài liệu theo câu hỏi
  - 2.4.3.3 Quy trình tra cứu
- 2.4.4 Bài tập `[BT]`

### Bài 2.5 Hệ thống xử lý PS
- 2.5.1 Hai nửa của chip Zynq `[LT]`
  - 2.5.1.1 Phần logic PL
  - 2.5.1.2 Phần xử lý PS
  - 2.5.1.3 Đường nối PS–PL
- 2.5.2 Khác biệt so với FPGA thuần `[LT]`
  - 2.5.2.1 Trình tự khởi động do PS điều khiển
  - 2.5.2.2 Nguồn clock của PL
  - 2.5.2.3 Bộ nhớ DDR3 thuộc PS
- 2.5.3 Bài tập `[BT]`

## Chương 3. Board EBAZ4205 và công cụ
*15 giờ · cần trước: chương 2*

- **Sản phẩm:** Board đã kiểm tra, bản sao lưu NAND, mạch phụ, môi trường làm việc hoàn chỉnh
- **Điều kiện qua:** Vivado nhận ra cả ARM DAP và XC7Z010 qua JTAG; tạo và nạp project không cần hướng dẫn

### Bài 3.1 Phần cứng của board
- 3.1.1 Sơ đồ khối và ngoại vi `[LT]`
- 3.1.2 Đường nguồn, diode D24 và công suất `[LT]`
- 3.1.3 Chân thuộc PS và chân thuộc PL `[LT]`
- 3.1.4 Sơ đồ mạch và file XDC cộng đồng `[LT]`
- 3.1.5 Bảng chân dùng trong khóa `[BT]`

### Bài 3.2 Hoàn thiện board
- 3.2.1 Kiểm tra ngắn mạch, cực nguồn và cấp nguồn lần đầu `[LAB]`
- 3.2.2 Kiểm tra J7, J8 và khe TF; hàn nếu board chưa có `[LAB]`
- 3.2.3 Mạch phụ nút nhấn và LED cho DATA1 `[LAB]`
- 3.2.4 An toàn điện: mức 3,3 V, dòng chân, tĩnh điện `[LT]`
- 3.2.5 Tính điện trở LED cho mạch phụ `[BT]`

### Bài 3.3 Công cụ
- 3.3.1 Cài Vivado, Vitis và driver cáp JTAG `[LAB]`
- 3.3.2 Cài Verilator, Yosys, GTKWave `[LAB]`
- 3.3.3 Git và cấu trúc thư mục lab `[LAB]`
- 3.3.4 Đọc nhật ký khởi động gốc qua J7 `[LAB]`
- 3.3.5 Sao lưu NAND gốc ra PC `[LAB]`

### Bài 3.4 Luồng Vivado
- 3.4.1 Project, source, constraint `[LT]`
- 3.4.2 Synthesis, implementation, bitstream `[LT]`
- 3.4.3 Tự động hóa bằng script Tcl `[CODE]`
- 3.4.4 Báo cáo, cảnh báo và lỗi `[LT]`
- 3.4.5 Tìm nguyên nhân 5 lỗi build cài sẵn `[LAB]`

## Chương 4. Module SystemVerilog đầu tiên
*16 giờ · cần trước: chương 3*

- **Sản phẩm:** Dự án v1: PWM điều khiển độ sáng LED, có testbench
- **Điều kiện qua:** Tự viết module kèm testbench: mô phỏng PASS, WNS không âm, chạy đúng trên board, không cần hướng dẫn

### Bài 4.1 Module và port
- 4.1.1 Mô tả phần cứng và chương trình phần mềm `[LT]`
- 4.1.2 Khai báo module, port, kiểu logic `[CODE]`
- 4.1.3 Phép gán assign và toán tử `[CODE]`
- 4.1.4 Viết 5 module tổ hợp nhỏ `[BT]`

### Bài 4.2 Khung PS dựng sẵn
- 4.2.1 Vai trò của PS trong việc cấp clock FCLK `[LT]`
- 4.2.2 Khung thiết kế mẫu và lệnh khởi tạo PS qua JTAG `[CODE]`
- 4.2.3 Công tắc ảo VIO `[CODE]`
- 4.2.4 LED W13 và W14 điều khiển bằng VIO `[LAB]`

### Bài 4.3 Ghép module
- 4.3.1 Gọi module con và nối port `[CODE]`
- 4.3.2 Tham số parameter `[CODE]`
- 4.3.3 Thiết kế phân cấp `[LT]`
- 4.3.4 Bộ cộng 4 bit ghép từ full adder `[LAB]`

### Bài 4.4 Mô phỏng cơ bản
- 4.4.1 Vai trò của mô phỏng trước khi nạp `[LT]`
- 4.4.2 Testbench tối thiểu: clock, reset, kích thích `[CODE]`
- 4.4.3 Dạng sóng `[LT]`
- 4.4.4 Mô phỏng và tìm lỗi bộ cộng `[LAB]`

### Bài 4.5 Bộ đếm và PWM
- 4.5.1 Bộ đếm với always_ff `[CODE]`
- 4.5.2 Nhịp chậm bằng clock enable `[CODE]`
- 4.5.3 Bộ so sánh tạo PWM `[CODE]`
- 4.5.4 Hai LED sáng dần ngược pha `[LAB]`

### Bài 4.6 Quan sát trên chip và đọc timing
- 4.6.1 Nguyên lý bắt mẫu trên chip bằng ILA `[LT]`
- 4.6.2 Chèn ILA bằng IP `[CODE]`
- 4.6.3 Đọc WNS: thiết kế đạt hay không đạt timing `[LT]`
- 4.6.4 Bắt dạng sóng PWM trên board và so với mô phỏng `[LAB]`

---

# PHẦN 2. SYSTEMVERILOG CHO THIẾT KẾ

## Chương 5. Logic tổ hợp
*12 giờ · cần trước: chương 4*

- **Sản phẩm:** ALU 8 bit có testbench quét hết đầu vào
- **Điều kiện qua:** Không sinh latch; giải thích được mux tạo ra từ mỗi đoạn code

### Bài 5.1 always_comb
- 5.1.1 Ý nghĩa và danh sách nhạy tự động `[LT]`
- 5.1.2 if-else và mux ưu tiên `[CODE]`
- 5.1.3 case, unique case, default `[CODE]`
- 5.1.4 Đọc code và vẽ mạch tương ứng `[BT]`

### Bài 5.2 Latch ngoài ý muốn
- 5.2.1 Vì sao latch xuất hiện `[LT]`
- 5.2.2 Gán mặc định và phủ đủ nhánh `[CODE]`
- 5.2.3 Nhận ra cảnh báo của công cụ `[LT]`
- 5.2.4 Sửa 5 đoạn code sinh latch `[BT]`

### Bài 5.3 Các khối tổ hợp hay dùng
- 5.3.1 Encoder ưu tiên và decoder `[CODE]`
- 5.3.2 Bộ dịch barrel `[CODE]`
- 5.3.3 Giải mã LED 7 đoạn và mã hex `[CODE]`
- 5.3.4 Function trong thiết kế `[CODE]`
- 5.3.5 Đếm số bit 1 trong từ 32 bit `[BT]`

### Bài 5.4 Số học tổ hợp
- 5.4.1 Cộng, trừ, cờ nhớ và tràn `[CODE]`
- 5.4.2 Độ rộng biểu thức và mở rộng ngầm `[LT]`
- 5.4.3 ALU nhiều phép tính `[CODE]`
- 5.4.4 ALU 8 bit điều khiển bằng VIO `[LAB]`

## Chương 6. Logic tuần tự
*14 giờ · cần trước: chương 5*

- **Sản phẩm:** Bộ chống dội và bộ đếm nút nhấn trên board
- **Điều kiện qua:** Dự đoán đúng dạng sóng từng chu kỳ của mạch 3 thanh ghi

### Bài 6.1 always_ff và phép gán
- 6.1.1 Gán nonblocking và blocking `[LT]`
- 6.1.2 Vì sao trộn hai kiểu gây lỗi `[LT]`
- 6.1.3 Thanh ghi có enable `[CODE]`
- 6.1.4 Dự đoán dạng sóng 4 đoạn code `[BT]`

### Bài 6.2 Reset
- 6.2.1 Reset đồng bộ và bất đồng bộ `[LT]`
- 6.2.2 Khi nào không cần reset `[LT]`
- 6.2.3 Khuôn reset dùng trong toàn khóa `[CODE]`
- 6.2.4 So sánh tài nguyên các kiểu reset `[BT]`

### Bài 6.3 Bộ đếm và thanh ghi dịch
- 6.3.1 Bộ đếm lên, xuống, nạp, modulo `[CODE]`
- 6.3.2 Thanh ghi dịch nối tiếp - song song `[CODE]`
- 6.3.3 LFSR `[CODE]`
- 6.3.4 LED chạy và LED ngẫu nhiên trên mạch phụ `[LAB]`

### Bài 6.4 Tín hiệu từ bên ngoài
- 6.4.1 Metastability ở mức khái niệm `[LT]`
- 6.4.2 Bộ đồng bộ hai flip-flop `[CODE]`
- 6.4.3 Chống dội nút nhấn `[CODE]`
- 6.4.4 Phát hiện cạnh `[CODE]`
- 6.4.5 Đếm số lần nhấn nút của mạch phụ `[LAB]`

## Chương 7. Máy trạng thái
*14 giờ · cần trước: chương 6*

- **Sản phẩm:** Bộ điều khiển đèn giao thông có nút sang đường
- **Điều kiện qua:** Từ yêu cầu bằng lời, vẽ và viết FSM đúng trong 3 giờ

### Bài 7.1 Thiết kế FSM
- 7.1.1 Từ yêu cầu đến sơ đồ trạng thái `[LT]`
- 7.1.2 Moore hay Mealy: chọn thế nào `[LT]`
- 7.1.3 Trạng thái không hợp lệ `[LT]`
- 7.1.4 Vẽ FSM khóa mật mã 4 số `[BT]`

### Bài 7.2 Viết FSM
- 7.2.1 enum cho trạng thái `[CODE]`
- 7.2.2 Kiểu hai khối và ba khối `[CODE]`
- 7.2.3 Mã hóa binary, one-hot, Gray `[LT]`
- 7.2.4 Đầu ra có thanh ghi `[CODE]`
- 7.2.5 Phát hiện chuỗi bit 1011 `[LAB]`

### Bài 7.3 FSM có bộ đếm và datapath
- 7.3.1 Tách điều khiển và đường dữ liệu `[LT]`
- 7.3.2 FSM có định thời `[CODE]`
- 7.3.3 FSMD tính ước chung lớn nhất `[CODE]`
- 7.3.4 Viết bộ nhân tuần tự cộng - dịch `[BT]`

### Bài 7.4 Lab tổng hợp FSM
- 7.4.1 Phân tích yêu cầu đèn giao thông `[CODE]`
- 7.4.2 Testbench kiểm tra từng chuyển trạng thái `[CODE]`
- 7.4.3 Đèn giao thông trên mạch phụ DATA1 `[LAB]`

## Chương 8. Kiểu dữ liệu và tham số hóa
*14 giờ · cần trước: chương 7*

- **Sản phẩm:** Thư viện package dùng chung cho cả khóa
- **Điều kiện qua:** Tính có dấu đúng trong mọi phép trộn; module chạy với nhiều độ rộng

### Bài 8.1 Kiểu dữ liệu
- 8.1.1 logic, bit, giá trị X và Z `[LT]`
- 8.1.2 Mảng packed và unpacked `[CODE]`
- 8.1.3 typedef, enum, struct `[CODE]`
- 8.1.4 package và import `[CODE]`
- 8.1.5 Đóng gói một khung lệnh bằng struct `[BT]`

### Bài 8.2 Số có dấu
- 8.2.1 Quy tắc signed và unsigned `[LT]`
- 8.2.2 Mở rộng dấu và ép kiểu `[CODE]`
- 8.2.3 Dịch số học và so sánh có dấu `[CODE]`
- 8.2.4 Tìm lỗi dấu trong 5 đoạn code `[BT]`

### Bài 8.3 Tham số hóa
- 8.3.1 parameter, localparam, $clog2 `[CODE]`
- 8.3.2 generate for và if `[CODE]`
- 8.3.3 Kiểm tra tham số lúc elaboration `[CODE]`
- 8.3.4 Bộ cộng cây N đầu vào `[BT]`

### Bài 8.4 Interface và phong cách code
- 8.4.1 interface và modport `[CODE]`
- 8.4.2 Quy ước đặt tên, một file một module `[LT]`
- 8.4.3 Lint bằng Verilator `[CODE]`
- 8.4.4 Dọn sạch lint cho code các chương trước `[LAB]`

## Chương 9. Bộ nhớ và FIFO
*16 giờ · cần trước: chương 8*

- **Sản phẩm:** FIFO đồng bộ tham số hóa, có testbench
- **Điều kiện qua:** Suy ra đúng BRAM hoặc RAM phân tán theo ý muốn; FIFO đúng ở biên đầy và rỗng

### Bài 9.1 Suy luận bộ nhớ
- 9.1.1 RAM phân tán `[CODE]`
- 9.1.2 Block RAM một cổng và hai cổng `[CODE]`
- 9.1.3 Độ trễ đọc và chế độ ghi `[LT]`
- 9.1.4 ROM và nạp dữ liệu ban đầu `[CODE]`
- 9.1.5 Xem công cụ chọn loại RAM nào `[BT]`

### Bài 9.2 Dùng bộ nhớ
- 9.2.1 Bảng sin trong ROM `[CODE]`
- 9.2.2 Bộ đệm vòng `[CODE]`
- 9.2.3 Bộ đệm ping-pong `[CODE]`
- 9.2.4 Phát sóng sin ra PWM `[LAB]`

### Bài 9.3 FIFO đồng bộ
- 9.3.1 Con trỏ đọc, ghi, cờ đầy, rỗng `[LT]`
- 9.3.2 FIFO dùng RAM phân tán `[CODE]`
- 9.3.3 FIFO dùng BRAM có đọc trước `[CODE]`
- 9.3.4 Tính độ sâu FIFO `[LT]`
- 9.3.5 Bổ sung cờ gần đầy và gần rỗng `[BT]`

### Bài 9.4 Kiểm tra FIFO
- 9.4.1 Các trường hợp biên cần thử `[LT]`
- 9.4.2 Hàng đợi tối thiểu và testbench tự so sánh `[CODE]`
- 9.4.3 Tìm 3 lỗi cài sẵn trong FIFO `[LAB]`

## Chương 10. Bắt tay valid/ready và UART
*18 giờ · cần trước: chương 9*

- **Sản phẩm:** Dự án v2: bộ lệnh UART, PC đọc và ghi thanh ghi trên FPGA
- **Điều kiện qua:** Truyền vòng 1 triệu byte giữa PC và board không lỗi

### Bài 10.1 Giao thức valid/ready
- 10.1.1 Quy tắc bắt tay `[LT]`
- 10.1.2 Backpressure `[LT]`
- 10.1.3 Tầng pipeline có bắt tay `[CODE]`
- 10.1.4 Skid buffer `[CODE]`
- 10.1.5 Tìm vi phạm giao thức trên dạng sóng `[BT]`

### Bài 10.2 UART truyền
- 10.2.1 Khung UART và baud rate `[LT]`
- 10.2.2 Bộ tạo nhịp baud `[CODE]`
- 10.2.3 Bộ truyền `[CODE]`
- 10.2.4 Gửi chuỗi ký tự lên PC qua chân DATA `[LAB]`

### Bài 10.3 UART nhận
- 10.3.1 Lấy mẫu giữa bit và sai lệch clock `[LT]`
- 10.3.2 Bộ nhận 16 lần lấy mẫu `[CODE]`
- 10.3.3 Phát hiện lỗi khung `[CODE]`
- 10.3.4 Truyền vòng qua FIFO `[LAB]`

### Bài 10.4 SPI và I2C
- 10.4.1 Khung SPI và bốn chế độ `[LT]`
- 10.4.2 SPI master `[CODE]`
- 10.4.3 I2C: địa chỉ, ACK, open-drain `[LT]`
- 10.4.4 Mô phỏng SPI master với slave mẫu `[BT]`

### Bài 10.5 Lab lớn: bộ lệnh UART
- 10.5.1 Định dạng lệnh và kiểm tra lỗi `[LT]`
- 10.5.2 FSM giải mã lệnh `[CODE]`
- 10.5.3 Tập thanh ghi `[CODE]`
- 10.5.4 Script Python phía PC `[CODE]`
- 10.5.5 Điều khiển LED và PWM từ PC `[LAB]`

---

# PHẦN 3. KIỂM CHỨNG CỐT LÕI

## Chương 11. Testbench có cấu trúc
*16 giờ · cần trước: chương 10*

- **Sản phẩm:** Testbench tự kiểm tra cho UART, chạy hồi quy bằng một lệnh
- **Điều kiện qua:** Testbench tự báo PASS/FAIL, không cần nhìn dạng sóng

### Bài 11.1 Tư duy kiểm chứng
- 11.1.1 Thiết kế và kiểm chứng: hai góc nhìn `[LT]`
- 11.1.2 Từ đặc tả đến danh sách kiểm tra `[LT]`
- 11.1.3 Hộp đen và hộp trắng `[LT]`
- 11.1.4 Lập danh sách kiểm tra cho FIFO `[BT]`

### Bài 11.2 Ngôn ngữ cho testbench
- 11.2.1 initial, task, function automatic `[CODE]`
- 11.2.2 fork-join và wait `[CODE]`
- 11.2.3 Lịch mô phỏng và chạy đua `[LT]`
- 11.2.4 Clocking block `[CODE]`
- 11.2.5 Sửa testbench bị chạy đua `[BT]`

### Bài 11.3 Tự kiểm tra
- 11.3.1 Driver, monitor, scoreboard dạng đơn giản `[CODE]`
- 11.3.2 Mảng kết hợp và hàng đợi nâng cao `[CODE]`
- 11.3.3 Đọc ghi file, vector từ Python `[CODE]`
- 11.3.4 Scoreboard cho ALU `[BT]`

### Bài 11.4 Lab testbench UART
- 11.4.1 Mô hình UART phía đối diện `[CODE]`
- 11.4.2 Chèn lỗi khung và sai lệch baud `[CODE]`
- 11.4.3 Chạy hồi quy bằng một lệnh `[LAB]`

## Chương 12. Assertion
*14 giờ · cần trước: chương 11*

- **Sản phẩm:** Dự án v3: bộ lệnh UART có testbench và assertion dùng lại cho valid/ready, FIFO
- **Điều kiện qua:** Viết được property từ câu mô tả bằng lời và bắt được lỗi cài sẵn

### Bài 12.1 Assertion cơ bản
- 12.1.1 Assertion để làm gì, đặt ở đâu `[LT]`
- 12.1.2 Assertion tức thời `[CODE]`
- 12.1.3 Assertion đồng thời và disable iff `[CODE]`
- 12.1.4 Đổi 5 câu yêu cầu thành assertion `[BT]`

### Bài 12.2 Sequence và property
- 12.2.1 Toán tử suy ra và trễ chu kỳ `[CODE]`
- 12.2.2 $rose, $fell, $stable, $past `[CODE]`
- 12.2.3 Lặp và khoảng thời gian `[CODE]`
- 12.2.4 Assertion cho bắt tay valid/ready `[BT]`

### Bài 12.3 Dùng trong dự án
- 12.3.1 Gắn assertion bằng bind `[CODE]`
- 12.3.2 assume và cover `[LT]`
- 12.3.3 Kiểm chứng hình thức: giới thiệu `[LT]`
- 12.3.4 Chứng minh FIFO không tràn bằng SymbiYosys `[LAB]`
- 12.3.5 Bộ assertion cho FIFO chương 9 `[LAB]`

---

# PHẦN 4. TIMING, CDC VÀ DSP

## Chương 13. Ràng buộc và phân tích timing
*17 giờ · cần trước: chương 11*

- **Sản phẩm:** File XDC chuẩn cho EBAZ4205, bảng tính slack
- **Điều kiện qua:** Tính tay slack khớp báo cáo Vivado

### Bài 13.1 File XDC
- 13.1.1 Ràng buộc chân và chuẩn I/O `[CODE]`
- 13.1.2 create_clock, clock FCLK từ PS và clock sinh ra `[CODE]`
- 13.1.3 Thứ tự và phạm vi ràng buộc `[LT]`
- 13.1.4 Tìm lỗi trong một file XDC `[BT]`

### Bài 13.2 Phân tích timing tĩnh
- 13.2.1 Đường dữ liệu và đường clock `[LT]`
- 13.2.2 Setup slack và hold slack `[LT]`
- 13.2.3 Skew, jitter, uncertainty `[LT]`
- 13.2.4 Tính slack từng bước `[BT]`

### Bài 13.3 Đọc báo cáo
- 13.3.1 WNS, TNS, WHS `[LT]`
- 13.3.2 Trễ logic và trễ đi dây `[LT]`
- 13.3.3 Tìm 3 đường tệ nhất và nguyên nhân `[LAB]`

### Bài 13.4 Ràng buộc nâng cao
- 13.4.1 Input delay và output delay `[CODE]`
- 13.4.2 False path và multicycle `[CODE]`
- 13.4.3 Lạm dụng ngoại lệ: rủi ro `[LT]`
- 13.4.4 Ràng buộc cho SPI master `[BT]`
- 13.4.5 Cố ý ràng buộc sai và xem hậu quả trong báo cáo `[LAB]`

## Chương 14. Pipeline và đóng timing
*16 giờ · cần trước: chương 13*

- **Sản phẩm:** Khối nhân - cộng chạy 250 MHz sau implementation
- **Điều kiện qua:** Sửa được vi phạm setup mà không đổi chức năng

### Bài 14.1 Pipeline
- 14.1.1 Độ trễ và thông lượng `[LT]`
- 14.1.2 Cắt đường tổ hợp `[CODE]`
- 14.1.3 Cân bằng trễ dữ liệu và valid `[CODE]`
- 14.1.4 Pipeline cây cộng 16 đầu vào `[BT]`

### Bài 14.2 Pipeline có backpressure
- 14.2.1 Dừng toàn bộ và dừng từng tầng `[CODE]`
- 14.2.2 Đặt skid buffer `[CODE]`
- 14.2.3 Chi phí tài nguyên `[LT]`
- 14.2.4 Chứng minh không mất dữ liệu bằng testbench `[BT]`

### Bài 14.3 Kỹ thuật đóng timing
- 14.3.1 Fan-out và nhân bản thanh ghi `[LT]`
- 14.3.2 Retiming và chiến lược của công cụ `[LT]`
- 14.3.3 Bố trí vật lý và pblock `[LT]`
- 14.3.4 Đưa khối nhân - cộng lên 250 MHz `[LAB]`

### Bài 14.4 Chia sẻ tài nguyên
- 14.4.1 Đánh đổi diện tích và tốc độ `[LT]`
- 14.4.2 Dùng một bộ nhân cho nhiều kênh `[CODE]`
- 14.4.3 Bộ phân xử round-robin `[CODE]`
- 14.4.4 So sánh ba bản thiết kế `[BT]`

## Chương 15. Clock, reset và CDC
*24 giờ · cần trước: chương 14*

- **Sản phẩm:** FIFO bất đồng bộ dùng lại được
- **Điều kiện qua:** Phân loại và xử lý đúng mọi đường vượt miền clock; báo cáo CDC sạch

### Bài 15.1 Tạo clock
- 15.1.1 MMCM và PLL `[LT]`
- 15.1.2 Clocking Wizard `[CODE]`
- 15.1.3 Vì sao không chia clock bằng logic `[LT]`
- 15.1.4 Tạo ba clock từ FCLK và đo trên board `[LAB]`

### Bài 15.2 Reset đúng cách
- 15.2.1 Reset bridge `[CODE]`
- 15.2.2 Thứ tự nhả reset `[LT]`
- 15.2.3 Reset cho nhiều miền clock `[CODE]`
- 15.2.4 Tìm lỗi reset trong thiết kế mẫu `[BT]`

### Bài 15.3 CDC một bit
- 15.3.1 Metastability và MTBF `[LT]`
- 15.3.2 Đồng bộ mức và xung `[CODE]`
- 15.3.3 Bắt tay hai chiều `[CODE]`
- 15.3.4 Truyền xung từ clock nhanh sang chậm `[BT]`
- 15.3.5 Bỏ bộ đồng bộ và đếm lỗi trên board `[LAB]`

### Bài 15.4 CDC nhiều bit
- 15.4.1 Vì sao không đồng bộ từng bit `[LT]`
- 15.4.2 Mã Gray `[CODE]`
- 15.4.3 FIFO bất đồng bộ `[CODE]`
- 15.4.4 Kiểm chứng FIFO bất đồng bộ `[BT]`
- 15.4.5 So sánh FIFO dùng mã Gray và dùng mã nhị phân trên board `[LAB]`

### Bài 15.5 Ràng buộc và kiểm tra CDC
- 15.5.1 set_max_delay -datapath_only và ASYNC_REG `[CODE]`
- 15.5.2 Macro XPM CDC `[CODE]`
- 15.5.3 Đọc report_cdc `[LT]`
- 15.5.4 Hệ hai miền clock nối ra UART `[LAB]`

## Chương 16. Gỡ lỗi trên chip
*9 giờ · cần trước: chương 15*

- **Sản phẩm:** Quy trình gỡ lỗi và bản ghi ILA
- **Điều kiện qua:** Tìm ra lỗi cài sẵn chỉ xuất hiện trên board trong 4 giờ

### Bài 16.1 ILA nâng cao
- 16.1.1 Chèn ILA bằng mark_debug sau tổng hợp `[CODE]`
- 16.1.2 Điều kiện kích nâng cao và lưu mẫu có chọn lọc `[CODE]`
- 16.1.3 Quan sát UART bằng ILA `[LAB]`

### Bài 16.2 Quy trình gỡ lỗi
- 16.2.1 Mô phỏng đúng, board sai: nguyên nhân `[LT]`
- 16.2.2 Thu hẹp phạm vi lỗi `[LT]`
- 16.2.3 Bộ đếm lỗi và thanh ghi trạng thái `[CODE]`
- 16.2.4 Lập cây nguyên nhân cho 3 tình huống `[BT]`

### Bài 16.3 XADC
- 16.3.1 Khối XADC và dải điện áp `[LT]`
- 16.3.2 Đọc nhiệt độ chip `[CODE]`
- 16.3.3 Đọc điện áp nguồn nội và kênh phụ VAUX `[CODE]`
- 16.3.4 Gửi nhiệt độ và điện áp lên PC, kiểm tra bằng ILA `[LAB]`

## Chương 17. Fixed-point, DSP48 và FIR
*20 giờ · cần trước: chương 15*

- **Sản phẩm:** Dự án v4: NCO và FIR 200 MHz khớp từng bit với Python
- **Điều kiện qua:** Chọn được độ rộng bit và chứng minh bằng số liệu

### Bài 17.1 Số dấu phẩy tĩnh
- 17.1.1 Định dạng Q `[LT]`
- 17.1.2 Cộng, nhân và tăng trưởng bit `[CODE]`
- 17.1.3 Làm tròn và bão hòa `[CODE]`
- 17.1.4 Thư viện fixed-point có mô hình Python `[BT]`

### Bài 17.2 DSP48E1
- 17.2.1 Cấu trúc và thanh ghi trong khối `[LT]`
- 17.2.2 Viết code để suy ra DSP `[CODE]`
- 17.2.3 Nhân - tích lũy `[CODE]`
- 17.2.4 Đọc báo cáo DSP và sửa code `[BT]`

### Bài 17.3 Lọc FIR
- 17.3.1 Bộ lọc số trong 30 phút `[LT]`
- 17.3.2 Thiết kế hệ số bằng Python `[CODE]`
- 17.3.3 FIR dạng chuyển vị và systolic `[CODE]`
- 17.3.4 FIR đối xứng `[CODE]`
- 17.3.5 So sánh tài nguyên các cấu trúc trong giới hạn 80 DSP `[BT]`

### Bài 17.4 Tạo tín hiệu và nghiệm thu
- 17.4.1 NCO: bộ tích lũy pha và bảng sin `[CODE]`
- 17.4.2 So khớp từng bit với NumPy `[CODE]`
- 17.4.3 FIR 200 MHz với tín hiệu thử trên board `[LAB]`

---

# PHẦN 5. ZYNQ SOC

## Chương 18. Giao thức AXI
*14 giờ · cần trước: chương 16, 17*

- **Sản phẩm:** Slave AXI4-Lite và khối AXI4-Stream tự viết
- **Điều kiện qua:** Đọc dạng sóng AXI và chỉ ra vi phạm

### Bài 18.1 Tổng quan AXI
- 18.1.1 Năm kênh và quy tắc bắt tay `[LT]`
- 18.1.2 AXI4, AXI4-Lite, AXI4-Stream `[LT]`
- 18.1.3 Bản đồ địa chỉ `[LT]`
- 18.1.4 Đọc 4 giao dịch trên dạng sóng `[BT]`

### Bài 18.2 AXI4-Lite
- 18.2.1 Đường ghi `[CODE]`
- 18.2.2 Đường đọc `[CODE]`
- 18.2.3 WSTRB và mã phản hồi `[CODE]`
- 18.2.4 Slave 4 thanh ghi `[BT]`

### Bài 18.3 AXI4-Stream
- 18.3.1 TDATA, TVALID, TREADY, TLAST `[CODE]`
- 18.3.2 Bọc FIR thành khối stream `[CODE]`
- 18.3.3 TKEEP và TUSER `[LT]`
- 18.3.4 Bộ đếm gói tin `[BT]`

### Bài 18.4 AXI4 đầy đủ
- 18.4.1 Burst: độ dài, kích thước, kiểu `[LT]`
- 18.4.2 ID và giao dịch chồng nhau `[LT]`
- 18.4.3 Ranh giới 4 KB `[LT]`
- 18.4.4 Kiểm tra slave bằng AXI VIP `[LAB]`

## Chương 19. Kiến trúc PS và IP Integrator
*14 giờ · cần trước: chương 18*

- **Sản phẩm:** Hệ Zynq in ra UART, build bằng Tcl
- **Điều kiện qua:** Dựng lại cấu hình PS của EBAZ4205 từ đầu và giải thích từng lựa chọn

### Bài 19.1 Processing System
- 19.1.1 Hai lõi Cortex-A9, cache L1, L2 và OCM `[LT]`
- 19.1.2 Ngoại vi của PS và chân MIO, EMIO `[LT]`
- 19.1.3 Các cổng PS–PL: GP, HP, ACP `[LT]`
- 19.1.4 Bản đồ địa chỉ của Zynq `[LT]`
- 19.1.5 Chọn cổng PS–PL cho 4 ứng dụng `[BT]`

### Bài 19.2 Cấu hình PS cho EBAZ4205
- 19.2.1 Clock vào 33,333 MHz, clock CPU và FCLK `[LT]`
- 19.2.2 Tham số DDR3 từ mã chip và datasheet `[LT]`
- 19.2.3 UART1, SD, NAND, GPIO trên MIO `[CODE]`
- 19.2.4 Kiểm tra DDR3 `[LAB]`

### Bài 19.3 Block design
- 19.3.1 AXI Interconnect và SmartConnect `[LT]`
- 19.3.2 AXI GPIO cho LED `[CODE]`
- 19.3.3 Address Editor và file XSA `[LT]`
- 19.3.4 Block design dạng Tcl dựng lại bằng một lệnh `[LAB]`

### Bài 19.4 Chương trình đầu tiên
- 19.4.1 Platform, domain, application trong Vitis `[LT]`
- 19.4.2 Hello World qua J7 `[LAB]`
- 19.4.3 Gỡ lỗi từng bước qua JTAG `[LAB]`
- 19.4.4 So sánh CPU cứng Cortex-A9 và CPU mềm MicroBlaze `[BT]`

## Chương 20. Lập trình C bare-metal trên Cortex-A9
*16 giờ · cần trước: chương 19*

- **Sản phẩm:** Driver C tự viết cho GPIO, UART và XADC
- **Điều kiện qua:** Viết driver chỉ từ bảng thanh ghi trong UG585

### Bài 20.1 C cho phần cứng
- 20.1.1 Con trỏ và volatile `[CODE]`
- 20.1.2 Phép toán bit và mặt nạ `[CODE]`
- 20.1.3 Kiểu số nguyên cố định độ rộng `[CODE]`
- 20.1.4 Đặt, xóa, đọc trường bit `[BT]`

### Bài 20.2 Truy cập thanh ghi
- 20.2.1 Memory-mapped I/O và rào bộ nhớ `[LT]`
- 20.2.2 Xil_In32 và Xil_Out32 `[CODE]`
- 20.2.3 Driver của AMD và BSP `[LT]`
- 20.2.4 Nút S2 trên MIO20 điều khiển LED ở PL `[LAB]`

### Bài 20.3 Bộ nhớ và khởi động chương trình
- 20.3.1 Linker script, stack, heap, OCM và DDR `[LT]`
- 20.3.2 Từ reset đến main `[LT]`
- 20.3.3 Tối ưu của trình biên dịch `[LT]`
- 20.3.4 Đọc file map và disassembly `[BT]`

### Bài 20.4 Viết driver
- 20.4.1 Tổ chức file driver `[LT]`
- 20.4.2 Driver UART của PS có bộ đệm `[CODE]`
- 20.4.3 Driver XADC đọc nhiệt độ và điện áp nội `[CODE]`
- 20.4.4 Giao diện dòng lệnh qua UART `[LAB]`

## Chương 21. IP AXI tự viết
*18 giờ · cần trước: chương 18, 20*

- **Sản phẩm:** IP PWM và IP FIR có thanh ghi, driver, tài liệu
- **Điều kiện qua:** IP mới chạy đúng trong hệ Zynq và có testbench riêng

### Bài 21.1 Thiết kế bản đồ thanh ghi
- 21.1.1 Thanh ghi điều khiển, trạng thái, dữ liệu `[LT]`
- 21.1.2 Kiểu truy cập RW, RO, W1C `[LT]`
- 21.1.3 Sinh RTL và header C từ một nguồn `[CODE]`
- 21.1.4 Bản đồ thanh ghi cho PWM `[BT]`

### Bài 21.2 Đóng gói IP
- 21.2.1 IP Packager `[CODE]`
- 21.2.2 Giao diện, tham số và phiên bản `[LT]`
- 21.2.3 Đóng gói bằng Tcl `[CODE]`
- 21.2.4 IP PWM 8 kênh trong block design `[LAB]`

### Bài 21.3 Kiểm chứng IP
- 21.3.1 Testbench với AXI VIP `[CODE]`
- 21.3.2 Đối chiếu bản đồ thanh ghi `[CODE]`
- 21.3.3 Tìm lỗi trong slave AXI4-Lite mẫu `[BT]`

### Bài 21.4 Bộ tăng tốc FIR
- 21.4.1 Nối FIR với AXI4-Lite và AXI4-Stream `[CODE]`
- 21.4.2 Driver và API `[CODE]`
- 21.4.3 Đo chu kỳ, tính mức tăng tốc `[LT]`
- 21.4.4 So sánh FIR phần cứng và phần mềm `[LAB]`

## Chương 22. Ngắt và bộ định thời
*12 giờ · cần trước: chương 21*

- **Sản phẩm:** Hệ xử lý sự kiện bằng ngắt
- **Điều kiện qua:** Không mất sự kiện khi chạy tải nặng; đo được độ trễ ngắt

### Bài 22.1 Cơ chế ngắt
- 22.1.1 Thăm dò và ngắt `[LT]`
- 22.1.2 Bộ điều khiển ngắt GIC của Cortex-A9 `[LT]`
- 22.1.3 Ngắt từ PL qua IRQ_F2P; mức và cạnh `[LT]`
- 22.1.4 Vẽ dòng thời gian phục vụ ngắt `[BT]`

### Bài 22.2 Hàm phục vụ ngắt
- 22.2.1 Đăng ký và xác nhận ngắt `[CODE]`
- 22.2.2 Dữ liệu dùng chung và vùng tranh chấp `[LT]`
- 22.2.3 ISR ngắn, xử lý ở vòng lặp chính `[CODE]`
- 22.2.4 Sửa ISR gây mất dữ liệu `[BT]`

### Bài 22.3 Định thời và ngắt từ IP
- 22.3.1 Private Timer, Global Timer và TTC `[CODE]`
- 22.3.2 Đầu ra ngắt cho IP tự viết `[CODE]`
- 22.3.3 Độ trễ ngắt và dao động độ trễ `[LT]`
- 22.3.4 Lấy mẫu nhiệt độ đều đặn và nút S2 bằng ngắt `[LAB]`

## Chương 23. DMA, DDR3 và nhất quán cache
*20 giờ · cần trước: chương 22*

- **Sản phẩm:** Chuỗi thu dữ liệu: nguồn stream, DMA, cổng HP, DDR3, CPU
- **Điều kiện qua:** Thu liên tục không mất mẫu; giải thích băng thông đo được

### Bài 23.1 DDR3 và cổng HP
- 23.1.1 Nguyên lý DRAM: hàng, cột, bank, refresh `[LT]`
- 23.1.2 Bộ điều khiển DDR trong PS `[LT]`
- 23.1.3 Cổng HP và hàng đợi FIFO `[LT]`
- 23.1.4 Tính băng thông lý thuyết `[BT]`

### Bài 23.2 Nhất quán cache
- 23.2.1 Dữ liệu cũ khi CPU và DMA dùng chung bộ nhớ `[LT]`
- 23.2.2 Flush và invalidate `[CODE]`
- 23.2.3 Cổng ACP `[LT]`
- 23.2.4 Sửa lỗi đọc dữ liệu cũ `[BT]`

### Bài 23.3 AXI DMA
- 23.3.1 Kênh MM2S và S2MM `[LT]`
- 23.3.2 Chế độ thanh ghi trực tiếp `[CODE]`
- 23.3.3 Chế độ scatter-gather `[CODE]`
- 23.3.4 Hoàn tất bằng ngắt `[CODE]`
- 23.3.5 Truyền vòng qua FIR `[LAB]`

### Bài 23.4 Thu dữ liệu liên tục
- 23.4.1 Bộ đệm kép và độ sâu `[LT]`
- 23.4.2 Phát hiện tràn `[CODE]`
- 23.4.3 Băng thông thực đo `[LT]`
- 23.4.4 Thu mẫu NCO vào DDR3 không mất mẫu `[LAB]`

## Chương 24. Quá trình khởi động
*12 giờ · cần trước: chương 23*

- **Sản phẩm:** Dự án v5: hệ tự khởi động từ thẻ SD
- **Điều kiện qua:** Rút cáp JTAG, cấp nguồn lại, hệ tự chạy đúng

### Bài 24.1 Chuỗi khởi động của Zynq
- 24.1.1 BootROM và chân chọn chế độ `[LT]`
- 24.1.2 FSBL và khởi tạo PS `[LT]`
- 24.1.3 Nạp bitstream qua PCAP `[LT]`
- 24.1.4 Vẽ dòng thời gian từ cấp nguồn đến main `[BT]`

### Bài 24.2 Khởi động từ SD
- 24.2.1 Chuyển R2584 sang R2577 để chọn boot từ SD `[LAB]`
- 24.2.2 Tạo FSBL và BOOT.BIN `[CODE]`
- 24.2.3 Thông báo gỡ lỗi của FSBL `[CODE]`
- 24.2.4 Hệ v5 tự khởi động `[LAB]`

### Bài 24.3 Bộ nhớ NAND
- 24.3.1 Tổ chức page, block, ECC và khối hỏng `[LT]`
- 24.3.2 Khôi phục NAND từ bản sao lưu ở chương 3 `[LAB]`
- 24.3.3 Ghi ảnh khởi động vào NAND `[LAB]`
- 24.3.4 Lập quy trình cứu board không khởi động `[BT]`

---

# PHẦN 6. KIỂM CHỨNG NÂNG CAO VÀ VHDL

## Chương 25. Lập trình hướng đối tượng và ngẫu nhiên có ràng buộc
*18 giờ · cần trước: chương 12*

- **Sản phẩm:** Môi trường kiểm chứng theo lớp cho FIFO
- **Điều kiện qua:** Môi trường tìm ra lỗi mà test viết tay bỏ sót

### Bài 25.1 Lớp trong SystemVerilog
- 25.1.1 class, đối tượng, hàm tạo `[CODE]`
- 25.1.2 Kế thừa và đa hình `[CODE]`
- 25.1.3 Handle và sao chép `[CODE]`
- 25.1.4 Lớp giao dịch cho UART `[BT]`

### Bài 25.2 Ngẫu nhiên có ràng buộc
- 25.2.1 rand, constraint, randomize `[CODE]`
- 25.2.2 Phân bố và ràng buộc có điều kiện `[CODE]`
- 25.2.3 Seed và tái hiện lỗi `[LT]`
- 25.2.4 Sinh giao dịch có địa chỉ hợp lệ `[BT]`

### Bài 25.3 Kiến trúc môi trường
- 25.3.1 Generator, driver, monitor, scoreboard `[LT]`
- 25.3.2 Truyền dữ liệu bằng mailbox `[CODE]`
- 25.3.3 Virtual interface `[CODE]`
- 25.3.4 Kết thúc test đúng lúc `[LT]`
- 25.3.5 Vẽ luồng dữ liệu của môi trường `[BT]`

### Bài 25.4 Lab môi trường FIFO
- 25.4.1 Dựng môi trường `[CODE]`
- 25.4.2 Thêm backpressure ngẫu nhiên `[CODE]`
- 25.4.3 Tìm lỗi trong 3 bản FIFO hỏng `[LAB]`

## Chương 26. Độ bao phủ và kế hoạch kiểm chứng
*12 giờ · cần trước: chương 25*

- **Sản phẩm:** Báo cáo coverage và kế hoạch kiểm chứng của UART
- **Điều kiện qua:** Giải thích được từng điểm chưa phủ

### Bài 26.1 Độ bao phủ code
- 26.1.1 Dòng, nhánh, toggle, FSM `[LT]`
- 26.1.2 Vì sao 100% vẫn có thể còn lỗi `[LT]`
- 26.1.3 Đo coverage trong trình mô phỏng Vivado `[LAB]`

### Bài 26.2 Độ bao phủ chức năng
- 26.2.1 covergroup, coverpoint, bins `[CODE]`
- 26.2.2 cross và ignore_bins `[CODE]`
- 26.2.3 Gắn coverage vào monitor `[CODE]`
- 26.2.4 Viết covergroup cho FIFO `[BT]`

### Bài 26.3 Kế hoạch kiểm chứng
- 26.3.1 Bảng yêu cầu - test - coverage `[LT]`
- 26.3.2 Tiêu chí dừng `[LT]`
- 26.3.3 Kiểm thử đột biến `[LT]`
- 26.3.4 Đóng coverage cho UART `[LAB]`

## Chương 27. Nhập môn UVM và tự động hóa
*24 giờ · cần trước: chương 26, 21*

- **Sản phẩm:** Dự án v6: môi trường UVM cho UART và IP AXI4-Lite; hồi quy bằng một lệnh
- **Điều kiện qua:** Đọc được môi trường UVM lạ và thêm một test mới

### Bài 27.1 Khung UVM
- 27.1.1 UVM giải quyết vấn đề gì `[LT]`
- 27.1.2 Component, object, factory `[LT]`
- 27.1.3 Các phase `[LT]`
- 27.1.4 Test UVM tối thiểu `[CODE]`
- 27.1.5 Chạy UVM trong trình mô phỏng Vivado `[LAB]`

### Bài 27.2 Agent và sequence
- 27.2.1 Sequence item `[CODE]`
- 27.2.2 Sequencer và driver `[CODE]`
- 27.2.3 Monitor và analysis port `[CODE]`
- 27.2.4 Viết sequence cho chuỗi byte `[BT]`

### Bài 27.3 Môi trường hoàn chỉnh
- 27.3.1 Scoreboard `[CODE]`
- 27.3.2 uvm_config_db `[CODE]`
- 27.3.3 Coverage collector `[CODE]`
- 27.3.4 Môi trường UVM cho UART `[LAB]`
- 27.3.5 Agent AXI4-Lite cho IP PWM `[LAB]`

### Bài 27.4 Tự động hóa
- 27.4.1 Script chạy nhiều test, nhiều seed `[CODE]`
- 27.4.2 cocotb: kiểm chứng bằng Python `[CODE]`
- 27.4.3 Tích hợp liên tục với Git `[LT]`
- 27.4.4 Hồi quy toàn bộ khối RTL đã viết `[LAB]`

## Chương 28. VHDL cho người biết SystemVerilog
*16 giờ · cần trước: chương 17*

- **Sản phẩm:** Project hai ngôn ngữ chạy trên board
- **Điều kiện qua:** Đọc, sửa và ghép được module VHDL lạ

### Bài 28.1 Cú pháp cốt lõi
- 28.1.1 Entity, architecture, port `[CODE]`
- 28.1.2 std_logic, numeric_std, ép kiểu `[CODE]`
- 28.1.3 Process, signal và variable `[CODE]`
- 28.1.4 Dịch bộ đếm và mux sang VHDL `[BT]`

### Bài 28.2 Viết khối thực tế
- 28.2.1 FSM trong VHDL `[CODE]`
- 28.2.2 Generic và generate `[CODE]`
- 28.2.3 Package và record `[CODE]`
- 28.2.4 UART truyền bằng VHDL `[BT]`

### Bài 28.3 Ghép hai ngôn ngữ
- 28.3.1 Bảng tương đương hai ngôn ngữ `[LT]`
- 28.3.2 Gọi VHDL từ SystemVerilog và ngược lại `[CODE]`
- 28.3.3 Testbench VHDL cơ bản `[CODE]`
- 28.3.4 Bộ lệnh UART dùng cả hai ngôn ngữ `[LAB]`

---

# PHẦN 7. HỆ ĐIỀU HÀNH VÀ MẠNG

## Chương 29. FreeRTOS trên Cortex-A9
*12 giờ · cần trước: chương 23*

- **Sản phẩm:** Ứng dụng đa tác vụ điều khiển hệ thống
- **Điều kiện qua:** Hệ chạy 24 giờ không treo, có số liệu stack và CPU

### Bài 29.1 Tác vụ và lập lịch
- 29.1.1 Hệ điều hành thời gian thực và phạm vi dùng `[LT]`
- 29.1.2 Tạo tác vụ, mức ưu tiên `[CODE]`
- 29.1.3 Chuyển ngữ cảnh và nhịp hệ thống `[LT]`
- 29.1.4 Ba tác vụ LED, UART, nhiệt độ `[LAB]`

### Bài 29.2 Đồng bộ và trao đổi
- 29.2.1 Hàng đợi `[CODE]`
- 29.2.2 Semaphore và mutex `[CODE]`
- 29.2.3 Đảo ưu tiên và khóa chết `[LT]`
- 29.2.4 Sửa chương trình bị khóa chết `[BT]`

### Bài 29.3 Ngắt và độ bền
- 29.3.1 Hàm RTOS gọi từ ISR `[CODE]`
- 29.3.2 Theo dõi stack và heap `[CODE]`
- 29.3.3 Watchdog của PS `[CODE]`
- 29.3.4 Chạy bền và ghi nhật ký `[LAB]`

## Chương 30. Ethernet qua EMIO và lwIP
*16 giờ · cần trước: chương 29*

- **Sản phẩm:** Board truyền dữ liệu về PC qua mạng
- **Điều kiện qua:** Đo được thông lượng và tỷ lệ mất gói, giải thích giới hạn

### Bài 30.1 Đường mạng của EBAZ4205
- 30.1.1 Khung Ethernet, MAC và PHY `[LT]`
- 30.1.2 GEM0, EMIO và chuyển GMII sang MII 4 bit `[LT]`
- 30.1.3 Clock 25 MHz của PHY và MDIO `[LT]`
- 30.1.4 Kết nối PL và ràng buộc chân cho IP101GA `[CODE]`
- 30.1.5 Kiểm tra liên kết và thanh ghi PHY `[LAB]`

### Bài 30.2 Giao thức mạng
- 30.2.1 IP, ARP, ICMP `[LT]`
- 30.2.2 So sánh UDP và TCP `[LT]`
- 30.2.3 Bắt gói bằng Wireshark `[LT]`
- 30.2.4 Phân tích một bản ghi gói tin `[BT]`

### Bài 30.3 lwIP
- 30.3.1 Khởi tạo và cấp địa chỉ `[CODE]`
- 30.3.2 Máy chủ TCP nhận lệnh `[CODE]`
- 30.3.3 Gửi dữ liệu qua UDP `[CODE]`
- 30.3.4 Điều chỉnh bộ đệm lwIP `[BT]`

### Bài 30.4 Truyền dữ liệu đo
- 30.4.1 Định dạng gói có số thứ tự `[CODE]`
- 30.4.2 Chương trình Python nhận và vẽ `[CODE]`
- 30.4.3 Đo thông lượng và mất gói `[LAB]`

## Chương 31. Linux nhúng
*20 giờ · cần trước: chương 24, 30*

- **Sản phẩm:** Ảnh Linux tự build, khởi động từ SD, có mạng
- **Điều kiện qua:** Build lại toàn bộ ảnh từ Git và đăng nhập được qua SSH

### Bài 31.1 Thành phần của hệ Linux
- 31.1.1 U-Boot, kernel, device tree, rootfs `[LT]`
- 31.1.2 Không gian người dùng và không gian nhân `[LT]`
- 31.1.3 So sánh Buildroot, Yocto và PetaLinux `[LT]`
- 31.1.4 Đọc nhật ký khởi động và chỉ ra từng giai đoạn `[BT]`

### Bài 31.2 Device tree
- 31.2.1 Nút, thuộc tính, compatible `[LT]`
- 31.2.2 File zynq-ebaz4205.dts trong kernel chính thức `[CODE]`
- 31.2.3 Thêm nút cho IP trong PL `[CODE]`
- 31.2.4 Tìm lỗi trong 3 device tree `[BT]`

### Bài 31.3 Build bằng Buildroot
- 31.3.1 Cấu hình cho Cortex-A9 `[CODE]`
- 31.3.2 U-Boot nạp bitstream và kernel `[CODE]`
- 31.3.3 Phân vùng thẻ SD `[CODE]`
- 31.3.4 Khởi động Linux tự build `[LAB]`

### Bài 31.4 Vận hành
- 31.4.1 Nạp PL từ Linux bằng FPGA Manager `[CODE]`
- 31.4.2 Mạng và SSH `[LAB]`
- 31.4.3 Dịch chéo và gỡ lỗi từ xa bằng gdbserver `[CODE]`
- 31.4.4 Chương trình tự chạy khi khởi động `[LAB]`

## Chương 32. Driver Linux cho IP tự viết
*18 giờ · cần trước: chương 31*

- **Sản phẩm:** Dự án v7: ứng dụng Linux đọc dữ liệu từ PL và gửi qua mạng
- **Điều kiện qua:** Nạp, gỡ driver 100 lần không lỗi; thu DMA không mất mẫu

### Bài 32.1 Truy cập từ không gian người dùng
- 32.1.1 /dev/mem và rủi ro `[LT]`
- 32.1.2 UIO: ánh xạ thanh ghi và chờ ngắt `[CODE]`
- 32.1.3 Điều khiển IP PWM qua UIO `[LAB]`

### Bài 32.2 Kernel module
- 32.2.1 Module tối thiểu `[CODE]`
- 32.2.2 Platform driver và device tree `[CODE]`
- 32.2.3 Character device: read, write, ioctl `[CODE]`
- 32.2.4 Tìm lỗi trong một driver mẫu `[BT]`

### Bài 32.3 Ngắt và DMA trong Linux
- 32.3.1 Ngắt, hàng đợi chờ và đồng bộ `[CODE]`
- 32.3.2 DMA Engine và bộ đệm nhất quán `[CODE]`
- 32.3.3 mmap không sao chép `[CODE]`
- 32.3.4 Độ trễ Linux so với bare-metal `[BT]`
- 32.3.5 Truyền mẫu từ PL đến PC qua mạng `[LAB]`

---

# PHẦN 8. XỬ LÝ PHỔ VÀ ĐỒ ÁN

## Chương 33. FFT và chuỗi xử lý phổ
*20 giờ · cần trước: chương 17, 23*

- **Sản phẩm:** Chuỗi cửa sổ, FFT, công suất chạy trong mô phỏng và thu qua DMA
- **Điều kiện qua:** Sai số so với NumPy nằm trong mức đã tính trước; nhận đúng tần số của tín hiệu thử

### Bài 33.1 DFT và FFT
- 33.1.1 DFT và ý nghĩa của vạch phổ `[LT]`
- 33.1.2 Thuật toán radix-2 và phép bướm `[LT]`
- 33.1.3 Mô hình FFT dấu phẩy tĩnh bằng Python `[CODE]`
- 33.1.4 Khối phép bướm dùng DSP48 `[CODE]`
- 33.1.5 Tính tay DFT 8 điểm `[BT]`

### Bài 33.2 FFT trên FPGA
- 33.2.1 FFT cho người thiết kế phần cứng `[LT]`
- 33.2.2 Cửa sổ và rò phổ `[LT]`
- 33.2.3 Cấu hình IP FFT: scaling, thứ tự ra `[CODE]`
- 33.2.4 So với NumPy `[CODE]`
- 33.2.5 Chọn số điểm và độ rộng bit `[BT]`

### Bài 33.3 Chuỗi xử lý phổ
- 33.3.1 Nguồn thử NCO, dữ liệu phát lại từ DDR3 và kênh VAUX `[CODE]`
- 33.3.2 Lọc và giảm tốc độ lấy mẫu `[CODE]`
- 33.3.3 Cửa sổ, FFT, tính công suất `[CODE]`
- 33.3.4 Trung bình phổ `[CODE]`
- 33.3.5 Kiểm chứng chuỗi bằng mô phỏng `[LAB]`
- 33.3.6 Thu phổ của NCO qua DMA và vẽ trên PC `[LAB]`

## Chương 34. Tối ưu và đóng gói sản phẩm
*11 giờ · cần trước: chương 32*

- **Sản phẩm:** Bản phát hành có số phiên bản, build tái lập
- **Điều kiện qua:** Người khác build lại từ Git và chạy được chỉ với README

### Bài 34.1 Tối ưu hệ thống
- 34.1.1 Nút thắt: CPU, bus hay bộ nhớ `[LT]`
- 34.1.2 Bộ đếm hiệu năng trong PL và PMU của ARM `[CODE]`
- 34.1.3 Tiết kiệm tài nguyên khi chip gần đầy `[LT]`
- 34.1.4 Tối ưu một SoC mẫu `[BT]`

### Bài 34.2 Công suất và nhiệt
- 34.2.1 Công suất tĩnh và động `[LT]`
- 34.2.2 Báo cáo công suất và nhiệt độ thực `[LAB]`
- 34.2.3 Các cách giảm công suất `[LT]`
- 34.2.4 Ước lượng cho 3 cấu hình `[BT]`

### Bài 34.3 Phát hành
- 34.3.1 Số phiên bản và mã build trong thanh ghi `[CODE]`
- 34.3.2 Build tái lập từ Git `[CODE]`
- 34.3.3 Khởi động an toàn trên Zynq `[LT]`
- 34.3.4 Danh sách kiểm tra trước phát hành `[BT]`

## Chương 35. Thiết kế đồ án: máy phân tích phổ
*8 giờ · cần trước: chương 33, 34*

- **Sản phẩm:** Tài liệu thiết kế, ngân sách tài nguyên, kế hoạch kiểm chứng
- **Điều kiện qua:** Mỗi yêu cầu đều đo được và có cách kiểm tra; ngân sách tài nguyên dựa trên báo cáo tổng hợp thật

### Bài 35.1 Yêu cầu và kiến trúc
- 35.1.1 Viết yêu cầu đo được `[LT]`
- 35.1.2 Chia việc giữa phần cứng và phần mềm `[LT]`
- 35.1.3 Ngân sách tài nguyên, clock, băng thông `[LT]`
- 35.1.4 Viết tài liệu thiết kế `[BT]`

### Bài 35.2 Kế hoạch
- 35.2.1 Thứ tự tích hợp và mốc `[LT]`
- 35.2.2 Rủi ro và phương án dự phòng `[LT]`
- 35.2.3 Bảng kế hoạch kiểm chứng `[BT]`

## Chương 36. Tích hợp, nghiệm thu và báo cáo
*30 giờ · cần trước: chương 35*

- **Sản phẩm:** Dự án v8: máy phân tích phổ hoàn chỉnh, báo cáo, kho Git
- **Điều kiện qua:** Đạt mọi yêu cầu đã viết ở chương 35; trình bày được trong 15 phút

### Bài 36.1 Tích hợp
- 36.1.1 Ghép chuỗi phổ với DMA và DDR3 `[LAB]`
- 36.1.2 Phần mềm Linux, driver và mạng `[LAB]`
- 36.1.3 Giao diện hiển thị trên PC `[CODE]`
- 36.1.4 Đóng timing toàn hệ `[LAB]`

### Bài 36.2 Nghiệm thu
- 36.2.1 Phương pháp đo và sai số `[LT]`
- 36.2.2 Đo độ chính xác tần số và biên độ `[LAB]`
- 36.2.3 Đo nhiễu nền và dải động `[LAB]`
- 36.2.4 Chạy bền 24 giờ `[LAB]`
- 36.2.5 Bảng yêu cầu - kết quả `[BT]`

### Bài 36.3 Hồ sơ
- 36.3.1 Báo cáo kỹ thuật 10 trang `[LT]`
- 36.3.2 README và sơ đồ khối `[LT]`
- 36.3.3 Trình bày trước hội đồng `[LT]`
- 36.3.4 Tự phản biện thiết kế `[BT]`

### Bài 36.4 Phỏng vấn và bước tiếp
- 36.4.1 Bộ câu hỏi phỏng vấn FPGA `[BT]`
- 36.4.2 Bài thiết kế trong 45 phút `[BT]`
- 36.4.3 Hướng mở rộng: GNSS, radar, mật mã `[LT]`
- 36.4.4 Chọn hướng và lập kế hoạch `[BT]`

---

# CHƯƠNG TỰ CHỌN

Không bắt buộc cho đồ án. Học khi đã qua các chương cần trước.

## Chương T1. High-Level Synthesis
*14 giờ · cần trước: chương 21*

- **Sản phẩm:** IP viết bằng C++ và bảng so sánh với RTL
- **Điều kiện qua:** Đọc báo cáo HLS và điều chỉnh để đạt II = 1

### Bài T1.1 Từ C++ đến RTL
- T1.1.1 HLS làm gì và không làm gì `[LT]`
- T1.1.2 Lập lịch, độ trễ, II `[LT]`
- T1.1.3 C simulation và co-simulation `[CODE]`
- T1.1.4 Khối nhân vector đầu tiên `[LAB]`

### Bài T1.2 Tối ưu bằng pragma
- T1.2.1 Pipeline và unroll `[CODE]`
- T1.2.2 Array partition `[CODE]`
- T1.2.3 Dataflow `[CODE]`
- T1.2.4 Kiểu ap_fixed `[CODE]`
- T1.2.5 Đưa FIR về II = 1 `[BT]`

### Bài T1.3 Tích hợp
- T1.3.1 Giao diện AXI `[CODE]`
- T1.3.2 Đưa IP HLS vào block design `[CODE]`
- T1.3.3 Khi nào chọn HLS, khi nào chọn RTL `[LT]`
- T1.3.4 So sánh FIR viết bằng HLS và RTL `[LAB]`

## Chương T2. Bộ tăng tốc mật mã AES và SHA-256
*20 giờ · cần trước: chương 21, 23*

- **Sản phẩm:** IP AES-128 và SHA-256 qua AXI, có driver
- **Điều kiện qua:** Khớp toàn bộ vector chuẩn của NIST đã chọn; báo cáo thông lượng và tài nguyên

### Bài T2.1 AES-128
- T2.1.1 Trường GF(2⁸) và các bước của một vòng `[LT]`
- T2.1.2 S-box bằng LUT và bằng BRAM `[CODE]`
- T2.1.3 Mở rộng khóa `[CODE]`
- T2.1.4 Kiến trúc lặp và kiến trúc pipeline `[LT]`
- T2.1.5 Lõi AES lặp khớp vector FIPS 197 `[LAB]`

### Bài T2.2 SHA-256
- T2.2.1 Đệm thông điệp và lịch thông điệp `[LT]`
- T2.2.2 Đường dữ liệu 64 vòng `[CODE]`
- T2.2.3 Đường tới hạn và cách rút ngắn `[LT]`
- T2.2.4 Kiểm chứng với hashlib của Python `[BT]`

### Bài T2.3 Chế độ hoạt động và tích hợp
- T2.3.1 Chế độ CTR và GCM `[LT]`
- T2.3.2 AES-CTR qua AXI4-Stream và DMA `[CODE]`
- T2.3.3 So sánh thông lượng với phần mềm trên Cortex-A9 `[LAB]`

### Bài T2.4 An toàn cài đặt
- T2.4.1 Khóa trong thanh ghi và quyền đọc `[LT]`
- T2.4.2 Kênh kề: thời gian và công suất `[LT]`
- T2.4.3 Đánh giá điểm yếu của lõi đã viết `[BT]`

## Chương T3. Cấu hình lại từng phần (DFX)
*4 giờ · cần trước: chương 21, T2*

- **Sản phẩm:** Hệ đổi được bộ tăng tốc khi đang chạy
- **Điều kiện qua:** Đổi khối 100 lần không treo

### Bài T3.1 Cấu hình lại từng phần
- T3.1.1 Vùng tĩnh, vùng động và tách giao diện `[LT]`
- T3.1.2 Luồng DFX trong Vivado `[CODE]`
- T3.1.3 Đổi FIR và AES khi hệ đang chạy `[LAB]`

---

# PHỤ LỤC

## A. Đối chiếu số chương với bản 2

Chương không có trong bảng thì giữ nguyên số.

| Bản 2 | Bản 3 | Tên chương |
|---|---|---|
| 16 | 13 | Ràng buộc và phân tích timing |
| 17 | 14 | Pipeline và đóng timing |
| 18 | 15 | Clock, reset và CDC |
| 19 | 16 | Gỡ lỗi trên chip |
| 20 | 17 | Fixed-point, DSP48 và FIR |
| 22 | 18 | Giao thức AXI |
| 23 | 19 | Kiến trúc PS và IP Integrator |
| 24 | 20 | Lập trình C bare-metal trên Cortex-A9 |
| 25 | 21 | IP AXI tự viết |
| 26 | 22 | Ngắt và bộ định thời |
| 27 | 23 | DMA, DDR3 và nhất quán cache |
| 28 | 24 | Quá trình khởi động |
| 13 | 25 | Lập trình hướng đối tượng và ngẫu nhiên có ràng buộc |
| 14 | 26 | Độ bao phủ và kế hoạch kiểm chứng |
| 15 | 27 | Nhập môn UVM và tự động hóa |
| 21 | 28 | VHDL cho người biết SystemVerilog |
| 36.2, 36.3 và phần mới | 33 | FFT và chuỗi xử lý phổ |
| 35 | 34 | Tối ưu và đóng gói sản phẩm |
| 36 | 35 | Thiết kế đồ án: máy phân tích phổ |
| 37 | 36 | Tích hợp, nghiệm thu và báo cáo |
| 33 | T1 | High-Level Synthesis |
| 34 | T2 | Bộ tăng tốc mật mã AES và SHA-256 |
| 35.3 | T3 | Cấu hình lại từng phần (DFX) |

## B. Nguồn về board

1. xjtuecho/EBAZ4205: https://github.com/xjtuecho/EBAZ4205 (README, XDC, sơ đồ mạch; do cộng đồng duy trì)
2. Linux kernel, `zynq-ebaz4205.dts`: https://sources.debian.org/src/linux/6.17.8-1/arch/arm/boot/dts/xilinx/zynq-ebaz4205.dts
3. Tài liệu của AMD: UG585 (Zynq-7000 TRM), DS187 (thông số Z-7010/7020), UG865 (chân và vỏ chip)

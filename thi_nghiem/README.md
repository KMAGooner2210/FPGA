# Thí nghiệm kiểm chứng

Các thử nghiệm ngắn để biết chắc công cụ và số liệu trước khi đưa vào giáo trình.

| Thư mục | Câu hỏi | Kết quả với Vivado 2025.2 |
|---|---|---|
| [uvm_xsim](uvm_xsim/) | XSim có chạy được assertion, covergroup và UVM 1.2 không? | Có; assertion bắt đúng lỗi cài sẵn |
| [timing_dsp](timing_dsp/) | XC7Z010 có chạy được khối nhân – cộng 250 MHz và FIR 200 MHz không? | Có; dư 2,313 ns và 2,650 ns, FIR 32 hệ số dùng 32 DSP |

Hai số timing đo riêng từng khối (out-of-context), chưa tính phần còn lại của hệ thống.

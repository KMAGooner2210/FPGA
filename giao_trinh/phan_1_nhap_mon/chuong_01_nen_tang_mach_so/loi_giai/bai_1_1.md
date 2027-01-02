# Lời giải bài 1.1 Hệ đếm và số nhị phân

[Về bài 1.1](../bai_1_1_he_dem_va_so_nhi_phan.md)

Chỉ xem sau khi đã tự làm và đối chiếu với mục **Đáp số**.

## Câu hỏi khởi động bài 1.1

Chữ số 5 đóng góp 500, vì trọng số của hàng trăm là 10² = 100.

## Luyện nhanh

**1.1.1**

- a) Không bảo đảm là 0 hay 1. Điện áp 1,1 V nằm giữa 0,8 V và 2,0 V, tức là trong vùng không xác định.
- b) 2^6 = 64 mẫu. Bit cao nhất là bit 5, vì đánh số bắt đầu từ 0.
- c) 3 = 0000_0011. Nối ngược thì bit 0 và bit 1 đến vị trí 7 và 6: 1100_0000 = 128 + 64 = 192.

**1.1.2**

- a) 0x3C = 0011_1100 = 32 + 16 + 8 + 4 = 60.
- b) 77 = 64 + 8 + 4 + 1 = 0100_1101.
- c) 201 giá trị; 2^7 = 128 chưa đủ, 2^8 = 256 đủ: 8 bit.

**1.1.3**

- a) 0xE0 = 224; MSB bằng 1 nên giá trị là 224 − 256 = −32.
- b) 1111_1111 = 0xFF.
- c) −2^5 đến 2^5 − 1, tức −32 đến 31.

**1.1.4**

- a) 80 + 80 = 160: kết quả 0xA0, C = 0. Hai số dương cho kết quả có MSB bằng 1 nên V = 1.
- b) 255 + 1 = 256: kết quả 0x00, C = 1. Theo nghĩa có dấu, −1 + 1 = 0 nên V = 0.
- c) 0x10 + 0xDF + 1 = 0xF0, C = 0, tức là phải mượn vì 16 < 32.

**1.1.5**

- a) Bit dấu của 0x85 bằng 1: 0xFF85.
- b) 0x0085.
- c) 10 + ⌈log₂ 5⌉ = 10 + 3 = 13 bit.

## Thực hành 1.1.6

| Phép cộng | Kết quả hex | Không dấu | Có dấu | C | V |
|---|---|---|---|---|---|
| 0x10 + 0x20 | 0x30 | 48, đúng | 48, đúng | 0 | 0 |
| 0xF0 + 0x20 | 0x10 | 16, sai (thật: 272) | 16, đúng | 1 | 0 |
| 0x64 + 0x32 | 0x96 | 150, đúng | −106, sai (thật: 150) | 0 | 1 |
| 0x80 + 0x90 | 0x10 | 16, sai (thật: 272) | 16, sai (thật: −240) | 1 | 1 |
| 0x7F + 0x01 | 0x80 | 128, đúng | −128, sai (thật: 128) | 0 | 1 |

Ví dụ cho bước 3: 0xFF + 0x02 có C = 1, V = 0; 0x70 + 0x20 có C = 0, V = 1.

1. Mạch chỉ tạo ra một mẫu bit. Có dấu hay không dấu là cách người đọc hiểu mẫu đó.
2. Hai phép 0x10 + 0x20 và 0x80 + 0x90 vẫn đúng, vì ở đó C tình cờ bằng V. Nếu chỉ thử hai phép này, mạch hỏng vẫn được coi là đúng.
3. Tương đương. Trong Bảng 1.13, hai dòng tràn đúng là hai dòng có hai bit dấu giống nhau và dấu kết quả khác. Cũng chỉ ở hai dòng đó, c(n) khác c(n−1).

## Bài tập 1.1.7

### 1.1.7.1 Bài tập cơ bản

**a)** 183 − 128 = 55; 55 − 32 = 23; 23 − 16 = 7; 7 = 4 + 2 + 1. Các bit 7, 5, 4, 2, 1, 0 bằng 1: 1011_0111 = 0xB7.

**b)** MSB bằng 1 nên giá trị là 183 − 256 = −73.

**c)** 100 = 0110_0100. Đảo bit: 1001_1011. Cộng 1: 1001_1100 = 0x9C. Bit dấu là 1 nên phần mở rộng gồm tám bit 1: 0xFF9C.

**d)** 2 → 0010, F → 1111, 4 → 0100: 10_1111_0100. Giá trị: 2·256 + 15·16 + 4 = 756.

**e)** Không dấu: 0 đến 2^10 − 1 = 1023. Có dấu: −2^9 đến 2^9 − 1, tức −512 đến 511.

**f)** 1 ms ứng với 50 000 000 / 1000 = 50 000 chu kỳ. 2^15 = 32 768 chưa đủ, 2^16 = 65 536 đủ: 16 bit.

### 1.1.7.2 Bài tập vận dụng

**a)** Tính kết quả 8 bit trước, sau đó xét C và V riêng.

| Phép tính | Tính toán | Kết quả | C | V | Hiểu có dấu |
|---|---|---|---|---|---|
| 0x64 + 0x1B | 100 + 27 = 127 | 0x7F | 0 | 0 | 127, đúng |
| 0x80 + 0xFF | 128 + 255 = 383 = 256 + 127 | 0x7F | 1 | 1 | −128 − 1 = −129, tràn |
| 0x7F + 0x01 | 127 + 1 = 128 | 0x80 | 0 | 1 | 127 + 1 → −128, tràn |
| 0x30 − 0x50 | 0x30 + 0xAF + 1 = 0xE0 | 0xE0 | 0 | 0 | 48 − 80 = −32, đúng |
| 0x70 − 0xA0 | 0x70 + 0x5F + 1 = 0xD0 | 0xD0 | 0 | 1 | 112 − (−96) = 208 → −48, tràn |

Ở hai phép trừ, C = 0 nghĩa là phải mượn, vì số bị trừ nhỏ hơn số trừ theo nghĩa không dấu.

**b)** Theo (1.9): 8 + ⌈log₂ 16⌉ = 12 bit. Kiểm tra lại: tổng nằm từ 16 · (−128) = −2048 đến 16 · 127 = 2032, vừa trong miền −2048 đến 2047 của số 12 bit có dấu.

**c)** LED sáng ở mức 0. Đỏ sáng nên bit 1 bằng 0, xanh tắt nên bit 0 bằng 1: `2'b01`.

**d)** 0x95 = 1001_0101 = 149. Bit 2 bị đọc thành 0 nên còn 1001_0001 = 145, lệch 2^2 = 4.

**Sai lầm thường gặp.** Kết luận có tràn chỉ vì C = 1; viết `2'b10` ở câu c vì nghĩ bit 1 là sáng.

### 1.1.7.3 Bài tập nâng cao

**Bài 1**

**a)** Với nhiệt độ −10, tổng đúng là 490 nhưng mạch cho 746, lệch 256 = 2^8. Mạch đã mở rộng 0xF6 thành 0x00F6 thay vì 0xFFF6, tức thiếu mở rộng dấu. Với nhiệt độ 20, MSB bằng 0 nên hai cách mở rộng cho cùng kết quả và lỗi không lộ ra.

**b)** 520 = 0x0208. Giữ 8 bit thấp còn 0x08 = 8. Các bit bị bỏ không đều bằng bit dấu mới, nên điều kiện thu hẹp không được thỏa.

**c)** Kết quả nằm từ −40 + 500 = 460 đến 85 + 500 = 585. Số có dấu 10 bit chỉ đến 511, không đủ. Số có dấu 11 bit đến 1023, đủ.

**Sai lầm thường gặp.** Chỉ thử mạch với nhiệt độ dương rồi kết luận mạch đúng.

**Bài 2**

**a)** Tích: 12 + 10 = 22 bit. Tổng 32 tích: 22 + ⌈log₂ 32⌉ = 27 bit.

**b)** Tích lớn nhất là (−2048) · (−512) = 1 048 576 = 2^20. Tổng 32 tích là 2^25 = 33 554 432. Số có dấu 26 bit chỉ đến 2^25 − 1, thiếu đúng 1 đơn vị, nên không thể bớt bit.

**c)** Số có dấu 24 bit lớn nhất là 2^23 − 1 = 8 388 607. Sau 7 tích, tổng là 7 340 032, còn vừa. Sau 8 tích, tổng là 2^23 = 8 388 608, vượt quá 1 đơn vị. Thanh ghi quay vòng thành 8 388 608 − 2^24 = −8 388 608.

**Sai lầm thường gặp.** Chỉ thử với dữ liệu nhỏ: mạch 24 bit chạy đúng cho đến khi tín hiệu đủ lớn.

## Củng cố bài 1.1

1. Phép cộng n bit giữ kết quả modulo 2^n. Giá trị có dấu và không dấu của cùng một mẫu chỉ lệch nhau 0 hoặc 2^n, nên mẫu bit kết quả giống nhau trong cả hai cách hiểu.
2. Được lại 0x80. NOT(1000_0000) = 0111_1111, cộng 1 thành 1000_0000. Số đối +128 nằm ngoài miền −128 đến 127.
3. Thiếu mở rộng dấu khi đưa số 8 bit vào tín hiệu rộng hơn.

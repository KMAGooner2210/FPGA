# Lời giải bài 1.2 Logic tổ hợp

[Về bài 1.2](../bai_1_2_logic_to_hop.md)

Chỉ xem sau khi đã tự làm và đối chiếu với mục **Đáp số**.

## Câu hỏi khởi động

Kết quả là 10 trong hệ nhị phân, gồm bit tổng 0 và bit nhớ 1.

## Luyện nhanh

**1.2.1**

- a) a ⊕ 1 = ā.
- b) 2^4 = 16 hàng.
- c) a ⊕ b bằng 1 ở hai hàng 01 và 10: ā·b + a·b̄.

**1.2.2**

- a) a·b + a·b̄ = a·(b + b̄) = a.
- b) a + ā·b = (a + ā)·(a + b) = a + b.
- c) ā + b̄ + c̄.

**1.2.3**

- a) ⌈log₂ 8⌉ = 3 bit chọn.
- b) Mã 101 = 5, nên y5 = 1.
- c) 4 + 4 = 8 đầu vào.

**1.2.4**

- a) 1 + 0 + 1 = 2 = 10 nhị phân: s = 0, c_ra = 1.
- b) 9 + 3 = 12: S = 1100, c4 = 0.
- c) Không dấu: 128 < 1 là sai. Có dấu: −128 < 1 là đúng.

## Bài tập 1.2.5

### 1.2.5.1 Bài tập cơ bản

**a)** y = 1 khi t = 0 và có ít nhất một trong hai biến k, n bằng 1.

| k | n | t | y |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 0 | 1 | 0 | 1 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 0 | 1 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 1 |
| 1 | 1 | 1 | 0 |

**b)** y = k̄·n·t̄ + k·n̄·t̄ + k·n·t̄.

**c)** Đặt t̄ làm thừa số chung: y = t̄·(k̄·n + k·n̄ + k·n) = t̄·(k + n). Mạch có 3 đầu vào nên vừa một LUT.

**d)** XNOR bằng 1 khi hai bit giống nhau, tức hai hàng 00 và 11: ā·b̄ + a·b.

**e)** Dùng a·b·c hai lần: (ā·b·c + a·b·c) + (a·b·c + a·b̄·c) = b·c + a·c = c·(a + b).

**f)** ⌈log₂ 16⌉ = 4 bit chọn. Tổng đầu vào: 16 · 8 + 4 = 132.

### 1.2.5.2 Bài tập vận dụng

**Bài 1**

Phép trừ A − B = A + NOT(B) + 1 khác phép cộng ở hai điểm: B bị đảo và có thêm 1. Cả hai điểm đều phải được điều khiển bởi M.

**a)** Cổng XOR cho B ⊕ 0 = B và B ⊕ 1 = NOT(B). Vì vậy, mỗi bit b(i) đi qua một cổng XOR với M. Số 1 cần cộng thêm khi trừ được đưa vào bằng cách nối c0 = M.

**b)** Sơ đồ:

![Bộ cộng/trừ 4 bit](../hinh/loi_giai_1_2_5.svg)

**c)** Đặt B' = B ⊕ MMMM, tức là số thực sự đi vào bộ cộng.

| A | B | M | B' | A + B' + M | S | C | c3 | V | Hiểu có dấu |
|---|---|---|---|---|---|---|---|---|---|
| 0101 | 0011 | 1 | 1100 | 5 + 12 + 1 = 18 | 0010 | 1 | 1 | 0 | 5 − 3 = 2 |
| 0111 | 0001 | 0 | 0001 | 7 + 1 + 0 = 8 | 1000 | 0 | 1 | 1 | 7 + 1 → −8, tràn |
| 1000 | 0001 | 1 | 1110 | 8 + 14 + 1 = 23 | 0111 | 1 | 0 | 1 | −8 − 1 → 7, tràn |
| 0010 | 0101 | 1 | 1010 | 2 + 10 + 1 = 13 | 1101 | 0 | 0 | 0 | 2 − 5 = −3 |

**Kiểm tra lại.** Với hàng 3, kết quả đúng là −9, nằm ngoài miền −8 đến 7 của số 4 bit, nên V = 1 là hợp lý.

**Sai lầm thường gặp.** Đảo B nhưng quên nối c0 = M. Khi đó mọi phép trừ đều cho kết quả nhỏ hơn đúng 1 đơn vị.

**Bài 2**

**a)** LED đỏ sáng khi e = 1, đảo ở chân ra: led_red_n = ē. LED xanh sáng khi ē·p̄ = 1, đảo ở chân ra: led_green_n = NOT(ē·p̄) = e + p.

**b)**

| e | p | led_red_n | led_green_n | LED đỏ | LED xanh |
|---|---|---|---|---|---|
| 0 | 0 | 1 | 0 | tắt | sáng |
| 0 | 1 | 1 | 1 | tắt | tắt |
| 1 | 0 | 0 | 1 | sáng | tắt |
| 1 | 1 | 0 | 1 | sáng | tắt |

Không có hàng nào cả hai chân cùng bằng 0, nên hai LED không bao giờ cùng sáng.

**Sai lầm thường gặp.** Viết led_green_n = ē·p̄, tức quên đảo ở chân ra. LED xanh khi đó sáng đúng lúc đáng lẽ phải tắt.

**Bài 3**

Ô bằng 1: 3 = 0011, 6 = 0110, 9 = 1001. Ô tùy chọn: 1010 đến 1111.

1. Ô 1001 ghép với 1011, 1101 và 1111 thành nhóm bốn ô ở hai hàng 11, 10 và hai cột 01, 11: tích a·d.
2. Ô 0011 ghép với 1011. Hai ô ở hàng đầu và hàng cuối, kề nhau qua mép bìa: tích b̄·c·d.
3. Ô 0110 ghép với 1110: tích b·c·d̄.

Kết quả: h = a·d + b̄·c·d + b·c·d̄.

**Kiểm tra lại.** Thay lần lượt 0 đến 9: h chỉ bằng 1 tại 3, 6 và 9.

**Sai lầm thường gặp.** Bỏ qua sự kề nhau của hai mép bìa, nên để ô 0011 đứng riêng và được tích dài hơn là ā·b̄·c·d.

### 1.2.5.3 Bài tập nâng cao

**Bài 1**

**a)** Đường dài nhất bắt đầu từ M (hoặc b0), qua XOR, rồi qua chuỗi nhớ.

- s3: 0,3 + 3 · 0,4 + 0,5 = 2,0 ns.
- C = c4: 0,3 + 4 · 0,4 = 1,9 ns.
- V: chờ c4 rồi qua thêm một XOR: 1,9 + 0,3 = 2,2 ns.

**b)** C = c16: 0,3 + 16 · 0,4 = 6,7 ns. Trễ tăng gần tỷ lệ với số bit, đúng như mục 1.2.4.3.

**Bài 2**

**a)** −1 = 1111, nên 7 − (−1) = 0111 + 0000 + 1 = 1000. Bit dấu bằng 1, mạch kết luận 7 < −1. Kết luận này sai.

**b)** Hiệu đúng là 8, vượt quá 7 nên phép trừ bị tràn và bit dấu bị đảo. Mạch sai đúng ở những cặp có V = 1. Với số 4 bit, có 64 trong 256 cặp như vậy, tức một phần tư số trường hợp.

**c)** Đưa bit dấu của kết quả và V vào một cổng XOR. Khi V = 0, XOR giữ nguyên bit dấu; khi V = 1, XOR đảo lại thành đúng.

**Sai lầm thường gặp.** Chỉ thử với số nhỏ hoặc hai số cùng dấu. Phép trừ hai số cùng dấu không bao giờ tràn nên không lộ lỗi.

## Củng cố bài 1.2

1. Để hai ô kề nhau chỉ khác một biến. Nhờ vậy, mỗi nhóm hai ô kề nhau loại bỏ được đúng một biến.
2. NOT(a·b̄) = ā + b.
3. Ba đầu vào: a(i), b(i) và s. Mỗi bit dùng một LUT thì cần 16 LUT.

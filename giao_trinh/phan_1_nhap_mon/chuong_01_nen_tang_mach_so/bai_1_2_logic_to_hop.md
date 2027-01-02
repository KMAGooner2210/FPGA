# Bài 1.2 Logic tổ hợp

[Chương 1](README.md) · [Bài trước: 1.1](bai_1_1_he_dem_va_so_nhi_phan.md) · [Bài sau: 1.3](bai_1_3_logic_tuan_tu.md) · [Lời giải](loi_giai/bai_1_2.md)

**Mục tiêu.** Sau bài này, người học có thể:

1. Lập bảng sự thật và biểu thức logic từ yêu cầu bằng lời.
2. Rút gọn biểu thức có tối đa bốn biến bằng đại số Boole và bìa Karnaugh.
3. Viết đúng biểu thức cho tín hiệu tích cực mức thấp bằng định lý De Morgan.
4. Ghép mux, decoder, bộ so sánh và bộ cộng thành mạch lớn hơn; ước lượng số LUT của mạch.
5. Xác định kết quả so sánh hai số từ các cờ của phép trừ.

**Thời lượng:** 4,5 giờ (ước lượng). **Kiến thức cần có:** bài 1.1, nhất là phép trừ bằng số bù 2 và hai cờ C, V.

Bài 1.1 đã xác định cách biểu diễn dữ liệu. Bài này xây dựng mạch xử lý dữ liệu đó, đi từ những cổng đơn giản nhất đến bộ cộng nhiều bit. Phương pháp xuyên suốt là chia một hàm lớn thành nhiều hàm nhỏ giống nhau.

**Câu hỏi khởi động.** Phép cộng 1 + 1 trong hệ nhị phân cho kết quả gồm những bit nào?

## 1.2.1 Cổng logic và bảng sự thật

Một máy cắt chỉ được chạy khi nút khởi động được nhấn, và cửa bảo vệ đã đóng hoặc máy đang ở chế độ bảo trì. Câu này có thể bị hiểu theo hai cách. Mục này trình bày cách mô tả không thể hiểu nhầm.

### 1.2.1.1 Mạch tổ hợp

**a) Định nghĩa**

**Mạch tổ hợp** (combinational circuit) là mạch có đầu ra chỉ phụ thuộc vào giá trị đầu vào hiện tại.

**b) Đặc điểm**

- Mạch không nhớ quá khứ: cùng một đầu vào luôn cho cùng một đầu ra.
- Đầu ra không đổi ngay lập tức. Sau khi đầu vào đổi, cần một khoảng thời gian ngắn để đầu ra ổn định.

**c) Xung nhiễu**

Trong lúc chờ ổn định, đầu ra có thể tạm thời mang giá trị sai. Xung sai ngắn đó gọi là **xung nhiễu** (glitch).

Xét mạch y = a AND (NOT a). Theo lý thuyết, y luôn bằng 0. Nhưng cổng NOT cần một khoảng thời gian để đổi đầu ra. Khi a vừa lên 1, NOT a vẫn còn bằng 1 trong khoảng đó, nên y bằng 1 trong chốc lát.

![Hình 1.14. Xung nhiễu do trễ của cổng NOT.](hinh/xung_nhieu.svg)

*Hình 1.14. Xung nhiễu xuất hiện khi a đổi từ 0 sang 1.*

Xung nhiễu là hiện tượng bình thường của mạch tổ hợp. Mạch vẫn đúng nếu đầu ra chỉ được đọc sau khi đã ổn định. Đó là nhiệm vụ của clock và flip-flop ở bài 1.3.

**d) Ví dụ**

Mạch cộng hai số là mạch tổ hợp. Mạch đếm số lần nhấn nút thì không, vì đầu ra phụ thuộc những lần nhấn trước đó.

### 1.2.1.2 Các cổng logic cơ bản

**a) Ký hiệu**

**Cổng logic** là mạch tổ hợp nhỏ nhất, thực hiện một phép toán trên bit.

![Hình 1.15. Ký hiệu và ý nghĩa của các cổng logic.](hinh/cong_logic.svg)

*Hình 1.15. Ký hiệu và ý nghĩa của các cổng logic.*

**b) Bảng giá trị**

| a | b | AND | OR | XOR | NAND | NOR | XNOR |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 |
| 0 | 1 | 0 | 1 | 1 | 1 | 0 | 0 |
| 1 | 0 | 0 | 1 | 1 | 1 | 0 | 0 |
| 1 | 1 | 1 | 1 | 0 | 0 | 0 | 1 |

*Bảng 1.21. Các cổng logic hai đầu vào.*

**c) Cách viết biểu thức**

Giáo trình viết `a·b` cho AND, `a + b` cho OR, `a ⊕ b` cho XOR và `ā` cho NOT. AND được tính trước OR, giống như nhân được tính trước cộng.

**d) Ứng dụng của cổng XOR**

Giữ một đầu vào của XOR cố định:

- a ⊕ 0 = a: tín hiệu đi qua nguyên vẹn;
- a ⊕ 1 = ā: tín hiệu bị đảo.

Cổng XOR vì vậy hoạt động như một bộ đảo có điều khiển. Tính chất này được dùng trong bộ cộng/trừ ở bài tập 1.2.5.

**e) Ví dụ**

Với a = 1, b = 0: a·b = 0, a + b = 1, a ⊕ b = 1. Biểu thức a + b·ā được tính theo thứ tự ưu tiên: ā = 0, rồi b·ā = 0, rồi 1 + 0 = 1.

### 1.2.1.3 Bảng sự thật

**a) Định nghĩa**

**Bảng sự thật** (truth table) liệt kê đầu ra của mạch cho mọi tổ hợp đầu vào. Mạch có k đầu vào có bảng 2^k hàng.

**b) Các bước lập bảng**

1. Đặt tên cho từng đầu vào, đầu ra và quy định ý nghĩa của giá trị 1.
2. Liệt kê các tổ hợp đầu vào theo thứ tự nhị phân tăng dần để không bỏ sót.
3. Điền đầu ra cho từng hàng theo yêu cầu.

**c) Ví dụ: điều kiện chạy của máy cắt**

Gọi s là nút khởi động, d là cửa đã đóng, m là chế độ bảo trì. Hai cách hiểu câu mô tả ứng với hai biểu thức r₁ = s·(d + m) và r₂ = s·d + m.

| s | d | m | r₁ = s·(d + m) | r₂ = s·d + m |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 0 | **1** |
| 0 | 1 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 | **1** |
| 1 | 0 | 0 | 0 | 0 |
| 1 | 0 | 1 | 1 | 1 |
| 1 | 1 | 0 | 1 | 1 |
| 1 | 1 | 1 | 1 | 1 |

*Bảng 1.22. Hai cách hiểu khác nhau ở các hàng in đậm.*

Theo r₂, máy tự chạy khi bật chế độ bảo trì dù chưa nhấn nút khởi động. Cách hiểu này gây nguy hiểm, nên r₁ là biểu thức đúng ý định. Bảng sự thật giúp phát hiện sự khác biệt trước khi làm mạch.

### 1.2.1.4 Biểu thức dạng tổng các tích

**a) Cơ sở**

Mỗi hàng của bảng sự thật ứng với một tích chỉ bằng 1 tại đúng hàng đó. Hợp các tích của những hàng có đầu ra bằng 1 sẽ được hàm cần tìm. Dạng này gọi là **tổng các tích** (sum of products).

**b) Các bước thực hiện**

1. Chọn các hàng có đầu ra bằng 1.
2. Viết mỗi hàng thành một tích; biến bằng 0 thì lấy đảo.
3. Nối các tích bằng phép OR.

**c) Ví dụ: mạch biểu quyết hai trên ba**

Ba cảm biến a, b, c cùng đo một đại lượng. Đầu ra y bằng 1 khi có ít nhất hai cảm biến báo 1.

| a | b | c | y | Tích tương ứng |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | |
| 0 | 0 | 1 | 0 | |
| 0 | 1 | 0 | 0 | |
| 0 | 1 | 1 | 1 | ā·b·c |
| 1 | 0 | 0 | 0 | |
| 1 | 0 | 1 | 1 | a·b̄·c |
| 1 | 1 | 0 | 1 | a·b·c̄ |
| 1 | 1 | 1 | 1 | a·b·c |

*Bảng 1.23. Mạch biểu quyết hai trên ba.*

Kết quả: y = ā·b·c + a·b̄·c + a·b·c̄ + a·b·c. Biểu thức này đúng nhưng chưa gọn. Mục 1.2.2 rút gọn nó.

**Liên hệ FPGA.** FPGA không ghép từng cổng AND, OR. Nó lưu trực tiếp bảng sự thật trong bảng tra **LUT** (look-up table). Một LUT của XC7Z010 thực hiện được mọi hàm của tối đa 6 biến [1], và chip có 17 600 LUT. Tài nguyên vì vậy phụ thuộc vào số đầu vào nhiều hơn số cổng: mạch biểu quyết có 3 đầu vào chỉ cần một LUT, dù viết ở dạng dài hay dạng rút gọn.

### 1.2.1.5 Tín hiệu tích cực mức thấp

**a) Khái niệm**

Tín hiệu **tích cực mức thấp** có hiệu lực khi bằng 0. Hai LED của EBAZ4205 thuộc loại này: chân bằng 0 thì LED sáng (mục 1.1.1.1). Tên tín hiệu có hậu tố `_n`.

**b) Cách viết biểu thức**

Nên tách thành hai bước để tránh nhầm:

1. Viết điều kiện theo nghĩa thông thường, với 1 là "có".
2. Đảo kết quả một lần duy nhất ở chân ra.

**c) Ví dụ**

Bài nháy LED cần hai LED sáng luân phiên theo tín hiệu `led_on`.

- LED xanh sáng khi led_on = 1. Chân ra phải đảo: led_green_n = NOT(led_on).
- LED đỏ sáng khi led_on = 0, tức điều kiện sáng là NOT(led_on). Đảo ở chân ra: led_red_n = NOT(NOT(led_on)) = led_on.

| led_on | led_green_n | led_red_n | LED xanh | LED đỏ |
|---|---|---|---|---|
| 0 | 1 | 0 | tắt | sáng |
| 1 | 0 | 1 | sáng | tắt |

*Bảng 1.24. Hai LED sáng luân phiên.*

**Luyện nhanh.**

- a) a XOR 1 bằng gì?
- b) Bảng sự thật của mạch 4 đầu vào có bao nhiêu hàng?
- c) Viết a XOR b dưới dạng tổng các tích.

## 1.2.2 Rút gọn biểu thức logic

Hai biểu thức khác nhau có thể mô tả cùng một mạch. Mục này trình bày cách chứng minh hai biểu thức tương đương và cách tìm dạng gọn.

### 1.2.2.1 Các quy tắc đại số Boole

**a) Bảng quy tắc**

| Tên | Dạng OR | Dạng AND |
|---|---|---|
| Trung hòa | a + 0 = a | a·1 = a |
| Hấp thụ hằng | a + 1 = 1 | a·0 = 0 |
| Lũy đẳng | a + a = a | a·a = a |
| Bù | a + ā = 1 | a·ā = 0 |
| Phân phối | a + b·c = (a + b)·(a + c) | a·(b + c) = a·b + a·c |
| Hấp thụ | a + a·b = a | a·(a + b) = a |

*Bảng 1.25. Quy tắc đại số Boole.*

**b) Ý tưởng rút gọn**

Nếu hai tích chỉ khác nhau ở một biến, biến đó không ảnh hưởng đến kết quả và có thể bỏ: x·a + x·ā = x·(a + ā) = x.

**c) Ví dụ**

Rút gọn biểu thức của mạch biểu quyết ở Bảng 1.23:

1. Xuất phát từ y = ā·b·c + a·b̄·c + a·b·c̄ + a·b·c.
2. Theo quy tắc lũy đẳng, viết a·b·c ba lần và ghép với từng tích còn lại:
   y = (ā·b·c + a·b·c) + (a·b̄·c + a·b·c) + (a·b·c̄ + a·b·c).
3. Đặt thừa số chung: y = b·c·(ā + a) + a·c·(b̄ + b) + a·b·(c̄ + c).
4. Mỗi ngoặc bằng 1. Kết quả: y = b·c + a·c + a·b.

![Hình 1.16. Mạch biểu quyết sau khi rút gọn.](hinh/mach_bieu_quyet.svg)

*Hình 1.16. Mạch biểu quyết sau khi rút gọn.*

Biểu thức cuối đọc được thành lời: có ít nhất một cặp cảm biến cùng báo 1.

### 1.2.2.2 Định lý De Morgan

**a) Công thức**

NOT(a·b) = ā + b̄  (1.10)

NOT(a + b) = ā·b̄  (1.11)

Quy tắc nhớ: khi đưa phép đảo vào trong ngoặc, đảo từng biến và đổi AND thành OR hoặc ngược lại.

**b) Cơ sở**

"Không phải cả hai cùng bằng 1" có nghĩa là "ít nhất một biến bằng 0". Đó là nội dung của (1.10). Tương tự, "không có biến nào bằng 1" nghĩa là "cả hai cùng bằng 0".

**c) Ví dụ**

Cần một tín hiệu w bằng 1 khi có ít nhất một LED trên board đang sáng. LED đỏ sáng khi led_red_n = 0, LED xanh sáng khi led_green_n = 0. Do đó:

w = NOT(led_red_n) + NOT(led_green_n) = NOT(led_red_n · led_green_n)

Nhìn vế trái, đây là phép OR của hai điều kiện "đang sáng". Nhìn vế phải, mạch chỉ cần một cổng NAND trên hai dây có sẵn. Hai vế bằng nhau theo (1.10).

> **Lưu ý.** Lỗi thường gặp là đảo từng biến mà quên đổi phép toán, ví dụ viết NOT(a·b) = ā·b̄. Kiểm tra nhanh bằng a = 1, b = 0: vế trái bằng 1, vế phải bằng 0.

### 1.2.2.3 Bìa Karnaugh

**a) Cấu tạo**

**Bìa Karnaugh** là bảng sự thật được xếp lại để hai ô kề nhau luôn khác nhau đúng một biến. Vì vậy, thứ tự cột là 00, 01, 11, 10 chứ không phải 00, 01, 10, 11. Hai mép đối diện của bìa cũng được coi là kề nhau. Hai ô nằm chéo thì không kề nhau.

**b) Quy tắc khoanh nhóm**

1. Mỗi nhóm là hình chữ nhật có 1, 2, 4 hoặc 8 ô.
2. Nhóm càng lớn càng tốt. Nhóm 2, 4, 8 ô bỏ được 1, 2, 3 biến.
3. Mọi ô bằng 1 phải thuộc ít nhất một nhóm.
4. Các nhóm được phép chồng nhau.
5. Dùng ít nhóm nhất có thể.

Mỗi nhóm cho một tích, gồm những biến không đổi giá trị trong nhóm. Cách này phù hợp với tối đa bốn biến.

**c) Ví dụ**

Hàm f(a, b, c) bằng 1 tại các hàng 1, 3, 5, 6, 7, với a là MSB của số thứ tự hàng.

![Hình 1.17. Bìa Karnaugh của f và hai nhóm.](hinh/karnaugh_3.svg)

*Hình 1.17. Bìa Karnaugh của f và hai nhóm.*

1. Nhóm bốn ô ở hai cột 01 và 11: a và b thay đổi, chỉ c luôn bằng 1. Tích là c.
2. Ô 110 ghép với ô 111: c thay đổi, a và b luôn bằng 1. Tích là a·b.
3. Kết quả: f = c + a·b.

**d) Kiểm tra kết quả**

c = 1 cho các hàng 1, 3, 5, 7. a·b = 1 cho các hàng 6, 7. Hợp lại đúng tập đã cho.

### 1.2.2.4 Ô tùy chọn

**a) Định nghĩa**

Một số tổ hợp đầu vào không bao giờ xuất hiện trong thực tế. Đầu ra tại đó có thể chọn tùy ý, ký hiệu là X (don't care).

**b) Cách sử dụng**

Coi X là 1 nếu việc đó giúp nhóm lớn hơn; ngược lại coi là 0. Không cần khoanh các ô X đứng riêng.

**c) Ví dụ**

Một chữ số thập phân được mã hóa bằng 4 bit a, b, c, d, với a là MSB. Tìm hàm g bằng 1 khi chữ số lớn hơn hoặc bằng 5. Các mẫu từ 1010 đến 1111 không bao giờ xuất hiện.

![Hình 1.18. Bìa Karnaugh bốn biến có ô tùy chọn.](hinh/karnaugh_4.svg)

*Hình 1.18. Bìa Karnaugh bốn biến có ô tùy chọn.*

1. Nhóm tám ô của hai hàng 11 và 10: chỉ a luôn bằng 1. Tích là a.
2. Nhóm bốn ô ở hàng 01, 11 và cột 01, 11: tích là b·d.
3. Nhóm bốn ô ở hàng 01, 11 và cột 11, 10: tích là b·c.
4. Kết quả: g = a + b·d + b·c.

Kiểm tra: g = 0 với các chữ số 0 đến 4 và g = 1 với các chữ số 5 đến 9.

> **Lưu ý.** Công cụ tổng hợp tự rút gọn logic. Mã nguồn nên ưu tiên dạng dễ đọc, đúng với ý nghĩa của yêu cầu. Kỹ năng rút gọn tay vẫn cần khi đọc sơ đồ sau tổng hợp và khi kiểm tra điều kiện logic.

**Luyện nhanh.**

- a) Rút gọn a·b + a·b̄.
- b) Rút gọn a + ā·b.
- c) Viết lại NOT(a·b·c) theo De Morgan.

## 1.2.3 Khối chọn, giải mã và so sánh

Một hệ thống có bốn cảm biến 8 bit nhưng chỉ có một đường truyền. Mạch chọn có 34 đầu vào, nên bảng sự thật có 2^34 hàng. Cách làm từng cổng không còn khả thi. Mục này trình bày ba khối có sẵn chức năng rõ ràng để ghép thành mạch lớn.

### 1.2.3.1 Bộ chọn kênh

**a) Chức năng**

**Bộ chọn kênh** (multiplexer, mux) đưa một trong nhiều đầu vào ra đầu ra, theo tín hiệu chọn s.

![Hình 1.19. Mux 2:1 và mux 4:1 ghép từ ba mux 2:1.](hinh/mux.svg)

*Hình 1.19. Mux 2:1 và mux 4:1 ghép từ ba mux 2:1.*

**b) Biểu thức**

y = s̄·a + s·b  (1.12)

Mux 4:1: y = s̄1·s̄0·d0 + s̄1·s0·d1 + s1·s̄0·d2 + s1·s0·d3.

Mux chọn một trong N đầu vào cần ⌈log₂ N⌉ bit chọn.

**c) Khác biệt với lệnh rẽ nhánh**

Trong phần mềm, lệnh `if` chỉ thực hiện một nhánh. Trong phần cứng, mọi đầu vào của mux đều được tính đồng thời; mux chỉ chọn kết quả được đưa ra. Khi viết HDL, các câu lệnh lựa chọn thường được tổng hợp thành mux.

**d) Ví dụ**

Ước lượng số LUT của mạch chọn một trong bốn cảm biến 8 bit:

1. Bốn đầu vào cần 2 bit chọn.
2. Mỗi bit đầu ra phụ thuộc 4 bit dữ liệu và 2 bit chọn, tổng cộng 6 đầu vào.
3. Một LUT 6 đầu vào thực hiện được một bit đầu ra.
4. Đầu ra rộng 8 bit nên mạch cần 8 LUT. Vivado tổng hợp mạch này cũng ra đúng 8 LUT [2].

Bảng 2^34 hàng được thay bằng 8 bảng giống nhau, mỗi bảng 64 hàng, nhờ tách bài toán theo từng bit.

### 1.2.3.2 Bộ giải mã

**a) Chức năng**

**Bộ giải mã** (decoder) nhận mã n bit và bật đúng một trong 2^n đầu ra. Đầu ra được bật có số thứ tự bằng giá trị của mã.

![Hình 1.20. Decoder 2 bit khi mã bằng 10.](hinh/decoder.svg)

*Hình 1.20. Decoder 2 bit khi mã bằng 10.*

**b) Bảng sự thật**

| s1 s0 | y3 | y2 | y1 | y0 |
|---|---|---|---|---|
| 0 0 | 0 | 0 | 0 | 1 |
| 0 1 | 0 | 0 | 1 | 0 |
| 1 0 | 0 | 1 | 0 | 0 |
| 1 1 | 1 | 0 | 0 | 0 |

*Bảng 1.26. Decoder 2 bit.*

**c) Ứng dụng**

Một khối có bốn thanh ghi dùng chung đường dữ liệu. Địa chỉ 2 bit đi qua decoder; mỗi đầu ra cho phép ghi vào một thanh ghi. Nhờ đó, mỗi lần chỉ đúng một thanh ghi được ghi. Chương 21 dùng cách này khi bộ xử lý ARM ghi thanh ghi trong FPGA.

**d) Chân cho phép**

Decoder thường có thêm đầu vào cho phép `en` (enable). Khi en = 0, mọi đầu ra bằng 0; khi en = 1, decoder hoạt động bình thường. Mỗi đầu ra chỉ cần thêm một biến trong phép AND, ví dụ y2 = en·s1·s̄0.

Thiếu `en` là lỗi dễ mắc: decoder luôn bật một đầu ra, nên luôn có một thanh ghi bị ghi dù không ai yêu cầu.

**e) Ví dụ**

Khi cần ghi vào thanh ghi số 2, địa chỉ là 10 và en = 1. Decoder cho y2 = 1, ba đầu ra còn lại bằng 0. Chỉ thanh ghi số 2 nhận dữ liệu. Khi không ghi, en = 0 và không thanh ghi nào đổi giá trị.

### 1.2.3.3 Bộ so sánh bằng

**a) Chức năng**

**Bộ so sánh bằng** (equality comparator) cho đầu ra 1 khi hai số giống nhau ở mọi bit.

**b) Cấu tạo**

Mỗi cặp bit đi qua một cổng XNOR, cho kết quả 1 nếu hai bit giống nhau. Cổng AND kiểm tra mọi cặp đều giống nhau.

![Hình 1.21. Bộ so sánh bằng 4 bit.](hinh/so_sanh_bang.svg)

*Hình 1.21. Bộ so sánh bằng 4 bit.*

eq = (a(0) XNOR b(0)) · (a(1) XNOR b(1)) · … · (a(n−1) XNOR b(n−1))  (1.13)

**c) So sánh với hằng số**

Khi một số là hằng số, XNOR với bit 1 giữ nguyên đầu vào, XNOR với bit 0 đảo đầu vào. Mạch chỉ còn một phép AND.

**d) Ví dụ**

Kiểm tra số 8 bit n có bằng 0x5A = 0101_1010 hay không: eq = n̄7·n6·n̄5·n4·n3·n̄2·n1·n̄0. Số đầu vào giảm từ 16 xuống 8. Tám đầu vào không vừa một LUT 6 đầu vào, nên mạch cần 2 LUT, đúng với kết quả của Vivado [2].

> **Lưu ý.** So sánh bằng cho cùng kết quả với số có dấu và không dấu. So sánh lớn hơn, nhỏ hơn thì phụ thuộc kiểu số và cần bộ cộng (mục 1.2.4.4).

**Luyện nhanh.**

- a) Mux 8:1 cần bao nhiêu bit chọn?
- b) Decoder 3 bit nhận mã 101. Đầu ra nào bằng 1?
- c) Mạch so sánh bằng hai số 4 bit có bao nhiêu đầu vào?

## 1.2.4 Bộ cộng

Cộng hai số 32 bit bằng một bảng sự thật cần 2^64 hàng. Phép cộng tay chỉ dùng một quy tắc nhỏ lặp lại ở từng cột. Mạch cộng cũng làm như vậy.

### 1.2.4.1 Bộ cộng đầy đủ

**a) Chức năng**

**Bộ cộng đầy đủ** (full adder, FA) cộng ba bit của một cột: a, b và bit nhớ vào. Kết quả gồm bit tổng s và bit nhớ ra.

| a | b | c_vào | c_ra | s |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 0 | 1 |
| 0 | 1 | 0 | 0 | 1 |
| 0 | 1 | 1 | 1 | 0 |
| 1 | 0 | 0 | 0 | 1 |
| 1 | 0 | 1 | 1 | 0 |
| 1 | 1 | 0 | 1 | 0 |
| 1 | 1 | 1 | 1 | 1 |

*Bảng 1.27. Bộ cộng đầy đủ.*

**b) Biểu thức**

s = a ⊕ b ⊕ c_vào  (1.14)

c_ra = a·b + c_vào·(a ⊕ b)  (1.15)

Bit s bằng 1 khi số đầu vào bằng 1 là số lẻ. Bit c_ra bằng 1 khi có ít nhất hai đầu vào bằng 1, giống mạch biểu quyết ở Bảng 1.23.

**c) Sơ đồ**

![Hình 1.22. Cấu tạo bộ cộng đầy đủ.](hinh/bo_cong_day_du.svg)

*Hình 1.22. Cấu tạo bộ cộng đầy đủ.*

**d) Ví dụ**

Với a = 1, b = 1, c_vào = 1: a ⊕ b = 0, nên s = 0 ⊕ 1 = 1 và c_ra = 1 + 1·0 = 1. Kết quả 11 trong hệ nhị phân là 3, đúng với 1 + 1 + 1.

### 1.2.4.2 Bộ cộng n bit

**a) Cấu tạo**

Ghép n bộ FA, nối bit nhớ ra của mỗi cột vào bit nhớ vào của cột kế tiếp. Đường đi của bit nhớ gọi là **chuỗi nhớ** (carry chain).

![Hình 1.23. Bộ cộng 4 bit có nhớ lan truyền.](hinh/bo_cong_4bit.svg)

*Hình 1.23. Bộ cộng 4 bit có nhớ lan truyền.*

**b) Ví dụ phép cộng**

Cộng 0110 + 0111 với c0 = 0:

| Cột | a | b | c_vào | s | c_ra |
|---|---|---|---|---|---|
| 0 | 0 | 1 | 0 | 1 | 0 |
| 1 | 1 | 1 | 0 | 0 | 1 |
| 2 | 1 | 1 | 1 | 1 | 1 |
| 3 | 0 | 0 | 1 | 1 | 0 |

*Bảng 1.28. Cộng từng cột.*

Kết quả là 1101, tức 6 + 7 = 13 theo nghĩa không dấu. Theo nghĩa có dấu, V = c4 ⊕ c3 = 0 ⊕ 1 = 1: tràn, vì 13 vượt quá 7.

**c) Ví dụ phép trừ**

Tính 0011 − 0101 bằng cùng bộ cộng, theo (1.7):

1. Đảo B: NOT(0101) = 1010. Đặt c0 = 1.
2. Cộng 0011 + 1010 + 1 = 1110, bit nhớ ra c4 = 0.
3. Theo nghĩa có dấu, 1110 = 14 − 16 = −2, đúng với 3 − 5.

### 1.2.4.3 Trễ của chuỗi nhớ

**a) Nguyên nhân**

Bit s3 chỉ đúng sau khi c3 đúng; c3 lại chờ c2, và cứ thế đến c0. Độ trễ của bộ cộng vì vậy tăng theo số bit.

**b) Ước lượng**

Trong trường hợp xấu nhất, trễ của chuỗi nhớ n bit xấp xỉ n · t_FA, với t_FA là trễ từ nhớ vào đến nhớ ra của một FA.

**c) Ví dụ**

Với t_FA = 0,3 ns *(số minh họa)*, chuỗi nhớ 32 bit trễ khoảng 32 · 0,3 = 9,6 ns, gần hết một chu kỳ của clock 100 MHz.

**Liên hệ FPGA.** FPGA có mạch nhớ chuyên dụng tên là CARRY4, nhanh hơn chuỗi nhớ ghép từ logic thông thường (chương 2). Công cụ tự dùng mạch này khi mã nguồn viết phép cộng `+`. Bộ cộng 32 bit trên XC7Z010 tốn 32 LUT và 8 khối CARRY4, trễ logic khoảng 1,7 ns theo ước lượng sau tổng hợp, chưa kể dây dẫn [2]. Vì vậy, không nên tự ghép bộ cộng từ từng FA trong thiết kế thật.

### 1.2.4.4 So sánh lớn hơn và nhỏ hơn

**a) Cơ sở**

Để so sánh a với b, mạch tính a − b rồi xem các cờ. Không cần dùng kết quả của phép trừ.

**b) Quy tắc**

| Kiểu số | a < b khi |
|---|---|
| Không dấu | C = 0 (phải mượn) |
| Có dấu | bit dấu của kết quả khác V |

*Bảng 1.29. So sánh hai số bằng phép trừ a − b.*

Với số có dấu, nếu không tràn thì bit dấu của a − b cho biết ngay a < b hay không. Nếu tràn, bit dấu bị sai nên phải đảo lại; phép so với V thực hiện việc đó.

Các phép so sánh còn lại suy ra từ đây: a > b tương đương b < a; a ≥ b là phủ định của a < b.

**c) Ví dụ**

So sánh a = 0xF6 với b = 0x05:

1. a − b = 0xF6 + 0xFA + 1 = 0x1F1. Kết quả 8 bit là 0xF1, C = 1, V = 0.
2. Không dấu: C = 1 nên a ≥ b, đúng với 246 ≥ 5.
3. Có dấu: bit dấu bằng 1, V = 0, hai giá trị khác nhau nên a < b, đúng với −10 < 5.

**Luyện nhanh.**

- a) Bộ FA nhận a = 1, b = 0, c_vào = 1. Tính s và c_ra.
- b) Tính 1001 + 0011 với c0 = 0; ghi S và c4.
- c) Với 8 bit, 0x80 < 0x01 đúng hay sai theo nghĩa không dấu và có dấu?

## 1.2.5 Bài tập

### 1.2.5.1 Bài tập cơ bản

**Đề bài**

Câu a, b, c dùng chung tình huống sau. Một phòng máy có cảm biến khói k, cảm biến nhiệt n và công tắc tắt báo động t. Chuông y kêu khi có khói hoặc quá nhiệt, và công tắc tắt chưa bật.

- a) Lập bảng sự thật của y theo k, n, t.
- b) Viết y dưới dạng tổng các tích.
- c) Rút gọn y và cho biết mạch cần bao nhiêu LUT 6 đầu vào.
- d) Viết a XNOR b dưới dạng tổng các tích.
- e) Rút gọn ā·b·c + a·b·c + a·b̄·c.
- f) Mux 16:1 với dữ liệu rộng 8 bit cần bao nhiêu bit chọn và có tổng cộng bao nhiêu đầu vào?

**Gợi ý.** "Công tắc tắt chưa bật" ứng với t̄. Ở câu e, dùng lại một tích hai lần như ví dụ ở mục 1.2.2.1.

**Đáp số.** a) y = 1 tại ba hàng knt = 010, 100, 110 · b) k̄·n·t̄ + k·n̄·t̄ + k·n·t̄ · c) y = (k + n)·t̄, một LUT · d) ā·b̄ + a·b · e) c·(a + b) · f) 4 bit chọn, 132 đầu vào.

### 1.2.5.2 Bài tập vận dụng

**Bài 1. Bộ cộng/trừ 4 bit**

Thiết kế mạch tính S = A + B khi M = 0 và S = A − B khi M = 1. A và B rộng 4 bit. Mạch có thêm hai đầu ra C (nhớ) và V (tràn).

- a) Tìm phép toán hai đầu vào để tạo B hoặc NOT(B) theo M. Bit nhớ vào c0 phải nối với tín hiệu nào?
- b) Vẽ sơ đồ mạch gồm bốn FA và các cổng cần thiết.
- c) Điền bảng sau.

| A | B | M | S | C | V |
|---|---|---|---|---|---|
| 0101 | 0011 | 1 | | | |
| 0111 | 0001 | 0 | | | |
| 1000 | 0001 | 1 | | | |
| 0010 | 0101 | 1 | | | |

**Bài 2. Đèn báo trạng thái trên EBAZ4205**

Một mạch có hai tín hiệu: e = 1 khi có lỗi, p = 1 khi đang bận. LED đỏ sáng khi có lỗi. LED xanh sáng khi không có lỗi và không bận.

- a) Viết biểu thức của `led_red_n` và `led_green_n`. Rút gọn bằng De Morgan để `led_green_n` không còn phép đảo nào.
- b) Lập bảng sự thật của hai chân theo e, p. Có tổ hợp nào làm cả hai LED cùng sáng không?

**Bài 3. Bìa Karnaugh có ô tùy chọn**

Một chữ số thập phân được mã hóa bằng 4 bit a, b, c, d, với a là MSB. Tìm dạng tổng các tích gọn nhất của hàm h bằng 1 khi chữ số là 3, 6 hoặc 9.

**Gợi ý.** Bài 1: xem ứng dụng của cổng XOR ở mục 1.2.1.2. Bài 2: viết điều kiện sáng trước, đảo sau (mục 1.2.1.5). Bài 3: các mẫu từ 1010 đến 1111 là ô tùy chọn; hai mép của bìa kề nhau.

**Đáp số.** Bài 1c) (0010, 1, 0); (1000, 0, 1); (0111, 1, 1); (1101, 0, 0). Bài 2: a) led_red_n = ē, led_green_n = e + p · b) không. Bài 3: h = a·d + b̄·c·d + b·c·d̄.

### 1.2.5.3 Bài tập nâng cao

**Bài 1. Thời gian ổn định**

Dùng mạch cộng/trừ của mục 1.2.5.2. Trễ của cổng XOR là 0,3 ns; trễ từ mọi đầu vào của FA đến c_ra là 0,4 ns và đến s là 0,5 ns *(số minh họa)*.

- a) Tính thời gian lớn nhất để S, C và V ổn định.
- b) Nếu mở rộng mạch lên 16 bit, C ổn định sau bao lâu?

**Bài 2. Bộ so sánh có lỗi**

Một người thiết kế bộ so sánh hai số 4 bit **có dấu** như sau: tính a − b, rồi kết luận a < b khi bit dấu của kết quả bằng 1. Mạch thử với (a, b) = (2, 5), (5, 2), (−3, 1) đều đúng.

- a) Mạch kết luận thế nào với a = 7, b = −1? Kết luận đó đúng hay sai?
- b) Nêu điều kiện chung của các cặp (a, b) làm mạch sai.
- c) Sửa mạch bằng cách thêm đúng một cổng.

**Gợi ý.** Bài 1: lần theo đường dài nhất từ M qua XOR và chuỗi nhớ. Bài 2: xem mục 1.2.4.4.

**Đáp số.** Bài 1: a) S: 2,0 ns; C: 1,9 ns; V: 2,2 ns · b) 6,7 ns. Bài 2: a) kết luận 7 < −1, sai · b) phép trừ bị tràn, tức V = 1 · c) thêm một XOR giữa bit dấu và V.

## Củng cố bài 1.2

**Kiến thức cốt lõi**

| Nội dung | Điều cần nhớ |
|---|---|
| Mạch tổ hợp | Đầu ra chỉ phụ thuộc đầu vào hiện tại; có trễ và có thể có xung nhiễu |
| Bảng sự thật | k đầu vào có 2^k hàng; mỗi hàng bằng 1 cho một tích |
| De Morgan | Đảo từng biến và đổi AND thành OR, OR thành AND |
| Bìa Karnaugh | Nhóm 1, 2, 4, 8 ô kề nhau; nhóm càng lớn, tích càng ngắn |
| Mux | N đầu vào cần ⌈log₂ N⌉ bit chọn |
| Decoder | n bit bật đúng một trong 2^n đầu ra; cần chân cho phép khi dùng để ghi |
| Bộ cộng | n bộ FA nối tiếp; trễ tăng theo số bit |
| So sánh a < b | Không dấu: C = 0; có dấu: bit dấu khác V |
| LUT | Một LUT thực hiện mọi hàm của tối đa 6 biến |

*Bảng 1.30. Tóm tắt bài 1.2.*

**Câu hỏi**

1. Vì sao các cột của bìa Karnaugh xếp theo thứ tự 00, 01, 11, 10?
2. Dùng De Morgan viết lại NOT(a·b̄).
3. Trong mux 2:1 rộng 16 bit, mỗi bit đầu ra phụ thuộc bao nhiêu đầu vào? Mạch có tối đa bao nhiêu LUT nếu mỗi bit dùng một LUT?

Trả lời đúng cả ba câu, làm đúng ít nhất 5 trong 6 câu của mục 1.2.5.1 và tự làm được Bài 1 của mục 1.2.5.2 thì chuyển sang bài 1.3.

## Tài liệu tham khảo

1. AMD, *7 Series FPGAs Configurable Logic Block User Guide*, UG474. LUT 6 đầu vào và khối CARRY4. Phần PL của XC7Z010 dùng cùng kiến trúc này.
2. Số LUT và trễ trong bài được đo bằng Vivado 2025.2 cho `xc7z010clg400-1`, sau tổng hợp, từng khối riêng lẻ (out-of-context).

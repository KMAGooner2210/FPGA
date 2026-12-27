# Chương 1. Nền tảng mạch số

## Giới thiệu

Mọi thiết kế FPGA, từ mạch nháy LED đến hệ thống có bộ xử lý, đều được tạo từ hai loại mạch: mạch tổ hợp để tính toán và mạch tuần tự để ghi nhớ. Chương này trình bày cách biểu diễn số, hai loại mạch đó và giới hạn thời gian khi chúng hoạt động cùng nhau.

- **Bài 1.1** xác định dữ liệu được biểu diễn thế nào.
- **Bài 1.2** xây dựng mạch xử lý dữ liệu đó.
- **Bài 1.3** bổ sung khả năng ghi nhớ và nhịp hoạt động.
- **Bài 1.4** kết hợp hai loại mạch thành máy trạng thái và tính tốc độ của mạch.

Phần lớn chương được học trên giấy. Riêng mục 1.1.6 có một bài mô phỏng với mã nguồn cho sẵn; người học chỉ chạy và quan sát, chưa cần tự viết mã.

- **Thời lượng:** 17 giờ.
- **Kiến thức cần có:** toán phổ thông.
- **Sản phẩm:** bài làm bộ cộng/trừ 4 bit, bộ đếm modulo 10 và máy trạng thái điều khiển đèn giao thông.

## Mục tiêu

Sau chương này, người học có thể:

1. **Chuyển đổi** số giữa hệ thập phân, nhị phân, hex và dạng bù 2 với độ rộng 8 bit mà không cần tra cứu.
2. **Xác định** cờ nhớ và cờ tràn của phép cộng, trừ; **tính** độ rộng bit cần cho kết quả.
3. **Thiết kế** mạch tổ hợp nhỏ từ bảng sự thật và rút gọn biểu thức có tối đa bốn biến.
4. **Vẽ** dạng sóng theo từng chu kỳ của thanh ghi, bộ đếm có reset và clock enable.
5. **Xây dựng** sơ đồ trạng thái Moore hoặc Mealy từ yêu cầu bằng lời.
6. **Tính** F_max, slack setup và slack hold của một mạch đơn giản.

## Hướng dẫn dạy và học

| Nội dung | Giờ | Người học chuẩn bị | Hoạt động trọng tâm |
|---|---|---|---|
| Bài 1.1 | 4,5 | Ôn lũy thừa của 2 | Tính tay, đối chiếu với mô phỏng |
| Bài 1.2 | 4,5 | Làm bài tập 1.1.7 | Lập bảng sự thật, vẽ bộ cộng/trừ |
| Bài 1.3 | 3,5 | Làm bài tập 1.2.5 | Điền dạng sóng từng chu kỳ |
| Bài 1.4 | 4 | Làm bài tập 1.3.4 | Vẽ sơ đồ trạng thái, lập ngân sách thời gian |
| Đánh giá | 0,5 | Đọc phần Tổng kết | Trả lời câu hỏi cuối chương |

Với mỗi ví dụ, nên che phần lời giải, tự làm từng bước rồi mới đối chiếu. Mỗi mục X.X.X kết thúc bằng ba câu **Luyện nhanh**, làm trong khoảng 5 phút.

## Ký hiệu dùng trong chương

| Ký hiệu | Ý nghĩa |
|---|---|
| b(i) | Bit ở vị trí i, đánh số từ 0 tại LSB |
| `0x…` | Số viết ở hệ hex |
| ā, a·b, a + b, a ⊕ b | NOT, AND, OR, XOR |
| q, q⁺ | Giá trị hiện tại và giá trị ngay sau cạnh lên của clock |
| ⌈x⌉ | Số nguyên nhỏ nhất không nhỏ hơn x |
| T, f | Chu kỳ và tần số clock, f = 1 / T |

---

## Bài 1.1 Hệ đếm và số nhị phân

**Mục tiêu bài học**
- Chuyển đổi số giữa các hệ thập phân, nhị phân và hex.
- Đọc và viết số âm ở dạng bù 2.
- Phân biệt cờ nhớ với cờ tràn; tính đúng độ rộng của số.

Mạch số chỉ lưu và biến đổi các bit. Ý nghĩa của những bit đó, là số đếm, nhiệt độ hay mẫu âm thanh, do người thiết kế quy định. Bài này trình bày các quy ước quan trọng nhất và những lỗi phát sinh khi áp dụng sai quy ước.

**Câu hỏi khởi động.** Trong số thập phân 507, chữ số 5 đóng góp giá trị bao nhiêu? Vì sao?

### 1.1.1 Bit và hệ đếm theo vị trí

Mục này đi từ tín hiệu điện áp trong mạch đến con số mà tín hiệu đó biểu diễn.

#### 1.1.1.1 Tín hiệu số và bit

**a) Hai mức logic**

Trong mạch số, điện áp trên một dây chỉ được hiểu theo hai mức. Điện áp thấp ứng với giá trị 0, điện áp cao ứng với giá trị 1. Mỗi giá trị 0 hoặc 1 gọi là một **bit** (binary digit).

Giữa hai mức có một vùng không xác định. Tín hiệu chỉ được đi qua vùng này trong lúc chuyển mức, không được dừng lại ở đó.

![Hình 1.1. Hai mức logic và khả năng chịu nhiễu.](hinh/muc_logic.svg)

*Hình 1.1. Hai mức logic và khả năng chịu nhiễu.*

**b) Khả năng chịu nhiễu**

Điện áp thực tế luôn dao động do nhiễu. Trong Hình 1.1, tín hiệu dao động liên tục nhưng vẫn nằm trong đúng vùng, nên bit đọc được không đổi.

Nếu dùng 10 mức điện áp cho 10 chữ số thập phân, khoảng cách giữa hai mức sẽ rất hẹp. Một dao động nhỏ cũng đủ làm mức này bị nhận nhầm thành mức khác. Vì vậy, mạch số dùng hai mức.

**c) Ví dụ**

*(số minh họa)* Một đầu vào coi điện áp dưới 0,8 V là 0 và trên 2,0 V là 1.

- Tín hiệu 0,2 V bị nhiễu cộng thêm 0,4 V thành 0,6 V: vẫn đọc là 0.
- Tín hiệu 3,3 V bị nhiễu làm giảm 0,5 V còn 2,8 V: vẫn đọc là 1.
- Tín hiệu 1,4 V nằm giữa hai ngưỡng: không bảo đảm đọc được giá trị nào.

#### 1.1.1.2 Nhóm bit

**a) Nibble, byte và word**

Một bit chỉ phân biệt được hai trường hợp, nên các bit được dùng theo nhóm.

| Tên | Số bit | Số mẫu khác nhau |
|---|---|---|
| Bit | 1 | 2 |
| Nibble | 4 | 16 |
| Byte | 8 | 256 |
| Word | tùy hệ thống, thường là 32 | 4 294 967 296 (với 32 bit) |

*Bảng 1.1. Các nhóm bit thường gặp.*

**b) MSB, LSB và cách đánh số**

Bit ngoài cùng bên trái có trọng số lớn nhất, gọi là **MSB** (most significant bit). Bit ngoài cùng bên phải có trọng số nhỏ nhất, gọi là **LSB** (least significant bit).

![Hình 1.2. Vị trí bit, nibble và byte.](hinh/nhom_bit.svg)

*Hình 1.2. Vị trí bit, nibble và byte.*

Vị trí được đánh số từ 0 tại LSB. Nhóm 8 bit được ký hiệu `[7:0]`, đọc là "từ bit 7 xuống bit 0". Cách ghi này được dùng nguyên vẹn trong SystemVerilog.

**c) Số mẫu của n bit**

Mỗi bit thêm vào làm số mẫu tăng gấp đôi. Nhóm n bit vì vậy có 2^n mẫu khác nhau.

**d) Ví dụ**

Với mẫu 1101_0110 trong Hình 1.2: MSB bằng 1, LSB bằng 0, bit 5 bằng 0, nibble cao là 1101 và nibble thấp là 0110. Dấu gạch dưới chỉ để dễ đọc, không làm đổi giá trị.

> **Lưu ý.** Bit thứ nhất tính từ bên phải là bit 0, không phải bit 1. Nhóm 8 bit không có bit 8.

#### 1.1.1.3 Hệ đếm theo vị trí

**a) Trọng số của chữ số**

Trong hệ thập phân, 507 = 5·100 + 0·10 + 7·1. Cùng một chữ số nhưng đứng ở vị trí khác nhau thì đóng góp giá trị khác nhau. Giá trị nhân với chữ số gọi là **trọng số** của vị trí đó.

**b) Hệ 10, hệ 2 và hệ 16**

Ba hệ đếm chỉ khác nhau ở cơ số, tức là số chữ số được dùng.

| Hệ đếm | Cơ số | Chữ số | Trọng số từ phải sang trái |
|---|---|---|---|
| Thập phân | 10 | 0 – 9 | 1, 10, 100, 1000, … |
| Nhị phân | 2 | 0, 1 | 1, 2, 4, 8, 16, … |
| Hex (thập lục phân) | 16 | 0 – 9, A – F | 1, 16, 256, 4096, … |

*Bảng 1.2. Ba hệ đếm dùng trong thiết kế số.*

**c) Công thức tổng quát**

Số nhị phân không dấu n bit b(n−1)…b(1)b(0) có giá trị:

X = Σ b(i) · 2^i, với i từ 0 đến n − 1  (1.1)

Nói cách khác, giá trị của số là tổng trọng số của các bit bằng 1.

**d) Ví dụ**

![Hình 1.3. Giá trị của 1101_0110 là tổng trọng số các bit bằng 1.](hinh/trong_so.svg)

*Hình 1.3. Giá trị của 1101_0110 là tổng trọng số các bit bằng 1.*

Cùng cách tính với hệ 16: 0xD6 = 13·16 + 6·1 = 214, trong đó chữ số D có giá trị 13. Tiền tố `0x` cho biết số được viết ở hệ hex.

**Luyện nhanh.**

- a) Trong mẫu 0011_1000, những bit nào bằng 1?
- b) Nhóm 6 bit có bao nhiêu mẫu khác nhau?
- c) Tính giá trị của 1001_0001.

### 1.1.2 Chuyển đổi hệ đếm

Người thiết kế nghĩ bằng số thập phân, mạch lưu số nhị phân, còn công cụ thường hiển thị hex. Mục này trình bày cách chuyển đổi giữa ba hệ.

#### 1.1.2.1 Chuyển đổi nhị phân sang thập phân

**a) Cơ sở**

Phép chuyển đổi áp dụng trực tiếp công thức (1.1): cộng trọng số của các bit bằng 1.

**b) Các lũy thừa của 2 thường dùng**

| n | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2^n | 1 | 2 | 4 | 8 | 16 | 32 | 64 | 128 | 256 | 512 | 1024 |

*Bảng 1.3. Các lũy thừa của 2 cần ghi nhớ.*

Các giá trị lớn hơn được suy ra nhanh từ 2^10 ≈ 1000. Ví dụ, 2^20 ≈ 1 triệu, 2^30 ≈ 1 tỷ và 2^27 = 2^7 · 2^20 ≈ 128 triệu.

**c) Các bước thực hiện**

1. Ghi trọng số trên từng bit, bắt đầu từ 1 ở LSB.
2. Giữ lại trọng số của các bit bằng 1.
3. Cộng các trọng số đó.

**d) Ví dụ**

Đổi 0100_1101: các bit bằng 1 có trọng số 64, 8, 4 và 1. Kết quả là 64 + 8 + 4 + 1 = 77.

> **Lưu ý.** Số lẻ luôn có LSB bằng 1, số chẵn luôn có LSB bằng 0. Đây là cách phát hiện nhanh kết quả sai.

#### 1.1.2.2 Chuyển đổi thập phân sang nhị phân

**a) Phương pháp trừ trọng số**

Lần lượt trừ đi trọng số lớn nhất còn trừ được. Mỗi trọng số đã trừ ứng với một bit bằng 1.

Ví dụ với 214:

1. 214 − 128 = 86, nên bit 7 bằng 1.
2. 86 − 64 = 22, nên bit 6 bằng 1.
3. 22 nhỏ hơn 32, nên bit 5 bằng 0.
4. 22 − 16 = 6, nên bit 4 bằng 1.
5. 6 nhỏ hơn 8, nên bit 3 bằng 0.
6. 6 − 4 = 2 và 2 − 2 = 0, nên bit 2 và bit 1 bằng 1, bit 0 bằng 0.

Kết quả là 1101_0110.

**b) Phương pháp chia liên tiếp**

Khi chia một số cho 2, số dư chính là LSB. Thương là phần còn lại sau khi bỏ bit đó. Lặp lại phép chia sẽ lấy ra lần lượt từng bit.

![Hình 1.4. Đổi 214 sang nhị phân bằng phép chia liên tiếp cho 2.](hinh/chia_lien_tiep.svg)

*Hình 1.4. Đổi 214 sang nhị phân bằng phép chia liên tiếp cho 2.*

Phép chia dừng khi thương bằng 0. Đọc các số dư theo chiều ngược lại, từ số dư cuối cùng về số dư đầu tiên, được 1101_0110.

**c) Lựa chọn phương pháp**

- Phương pháp trừ trọng số nhanh khi tính nhẩm với số có tối đa 8 bit.
- Phương pháp chia liên tiếp áp dụng máy móc được cho mọi số và dễ viết thành chương trình.

**d) Kiểm tra kết quả**

Đổi ngược về thập phân: 128 + 64 + 16 + 4 + 2 = 214, đúng với số ban đầu.

> **Lưu ý.** Số dư đầu tiên là LSB, không phải MSB. Với số 13, các số dư lần lượt là 1, 0, 1, 1. Đọc đúng chiều được 1101; đọc sai chiều được 1011, tức là 11.

#### 1.1.2.3 Chuyển đổi nhị phân và hex

**a) Quan hệ 4 bit với 1 chữ số hex**

Bốn bit có đúng 16 mẫu, bằng số chữ số của hệ 16. Mỗi nhóm 4 bit vì vậy ứng với đúng một chữ số hex, không cần tính toán giữa các nhóm.

![Hình 1.5. Mỗi nhóm 4 bit ứng với một chữ số hex.](hinh/nhi_phan_hex.svg)

*Hình 1.5. Mỗi nhóm 4 bit ứng với một chữ số hex.*

**b) Bảng 16 giá trị**

| Nhị phân | Hex | Nhị phân | Hex | Nhị phân | Hex | Nhị phân | Hex |
|---|---|---|---|---|---|---|---|
| 0000 | 0 | 0100 | 4 | 1000 | 8 | 1100 | C |
| 0001 | 1 | 0101 | 5 | 1001 | 9 | 1101 | D |
| 0010 | 2 | 0110 | 6 | 1010 | A | 1110 | E |
| 0011 | 3 | 0111 | 7 | 1011 | B | 1111 | F |

*Bảng 1.4. Chuyển đổi giữa nhóm 4 bit và hex.*

**c) Các bước thực hiện**

1. Chia dãy bit thành nhóm 4 bit, **bắt đầu từ bên phải**.
2. Nếu nhóm trái cùng thiếu bit, thêm các bit 0 vào bên trái. Cách này áp dụng cho số không dấu.
3. Tra từng nhóm theo Bảng 1.4.

Chiều ngược lại: thay mỗi chữ số hex bằng 4 bit tương ứng.

**d) Ví dụ**

- 10_1101_0011 có 10 bit. Chia nhóm từ phải được 10, 1101, 0011; thêm 0 thành 0010, 1101, 0011. Kết quả là 0x2D3.
- 0x3C = 0011_1100 = 32 + 16 + 8 + 4 = 60.

**Liên hệ FPGA.** Vivado thường hiển thị tín hiệu nhiều bit ở dạng hex. Đọc nhanh Bảng 1.4 giúp ích trực tiếp khi gỡ lỗi.

#### 1.1.2.4 Số bit cần thiết

**a) Số bit cho N giá trị**

Một mạch cần phân biệt N giá trị, từ 0 đến N − 1. Nhóm n bit có 2^n mẫu, nên cần 2^n ≥ N:

n = ⌈log₂ N⌉, với N ≥ 2  (1.2)

Cách tính nhanh là tìm lũy thừa của 2 nhỏ nhất không nhỏ hơn N.

**b) Số bit cho giá trị lớn nhất N**

Nếu phải biểu diễn được cả giá trị N, có N + 1 giá trị từ 0 đến N. Số bit cần là ⌈log₂(N + 1)⌉.

Hai công thức chỉ cho kết quả khác nhau khi N là lũy thừa của 2.

| Yêu cầu | Các giá trị | Số bit |
|---|---|---|
| Đếm 8 giá trị | 0 – 7 | 3 |
| Lưu được số 8 | 0 – 8 | 4 |
| Đếm 200 giá trị | 0 – 199 | 8 |
| Lưu được số 200 | 0 – 200 | 8 |

*Bảng 1.5. Số bit theo hai cách phát biểu yêu cầu.*

**c) Ví dụ**

Board Arty có clock 100 MHz. Bộ đếm một giây cần đếm N = 100 000 000 chu kỳ, từ 0 đến 99 999 999.

1. 2^26 = 67 108 864 < N, chưa đủ.
2. 2^27 = 134 217 728 ≥ N, đủ.
3. Bộ đếm cần 27 bit.

Nếu chỉ dùng 26 bit, bộ đếm quay về 0 sau khoảng 0,67 giây và LED nháy nhanh hơn yêu cầu.

**Liên hệ FPGA.** Mỗi bit của bộ đếm cần một phần tử nhớ gọi là flip-flop (mục 1.3.1). Chọn dư độ rộng làm tốn tài nguyên, chọn thiếu làm mạch chạy sai.

#### 1.1.2.5 Hằng số trong SystemVerilog

**a) Ba thành phần của hằng số**

Trong SystemVerilog, hằng số thường được viết theo dạng *độ rộng* `'` *cơ số* *giá trị*.

| Cách viết | Độ rộng | Cơ số | Giá trị |
|---|---|---|---|
| `8'b1101_0110` | 8 bit | nhị phân (b) | 214 |
| `8'hD6` | 8 bit | hex (h) | 214 |
| `8'd214` | 8 bit | thập phân (d) | 214 |

*Bảng 1.6. Ba cách viết cùng một hằng số.*

**b) Ý nghĩa của độ rộng**

Độ rộng là số bit thật trong phần cứng, không phải số chữ số. `8'hD6` có hai chữ số hex nhưng rộng 8 bit.

**c) Ví dụ**

Hằng số 5 dùng trong mạch 4 bit được viết là `4'd5`, `4'h5` hoặc `4'b0101`. Cả ba tạo ra cùng một mẫu bit.

Ở chương này, người học chỉ cần đọc được ba cách viết trên. Chương 5 trình bày đầy đủ cú pháp.

**Luyện nhanh.**

- a) Đổi 0x3C sang thập phân.
- b) Đổi 77 sang nhị phân 8 bit.
- c) Cần bao nhiêu bit để biểu diễn các số từ 0 đến 200?

### 1.1.3 Số không dấu và số có dấu

Một cảm biến trong kho lạnh gửi byte 0xF6. Đọc theo công thức (1.1) được 246 °C, một giá trị vô lý. Byte này thực ra biểu diễn −10 °C. Mục này giải thích vì sao.

#### 1.1.3.1 Số không dấu

**a) Định nghĩa**

Số không dấu (unsigned) dùng mọi bit làm trọng số dương. Giá trị được tính theo (1.1).

**b) Miền biểu diễn**

Mẫu nhỏ nhất gồm toàn bit 0, mẫu lớn nhất gồm toàn bit 1. Miền biểu diễn của n bit là từ 0 đến 2^n − 1.

**c) Ví dụ**

| Số bit | Giá trị nhỏ nhất | Giá trị lớn nhất |
|---|---|---|
| 4 | 0 | 15 |
| 8 | 0 | 255 |
| 12 | 0 | 4095 |
| 16 | 0 | 65 535 |

*Bảng 1.7. Miền của số không dấu.*

Số không dấu phù hợp cho số đếm, địa chỉ và kích thước, tức những đại lượng không bao giờ âm.

#### 1.1.3.2 Các phương pháp biểu diễn số âm

**a) Dấu và độ lớn**

MSB dùng làm dấu, các bit còn lại ghi độ lớn. Cách này dễ đọc nhưng có hai số 0 (+0 và −0). Mạch cộng cũng phải so dấu và so độ lớn trước khi tính.

**b) Bù 1**

Số âm được tạo bằng cách đảo mọi bit của số dương. Cách này vẫn có hai số 0.

**c) Bù 2**

Số âm được tạo bằng cách đảo mọi bit rồi cộng 1. Cách này chỉ có một số 0 và dùng được mạch cộng thông thường cho cả số âm lẫn số dương.

| Giá trị | Dấu và độ lớn | Bù 1 | Bù 2 |
|---|---|---|---|
| +10 | 0000_1010 | 0000_1010 | 0000_1010 |
| −10 | 1000_1010 | 1111_0101 | 1111_0110 |
| Số cách viết số 0 | 2 | 2 | 1 |
| Miền với 8 bit | −127 đến 127 | −127 đến 127 | −128 đến 127 |

*Bảng 1.8. Ba phương pháp biểu diễn số âm.*

**d) Lựa chọn trong thực tế**

Hầu hết hệ thống số hiện nay dùng bù 2 cho số nguyên có dấu. Từ đây về sau, "số có dấu" được hiểu là số bù 2.

**e) Ví dụ**

Với 4 bit, số −3 được viết theo ba cách: 1011 (dấu và độ lớn), 1100 (bù 1), 1101 (bù 2). Cộng +3 = 0011 với dạng bù 2: 0011 + 1101 = 1_0000. Giữ 4 bit thấp được 0000, đúng bằng 0 mà không cần xử lý dấu.

#### 1.1.3.3 Số bù 2

**a) Trọng số âm của MSB**

Trong số bù 2 (two's complement), mọi bit giữ nguyên trọng số, riêng MSB có trọng số âm:

X = −b(n−1) · 2^(n−1) + Σ b(i) · 2^i, với i từ 0 đến n − 2  (1.3)

Tổng của mọi trọng số dương là 2^(n−1) − 1, nhỏ hơn trọng số của MSB. Vì vậy, số âm khi và chỉ khi MSB bằng 1. MSB còn được gọi là **bit dấu**.

**b) Vòng số 4 bit**

![Hình 1.6. Vòng số 4 bit: mẫu bit, giá trị không dấu và giá trị bù 2.](hinh/vong_bu2.svg)

*Hình 1.6. Vòng số 4 bit: mẫu bit, giá trị không dấu và giá trị bù 2.*

Đi một bước theo chiều kim đồng hồ là cộng 1. Sau mẫu 1111 là mẫu 0000, vì bit nhớ thứ năm không có chỗ lưu. Mẫu đứng ngay trước 0000 vì thế đóng vai trò của −1.

Giá trị bù 2 tăng đều trên cả vòng và chỉ bị ngắt tại một chỗ, giữa +7 và −8.

**c) Miền biểu diễn**

−2^(n−1) ≤ X ≤ 2^(n−1) − 1  (1.4)

Phía âm nhiều hơn phía dương một giá trị, vì số 0 chiếm một mẫu có MSB bằng 0. Với 8 bit, miền là −128 đến 127.

**d) Ví dụ**

Tìm giá trị có dấu của 0xF6:

1. Viết nhị phân: 1111_0110. MSB bằng 1 nên số âm.
2. Theo (1.3): −128 + 64 + 32 + 16 + 4 + 2 = −10.

Cách tính nhanh: khi MSB bằng 1, lấy giá trị không dấu trừ 2^n. Ở đây 246 − 256 = −10.

#### 1.1.3.4 Phép đổi dấu

**a) Quy tắc đảo bit và cộng 1**

−X = NOT(X) + 1, giữ n bit thấp  (1.5)

Quy tắc dùng được cho cả hai chiều, từ số dương sang số âm và ngược lại.

**b) Cơ sở của quy tắc**

X và NOT(X) cộng lại được toàn bit 1, tức là 2^n − 1. Do đó X + NOT(X) + 1 = 2^n. Khi chỉ giữ n bit, 2^n trở thành 0. Hai số có tổng bằng 0 là hai số đối nhau.

**c) Ví dụ**

Biểu diễn −10 bằng 8 bit:

1. 10 = 0000_1010.
2. Đảo bit: 1111_0101.
3. Cộng 1: 1111_0110 = 0xF6.

Áp dụng tiếp cho 0x9C = 1001_1100. Đảo bit được 0110_0011, cộng 1 được 0110_0100 = 100. Vậy 0x9C là −100.

**d) Trường hợp số âm nhỏ nhất**

Với 8 bit, đổi dấu 0x80 (−128): đảo bit được 0111_1111, cộng 1 được 1000_0000, tức lại là −128. Số +128 nằm ngoài miền (1.4) nên không biểu diễn được.

> **Lưu ý.** Mạch tính trị tuyệt đối 8 bit cho kết quả sai với đầu vào −128, trừ khi đầu ra được mở rộng thành 9 bit có dấu hoặc được hiểu là số không dấu.

#### 1.1.3.5 Hai cách hiểu của một mẫu bit

**a) So sánh hai cách hiểu**

![Hình 1.7. Hai cách hiểu cùng một mẫu 8 bit.](hinh/hai_cach_hieu.svg)

*Hình 1.7. Hai cách hiểu cùng một mẫu 8 bit.*

- Khi MSB bằng 0, hai cách hiểu cho cùng giá trị.
- Khi MSB bằng 1, giá trị có dấu nhỏ hơn giá trị không dấu đúng 2^n.

**b) Trách nhiệm quy định kiểu số**

Dãy bit không chứa thông tin nó có dấu hay không. Phía gửi và phía nhận phải thống nhất quy ước. Trong SystemVerilog, người thiết kế khai báo kiểu có dấu bằng từ khóa `signed` (chương 8).

**c) Ví dụ**

| Mẫu bit | Hex | Không dấu | Có dấu |
|---|---|---|---|
| 0000_0101 | 0x05 | 5 | 5 |
| 0111_1111 | 0x7F | 127 | 127 |
| 1000_0000 | 0x80 | 128 | −128 |
| 1111_0110 | 0xF6 | 246 | −10 |
| 1111_1111 | 0xFF | 255 | −1 |

*Bảng 1.9. Một mẫu bit, hai giá trị.*

> **Lưu ý.** So sánh số âm bằng phép so sánh không dấu cho kết quả sai: 0xF6 (−10) bị coi là lớn hơn 0x05 (5). Dấu hiệu nhận biết là mạch chỉ sai khi dữ liệu âm.

**Luyện nhanh.**

- a) Mẫu 0xE0 có giá trị bao nhiêu nếu là số bù 2 rộng 8 bit?
- b) Viết −1 dưới dạng 8 bit.
- c) Nêu miền giá trị của số bù 2 rộng 6 bit.

### 1.1.4 Phép cộng và phép trừ nhị phân

Một mạch cộng hai mẫu âm thanh 8 bit có dấu, 100 và 50. Kết quả đọc ra là −106. Mục này trình bày cách mạch cộng hoạt động và hai loại cờ báo kết quả sai.

#### 1.1.4.1 Phép cộng nhị phân

**a) Phép cộng một cột**

Mỗi cột cộng tối đa ba bit: hai bit của hai số hạng và bit nhớ từ cột bên phải.

| Tổng các bit 1 trong cột | Viết nhị phân | Bit tổng | Bit nhớ |
|---|---|---|---|
| 0 | 00 | 0 | 0 |
| 1 | 01 | 1 | 0 |
| 2 | 10 | 0 | 1 |
| 3 | 11 | 1 | 1 |

*Bảng 1.10. Kết quả của phép cộng một cột.*

**b) Sự lan truyền của bit nhớ**

Phép cộng nhiều bit thực hiện từng cột từ LSB đến MSB. Bit nhớ của mỗi cột được chuyển sang cột bên trái.

![Hình 1.8. Phép cộng 0x64 + 0x32 theo từng cột.](hinh/cong_tung_cot.svg)

*Hình 1.8. Phép cộng 0x64 + 0x32 theo từng cột.*

**c) Kết quả n bit**

Mạch cộng n bit chỉ giữ n bit thấp. Bit nhớ ra khỏi MSB được đưa ra riêng. Phép cộng này được gọi là phép cộng modulo 2^n.

**d) Ví dụ**

0xF0 + 0x20 với 8 bit: 240 + 32 = 272 = 256 + 16. Kết quả 8 bit là 16 = 0x10 và bit nhớ ra bằng 1.

#### 1.1.4.2 Phép trừ bằng số bù 2

**a) Công thức biến đổi**

Trừ B giống như cộng với −B. Theo (1.5):

A − B = A + NOT(B) + 1  (1.6)

Nhờ đó, mạch trừ dùng lại mạch cộng. Chỉ cần đảo các bit của B và đặt bit nhớ vào cột đầu tiên bằng 1.

**b) Ý nghĩa của bit nhớ**

Vế phải của (1.6) có giá trị A − B + 2^n nếu tính đủ bit.

- Khi A ≥ B (không dấu), tổng đạt ít nhất 2^n, nên bit nhớ ra bằng 1.
- Khi A < B, tổng nhỏ hơn 2^n, nên bit nhớ ra bằng 0.

Do đó, trong phép trừ, bit nhớ bằng 0 nghĩa là phải mượn.

**c) Ví dụ**

Tính 0x20 − 0x30 với 8 bit:

1. Đảo số trừ: NOT(0x30) = 0xCF.
2. Cộng: 0x20 + 0xCF + 1 = 0xF0, bit nhớ ra bằng 0.
3. Theo nghĩa có dấu, 0xF0 = −16, đúng với 32 − 48.
4. Bit nhớ bằng 0 cho biết 32 < 48 theo nghĩa không dấu.

> **Lưu ý.** Một số tài liệu và bộ xử lý định nghĩa cờ mượn ngược với bit nhớ này. Khi đọc tài liệu khác, cần xem định nghĩa cờ của tài liệu đó.

#### 1.1.4.3 Cờ nhớ C

**a) Định nghĩa**

Gọi c(n) là bit nhớ ra khỏi MSB. **Cờ nhớ** (carry) là C = c(n).

**b) Ý nghĩa với phép cộng không dấu**

C = 1 khi tổng thật lớn hơn 2^n − 1. Kết quả n bit khi đó nhỏ hơn tổng thật đúng 2^n.

**c) Ví dụ**

Phép 0xF0 + 0x20 có C = 1. Kết quả đọc được là 16, tổng thật là 272, chênh lệch đúng 256.

> **Lưu ý.** Bit nhớ không mất đi vô ích. Nếu lưu thêm C làm bit thứ 9, mạch có kết quả đúng: 1_0001_0000 = 272.

#### 1.1.4.4 Cờ tràn V

**a) Nguyên nhân tràn**

**Tràn** (overflow) xảy ra khi tổng có dấu nằm ngoài miền (1.4). Với 8 bit, 100 + 50 = 150 vượt quá 127. Mẫu bit của 150 được đọc thành 150 − 256 = −106.

**b) Dấu hiệu nhận biết**

- Hai số không âm cộng lại cho kết quả âm: tràn.
- Hai số âm cộng lại cho kết quả không âm: tràn.
- Hai số khác dấu cộng lại không bao giờ tràn, vì tổng nằm giữa hai số đó.

**c) Công thức**

Xét cột MSB, nơi cộng hai bit dấu với bit nhớ c(n−1) từ cột bên phải:

| Hai bit dấu | c(n−1) | c(n) | Dấu kết quả | Nhận xét |
|---|---|---|---|---|
| 0 và 0 | 0 | 0 | 0 | Đúng |
| 0 và 0 | 1 | 0 | 1 | **Tràn** |
| 1 và 1 | 0 | 1 | 0 | **Tràn** |
| 1 và 1 | 1 | 1 | 1 | Đúng |
| khác nhau | 0 hoặc 1 | bằng c(n−1) | – | Không thể tràn |

*Bảng 1.11. Tràn xảy ra đúng khi c(n) khác c(n−1).*

Từ bảng suy ra:

V = c(n) ⊕ c(n−1)  (1.7)

**d) Ví dụ**

Phép 0x64 + 0x32 trong Hình 1.8: bit nhớ vào MSB bằng 1, bit nhớ ra khỏi MSB bằng 0. Vậy V = 1. Kiểm tra bằng dấu: hai số dương cho kết quả 0x96 có MSB bằng 1, đúng là tràn.

#### 1.1.4.5 Phân biệt cờ C và cờ V

**a) Bốn trường hợp**

Hai cờ độc lập với nhau, nên có đủ bốn tổ hợp.

![Hình 1.9. Bốn tổ hợp của cờ C và cờ V với phép cộng 8 bit.](hinh/bon_truong_hop_cv.svg)

*Hình 1.9. Bốn tổ hợp của cờ C và cờ V với phép cộng 8 bit.*

**b) Cờ tương ứng với từng kiểu số**

| Kiểu dữ liệu | Cờ cần xem | Cờ không dùng |
|---|---|---|
| Không dấu | C | V |
| Có dấu | V | C |

*Bảng 1.12. Chọn cờ theo kiểu dữ liệu.*

Mạch cộng không biết dữ liệu có dấu hay không. Nó tạo cùng một mẫu bit trong cả hai trường hợp. Người thiết kế phải chọn đúng cờ.

**c) Ví dụ**

Phép 0xF0 + 0x20 cho C = 1, V = 0. Nếu dữ liệu là số đếm không dấu, kết quả 16 là sai vì tổng thật bằng 272. Nếu dữ liệu là nhiệt độ có dấu, kết quả 16 là đúng vì −16 + 32 = 16.

> **Lưu ý.** Lỗi thường gặp là dùng C để kiểm tra tràn cho số có dấu. Phép −16 + 32 có C = 1 nhưng kết quả hoàn toàn đúng.

#### 1.1.4.6 Các phương pháp xử lý tràn

**a) Quay vòng**

Mạch giữ n bit thấp và bỏ qua phần tràn. Cách này không tốn thêm mạch, phù hợp với bộ đếm quay vòng. Với tín hiệu âm thanh hoặc điều khiển, kết quả nhảy từ giá trị lớn nhất sang giá trị nhỏ nhất và gây sai lệch lớn.

**b) Bão hòa**

Khi tràn, mạch trả về giá trị biên gần nhất (saturation). Kết quả vẫn sai nhưng sai lệch nhỏ hơn nhiều. Cách này cần thêm mạch phát hiện tràn và một bộ chọn.

![Hình 1.10. Kết quả 8 bit có dấu khi tổng thật tăng dần.](hinh/quay_vong_bao_hoa.svg)

*Hình 1.10. Kết quả 8 bit có dấu khi tổng thật tăng dần.*

**c) Tăng độ rộng**

Mạch dùng thêm bit cho kết quả, nên tràn không thể xảy ra. Cách này cho kết quả chính xác nhưng tốn thêm tài nguyên. Mục 1.1.5.3 trình bày cách tính số bit cần thêm.

**d) Ví dụ**

Tính 100 + 50 bằng ba cách:

| Phương pháp | Kết quả | Sai lệch |
|---|---|---|
| Quay vòng, 8 bit | −106 | 256 |
| Bão hòa, 8 bit | 127 | 23 |
| Tăng độ rộng, 9 bit | 150 | 0 |

*Bảng 1.13. Ba phương pháp xử lý tràn.*

**Liên hệ FPGA.** Phép cộng trong mã nguồn không tự báo tràn. Nếu thiết kế cần cờ V hoặc bão hòa, người thiết kế phải tự mô tả mạch đó.

**Luyện nhanh.**

- a) Tính 0x50 + 0x50 với 8 bit; ghi C và V.
- b) Tính 0xFF + 0x01 với 8 bit; ghi C và V.
- c) Tính 0x10 − 0x20 với 8 bit; ghi C.

### 1.1.5 Độ rộng của số

Trong phần mềm, số nguyên thường rộng 32 bit. Trong phần cứng, mỗi tín hiệu có độ rộng riêng. Mục này trình bày cách thay đổi độ rộng mà không làm sai giá trị.

#### 1.1.5.1 Mở rộng số

**a) Mở rộng bằng 0**

Với số không dấu, các bit thêm vào bên trái đều bằng 0. Trọng số mới nhân với 0 nên giá trị không đổi.

**b) Mở rộng dấu**

Với số có dấu, các bit thêm vào lặp lại bit dấu (sign extension).

![Hình 1.11. Mở rộng 0xF6 từ 8 lên 16 bit theo hai cách.](hinh/mo_rong_dau.svg)

*Hình 1.11. Mở rộng 0xF6 từ 8 lên 16 bit theo hai cách.*

**c) Cơ sở của mở rộng dấu**

Khi thêm một bit 1 vào trước số âm n bit:

- bit dấu cũ đổi trọng số từ −2^(n−1) thành +2^(n−1);
- bit mới đóng góp −2^n.

Tổng hai phần là −2^n + 2^(n−1) = −2^(n−1), đúng bằng đóng góp cũ. Giá trị vì vậy không đổi.

**d) Ví dụ**

| Số 8 bit | Kiểu | Số 16 bit | Giá trị |
|---|---|---|---|
| 0x45 | có dấu | 0x0045 | 69 |
| 0xF6 | có dấu | 0xFFF6 | −10 |
| 0xF6 | không dấu | 0x00F6 | 246 |

*Bảng 1.14. Mở rộng từ 8 lên 16 bit.*

#### 1.1.5.2 Thu hẹp số

**a) Điều kiện bảo toàn giá trị**

Thu hẹp là bỏ các bit cao. Giá trị được giữ nguyên khi:

- số không dấu: mọi bit bị bỏ đều bằng 0;
- số có dấu: mọi bit bị bỏ đều bằng bit dấu của số sau khi thu hẹp.

**b) Hậu quả của việc mất bit**

Nếu điều kiện không thỏa, kết quả sai mà mạch không báo gì. Trường hợp nguy hiểm nhất là số dương trở thành số âm.

**c) Ví dụ**

Thu hẹp từ 12 bit có dấu xuống 8 bit:

- 0xFF6 = −10. Bốn bit bị bỏ là 1111, bit dấu mới bằng 1: thỏa điều kiện. Kết quả 0xF6 = −10.
- 0x0C8 = 200. Bốn bit bị bỏ là 0000, bit dấu mới bằng 1: không thỏa. Kết quả 0xC8 = −56, sai.

#### 1.1.5.3 Độ rộng của kết quả

**a) Tổng hai số**

Tổng của hai số n bit cùng kiểu cần n + 1 bit. Ví dụ, 255 + 255 = 510, cần 9 bit.

**b) Tổng M số**

n_tổng = n + ⌈log₂ M⌉  (1.8)

Công thức đúng cho cả số không dấu và có dấu, với điều kiện mọi số hạng cùng kiểu và được mở rộng đúng cách.

**c) Tích hai số**

Tích của số a bit và số b bit chứa vừa trong a + b bit, khi hai số cùng kiểu.

Kiểm tra với 8 bit:

- không dấu: 255 · 255 = 65 025, nhỏ hơn 65 536 = 2^16;
- có dấu: (−128) · (−128) = 16 384, nằm trong miền của 16 bit có dấu.

**d) Ví dụ**

Bộ lọc cộng 64 tích, mỗi tích của hai số có dấu 16 bit:

1. Mỗi tích rộng 16 + 16 = 32 bit.
2. Tổng 64 tích cần 32 + ⌈log₂ 64⌉ = 38 bit.

#### 1.1.5.4 Lỗi độ rộng thường gặp

**a) Thiếu mở rộng dấu**

Một mạch cộng −10 (8 bit) với 300 bằng bộ cộng 16 bit và nhận được 546 thay vì 290.

- Mở rộng đúng: 0xFFF6 + 0x012C = 0x0122 = 290.
- Mở rộng sai bằng 0: 0x00F6 + 0x012C = 0x0222 = 546.

Kết quả sai lệch đúng 256 = 2^8. Khi sai lệch bằng đúng một lũy thừa của 2, cần kiểm tra ngay độ rộng và cách mở rộng.

**b) Thiếu bit cho kết quả**

Tính trung bình hai số không dấu 8 bit, 200 và 100, bằng cách cộng rồi chia 2. Nếu tổng chỉ rộng 8 bit, 300 trở thành 44 và trung bình thành 22. Nếu tổng rộng 9 bit, kết quả là 150.

**c) Bảng chẩn đoán**

| Hiện tượng | Nguyên nhân có thể |
|---|---|
| Kết quả lệch đúng 2^k | Thiếu mở rộng dấu hoặc mất bit nhớ |
| Chỉ sai khi dữ liệu âm | Dùng phép so sánh hoặc mở rộng không dấu |
| Chỉ sai khi dữ liệu lớn | Thiếu bit cho kết quả |
| Số lớn đột ngột thành số âm | Tràn hoặc thu hẹp sai |

*Bảng 1.15. Chẩn đoán lỗi độ rộng.*

**Luyện nhanh.**

- a) Mở rộng số có dấu 0x85 từ 8 lên 16 bit.
- b) Mở rộng số không dấu 0x85 từ 8 lên 16 bit.
- c) Tổng của 5 số 10 bit cần bao nhiêu bit?

### 1.1.6 Thực hành mô phỏng bộ cộng 8 bit

Mã nguồn đã có sẵn trong `labs/C01/`. Người học chạy mô phỏng, quan sát và đối chiếu với kết quả tính tay.

#### 1.1.6.1 Mục đích và chuẩn bị

**a) Mục đích**

- Xem cùng một phép cộng ở ba cách đọc: hex, không dấu và có dấu.
- Kiểm chứng cờ C và cờ V đã học ở mục 1.1.4.

**b) Công cụ và file**

| Thành phần | Vai trò |
|---|---|
| Icarus Verilog | Chương trình mô phỏng, có trong OSS CAD Suite |
| `labs/C01/rtl/add8.sv` | Bộ cộng 8 bit |
| `labs/C01/tb/tb_add8.sv` | Chương trình thử (testbench), đưa số vào và in kết quả |
| `labs/C01/scripts/chay_mo_phong.sh` | Lệnh chạy |

*Bảng 1.16. Các file của bài thực hành.*

**c) Dự đoán trước khi chạy**

Tính tay kết quả hex, C và V của bốn phép cộng: 0x10 + 0x20; 0xF0 + 0x20; 0x64 + 0x32; 0x80 + 0x90. Ghi ra giấy.

#### 1.1.6.2 Các bước tiến hành

1. Mở terminal tại thư mục `FPGA_BASIC` và nạp công cụ: `source ~/tools/oss-cad-suite/environment`.
2. Chạy mô phỏng: `./labs/C01/scripts/chay_mo_phong.sh`.
3. So sánh từng dòng in ra với dự đoán.
4. Mở file `tb_add8.sv`, tìm dòng "Them phep cong cua nguoi hoc tai day" và thêm bên dưới dòng `thu(8'h7F, 8'h01);`.
5. Chạy lại bước 2 và quan sát dòng mới.
6. Tự thêm một phép cộng có C = 1, V = 0 và một phép cộng có C = 0, V = 1.
7. Xem dạng sóng: `gtkwave labs/C01/build/add8.vcd`. Thêm tín hiệu `s` hai lần; bấm chuột phải vào từng tín hiệu, mở **Data Format** và chọn **Decimal** cho một tín hiệu, **Signed Decimal** cho tín hiệu còn lại.

#### 1.1.6.3 Kết quả và nhận xét

**a) Kết quả cần thấy**

```text
     hex      |    khong dau    |       co dau       | co
 10 + 20 = 30 |  16 +  32 =  48 |   16 +   32 =   48 | C=0 V=0
 f0 + 20 = 10 | 240 +  32 =  16 |  -16 +   32 =   16 | C=1 V=0
 64 + 32 = 96 | 100 +  50 = 150 |  100 +   50 = -106 | C=0 V=1
 80 + 90 = 10 | 128 + 144 =  16 | -128 + -112 =   16 | C=1 V=1
So loi: 0
```

**b) Nghiệm thu**

- [ ] Bốn dòng đầu khớp với dự đoán trên giấy.
- [ ] Dòng `7f + 01` cho kết quả 80, C = 0, V = 1.
- [ ] Hai phép cộng tự thêm có đúng cờ yêu cầu.
- [ ] Dòng cuối ghi `So loi: 0`.

**c) Nhận xét**

Cột hex giống nhau cho cả hai cách hiểu, vì mạch chỉ tạo ra một mẫu bit. Chỉ cách in của testbench là khác nhau.

Câu hỏi: trong file `add8.sv`, cờ V được tính bằng cách so dấu, không dùng công thức (1.7). Hai cách có tương đương không? Dùng Bảng 1.11 để giải thích.

**Trạng thái mã nguồn:** đã lint bằng Verilator và đã mô phỏng bằng Icarus Verilog; chưa tổng hợp bằng Vivado, chưa chạy trên board.

### 1.1.7 Bài tập

#### 1.1.7.1 Bài tập cơ bản

**Đề bài**

- a) Đổi 183 sang nhị phân 8 bit và hex.
- b) Mẫu bit ở câu a có giá trị bao nhiêu nếu hiểu là số bù 2?
- c) Biểu diễn −100 bằng số bù 2 rộng 8 bit, rồi mở rộng lên 16 bit. Viết cả hai kết quả ở dạng hex.

**Gợi ý.** Xem mục 1.1.2.2, 1.1.3.3 và 1.1.5.1.

**Đáp số.** a) 1011_0111, 0xB7 · b) −73 · c) 0x9C và 0xFF9C.

#### 1.1.7.2 Bài tập vận dụng

**Đề bài**

- a) Thực hiện bốn phép tính sau với độ rộng 8 bit. Ghi kết quả hex, cờ C và cờ V.

| Phép tính | Kết quả | C | V |
|---|---|---|---|
| 0x64 + 0x1B | | | |
| 0x80 + 0xFF | | | |
| 0x7F + 0x01 | | | |
| 0x30 − 0x50 | | | |

- b) Một mạch cộng 16 mẫu, mỗi mẫu rộng 8 bit có dấu. Tổng cần bao nhiêu bit?

**Gợi ý.** Thực hiện phép trừ theo (1.6). Xác định V bằng cách so dấu của hai số thực sự đi vào bộ cộng với dấu của kết quả.

**Đáp số.** a) (0x7F, 0, 0); (0x7F, 1, 1); (0x80, 0, 1); (0xE0, 0, 0) · b) 12 bit.

#### 1.1.7.3 Bài tập nâng cao

**Đề bài**

Một mạch đọc cảm biến nhiệt độ 8 bit có dấu, cộng với hệ số bù 16 bit có dấu bằng 500, rồi lưu kết quả vào thanh ghi 8 bit có dấu. Bảng ghi kết quả thử:

| Nhiệt độ thật | Tổng 16 bit trong mạch | Giá trị trong thanh ghi 8 bit |
|---|---|---|
| 20 | 520 | 8 |
| −10 | 746 | −22 |

- a) Tổng 16 bit nào sai? Sai lệch bao nhiêu và do lỗi gì?
- b) Giải thích vì sao thanh ghi 8 bit ghi 8 thay vì 520.
- c) Nhiệt độ nằm trong khoảng −40 đến 85. Thanh ghi kết quả cần ít nhất bao nhiêu bit có dấu?

**Gợi ý.** Xem Bảng 1.15 và điều kiện thu hẹp ở mục 1.1.5.2.

**Đáp số.** a) Dòng −10; lệch 256; thiếu mở rộng dấu · b) mất các bit cao, 520 − 512 = 8 · c) 11 bit.

### Củng cố bài 1.1

1. Vì sao số bù 2 cho phép dùng chung một bộ cộng cho số có dấu và không dấu?
2. Đổi dấu 0x80 theo quy tắc đảo bit cộng 1 với 8 bit thì được gì? Giải thích.
3. Bộ đếm giây của đồng hồ đếm từ 0 đến 59 cần bao nhiêu bit?

---

## Bài 1.2 Logic tổ hợp

**Mục tiêu bài học**
- Lập bảng sự thật và biểu thức logic từ yêu cầu bằng lời.
- Rút gọn biểu thức bằng đại số Boole và bìa Karnaugh.
- Sử dụng mux, decoder, bộ so sánh và bộ cộng như các khối dựng sẵn.

Bài 1.1 đã xác định cách biểu diễn dữ liệu. Bài này xây dựng mạch xử lý dữ liệu đó, đi từ những cổng đơn giản nhất đến bộ cộng nhiều bit. Phương pháp xuyên suốt là chia một hàm lớn thành nhiều hàm nhỏ giống nhau.

**Câu hỏi khởi động.** Phép cộng 1 + 1 trong hệ nhị phân cho kết quả gồm những bit nào?

### 1.2.1 Cổng logic và bảng sự thật

Một máy cắt chỉ được chạy khi nút khởi động được nhấn, và cửa bảo vệ đã đóng hoặc máy đang ở chế độ bảo trì. Câu này có thể bị hiểu theo hai cách. Mục này trình bày cách mô tả không thể hiểu nhầm.

#### 1.2.1.1 Mạch tổ hợp

**a) Định nghĩa**

**Mạch tổ hợp** (combinational circuit) là mạch có đầu ra chỉ phụ thuộc vào giá trị đầu vào hiện tại.

**b) Đặc điểm**

- Mạch không nhớ quá khứ: cùng một đầu vào luôn cho cùng một đầu ra.
- Đầu ra không đổi ngay lập tức. Sau khi đầu vào đổi, cần một khoảng thời gian ngắn để đầu ra ổn định.

**c) Ví dụ**

Mạch cộng hai số là mạch tổ hợp. Mạch đếm số lần nhấn nút thì không, vì đầu ra phụ thuộc những lần nhấn trước đó.

#### 1.2.1.2 Các cổng logic cơ bản

**a) Ký hiệu**

**Cổng logic** là mạch tổ hợp nhỏ nhất, thực hiện một phép toán trên bit.

![Hình 1.12. Ký hiệu và ý nghĩa của các cổng logic.](hinh/cong_logic.svg)

*Hình 1.12. Ký hiệu và ý nghĩa của các cổng logic.*

**b) Bảng giá trị**

| a | b | AND | OR | XOR | NAND | NOR | XNOR |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 |
| 0 | 1 | 0 | 1 | 1 | 1 | 0 | 0 |
| 1 | 0 | 0 | 1 | 1 | 1 | 0 | 0 |
| 1 | 1 | 1 | 1 | 0 | 0 | 0 | 1 |

*Bảng 1.17. Các cổng logic hai đầu vào.*

**c) Cách viết biểu thức**

Giáo trình viết `a·b` cho AND, `a + b` cho OR, `a ⊕ b` cho XOR và `ā` cho NOT. AND được tính trước OR, giống như nhân được tính trước cộng.

**d) Ứng dụng của cổng XOR**

Giữ một đầu vào của XOR cố định:

- a ⊕ 0 = a: tín hiệu đi qua nguyên vẹn;
- a ⊕ 1 = ā: tín hiệu bị đảo.

Cổng XOR vì vậy hoạt động như một bộ đảo có điều khiển. Tính chất này được dùng trong bộ cộng/trừ ở bài tập 1.2.5.

**e) Ví dụ**

Với a = 1, b = 0: a·b = 0, a + b = 1, a ⊕ b = 1. Biểu thức a + b·ā được tính theo thứ tự ưu tiên: ā = 0, rồi b·ā = 0, rồi 1 + 0 = 1.

#### 1.2.1.3 Bảng sự thật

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

*Bảng 1.18. Hai cách hiểu khác nhau ở các hàng in đậm.*

Theo r₂, máy tự chạy khi bật chế độ bảo trì dù chưa nhấn nút khởi động. Cách hiểu này gây nguy hiểm, nên r₁ là biểu thức đúng ý định. Bảng sự thật giúp phát hiện sự khác biệt trước khi làm mạch.

#### 1.2.1.4 Biểu thức dạng tổng các tích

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

*Bảng 1.19. Mạch biểu quyết hai trên ba.*

Kết quả: y = ā·b·c + a·b̄·c + a·b·c̄ + a·b·c. Biểu thức này đúng nhưng chưa gọn. Mục 1.2.2 rút gọn nó.

**Liên hệ FPGA.** FPGA không ghép từng cổng AND, OR. Nó lưu trực tiếp bảng sự thật trong bảng tra **LUT** (look-up table). Trên họ 7-series, một LUT thực hiện được mọi hàm của 6 biến [1]. Tài nguyên vì vậy phụ thuộc vào số đầu vào nhiều hơn số cổng.

**Luyện nhanh.**

- a) a XOR 1 bằng gì?
- b) Bảng sự thật của mạch 4 đầu vào có bao nhiêu hàng?
- c) Viết a XOR b dưới dạng tổng các tích.

### 1.2.2 Rút gọn biểu thức logic

Hai biểu thức khác nhau có thể mô tả cùng một mạch. Mục này trình bày cách chứng minh hai biểu thức tương đương và cách tìm dạng gọn.

#### 1.2.2.1 Các quy tắc đại số Boole

**a) Bảng quy tắc**

| Tên | Dạng OR | Dạng AND |
|---|---|---|
| Trung hòa | a + 0 = a | a·1 = a |
| Hấp thụ hằng | a + 1 = 1 | a·0 = 0 |
| Lũy đẳng | a + a = a | a·a = a |
| Bù | a + ā = 1 | a·ā = 0 |
| Phân phối | a + b·c = (a + b)·(a + c) | a·(b + c) = a·b + a·c |
| Hấp thụ | a + a·b = a | a·(a + b) = a |

*Bảng 1.20. Quy tắc đại số Boole.*

**b) Ý tưởng rút gọn**

Nếu hai tích chỉ khác nhau ở một biến, biến đó không ảnh hưởng đến kết quả và có thể bỏ: x·a + x·ā = x·(a + ā) = x.

**c) Ví dụ**

Rút gọn biểu thức của mạch biểu quyết ở Bảng 1.19:

1. Xuất phát từ y = ā·b·c + a·b̄·c + a·b·c̄ + a·b·c.
2. Theo quy tắc lũy đẳng, viết a·b·c ba lần và ghép với từng tích còn lại:
   y = (ā·b·c + a·b·c) + (a·b̄·c + a·b·c) + (a·b·c̄ + a·b·c).
3. Đặt thừa số chung: y = b·c·(ā + a) + a·c·(b̄ + b) + a·b·(c̄ + c).
4. Mỗi ngoặc bằng 1. Kết quả: y = b·c + a·c + a·b.

![Hình 1.13. Mạch biểu quyết sau khi rút gọn.](hinh/mach_bieu_quyet.svg)

*Hình 1.13. Mạch biểu quyết sau khi rút gọn.*

Biểu thức cuối đọc được thành lời: có ít nhất một cặp cảm biến cùng báo 1.

#### 1.2.2.2 Định lý De Morgan

**a) Công thức**

NOT(a·b) = ā + b̄  (1.9)

NOT(a + b) = ā·b̄  (1.10)

Quy tắc nhớ: khi đưa phép đảo vào trong ngoặc, đảo từng biến và đổi AND thành OR hoặc ngược lại.

**b) Cơ sở**

"Không phải cả hai cùng bằng 1" có nghĩa là "ít nhất một biến bằng 0". Đó là nội dung của (1.9). Tương tự, "không có biến nào bằng 1" nghĩa là "cả hai cùng bằng 0".

**c) Ví dụ**

Gọi p và q là tín hiệu báo bận của hai thiết bị. Điều kiện "không có thiết bị nào bận" là NOT(p + q) = p̄·q̄, tức là "thiết bị thứ nhất rảnh và thiết bị thứ hai rảnh".

**Liên hệ FPGA.** De Morgan thường được dùng khi làm việc với tín hiệu tích cực mức thấp, tức tín hiệu có hiệu lực khi bằng 0.

#### 1.2.2.3 Bìa Karnaugh

**a) Cấu tạo**

**Bìa Karnaugh** là bảng sự thật được xếp lại để hai ô kề nhau luôn khác nhau đúng một biến. Vì vậy, thứ tự cột là 00, 01, 11, 10 chứ không phải 00, 01, 10, 11. Hai mép đối diện của bìa cũng được coi là kề nhau.

**b) Quy tắc khoanh nhóm**

1. Mỗi nhóm là hình chữ nhật có 1, 2, 4 hoặc 8 ô.
2. Nhóm càng lớn càng tốt. Nhóm 2, 4, 8 ô bỏ được 1, 2, 3 biến.
3. Mọi ô bằng 1 phải thuộc ít nhất một nhóm.
4. Các nhóm được phép chồng nhau.

Mỗi nhóm cho một tích, gồm những biến không đổi giá trị trong nhóm. Cách này phù hợp với tối đa bốn biến.

**c) Ví dụ**

Hàm f(a, b, c) bằng 1 tại các hàng 1, 3, 5, 6, 7, với a là MSB của số thứ tự hàng.

![Hình 1.14. Bìa Karnaugh của f và hai nhóm.](hinh/karnaugh_3.svg)

*Hình 1.14. Bìa Karnaugh của f và hai nhóm.*

1. Nhóm bốn ô ở hai cột 01 và 11: a và b thay đổi, chỉ c luôn bằng 1. Tích là c.
2. Ô 110 ghép với ô 111: c thay đổi, a và b luôn bằng 1. Tích là a·b.
3. Kết quả: f = c + a·b.

**d) Kiểm tra kết quả**

c = 1 cho các hàng 1, 3, 5, 7. a·b = 1 cho các hàng 6, 7. Hợp lại đúng tập đã cho.

#### 1.2.2.4 Ô tùy chọn

**a) Định nghĩa**

Một số tổ hợp đầu vào không bao giờ xuất hiện trong thực tế. Đầu ra tại đó có thể chọn tùy ý, ký hiệu là X (don't care).

**b) Cách sử dụng**

Coi X là 1 nếu việc đó giúp nhóm lớn hơn; ngược lại coi là 0. Không cần khoanh các ô X đứng riêng.

**c) Ví dụ**

Một chữ số thập phân được mã hóa bằng 4 bit a, b, c, d, với a là MSB. Tìm hàm g bằng 1 khi chữ số lớn hơn hoặc bằng 5. Các mẫu từ 1010 đến 1111 không bao giờ xuất hiện.

![Hình 1.15. Bìa Karnaugh bốn biến có ô tùy chọn.](hinh/karnaugh_4.svg)

*Hình 1.15. Bìa Karnaugh bốn biến có ô tùy chọn.*

1. Nhóm tám ô của hai hàng 11 và 10: chỉ a luôn bằng 1. Tích là a.
2. Nhóm bốn ô ở hàng 01, 11 và cột 01, 11: tích là b·d.
3. Nhóm bốn ô ở hàng 01, 11 và cột 11, 10: tích là b·c.
4. Kết quả: g = a + b·d + b·c.

Kiểm tra: g = 0 với các chữ số 0 đến 4 và g = 1 với các chữ số 5 đến 9.

> **Lưu ý.** Công cụ tổng hợp tự rút gọn logic. Mã nguồn nên ưu tiên dạng dễ đọc, đúng với ý nghĩa của yêu cầu. Kỹ năng rút gọn tay cần khi đọc sơ đồ sau tổng hợp và khi kiểm tra điều kiện logic.

**Luyện nhanh.**

- a) Rút gọn a·b + a·b̄.
- b) Rút gọn a + ā·b.
- c) Viết lại NOT(a·b·c) theo De Morgan.

### 1.2.3 Khối chọn, giải mã và so sánh

Một hệ thống có bốn cảm biến 8 bit nhưng chỉ có một đường truyền. Mạch chọn có 34 đầu vào, nên bảng sự thật có 2^34 hàng. Cách làm từng cổng không còn khả thi. Mục này trình bày ba khối có sẵn chức năng rõ ràng để ghép thành mạch lớn.

#### 1.2.3.1 Bộ chọn kênh

**a) Chức năng**

**Bộ chọn kênh** (multiplexer, mux) đưa một trong nhiều đầu vào ra đầu ra, theo tín hiệu chọn s.

![Hình 1.16. Mux 2:1 và mux 4:1 ghép từ ba mux 2:1.](hinh/mux.svg)

*Hình 1.16. Mux 2:1 và mux 4:1 ghép từ ba mux 2:1.*

**b) Biểu thức**

y = s̄·a + s·b  (1.11)

Mux 4:1: y = s̄1·s̄0·d0 + s̄1·s0·d1 + s1·s̄0·d2 + s1·s0·d3.

Mux chọn một trong N đầu vào cần ⌈log₂ N⌉ bit chọn.

**c) Khác biệt với lệnh rẽ nhánh**

Trong phần mềm, lệnh `if` chỉ thực hiện một nhánh. Trong phần cứng, mọi đầu vào của mux đều được tính đồng thời; mux chỉ chọn kết quả được đưa ra. Khi viết HDL, các câu lệnh lựa chọn thường được tổng hợp thành mux.

**d) Ví dụ**

Ước lượng số LUT của mạch chọn một trong bốn cảm biến 8 bit:

1. Bốn đầu vào cần 2 bit chọn.
2. Mỗi bit đầu ra phụ thuộc 4 bit dữ liệu và 2 bit chọn, tổng cộng 6 đầu vào.
3. Một LUT 6 đầu vào thực hiện được một bit đầu ra.
4. Đầu ra rộng 8 bit nên mạch cần 8 LUT.

Bảng 2^34 hàng được thay bằng 8 bảng giống nhau, mỗi bảng 64 hàng, nhờ tách bài toán theo từng bit.

#### 1.2.3.2 Bộ giải mã

**a) Chức năng**

**Bộ giải mã** (decoder) nhận mã n bit và bật đúng một trong 2^n đầu ra. Đầu ra được bật có số thứ tự bằng giá trị của mã.

![Hình 1.17. Decoder 2 bit khi mã bằng 10.](hinh/decoder.svg)

*Hình 1.17. Decoder 2 bit khi mã bằng 10.*

**b) Bảng sự thật**

| s1 s0 | y3 | y2 | y1 | y0 |
|---|---|---|---|---|
| 0 0 | 0 | 0 | 0 | 1 |
| 0 1 | 0 | 0 | 1 | 0 |
| 1 0 | 0 | 1 | 0 | 0 |
| 1 1 | 1 | 0 | 0 | 0 |

*Bảng 1.21. Decoder 2 bit.*

**c) Ứng dụng**

Một khối có bốn thanh ghi dùng chung đường dữ liệu. Địa chỉ 2 bit đi qua decoder; mỗi đầu ra cho phép ghi vào một thanh ghi. Nhờ đó, mỗi lần chỉ đúng một thanh ghi được ghi. Chương 10 dùng cách này cho mạch giải mã địa chỉ.

**d) Ví dụ**

Khi cần ghi vào thanh ghi số 2, địa chỉ là 10. Decoder cho y2 = 1, ba đầu ra còn lại bằng 0. Chỉ thanh ghi số 2 nhận dữ liệu.

#### 1.2.3.3 Bộ so sánh bằng

**a) Chức năng**

**Bộ so sánh bằng** (equality comparator) cho đầu ra 1 khi hai số giống nhau ở mọi bit.

**b) Cấu tạo**

Mỗi cặp bit đi qua một cổng XNOR, cho kết quả 1 nếu hai bit giống nhau. Cổng AND kiểm tra mọi cặp đều giống nhau.

![Hình 1.18. Bộ so sánh bằng 4 bit.](hinh/so_sanh_bang.svg)

*Hình 1.18. Bộ so sánh bằng 4 bit.*

eq = (a(0) XNOR b(0)) · (a(1) XNOR b(1)) · … · (a(n−1) XNOR b(n−1))  (1.12)

**c) So sánh với hằng số**

Khi một số là hằng số, XNOR với bit 1 giữ nguyên đầu vào, XNOR với bit 0 đảo đầu vào. Mạch chỉ còn một phép AND.

**d) Ví dụ**

Kiểm tra số 8 bit n có bằng 0x5A = 0101_1010 hay không: eq = n̄7·n6·n̄5·n4·n3·n̄2·n1·n̄0. Số đầu vào giảm từ 16 xuống 8.

> **Lưu ý.** So sánh bằng cho cùng kết quả với số có dấu và không dấu. So sánh lớn hơn, nhỏ hơn thì phụ thuộc kiểu số và cần bộ cộng (mục 1.2.4.4).

**Luyện nhanh.**

- a) Mux 8:1 cần bao nhiêu bit chọn?
- b) Decoder 3 bit nhận mã 101. Đầu ra nào bằng 1?
- c) Mạch so sánh bằng hai số 4 bit có bao nhiêu đầu vào?

### 1.2.4 Bộ cộng

Cộng hai số 32 bit bằng một bảng sự thật cần 2^64 hàng. Phép cộng tay chỉ dùng một quy tắc nhỏ lặp lại ở từng cột. Mạch cộng cũng làm như vậy.

#### 1.2.4.1 Bộ cộng đầy đủ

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

*Bảng 1.22. Bộ cộng đầy đủ.*

**b) Biểu thức**

s = a ⊕ b ⊕ c_vào  (1.13)

c_ra = a·b + c_vào·(a ⊕ b)  (1.14)

Bit s bằng 1 khi số đầu vào bằng 1 là số lẻ. Bit c_ra bằng 1 khi có ít nhất hai đầu vào bằng 1, giống mạch biểu quyết ở Bảng 1.19.

**c) Sơ đồ**

![Hình 1.19. Cấu tạo bộ cộng đầy đủ.](hinh/bo_cong_day_du.svg)

*Hình 1.19. Cấu tạo bộ cộng đầy đủ.*

**d) Ví dụ**

Với a = 1, b = 1, c_vào = 1: a ⊕ b = 0, nên s = 0 ⊕ 1 = 1 và c_ra = 1 + 1·0 = 1. Kết quả 11 trong hệ nhị phân là 3, đúng với 1 + 1 + 1.

#### 1.2.4.2 Bộ cộng n bit

**a) Cấu tạo**

Ghép n bộ FA, nối bit nhớ ra của mỗi cột vào bit nhớ vào của cột kế tiếp. Đường đi của bit nhớ gọi là **chuỗi nhớ** (carry chain).

![Hình 1.20. Bộ cộng 4 bit có nhớ lan truyền.](hinh/bo_cong_4bit.svg)

*Hình 1.20. Bộ cộng 4 bit có nhớ lan truyền.*

**b) Ví dụ phép cộng**

Cộng 0110 + 0111 với c0 = 0:

| Cột | a | b | c_vào | s | c_ra |
|---|---|---|---|---|---|
| 0 | 0 | 1 | 0 | 1 | 0 |
| 1 | 1 | 1 | 0 | 0 | 1 |
| 2 | 1 | 1 | 1 | 1 | 1 |
| 3 | 0 | 0 | 1 | 1 | 0 |

*Bảng 1.23. Cộng từng cột.*

Kết quả là 1101, tức 6 + 7 = 13 theo nghĩa không dấu. Theo nghĩa có dấu, V = c4 ⊕ c3 = 0 ⊕ 1 = 1: tràn, vì 13 vượt quá 7.

**c) Ví dụ phép trừ**

Tính 0011 − 0101 bằng cùng bộ cộng, theo (1.6):

1. Đảo B: NOT(0101) = 1010. Đặt c0 = 1.
2. Cộng 0011 + 1010 + 1 = 1110, bit nhớ ra c4 = 0.
3. Theo nghĩa có dấu, 1110 = 14 − 16 = −2, đúng với 3 − 5.

#### 1.2.4.3 Trễ của chuỗi nhớ

**a) Nguyên nhân**

Bit s3 chỉ đúng sau khi c3 đúng; c3 lại chờ c2, và cứ thế đến c0. Độ trễ của bộ cộng vì vậy tăng theo số bit.

**b) Ước lượng**

Trong trường hợp xấu nhất, trễ của chuỗi nhớ n bit xấp xỉ n · t_FA, với t_FA là trễ từ nhớ vào đến nhớ ra của một FA.

**c) Ví dụ**

Với t_FA = 0,3 ns *(số minh họa)*, chuỗi nhớ 32 bit trễ khoảng 32 · 0,3 = 9,6 ns, gần hết một chu kỳ của clock 100 MHz.

**Liên hệ FPGA.** FPGA có mạch nhớ chuyên dụng, nhanh hơn nhiều so với chuỗi nhớ ghép từ logic thông thường (chương 2). Công cụ tự dùng mạch này khi mã nguồn viết phép cộng `+`. Vì vậy, không nên tự ghép bộ cộng từ từng FA trong thiết kế thật.

#### 1.2.4.4 So sánh lớn hơn và nhỏ hơn

**a) Cơ sở**

Để so sánh a với b, mạch tính a − b rồi xem các cờ. Không cần dùng kết quả của phép trừ.

**b) Quy tắc**

| Kiểu số | a < b khi |
|---|---|
| Không dấu | C = 0 (phải mượn) |
| Có dấu | bit dấu của kết quả khác V |

*Bảng 1.24. So sánh hai số bằng phép trừ a − b.*

Với số có dấu, nếu không tràn thì bit dấu của a − b cho biết ngay a < b hay không. Nếu tràn, bit dấu bị sai nên phải đảo lại; phép so với V thực hiện việc đó.

**c) Ví dụ**

So sánh a = 0xF6 với b = 0x05:

1. a − b = 0xF6 + 0xFA + 1 = 0x1F1. Kết quả 8 bit là 0xF1, C = 1, V = 0.
2. Không dấu: C = 1 nên a ≥ b, đúng với 246 ≥ 5.
3. Có dấu: bit dấu bằng 1, V = 0, hai giá trị khác nhau nên a < b, đúng với −10 < 5.

**Luyện nhanh.**

- a) Bộ FA nhận a = 1, b = 0, c_vào = 1. Tính s và c_ra.
- b) Tính 1001 + 0011 với c0 = 0; ghi S và c4.
- c) Với 8 bit, 0x80 < 0x01 đúng hay sai theo nghĩa không dấu và có dấu?

### 1.2.5 Bài tập

#### 1.2.5.1 Bài tập cơ bản

**Đề bài**

Một phòng máy có cảm biến khói k, cảm biến nhiệt n và công tắc tắt báo động t. Chuông y kêu khi có khói hoặc quá nhiệt, và công tắc tắt chưa bật.

- a) Lập bảng sự thật của y theo k, n, t.
- b) Viết y dưới dạng tổng các tích.
- c) Rút gọn y và cho biết mạch cần bao nhiêu LUT 6 đầu vào.

**Gợi ý.** "Công tắc tắt chưa bật" ứng với t̄.

**Đáp số.** a) y = 1 tại ba hàng knt = 010, 100, 110 · b) k̄·n·t̄ + k·n̄·t̄ + k·n·t̄ · c) y = (k + n)·t̄, một LUT.

#### 1.2.5.2 Bài tập vận dụng

**Đề bài**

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

**Gợi ý.** Xem ứng dụng của cổng XOR ở mục 1.2.1.2.

**Đáp số.** c) (0010, 1, 0); (1000, 0, 1); (0111, 1, 1); (1101, 0, 0).

#### 1.2.5.3 Bài tập nâng cao

**Đề bài**

Dùng mạch của bài 1.2.5.2. Trễ của cổng XOR là 0,3 ns; trễ từ mọi đầu vào của FA đến c_ra là 0,4 ns và đến s là 0,5 ns *(số minh họa)*.

- a) Tính thời gian lớn nhất để S, C và V ổn định.
- b) Nếu mở rộng mạch lên 16 bit, C ổn định sau bao lâu?

**Gợi ý.** Lần theo đường dài nhất từ M qua XOR và chuỗi nhớ.

**Đáp số.** a) S: 2,0 ns; C: 1,9 ns; V: 2,2 ns · b) 6,7 ns.

### Củng cố bài 1.2

1. Vì sao các cột của bìa Karnaugh xếp theo thứ tự 00, 01, 11, 10?
2. Dùng De Morgan viết lại NOT(a·b̄).
3. Trong mux 2:1 rộng 16 bit, mỗi bit đầu ra phụ thuộc bao nhiêu đầu vào?

---

## Bài 1.3 Logic tuần tự

**Mục tiêu bài học**
- Phân biệt latch với flip-flop dựa trên dạng sóng.
- Mô tả thanh ghi, bộ đếm và thanh ghi dịch bằng quy tắc trạng thái kế tiếp.
- Vẽ dạng sóng của mạch có reset và clock enable.

Mạch tổ hợp không có quá khứ. Bài này bổ sung phần tử ghi nhớ và một nhịp chung cho toàn mạch. Từ đó, hoạt động của mạch được mô tả theo từng chu kỳ clock, cách tư duy dùng trong toàn bộ giáo trình.

**Câu hỏi khởi động.** Đầu ra của một mạch tổ hợp có thể cho biết nút nhấn đã được nhấn mấy lần không? Vì sao?

### 1.3.1 Phần tử nhớ

Bộ đếm cần cộng 1 vào giá trị hiện tại. Nếu nối đầu ra bộ cộng thẳng về đầu vào, giá trị thay đổi liên tục và không dừng ở con số xác định nào. Mạch cần phần tử chỉ cập nhật ở những thời điểm quy định.

#### 1.3.1.1 Tín hiệu clock

**a) Định nghĩa**

**Clock** là tín hiệu tuần hoàn giữa 0 và 1, dùng để đồng bộ toàn mạch.

![Hình 1.21. Clock 100 MHz: cạnh lên, cạnh xuống và chu kỳ.](hinh/clock.svg)

*Hình 1.21. Clock 100 MHz: cạnh lên, cạnh xuống và chu kỳ.*

- **Cạnh lên** là thời điểm clock chuyển từ 0 lên 1; **cạnh xuống** là thời điểm ngược lại.
- **Chu kỳ T** là thời gian giữa hai cạnh lên liên tiếp.

**b) Quan hệ giữa chu kỳ và tần số**

T = 1 / f. Cách tính nhanh: T (ns) = 1000 / f (MHz).

**c) Ví dụ**

Clock 100 MHz có T = 10 ns. Clock 50 MHz có T = 20 ns. Clock 200 MHz có T = 5 ns.

#### 1.3.1.2 Latch D

**a) Chức năng**

**Latch D** là phần tử nhớ một bit, nhạy theo **mức** của clock.

- Khi clock bằng 1, đầu ra q theo sát đầu vào d. Trạng thái này gọi là trong suốt.
- Khi clock bằng 0, q giữ nguyên giá trị cuối cùng.

**b) Hạn chế**

Trong suốt thời gian clock bằng 1, mọi thay đổi của d đều lọt ra q. Nếu q được nối vòng về d qua logic, giá trị có thể thay đổi nhiều lần trong cùng một mức clock.

**c) Ví dụ**

Clock bằng 1 từ 0 ns đến 5 ns. Đầu vào d bằng 1 trong khoảng 1 – 2 ns và bằng 0 trong thời gian còn lại. Đầu ra latch cũng có xung từ 1 đến 2 ns, rồi giữ 0 khi clock về 0. Xung nhiễu ngắn đã lọt qua latch.

**Liên hệ FPGA.** Giáo trình không dùng latch. Latch thường xuất hiện ngoài ý muốn, khi mã nguồn thiếu quy định giá trị đầu ra cho một trường hợp nào đó (chương 5). Vivado đưa ra cảnh báo khi việc này xảy ra.

#### 1.3.1.3 Flip-flop D

**a) Chức năng**

**Flip-flop D** là phần tử nhớ một bit, nhạy theo **cạnh** của clock. Đầu ra chỉ nhận giá trị của d tại cạnh lên và giữ nguyên trong thời gian còn lại.

Gọi q là giá trị hiện tại và q⁺ là giá trị ngay sau cạnh lên. Quy tắc hoạt động là **q⁺ = d**, với d lấy ngay trước cạnh.

**b) Nguyên lý hoạt động**

Flip-flop D có thể được tạo từ hai latch nối tiếp, hoạt động ở hai mức clock ngược nhau.

1. Khi clock bằng 0, latch thứ nhất trong suốt và nhận d; latch thứ hai giữ giá trị cũ.
2. Khi clock lên 1, latch thứ nhất khóa giá trị vừa nhận; latch thứ hai đưa giá trị đó ra q.

Lúc nào cũng có một latch đang khóa, nên d không thể đi thẳng ra q.

**c) Ví dụ: hai flip-flop nối tiếp**

Ban đầu q1 = q2 = 0. Đầu vào d bằng 1 trong chu kỳ 0, sau đó bằng 0.

![Hình 1.22. Hai flip-flop nối tiếp dùng chung clock.](hinh/hai_ff.svg)

*Hình 1.22. Hai flip-flop nối tiếp dùng chung clock.*

Tại cạnh kết thúc chu kỳ 0, FF1 nhận d = 1. Cùng lúc đó, FF2 nhận giá trị **cũ** của q1 là 0. Số 1 vì vậy đi qua mỗi flip-flop mất một chu kỳ.

> **Lưu ý.** Mọi flip-flop cùng cập nhật tại cạnh lên và đều dùng giá trị ngay trước cạnh. Đây là quy tắc quan trọng nhất khi điền dạng sóng.

#### 1.3.1.4 Phân biệt latch và flip-flop

**a) So sánh trên dạng sóng**

![Hình 1.23. Cùng đầu vào, latch và flip-flop cho đầu ra khác nhau.](hinh/latch_ff.svg)

*Hình 1.23. Cùng đầu vào, latch và flip-flop cho đầu ra khác nhau.*

Giá trị ban đầu của q là 0. Cạnh lên xảy ra ở đầu khoảng 3 và đầu khoảng 7.

- Flip-flop lấy d ngay trước cạnh, tức d của khoảng 2 (bằng 1) và khoảng 6 (bằng 0).
- Latch cho d đi qua trong các khoảng 3, 4, 7 và 8, nên q thay đổi theo d.

**b) Bảng so sánh**

| Tiêu chí | Latch D | Flip-flop D |
|---|---|---|
| Nhạy theo | mức clock | cạnh clock |
| Số lần q đổi trong một chu kỳ | có thể nhiều lần | tối đa một lần |
| Phân tích thời gian | phức tạp | đơn giản |
| Sử dụng trong giáo trình | không | có |

*Bảng 1.25. Phân biệt latch và flip-flop.*

**Luyện nhanh.**

- a) Khi clock bằng 0 và d thay đổi, q của flip-flop cạnh lên có đổi không?
- b) Dữ liệu đi qua ba flip-flop nối tiếp mất mấy chu kỳ?
- c) Clock 50 MHz có chu kỳ bao nhiêu?

### 1.3.2 Thanh ghi, bộ đếm và thanh ghi dịch

Một flip-flop chỉ nhớ một bit và chỉ sao chép đầu vào. Thay đổi phần logic đặt trước flip-flop sẽ tạo ra các mạch tuần tự có chức năng khác nhau.

#### 1.3.2.1 Cấu trúc chung của mạch tuần tự

**a) Sơ đồ**

![Hình 1.24. Cấu trúc chung của mạch tuần tự đồng bộ.](hinh/cau_truc_tuan_tu.svg)

*Hình 1.24. Cấu trúc chung của mạch tuần tự đồng bộ.*

**b) Hoạt động trong một chu kỳ**

1. Tại cạnh lên, mọi flip-flop cập nhật q.
2. Trong thời gian còn lại của chu kỳ, logic tổ hợp tính q⁺ từ q mới và đầu vào.
3. Đến cạnh lên kế tiếp, q⁺ được lưu vào flip-flop.

**c) Cách mô tả**

Một mạch tuần tự được mô tả hoàn toàn bằng quy tắc tính q⁺ theo q và đầu vào, cùng với giá trị ban đầu.

**d) Ví dụ**

Mạch có quy tắc q⁺ = q + d, ban đầu q = 0. Với d = 3, 5, 2 trong các chu kỳ 0, 1, 2, giá trị q lần lượt là 0, 3, 8 và bằng 10 ở chu kỳ 3. Đây là mạch cộng dồn.

#### 1.3.2.2 Thanh ghi

**a) Chức năng**

**Thanh ghi** (register) gồm n flip-flop dùng chung clock, lưu một số n bit. Quy tắc là q⁺ = d.

**b) Ứng dụng**

- Giữ dữ liệu ổn định để mạch phía sau sử dụng.
- Làm trễ dữ liệu một chu kỳ.
- Chia một đường logic dài thành các đoạn ngắn (mục 1.4.3).

**c) Ví dụ**

Thanh ghi 8 bit nhận d = 0x3C trong chu kỳ 5. Đầu ra q bằng 0x3C từ chu kỳ 6. Trong chu kỳ 5, q vẫn là giá trị cũ.

#### 1.3.2.3 Bộ đếm

**a) Bộ đếm n bit**

**Bộ đếm** (counter) có quy tắc q⁺ = q + 1. Sau giá trị 2^n − 1, bộ đếm quay về 0, vì bộ cộng chỉ giữ n bit.

**b) Bộ đếm modulo N**

Bộ đếm modulo N đếm từ 0 đến N − 1 rồi quay về 0:

q⁺ = 0 nếu q = N − 1; ngược lại q⁺ = q + 1  (1.15)

![Hình 1.25. Cấu tạo bộ đếm modulo N.](hinh/dem_mod_n.svg)

*Hình 1.25. Cấu tạo bộ đếm modulo N.*

Mạch dùng lại các khối của bài 1.2: bộ cộng tính q + 1, bộ so sánh kiểm tra q = N − 1, mux chọn giữa 0 và q + 1.

**c) Tần số lặp**

Nếu bộ đếm tăng ở mọi chu kỳ, mỗi giá trị xuất hiện lại với tần số:

f = f_clk / N  (1.16)

**d) Ví dụ**

![Hình 1.26. Bộ đếm modulo 6. Giá trị q của mỗi chu kỳ bằng q⁺ của chu kỳ liền trước.](hinh/dem_mod_6.svg)

*Hình 1.26. Bộ đếm modulo 6. Giá trị q của mỗi chu kỳ bằng q⁺ của chu kỳ liền trước.*

Bộ đếm modulo 6 cần ⌈log₂ 6⌉ = 3 flip-flop. Tín hiệu "q = 5" chỉ bằng 1 trong một chu kỳ của mỗi vòng. Tín hiệu này chọn giá trị 0 cho q⁺.

> **Lưu ý.** Lỗi thường gặp là so sánh với N thay vì N − 1, làm vòng đếm dài thêm một chu kỳ. Dấu hiệu là tần số đo được thấp hơn yêu cầu một chút.

#### 1.3.2.4 Thanh ghi dịch

**a) Chức năng**

**Thanh ghi dịch** (shift register) có mỗi bit nhận giá trị của bit bên cạnh sau mỗi cạnh lên.

![Hình 1.27. Thanh ghi dịch trái 4 bit.](hinh/thanh_ghi_dich.svg)

*Hình 1.27. Thanh ghi dịch trái 4 bit.*

Quy tắc dịch trái: q(0)⁺ = d và q(i)⁺ = q(i−1) với i từ 1 đến n − 1.

**b) Ứng dụng**

- Đổi dữ liệu nối tiếp thành song song: sau n chu kỳ, n bit đã nằm trong thanh ghi.
- Đổi dữ liệu song song thành nối tiếp.
- Tạo trễ nhiều chu kỳ.

**c) Ví dụ dịch trái**

Giá trị ban đầu 0000, nhận chuỗi 1, 0, 1, 1:

| Sau cạnh thứ | Bit vào d | q(3) q(2) q(1) q(0) |
|---|---|---|
| 0 | – | 0000 |
| 1 | 1 | 0001 |
| 2 | 0 | 0010 |
| 3 | 1 | 0101 |
| 4 | 1 | 1011 |

*Bảng 1.26. Nhận dữ liệu nối tiếp, bit đến trước nằm ở MSB.*

**d) Lựa chọn chiều dịch**

- Giao thức gửi MSB trước: dùng dịch trái như trên.
- Giao thức gửi LSB trước, chẳng hạn UART (chương 10): dùng dịch phải, bit mới vào q(3). Với số 1011 gửi LSB trước, chuỗi nhận được là 1, 1, 0, 1 và thanh ghi lần lượt chứa 1000, 1100, 0110, 1011.

**Luyện nhanh.**

- a) Bộ đếm modulo 100 cần bao nhiêu flip-flop?
- b) Clock 100 MHz, bộ đếm modulo 1000. Bộ đếm về 0 bao nhiêu lần mỗi giây?
- c) Thanh ghi dịch trái 4 bit chứa 0110, nhận bit 1. Giá trị mới là gì?

### 1.3.3 Reset và clock enable

Khi vừa cấp nguồn, mạch cần trở về một trạng thái ban đầu đã biết. Ngoài ra, nhiều phần của mạch cần chạy chậm hơn clock chính. Hai tín hiệu điều khiển trong mục này giải quyết hai yêu cầu đó.

#### 1.3.3.1 Tín hiệu reset

**a) Chức năng**

**Reset** đưa flip-flop về giá trị ban đầu, thường là 0.

**b) Reset đồng bộ và bất đồng bộ**

| Loại | Thời điểm tác động |
|---|---|
| Đồng bộ | Tại cạnh lên của clock, nếu reset đang bằng 1 |
| Bất đồng bộ | Ngay khi reset có hiệu lực, không chờ clock |

*Bảng 1.27. Hai loại reset.*

Giáo trình dùng reset đồng bộ, tích cực mức cao, đặt tên là `rst`. Chương 6 so sánh hai loại.

**c) Ví dụ**

Bộ đếm đang có q = 7. Trong chu kỳ 10, rst = 1. Với reset đồng bộ, q vẫn bằng 7 trong chu kỳ 10 và bằng 0 từ chu kỳ 11.

#### 1.3.3.2 Tín hiệu clock enable

**a) Chức năng**

**Clock enable** (CE) cho biết flip-flop có được cập nhật ở cạnh clock này hay không. Khi ce = 0, q giữ nguyên.

**b) Mạch tương đương**

![Hình 1.28. Mạch tương đương của flip-flop có clock enable và reset đồng bộ.](hinh/ff_ce_rst.svg)

*Hình 1.28. Mạch tương đương của flip-flop có clock enable và reset đồng bộ.*

Clock enable không chặn clock. Flip-flop vẫn nhận mọi cạnh lên; khi ce = 0, mux đưa chính q trở lại đầu vào.

**c) Ví dụ**

Thanh ghi đang chứa q = 4. Trong ba chu kỳ liên tiếp, d = 7, 8, 9 và ce = 0, 1, 0. Giá trị q ở ba chu kỳ kế tiếp là 4, 8, 8. Chỉ giá trị d = 8 được lưu.

**Liên hệ FPGA.** Flip-flop trong FPGA có sẵn chân clock enable và chân reset, nên hai chức năng này thường không tốn thêm logic (chương 2).

#### 1.3.3.3 Thứ tự ưu tiên

**a) Quy tắc**

q⁺ = 0 nếu rst = 1; ngược lại q⁺ = d nếu ce = 1; ngược lại q⁺ = q  (1.17)

Reset có ưu tiên cao hơn clock enable.

**b) Ví dụ**

Bộ đếm có rst và ce, giá trị trước chu kỳ 0 chưa biết:

![Hình 1.29. Bộ đếm có reset và clock enable.](hinh/song_rst_ce.svg)

*Hình 1.29. Bộ đếm có reset và clock enable.*

- Chu kỳ 0: rst = 1 nên q bằng 0 từ chu kỳ 1, dù ce = 0.
- Chu kỳ 2 và 5: ce = 0 nên q giữ nguyên ở chu kỳ sau.
- Chu kỳ 6: rst và ce cùng bằng 1; reset được ưu tiên nên q về 0 ở chu kỳ 7.

#### 1.3.3.4 Xung tick

**a) Định nghĩa**

**Xung tick** là xung rộng đúng một chu kỳ clock, lặp lại đều đặn. Tick được nối vào clock enable của phần mạch cần chạy chậm.

**b) Cách tạo**

Dùng bộ đếm modulo N = f_clk / f_tick và phát xung khi q = N − 1.

![Hình 1.30. Xung tick thay cho clock chậm.](hinh/tick.svg)

*Hình 1.30. Xung tick thay cho clock chậm.*

Trong Hình 1.30, bộ đếm c đếm modulo 4 và p dùng tick làm clock enable. Bộ đếm p thay đổi chậm hơn c bốn lần nhưng vẫn dùng cùng clock.

**c) Lý do không tự tạo clock chậm**

Nếu dùng đầu ra bộ đếm làm clock mới, clock đó đi qua logic và dây dẫn thường. Các phần của mạch nhận clock ở những thời điểm khác nhau và khó kiểm soát. Dùng tick thì toàn mạch vẫn chung một clock.

**d) Ví dụ**

Tạo tick 1 kHz từ clock 100 MHz: N = 100 000 000 / 1000 = 100 000. Vì 2^16 = 65 536 < N ≤ 2^17 = 131 072, bộ đếm cần 17 bit.

**Luyện nhanh.**

- a) Cho rst = 0, ce = 0, d = 1, q = 0. Tính q⁺.
- b) Tính N và số bit của bộ đếm tạo tick 10 Hz từ clock 100 MHz.
- c) Với clock 100 MHz, xung tick rộng bao nhiêu ns?

### 1.3.4 Bài tập

#### 1.3.4.1 Bài tập cơ bản

**Đề bài**

Thanh ghi 4 bit có reset đồng bộ `rst` và clock enable `ce`. Điền hàng q.

| Chu kỳ | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| rst | 1 | 0 | 0 | 0 | 0 | 0 |
| ce | 1 | 1 | 0 | 1 | 0 | 1 |
| d | 5 | 6 | 7 | 8 | 9 | A |
| q | 3 | | | | | |

**Gợi ý.** Áp dụng (1.17) cho từng cột. Giá trị q của một cột do cột liền trước quyết định.

**Đáp số.** q: 3, 0, 6, 6, 8, 8.

#### 1.3.4.2 Bài tập vận dụng

**Đề bài**

Bộ đếm modulo 10 có reset đồng bộ `rst` và clock enable `ce`. Đầu ra `tc` (terminal count) bằng 1 khi q = 9 và ce = 1.

- a) Bộ đếm cần bao nhiêu flip-flop? Viết quy tắc q⁺ đầy đủ, có rst và ce.
- b) Điền các hàng q và tc, rồi vẽ dạng sóng.

| Chu kỳ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| rst | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| ce | 1 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| q | 7 | | | | | | | | |
| tc | | | | | | | | | |

**Gợi ý.** Xem mục 1.3.2.3 và 1.3.3.3.

**Đáp số.** a) 4 flip-flop · b) q: 7, 8, 9, 9, 0, 1, 2, 2, 0; tc bằng 1 duy nhất ở chu kỳ 3.

#### 1.3.4.3 Bài tập nâng cao

**Đề bài**

Dùng bộ đếm của bài 1.3.4.2.

- a) Ghép hai bộ đếm thành bộ đếm từ 00 đến 99, dùng chung một clock. Nối `ce` của bộ đếm hàng chục với tín hiệu nào? Vì sao không nối `tc` vào chân clock của bộ đếm hàng chục?
- b) Do nhiễu, q nhận giá trị 12. Sau bao nhiêu xung cho phép thì bộ đếm trở lại miền 0 đến 9?

**Gợi ý.** Ở câu b, chú ý bộ đếm rộng 4 bit quay vòng sau giá trị 15.

**Đáp số.** a) `tc` của hàng đơn vị · b) 4 xung cho phép.

### Củng cố bài 1.3

1. Vì sao nên dùng clock enable thay cho clock tự chia bằng bộ đếm?
2. Bộ đếm modulo 12 cần bao nhiêu flip-flop?
3. Flip-flop có rst = 1, ce = 1, d = 1. Giá trị q⁺ là bao nhiêu?

---

## Bài 1.4 Máy trạng thái và thời gian

**Mục tiêu bài học**
- Xây dựng sơ đồ trạng thái từ yêu cầu bằng lời; so sánh Moore với Mealy.
- Giải thích ý nghĩa của setup, hold và clock-to-Q.
- Tính F_max, slack setup và slack hold.

Các bài trước cung cấp đủ thành phần của một mạch số: logic tổ hợp, flip-flop và clock. Bài này kết hợp chúng để điều khiển một trình tự công việc, sau đó xác định giới hạn tốc độ của mạch.

**Câu hỏi khởi động.** Trong Hình 1.24, giá trị q⁺ phải được tính xong vào thời điểm nào để flip-flop cập nhật đúng?

### 1.4.1 Máy trạng thái

Một mạch nhận mỗi chu kỳ một bit x và phải báo khi có hai bit 1 liên tiếp. Chỉ nhìn bit hiện tại thì không đủ thông tin, còn lưu toàn bộ lịch sử thì không cần thiết. Mục này trình bày cách nhớ đúng phần quá khứ cần thiết.

#### 1.4.1.1 Khái niệm trạng thái

**a) Định nghĩa**

**Máy trạng thái** (finite state machine, FSM) tóm tắt quá khứ thành một số hữu hạn trạng thái. Mỗi trạng thái đại diện cho một tình huống mà mạch cần phân biệt.

**b) Thành phần**

- Tập trạng thái và trạng thái ban đầu sau reset.
- Quy tắc chuyển trạng thái, theo trạng thái hiện tại và đầu vào.
- Quy tắc tạo đầu ra.

**c) Cấu trúc mạch**

![Hình 1.31. Cấu trúc của máy trạng thái.](hinh/cau_truc_fsm.svg)

*Hình 1.31. Cấu trúc của máy trạng thái.*

FSM không phải loại mạch mới. Nó là mạch tuần tự của Hình 1.24, trong đó thanh ghi lưu trạng thái, cộng thêm logic tạo đầu ra.

**d) Ví dụ**

Khóa số mở khi nhập đúng 1, 2, 3 theo thứ tự. Mạch chỉ cần nhớ đã nhập đúng mấy số đầu: 0, 1, 2 hay 3 số. Bốn tình huống ứng với bốn trạng thái; không cần lưu các phím đã nhấn.

#### 1.4.1.2 Kiểu Moore

**a) Đặc điểm**

Đầu ra của máy **Moore** chỉ phụ thuộc trạng thái hiện tại. Trên sơ đồ, đầu ra được ghi bên trong trạng thái.

![Hình 1.32. Phát hiện hai bit 1 liên tiếp theo hai kiểu.](hinh/moore_mealy.svg)

*Hình 1.32. Phát hiện hai bit 1 liên tiếp theo hai kiểu.*

**b) Ví dụ**

Máy ở Hình 1.32a có ba trạng thái:

- S0: bit trước bằng 0, z = 0;
- S1: mới có một bit 1, z = 0;
- S2: đã có ít nhất hai bit 1 liên tiếp, z = 1.

Với chuỗi x = 1, 1, 0 từ S0, máy đi qua S1, S2 rồi về S0.

#### 1.4.1.3 Kiểu Mealy

**a) Đặc điểm**

Đầu ra của máy **Mealy** phụ thuộc cả trạng thái hiện tại và đầu vào hiện tại. Trên sơ đồ, đầu ra được ghi trên cung chuyển, dạng *đầu vào / đầu ra*.

**b) Ví dụ**

Máy ở Hình 1.32b chỉ cần hai trạng thái: A nếu bit trước bằng 0, B nếu bit trước bằng 1. Khi đang ở B và x = 1, đầu ra z = 1 ngay trong chu kỳ đó.

#### 1.4.1.4 Phân biệt Moore và Mealy

**a) So sánh trên dạng sóng**

![Hình 1.33. Đầu ra của hai máy với cùng chuỗi x.](hinh/song_moore_mealy.svg)

*Hình 1.33. Đầu ra của hai máy với cùng chuỗi x.*

Đầu ra Moore giống đầu ra Mealy nhưng trễ một chu kỳ, vì máy Moore phải chuyển sang S2 trước khi báo.

**b) Bảng so sánh**

| Tiêu chí | Moore | Mealy |
|---|---|---|
| Đầu ra phụ thuộc | Trạng thái | Trạng thái và đầu vào |
| Số trạng thái | Thường nhiều hơn | Thường ít hơn |
| Thời điểm phản ứng | Chu kỳ sau | Ngay trong chu kỳ |
| Đường tổ hợp từ đầu vào đến đầu ra | Không có | Có |

*Bảng 1.28. So sánh Moore và Mealy.*

**c) Trường hợp sử dụng**

- **Moore** phù hợp làm lựa chọn mặc định: đầu ra không đổi giữa chu kỳ theo đầu vào và dễ phân tích thời gian.
- **Mealy** phù hợp khi cần phản ứng ngay trong chu kỳ.

#### 1.4.1.5 Quy trình xây dựng máy trạng thái

**a) Các bước**

1. Liệt kê đầu vào, đầu ra và ý nghĩa của từng giá trị.
2. Xác định các tình huống cần phân biệt; mỗi tình huống là một trạng thái.
3. Chọn trạng thái ban đầu sau reset.
4. Với mỗi trạng thái, vẽ cung chuyển cho mọi tổ hợp đầu vào.
5. Gán đầu ra, rồi thử sơ đồ bằng một chuỗi đầu vào cụ thể.

**b) Điều kiện hợp lệ của sơ đồ**

- Từ mỗi trạng thái, mọi tổ hợp đầu vào đều có cung đi ra.
- Không có tổ hợp nào ứng với hai cung khác nhau.

**c) Mã hóa trạng thái**

FSM có S trạng thái cần ít nhất ⌈log₂ S⌉ flip-flop khi mã hóa nhị phân. Mã hóa one-hot dùng S flip-flop, mỗi trạng thái một flip-flop.

**d) Ví dụ: chuyển máy Mealy thành mạch**

Dùng một flip-flop q: trạng thái A là 0, trạng thái B là 1.

| q | x | q⁺ | z |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 0 | 0 |
| 1 | 1 | 1 | 1 |

*Bảng 1.29. Bảng chuyển trạng thái của máy Mealy.*

Từ bảng suy ra q⁺ = x và z = q·x.

![Hình 1.34. Mạch thực hiện máy Mealy.](hinh/mach_mealy.svg)

*Hình 1.34. Mạch thực hiện máy Mealy.*

> **Lưu ý.** Lỗi thường gặp là bỏ sót cung chuyển cho một trường hợp đầu vào, khiến mạch bị kẹt trong một trạng thái. Chương 7 trình bày cách viết FSM bằng SystemVerilog.

**Luyện nhanh.**

- a) FSM 9 trạng thái mã hóa nhị phân cần bao nhiêu flip-flop?
- b) Trong hai kiểu Moore và Mealy, kiểu nào phản ứng sớm hơn, và sớm hơn bao lâu?
- c) Máy Moore trong Hình 1.32 bắt đầu ở S0, nhận x = 1, 1, 0. Trạng thái cuối là gì?

### 1.4.2 Thông số thời gian của flip-flop

Quy tắc q⁺ = d coi việc lấy mẫu xảy ra tức thời. Flip-flop thật cần một khoảng thời gian để nhận biết giá trị đầu vào. Mục này trình bày ba thông số mô tả giới hạn đó.

#### 1.4.2.1 Thời gian thiết lập và thời gian giữ

**a) Định nghĩa**

- **Thời gian thiết lập t_su** (setup time): d phải ổn định trước cạnh clock ít nhất chừng này.
- **Thời gian giữ t_h** (hold time): d phải tiếp tục ổn định sau cạnh clock ít nhất chừng này.

![Hình 1.35. Cửa sổ lấy mẫu của flip-flop.](hinh/cua_so_lay_mau.svg)

*Hình 1.35. Cửa sổ lấy mẫu của flip-flop.*

Với cạnh clock tại t₀, d phải ổn định trong khoảng từ t₀ − t_su đến t₀ + t_h. Có thể so sánh với việc chụp ảnh: vật phải đứng yên một chút trước và sau khi bấm máy.

**b) Hai loại vi phạm**

| Vi phạm | Nguyên nhân | Hướng khắc phục |
|---|---|---|
| Setup | Dữ liệu đến quá muộn | Rút ngắn đường chậm hoặc giảm tần số |
| Hold | Dữ liệu mới đến quá sớm | Kéo dài đường nhanh |

*Bảng 1.30. Vi phạm setup và vi phạm hold.*

**c) Ví dụ**

*(số minh họa)* Cho t_su = 0,1 ns; t_h = 0,15 ns; cạnh clock tại 20 ns. Cửa sổ là từ 19,90 ns đến 20,15 ns.

- d đổi tại 19,50 ns: trước cửa sổ, hợp lệ.
- d đổi tại 19,95 ns: vi phạm setup.
- d đổi tại 20,10 ns: vi phạm hold.

#### 1.4.2.2 Trễ clock-to-Q

**a) Định nghĩa**

**Trễ t_cq** (clock-to-Q delay) là thời gian từ cạnh clock đến khi q có giá trị mới.

**b) Ý nghĩa**

Dữ liệu không xuất phát ngay tại cạnh clock mà muộn hơn t_cq. Khoảng này được tính vào thời gian của mọi đường dữ liệu.

**c) Ví dụ**

*(số minh họa)* Cạnh clock tại 20 ns, t_cq = 0,5 ns. Đầu ra q có giá trị mới tại 20,5 ns. Logic phía sau chỉ bắt đầu tính với giá trị mới từ thời điểm đó.

#### 1.4.2.3 Trạng thái metastable

**a) Nguyên nhân**

Nếu d thay đổi trong cửa sổ lấy mẫu, flip-flop có thể rơi vào trạng thái **metastable**.

**b) Biểu hiện**

![Hình 1.36. Đầu ra sau khi vi phạm cửa sổ lấy mẫu.](hinh/metastable.svg)

*Hình 1.36. Đầu ra sau khi vi phạm cửa sổ lấy mẫu.*

Đầu ra tạm thời không ở mức 0 hay 1 xác định, rồi ổn định về một giá trị không đoán trước được. Thời gian ổn định có thể dài hơn t_cq bình thường.

**c) Trường hợp thường gặp**

Tín hiệu từ nút nhấn hoặc từ mạch dùng clock khác không có quan hệ thời gian với `clk`, nên không thể bảo đảm cửa sổ lấy mẫu. Những tín hiệu đó cần mạch đồng bộ (chương 6 và 18).

**d) Ví dụ**

Nút nhấn được nối thẳng vào ba flip-flop của một bộ đếm. Người dùng nhấn đúng lúc cạnh clock. Một flip-flop nhận giá trị mới, hai flip-flop kia nhận giá trị cũ, nên bộ đếm nhảy sang một giá trị không mong muốn.

#### 1.4.2.4 Điều kiện hold

**a) Cơ sở**

Xét hai flip-flop dùng chung clock, nối qua logic. Ngay sau cạnh clock, dữ liệu mới từ FF1 có thể đến FF2 quá sớm, trong lúc FF2 còn đang lấy mẫu giá trị cũ.

**b) Công thức**

slack hold = t_cq,min + t_logic,min + t_dây,min − t_h ≥ 0  (1.18)

Chỉ số "min" chỉ giá trị nhỏ nhất. Công thức bỏ qua độ lệch clock.

**c) Tính độc lập với tần số**

Công thức không chứa chu kỳ T, vì hai sự kiện xảy ra quanh cùng một cạnh clock. Giảm tần số không sửa được vi phạm hold.

**d) Ví dụ**

*(số minh họa)* Thanh ghi dịch có FF1 nối thẳng sang FF2: t_cq,min = 0,2 ns; t_dây,min = 0,15 ns; t_h = 0,15 ns. Slack hold = 0,2 + 0 + 0,15 − 0,15 = +0,2 ns, đạt yêu cầu.

**Liên hệ FPGA.** Vivado tính điều kiện này cho mọi đường và tự kéo dài đường dây để sửa vi phạm hold trong bước đi dây.

**Luyện nhanh.**

- a) Cạnh clock tại 10 ns, t_su = 0,2 ns, t_h = 0,1 ns. d phải ổn định trong khoảng nào?
- b) Với dữ kiện câu a, d đổi tại 10,05 ns thì vi phạm điều kiện nào?
- c) Cho t_cq,min = 0,3 ns, logic và dây bằng 0, t_h = 0,1 ns. Tính slack hold.

### 1.4.3 Tần số hoạt động tối đa

Một bộ cộng nhiều toán hạng cho kết quả đúng trong mô phỏng chức năng. Khi chạy trên board ở 100 MHz, kết quả sai không theo quy luật. Mô phỏng chức năng không xét thời gian lan truyền, nên không phát hiện được dữ liệu đến muộn.

#### 1.4.3.1 Đường dữ liệu giữa hai flip-flop

**a) Các thành phần trễ**

![Hình 1.37. Đường dữ liệu giữa hai flip-flop và các thành phần trễ.](hinh/duong_du_lieu.svg)

*Hình 1.37. Đường dữ liệu giữa hai flip-flop và các thành phần trễ.*

1. Sau cạnh clock, FF1 xuất dữ liệu mới sau t_cq.
2. Dữ liệu đi qua logic, mất t_logic, và qua dây dẫn, mất t_dây.
3. Dữ liệu phải có mặt ở FF2 trước cạnh kế tiếp một khoảng t_su.

**b) Hậu quả của dữ liệu đến muộn**

Nếu tổng trễ lớn hơn chu kỳ T, FF2 có thể lấy giá trị cũ hoặc giá trị chưa ổn định. Lỗi có thể thay đổi theo nhiệt độ, điện áp và từng con chip.

**c) Ví dụ**

*(số minh họa)* Với t_cq = 0,5 ns, t_logic = 3,9 ns và t_dây = 2,5 ns, dữ liệu đến FF2 sau cạnh clock 6,9 ns. Nếu t_su = 0,1 ns, cạnh kế tiếp phải cách cạnh trước ít nhất 7,0 ns.

#### 1.4.3.2 Chu kỳ tối thiểu và F_max

**a) Công thức**

T ≥ T_min = t_cq + t_logic + t_dây + t_su  (1.19)

F_max = 1 / T_min  (1.20)

**b) Điều kiện áp dụng**

Các thành phần trễ lấy giá trị lớn nhất. Hai flip-flop dùng cùng cạnh của cùng một clock; công thức bỏ qua độ lệch và độ bất định của clock.

**c) Ví dụ**

*(số minh họa)* Cho t_cq = 0,5 ns; t_logic = 3,9 ns; t_dây = 2,5 ns; t_su = 0,1 ns.

1. T_min = 0,5 + 3,9 + 2,5 + 0,1 = 7,0 ns.
2. F_max = 1 / 7,0 ns ≈ 142,9 MHz.

#### 1.4.3.3 Slack setup

**a) Công thức**

slack setup = T − T_min  (1.21)

- Slack không âm: đường đạt yêu cầu và còn dư chừng đó thời gian.
- Slack âm: đường vi phạm setup.

**b) Ví dụ**

Mạch ở mục 1.4.3.2 chạy ở 100 MHz: slack = 10 − 7,0 = +3,0 ns, đạt. Nếu chạy ở 200 MHz: slack = 5 − 7,0 = −2,0 ns, vi phạm.

**Liên hệ FPGA.** Vivado tính slack của mọi đường và báo giá trị nhỏ nhất. Cách đọc báo cáo được trình bày ở chương 16.

> **Lưu ý.** Thiết kế thiếu ràng buộc clock có thể không báo vi phạm nào. Đó là do đường chưa được phân tích, không phải do mạch đạt yêu cầu.

#### 1.4.3.4 Đường tới hạn

**a) Định nghĩa**

**Đường tới hạn** (critical path) là đường có T_min lớn nhất trong các đường dùng chung một clock. Đường này quyết định F_max của cả thiết kế.

**b) Ví dụ**

Thiết kế có ba đường với T_min là 6,0 ns, 8,6 ns và 4,2 ns. Đường tới hạn là đường 8,6 ns, F_max ≈ 116,3 MHz. Rút ngắn hai đường còn lại không làm F_max tăng.

**c) Ngân sách thời gian**

Khi bắt đầu thiết kế, công thức được dùng theo chiều ngược: từ tần số yêu cầu tính ra lượng logic được phép.

*(số minh họa)* Yêu cầu 200 MHz, t_cq = 0,5 ns, t_su = 0,1 ns, mỗi tầng LUT kèm dây dẫn trễ trung bình 1,0 ns:

1. T = 5 ns.
2. Phần còn lại cho logic và dây: 5 − 0,5 − 0,1 = 4,4 ns.
3. Số tầng tối đa là 4, còn dư slack +0,4 ns.

#### 1.4.3.5 Phương pháp chèn thanh ghi

**a) Nguyên lý**

Chèn một thanh ghi vào giữa đường tới hạn sẽ chia đường đó thành hai đoạn ngắn hơn. Kỹ thuật này gọi là **pipeline** (chương 17).

![Hình 1.38. Chèn thanh ghi vào đường dữ liệu.](hinh/pipeline.svg)

*Hình 1.38. Chèn thanh ghi vào đường dữ liệu.*

**b) Ví dụ**

Đường ở mục 1.4.3.2 có 6,4 ns logic và dây. Chia đều thành hai đoạn 3,2 ns:

1. T_min mỗi đoạn = 0,5 + 3,2 + 0,1 = 3,8 ns.
2. F_max ≈ 263,2 MHz.

**c) Giới hạn**

- F_max chưa tăng gấp đôi, vì t_cq và t_su xuất hiện lại ở mỗi đoạn.
- Kết quả đến muộn hơn một chu kỳ.
- Đường tới hạn có thể chuyển sang một đường khác; cần xét lại tất cả các đường.

**Luyện nhanh.**

- a) Cho t_cq = 0,5 ns; logic và dây 3,4 ns; t_su = 0,1 ns. Tính F_max.
- b) Tính slack setup của mạch câu a ở 200 MHz.
- c) Thiết kế có hai đường với T_min là 6 ns và 9 ns. Tính F_max.

### 1.4.4 Bài tập

#### 1.4.4.1 Bài tập cơ bản

**Đề bài**

*(số minh họa)* Một đường dữ liệu có t_cq = 0,5 ns, t_logic = 4,2 ns, t_dây = 3,2 ns và t_su = 0,1 ns.

- a) Tính T_min và F_max.
- b) Tính slack setup ở 100 MHz và ở 150 MHz.

**Gợi ý.** Áp dụng (1.19), (1.20) và (1.21).

**Đáp số.** a) 8,0 ns; 125 MHz · b) +2,0 ns; khoảng −1,33 ns.

#### 1.4.4.2 Bài tập vận dụng

**Đề bài**

Một thiết kế có hai đường. Flip-flop có t_cq từ 0,2 ns đến 0,5 ns; t_su = 0,1 ns; t_h = 0,15 ns *(số minh họa)*.

| Đường | Trễ logic và dây lớn nhất | Trễ logic và dây nhỏ nhất |
|---|---|---|
| P | 5,4 ns | 1,2 ns |
| Q | 8,0 ns | 0,4 ns |

- a) Xác định đường tới hạn, F_max và slack setup nhỏ nhất ở 125 MHz.
- b) Tính slack hold của hai đường. Giảm tần số clock có sửa được vi phạm hold không? Vì sao?
- c) Chèn một thanh ghi chia trễ lớn nhất của đường Q thành hai nửa bằng nhau. Tính F_max mới.

**Gợi ý.** Setup dùng trễ lớn nhất, hold dùng trễ nhỏ nhất. Ở câu c, xét lại tất cả các đường.

**Đáp số.** a) đường Q; F_max ≈ 116,3 MHz; slack −0,6 ns · b) P: +1,25 ns; Q: +0,45 ns · c) ≈ 166,7 MHz.

#### 1.4.4.3 Bài tập nâng cao

**Đề bài**

Thiết kế bộ điều khiển đèn cho giao lộ của hai đường A và B. Trình tự lặp lại: A xanh 20 giây, A vàng 3 giây, B xanh 15 giây, B vàng 3 giây. Khi một đường xanh hoặc vàng, đường còn lại đỏ. Mạch dùng clock 100 MHz và có sẵn xung `tick`, mỗi giây một xung.

- a) Vẽ sơ đồ trạng thái Moore. Lập bảng đầu ra cho sáu đèn. Nêu điều kiện chuyển của mỗi trạng thái theo `tick` và bộ đếm giây `cnt`.
- b) Tính số flip-flop của trạng thái (mã hóa nhị phân và one-hot), số flip-flop của `cnt` và thời gian một vòng đèn.

**Gợi ý.** `cnt` về 0 mỗi khi đổi trạng thái, nên trạng thái kéo dài D giây kết thúc khi cnt = D − 1 và tick = 1.

**Đáp số.** a) 4 trạng thái; không trạng thái nào có hai đường cùng không đỏ · b) 2 và 4 flip-flop; cnt cần 5 flip-flop; 41 giây.

### Củng cố bài 1.4

1. Vì sao điều kiện hold không phụ thuộc vào chu kỳ clock?
2. FSM có 5 trạng thái cần bao nhiêu flip-flop khi mã hóa nhị phân và one-hot?
3. Khi nào nên chọn kiểu Mealy thay cho kiểu Moore?

---

## Tổng kết chương

| Chủ đề | Nội dung cốt lõi |
|---|---|
| Biểu diễn số | N giá trị cần ⌈log₂ N⌉ bit. Bù 2: bit dấu có trọng số −2^(n−1) |
| Cộng, trừ | C dành cho số không dấu, V dành cho số có dấu. A − B = A + NOT(B) + 1 |
| Mở rộng | Không dấu thêm 0; có dấu lặp lại bit dấu |
| Mạch tổ hợp | Đầu ra chỉ phụ thuộc đầu vào hiện tại; FPGA thực hiện bằng LUT |
| Mạch tuần tự | Tại cạnh lên, mọi flip-flop cùng nhận giá trị kế tiếp |
| Điều khiển | Reset ưu tiên hơn clock enable; dùng tick, không tự chia clock |
| FSM | Moore: đầu ra theo trạng thái. Mealy: đầu ra theo trạng thái và đầu vào |
| Thời gian | Setup giới hạn tần số: F_max = 1 / (t_cq + t_logic + t_dây + t_su). Hold không phụ thuộc tần số |

### Thuật ngữ

| Tiếng Việt | Tiếng Anh | Mục |
|---|---|---|
| Bit có trọng số lớn nhất, nhỏ nhất | MSB, LSB | 1.1.1.2 |
| Bù 2 | two's complement | 1.1.3.3 |
| Nhớ, tràn | carry, overflow | 1.1.4.3, 1.1.4.4 |
| Mở rộng dấu | sign extension | 1.1.5.1 |
| Bão hòa | saturation | 1.1.4.6 |
| Mạch tổ hợp | combinational circuit | 1.2.1 |
| Bảng sự thật, bảng tra | truth table, look-up table (LUT) | 1.2.1 |
| Bộ chọn kênh, bộ giải mã | multiplexer (mux), decoder | 1.2.3 |
| Bộ cộng đầy đủ, chuỗi nhớ | full adder, carry chain | 1.2.4 |
| Mạch tuần tự | sequential circuit | 1.3 |
| Thanh ghi, thanh ghi dịch | register, shift register | 1.3.2 |
| Máy trạng thái | finite state machine (FSM) | 1.4.1 |
| Thời gian thiết lập, thời gian giữ | setup time, hold time | 1.4.2 |
| Đường tới hạn, pipeline | critical path, pipeline | 1.4.3 |

## Đánh giá

### Câu hỏi cuối chương

Làm trong 45 phút, không tra cứu. Mỗi câu 1 điểm.

1. Giá trị của 0xA5 khi hiểu là số không dấu 8 bit và số bù 2 rộng 8 bit?
2. Bộ đếm từ 0 đến 999 cần bao nhiêu bit?
3. Tính 0xC8 + 0x64 với 8 bit; cho biết kết quả hex, C và V.
4. Rút gọn f = a·b + a·b̄ + ā·b.
5. Mux 8:1 rộng 1 bit có đặt vừa trong một LUT6 không? Vì sao?
6. Cộng 1011 + 0110 với c0 = 0. Ghi S và các bit nhớ c1 đến c4.
7. Khi clock đang ở mức 1, đầu vào d thay đổi. Đầu ra của latch D (trong suốt ở mức 1) và của flip-flop D cạnh lên thay đổi thế nào?
8. Clock 100 MHz đưa vào bộ đếm modulo 50 000. Tính tần số xung tick và số bit của bộ đếm.
9. Đầu ra một FSM đổi giá trị giữa chu kỳ, ngay khi đầu vào đổi. FSM thuộc kiểu nào? Vì sao?
10. Cho t_cq = 0,4 ns; t_logic + t_dây = 5,0 ns; t_su = 0,1 ns. Tính F_max và slack setup ở 200 MHz.

### Đối chiếu mục tiêu

| Mục tiêu | Bài tập | Câu hỏi |
|---|---|---|
| 1. Chuyển đổi số | 1.1.7.1 | 1, 2 |
| 2. Cờ và độ rộng | 1.1.6, 1.1.7.2, 1.1.7.3 | 3 |
| 3. Mạch tổ hợp | 1.2.5 | 4, 5, 6 |
| 4. Dạng sóng tuần tự | 1.3.4 | 7, 8 |
| 5. Máy trạng thái | 1.4.4.3 | 9 |
| 6. Thời gian | 1.4.4.1, 1.4.4.2 | 10 |

### Điều kiện qua chương

- [ ] Đạt ít nhất 8/10 câu hỏi cuối chương, trong đó câu 1 và câu 10 phải đúng.
- [ ] Hoàn thành bài thực hành 1.1.6 và các bài tập 1.1.7, 1.2.5, 1.3.4, 1.4.4; đã đối chiếu lời giải.
- [ ] Trình bày bằng lời, không nhìn tài liệu, vì sao đường chậm nhất quyết định F_max.

Lời giải và đáp án: `loi_giai/C01.md`.

## Tài liệu tham khảo

1. AMD, *7 Series FPGAs Configurable Logic Block User Guide* (UG474), bản 1.9: mục Look-Up Table. <https://docs.amd.com/go/en-US/ug474_7Series_CLB>
2. S. L. Harris, D. M. Harris, *Digital Design and Computer Architecture*: chương 1 – 3 và chương 5 (đọc thêm).

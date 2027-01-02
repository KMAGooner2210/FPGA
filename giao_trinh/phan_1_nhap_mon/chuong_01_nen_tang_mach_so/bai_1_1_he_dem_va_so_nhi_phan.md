# Bài 1.1 Hệ đếm và số nhị phân

[Chương 1](README.md) · [Lời giải](loi_giai/bai_1_1.md) · [Mã nguồn lab](lab/add8/)

**Mục tiêu.** Sau bài này, người học có thể:

1. Giải thích điện áp trở thành bit như thế nào và nhóm bit tương ứng với bó dây nào trong mạch.
2. Chuyển đổi số tối đa 8 bit giữa hệ thập phân, nhị phân và hex mà không cần tra cứu.
3. Đọc và viết số âm ở dạng bù 2.
4. Xác định cờ nhớ C, cờ tràn V của phép cộng, phép trừ và chọn đúng cờ theo kiểu số.
5. Tính độ rộng cần thiết của tín hiệu và tìm nguyên nhân của lỗi sai độ rộng.

**Thời lượng:** 4,5 giờ (ước lượng). **Kiến thức cần có:** lũy thừa của 2.

Mạch số chỉ lưu và biến đổi các bit. Ý nghĩa của những bit đó, là số đếm, nhiệt độ hay mẫu âm thanh, do người thiết kế quy định. Bài này trình bày các quy ước quan trọng nhất và những lỗi phát sinh khi áp dụng sai quy ước.

**Câu hỏi khởi động.** Trong số thập phân 507, chữ số 5 đóng góp giá trị bao nhiêu? Vì sao?

## 1.1.1 Bit và hệ đếm theo vị trí

Trong bài nháy LED đã nạp lên board EBAZ4205, FPGA chỉ làm một việc: đổi điện áp trên hai chân W13 và W14. Không có "sáng", "tắt" hay "số 5" nào chạy trong dây dẫn, chỉ có điện áp. Mục này trả lời hai câu hỏi: điện áp trở thành bit như thế nào, và nhiều bit trở thành một con số như thế nào.

### 1.1.1.1 Tín hiệu số và bit

**a) Hai mức logic**

Mạch số chỉ phân biệt hai mức điện áp trên một dây. Mức thấp được đọc là 0, mức cao được đọc là 1. Một giá trị 0 hoặc 1 gọi là một **bit** (binary digit).

Ranh giới giữa hai mức do chuẩn điện áp của chân quy định. Hai chân LED trên board dùng chuẩn **LVCMOS33**, cấp nguồn 3,3 V. Với chuẩn này, đầu vào của chip hiểu điện áp như sau [1]:

- Từ 0,8 V trở xuống: bit 0.
- Từ 2,0 V trở lên: bit 1.
- Giữa 0,8 V và 2,0 V: **vùng không xác định**, không bảo đảm đọc ra 0 hay 1.

![Hình 1.1. Hai mức logic của đầu vào LVCMOS33.](hinh/muc_logic.svg)

*Hình 1.1. Hai mức logic của đầu vào LVCMOS33. Dạng sóng là minh họa, hai ngưỡng lấy từ [1].*

Khi đổi từ 0 sang 1, tín hiệu buộc phải đi qua vùng không xác định. Điều này chấp nhận được nếu mạch chỉ đọc tín hiệu sau khi nó đã ổn định. Bài 1.3 trình bày cách chọn thời điểm đọc.

**b) Biên chống nhiễu**

Đầu ra của chip bảo đảm mức chặt hơn đầu vào yêu cầu: mức 0 không quá 0,4 V, mức 1 không dưới 2,9 V [1]. Phần chênh lệch gọi là **biên chống nhiễu** (noise margin), tức lượng nhiễu mà đường dây chịu được trước khi bit có thể bị đọc sai.

![Hình 1.2. Biên chống nhiễu của LVCMOS33.](hinh/bien_chong_nhieu.svg)

*Hình 1.2. Biên chống nhiễu khi hai đầu đều dùng LVCMOS33, nguồn 3,3 V.*

- Biên ở mức 0: 0,8 − 0,4 = 0,4 V.
- Biên ở mức 1: 2,9 − 2,0 = 0,9 V.

Đây cũng là lý do mạch số dùng hai mức thay vì mười. Nếu chia 3,3 V thành 10 mức cho 10 chữ số thập phân, hai mức cạnh nhau chỉ cách 3,3 / 9 ≈ 0,37 V. Nhiễu quá một nửa khoảng đó, khoảng 0,18 V, đã đủ gây nhầm.

**c) Ý nghĩa của bit do người thiết kế quy định**

Bit 1 không mặc định có nghĩa là "bật". Trên EBAZ4205, LED **sáng khi chân ở mức 0** và tắt khi chân ở mức 1. Cách nối này gọi là tích cực mức thấp (active low). Tên tín hiệu thường có hậu tố `_n` để báo điều đó, ví dụ `led_green_n`.

**d) Ví dụ**

Một đầu vào LVCMOS33 nhận tín hiệu từ một đầu ra LVCMOS33:

| Điện áp phát | Nhiễu | Điện áp nhận | Kết quả đọc |
|---|---|---|---|
| 0,3 V | +0,4 V | 0,7 V | 0, đúng |
| 3,2 V | −0,5 V | 2,7 V | 1, đúng |
| 0,4 V | +0,7 V | 1,1 V | không bảo đảm |

Ở dòng thứ ba, nhiễu 0,7 V vượt biên 0,4 V của mức 0.

> **Cảnh báo.** Điện áp đưa vào chân LVCMOS33 không được vượt 3,45 V [1]. Nối tín hiệu 5 V trực tiếp vào board có thể làm hỏng chip.

### 1.1.1.2 Nhóm bit

**a) Số mẫu của n bit**

Một bit chỉ phân biệt được hai trường hợp. Muốn nhiều hơn, phải ghép nhiều bit thành nhóm. Mỗi cách điền 0 và 1 vào nhóm gọi là một **mẫu bit**.

Thêm một bit thì mỗi mẫu cũ tách thành hai mẫu mới, một mẫu có bit mới bằng 0 và một mẫu có bit mới bằng 1. Số mẫu vì vậy tăng gấp đôi sau mỗi bit: 2, 4, 8, 16, … Nhóm n bit có **2^n mẫu**.

| Tên nhóm | Số bit | Số mẫu |
|---|---|---|
| Bit | 1 | 2 |
| Nibble | 4 | 16 |
| Byte | 8 | 256 |
| Word | tùy hệ thống; với bộ xử lý ARM trên board là 32 | 4 294 967 296 |

*Bảng 1.1. Các nhóm bit thường gặp.*

**b) Nhóm bit là một bó dây**

Bên trong FPGA, mỗi bit của nhóm thường đi trên một dây riêng. Nhóm 8 bit vì vậy là **8 dây đi song song**, mỗi dây mang một bit, và cả 8 bit có mặt cùng một lúc.

![Hình 1.3. Nhóm 8 bit là 8 dây.](hinh/day_song_song.svg)

*Hình 1.3. Bên trái: 8 dây mang giá trị 1101_0110. Bên phải: cách vẽ gọn, gạch chéo kèm số 8 cho biết có 8 dây.*

Số dây của nhóm gọi là **độ rộng** (width). Đây là điểm khác với phần mềm: khai báo một tín hiệu rộng thêm 1 bit là yêu cầu thêm một dây thật, và thêm phần tử nhớ nếu tín hiệu đó cần được lưu. Cách gửi lần lượt từng bit trên một dây duy nhất được trình bày ở chương 10 (UART).

**c) Vị trí bit, MSB và LSB**

Các bit được đánh số từ phải sang trái, **bắt đầu từ 0**. Bit ngoài cùng bên phải là **LSB** (least significant bit, bit thấp nhất). Bit ngoài cùng bên trái là **MSB** (most significant bit, bit cao nhất).

![Hình 1.4. Vị trí bit, nibble và byte.](hinh/nhom_bit.svg)

*Hình 1.4. Vị trí bit, nibble và byte của mẫu 1101_0110.*

Nhóm 8 bit được ký hiệu `[7:0]`, đọc là "từ bit 7 xuống bit 0". SystemVerilog dùng đúng cách ghi này.

**d) Ví dụ**

Trong Hình 1.4, MSB (bit 7) bằng 1, LSB (bit 0) bằng 0, bit 5 bằng 0. Nibble cao là 1101, nibble thấp là 0110. Dấu gạch dưới chỉ để dễ đọc, không làm đổi giá trị.

Hai LED trên board tạo thành một nhóm 2 bit. Đặt `led_red_n` là bit 1 và `led_green_n` là bit 0, nhóm này có 2² = 4 mẫu:

| `led_red_n` | `led_green_n` | LED đỏ | LED xanh |
|---|---|---|---|
| 0 | 0 | sáng | sáng |
| 0 | 1 | sáng | tắt |
| 1 | 0 | tắt | sáng |
| 1 | 1 | tắt | tắt |

*Bảng 1.2. Bốn mẫu của nhóm hai LED.*

Bài nháy LED chỉ luân phiên hai mẫu 01 và 10.

> **Lưu ý.** Nhóm 8 bit có bit cao nhất là bit 7, không có bit 8. Nhầm lẫn này gây lỗi thiếu hoặc thừa một bit khi khai báo tín hiệu.

### 1.1.1.3 Hệ đếm theo vị trí

**a) Trọng số và cơ số**

Trong hệ thập phân, 507 = 5·100 + 0·10 + 7·1. Chữ số 5 đóng góp 500 vì nó đứng ở hàng trăm. Hệ số đi kèm mỗi vị trí, ở đây là 100, 10 và 1, gọi là **trọng số** của vị trí đó.

Số lượng chữ số của một hệ đếm gọi là **cơ số**, ký hiệu B. Hệ thập phân có B = 10: đếm hết từ 0 đến 9 thì phải nhớ sang hàng bên trái. Vì vậy, mỗi vị trí có trọng số gấp B lần vị trí bên phải nó.

Tổng quát, số có n chữ số d(n−1)…d(1)d(0) trong hệ cơ số B có giá trị:

X = Σ d(i) · B^i, với i từ 0 đến n − 1  (1.1)

Trong đó d(i) là chữ số ở vị trí i, nhận giá trị từ 0 đến B − 1, còn B^i là trọng số của nó.

**b) Hệ nhị phân**

Hệ nhị phân có B = 2, mỗi chữ số là một bit. Trọng số tăng gấp đôi sau mỗi vị trí: 1, 2, 4, 8, … Công thức (1.1) trở thành:

X = Σ b(i) · 2^i, với i từ 0 đến n − 1  (1.2)

Mỗi bit chỉ bằng 0 hoặc 1, nên giá trị của số chính là **tổng trọng số của các bit bằng 1**.

| Giá trị | Bit 2 (trọng số 4) | Bit 1 (trọng số 2) | Bit 0 (trọng số 1) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 |
| 2 | 0 | 1 | 0 |
| 3 | 0 | 1 | 1 |
| 4 | 1 | 0 | 0 |
| 5 | 1 | 0 | 1 |
| 6 | 1 | 1 | 0 |
| 7 | 1 | 1 | 1 |

*Bảng 1.3. Đếm từ 0 đến 7 bằng 3 bit.*

Trong Bảng 1.3, bit 0 đổi sau mỗi lần đếm, bit 1 đổi sau 2 lần và bit 2 đổi sau 4 lần, đúng bằng trọng số của chúng. Công thức (1.2) chỉ dùng cho số **không dấu**. Số âm có quy ước riêng ở mục 1.1.3.

**c) Hệ hex**

Dãy bit dài khó đọc và dễ chép sai. Hệ **hex** (hexadecimal) có B = 16 nên viết gọn hơn. Hệ này cần 16 chữ số, trong đó sáu chữ số cuối dùng chữ cái: A = 10, B = 11, C = 12, D = 13, E = 14, F = 15.

| Hệ đếm | Cơ số | Chữ số | Trọng số từ phải sang trái |
|---|---|---|---|
| Thập phân | 10 | 0 – 9 | 1, 10, 100, 1000, … |
| Nhị phân | 2 | 0, 1 | 1, 2, 4, 8, … |
| Hex | 16 | 0 – 9, A – F | 1, 16, 256, 4096, … |

*Bảng 1.4. Ba hệ đếm dùng trong thiết kế số.*

Số hex được ghi kèm tiền tố `0x`. Nếu thiếu tiền tố, "10" có thể là mười, là hai (nhị phân) hoặc là mười sáu (hex).

**d) Ví dụ**

Tính giá trị của mẫu 1101_0110 theo (1.2):

![Hình 1.5. Giá trị của 1101_0110 là tổng trọng số các bit bằng 1.](hinh/trong_so.svg)

*Hình 1.5. Giá trị của 1101_0110 là tổng trọng số các bit bằng 1.*

Tính giá trị của 0xD6 theo (1.1) với B = 16: 13·16 + 6·1 = 214. Hai kết quả bằng nhau, vì 1101_0110 và 0xD6 là hai cách viết của cùng một số.

### 1.1.1.4 Hệ quả của trọng số

**a) Mức ảnh hưởng của một bit sai**

Khi bit i bị đọc sai, giá trị lệch đúng 2^i. Với số 8 bit, sai bit 0 chỉ làm lệch 1, còn sai bit 7 làm lệch 128. Cùng là một bit sai, hậu quả khác nhau 128 lần.

Suy luận này dùng được theo chiều ngược lại. Nếu kết quả đo luôn lệch đúng 16, cần kiểm tra dây của bit 4 trước tiên.

**b) Dịch bit**

Dịch trái một vị trí là chuyển mọi bit sang vị trí có trọng số gấp đôi và điền 0 vào bit 0. Giá trị vì vậy **tăng gấp đôi**, với điều kiện không có bit 1 nào bị đẩy ra ngoài độ rộng.

Dịch phải một vị trí là **chia đôi và bỏ phần dư**, vì bit 0 bị đẩy ra ngoài.

Trong mạch, dịch một số vị trí cố định chỉ là nối dây lệch đi, không cần mạch tính toán. Vì vậy, nhân hoặc chia số không dấu cho 2, 4, 8, … gần như không tốn tài nguyên.

**c) Thứ tự dây**

Trọng số gắn với vị trí, nên nối đúng số dây nhưng sai thứ tự vẫn cho giá trị sai. Lỗi thường gặp là nối ngược cả nhóm: bit 0 vào chỗ bit 7, bit 1 vào chỗ bit 6, …

**d) Ví dụ**

Lấy số 13 = 0000_1101:

- Dịch trái một vị trí: 0001_1010 = 16 + 8 + 2 = 26, đúng bằng 13·2.
- Dịch phải một vị trí: 0000_0110 = 6, vì 13 / 2 = 6 dư 1.
- Nối ngược 8 dây: 1011_0000 = 128 + 32 + 16 = 176.

Lấy số 200 = 1100_1000, dịch trái một vị trí trong 8 bit: bit 7 bằng 1 bị đẩy ra ngoài, kết quả là 1001_0000 = 144 thay vì 400.

**Luyện nhanh.** *(đáp án ở [lời giải](loi_giai/bai_1_1.md))*

- a) Một đầu vào LVCMOS33 nhận điện áp 1,1 V. Bit đọc được là 0 hay 1?
- b) Nhóm 6 bit có bao nhiêu mẫu? Bit cao nhất mang số thứ tự nào?
- c) Một mạch gửi số 3 qua 8 dây nhưng bị nối ngược thứ tự. Phía nhận đọc được giá trị nào?

## 1.1.2 Chuyển đổi hệ đếm

Người thiết kế nghĩ bằng số thập phân, mạch lưu số nhị phân, còn công cụ thường hiển thị hex. Mục này trình bày cách chuyển đổi giữa ba hệ.

### 1.1.2.1 Chuyển đổi nhị phân sang thập phân

**a) Cơ sở**

Phép chuyển đổi áp dụng trực tiếp công thức (1.2): cộng trọng số của các bit bằng 1.

**b) Các lũy thừa của 2 thường dùng**

| n | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2^n | 1 | 2 | 4 | 8 | 16 | 32 | 64 | 128 | 256 | 512 | 1024 |

*Bảng 1.5. Các lũy thừa của 2 cần ghi nhớ.*

Các giá trị lớn hơn được suy ra nhanh từ 2^10 ≈ 1000. Ví dụ, 2^20 ≈ 1 triệu, 2^30 ≈ 1 tỷ và 2^27 = 2^7 · 2^20 ≈ 128 triệu.

**c) Các bước thực hiện**

1. Ghi trọng số trên từng bit, bắt đầu từ 1 ở LSB.
2. Giữ lại trọng số của các bit bằng 1.
3. Cộng các trọng số đó.

**d) Ví dụ**

Đổi 0100_1101: các bit bằng 1 có trọng số 64, 8, 4 và 1. Kết quả là 64 + 8 + 4 + 1 = 77.

> **Lưu ý.** Số lẻ luôn có LSB bằng 1, số chẵn luôn có LSB bằng 0. Đây là cách phát hiện nhanh kết quả sai.

### 1.1.2.2 Chuyển đổi thập phân sang nhị phân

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

![Hình 1.6. Đổi 214 sang nhị phân bằng phép chia liên tiếp cho 2.](hinh/chia_lien_tiep.svg)

*Hình 1.6. Đổi 214 sang nhị phân bằng phép chia liên tiếp cho 2.*

Phép chia dừng khi thương bằng 0. Đọc các số dư theo chiều ngược lại, từ số dư cuối cùng về số dư đầu tiên, được 1101_0110.

**c) Lựa chọn phương pháp**

- Phương pháp trừ trọng số nhanh khi tính nhẩm với số có tối đa 8 bit.
- Phương pháp chia liên tiếp áp dụng máy móc được cho mọi số và dễ viết thành chương trình.

**d) Kiểm tra kết quả**

Đổi ngược về thập phân: 128 + 64 + 16 + 4 + 2 = 214, đúng với số ban đầu.

> **Lưu ý.** Số dư đầu tiên là LSB, không phải MSB. Với số 13, các số dư lần lượt là 1, 0, 1, 1. Đọc đúng chiều được 1101; đọc sai chiều được 1011, tức là 11.

### 1.1.2.3 Chuyển đổi nhị phân và hex

**a) Quan hệ 4 bit với 1 chữ số hex**

Bốn bit có đúng 16 mẫu, bằng số chữ số của hệ 16. Mỗi nhóm 4 bit vì vậy ứng với đúng một chữ số hex, không cần tính toán giữa các nhóm.

![Hình 1.7. Mỗi nhóm 4 bit ứng với một chữ số hex.](hinh/nhi_phan_hex.svg)

*Hình 1.7. Mỗi nhóm 4 bit ứng với một chữ số hex.*

**b) Bảng 16 giá trị**

| Nhị phân | Hex | Nhị phân | Hex | Nhị phân | Hex | Nhị phân | Hex |
|---|---|---|---|---|---|---|---|
| 0000 | 0 | 0100 | 4 | 1000 | 8 | 1100 | C |
| 0001 | 1 | 0101 | 5 | 1001 | 9 | 1101 | D |
| 0010 | 2 | 0110 | 6 | 1010 | A | 1110 | E |
| 0011 | 3 | 0111 | 7 | 1011 | B | 1111 | F |

*Bảng 1.6. Chuyển đổi giữa nhóm 4 bit và hex.*

**c) Các bước thực hiện**

1. Chia dãy bit thành nhóm 4 bit, **bắt đầu từ bên phải**.
2. Nếu nhóm trái cùng thiếu bit, thêm các bit 0 vào bên trái. Cách này áp dụng cho số không dấu.
3. Tra từng nhóm theo Bảng 1.6.

Chiều ngược lại: thay mỗi chữ số hex bằng 4 bit tương ứng.

**d) Ví dụ**

- 10_1101_0011 có 10 bit. Chia nhóm từ phải được 10, 1101, 0011; thêm 0 thành 0010, 1101, 0011. Kết quả là 0x2D3.
- 0x3C = 0011_1100 = 32 + 16 + 8 + 4 = 60.

**Liên hệ FPGA.** Vivado thường hiển thị tín hiệu nhiều bit ở dạng hex. Đọc nhanh Bảng 1.6 giúp ích trực tiếp khi gỡ lỗi.

### 1.1.2.4 Số bit cần thiết

**a) Số bit cho N giá trị**

Một mạch cần phân biệt N giá trị, từ 0 đến N − 1. Nhóm n bit có 2^n mẫu, nên cần 2^n ≥ N:

n = ⌈log₂ N⌉, với N ≥ 2  (1.3)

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

*Bảng 1.7. Số bit theo hai cách phát biểu yêu cầu.*

**c) Ví dụ: bộ đếm của bài nháy LED**

Clock lấy từ PS của board là 50 MHz, tức 50 000 000 chu kỳ mỗi giây. Để LED đổi trạng thái sau mỗi 0,5 giây, mạch phải đếm N = 25 000 000 chu kỳ, từ 0 đến 24 999 999.

1. 2^24 = 16 777 216 < N, chưa đủ.
2. 2^25 = 33 554 432 ≥ N, đủ.
3. Bộ đếm cần 25 bit.

Mã nguồn `projects/01_blink/rtl/blink.v` khai báo bộ đếm 32 bit cho tiện. Báo cáo tài nguyên của Vivado ghi cả thiết kế dùng 28 flip-flop (phần tử nhớ 1 bit, mục 1.3.1). Trong đó 1 dùng cho LED, 2 cho mạch reset và 25 cho bộ đếm: Vivado đã tự bỏ 7 bit không bao giờ khác 0.

Chiều ngược lại thì công cụ không cứu được. Nếu khai báo bộ đếm chỉ 24 bit, nó quay về 0 ngay sau 16 777 215 và không bao giờ đạt 24 999 999. Với cách so sánh bằng của `blink.v`, LED sẽ **không đổi trạng thái lần nào**.

> **Lưu ý.** Chọn dư độ rộng có thể tốn tài nguyên. Chọn thiếu làm mạch chạy sai mà công cụ không nhất thiết báo lỗi.

### 1.1.2.5 Hằng số trong SystemVerilog

**a) Ba thành phần của hằng số**

Trong SystemVerilog, hằng số thường được viết theo dạng *độ rộng* `'` *cơ số* *giá trị*.

| Cách viết | Độ rộng | Cơ số | Giá trị |
|---|---|---|---|
| `8'b1101_0110` | 8 bit | nhị phân (b) | 214 |
| `8'hD6` | 8 bit | hex (h) | 214 |
| `8'd214` | 8 bit | thập phân (d) | 214 |

*Bảng 1.8. Ba cách viết cùng một hằng số.*

**b) Ý nghĩa của độ rộng**

Độ rộng là số bit thật trong phần cứng, không phải số chữ số. `8'hD6` có hai chữ số hex nhưng rộng 8 bit.

**c) Ví dụ**

Hằng số 5 dùng trong mạch 4 bit được viết là `4'd5`, `4'h5` hoặc `4'b0101`. Cả ba tạo ra cùng một mẫu bit.

Ở chương này, người học chỉ cần đọc được ba cách viết trên. Chương 5 trình bày đầy đủ cú pháp.

**Luyện nhanh.**

- a) Đổi 0x3C sang thập phân.
- b) Đổi 77 sang nhị phân 8 bit.
- c) Cần bao nhiêu bit để biểu diễn các số từ 0 đến 200?

## 1.1.3 Số không dấu và số có dấu

Một cảm biến trong kho lạnh gửi byte 0xF6. Đọc theo công thức (1.2) được 246 °C, một giá trị vô lý. Byte này thực ra biểu diễn −10 °C. Mục này giải thích vì sao.

### 1.1.3.1 Số không dấu

**a) Định nghĩa**

Số không dấu (unsigned) dùng mọi bit làm trọng số dương. Giá trị được tính theo (1.2).

**b) Miền biểu diễn**

Mẫu nhỏ nhất gồm toàn bit 0, mẫu lớn nhất gồm toàn bit 1. Miền biểu diễn của n bit là từ 0 đến 2^n − 1.

**c) Ví dụ**

| Số bit | Giá trị nhỏ nhất | Giá trị lớn nhất |
|---|---|---|
| 4 | 0 | 15 |
| 8 | 0 | 255 |
| 12 | 0 | 4095 |
| 16 | 0 | 65 535 |

*Bảng 1.9. Miền của số không dấu.*

Số không dấu phù hợp cho số đếm, địa chỉ và kích thước, tức những đại lượng không bao giờ âm.

### 1.1.3.2 Các phương pháp biểu diễn số âm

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

*Bảng 1.10. Ba phương pháp biểu diễn số âm.*

**d) Lựa chọn trong thực tế**

Hầu hết hệ thống số hiện nay dùng bù 2 cho số nguyên có dấu. Từ đây về sau, "số có dấu" được hiểu là số bù 2.

**e) Ví dụ**

Với 4 bit, số −3 được viết theo ba cách: 1011 (dấu và độ lớn), 1100 (bù 1), 1101 (bù 2). Cộng +3 = 0011 với dạng bù 2: 0011 + 1101 = 1_0000. Giữ 4 bit thấp được 0000, đúng bằng 0 mà không cần xử lý dấu.

### 1.1.3.3 Số bù 2

**a) Trọng số âm của MSB**

Trong số bù 2 (two's complement), mọi bit giữ nguyên trọng số, riêng MSB có trọng số âm:

X = −b(n−1) · 2^(n−1) + Σ b(i) · 2^i, với i từ 0 đến n − 2  (1.4)

Tổng của mọi trọng số dương là 2^(n−1) − 1, nhỏ hơn trọng số của MSB. Vì vậy, số âm khi và chỉ khi MSB bằng 1. MSB còn được gọi là **bit dấu**.

**b) Vòng số 4 bit**

![Hình 1.8. Vòng số 4 bit: mẫu bit, giá trị không dấu và giá trị bù 2.](hinh/vong_bu2.svg)

*Hình 1.8. Vòng số 4 bit: mẫu bit, giá trị không dấu và giá trị bù 2.*

Đi một bước theo chiều kim đồng hồ là cộng 1. Sau mẫu 1111 là mẫu 0000, vì bit nhớ thứ năm không có chỗ lưu. Mẫu đứng ngay trước 0000 vì thế đóng vai trò của −1.

Giá trị bù 2 tăng đều trên cả vòng và chỉ bị ngắt tại một chỗ, giữa +7 và −8.

**c) Miền biểu diễn**

−2^(n−1) ≤ X ≤ 2^(n−1) − 1  (1.5)

Phía âm nhiều hơn phía dương một giá trị, vì số 0 chiếm một mẫu có MSB bằng 0. Với 8 bit, miền là −128 đến 127.

**d) Ví dụ**

Tìm giá trị có dấu của 0xF6:

1. Viết nhị phân: 1111_0110. MSB bằng 1 nên số âm.
2. Theo (1.4): −128 + 64 + 32 + 16 + 4 + 2 = −10.

Cách tính nhanh: khi MSB bằng 1, lấy giá trị không dấu trừ 2^n. Ở đây 246 − 256 = −10.

### 1.1.3.4 Phép đổi dấu

**a) Quy tắc đảo bit và cộng 1**

−X = NOT(X) + 1, giữ n bit thấp  (1.6)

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

Với 8 bit, đổi dấu 0x80 (−128): đảo bit được 0111_1111, cộng 1 được 1000_0000, tức lại là −128. Số +128 nằm ngoài miền (1.5) nên không biểu diễn được.

> **Lưu ý.** Mạch tính trị tuyệt đối 8 bit cho kết quả sai với đầu vào −128, trừ khi đầu ra được mở rộng thành 9 bit có dấu hoặc được hiểu là số không dấu.

### 1.1.3.5 Hai cách hiểu của một mẫu bit

**a) So sánh hai cách hiểu**

![Hình 1.9. Hai cách hiểu cùng một mẫu 8 bit.](hinh/hai_cach_hieu.svg)

*Hình 1.9. Hai cách hiểu cùng một mẫu 8 bit.*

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

*Bảng 1.11. Một mẫu bit, hai giá trị.*

> **Lưu ý.** So sánh số âm bằng phép so sánh không dấu cho kết quả sai: 0xF6 (−10) bị coi là lớn hơn 0x05 (5). Dấu hiệu nhận biết là mạch chỉ sai khi dữ liệu âm.

**Luyện nhanh.**

- a) Mẫu 0xE0 có giá trị bao nhiêu nếu là số bù 2 rộng 8 bit?
- b) Viết −1 dưới dạng 8 bit.
- c) Nêu miền giá trị của số bù 2 rộng 6 bit.

## 1.1.4 Phép cộng và phép trừ nhị phân

Một mạch cộng hai mẫu âm thanh 8 bit có dấu, 100 và 50. Kết quả đọc ra là −106. Mục này trình bày cách mạch cộng hoạt động và hai loại cờ báo kết quả sai.

### 1.1.4.1 Phép cộng nhị phân

**a) Phép cộng một cột**

Mỗi cột cộng tối đa ba bit: hai bit của hai số hạng và bit nhớ từ cột bên phải.

| Tổng các bit 1 trong cột | Viết nhị phân | Bit tổng | Bit nhớ |
|---|---|---|---|
| 0 | 00 | 0 | 0 |
| 1 | 01 | 1 | 0 |
| 2 | 10 | 0 | 1 |
| 3 | 11 | 1 | 1 |

*Bảng 1.12. Kết quả của phép cộng một cột.*

**b) Sự lan truyền của bit nhớ**

Phép cộng nhiều bit thực hiện từng cột từ LSB đến MSB. Bit nhớ của mỗi cột được chuyển sang cột bên trái.

![Hình 1.10. Phép cộng 0x64 + 0x32 theo từng cột.](hinh/cong_tung_cot.svg)

*Hình 1.10. Phép cộng 0x64 + 0x32 theo từng cột.*

**c) Kết quả n bit**

Mạch cộng n bit chỉ giữ n bit thấp. Bit nhớ ra khỏi MSB được đưa ra riêng. Phép cộng này được gọi là phép cộng modulo 2^n.

**d) Ví dụ**

0xF0 + 0x20 với 8 bit: 240 + 32 = 272 = 256 + 16. Kết quả 8 bit là 16 = 0x10 và bit nhớ ra bằng 1.

### 1.1.4.2 Phép trừ bằng số bù 2

**a) Công thức biến đổi**

Trừ B giống như cộng với −B. Theo (1.6):

A − B = A + NOT(B) + 1  (1.7)

Nhờ đó, mạch trừ dùng lại mạch cộng. Chỉ cần đảo các bit của B và đặt bit nhớ vào cột đầu tiên bằng 1.

**b) Ý nghĩa của bit nhớ**

Vế phải của (1.7) có giá trị A − B + 2^n nếu tính đủ bit.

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

### 1.1.4.3 Cờ nhớ C

**a) Định nghĩa**

Gọi c(n) là bit nhớ ra khỏi MSB. **Cờ nhớ** (carry) là C = c(n).

**b) Ý nghĩa với phép cộng không dấu**

C = 1 khi tổng thật lớn hơn 2^n − 1. Kết quả n bit khi đó nhỏ hơn tổng thật đúng 2^n.

**c) Ví dụ**

Phép 0xF0 + 0x20 có C = 1. Kết quả đọc được là 16, tổng thật là 272, chênh lệch đúng 256.

> **Lưu ý.** Bit nhớ không mất đi vô ích. Nếu lưu thêm C làm bit thứ 9, mạch có kết quả đúng: 1_0001_0000 = 272.

### 1.1.4.4 Cờ tràn V

**a) Nguyên nhân tràn**

**Tràn** (overflow) xảy ra khi tổng có dấu nằm ngoài miền (1.5). Với 8 bit, 100 + 50 = 150 vượt quá 127. Mẫu bit của 150 được đọc thành 150 − 256 = −106.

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

*Bảng 1.13. Tràn xảy ra đúng khi c(n) khác c(n−1).*

Từ bảng suy ra:

V = c(n) ⊕ c(n−1)  (1.8)

**d) Ví dụ**

Phép 0x64 + 0x32 trong Hình 1.10: bit nhớ vào MSB bằng 1, bit nhớ ra khỏi MSB bằng 0. Vậy V = 1. Kiểm tra bằng dấu: hai số dương cho kết quả 0x96 có MSB bằng 1, đúng là tràn.

**e) Tràn trong phép trừ**

Phép trừ dùng lại bộ cộng theo (1.7), nên (1.8) vẫn đúng. Khi so dấu, phải so hai số **thực sự đi vào bộ cộng** là A và NOT(B), không phải A và B. Hệ quả: phép trừ chỉ có thể tràn khi A và B **khác dấu**.

Ví dụ, 0x50 − 0x90 theo nghĩa có dấu là 80 − (−112) = 192, vượt quá 127. Mạch tính 0x50 + 0x6F + 1 = 0xC0. Hai số đi vào đều có MSB bằng 0 nhưng kết quả có MSB bằng 1, nên V = 1. Kết quả đọc được là −64, lệch đúng 256.

### 1.1.4.5 Phân biệt cờ C và cờ V

**a) Bốn trường hợp**

Hai cờ độc lập với nhau, nên có đủ bốn tổ hợp.

![Hình 1.11. Bốn tổ hợp của cờ C và cờ V với phép cộng 8 bit.](hinh/bon_truong_hop_cv.svg)

*Hình 1.11. Bốn tổ hợp của cờ C và cờ V với phép cộng 8 bit.*

**b) Cờ tương ứng với từng kiểu số**

| Kiểu dữ liệu | Cờ cần xem | Cờ không dùng |
|---|---|---|
| Không dấu | C | V |
| Có dấu | V | C |

*Bảng 1.14. Chọn cờ theo kiểu dữ liệu.*

Mạch cộng không biết dữ liệu có dấu hay không. Nó tạo cùng một mẫu bit trong cả hai trường hợp. Người thiết kế phải chọn đúng cờ.

**c) Ví dụ**

Phép 0xF0 + 0x20 cho C = 1, V = 0. Nếu dữ liệu là số đếm không dấu, kết quả 16 là sai vì tổng thật bằng 272. Nếu dữ liệu là nhiệt độ có dấu, kết quả 16 là đúng vì −16 + 32 = 16.

> **Lưu ý.** Lỗi thường gặp là dùng C để kiểm tra tràn cho số có dấu. Phép −16 + 32 có C = 1 nhưng kết quả hoàn toàn đúng.

### 1.1.4.6 Các phương pháp xử lý tràn

**a) Quay vòng**

Mạch giữ n bit thấp và bỏ qua phần tràn. Cách này không tốn thêm mạch, phù hợp với bộ đếm quay vòng. Với tín hiệu âm thanh hoặc điều khiển, kết quả nhảy từ giá trị lớn nhất sang giá trị nhỏ nhất và gây sai lệch lớn.

**b) Bão hòa**

Khi tràn, mạch trả về giá trị biên gần nhất (saturation). Kết quả vẫn sai nhưng sai lệch nhỏ hơn nhiều. Cách này cần thêm mạch phát hiện tràn và một bộ chọn.

![Hình 1.12. Kết quả 8 bit có dấu khi tổng thật tăng dần.](hinh/quay_vong_bao_hoa.svg)

*Hình 1.12. Kết quả 8 bit có dấu khi tổng thật tăng dần.*

**c) Tăng độ rộng**

Mạch dùng thêm bit cho kết quả, nên tràn không thể xảy ra. Cách này cho kết quả chính xác nhưng tốn thêm tài nguyên. Mục 1.1.5.3 trình bày cách tính số bit cần thêm.

**d) Ví dụ**

Tính 100 + 50 bằng ba cách:

| Phương pháp | Kết quả | Sai lệch |
|---|---|---|
| Quay vòng, 8 bit | −106 | 256 |
| Bão hòa, 8 bit | 127 | 23 |
| Tăng độ rộng, 9 bit | 150 | 0 |

*Bảng 1.15. Ba phương pháp xử lý tràn.*

**Liên hệ FPGA.** Phép cộng trong mã nguồn không tự báo tràn. Nếu thiết kế cần cờ V hoặc bão hòa, người thiết kế phải tự mô tả mạch đó.

**Luyện nhanh.**

- a) Tính 0x50 + 0x50 với 8 bit; ghi C và V.
- b) Tính 0xFF + 0x01 với 8 bit; ghi C và V.
- c) Tính 0x10 − 0x20 với 8 bit; ghi C.

## 1.1.5 Độ rộng của số

Trong phần mềm, số nguyên thường rộng 32 bit dù chỉ chứa số 5. Trong phần cứng, mỗi tín hiệu có độ rộng riêng. Mục này trình bày cách thay đổi độ rộng mà không làm sai giá trị.

### 1.1.5.1 Mở rộng số

**a) Mở rộng bằng 0**

Với số không dấu, các bit thêm vào bên trái đều bằng 0. Trọng số mới nhân với 0 nên giá trị không đổi.

**b) Mở rộng dấu**

Với số có dấu, các bit thêm vào lặp lại bit dấu (sign extension).

![Hình 1.13. Mở rộng 0xF6 từ 8 lên 16 bit theo hai cách.](hinh/mo_rong_dau.svg)

*Hình 1.13. Mở rộng 0xF6 từ 8 lên 16 bit theo hai cách.*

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

*Bảng 1.16. Mở rộng từ 8 lên 16 bit.*

### 1.1.5.2 Thu hẹp số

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

### 1.1.5.3 Độ rộng của kết quả

**a) Tổng hai số**

Tổng của hai số n bit cùng kiểu cần n + 1 bit. Ví dụ, 255 + 255 = 510, cần 9 bit.

**b) Tổng M số**

n_tổng = n + ⌈log₂ M⌉  (1.9)

Độ rộng này luôn đủ cho cả số không dấu và có dấu, với điều kiện mọi số hạng cùng kiểu và được mở rộng đúng cách. Khi M không phải lũy thừa của 2, đôi khi có thể bớt 1 bit nếu tính lại miền giá trị.

**c) Hiệu hai số không dấu**

Hiệu của hai số không dấu có thể âm. Hai số n bit cho hiệu từ −(2^n − 1) đến 2^n − 1, nên cần **n + 1 bit có dấu**. Ví dụ, hiệu của hai số đo 12 bit cần 13 bit có dấu. Trước khi trừ, phải mở rộng cả hai số bằng 0 lên 13 bit.

**d) Tích hai số**

Tích của số a bit và số b bit chứa vừa trong a + b bit, khi hai số cùng kiểu.

Kiểm tra với 8 bit:

- không dấu: 255 · 255 = 65 025, nhỏ hơn 65 536 = 2^16;
- có dấu: (−128) · (−128) = 16 384, nằm trong miền của 16 bit có dấu.

**e) Ví dụ**

Bộ lọc cộng 64 tích, mỗi tích của hai số có dấu 16 bit:

1. Mỗi tích rộng 16 + 16 = 32 bit.
2. Tổng 64 tích cần 32 + ⌈log₂ 64⌉ = 38 bit.

### 1.1.5.4 Lỗi độ rộng thường gặp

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

*Bảng 1.17. Chẩn đoán lỗi độ rộng.*

**Luyện nhanh.**

- a) Mở rộng số có dấu 0x85 từ 8 lên 16 bit.
- b) Mở rộng số không dấu 0x85 từ 8 lên 16 bit.
- c) Tổng của 5 số 10 bit cần bao nhiêu bit?

## 1.1.6 Thực hành mô phỏng bộ cộng 8 bit

Mã nguồn đã có sẵn trong [`lab/add8/`](lab/add8/). Người học chạy mô phỏng, đối chiếu với kết quả tính tay, rồi cố ý làm hỏng mạch để xem lỗi bị phát hiện như thế nào. Thời lượng: 45 phút. Bài này không cần board.

### 1.1.6.1 Mục đích và chuẩn bị

**a) Mục đích**

- Xem cùng một phép cộng ở ba cách đọc: hex, không dấu và có dấu.
- Kiểm chứng cờ C và cờ V đã học ở mục 1.1.4.
- Thấy được vì sao vài phép thử đúng chưa chứng minh mạch đúng.

**b) Công cụ và file**

| Thành phần | Vai trò |
|---|---|
| Icarus Verilog, GTKWave | Mô phỏng và xem dạng sóng, có trong OSS CAD Suite, đặt ở `~/tools/oss-cad-suite` |
| `lab/add8/rtl/add8.sv` | Bộ cộng 8 bit |
| `lab/add8/tb/tb_add8.sv` | Chương trình thử (testbench): đưa số vào, in và tự chấm kết quả |
| `lab/add8/scripts/chay_mo_phong.sh` | Lệnh chạy |

*Bảng 1.18. Các file của bài thực hành.*

**c) Dự đoán trước khi chạy**

Tính tay kết quả hex, C và V của bốn phép cộng sau và ghi ra giấy: 0x10 + 0x20; 0xF0 + 0x20; 0x64 + 0x32; 0x80 + 0x90.

### 1.1.6.2 Các bước tiến hành

| Bước | Thao tác | Kết quả phải quan sát được |
|---|---|---|
| 1 | Mở terminal trong thư mục `lab/add8` của chương này | |
| 2 | `./scripts/chay_mo_phong.sh` | Bốn dòng kết quả, dòng cuối `So loi: 0` |
| 3 | So từng dòng với dự đoán trên giấy | Khớp cả hex, C và V |
| 4 | Trong `tb/tb_add8.sv`, dưới dòng "Them phep cong cua nguoi hoc tai day", thêm `thu(8'h7F, 8'h01);` rồi chạy lại | Thêm một dòng, kết quả 80 |
| 5 | Tự thêm một phép cộng có C = 1, V = 0 và một phép cộng có C = 0, V = 1 | Cờ đúng như yêu cầu |
| 6 | `./scripts/chay_mo_phong.sh +vet_can` | `Da thu du 65536 phep cong`, `So loi: 0` |
| 7 | Trong `rtl/add8.sv`, sửa dòng `assign o_v` thành `assign o_v = o_c;` rồi lặp lại bước 6 | Nhiều dòng `LOI`, số lỗi khác 0 |
| 8 | Khôi phục dòng `assign o_v`, chạy lại bước 6 | `So loi: 0` |

*Bảng 1.19. Các bước thực hành.*

Xem dạng sóng (không bắt buộc): chạy `~/tools/oss-cad-suite/bin/gtkwave build/add8.vcd`, thêm tín hiệu `s` hai lần. Bấm chuột phải vào từng tín hiệu, mở **Data Format**, chọn **Decimal** cho một tín hiệu và **Signed Decimal** cho tín hiệu còn lại.

### 1.1.6.3 Kết quả và nhận xét

**a) Kết quả cần thấy ở bước 2**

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
- [ ] Bước 6 và bước 8 đều ghi `So loi: 0`; bước 7 báo lỗi.

**c) Câu hỏi phân tích**

1. Vì sao cột hex giống nhau cho cả hai cách hiểu?
2. Mạch hỏng ở bước 7 vẫn cho đúng hai trong bốn phép cộng ban đầu. Đó là hai phép nào? Điều này nói gì về việc chỉ thử vài trường hợp?
3. File `add8.sv` tính V bằng cách so dấu, không dùng (1.8). Hai cách có tương đương không? Giải thích bằng Bảng 1.13.

**Trạng thái mã nguồn:** đã lint bằng Verilator và đã mô phỏng đủ 65 536 trường hợp bằng Icarus Verilog; chưa tổng hợp bằng Vivado, chưa chạy trên board.

## 1.1.7 Bài tập

### 1.1.7.1 Bài tập cơ bản

**Đề bài**

- a) Đổi 183 sang nhị phân 8 bit và hex.
- b) Mẫu bit ở câu a có giá trị bao nhiêu nếu hiểu là số bù 2?
- c) Biểu diễn −100 bằng số bù 2 rộng 8 bit, rồi mở rộng lên 16 bit. Viết cả hai kết quả ở dạng hex.
- d) Đổi 0x2F4 sang nhị phân và thập phân.
- e) Nêu miền giá trị của số 10 bit không dấu và của số 10 bit có dấu.
- f) Với clock 50 MHz, bộ đếm tạo khoảng thời gian 1 ms cần ít nhất bao nhiêu bit?

**Gợi ý.** Xem mục 1.1.2 cho câu a, d, f; mục 1.1.3 cho câu b, e; mục 1.1.5.1 cho câu c.

**Đáp số.** a) 1011_0111, 0xB7 · b) −73 · c) 0x9C và 0xFF9C · d) 10_1111_0100 và 756 · e) 0 đến 1023; −512 đến 511 · f) 16 bit.

### 1.1.7.2 Bài tập vận dụng

**Đề bài**

- a) Thực hiện năm phép tính sau với độ rộng 8 bit. Ghi kết quả hex, cờ C và cờ V.

| Phép tính | Kết quả | C | V |
|---|---|---|---|
| 0x64 + 0x1B | | | |
| 0x80 + 0xFF | | | |
| 0x7F + 0x01 | | | |
| 0x30 − 0x50 | | | |
| 0x70 − 0xA0 | | | |

- b) Một mạch cộng 16 mẫu, mỗi mẫu rộng 8 bit có dấu. Tổng cần bao nhiêu bit?
- c) Ghép hai chân LED của EBAZ4205 thành nhóm 2 bit, `led_red_n` là bit 1 và `led_green_n` là bit 0. Viết hằng số SystemVerilog để chỉ LED đỏ sáng.
- d) Một mạch đọc giá trị 0x95 từ 8 dây, nhưng dây bit 2 bị đứt và luôn đọc là 0. Mạch đọc được giá trị thập phân nào, lệch bao nhiêu?

**Gợi ý.** Thực hiện phép trừ theo (1.7). Xác định V bằng cách so dấu của hai số thực sự đi vào bộ cộng với dấu của kết quả. Câu c dùng Bảng 1.2.

**Đáp số.** a) (0x7F, 0, 0); (0x7F, 1, 1); (0x80, 0, 1); (0xE0, 0, 0); (0xD0, 0, 1) · b) 12 bit · c) `2'b01` · d) 145, lệch 4.

### 1.1.7.3 Bài tập nâng cao

**Bài 1. Tìm lỗi trong mạch đo nhiệt độ**

Một mạch đọc cảm biến nhiệt độ 8 bit có dấu, cộng với hệ số bù 16 bit có dấu bằng 500, rồi lưu kết quả vào thanh ghi 8 bit có dấu. Bảng ghi kết quả thử:

| Nhiệt độ thật | Tổng 16 bit trong mạch | Giá trị trong thanh ghi 8 bit |
|---|---|---|
| 20 | 520 | 8 |
| −10 | 746 | −22 |

- a) Tổng 16 bit nào sai? Sai lệch bao nhiêu và do lỗi gì?
- b) Giải thích vì sao thanh ghi 8 bit ghi 8 thay vì 520.
- c) Nhiệt độ nằm trong khoảng −40 đến 85. Thanh ghi kết quả cần ít nhất bao nhiêu bit có dấu?

**Bài 2. Độ rộng của bộ cộng dồn**

Một bộ lọc nhân mẫu 12 bit có dấu với hệ số 10 bit có dấu, rồi cộng dồn 32 tích vào một thanh ghi.

- a) Mỗi tích cần bao nhiêu bit? Thanh ghi cộng dồn cần bao nhiêu bit theo (1.9)?
- b) Tính giá trị lớn nhất mà tổng có thể đạt. Có thể bớt 1 bit so với câu a không?
- c) Người thiết kế chỉ dùng thanh ghi 24 bit, không có bão hòa. Trong trường hợp xấu nhất, tổng bị tràn ở tích thứ mấy và thanh ghi khi đó chứa giá trị nào?

**Gợi ý.** Bài 1: xem Bảng 1.17 và điều kiện thu hẹp ở mục 1.1.5.2. Bài 2: tích lớn nhất xảy ra khi cả hai số đều là số âm nhỏ nhất.

**Đáp số.** Bài 1: a) dòng −10; lệch 256; thiếu mở rộng dấu · b) mất các bit cao, 520 − 512 = 8 · c) 11 bit. Bài 2: a) 22 bit và 27 bit · b) 33 554 432 = 2^25; không · c) tích thứ 8; −8 388 608.

## Củng cố bài 1.1

**Kiến thức cốt lõi**

| Nội dung | Điều cần nhớ |
|---|---|
| Nhóm n bit | n dây, 2^n mẫu, đánh số từ n − 1 xuống 0 |
| Giá trị không dấu | Tổng trọng số các bit bằng 1; miền 0 đến 2^n − 1 |
| Giá trị bù 2 | MSB có trọng số âm; miền −2^(n−1) đến 2^(n−1) − 1 |
| Đổi dấu | Đảo bit rồi cộng 1 |
| Cờ báo sai | Không dấu xem C, có dấu xem V |
| Mở rộng | Không dấu thêm 0, có dấu lặp bit dấu |
| Độ rộng kết quả | Tổng hai số: n + 1; tổng M số: n + ⌈log₂ M⌉; tích: a + b |

*Bảng 1.20. Tóm tắt bài 1.1.*

**Câu hỏi**

1. Vì sao số bù 2 cho phép dùng chung một bộ cộng cho số có dấu và không dấu?
2. Đổi dấu 0x80 theo quy tắc đảo bit cộng 1 với 8 bit thì được gì? Giải thích.
3. Một mạch chỉ cho kết quả sai khi dữ liệu âm, và lệch đúng 256. Nêu nguyên nhân cần kiểm tra đầu tiên.

Trả lời đúng cả ba câu và làm đúng ít nhất 8 trong 10 câu của mục 1.1.7.1 và 1.1.7.2 thì chuyển sang bài 1.2.

## Tài liệu tham khảo

1. AMD, *Zynq-7000 SoC (Z-7007S, Z-7012S, Z-7014S, Z-7010, Z-7015, and Z-7020): DC and AC Switching Characteristics*, DS187 v1.21, 01/12/2020, Table 10 (dòng LVCMOS33). V_IL tối đa 0,8 V; V_IH từ 2,0 V đến 3,45 V; V_OL tối đa 0,4 V; V_OH tối thiểu V_CCO − 0,4 V, bằng 2,9 V khi V_CCO = 3,3 V.
2. Số liệu 28 flip-flop: báo cáo `projects/01_blink/build/utilization.rpt`, Vivado 2025.2.

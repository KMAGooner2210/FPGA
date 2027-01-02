# Bài 1.3 Logic tuần tự

[Chương 1](README.md) · [Bài trước: 1.2](bai_1_2_logic_to_hop.md) · [Lời giải](loi_giai/bai_1_3.md)

**Mục tiêu.** Sau bài này, người học có thể:

1. Phân biệt latch với flip-flop dựa trên dạng sóng.
2. Mô tả thanh ghi, bộ đếm và thanh ghi dịch bằng quy tắc trạng thái kế tiếp.
3. Vẽ dạng sóng từng chu kỳ của mạch có reset và clock enable.
4. Tính modulo và số bit của bộ đếm tạo xung tick từ clock 50 MHz.
5. Giải thích hoạt động của mạch nháy LED đã chạy trên board EBAZ4205.

**Thời lượng:** 3,5 giờ (ước lượng). **Kiến thức cần có:** bộ cộng, mux, bộ so sánh và xung nhiễu ở bài 1.2; cách tính số bit ở mục 1.1.2.4.

Mạch tổ hợp không có quá khứ. Bài này bổ sung phần tử ghi nhớ và một nhịp chung cho toàn mạch. Từ đó, hoạt động của mạch được mô tả theo từng chu kỳ clock, cách tư duy dùng trong toàn bộ giáo trình.

**Câu hỏi khởi động.** Đầu ra của một mạch tổ hợp có thể cho biết nút nhấn đã được nhấn mấy lần không? Vì sao?

## 1.3.1 Phần tử nhớ

Bộ đếm cần cộng 1 vào giá trị hiện tại. Nếu nối đầu ra bộ cộng thẳng về đầu vào, giá trị thay đổi liên tục và không dừng ở con số xác định nào. Mạch cần phần tử chỉ cập nhật ở những thời điểm quy định.

### 1.3.1.1 Tín hiệu clock

**a) Định nghĩa**

**Clock** là tín hiệu tuần hoàn giữa 0 và 1, dùng để đồng bộ toàn mạch.

![Hình 1.24. Clock 50 MHz: cạnh lên, cạnh xuống và chu kỳ.](hinh/clock.svg)

*Hình 1.24. Clock 50 MHz: cạnh lên, cạnh xuống và chu kỳ.*

- **Cạnh lên** là thời điểm clock chuyển từ 0 lên 1; **cạnh xuống** là thời điểm ngược lại.
- **Chu kỳ T** là thời gian giữa hai cạnh lên liên tiếp.

**b) Quan hệ giữa chu kỳ và tần số**

T = 1 / f. Cách tính nhanh: T (ns) = 1000 / f (MHz).

**c) Ví dụ**

Clock 50 MHz có T = 20 ns. Clock 100 MHz có T = 10 ns. Clock 200 MHz có T = 5 ns.

**Liên hệ FPGA.** Trên EBAZ4205, phần FPGA không có nguồn clock riêng. Bộ xử lý ARM tạo clock 50 MHz và đưa sang (chương 3 và 4). Nếu phần ARM chưa được khởi động, FPGA không có clock: mọi flip-flop đứng yên và LED không nháy, dù mạch đúng.

### 1.3.1.2 Latch D

**a) Chức năng**

**Latch D** là phần tử nhớ một bit, nhạy theo **mức** của clock.

- Khi clock bằng 1, đầu ra q theo sát đầu vào d. Trạng thái này gọi là trong suốt.
- Khi clock bằng 0, q giữ nguyên giá trị cuối cùng.

**b) Hạn chế**

Trong suốt thời gian clock bằng 1, mọi thay đổi của d đều lọt ra q. Nếu q được nối vòng về d qua logic, giá trị có thể thay đổi nhiều lần trong cùng một mức clock.

**c) Ví dụ**

Clock bằng 1 từ 0 ns đến 5 ns. Đầu vào d bằng 1 trong khoảng 1 – 2 ns và bằng 0 trong thời gian còn lại. Đầu ra latch cũng có xung từ 1 đến 2 ns, rồi giữ 0 khi clock về 0. Xung nhiễu ngắn đã lọt qua latch.

**Liên hệ FPGA.** Giáo trình không dùng latch. Latch thường xuất hiện ngoài ý muốn, khi mã nguồn thiếu quy định giá trị đầu ra cho một trường hợp nào đó (chương 5). Vivado đưa ra cảnh báo khi việc này xảy ra.

### 1.3.1.3 Flip-flop D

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

![Hình 1.25. Hai flip-flop nối tiếp dùng chung clock.](hinh/hai_ff.svg)

*Hình 1.25. Hai flip-flop nối tiếp dùng chung clock.*

Tại cạnh kết thúc chu kỳ 0, FF1 nhận d = 1. Cùng lúc đó, FF2 nhận giá trị **cũ** của q1 là 0. Số 1 vì vậy đi qua mỗi flip-flop mất một chu kỳ.

> **Lưu ý.** Mọi flip-flop cùng cập nhật tại cạnh lên và đều dùng giá trị ngay trước cạnh. Đây là quy tắc quan trọng nhất khi điền dạng sóng.

**d) Flip-flop và xung nhiễu**

Bài 1.2 cho thấy đầu ra của mạch tổ hợp có thể sai trong chốc lát trước khi ổn định. Nếu đầu ra đó đi vào d của flip-flop, xung nhiễu xuất hiện giữa hai cạnh không gây hại, vì flip-flop chỉ lấy d tại cạnh lên.

Điều kiện là d đã ổn định trước khi cạnh lên đến. Bài 1.4 tính xem chu kỳ clock phải dài bao nhiêu để bảo đảm điều này.

### 1.3.1.4 Phân biệt latch và flip-flop

**a) So sánh trên dạng sóng**

![Hình 1.26. Cùng đầu vào, latch và flip-flop cho đầu ra khác nhau.](hinh/latch_ff.svg)

*Hình 1.26. Cùng đầu vào, latch và flip-flop cho đầu ra khác nhau.*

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

*Bảng 1.31. Phân biệt latch và flip-flop.*

**Luyện nhanh.**

- a) Khi clock bằng 0 và d thay đổi, q của flip-flop cạnh lên có đổi không?
- b) Dữ liệu đi qua ba flip-flop nối tiếp mất mấy chu kỳ?
- c) Clock 125 MHz có chu kỳ bao nhiêu?

## 1.3.2 Thanh ghi, bộ đếm và thanh ghi dịch

Một flip-flop chỉ nhớ một bit và chỉ sao chép đầu vào. Thay đổi phần logic đặt trước flip-flop sẽ tạo ra các mạch tuần tự có chức năng khác nhau.

### 1.3.2.1 Cấu trúc chung của mạch tuần tự

**a) Sơ đồ**

![Hình 1.27. Cấu trúc chung của mạch tuần tự đồng bộ.](hinh/cau_truc_tuan_tu.svg)

*Hình 1.27. Cấu trúc chung của mạch tuần tự đồng bộ.*

**b) Hoạt động trong một chu kỳ**

1. Tại cạnh lên, mọi flip-flop cập nhật q.
2. Trong thời gian còn lại của chu kỳ, logic tổ hợp tính q⁺ từ q mới và đầu vào.
3. Đến cạnh lên kế tiếp, q⁺ được lưu vào flip-flop.

**c) Cách mô tả**

Một mạch tuần tự được mô tả hoàn toàn bằng quy tắc tính q⁺ theo q và đầu vào, cùng với giá trị ban đầu.

**d) Ví dụ**

Mạch có quy tắc q⁺ = q + d, ban đầu q = 0. Với d = 3, 5, 2 trong các chu kỳ 0, 1, 2, giá trị q lần lượt là 0, 3, 8 và bằng 10 ở chu kỳ 3. Đây là mạch cộng dồn.

### 1.3.2.2 Thanh ghi

**a) Chức năng**

**Thanh ghi** (register) gồm n flip-flop dùng chung clock, lưu một số n bit. Quy tắc là q⁺ = d.

**b) Ứng dụng**

- Giữ dữ liệu ổn định để mạch phía sau sử dụng.
- Làm trễ dữ liệu một chu kỳ.
- Chia một đường logic dài thành các đoạn ngắn (mục 1.4.3).

**c) Ví dụ**

Thanh ghi 8 bit nhận d = 0x3C trong chu kỳ 5. Đầu ra q bằng 0x3C từ chu kỳ 6. Trong chu kỳ 5, q vẫn là giá trị cũ.

### 1.3.2.3 Bộ đếm

**a) Bộ đếm n bit**

**Bộ đếm** (counter) có quy tắc q⁺ = q + 1. Sau giá trị 2^n − 1, bộ đếm quay về 0, vì bộ cộng chỉ giữ n bit.

**b) Bộ đếm modulo N**

Bộ đếm modulo N đếm từ 0 đến N − 1 rồi quay về 0:

q⁺ = 0 nếu q = N − 1; ngược lại q⁺ = q + 1  (1.16)

![Hình 1.28. Cấu tạo bộ đếm modulo N.](hinh/dem_mod_n.svg)

*Hình 1.28. Cấu tạo bộ đếm modulo N.*

Mạch dùng lại các khối của bài 1.2: bộ cộng tính q + 1, bộ so sánh kiểm tra q = N − 1, mux chọn giữa 0 và q + 1.

**c) Tần số lặp**

Nếu bộ đếm tăng ở mọi chu kỳ, mỗi giá trị xuất hiện lại với tần số:

f = f_clk / N  (1.17)

**d) Ví dụ**

![Hình 1.29. Bộ đếm modulo 6. Giá trị q của mỗi chu kỳ bằng q⁺ của chu kỳ liền trước.](hinh/dem_mod_6.svg)

*Hình 1.29. Bộ đếm modulo 6. Giá trị q của mỗi chu kỳ bằng q⁺ của chu kỳ liền trước.*

Bộ đếm modulo 6 cần ⌈log₂ 6⌉ = 3 flip-flop. Tín hiệu "q = 5" chỉ bằng 1 trong một chu kỳ của mỗi vòng. Tín hiệu này chọn giá trị 0 cho q⁺.

> **Lưu ý.** Lỗi thường gặp là so sánh với N thay vì N − 1, làm vòng đếm dài thêm một chu kỳ. Dấu hiệu là tần số đo được thấp hơn yêu cầu một chút.

### 1.3.2.4 Thanh ghi dịch

**a) Chức năng**

**Thanh ghi dịch** (shift register) có mỗi bit nhận giá trị của bit bên cạnh sau mỗi cạnh lên.

![Hình 1.30. Thanh ghi dịch trái 4 bit.](hinh/thanh_ghi_dich.svg)

*Hình 1.30. Thanh ghi dịch trái 4 bit.*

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

*Bảng 1.32. Nhận dữ liệu nối tiếp, bit đến trước nằm ở MSB.*

**d) Lựa chọn chiều dịch**

- Giao thức gửi MSB trước: dùng dịch trái như trên.
- Giao thức gửi LSB trước, chẳng hạn UART (chương 10): dùng dịch phải, bit mới vào q(3). Với số 1011 gửi LSB trước, chuỗi nhận được là 1, 1, 0, 1 và thanh ghi lần lượt chứa 1000, 1100, 0110, 1011.

**Luyện nhanh.**

- a) Bộ đếm modulo 100 cần bao nhiêu flip-flop?
- b) Clock 50 MHz, bộ đếm modulo 1000. Bộ đếm về 0 bao nhiêu lần mỗi giây?
- c) Thanh ghi dịch trái 4 bit chứa 0110, nhận bit 1. Giá trị mới là gì?

## 1.3.3 Reset và clock enable

Khi vừa cấp nguồn, mạch cần trở về một trạng thái ban đầu đã biết. Ngoài ra, nhiều phần của mạch cần chạy chậm hơn clock chính. Hai tín hiệu điều khiển trong mục này giải quyết hai yêu cầu đó.

### 1.3.3.1 Tín hiệu reset

**a) Chức năng**

**Reset** đưa flip-flop về giá trị ban đầu, thường là 0.

**b) Reset đồng bộ và bất đồng bộ**

| Loại | Thời điểm tác động |
|---|---|
| Đồng bộ | Tại cạnh lên của clock, nếu reset đang bằng 1 |
| Bất đồng bộ | Ngay khi reset có hiệu lực, không chờ clock |

*Bảng 1.33. Hai loại reset.*

Giáo trình dùng reset đồng bộ, tích cực mức cao, đặt tên là `rst`. Chương 6 so sánh hai loại.

**c) Ví dụ**

Bộ đếm đang có q = 7. Trong chu kỳ 10, rst = 1. Với reset đồng bộ, q vẫn bằng 7 trong chu kỳ 10 và bằng 0 từ chu kỳ 11.

### 1.3.3.2 Tín hiệu clock enable

**a) Chức năng**

**Clock enable** (CE) cho biết flip-flop có được cập nhật ở cạnh clock này hay không. Khi ce = 0, q giữ nguyên.

**b) Mạch tương đương**

![Hình 1.31. Mạch tương đương của flip-flop có clock enable và reset đồng bộ.](hinh/ff_ce_rst.svg)

*Hình 1.31. Mạch tương đương của flip-flop có clock enable và reset đồng bộ.*

Clock enable không chặn clock. Flip-flop vẫn nhận mọi cạnh lên; khi ce = 0, mux đưa chính q trở lại đầu vào.

**c) Ví dụ**

Thanh ghi đang chứa q = 4. Trong ba chu kỳ liên tiếp, d = 7, 8, 9 và ce = 0, 1, 0. Giá trị q ở ba chu kỳ kế tiếp là 4, 8, 8. Chỉ giá trị d = 8 được lưu.

**Liên hệ FPGA.** Flip-flop trong FPGA có sẵn chân clock enable và chân reset, nên hai chức năng này thường không tốn thêm logic [1].

### 1.3.3.3 Thứ tự ưu tiên

**a) Quy tắc**

q⁺ = 0 nếu rst = 1; ngược lại q⁺ = d nếu ce = 1; ngược lại q⁺ = q  (1.18)

Reset có ưu tiên cao hơn clock enable.

**b) Ví dụ**

Bộ đếm có rst và ce, giá trị trước chu kỳ 0 chưa biết:

![Hình 1.32. Bộ đếm có reset và clock enable.](hinh/song_rst_ce.svg)

*Hình 1.32. Bộ đếm có reset và clock enable.*

- Chu kỳ 0: rst = 1 nên q bằng 0 từ chu kỳ 1, dù ce = 0.
- Chu kỳ 2 và 5: ce = 0 nên q giữ nguyên ở chu kỳ sau.
- Chu kỳ 6: rst và ce cùng bằng 1; reset được ưu tiên nên q về 0 ở chu kỳ 7.

### 1.3.3.4 Xung tick

**a) Định nghĩa**

**Xung tick** là xung rộng đúng một chu kỳ clock, lặp lại đều đặn. Tick được nối vào clock enable của phần mạch cần chạy chậm.

**b) Cách tạo**

Dùng bộ đếm modulo N = f_clk / f_tick và phát xung khi q = N − 1.

![Hình 1.33. Xung tick thay cho clock chậm.](hinh/tick.svg)

*Hình 1.33. Xung tick thay cho clock chậm.*

Trong Hình 1.33, bộ đếm c đếm modulo 4 và p dùng tick làm clock enable. Bộ đếm p thay đổi chậm hơn c bốn lần nhưng vẫn dùng cùng clock.

**c) Lý do không tự tạo clock chậm**

Nếu dùng đầu ra bộ đếm làm clock mới, clock đó đi qua logic và dây dẫn thường. Các phần của mạch nhận clock ở những thời điểm khác nhau và khó kiểm soát. Dùng tick thì toàn mạch vẫn chung một clock.

**d) Ví dụ**

Tạo tick 1 kHz từ clock 50 MHz: N = 50 000 000 / 1000 = 50 000. Vì 2^15 = 32 768 < N ≤ 2^16 = 65 536, bộ đếm cần 16 bit.

### 1.3.3.5 Phân tích mạch nháy LED

**a) Yêu cầu và sơ đồ**

Bài nháy LED trên EBAZ4205 cần đổi trạng thái hai LED sau mỗi 0,5 giây. Mạch chỉ gồm các khối đã học.

![Hình 1.34. Sơ đồ mạch nháy LED.](hinh/nhay_led.svg)

*Hình 1.34. Sơ đồ mạch nháy LED. Hai khối màu vàng dùng chung clock 50 MHz.*

**b) Hoạt động**

1. Bộ đếm modulo N = 25 000 000 phát một xung tick rộng 20 ns sau mỗi 0,5 giây.
2. Flip-flop `led_on` có d nối với NOT(led_on) và ce nối với tick. Mỗi xung tick làm `led_on` đảo giá trị một lần.
3. `led_green_n` và `led_red_n` được tạo từ `led_on` như ở mục 1.2.1.5, nên hai LED sáng luân phiên.

LED xanh sáng 0,5 giây, tắt 0,5 giây. Một vòng dài 1 giây, tức tần số nháy là 1 Hz. Tần số nháy bằng **một nửa** tần số tick, vì mỗi vòng cần hai lần đảo.

**c) Tài nguyên**

Bộ đếm cần 25 flip-flop, `led_on` cần 1. Hai flip-flop nữa dùng để đồng bộ tín hiệu reset (chương 6). Tổng cộng 28, đúng với báo cáo của Vivado cho project `projects/01_blink`.

**d) Ví dụ**

Muốn LED nháy 2 Hz, mỗi vòng dài 0,5 giây và gồm hai lần đảo. Tick phải đến sau mỗi 0,25 giây: N = 50 000 000 · 0,25 = 12 500 000. Vì 2^23 = 8 388 608 < N ≤ 2^24 = 16 777 216, bộ đếm cần 24 bit.

> **Lưu ý.** Nếu dùng N = f_clk / f_nháy, LED sẽ nháy chậm hơn yêu cầu đúng hai lần. Lỗi này do quên rằng một vòng gồm hai lần đảo.

**Luyện nhanh.**

- a) Cho rst = 0, ce = 0, d = 1, q = 0. Tính q⁺.
- b) Tính N và số bit của bộ đếm tạo tick 10 Hz từ clock 50 MHz.
- c) Với clock 50 MHz, xung tick rộng bao nhiêu ns?

## 1.3.4 Bài tập

### 1.3.4.1 Bài tập cơ bản

**Đề bài**

- a) Thanh ghi 4 bit có reset đồng bộ `rst` và clock enable `ce`. Điền hàng q.

| Chu kỳ | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| rst | 1 | 0 | 0 | 0 | 0 | 0 |
| ce | 1 | 1 | 0 | 1 | 0 | 1 |
| d | 5 | 6 | 7 | 8 | 9 | A |
| q | 3 | | | | | |

- b) Bộ đếm modulo 12 chạy với clock 50 MHz. Bộ đếm cần bao nhiêu flip-flop và lặp lại với tần số bao nhiêu?
- c) Thanh ghi dịch trái 4 bit chứa 0000, lần lượt nhận các bit 1, 1, 0, 0. Ghi giá trị sau mỗi cạnh lên.
- d) Tính N và số bit của bộ đếm tạo tick 200 Hz từ clock 50 MHz.
- e) Thanh ghi 4 bit có quy tắc q⁺ = q + d, ban đầu q = 0, d luôn bằng 7. Giá trị q sau ba cạnh lên là bao nhiêu?

**Gợi ý.** Câu a: áp dụng (1.18) cho từng cột; giá trị q của một cột do cột liền trước quyết định. Câu e: bộ cộng chỉ giữ 4 bit.

**Đáp số.** a) 3, 0, 6, 6, 8, 8 · b) 4 flip-flop, khoảng 4,17 MHz · c) 0001, 0011, 0110, 1100 · d) 250 000, 18 bit · e) 5.

### 1.3.4.2 Bài tập vận dụng

**Bài 1. Bộ đếm modulo 10**

Bộ đếm modulo 10 có reset đồng bộ `rst` và clock enable `ce`. Đầu ra `tc` (terminal count) bằng 1 khi q = 9 và ce = 1.

- a) Bộ đếm cần bao nhiêu flip-flop? Viết quy tắc q⁺ đầy đủ, có rst và ce.
- b) Điền các hàng q và tc, rồi vẽ dạng sóng.

| Chu kỳ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| rst | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| ce | 1 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| q | 7 | | | | | | | | |
| tc | | | | | | | | | |

**Bài 2. Đổi tốc độ nháy LED**

Sửa mạch ở mục 1.3.3.5 để LED nháy 4 Hz, tức 4 vòng sáng – tắt mỗi giây.

- a) Tính N của bộ đếm.
- b) Bộ đếm cần bao nhiêu bit? Cả bộ đếm và `led_on` dùng bao nhiêu flip-flop?

**Bài 3. Phát hiện cạnh lên**

Cần một mạch phát xung y rộng đúng một chu kỳ mỗi khi tín hiệu i chuyển từ 0 lên 1. Tín hiệu i đã đồng bộ với clock.

- a) Mạch cần nhớ thông tin gì về quá khứ? Vẽ mạch gồm một flip-flop và một cổng AND có một đầu vào đảo.
- b) Điền bảng sau, với i_q là đầu ra của flip-flop.

| Chu kỳ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| i | 0 | 1 | 1 | 1 | 0 | 0 | 1 | 0 |
| i_q | 0 | | | | | | | |
| y | | | | | | | | |

**Gợi ý.** Bài 1: xem mục 1.3.2.3 và 1.3.3.3. Bài 2: một vòng gồm hai lần đảo. Bài 3: i vừa lên 1 khi hiện tại bằng 1 và chu kỳ trước bằng 0.

**Đáp số.** Bài 1: a) 4 flip-flop · b) q: 7, 8, 9, 9, 0, 1, 2, 2, 0; tc bằng 1 duy nhất ở chu kỳ 3. Bài 2: a) 6 250 000 · b) 23 bit, 24 flip-flop. Bài 3: b) y bằng 1 ở chu kỳ 1 và 6.

### 1.3.4.3 Bài tập nâng cao

**Bài 1. Ghép bộ đếm**

Dùng bộ đếm modulo 10 của mục 1.3.4.2.

- a) Ghép hai bộ đếm thành bộ đếm từ 00 đến 99, dùng chung một clock. Nối `ce` của bộ đếm hàng chục với tín hiệu nào? Vì sao không nối `tc` vào chân clock của bộ đếm hàng chục?
- b) Do nhiễu, q nhận giá trị 12. Sau bao nhiêu xung cho phép thì bộ đếm trở lại miền 0 đến 9?

**Bài 2. LED không nháy**

Một người chia thời gian thành hai tầng, với clock 50 MHz:

- bộ đếm c1 modulo 50 000, phát `tick` mỗi 1 ms;
- bộ đếm c2 modulo 500, có ce = `tick`;
- flip-flop `led_on` đảo giá trị khi c2 = 499, và ce **chỉ nối với điều kiện này**.

Người đó mong LED đảo sau mỗi 0,5 giây. Trên board, LED dường như không nháy.

- a) Điều kiện c2 = 499 kéo dài bao nhiêu chu kỳ clock?
- b) Trong khoảng đó, `led_on` đảo bao nhiêu lần? Kết thúc khoảng, giá trị của nó có khác lúc đầu không?
- c) Sửa mạch bằng cách thay đổi ce của `led_on`.

**Gợi ý.** Bài 1b: bộ đếm rộng 4 bit quay vòng sau giá trị 15. Bài 2: c2 chỉ đổi giá trị khi có tick, còn `led_on` nhận mọi cạnh clock.

**Đáp số.** Bài 1: a) `tc` của hàng đơn vị · b) 4 xung cho phép. Bài 2: a) 50 000 chu kỳ, tức 1 ms · b) 50 000 lần, không khác · c) ce = (c2 = 499) AND tick.

## Củng cố bài 1.3

**Kiến thức cốt lõi**

| Nội dung | Điều cần nhớ |
|---|---|
| Flip-flop D | q⁺ = d; chỉ cập nhật tại cạnh lên, dùng giá trị ngay trước cạnh |
| Latch | Trong suốt khi clock bằng 1; không dùng trong giáo trình |
| Mạch tuần tự | Logic tổ hợp tính q⁺, flip-flop lưu lại |
| Bộ đếm modulo N | So sánh với N − 1; cần ⌈log₂ N⌉ flip-flop; lặp với tần số f_clk / N |
| Thanh ghi dịch | Mỗi cạnh lên, mọi bit chuyển sang vị trí bên cạnh |
| Ưu tiên | rst trước, ce sau |
| Chạy chậm | Dùng tick làm clock enable, không tạo clock mới |

*Bảng 1.34. Tóm tắt bài 1.3.*

**Câu hỏi**

1. Vì sao nên dùng clock enable thay cho clock tự chia bằng bộ đếm?
2. Một mạch đếm đúng nhưng chậm hơn yêu cầu một chút: bộ đếm modulo 100 lặp lại sau 101 chu kỳ. Lỗi có thể nằm ở đâu?
3. Flip-flop có rst = 1, ce = 1, d = 1. Giá trị q⁺ là bao nhiêu?

Trả lời đúng cả ba câu, làm đúng ít nhất 4 trong 5 câu của mục 1.3.4.1 và tự điền đúng bảng của Bài 1 mục 1.3.4.2 thì chuyển sang bài 1.4.

## Tài liệu tham khảo

1. AMD, *7 Series FPGAs Configurable Logic Block User Guide*, UG474. Flip-flop, chân clock enable và chân reset.
2. Số flip-flop của mạch nháy LED: báo cáo tài nguyên của Vivado 2025.2 cho `projects/01_blink`, đã nạp và chạy trên board.

# Lời giải bài 1.3 Logic tuần tự

[Về bài 1.3](../bai_1_3_logic_tuan_tu.md)

Chỉ xem sau khi đã tự làm và đối chiếu với mục **Đáp số**.

## Câu hỏi khởi động

Không. Đầu ra mạch tổ hợp chỉ phụ thuộc đầu vào hiện tại, còn số lần nhấn là thông tin về quá khứ.

## Luyện nhanh

**1.3.1**

- a) Không. Flip-flop chỉ cập nhật tại cạnh lên.
- b) 3 chu kỳ, mỗi flip-flop một chu kỳ.
- c) 1000 / 125 = 8 ns.

**1.3.2**

- a) 2^6 = 64 < 100 ≤ 128 = 2^7: 7 flip-flop.
- b) 50 000 000 / 1000 = 50 000 lần.
- c) Bỏ bit 0 ở MSB, thêm 1 vào LSB: 1101.

**1.3.3**

- a) ce = 0 nên q giữ nguyên: q⁺ = 0.
- b) N = 50 000 000 / 10 = 5 000 000. Vì 2^22 = 4 194 304 < N ≤ 2^23 = 8 388 608, cần 23 bit.
- c) Một chu kỳ: 20 ns.

## Bài tập 1.3.4

### 1.3.4.1 Bài tập cơ bản

**a)**

- Chu kỳ 0: rst = 1 nên q = 0 ở chu kỳ 1, dù ce = 1.
- Chu kỳ 1: ce = 1, d = 6 nên q = 6 ở chu kỳ 2.
- Chu kỳ 2: ce = 0 nên q vẫn bằng 6 ở chu kỳ 3.
- Chu kỳ 3: ce = 1, d = 8 nên q = 8 ở chu kỳ 4.
- Chu kỳ 4: ce = 0 nên q vẫn bằng 8 ở chu kỳ 5.

**b)** ⌈log₂ 12⌉ = 4 flip-flop. Tần số lặp: 50 / 12 ≈ 4,17 MHz.

**c)** 0001, 0011, 0110, 1100.

**d)** N = 50 000 000 / 200 = 250 000. Vì 2^17 = 131 072 < N ≤ 2^18 = 262 144, cần 18 bit.

**e)** q lần lượt là 7, 14, rồi 14 + 7 = 21. Giữ 4 bit: 21 − 16 = 5.

**Sai lầm thường gặp.** Ghi giá trị mới của q ngay trong chu kỳ có d đó. Giá trị mới chỉ xuất hiện sau cạnh lên, tức ở chu kỳ sau.

### 1.3.4.2 Bài tập vận dụng

**Bài 1**

Áp dụng quy tắc ưu tiên (1.18): xét rst trước, rồi ce, cuối cùng mới đến quy tắc đếm (1.16).

**a)** ⌈log₂ 10⌉ = 4 flip-flop. Quy tắc:

1. nếu rst = 1: q⁺ = 0;
2. ngược lại, nếu ce = 0: q⁺ = q;
3. ngược lại, nếu q = 9: q⁺ = 0;
4. các trường hợp còn lại: q⁺ = q + 1.

**b)**

| Chu kỳ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| rst | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| ce | 1 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| q | 7 | 8 | 9 | 9 | 0 | 1 | 2 | 2 | 0 |
| tc | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |

Ở chu kỳ 2, q = 9 nhưng ce = 0 nên tc = 0 và q giữ nguyên.

**Bài 2**

**a)** Mỗi vòng dài 1/4 giây và gồm hai lần đảo, nên tick đến sau mỗi 1/8 giây. N = 50 000 000 / 8 = 6 250 000.

**b)** 2^22 = 4 194 304 < N ≤ 2^23 = 8 388 608: 23 bit. Thêm 1 flip-flop cho `led_on` là 24.

**Kiểm tra lại.** 6 250 000 · 20 ns = 0,125 giây; hai lần đảo là 0,25 giây, tức 4 Hz.

**Bài 3**

**a)** Mạch cần nhớ giá trị của i ở chu kỳ trước. Flip-flop nhận d = i và cho ra i_q. Cạnh lên xảy ra khi i = 1 và i_q = 0: y = i·NOT(i_q).

![Mạch phát hiện cạnh lên](../hinh/loi_giai_1_3_4.svg)

**b)**

| Chu kỳ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| i | 0 | 1 | 1 | 1 | 0 | 0 | 1 | 0 |
| i_q | 0 | 0 | 1 | 1 | 1 | 0 | 0 | 1 |
| y | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 |

Tín hiệu i giữ mức 1 trong ba chu kỳ nhưng y chỉ bằng 1 ở chu kỳ đầu.

### 1.3.4.3 Bài tập nâng cao

**Bài 1**

**a)** Nối `tc` của hàng đơn vị vào `ce` của hàng chục. Hàng chục chỉ tăng ở đúng cạnh clock mà hàng đơn vị chuyển từ 9 về 0. Không nối `tc` vào chân clock vì ba lý do:

- `tc` là đầu ra logic tổ hợp nên có thể có xung nhiễu ngắn, gây đếm sai;
- clock đi qua logic đến muộn hơn, hai bộ đếm không còn cập nhật đồng thời;
- công cụ khó phân tích thời gian giữa hai phần mạch.

**b)** Quy tắc 4 ở bài trên áp dụng cho 12, 13, 14 và 15. Dãy giá trị là 12 → 13 → 14 → 15 → 0, trong đó 15 + 1 = 16 quay về 0 do chỉ có 4 bit. Cần 4 xung cho phép.

**Sai lầm thường gặp.** Định nghĩa tc chỉ theo q = 9, không xét ce. Khi đó, nếu ce = 0 trong lúc q = 9, hàng chục sẽ tăng nhiều lần. Bài 2 là một trường hợp của chính lỗi này.

**Bài 2**

**a)** c2 chỉ đổi giá trị khi có tick, tức sau mỗi 50 000 chu kỳ. Vì vậy c2 = 499 kéo dài 50 000 chu kỳ, bằng 1 ms.

**b)** Trong khoảng đó, ce của `led_on` luôn bằng 1, nên `led_on` đảo ở mọi cạnh lên: 50 000 lần. Số lần đảo là số chẵn nên giá trị cuối bằng giá trị đầu. Cứ mỗi 0,5 giây, LED chớp ở tần số 25 MHz trong 1 ms rồi trở lại như cũ, mắt không nhận ra.

**c)** ce = (c2 = 499) AND tick. Điều kiện này chỉ đúng trong một chu kỳ clock của mỗi 0,5 giây, nên `led_on` đảo đúng một lần.

**Sai lầm thường gặp.** Cho rằng "c2 bằng 499" là một sự kiện. Đó là một trạng thái kéo dài; sự kiện phải là xung rộng một chu kỳ.

## Củng cố bài 1.3

1. Mọi flip-flop vẫn dùng chung một clock, nên chúng cập nhật đồng thời và công cụ phân tích được thời gian. Clock tạo bằng logic đi qua dây dẫn thường, đến các phần của mạch ở những thời điểm khác nhau và có thể có xung nhiễu.
2. So sánh q với N thay vì N − 1. Bộ đếm đi từ 0 đến 100 nên một vòng có 101 giá trị.
3. q⁺ = 0, vì reset ưu tiên hơn clock enable.

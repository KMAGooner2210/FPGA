# Chương 2. Bên trong FPGA Artix-7

## Giới thiệu

Chương 1 thiết kế mạch bằng cổng logic, flip-flop, bộ cộng và bộ đếm trên giấy. Chương này trả lời câu hỏi kế tiếp: những mạch đó được đặt vào đâu trong một con chip thật. Đối tượng cụ thể là XC7A100T, FPGA trên board Arty A7-100T.

- **Bài 2.1** trình bày ý tưởng chung của FPGA và quy trình thiết kế.
- **Bài 2.2** đi vào khối logic: LUT, flip-flop và chuỗi nhớ.
- **Bài 2.3** đi vào các khối chuyên dụng: bộ nhớ, bộ nhân, clock và chân I/O.
- **Bài 2.4** tổng hợp tài nguyên của cả chip và hướng dẫn tra tài liệu.

Biết cấu trúc bên trong giúp người học dự đoán chi phí của một mạch trước khi viết mã, chọn đúng loại bộ nhớ và nhận ra báo cáo tài nguyên bất thường.

- **Thời lượng:** 13 giờ.
- **Kiến thức cần có:** chương 1.
- **Sản phẩm:** bảng dự đoán tài nguyên cho năm mạch mẫu, có đối chiếu với kết quả tổng hợp.

## Mục tiêu

Sau chương này, người học có thể:

1. **Giải thích** vì sao cùng một con chip thực hiện được nhiều mạch khác nhau.
2. **Lựa chọn và biện luận** nền tảng phù hợp (vi điều khiển, CPU, GPU, FPGA, ASIC) cho một bài toán.
3. **Ước lượng** số LUT, flip-flop và CARRY4 của mạch logic nhỏ.
4. **Tính** số Block RAM và DSP cần cho một yêu cầu, chọn được loại bộ nhớ phù hợp.
5. **Tính** hệ số MMCM và kiểm tra chuẩn điện áp trong một bank I/O.
6. **Đọc** mã chip và **tra cứu** đúng tài liệu cho một câu hỏi cụ thể.

## Hướng dẫn dạy và học

| Nội dung | Giờ | Người học chuẩn bị | Hoạt động trọng tâm |
|---|---|---|---|
| Bài 2.1 | 2,5 | Ôn mux và bảng sự thật | Thảo luận chọn nền tảng |
| Bài 2.2 | 4 | Ôn bộ cộng, thanh ghi dịch | Đếm LUT, đối chiếu kết quả tổng hợp |
| Bài 2.3 | 4 | Làm bài tập 2.2.4 | Tính BRAM, DSP, hệ số MMCM |
| Bài 2.4 | 2 | Làm bài tập 2.3.5 | Lập bảng dự đoán tài nguyên |
| Đánh giá | 0,5 | Đọc phần Tổng kết | Trả lời câu hỏi cuối chương |

Trong chương này, **Kb** là 1024 bit và **KB** là 1024 byte.

---

## Bài 2.1 FPGA là gì

**Mục tiêu bài học**
- Mô tả ba thành phần cơ bản của FPGA và vai trò của bộ nhớ cấu hình.
- So sánh FPGA với vi điều khiển, CPU, GPU và ASIC theo tiêu chí định lượng.
- Trình bày các bước từ mã nguồn đến bitstream.

**Câu hỏi khởi động.** Mux 4:1 có bốn đầu vào dữ liệu được nối cố định vào các hằng số 0, 1, 1, 0. Đầu ra của mux là hàm gì của hai bit chọn?

### 2.1.1 Nguyên lý logic lập trình được

Một mạch giao tiếp được chế tạo thành chip riêng. Sau khi sản xuất, giao thức thay đổi một chi tiết nhỏ và phải làm lại chip. Mục này trình bày loại chip mà mạch bên trong thay đổi được sau khi chế tạo.

#### 2.1.1.1 Khái niệm FPGA

**a) Định nghĩa**

**FPGA** (field-programmable gate array) là vi mạch gồm nhiều khối chức năng và dây nối có sẵn, trong đó chức năng của khối và cách nối dây được quyết định sau khi chế tạo.

**b) Các thành phần**

![Hình 2.1. Cấu trúc tổng thể của FPGA. Tỷ lệ và số lượng khối chỉ mang tính minh họa.](hinh/kien_truc_fpga.svg)

*Hình 2.1. Cấu trúc tổng thể của FPGA. Tỷ lệ và số lượng khối chỉ mang tính minh họa.*

- **CLB** (configurable logic block) chứa logic và flip-flop.
- **Block RAM** lưu dữ liệu, **DSP** thực hiện phép nhân.
- **Mạng định tuyến** (routing) nối các khối với nhau.
- **Khối I/O** nối mạch bên trong với chân chip.

**c) Phân biệt với chip thông thường**

Trong chip thông thường, chức năng nằm ở dây nối cố định. Trong FPGA, chức năng nằm ở dữ liệu cấu hình. Đổi dữ liệu là đổi mạch.

**d) Ví dụ**

Cùng một board Arty, buổi sáng nạp mạch nháy LED, buổi chiều nạp một hệ thống có bộ xử lý. Con chip không thay đổi về mặt vật lý; chỉ dữ liệu cấu hình khác nhau.

#### 2.1.1.2 Bộ nhớ cấu hình

**a) Nguyên lý**

Câu hỏi khởi động gợi ý cách làm. Mux 4:1 với bốn hằng số 0, 1, 1, 0 cho đầu ra bằng XOR của hai bit chọn. Đổi bốn hằng số thành 0, 0, 0, 1 thì cùng phần cứng đó trở thành cổng AND.

FPGA lưu các hằng số này trong ô nhớ. Tập hợp mọi ô nhớ như vậy gọi là **bộ nhớ cấu hình**.

**b) Ví dụ**

Nội dung bốn ô nhớ, theo thứ tự ab = 00, 01, 10, 11, cho ba hàm:

| Hàm | 00 | 01 | 10 | 11 |
|---|---|---|---|---|
| a AND b | 0 | 0 | 0 | 1 |
| a XOR b | 0 | 1 | 1 | 0 |
| NOT a | 1 | 1 | 0 | 0 |

*Bảng 2.1. Ba hàm khác nhau trên cùng một phần cứng.*

Cả ba hàm dùng chung một phần cứng và có cùng độ trễ. Chỉ bốn bit cấu hình là khác nhau.

#### 2.1.1.3 Mạng định tuyến

**a) Cấu tạo**

Mạng định tuyến gồm các đoạn dây có sẵn và các công tắc điện tử. Mỗi công tắc do một hoặc nhiều bit cấu hình điều khiển.

![Hình 2.2. Công tắc định tuyến do bit cấu hình điều khiển (đơn giản hóa).](hinh/dinh_tuyen.svg)

*Hình 2.2. Công tắc định tuyến do bit cấu hình điều khiển (đơn giản hóa).*

**b) Ảnh hưởng đến thời gian**

Tín hiệu đi càng xa thì càng qua nhiều đoạn dây và công tắc. Trễ dây dẫn vì vậy phụ thuộc vị trí của các khối trên chip. Đây là thành phần t_dây trong công thức (1.19) của chương 1.

**c) Ví dụ**

Trong Hình 2.2, đầu vào A nhận tín hiệu từ dây 1, B từ dây 3 và C từ dây 2. Đổi ba bit cấu hình là đổi được cách nối, không cần sửa phần cứng.

#### 2.1.1.4 Nạp cấu hình trên Arty

**a) Bitstream**

File chứa nội dung bộ nhớ cấu hình gọi là **bitstream**. Với họ 7-series, bộ nhớ cấu hình thuộc loại SRAM nên nội dung mất khi tắt nguồn. FPGA phải được nạp lại ở mỗi lần cấp nguồn.

**b) Hai cách nạp**

![Hình 2.3. Hai cách nạp cấu hình trên Arty.](hinh/nap_cau_hinh.svg)

*Hình 2.3. Hai cách nạp cấu hình trên Arty.*

| Cách nạp | Hiệu lực | Khi tắt nguồn | Trường hợp dùng |
|---|---|---|---|
| JTAG qua cáp USB | Ngay lập tức | Mất | Thử nghiệm hằng ngày |
| Ghi vào flash | Từ lần khởi động sau | Còn, FPGA tự nạp lại | Chạy độc lập với máy tính |

*Bảng 2.2. Hai cách nạp cấu hình.*

**c) Ví dụ**

Khi đang phát triển mạch đếm, người học nạp qua JTAG nhiều lần mỗi ngày. Khi mạch đã hoàn chỉnh và cần chạy trên một thiết bị không nối máy tính, bitstream được ghi vào flash.

> **Lưu ý.** Hiện tượng "mạch biến mất sau khi tắt nguồn" thường là do mới nạp qua JTAG, không phải do lỗi thiết kế.

**Luyện nhanh.**

- a) Bộ nhớ cấu hình của 7-series mất nội dung khi nào?
- b) Bảng tra hai đầu vào cần bao nhiêu bit cấu hình?
- c) Viết nội dung bảng tra, theo thứ tự ab = 00, 01, 10, 11, cho hàm OR.

### 2.1.2 Các nền tảng tính toán

Một hệ thống cần lọc tín hiệu 10 triệu mẫu mỗi giây bằng bộ lọc 256 hệ số. Nhiều loại chip làm được việc này, với chi phí và công sức rất khác nhau. Mục này trình bày các tiêu chí để lựa chọn.

#### 2.1.2.1 Xử lý tuần tự và xử lý song song

**a) Bộ xử lý**

CPU và vi điều khiển có số khối tính toán cố định và thực hiện một dãy lệnh. Bài toán lớn hơn thì chạy lâu hơn. **GPU** cũng chạy lệnh nhưng có rất nhiều khối tính toán giống nhau, phù hợp với dữ liệu lớn được xử lý theo lô.

**b) Mạch riêng**

Với FPGA, người thiết kế xây dựng mạch riêng cho bài toán. **ASIC** (application-specific integrated circuit) cũng là mạch riêng nhưng được chế tạo cố định. Bài toán lớn hơn thì dùng nhiều phần cứng hơn, và các phần hoạt động đồng thời.

![Hình 2.4. Bốn phép nhân: dùng lại một khối và dùng bốn khối song song.](hinh/tuan_tu_song_song.svg)

*Hình 2.4. Bốn phép nhân: dùng lại một khối và dùng bốn khối song song.*

**c) Độ trễ**

Trong mạch riêng, số chu kỳ từ đầu vào đến đầu ra được xác định khi thiết kế, nên độ trễ ổn định. Trong chương trình, độ trễ còn phụ thuộc ngắt, bộ nhớ đệm và các việc khác đang chạy.

**d) Ví dụ**

Cộng 8 số bằng một bộ cộng dùng lại cần 7 lần cộng, tức khoảng 7 chu kỳ. Dùng 7 bộ cộng xếp thành cây ba tầng, mỗi tầng cộng từng cặp, mạch nhận được 8 số mới ở mỗi chu kỳ khi có thanh ghi giữa các tầng.

#### 2.1.2.2 Bảng so sánh các nền tảng

**a) Tiêu chí so sánh**

| Tiêu chí | Vi điều khiển | CPU / GPU | FPGA | ASIC |
|---|---|---|---|---|
| Cách thực hiện | Lệnh tuần tự | Lệnh, nhiều nhân | Mạch riêng, song song | Mạch riêng, song song |
| Độ trễ | Phụ thuộc chương trình và ngắt | Khó dự đoán chính xác | Cố định theo thiết kế | Cố định theo thiết kế |
| Sửa sau khi bán | Dễ | Dễ | Được | Không |
| Công sức phát triển | Thấp | Thấp đến vừa | Cao | Rất cao |
| Chi phí ban đầu | Thấp | Thấp | Thấp | Rất cao |
| Đơn giá khi sản lượng lớn | Thấp | Cao | Vừa đến cao | Thấp |

*Bảng 2.3. So sánh định tính các nền tảng.*

**b) Trường hợp phù hợp với FPGA**

FPGA đáng cân nhắc khi có ít nhất một yêu cầu sau:

- tốc độ dữ liệu cao;
- độ trễ thấp và ổn định;
- giao tiếp đặc biệt mà chip có sẵn không hỗ trợ;
- nhiều việc phải làm đồng thời.

Nếu vi điều khiển đáp ứng được yêu cầu, đó thường là lựa chọn rẻ và nhanh hơn.

**c) Giải pháp kết hợp**

Nhiều hệ thống dùng cả hai: FPGA xử lý dữ liệu nhanh, bộ xử lý lo phần điều khiển và giao diện. Phần 5 của giáo trình trình bày hướng này với MicroBlaze.

**d) Ví dụ**

Thiết bị đo tám kênh cảm biến, mỗi kênh một mẫu mỗi giây: vi điều khiển là đủ. Cùng thiết bị đó nhưng mỗi kênh 50 triệu mẫu mỗi giây và lấy mẫu đồng thời: FPGA phù hợp hơn.

#### 2.1.2.3 Số khối nhân tối thiểu

**a) Cơ sở**

Mỗi khối nhân thực hiện một phép nhân trong một chu kỳ, tức f_clk phép mỗi giây. Bài toán cần N phép nhân cho mỗi mẫu và có f_s mẫu mỗi giây, tức N · f_s phép mỗi giây.

**b) Công thức**

n_nhân = ⌈N · f_s / f_clk⌉  (2.1)

**c) Ví dụ**

Bộ lọc 256 hệ số, 10 triệu mẫu mỗi giây, clock 200 MHz:

1. Số phép nhân mỗi giây: 256 · 10 triệu = 2,56 tỷ.
2. Số khối nhân: 2 560 / 200 = 12,8, làm tròn lên thành 13.
3. XC7A100T có 240 khối DSP, nên bộ lọc dùng khoảng 5,4%.

Một vi điều khiển 100 MHz thực hiện mỗi chu kỳ một phép nhân – cộng chỉ đạt 0,1 tỷ phép mỗi giây, thiếu khoảng 26 lần.

#### 2.1.2.4 Sản lượng hòa vốn

**a) Cơ sở**

ASIC có chi phí trả một lần rất lớn, gọi là **NRE** (non-recurring engineering), nhưng giá mỗi chip thấp. FPGA gần như không có NRE nhưng giá mỗi chip cao hơn. Sản lượng càng lớn, NRE chia cho mỗi chip càng nhỏ.

**b) Công thức**

Q = NRE / (giá_FPGA − giá_ASIC)  (2.2)

Công thức chỉ có nghĩa khi giá mỗi chip FPGA cao hơn giá mỗi chip ASIC. Dưới sản lượng Q, FPGA có tổng chi phí thấp hơn; trên Q, ASIC có lợi hơn.

**c) Ví dụ**

*(số minh họa)* NRE là 2 000 000 USD, giá mỗi chip ASIC là 5 USD và FPGA là 60 USD.

Q = 2 000 000 / 55 ≈ 36 364 chip.

**Luyện nhanh.**

- a) Bộ lọc 100 hệ số xử lý 1 triệu mẫu mỗi giây cần bao nhiêu phép nhân mỗi giây?
- b) Với clock 100 MHz, bộ lọc câu a cần ít nhất bao nhiêu khối nhân?
- c) Nêu một bài toán mà vi điều khiển phù hợp hơn FPGA.

### 2.1.3 Quy trình thiết kế FPGA

Người thiết kế viết vài dòng mô tả một phép tính, còn FPGA chỉ nhận hàng triệu bit cấu hình. Mục này trình bày các bước nối hai đầu đó.

#### 2.1.3.1 Các bước từ mã nguồn đến bitstream

**a) Sơ đồ**

![Hình 2.5. Từ mã nguồn đến bitstream.](hinh/quy_trinh.svg)

*Hình 2.5. Từ mã nguồn đến bitstream.*

**b) Nội dung từng bước**

1. **Mô phỏng** kiểm tra chức năng trên máy tính, chưa cần FPGA.
2. **Tổng hợp** (synthesis) chuyển mã nguồn thành danh sách các khối LUT, flip-flop, RAM, DSP và kết nối giữa chúng. Danh sách này gọi là **netlist**.
3. **Đặt** (placement) chọn vị trí cụ thể trên chip cho từng khối.
4. **Đi dây** (routing) chọn các đoạn dây và công tắc để nối các khối.
5. **Tạo bitstream** ghi mọi lựa chọn thành các bit cấu hình.

Hai bước đặt và đi dây gọi chung là **implementation**.

**c) Ví dụ**

Với bộ đếm 27 bit: mô phỏng kiểm tra bộ đếm quay về 0 đúng lúc; tổng hợp tạo netlist gồm flip-flop, LUT và CARRY4; đặt xếp chúng thành một cột slice; đi dây nối đầu ra với chân LED; bước cuối tạo file `.bit`.

#### 2.1.3.2 File ràng buộc

**a) Vai trò**

Mã nguồn mô tả **mạch làm gì**. File ràng buộc (constraints) mô tả **điều kiện thực hiện**: chân chip, chuẩn điện áp và tần số clock. Thiếu một trong hai, kết quả không dùng được trên board.

**b) Ví dụ**

Mã nguồn có đầu ra tên `led`. Công cụ không thể tự biết LED trên Arty nối với chân nào. File ràng buộc phải ghi rõ điều đó. Chương 3 và 4 hướng dẫn viết file này.

#### 2.1.3.3 Ví dụ về mạch y = a·b + c

**a) Tổng hợp**

Mọi tín hiệu rộng 1 bit và y được lưu trong một flip-flop. Hàm có 3 đầu vào nên vừa một LUT. Netlist gồm 1 LUT và 1 flip-flop.

![Hình 2.6. Mạch y = a·b + c qua các bước.](hinh/vi_du_tong_hop.svg)

*Hình 2.6. Mạch y = a·b + c qua các bước.*

**b) Nội dung LUT**

Theo thứ tự abc từ 000 đến 111, hàm a·b + c có giá trị 0, 1, 0, 1, 0, 1, 1, 1.

**c) Đặt và đi dây**

- LUT và flip-flop được đặt cạnh nhau để rút ngắn dây.
- a, b, c được nối từ chân chip đến LUT.
- Clock đến flip-flop qua mạng clock riêng.

#### 2.1.3.4 Vị trí phát hiện lỗi

**a) Bảng tra**

| Loại lỗi | Phát hiện ở bước |
|---|---|
| Sai chức năng | Mô phỏng |
| Mã không tổng hợp được, latch ngoài ý muốn | Tổng hợp |
| Không đủ tài nguyên | Tổng hợp hoặc đặt |
| Không đạt tần số yêu cầu | Phân tích timing sau khi đi dây |
| Port chưa gán chân hoặc chuẩn điện áp | Kiểm tra trước khi tạo bitstream |

*Bảng 2.4. Lỗi thường được phát hiện ở đâu.*

**b) Thứ tự ưu tiên khi dò lỗi**

Một lần build có thể kéo dài từ vài phút đến nhiều giờ tùy kích thước thiết kế, trong khi mô phỏng một khối nhỏ thường nhanh hơn nhiều. Lỗi chức năng vì vậy cần được tìm bằng mô phỏng trước. Sửa mã rồi nạp thử trên board để dò lỗi là cách làm chậm và khó quan sát.

**c) Ví dụ**

LED nháy nhanh gấp đôi yêu cầu. Trước khi build lại, người học mô phỏng bộ đếm với số đếm nhỏ và phát hiện mạch quay về 0 ở nửa giá trị cần thiết. Lỗi chức năng được sửa mà không cần nạp board.

**Luyện nhanh.**

- a) Bước nào quyết định vị trí của một flip-flop trên chip?
- b) Bộ đếm đếm sai giá trị cuối. Lỗi này nên được phát hiện ở bước nào?
- c) Tần số clock mong muốn được ghi trong mã nguồn hay file ràng buộc?

### 2.1.4 Bài tập

#### 2.1.4.1 Bài tập cơ bản

**Đề bài**

- a) Sắp xếp theo đúng thứ tự: đi dây, tạo bitstream, tổng hợp, đặt.
- b) Viết nội dung bảng tra hai đầu vào cho hàm a·b̄, theo thứ tự ab = 00, 01, 10, 11.
- c) *(số minh họa)* NRE là 900 000 USD, giá mỗi chip FPGA là 40 USD và ASIC là 10 USD. Tính sản lượng hòa vốn.

**Gợi ý.** Xem mục 2.1.3.1, 2.1.1.2 và 2.1.2.4.

**Đáp số.** a) tổng hợp, đặt, đi dây, tạo bitstream · b) 0, 0, 1, 0 · c) 30 000 chip.

#### 2.1.4.2 Bài tập vận dụng

**Đề bài**

Với mỗi bài toán, chọn một trong các nền tảng: vi điều khiển, GPU, FPGA, ASIC, hoặc FPGA kết hợp bộ xử lý. Nêu hai lý do dựa trên số liệu của đề.

1. Máy pha cà phê: đọc cảm biến nhiệt mỗi giây một lần, điều khiển hai rơ-le, giá thành thấp.
2. Bốn kênh ADC, mỗi kênh 100 triệu mẫu/giây. Mỗi kênh cần bộ lọc 32 hệ số và hoạt động liên tục. Sản xuất 200 bộ.
3. Huấn luyện mạng nơ-ron trên tập dữ liệu lớn trong phòng máy; thuật toán thay đổi hằng tuần.
4. Mạch xử lý âm thanh cho tai nghe, 20 triệu chiếc mỗi năm, chạy pin, chức năng đã ổn định.
5. Bộ điều khiển động cơ: ngắt dòng trong vòng 1 µs khi quá tải, đồng thời có giao diện web để cài đặt.

Với bài toán 2, tính thêm số khối nhân cần thiết ở clock 200 MHz và tỷ lệ so với 240 DSP của XC7A100T.

**Gợi ý.** Xét lần lượt bốn yếu tố: tốc độ dữ liệu, độ trễ, sản lượng và khả năng thay đổi. Yếu tố khắt khe nhất thường quyết định lựa chọn.

**Đáp số.** 1 – vi điều khiển; 2 – FPGA, 64 khối nhân, 26,7%; 3 – GPU; 4 – ASIC; 5 – FPGA kết hợp bộ xử lý. Lựa chọn khác vẫn được chấp nhận nếu lý do dựa trên số liệu và không vi phạm yêu cầu của đề.

### Củng cố bài 2.1

1. Vì sao FPGA có thể thực hiện một mạch mới mà không thay đổi phần cứng vật lý?
2. Vì sao độ trễ của mạch trên FPGA ổn định hơn chương trình chạy trên vi điều khiển có nhiều ngắt?
3. Mô phỏng đúng có bảo đảm mạch chạy đúng ở tần số yêu cầu không? Vì sao?

---

## Bài 2.2 Khối logic CLB

**Mục tiêu bài học**
- Giải thích hoạt động của LUT6 và ước lượng số LUT cho một hàm.
- Mô tả thành phần của slice và tính số CARRY4, số slice tối thiểu.
- Sử dụng LUT làm bộ nhớ nhỏ hoặc thanh ghi dịch.

CLB là loại khối có nhiều nhất trên chip và chứa phần lớn logic của một thiết kế. Mỗi CLB gồm hai **slice** [1]. Bài này đi từ phần tử nhỏ nhất, LUT, lên đến slice.

**Câu hỏi khởi động.** Mux 4:1 có tổng cộng bao nhiêu đầu vào, kể cả các bit chọn?

### 2.2.1 Bảng tra LUT6

Trên giấy, một hàm phức tạp dùng nhiều cổng hơn một phép AND đơn giản. Trên FPGA, cả hai có thể cùng tốn đúng một LUT và có cùng độ trễ. Muốn ước lượng chi phí, cần đếm theo đơn vị của FPGA.

#### 2.2.1.1 Cấu tạo của LUT

**a) Nguyên lý**

**LUT** (look-up table) có k đầu vào là bộ nhớ 2^k ô, mỗi ô 1 bit. Các đầu vào đóng vai trò địa chỉ; ô được chọn đưa giá trị ra đầu ra.

![Hình 2.7. LUT hai đầu vào thực hiện hàm XOR.](hinh/lut.svg)

*Hình 2.7. LUT hai đầu vào thực hiện hàm XOR.*

**b) LUT6 của họ 7-series**

LUT của 7-series có 6 đầu vào độc lập, tức 64 ô nhớ, gọi là LUT6.

**c) Độ trễ**

Mọi hàm đều là một lần đọc bảng qua cùng một mux. Trễ của LUT vì vậy không phụ thuộc độ phức tạp của hàm. Với chip speed grade −1, trễ T_ILO qua một LUT tối đa là 0,13 ns [2].

**d) Ví dụ**

LUT6 làm mạch AND 6 đầu vào có 64 ô, trong đó 63 ô bằng 0 và chỉ ô cuối, ứng với địa chỉ 111111, bằng 1. LUT6 làm XOR 6 đầu vào có 32 ô bằng 1. Cả hai có cùng độ trễ.

> **Lưu ý.** Trễ dây dẫn giữa các LUT thường lớn hơn trễ của LUT. Số tầng logic và vị trí đặt quan trọng hơn độ phức tạp của từng hàm.

#### 2.2.1.2 Khả năng của một LUT6

**a) Hai chế độ**

Một LUT6 thực hiện được [1]:

- một hàm bất kỳ của tối đa 6 biến; hoặc
- hai hàm bất kỳ của tối đa 5 biến, nếu hai hàm dùng chung các đầu vào.

**b) Ví dụ**

- Bộ cộng đầy đủ có hai đầu ra s và c_ra, cùng phụ thuộc ba đầu vào a, b, c_vào. Cả hai vừa trong một LUT6.
- Mux 4:1 có 4 đầu vào dữ liệu và 2 bit chọn, tổng cộng 6 đầu vào, vừa đúng một LUT6.
- Hàm f = a·b + c·d + e·g có 6 biến: một LUT6. Thêm nhiều phép toán trên cùng 6 biến này vẫn chỉ tốn một LUT6.

> **Lưu ý.** Rút gọn một hàm vốn đã nằm trong 6 biến không giảm được LUT nào. Việc rút gọn chỉ có ích khi làm giảm số biến.

#### 2.2.1.3 Số LUT của hàm nhiều biến

**a) Cơ sở**

LUT đầu tiên nhận 6 đầu vào. Mỗi LUT thêm vào dành một đầu vào để nối với phần đã có, nên chỉ thêm được 5 đầu vào mới.

**b) Công thức**

Với một hàm một đầu ra phụ thuộc thực sự vào n biến, chỉ ghép bằng LUT6:

n_LUT ≥ ⌈(n − 1) / 5⌉, với n ≥ 2  (2.3)

Công thức cho cận dưới. Hàm cụ thể có thể cần nhiều hơn.

**c) Ví dụ: AND của 12 biến**

Cận dưới là ⌈11 / 5⌉ = 3 LUT.

![Hình 2.8. AND 12 đầu vào bằng ba LUT6, hai tầng logic.](hinh/and12.svg)

*Hình 2.8. AND 12 đầu vào bằng ba LUT6, hai tầng logic.*

**d) Ví dụ: so sánh bằng hai số 8 bit**

Mạch có 16 đầu vào, cận dưới là ⌈15 / 5⌉ = 3 LUT.

1. LUT thứ nhất so sánh các bit 0, 1, 2: 6 đầu vào.
2. LUT thứ hai so sánh các bit 3, 4, 5: 6 đầu vào.
3. LUT thứ ba so sánh các bit 6, 7 và kết hợp với hai kết quả trên: 4 + 2 = 6 đầu vào.

#### 2.2.1.4 Mux rộng

**a) Mux chuyên dụng F7 và F8**

Mỗi slice có các mux chuyên dụng để nối đầu ra của các LUT. Mux F7 nối hai LUT, mux F8 nối hai mux F7.

![Hình 2.9. Mux 8:1 bằng hai LUT6 và mux F7.](hinh/mux8_f7.svg)

*Hình 2.9. Mux 8:1 bằng hai LUT6 và mux F7.*

**b) Số LUT của mux**

| Mux rộng 1 bit | Số LUT | Mux chuyên dụng |
|---|---|---|
| 4:1 | 1 | không |
| 8:1 | 2 | F7 |
| 16:1 | 4 | F7 và F8 |

*Bảng 2.5. Số LUT của mux khi dùng mux chuyên dụng [1].*

**c) Ví dụ**

Chọn một trong 16 kênh, mỗi kênh 12 bit: 12 · 4 = 48 LUT.

**Luyện nhanh.**

- a) Một LUT6 có bao nhiêu bit nội dung?
- b) Một hàm 5 biến có biểu thức rất dài cần bao nhiêu LUT?
- c) Tính cận dưới số LUT của một hàm phụ thuộc 20 biến.

### 2.2.2 Cấu trúc slice

Bộ đếm 27 bit của chương 1 cần 27 flip-flop và một bộ cộng 27 bit. Slice đặt logic, chuỗi nhớ và flip-flop cạnh nhau để những mạch như vậy chạy nhanh.

#### 2.2.2.1 Thành phần của slice

**a) Sơ đồ**

![Hình 2.10. Cấu trúc rút gọn của một slice 7-series.](hinh/slice.svg)

*Hình 2.10. Cấu trúc rút gọn của một slice 7-series.*

**b) Danh sách thành phần**

Một slice gồm [1]:

- 4 LUT6;
- 8 phần tử nhớ; cả 8 dùng được làm flip-flop, 4 trong số đó có thể cấu hình thành latch;
- chuỗi nhớ CARRY4 cao 4 bit;
- các mux F7 và F8.

**c) Ví dụ**

Một thanh ghi 8 bit vừa trong một slice. Mạch gồm 4 hàm độc lập, mỗi hàm 6 biến và có thanh ghi đầu ra, cũng vừa trong một slice.

#### 2.2.2.2 Chuỗi nhớ CARRY4

**a) Nguyên lý**

Trong bộ cộng, mỗi LUT tính a ⊕ b của một bit. CARRY4 tính các bit nhớ và bit tổng trên đường riêng, không qua mạng định tuyến chung. Bit nhớ ra đi thẳng lên slice phía trên.

![Hình 2.11. Bộ cộng 4 bit trong một slice.](hinh/carry_lut.svg)

*Hình 2.11. Bộ cộng 4 bit trong một slice.*

**b) Công thức**

Bộ cộng hai số n bit dùng khoảng:

n LUT và ⌈n / 4⌉ CARRY4  (2.4)

**c) Ví dụ**

Bộ cộng 10 bit dùng 10 LUT và ⌈10 / 4⌉ = 3 CARRY4. CARRY4 thứ ba chỉ dùng 2 trong 4 bit.

#### 2.2.2.3 Tập điều khiển

**a) Định nghĩa**

Các flip-flop trong một slice dùng chung clock, clock enable và set/reset. Bộ ba tín hiệu này gọi là **tập điều khiển** (control set).

**b) Hệ quả**

Hai flip-flop có tập điều khiển khác nhau không nằm chung một slice.

![Hình 2.12. Hai nhóm flip-flop khác clock enable phải nằm ở hai slice.](hinh/tap_dieu_khien.svg)

*Hình 2.12. Hai nhóm flip-flop khác clock enable phải nằm ở hai slice.*

**c) Dấu hiệu nhận biết**

Thiết kế có quá nhiều tín hiệu enable hoặc reset khác nhau làm slice bị lấp không đầy. Báo cáo khi đó cho thấy tỷ lệ slice cao trong khi tỷ lệ LUT và flip-flop còn thấp.

**d) Ví dụ**

Thiết kế có 40 flip-flop, chia thành 10 nhóm 4 flip-flop, mỗi nhóm một clock enable riêng. Nếu chung một tập điều khiển, chỉ cần ⌈40 / 8⌉ = 5 slice. Với 10 tập điều khiển, cần ít nhất 10 slice.

**Liên hệ FPGA.** Trong flip-flop FDRE của 7-series, reset là reset đồng bộ và được ưu tiên hơn clock enable [3], đúng quy tắc (1.17) của chương 1.

#### 2.2.2.4 Số slice tối thiểu

**a) Công thức**

n_slice ≥ max(⌈LUT / 4⌉, ⌈FF / 8⌉, số CARRY4)  (2.5)

Số slice thực tế có thể lớn hơn do tập điều khiển và do cách đặt.

**b) Ví dụ**

Bộ đếm 27 bit có reset đồng bộ:

1. Số slice theo flip-flop: ⌈27 / 8⌉ = 4.
2. Số slice theo chuỗi nhớ: ⌈27 / 4⌉ = 7.
3. Cần ít nhất 7 slice. Chuỗi nhớ là yếu tố quyết định, không phải số flip-flop.

Các phần tử còn trống trong 7 slice đó vẫn có thể dùng cho mạch khác có cùng tập điều khiển.

**Luyện nhanh.**

- a) Bộ cộng 10 bit cần bao nhiêu CARRY4?
- b) 100 flip-flop cùng tập điều khiển cần ít nhất bao nhiêu slice?
- c) Hai flip-flop dùng hai tín hiệu clock enable khác nhau có nằm chung một slice không?

### 2.2.3 LUT dùng làm bộ nhớ

Một mạch cần làm trễ bus 8 bit đi 32 chu kỳ. Dùng flip-flop tốn 32 · 8 = 256 phần tử. LUT vốn đã là bộ nhớ 64 bit; nếu ghi được dữ liệu vào đó lúc mạch đang chạy, chi phí giảm nhiều.

#### 2.2.3.1 SLICEL và SLICEM

**a) Phân loại**

| Loại | Tỷ lệ | Khả năng của LUT |
|---|---|---|
| SLICEL | khoảng 2/3 | Chỉ làm logic |
| SLICEM | khoảng 1/3 | Logic, RAM phân tán, thanh ghi dịch |

*Bảng 2.6. Hai loại slice [1].*

**b) Khác biệt về cấu tạo**

LUT của SLICEM có thêm mạch ghi, cho phép thay đổi nội dung khi thiết kế đang chạy.

![Hình 2.13. Hai cách dùng LUT của SLICEM làm bộ nhớ.](hinh/lut_bo_nho.svg)

*Hình 2.13. Hai cách dùng LUT của SLICEM làm bộ nhớ.*

**c) Ví dụ**

XC7A100T có 63 400 LUT nhưng chỉ khoảng một phần ba dùng được làm bộ nhớ. Kiểm tra qua dung lượng: 1 188 Kb = 1 216 512 bit; chia cho 64 bit mỗi LUT được 19 008 LUT, tức khoảng 30%.

#### 2.2.3.2 RAM phân tán

**a) Đặc điểm**

**RAM phân tán** (distributed RAM) dùng một LUT để lưu 64 từ, mỗi từ 1 bit.

- Ghi đồng bộ: dữ liệu được ghi tại cạnh clock.
- Đọc bất đồng bộ: dữ liệu ra thay đổi theo địa chỉ sau một khoảng trễ ngắn, không chờ clock.

**b) Số LUT**

- RAM 64 × w, một cổng: w LUT.
- RAM 64 × w có một cổng ghi và một cổng đọc riêng, ghép từ khối 64 × 1 hai cổng: 2w LUT [1].

**c) Ví dụ**

Bảng hệ số 64 từ, mỗi từ 16 bit, một cổng: 16 LUT. Nếu dùng Block RAM (mục 2.3.1), bảng 1 Kb này chiếm ít nhất một khối 18 Kb, tức chỉ dùng khoảng 5,6% khối đó.

Tổng dung lượng RAM phân tán tối đa của XC7A100T là 1 188 Kb [4].

#### 2.2.3.3 Thanh ghi dịch SRL

**a) Đặc điểm**

Một LUT của SLICEM hoạt động như thanh ghi dịch, tạo trễ từ 1 đến 32 chu kỳ cho 1 bit. Cấu hình này gọi là **SRL** (shift register LUT).

**b) Công thức**

n_LUT = w · ⌈d / 32⌉, với w là độ rộng và d là số chu kỳ trễ  (2.6)

**c) Ví dụ**

Trễ 32 chu kỳ cho bus 8 bit: 8 · ⌈32 / 32⌉ = 8 LUT, thay cho 256 flip-flop. Khi tổng hợp thử bằng Yosys, mạch này dùng đúng 8 khối SRLC32E.

#### 2.2.3.4 Trường hợp không dùng được SRL

**a) Yêu cầu reset nội dung**

SRL không có đường reset cho các ô nhớ. Nếu mã nguồn yêu cầu reset toàn bộ thanh ghi dịch, công cụ phải dùng flip-flop.

**b) Yêu cầu đọc song song**

SRL chỉ cho đọc một vị trí chọn được và vị trí cuối. Thanh ghi dịch đổi nối tiếp sang song song cần đọc mọi bit cùng lúc, nên phải dùng flip-flop.

**c) Ví dụ**

Trễ 64 chu kỳ cho 16 bit tốn 32 LUT khi không reset. Thêm reset cho toàn bộ nội dung, cùng mạch đó tốn 1 024 flip-flop.

> **Lưu ý.** Khi báo cáo cho số flip-flop cao hơn nhiều so với dự đoán, nên kiểm tra xem có thanh ghi dịch nào đang bị reset không cần thiết hay không.

**Luyện nhanh.**

- a) RAM phân tán 64 × 4 một cổng cần bao nhiêu LUT?
- b) Trễ 100 chu kỳ cho 1 bit bằng SRL cần bao nhiêu LUT?
- c) Loại slice nào dùng được LUT làm bộ nhớ?

### 2.2.4 Bài tập

#### 2.2.4.1 Bài tập cơ bản

**Đề bài**

- a) Hàm f = (a ⊕ b ⊕ c)·(d + e)·g cần bao nhiêu LUT6?
- b) Thanh ghi 32 bit, một tập điều khiển, cần ít nhất bao nhiêu slice?
- c) Bộ cộng 24 bit cần bao nhiêu CARRY4?

**Gợi ý.** Đếm số biến của hàm, không đếm số cổng.

**Đáp số.** a) 1 · b) 4 · c) 6.

#### 2.2.4.2 Bài tập vận dụng

**Đề bài**

Ước lượng tài nguyên của từng mạch dưới đây.

| Câu | Mạch | LUT | CARRY4 |
|---|---|---|---|
| a | AND 6 đầu vào | | |
| b | AND 12 đầu vào | | |
| c | Mux 4:1 rộng 8 bit | | |
| d | Mux 16:1 rộng 1 bit | | |
| e | Bộ cộng 16 bit | | |
| f | Trễ 32 chu kỳ cho bus 8 bit, dùng SRL | | |

**Gợi ý.** Xét một bit đầu ra trước, sau đó nhân với độ rộng.

**Đáp số.** a) 1 · b) 3 · c) 8 · d) 4, dùng thêm mux F7 và F8 · e) 16 LUT và 4 CARRY4 · f) 8.

#### 2.2.4.3 Bài tập nâng cao

**Đề bài**

Mạch so sánh bằng hai số 32 bit, chỉ dùng LUT.

- a) Tính cận dưới số LUT.
- b) Chỉ ra một cách ghép đạt cận dưới đó.
- c) Cách ghép ở câu b có mấy tầng logic?

**Gợi ý.** Mỗi LUT6 so sánh được bao nhiêu cặp bit?

**Đáp số.** a) 13 · b) xem lời giải · c) 3 tầng với cách ghép trong lời giải.

File `labs/C02/rtl/ham_logic.sv` chứa sẵn các mạch của bài 2.2.4.2 và 2.2.4.3. Sau chương 3, người học có thể tự tổng hợp để đối chiếu.

### Củng cố bài 2.2

1. Vì sao trễ qua một LUT không phụ thuộc vào hàm mà LUT thực hiện?
2. Vì sao bộ cộng dùng CARRY4 nhanh hơn bộ cộng có bit nhớ đi qua mạng định tuyến chung?
3. Khi nào nên dùng flip-flop thay cho SRL để làm trễ tín hiệu?

---

## Bài 2.3 Khối chuyên dụng

**Mục tiêu bài học**
- Chọn cấu hình và tính số Block RAM cho một bộ nhớ.
- Tính số DSP48E1 cho một yêu cầu xử lý.
- Tính hệ số MMCM; kiểm tra điều kiện của bank I/O; đổi điện áp thành mã XADC.

CLB làm được mọi chức năng số, nhưng bộ nhớ lớn và bộ nhân làm bằng LUT thì tốn chỗ và chậm. FPGA vì vậy có thêm các khối chế tạo sẵn cho những việc phổ biến.

**Câu hỏi khởi động.** Lưu 36 864 bit bằng RAM phân tán, mỗi LUT 64 bit, cần bao nhiêu LUT?

### 2.3.1 Block RAM

Bộ đệm 4096 từ, mỗi từ 24 bit, cần 98 304 bit. Dùng RAM phân tán, riêng phần lưu trữ đã cần 1 536 LUT, chưa kể các mux để ghép độ sâu. Dữ liệu cỡ này cần một loại bộ nhớ đặc hơn.

#### 2.3.1.1 Khối nhớ 36 Kb

**a) Đặc điểm**

**Block RAM** (BRAM) là khối nhớ 36 Kb làm sẵn trong chip [4].

- Mỗi khối có thể tách thành hai khối 18 Kb độc lập.
- Mỗi khối có hai cổng độc lập, cùng truy cập một vùng dữ liệu.

**b) Dung lượng**

36 Kb = 36 · 1024 = 36 864 bit. XC7A100T có 135 khối, tổng cộng 4 860 Kb.

**c) Ví dụ**

Hai cổng cho phép một mạch ghi dữ liệu vào trong khi mạch khác đọc dữ liệu ra. Đây là cấu trúc của bộ đệm giữa hai phần có tốc độ khác nhau.

#### 2.3.1.2 Đọc đồng bộ

**a) Nguyên lý**

Khác với RAM phân tán, cả ghi và đọc của BRAM đều cần cạnh clock [5]. Địa chỉ đưa vào ở chu kỳ n được lấy mẫu tại cạnh lên kết thúc chu kỳ đó. Dữ liệu có ở chu kỳ n + 1.

![Hình 2.14. Đọc bất đồng bộ của RAM phân tán và đọc đồng bộ của Block RAM.](hinh/bram_doc.svg)

*Hình 2.14. Đọc bất đồng bộ của RAM phân tán và đọc đồng bộ của Block RAM.*

**b) Thanh ghi đầu ra**

BRAM có thanh ghi đầu ra tùy chọn. Bật thanh ghi này cho phép clock nhanh hơn, đổi lại dữ liệu trễ thêm một chu kỳ [5].

**c) Ví dụ**

Địa chỉ A2 được đưa vào ở chu kỳ 2. Theo Hình 2.14, dữ liệu D2 có ở chu kỳ 3. Nếu bật thanh ghi đầu ra, D2 có ở chu kỳ 4.

> **Lưu ý.** Đây là nguồn lỗi phổ biến khi dùng BRAM: mạch dùng dữ liệu ngay trong chu kỳ đưa địa chỉ sẽ nhận giá trị của lần đọc trước. Trên dạng sóng, dữ liệu lệch đúng một chu kỳ.

#### 2.3.1.3 Cấu hình độ sâu và độ rộng

**a) Các cấu hình của khối 36 Kb**

| Độ sâu | 32K | 16K | 8K | 4K | 2K | 1K | 512 |
|---|---|---|---|---|---|---|---|
| Độ rộng (bit) | 1 | 2 | 4 | 9 | 18 | 36 | 72 |

*Bảng 2.7. Cấu hình của khối 36 Kb [4]. Độ rộng 72 chỉ dùng khi một cổng chuyên đọc và một cổng chuyên ghi.*

**b) Bit thứ chín**

Các cấu hình rộng 9, 18, 36 và 72 có thêm một bit cho mỗi byte. Bit này có thể dùng để kiểm tra lỗi hoặc lưu dữ liệu bình thường. Các cấu hình rộng 1, 2 và 4 không dùng được phần bit thêm này, nên chỉ chứa 32 Kb.

**c) Ví dụ**

Bộ nhớ 2048 từ, mỗi từ 16 bit: chọn 2K × 18, dùng một khối và dư 2 bit mỗi từ.

#### 2.3.1.4 Số khối cần dùng

**a) Công thức**

Với cấu hình có độ sâu D và độ rộng W, bộ nhớ có độ sâu d và độ rộng w cần:

n_BRAM = ⌈d / D⌉ · ⌈w / W⌉  (2.7)

**b) Các bước thực hiện**

1. Tính công thức cho hai đến ba cấu hình gần với yêu cầu.
2. Chọn kết quả nhỏ nhất.
3. So với cận dưới theo dung lượng, ⌈d · w / 36 864⌉.

**c) Ví dụ**

Bộ đệm 4096 × 24:

- 4K × 9: ⌈4096 / 4096⌉ · ⌈24 / 9⌉ = 3 khối;
- 2K × 18: 2 · ⌈24 / 18⌉ = 4 khối;
- cận dưới: ⌈98 304 / 36 864⌉ = 3 khối.

![Hình 2.15. Bộ đệm 4096 × 24 ghép từ ba khối 4K × 9.](hinh/bram_cau_hinh.svg)

*Hình 2.15. Bộ đệm 4096 × 24 ghép từ ba khối 4K × 9.*

#### 2.3.1.5 Phân biệt RAM phân tán và Block RAM

**a) Bảng so sánh**

| Tiêu chí | RAM phân tán | Block RAM |
|---|---|---|
| Nơi lưu | LUT của SLICEM | Khối riêng |
| Đọc | Bất đồng bộ | Đồng bộ, trễ một chu kỳ |
| Dung lượng phù hợp | Nhỏ, cỡ vài trăm từ trở xuống | Lớn |
| Tổng trên XC7A100T | 1 188 Kb | 4 860 Kb |

*Bảng 2.8. Hai loại bộ nhớ trong FPGA.*

**b) Cách lựa chọn**

- Cần đọc bất đồng bộ: bắt buộc dùng RAM phân tán.
- Bộ nhớ lớn: dùng Block RAM.
- Bộ nhớ nhỏ: xét loại tài nguyên nào còn nhiều hơn.

**c) Ví dụ**

Bảng 512 × 8 có 4 096 bit. Bảng này vừa một khối 18 Kb nhưng chỉ dùng khoảng 22% dung lượng. Nếu thiết kế còn nhiều LUT và cần tiết kiệm BRAM, RAM phân tán là lựa chọn đáng cân nhắc.

**Luyện nhanh.**

- a) Bộ nhớ 1024 × 36 cần bao nhiêu khối 36 Kb?
- b) Địa chỉ được đưa vào BRAM ở chu kỳ 5, không dùng thanh ghi đầu ra. Dữ liệu có ở chu kỳ nào?
- c) XC7A100T có 135 khối 36 Kb. Tổng dung lượng là bao nhiêu Kb?

### 2.3.2 Khối DSP48E1

Phép nhân hai số 18 bit bằng LUT cần cộng nhiều tích riêng, tốn nhiều LUT và nhiều tầng logic. Xử lý tín hiệu số cần rất nhiều phép nhân ở tần số cao, nên FPGA dành riêng một loại khối cho việc này.

#### 2.3.2.1 Cấu tạo của DSP48E1

**a) Sơ đồ**

![Hình 2.16. Cấu trúc rút gọn của DSP48E1.](hinh/dsp48.svg)

*Hình 2.16. Cấu trúc rút gọn của DSP48E1.*

**b) Thành phần**

- **Bộ cộng trước** (pre-adder) 25 bit cộng hoặc trừ hai đầu vào trước khi nhân.
- **Bộ nhân** 25 × 18 bit, dạng bù 2.
- **Bộ cộng/trừ và tích lũy** 48 bit.
- **Các thanh ghi tùy chọn** ở đầu vào, giữa các tầng và ở đầu ra P.

**c) Ví dụ sử dụng bộ cộng trước**

Bộ lọc có hệ số đối xứng cần tính h·x1 + h·x2. Viết lại thành h·(x1 + x2): bộ cộng trước tính x1 + x2, nên chỉ cần một phép nhân thay vì hai.

#### 2.3.2.2 Phép nhân – tích lũy

**a) Định nghĩa**

Phép **nhân – tích lũy** (multiply-accumulate, MAC) cộng dồn các tích vào một tổng. Mỗi chu kỳ, DSP48E1 tính:

P⁺ = P + (A + D) · B  (2.8)

**b) Số tích cộng được mà không tràn**

Hai số có dấu a bit và b bit cho tích rộng a + b bit. Bộ tích lũy 48 bit cộng được 2^(48 − a − b) tích, theo (1.8) của chương 1.

**c) Ví dụ**

- Tích 16 × 16 bit: 48 − 32 = 16 bit dự phòng, cộng được 65 536 tích.
- Tích 25 × 18 bit: 48 − 43 = 5 bit dự phòng, cộng được 32 tích.

#### 2.3.2.3 Giới hạn của toán hạng

**a) Toán hạng có dấu**

Một toán hạng tối đa 25 bit, toán hạng kia tối đa 18 bit.

**b) Toán hạng không dấu**

Bộ nhân dùng số có dấu, nên số không dấu phải thêm một bit 0 ở đầu. Kích thước tối đa vì vậy là 24 × 17 bit.

**c) Ví dụ**

| Phép nhân | Vừa một DSP48E1 |
|---|---|
| có dấu 24 × 18 | có |
| có dấu 20 × 20 | không, cả hai toán hạng vượt 18 bit |
| không dấu 18 × 18 | không, cần 19 × 19 có dấu |
| không dấu 24 × 17 | có |

*Bảng 2.9. Kiểm tra kích thước toán hạng.*

#### 2.3.2.4 Dùng lại DSP theo thời gian

**a) Nguyên lý**

Khi clock nhanh hơn tốc độ mẫu nhiều lần, một DSP thực hiện được nhiều phép nhân cho mỗi mẫu. Số DSP tối thiểu tính theo (2.1).

**b) Ví dụ**

Bộ lọc 64 hệ số, 10 triệu mẫu mỗi giây, clock 200 MHz:

- Dùng lại DSP: ⌈64 · 10 / 200⌉ = ⌈3,2⌉ = 4 DSP.
- Mỗi hệ số một DSP: 64 DSP, gấp 16 lần.

**c) Đánh đổi**

Dùng lại DSP tiết kiệm phần cứng nhưng cần thêm mạch điều khiển và bộ nhớ hệ số. Dùng một DSP cho mỗi hệ số thì đơn giản hơn và xử lý được tốc độ mẫu cao hơn.

#### 2.3.2.5 Thanh ghi pipeline bên trong

**a) Ảnh hưởng đến tần số**

| Cấu hình, speed grade −1 | Tần số tối đa [2] |
|---|---|
| Dùng mọi thanh ghi | 464,25 MHz |
| Không dùng thanh ghi pipeline MREG và ADREG | 190,69 MHz |

*Bảng 2.10. Tần số tối đa của DSP48E1.*

**b) Chi phí**

Các thanh ghi này nằm sẵn trong khối nên không tốn flip-flop của slice. Đổi lại, kết quả đến muộn hơn vài chu kỳ.

**c) Ví dụ**

Bộ lọc cần chạy ở 300 MHz trên chip −1. Cấu hình không dùng MREG và ADREG chỉ đạt 190,69 MHz nên không đáp ứng. Bật mọi thanh ghi, giới hạn của khối là 464,25 MHz, đủ yêu cầu.

**Liên hệ FPGA.** Khi mã nguồn đặt thanh ghi ở đầu vào, sau phép nhân và ở đầu ra, công cụ thường đưa được các thanh ghi đó vào trong DSP. Chương 20 trình bày cách viết.

**Luyện nhanh.**

- a) Tích của hai số có dấu 16 bit và 12 bit rộng bao nhiêu bit?
- b) Phép nhân có dấu 24 × 18 bit có vừa một DSP48E1 không?
- c) Bộ lọc 40 hệ số, 10 triệu mẫu/giây, clock 200 MHz cần ít nhất bao nhiêu DSP?

### 2.3.3 Tài nguyên clock

Board Arty cấp clock 100 MHz, nhưng một mạch cần chạy ở 65 MHz. Chương 1 đã chỉ ra rằng không nên tạo clock bằng bộ đếm. Mục này trình bày các khối chuyên dụng cho clock.

#### 2.3.3.1 Mạng clock toàn cục

**a) Chức năng**

Một clock phải đến hàng chục nghìn flip-flop gần như cùng lúc. Dây dẫn thông thường không bảo đảm điều đó. **Mạng clock toàn cục** là hệ thống dây riêng, đưa clock đến toàn chip với độ lệch nhỏ.

![Hình 2.17. Mạng clock toàn cục (đơn giản hóa).](hinh/mang_clock.svg)

*Hình 2.17. Mạng clock toàn cục (đơn giản hóa).*

**b) Bộ đệm BUFG**

Tín hiệu vào mạng clock toàn cục qua bộ đệm **BUFG**.

**c) Giới hạn**

- Cả chip có 32 đường clock toàn cục [6].
- Mỗi vùng clock (clock region) dùng được tối đa 12 đường trong số đó [6].
- Tần số tối đa với speed grade −1 là 464 MHz [2].

**d) Ví dụ**

Thiết kế dùng clock 100 MHz cho phần điều khiển và 200 MHz cho phần tính toán. Mỗi clock đi qua một BUFG riêng, chiếm 2 trong 32 đường clock toàn cục.

#### 2.3.3.2 Khối MMCM và PLL

**a) Chức năng**

**MMCM** và **PLL** tạo clock mới từ clock đầu vào, với tần số và pha chọn được.

![Hình 2.18. Tạo clock bằng MMCM.](hinh/mmcm.svg)

*Hình 2.18. Tạo clock bằng MMCM.*

**b) Nguyên lý hoạt động**

1. Clock vào được chia cho D.
2. Bộ dao động VCO tạo tần số cao f_VCO; tần số này được chia cho M rồi đưa về so sánh.
3. Mạch điều chỉnh VCO cho đến khi hai tín hiệu trùng pha.
4. Clock ra bằng f_VCO chia cho O.

**c) Số lượng**

Mỗi khối quản lý clock (**CMT**) gồm một MMCM và một PLL. XC7A100T có 6 CMT [4].

**d) Ví dụ**

Với f_in = 100 MHz, D = 1, M = 10, mạch so pha giữ cho f_VCO / 10 bằng 100 MHz. VCO vì vậy phải chạy ở 1 000 MHz. Chia cho O = 20, clock ra bằng 50 MHz.

#### 2.3.3.3 Hệ số tần số

**a) Công thức**

f_VCO = f_in · M / D  (2.9)

f_out = f_VCO / O  (2.10)

**b) Điều kiện**

- Với speed grade −1, f_VCO của MMCM phải nằm trong khoảng 600 MHz đến 1 200 MHz [2].
- M có thể là số lẻ với bước 0,125 [6].
- Mỗi đầu ra có hệ số O riêng, nên một MMCM tạo được nhiều clock.

**c) Ví dụ: tạo 25 MHz và 200 MHz từ 100 MHz**

1. Chọn D = 1, M = 10: f_VCO = 1 000 MHz, hợp lệ.
2. Đầu ra 25 MHz: O = 1 000 / 25 = 40.
3. Đầu ra 200 MHz: O = 1 000 / 200 = 5.

**d) Ví dụ: tạo 65 MHz từ 100 MHz**

1. Chọn O = 10, khi đó f_VCO = 650 MHz, hợp lệ.
2. M / D = 650 / 100 = 6,5. Chọn D = 1, M = 6,5.
3. Kiểm tra: 100 · 6,5 / 10 = 65 MHz.

**Liên hệ FPGA.** Công cụ Clocking Wizard của Vivado tự tìm M, D, O. Công thức cần cho việc kiểm tra kết quả và hiểu vì sao một tần số không tạo được chính xác.

#### 2.3.3.4 Tín hiệu locked

**a) Ý nghĩa**

Sau khi cấp nguồn, MMCM cần một khoảng thời gian để ổn định. Tín hiệu `locked` bằng 1 khi clock ra đã ổn định.

**b) Cách sử dụng**

Giữ mạch dùng clock này ở trạng thái reset cho đến khi `locked` bằng 1.

**c) Ví dụ**

Trong thời gian `locked` = 0, bộ đếm được giữ ở 0. Khi `locked` lên 1, reset được bỏ và bộ đếm bắt đầu từ 0 với clock đã ổn định. Nếu không giữ reset, bộ đếm có thể bắt đầu từ một giá trị bất kỳ.

> **Lưu ý.** Bỏ qua bước này có thể gây lỗi khởi động lúc có lúc không, rất khó tìm nguyên nhân.

**Luyện nhanh.**

- a) Cho f_in = 100 MHz, M = 10, D = 1, O = 8. Tính f_out.
- b) Cấu hình f_in = 100 MHz, M = 5, D = 1 có hợp lệ với speed grade −1 không?
- c) Một thiết kế dùng ba clock từ cùng một MMCM, mỗi clock phân phối toàn chip. Cần bao nhiêu BUFG cho ba clock này?

### 2.3.4 Khối I/O và XADC

Bên trong chip, 0 và 1 là khái niệm logic. Tại chân chip, chúng là điện áp cụ thể. Nối sai điện áp có thể làm mạch đọc sai hoặc hỏng linh kiện.

#### 2.3.4.1 Bank và nguồn VCCO

**a) Định nghĩa**

Chân I/O được chia thành các nhóm gọi là **bank**, mỗi bank 50 chân. Mọi chân trong một bank dùng chung nguồn **VCCO** [4]. VCCO quyết định điện áp mà chân xuất ra khi ở mức 1.

![Hình 2.19. Hai bank I/O với hai điện áp VCCO.](hinh/bank_io.svg)

*Hình 2.19. Hai bank I/O với hai điện áp VCCO.*

**b) Quy tắc**

Các đầu ra trong cùng một bank phải dùng những chuẩn có cùng VCCO.

**c) Ví dụ**

Bank có VCCO = 3,3 V không đặt được đầu ra 1,8 V. Đầu ra đó phải chuyển sang bank khác có VCCO = 1,8 V, hoặc dùng mạch chuyển mức điện áp bên ngoài.

#### 2.3.4.2 Chuẩn I/O

**a) Định nghĩa**

**Chuẩn I/O** quy định điện áp và cách truyền tín hiệu tại chân chip.

| Chuẩn | Kiểu | VCCO khi xuất | Ứng dụng |
|---|---|---|---|
| LVCMOS33 | Một dây | 3,3 V | Nút, LED, cảm biến thông dụng |
| LVCMOS18 | Một dây | 1,8 V | Linh kiện 1,8 V |
| LVDS_25 | Cặp dây vi sai | 2,5 V | Truyền tốc độ cao |

*Bảng 2.11. Một số chuẩn I/O.*

**b) Dải điện áp của Artix-7**

Artix-7 dùng bank loại HR, hỗ trợ điện áp từ 1,2 V đến 3,3 V [4].

**c) Ví dụ**

Một LED và một nút nhấn nối vào bank có VCCO = 3,3 V. Cả hai được khai báo LVCMOS33 trong file ràng buộc. Cảm biến 1,8 V không nối thẳng được vào bank này.

**Liên hệ FPGA.** Trên board có sẵn như Arty, VCCO của từng bank do mạch nguồn trên board quyết định. Khai báo chuẩn I/O khác trong file ràng buộc không làm thay đổi điện áp thật.

#### 2.3.4.3 Khối XADC

**a) Đặc điểm**

**XADC** gồm hai bộ chuyển đổi tương tự – số 12 bit, tốc độ 1 triệu mẫu mỗi giây. Khối này đo được tối đa 17 kênh ngoài, đồng thời đo nhiệt độ và các điện áp nguồn của chính chip [4].

**b) Công thức chuyển đổi**

Ở chế độ đơn cực, XADC nhận điện áp từ 0 V đến 1 V [2]. Mã đầu ra lý tưởng là:

mã = ⌊V_in · 4096 / 1 V⌋, với 0 ≤ V_in < 1 V  (2.11)

Ký hiệu ⌊x⌋ là phần nguyên của x. Mỗi bước tương ứng 1 V / 4096 ≈ 0,244 mV.

![Hình 2.20. Quan hệ giữa điện áp vào và mã XADC.](hinh/xadc_ma.svg)

*Hình 2.20. Quan hệ giữa điện áp vào và mã XADC.*

**c) Ví dụ**

- V_in = 0,6 V: 0,6 · 4096 = 2 457,6 nên mã là 2 457.
- Mã 1 024 ứng với 1 024 / 4096 = 0,25 V.

#### 2.3.4.4 An toàn điện khi nối tín hiệu ngoài

**a) Các bước kiểm tra**

1. Xác định điện áp mức 1 của thiết bị ngoài.
2. Tra VCCO của bank và loại chân trên board.
3. Nếu điện áp khác nhau, dùng mạch chuyển mức.
4. Nối chung đất (GND) trước khi nối tín hiệu.

**b) Trường hợp chân analog**

**c) Ví dụ**

Cảm biến khoảng cách xuất tín hiệu 5 V. Artix-7 chỉ hỗ trợ I/O đến 3,3 V, nên không được nối trực tiếp. Tín hiệu phải qua mạch chuyển mức từ 5 V xuống 3,3 V.

> **Cảnh báo.** Dải 0 – 1 V là của khối XADC, không phải của mọi chân analog trên board. Mỗi nhóm chân trên Arty có mạch phía trước khác nhau. Trước khi nối tín hiệu ngoài, phải tra dải điện áp cho phép trong tài liệu của board. Điện áp âm hoặc vượt mức có thể làm hỏng chip.

**Luyện nhanh.**

- a) Bank có VCCO = 3,3 V có xuất được chuẩn LVCMOS18 không?
- b) Tính mã XADC lý tưởng khi V_in = 0,25 V.
- c) Mã XADC bằng 3072 tương ứng điện áp bao nhiêu?

### 2.3.5 Bài tập

#### 2.3.5.1 Bài tập cơ bản

**Đề bài**

- a) Bộ nhớ 1024 từ, mỗi từ 32 bit cần bao nhiêu khối BRAM 36 Kb?
- b) Phép nhân có dấu 18 × 25 bit có vừa một DSP48E1 không?
- c) Tìm f_out khi f_in = 100 MHz, D = 1, M = 8, O = 16. Kiểm tra điều kiện của VCO.

**Gợi ý.** Xem Bảng 2.7, mục 2.3.2.3 và 2.3.3.3.

**Đáp số.** a) 1 · b) có · c) 50 MHz; f_VCO = 800 MHz, hợp lệ.

#### 2.3.5.2 Bài tập vận dụng

**Đề bài**

Với mỗi yêu cầu, tính số khối nhỏ nhất và nêu cấu hình.

- a) Bộ nhớ 8192 từ, mỗi từ 12 bit, dùng BRAM 36 Kb.
- b) Khung ảnh 640 × 480 điểm, mỗi điểm 8 bit, dùng BRAM 36 Kb. Tính tỷ lệ so với 135 khối của XC7A100T.
- c) Bộ lọc 128 hệ số, 20 triệu mẫu/giây, clock 200 MHz, dữ liệu và hệ số 16 bit. Tính số DSP.

**Gợi ý.** Với bộ nhớ, tính (2.7) cho hai đến ba cấu hình rồi so với cận dưới. Độ sâu 640 · 480 không phải lũy thừa của 2.

**Đáp số.** a) 3 khối · b) 75 khối, khoảng 55,6% · c) 13 DSP.

#### 2.3.5.3 Bài tập nâng cao

**Đề bài**

- a) Mạch của bài 2.3.5.2c tích lũy 128 tích 16 × 16 bit. Bộ tích lũy cần tối thiểu bao nhiêu bit? DSP48E1 có đủ không?
- b) Tìm bộ M, D, O để tạo 74,25 MHz từ 100 MHz với D = 1 và O là số nguyên. Nếu không có bộ đúng, tìm bộ cho sai lệch nhỏ hơn 0,1%.

**Gợi ý.** Ở câu b, M là bội của 0,125 và f_VCO nằm trong khoảng 600 – 1 200 MHz. Tính M = 0,7425 · O cho từng O.

**Đáp số.** a) 39 bit, đủ · b) không có bộ đúng; M = 11,875 và O = 16 cho 74,21875 MHz, lệch khoảng 0,04%.

### Củng cố bài 2.3

1. Khi nào nên chọn RAM phân tán thay cho Block RAM?
2. Vì sao dùng thanh ghi pipeline bên trong DSP giúp tăng tần số nhưng không làm tăng số flip-flop của slice?
3. Vì sao phải chờ `locked` bằng 1 trước khi cho mạch hoạt động?

---

## Bài 2.4 Tài nguyên XC7A100T

**Mục tiêu bài học**
- Đọc được mã của một chip 7-series.
- Tính tỷ lệ sử dụng và xác định loại tài nguyên giới hạn thiết kế.
- Chọn đúng tài liệu cho một câu hỏi kỹ thuật.

Các bài trước xem xét từng loại khối riêng lẻ. Bài này ghép chúng thành bức tranh của một con chip cụ thể và luyện kỹ năng ước lượng trước khi thiết kế.

**Câu hỏi khởi động.** Một thiết kế dùng 10% LUT nhưng 95% Block RAM. Thiết kế đó còn mở rộng được nhiều không?

### 2.4.1 Mã chip

Khi tạo project, Vivado yêu cầu chọn đúng một mã chip. Chọn sai vỏ chip thì vị trí chân sai. Chọn sai speed grade thì báo cáo timing không phản ánh chip thật.

#### 2.4.1.1 Cấu trúc của mã chip

**a) Các thành phần**

![Hình 2.21. Ý nghĩa các phần của mã XC7A100T-1CSG324C.](hinh/ma_chip.svg)

*Hình 2.21. Ý nghĩa các phần của mã XC7A100T-1CSG324C.*

**b) Cỡ chip**

Số trong phần cỡ chip gần với số ô logic tính bằng nghìn: XC7A100T có 101 440 ô logic [4]. **Ô logic** (logic cell) là đơn vị quy đổi để so sánh giữa các chip, không phải số LUT thật.

**c) Ví dụ**

Giải mã XC7A35T-2CPG236I:

1. XC7A: họ 7-series, dòng Artix-7.
2. 35T: khoảng 33 nghìn ô logic.
3. −2: speed grade −2.
4. CPG236: vỏ loại CPG, 236 chân.
5. I: cấp nhiệt độ công nghiệp.

#### 2.4.1.2 Speed grade

**a) Định nghĩa**

**Speed grade** cho biết mức tốc độ được bảo đảm của chip. Trong các mức −1, −2, −3 của Artix-7, −3 là nhanh nhất và −1 là chậm nhất [2]. Các chip có cùng cấu trúc logic; khác biệt nằm ở thông số thời gian.

**b) Ví dụ**

| Thông số [2] | −3 | −2 | −1 |
|---|---|---|---|
| Trễ LUT tối đa T_ILO | 0,10 ns | 0,11 ns | 0,13 ns |
| Trễ clock-to-Q tối đa của flip-flop T_CKO | 0,40 ns | 0,44 ns | 0,53 ns |

*Bảng 2.12. Thông số của ba speed grade ở điện áp 1,0 V.*

> **Lưu ý.** Cùng một thiết kế có thể đạt timing với −3 nhưng vi phạm với −1. Chọn nhầm speed grade cao hơn trong Vivado là lỗi khó phát hiện: báo cáo ghi đạt, nhưng chip thật không được bảo đảm hoạt động đúng.

#### 2.4.1.3 Cấp nhiệt độ

**a) Bảng cấp nhiệt độ**

| Ký hiệu | Tên | Khoảng nhiệt độ lõi chip T_j |
|---|---|---|
| C | Commercial | 0 °C đến +85 °C |
| E | Extended | 0 °C đến +100 °C |
| I | Industrial | −40 °C đến +100 °C |

*Bảng 2.13. Cấp nhiệt độ thường gặp [4].*

**b) Phân biệt nhiệt độ lõi và nhiệt độ môi trường**

T_j là nhiệt độ của lõi silicon, cao hơn nhiệt độ không khí xung quanh do chip tỏa nhiệt. XADC đo được nhiệt độ này (mục 2.3.4.3).

**c) Ví dụ**

Tủ điện ngoài trời có nhiệt độ không khí xuống đến −10 °C. Khi vừa cấp nguồn, lõi chip cũng ở khoảng −10 °C, thấp hơn giới hạn 0 °C của cấp C. Thiết bị này cần cấp I.

**Luyện nhanh.**

- a) Chip −1 và −2, chip nào nhanh hơn?
- b) Vỏ FGG484 có bao nhiêu chân?
- c) Mã Vivado của chip trên Arty là xc7a100tcsg324-1. Theo cách viết đó, mã Vivado của XC7A35T-1CPG236C là gì?

### 2.4.2 Tài nguyên và tỷ lệ sử dụng

Một thiết kế dùng 12 000 LUT, 18 000 flip-flop, 40 BRAM và 96 DSP. Các con số tuyệt đối chưa cho biết thiết kế này nhân lên được bao nhiêu lần trên chip.

#### 2.4.2.1 Bảng tài nguyên

**a) Số lượng**

| Tài nguyên | Số lượng | Dùng cho |
|---|---|---|
| Slice | 15 850 | Chứa LUT, flip-flop, CARRY4 |
| LUT6 | 63 400 | Logic, RAM phân tán, SRL |
| Flip-flop | 126 800 | Thanh ghi, trạng thái |
| RAM phân tán tối đa | 1 188 Kb | Bộ nhớ nhỏ, đọc bất đồng bộ |
| Block RAM 36 Kb | 135 (4 860 Kb) | Bộ đệm, bảng lớn |
| DSP48E1 | 240 | Nhân, tích lũy |
| CMT | 6 | Tạo clock |
| Chân I/O, vỏ CSG324 | 210 | Giao tiếp ngoài |

*Bảng 2.14. Tài nguyên của XC7A100T trong vỏ CSG324 [4]. Số LUT6 và flip-flop suy ra từ số slice.*

**b) Cách suy ra số LUT và flip-flop**

Mỗi slice có 4 LUT6 và 8 flip-flop: 15 850 · 4 = 63 400 và 15 850 · 8 = 126 800.

**c) Ví dụ**

Một mạch cần 70 000 flip-flop và 10 000 LUT. Chip có 126 800 flip-flop nên đủ chỗ. Nếu mạch cần 70 000 LUT, XC7A100T không đủ, vì chỉ có 63 400 LUT.

#### 2.4.2.2 Tỷ lệ sử dụng

**a) Công thức**

U = số dùng / số có · 100%  (2.12)

**b) Ví dụ**

Với thiết kế ở đầu mục 2.4.2:

| Tài nguyên | Dùng | Có | Tỷ lệ |
|---|---|---|---|
| LUT | 12 000 | 63 400 | 18,9% |
| Flip-flop | 18 000 | 126 800 | 14,2% |
| BRAM | 40 | 135 | 29,6% |
| DSP | 96 | 240 | **40,0%** |

*Bảng 2.15. Tỷ lệ sử dụng của thiết kế ví dụ.*

#### 2.4.2.3 Tài nguyên giới hạn

**a) Định nghĩa**

Mỗi loại tài nguyên có giới hạn riêng và không thay thế tự do cho nhau. **Tài nguyên giới hạn** là loại cạn trước, tức loại có tỷ lệ sử dụng cao nhất.

**b) Số bản sao tối đa**

Chỉ xét về số lượng tài nguyên, số bản sao tối đa của một khối là giá trị nhỏ nhất của ⌊số có / số dùng⌋ trên mọi loại.

**c) Ví dụ**

Trong Bảng 2.15, DSP là tài nguyên giới hạn. Số bản sao tối đa là ⌊240 / 96⌋ = 2. Muốn có bản sao thứ ba, cần giảm số DSP của mỗi bản, chẳng hạn bằng cách dùng lại DSP theo thời gian (mục 2.3.2.4).

#### 2.4.2.4 Mức dự trữ

**a) Lý do cần dự trữ**

Khi chip quá đầy, công cụ khó tìm chỗ đặt và đường dây tốt. Timing xấu đi và thời gian build tăng.

**b) Mức tham khảo**

Theo kinh nghiệm thực hành, nên giữ LUT dưới khoảng 70 – 80%. Đây không phải giới hạn chính thức của AMD.

**c) Ví dụ**

70% của 63 400 LUT là 44 380 LUT. Một khối dùng 12 000 LUT đặt được 3 bản trong mức này (36 000 LUT), nếu các tài nguyên khác cho phép.

**Luyện nhanh.**

- a) 60 DSP chiếm bao nhiêu phần trăm của XC7A100T?
- b) 27 BRAM 36 Kb chiếm bao nhiêu phần trăm?
- c) Một khối dùng 5 000 LUT và 50 BRAM. Đặt được tối đa mấy bản trên chip?

### 2.4.3 Tài liệu kỹ thuật của AMD

Một diễn đàn viết rằng BRAM của Artix-7 chạy được 500 MHz. Con số này có đúng với chip trên Arty không? Thông số cần được lấy từ tài liệu gốc, đúng chip và đúng điều kiện.

#### 2.4.3.1 Hai loại tài liệu chính

**a) Data sheet**

**DS** (data sheet) ghi thông số được bảo đảm: điện áp, thời gian, tần số tối đa, số lượng tài nguyên.

**b) User guide**

**UG** (user guide) giải thích cấu trúc và cách sử dụng.

**c) Ví dụ**

Câu hỏi "BRAM chạy tối đa bao nhiêu MHz" thuộc DS. Câu hỏi "thanh ghi đầu ra của BRAM hoạt động thế nào" thuộc UG.

#### 2.4.3.2 Danh mục tài liệu theo câu hỏi

**a) Bảng tra**

| Câu hỏi | Tài liệu |
|---|---|
| Chip có bao nhiêu tài nguyên, vỏ nào có bao nhiêu chân? | DS180 |
| Trễ, tần số tối đa, điện áp giới hạn? | DS181 |
| Nạp cấu hình, khởi động từ flash? | UG470 |
| Chuẩn I/O, bank? | UG471 |
| Clock, MMCM, PLL? | UG472 |
| Block RAM? | UG473 |
| LUT, slice, chuỗi nhớ? | UG474 |
| DSP48E1? | UG479 |
| XADC? | UG480 |
| Khối cơ bản như FDRE, và cách gọi trong mã? | UG953 |

*Bảng 2.16. Chọn tài liệu theo câu hỏi.*

**b) Ví dụ**

- "Artix-7 có bank I/O loại nào" và "vỏ CSG324 có bao nhiêu chân I/O" là câu hỏi về tổng quan dòng chip: DS180.
- "f_VCO được phép nằm trong khoảng nào" là câu hỏi về giới hạn: DS181. "Hệ số M, D, O có ý nghĩa gì" là câu hỏi về cách dùng: UG472.

#### 2.4.3.3 Quy trình tra cứu

**a) Các bước**

1. Chọn tài liệu theo Bảng 2.16.
2. Tìm mục hoặc bảng liên quan.
3. Đọc đúng cột speed grade và đúng dòng điều kiện.
4. Ghi lại số hiệu tài liệu, phiên bản và tên bảng.

**b) Ví dụ**

Kiểm tra thông tin "BRAM chạy 500 MHz":

1. Câu hỏi về tần số tối đa nên mở DS181.
2. Tìm bảng của Block RAM, dòng F_MAX_BRAM ở chế độ write first hoặc no change.
3. Đọc các cột ở 1,0 V: −3 là 509,68 MHz; −2 là 460,83 MHz; −1 là 388,20 MHz.
4. Kết luận: con số 500 MHz chỉ gần đúng với −3. Chip −1 trên Arty có giới hạn 388,20 MHz ở chế độ này, và thấp hơn ở một số chế độ khác.
5. Ghi nguồn: DS181, bản 1.27.1.

**c) Giới hạn của thông số**

Tần số trong data sheet là giới hạn của riêng từng khối. F_max của cả thiết kế thường thấp hơn, vì còn logic và dây dẫn giữa các khối.

> **Lưu ý.** Đọc nhầm cột speed grade là lỗi thường gặp nhất khi tra data sheet.

**Luyện nhanh.**

- a) Tài liệu nào cho biết điện áp lớn nhất được phép đặt vào chân I/O?
- b) Tài liệu nào mô tả cấu trúc bên trong của slice?
- c) Tài liệu nào hướng dẫn cách FPGA tự nạp từ flash?

### 2.4.4 Bài tập

#### 2.4.4.1 Bài tập cơ bản

**Đề bài**

Dùng trình tự trong hình dưới đây, xác định **loại** tài nguyên chính của từng mạch. Chưa cần tính số lượng.

![Hình 2.22. Trình tự xác định loại tài nguyên của một mạch.](hinh/quy_trinh_uoc_luong.svg)

*Hình 2.22. Trình tự xác định loại tài nguyên của một mạch.*

- a) Bộ đếm 32 bit.
- b) Bộ nhớ 8192 × 16.
- c) Phép nhân hai số có dấu 16 bit.
- d) Trễ 1 bit đi 20 chu kỳ, không reset.
- e) So sánh bằng hai số 6 bit.

**Gợi ý.** Đi lần lượt từ trái sang phải; một mạch có thể cần nhiều loại.

**Đáp số.** a) FF, LUT, CARRY4 · b) BRAM · c) DSP · d) SRL (LUT) · e) LUT.

#### 2.4.4.2 Bài tập vận dụng

**Đề bài**

Đây là sản phẩm của chương. Dự đoán tài nguyên của năm mạch sau **trước khi** xem đáp số.

- **M1.** Bộ đếm modulo 100 000 000 có reset, mỗi vòng đảo trạng thái một LED.
- **M2.** Làm trễ bus 16 bit đi 64 chu kỳ, không reset.
- **M3.** Bộ nhớ 2048 × 16, một cổng ghi và một cổng đọc đồng bộ.
- **M4.** Nhân – tích lũy hai số có dấu 16 bit, tổng rộng 40 bit, có reset đồng bộ.
- **M5.** Chọn một trong tám kênh 16 bit, đầu ra có thanh ghi.

Điền bảng và ghi lý do cho mỗi con số khác 0.

| Mạch | LUT | FF | CARRY4 | BRAM36 | DSP |
|---|---|---|---|---|---|
| M1 | | | | | |
| M2 | | | | | |
| M3 | | | | | |
| M4 | | | | | |
| M5 | | | | | |

**Gợi ý.** M1 dùng chân reset của flip-flop để đưa bộ đếm về 0, nên phần logic có thể nhỏ hơn cách tính theo mux.

**Đáp số.** M1: 28 FF, 7 CARRY4, LUT cỡ vài chục trở xuống; M2: 32 LUT, 0 FF; M3: 1 BRAM36; M4: 1 DSP; M5: 32 LUT cộng mux F7, 16 FF. Dự đoán lệch dưới 30% là đạt; điều quan trọng là đúng **loại** tài nguyên.

#### 2.4.4.3 Bài tập nâng cao

**Đề bài**

Dùng các mạch và số dự đoán của bài 2.4.4.2.

- a) M2 cần bao nhiêu flip-flop nếu thêm yêu cầu reset toàn bộ nội dung?
- b) M3 được đổi thành đọc bất đồng bộ. Còn dùng được Block RAM không? Vì sao?
- c) Một hệ thống gồm 20 bản M4, 10 bản M3 và 50 bản M5. Tính tỷ lệ LUT, FF, BRAM, DSP và chỉ ra tài nguyên có tỷ lệ cao nhất.

**Gợi ý.** Xem mục 2.2.3.4 và 2.3.1.5.

**Đáp số.** a) 1 024 FF · b) không · c) DSP cao nhất, khoảng 8,3%.

### Củng cố bài 2.4

1. Vì sao không được chọn speed grade −3 trong Vivado cho chip −1 để "đạt timing"?
2. Thiết kế dùng 10% LUT và 95% BRAM. Nêu hai hướng để mở rộng tiếp.
3. Vì sao F_max của thiết kế thường thấp hơn tần số tối đa của BRAM và DSP trong data sheet?

---

## Tổng kết chương

| Chủ đề | Nội dung cốt lõi |
|---|---|
| Ý tưởng FPGA | Chức năng nằm trong bit cấu hình; 7-series mất cấu hình khi tắt nguồn |
| Chọn nền tảng | Dựa trên tốc độ dữ liệu, độ trễ, sản lượng, khả năng thay đổi |
| LUT6 | Mọi hàm tối đa 6 biến tốn 1 LUT; n biến cần ít nhất ⌈(n − 1) / 5⌉ LUT |
| Slice | 4 LUT, 8 phần tử nhớ, CARRY4; dùng chung tập điều khiển |
| LUT làm bộ nhớ | Chỉ ở SLICEM: RAM 64 × 1 đọc bất đồng bộ, SRL tới 32 chu kỳ |
| Block RAM | 36 Kb, đọc đồng bộ, dữ liệu trễ một chu kỳ |
| DSP48E1 | Nhân có dấu 25 × 18, tích lũy 48 bit |
| Clock | f_out = f_in · M / (D · O); giữ VCO trong khoảng cho phép; dùng BUFG |
| I/O | Một bank dùng chung VCCO; XADC nhận 0 – 1 V ở chế độ đơn cực |
| Ước lượng | Tài nguyên có tỷ lệ cao nhất giới hạn thiết kế |

### Thuật ngữ

| Tiếng Việt | Tiếng Anh | Mục |
|---|---|---|
| Bộ nhớ cấu hình, dòng bit cấu hình | configuration memory, bitstream | 2.1.1.2, 2.1.1.4 |
| Mạng định tuyến | routing | 2.1.1.1, 2.1.1.3 |
| Tổng hợp, đặt, đi dây | synthesis, placement, routing | 2.1.3.1 |
| Danh sách khối và kết nối | netlist | 2.1.3.1 |
| Khối logic cấu hình được | configurable logic block (CLB) | 2.2 |
| Tập điều khiển | control set | 2.2.2.3 |
| RAM phân tán | distributed RAM | 2.2.3.2 |
| Bộ cộng trước | pre-adder | 2.3.2.1 |
| Nhân – tích lũy | multiply-accumulate (MAC) | 2.3.2.2 |
| Khối quản lý clock | clock management tile (CMT) | 2.3.3.2 |
| Tỷ lệ sử dụng | utilization | 2.4.2.2 |

## Đánh giá

### Câu hỏi cuối chương

Làm trong 45 phút. Được dùng Bảng 2.7 và Bảng 2.14. Mỗi câu 1 điểm.

1. Vì sao board dùng FPGA 7-series cần bộ nhớ flash nếu muốn hoạt động độc lập với máy tính?
2. Tính cận dưới số LUT cho hàm AND 16 đầu vào và mô tả một cách ghép.
3. Bộ cộng 32 bit cần bao nhiêu LUT và CARRY4?
4. Chọn loại bộ nhớ và tính số khối cho: (i) 64 × 8, một cổng, đọc bất đồng bộ; (ii) 8192 × 16, đọc đồng bộ.
5. Bộ lọc 96 hệ số, 5 triệu mẫu/giây, clock 100 MHz cần ít nhất bao nhiêu DSP?
6. Tìm một bộ M, D, O để tạo 50 MHz từ 100 MHz với chip −1.
7. Địa chỉ 7 được đưa vào BRAM ở chu kỳ 3. Mạch đọc đầu ra ngay trong chu kỳ 3 thì nhận được gì?
8. Một bank có VCCO = 3,3 V. Có thể đặt đầu ra LVCMOS18 vào bank này không? Vì sao?
9. Giải mã XC7A100T-2FGG484I.
10. Thiết kế dùng 31 700 LUT, 25 360 FF, 108 BRAM36 và 24 DSP. Tính bốn tỷ lệ trên XC7A100T và chỉ ra tài nguyên giới hạn.

### Đối chiếu mục tiêu

| Mục tiêu | Bài tập | Câu hỏi |
|---|---|---|
| 1. Nguyên lý FPGA | 2.1.4.1 | 1 |
| 2. Chọn nền tảng | 2.1.4 | 5 |
| 3. LUT, FF, CARRY4 | 2.2.4, 2.4.4 | 2, 3 |
| 4. BRAM và DSP | 2.3.5, 2.4.4 | 4, 5, 7 |
| 5. MMCM và I/O | 2.3.5.1, 2.3.5.3 | 6, 8 |
| 6. Mã chip, tra cứu | Luyện nhanh 2.4.1, 2.4.3 | 9, 10 |

### Điều kiện qua chương

- [ ] Đạt ít nhất 8/10 câu hỏi cuối chương.
- [ ] Hoàn thành bảng dự đoán của bài tập 2.4.4.2, đúng loại tài nguyên cho cả năm mạch.
- [ ] Chọn một mạch bất kỳ của chương 1 và giải thích mạch đó chiếm LUT, FF, BRAM hay DSP, không nhìn tài liệu.

Lời giải và đáp án: `loi_giai/C02.md`.

## Tài liệu tham khảo

1. AMD, *7 Series FPGAs Configurable Logic Block User Guide* (UG474), bản 1.9: các mục CLB Overview, Look-Up Table, Slice Description, Storage Elements, Multiplexers, Distributed RAM, Shift Registers, Carry Logic. <https://docs.amd.com/go/en-US/ug474_7Series_CLB>
2. AMD, *Artix 7 FPGAs Data Sheet: DC and AC Switching Characteristics* (DS181), bản 1.27.1: các bảng về CLB, Block RAM, DSP48E1, clock toàn cục, MMCM và XADC. <https://docs.amd.com/v/u/en-US/ds181_Artix_7_Data_Sheet>
3. AMD, *Vivado Design Suite 7 Series FPGA Libraries Guide* (UG953), bản 2026.2: mục FDRE. <https://docs.amd.com/r/en-US/ug953-vivado-7series-libraries/FDRE>
4. AMD, *7 Series FPGAs Data Sheet: Overview* (DS180), bản 2.6.1: các bảng Artix-7, mục Block RAM, Input/Output, XADC, Ordering Information. <https://docs.amd.com/v/u/en-US/ds180_7Series_Overview>
5. AMD, *7 Series FPGAs Memory Resources User Guide* (UG473), bản 1.14: chương 1, Block RAM Resources. <https://docs.amd.com/go/en-US/ug473_7Series_Memory_Resources>
6. AMD, *7 Series FPGAs Clocking Resources User Guide* (UG472), bản 1.14: các mục về clock toàn cục, vùng clock và MMCM. <https://docs.amd.com/go/en-US/ug472_7Series_Clocking>
7. AMD, *7 Series DSP48E1 Slice User Guide* (UG479), bản 1.10 (đọc thêm). <https://docs.amd.com/go/en-US/ug479_7Series_DSP48E1>

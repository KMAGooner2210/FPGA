# Quy ước biên soạn giáo trình

Bản 4, ngày 02/01/2027. Bài mẫu: [bài 1.1](phan_1_nhap_mon/chuong_01_nen_tang_mach_so/bai_1_1_he_dem_va_so_nhi_phan.md).

## 1. Nguyên tắc sư phạm

| Nguyên tắc | Cách áp dụng trong giáo trình | Cơ sở |
|---|---|---|
| Bắt đầu từ vấn đề | Đoạn dẫn nhập của mỗi đề mục nêu một tình huống kỹ thuật cần giải quyết | Merrill [1] |
| Gợi lại, minh họa, luyện tập, vận dụng | Trình tự của bài học: kiến thức cũ → lý thuyết và code → bài tập, lab → sản phẩm chương | Merrill [1] |
| Ví dụ giải mẫu trước, tự giải sau | Mỗi lý thuyết có một ví dụ giải từng bước; bài tập đi sau ví dụ | Hiệu ứng ví dụ giải mẫu [2] |
| Giảm dần trợ giúp | Lab ở phần đầu hướng dẫn từng bước, phần cuối chỉ nêu yêu cầu (mục 5.3) | Hiệu ứng đảo chiều theo trình độ [3] |
| Dự đoán trước khi chạy | Đề mục code yêu cầu dự đoán dạng sóng và tài nguyên trước khi mô phỏng, tổng hợp | PRIMM [4] |
| Mục tiêu đo được | Mục tiêu dùng động từ kiểm tra được, không dùng "hiểu", "nắm được" | Thang Bloom sửa đổi [5] |

Các nguyên tắc này là định hướng thiết kế. PRIMM chủ yếu được nghiên cứu với học sinh 11–14 tuổi học lập trình; áp dụng cho HDL là lựa chọn của giáo trình.

**Đối chiếu quy định.** Thông tư 35/2021/TT-BGDĐT, Điều 4, yêu cầu giáo trình đại học đáp ứng chuẩn đầu ra, cân đối lý thuyết với thực hành và ghi rõ nguồn trích dẫn; cấu trúc cụ thể do cơ sở đào tạo quy định. Quy ước này theo ba yêu cầu đó. Theo trang luatvietnam.vn, thông tư đã được thay thế bởi Thông tư 54/2026/TT-BGDĐT; cần tra văn bản chính thức nếu dùng giáo trình trong trường đại học.

## 2. Hệ thống đề mục

| Cấp | Dạng | Ví dụ |
|---|---|---|
| Phần | thư mục `phan_X_ten/` | `phan_1_nhap_mon/` |
| Chương | thư mục `chuong_XX_ten/`, có `README.md` | `chuong_01_nen_tang_mach_so/` |
| Bài | một file `bai_x_y_ten.md`, tiêu đề `#` | `bai_1_1_he_dem_va_so_nhi_phan.md` |
| Đề mục | `## x.y.z` | `## 1.1.4 Phép cộng và phép trừ nhị phân` |
| Mục | `### x.y.z.t` | `### 1.1.4.4 Cờ tràn V` |
| Tiểu mục | in đậm, đánh chữ cái | **a) Nguyên nhân tràn** |

Mỗi thư mục chương gồm:

```
chuong_XX_ten/
├── README.md        giới thiệu, mục tiêu, danh sách bài
├── bai_x_y_ten.md   mỗi bài một file
├── loi_giai/        lời giải, mỗi bài một file
├── hinh/            hình SVG và script vẽ hình
└── lab/             mã nguồn của bài thực hành mô phỏng
```

- Tiêu đề ở mọi cấp là **cụm danh từ** gọi đúng tên nội dung. Không dùng nhãn chung như "Đặt vấn đề", "Nguyên lý", "Phát biểu".
- Mỗi bài có tối đa 7 đề mục, mỗi đề mục có 3 – 6 mục, mỗi mục có 2 – 4 tiểu mục.
- Đề mục cuối của bài luôn là **Bài tập**; đề mục thực hành, nếu có, đứng ngay trước.
- Nhãn `[LT]`, `[CODE]`, `[LAB]`, `[BT]` chỉ dùng trong đề cương.

## 3. Khung chương

1. **Giới thiệu:** vị trí của chương trong giáo trình, thời lượng, kiến thức cần có, sản phẩm.
2. **Mục tiêu:** 3 – 6 mục tiêu theo mẫu "Sau chương này, người học có thể + động từ + đối tượng + điều kiện hoặc mức đạt".
3. **Các bài học.**
4. **Tổng kết:** sơ đồ hoặc bảng kiến thức cốt lõi, không quá một trang.
5. **Đánh giá:** 10 câu hỏi và điều kiện qua chương. Mỗi mục tiêu có ít nhất một câu hỏi, bài tập hoặc lab kiểm tra.
6. **Tài liệu tham khảo.**

## 4. Khung bài

- **Mở đầu:** 2 – 4 mục tiêu của bài và một câu hỏi gợi lại kiến thức đã học.
- **Nội dung:** các đề mục theo nhãn.
- **Củng cố:** 3 câu hỏi ngắn, trong đó ít nhất một câu hỏi "vì sao". Đáp án ở `loi_giai/`.

**Động từ dùng cho mục tiêu:**

| Mức | Động từ |
|---|---|
| Nhớ | nêu, liệt kê, nhận biết |
| Hiểu | giải thích, phân loại, mô tả |
| Vận dụng | tính, viết, sử dụng, mô phỏng |
| Phân tích | so sánh, xác định nguyên nhân, đọc báo cáo |
| Đánh giá | lựa chọn và biện luận, thẩm định |
| Sáng tạo | thiết kế, xây dựng, tích hợp |

## 5. Khuôn nội dung theo nhãn

### 5.1 `[LT]` Lý thuyết

*Mục đích: người học giải thích được nguyên lý và áp dụng được quy tắc vào một trường hợp cụ thể.*

**Cấp x.y.z** gồm: một đoạn dẫn nhập ngắn nêu tình huống cụ thể; các mục x.y.z.t; và ba câu **Luyện nhanh** ở cuối, có đáp án ở `loi_giai/`.

**Cấp x.y.z.t** dạy đúng một ý. Nội dung chính tùy loại kiến thức:

| Loại mục | Nội dung chính, theo thứ tự |
|---|---|
| Khái niệm | Định nghĩa → Đặc điểm → Ký hiệu → Ví dụ |
| Phương pháp | Cơ sở → Các bước thực hiện → Ví dụ → Kiểm tra kết quả |
| Công thức, quy tắc | Nguyên nhân hoặc cơ sở → Công thức → Điều kiện áp dụng → Ví dụ |
| So sánh, phân loại | Tiêu chí → Bảng so sánh → Trường hợp sử dụng → Ví dụ |
| Mạch | Chức năng → Sơ đồ → Nguyên lý hoạt động → Bảng sự thật hoặc dạng sóng → Ứng dụng |

Tên các tiểu mục thay đổi theo nội dung; bảng trên chỉ là trình tự, không phải tên bắt buộc. Mỗi mục phải có đủ ba phần: **kiến thức** cần nhớ, **giải thích** vì sao đúng, và **ví dụ** cụ thể.

Khi cần, thêm **Lưu ý** về lỗi thường gặp hoặc **Liên hệ FPGA**. Ưu tiên hình SVG và dạng sóng; chỉ dùng bảng khi cần tra cứu hoặc so sánh.

Không dùng kiến thức của mục sau. Chi tiết về chip hoặc công cụ chưa học chỉ được nhắc ngắn, kèm số chương sẽ trình bày.

### 5.2 `[CODE]` Thiết kế và phân tích mã nguồn

*Mục đích: người học đi được từ yêu cầu đến phần cứng, rồi đến mã nguồn, và chứng minh được mã đúng.*

| Mục con | Nội dung bắt buộc | Đạt khi |
|---|---|---|
| **Yêu cầu** | Chức năng, bảng tín hiệu vào/ra, độ trễ, giả thiết về đầu vào | Người khác viết được testbench chỉ từ mục này |
| **Thiết kế** | Sơ đồ khối hoặc sơ đồ trạng thái; dự đoán số FF, LUT, BRAM, DSP | Vẽ phần cứng trước, viết mã sau |
| **Mã nguồn** | Module đầy đủ; giải thích theo khối chức năng, không diễn lại từng dòng | Qua lint, không cảnh báo |
| **Kiểm chứng** | Câu hỏi dự đoán; dạng sóng hoặc bảng giá trị; kết quả mô phỏng và tổng hợp thật | Có đối chiếu dự đoán với kết quả |
| **Lưu ý và biến đổi** | Giới hạn, sai lầm thường gặp; một yêu cầu sửa đổi để người học tự làm | Yêu cầu sửa đổi có tiêu chí kiểm tra |

Đề mục `[CODE]` về phần mềm C, Python, Tcl thay sơ đồ mạch bằng lưu đồ hoặc bảng thanh ghi, và thay dự đoán tài nguyên bằng dự đoán kết quả chạy.

### 5.3 `[LAB]` Thực hành

*Mục đích: người học tạo ra một kết quả đo được trên board hoặc trong mô phỏng và giải thích được kết quả đó.*

| Mục con | Nội dung bắt buộc | Đạt khi |
|---|---|---|
| **Mục đích và yêu cầu** | Kỹ năng rèn luyện; yêu cầu kỹ thuật; thời lượng | Yêu cầu đo hoặc đếm được |
| **Chuẩn bị** | Thiết bị, phần mềm, file; câu hỏi trả lời trước khi làm; lưu ý an toàn điện nếu có | Làm xong trước khi mở Vivado |
| **Tiến hành** | Các bước đánh số; mỗi bước gồm thao tác và kết quả phải quan sát được | Biết ngay bước nào sai |
| **Nghiệm thu** | Bảng: nội dung kiểm tra, cách kiểm tra, kết quả đạt | Hai người chấm cho cùng kết luận |
| **Phân tích và mở rộng** | Câu hỏi về nguyên nhân; so sánh dự đoán với số đo; một phần nâng cao | Không trả lời được nếu chỉ làm theo các bước |

**Mức trợ giúp giảm dần:**

| Phần | Giáo trình cung cấp |
|---|---|
| 1 – 2 | Hướng dẫn từng bước, khung mã và testbench |
| 3 – 4 | Giao diện module, yêu cầu và tiêu chí nghiệm thu |
| 5 – 6 | Hướng dẫn đầy đủ khi gặp công cụ mới, sau đó chỉ nêu yêu cầu |
| 7 | Chỉ có yêu cầu hệ thống |

### 5.4 `[BT]` Bài tập

*Mục đích: người học tự vận dụng kiến thức của bài và tự đánh giá được kết quả.*

Đề mục Bài tập chia thành ba mục: **Bài tập cơ bản** (áp dụng trực tiếp), **Bài tập vận dụng** (kết hợp nhiều kiến thức), **Bài tập nâng cao** (thiết kế, biện luận hoặc tìm lỗi). Mỗi mục gồm:

| Phần | Nội dung bắt buộc | Đạt khi |
|---|---|---|
| **Đề bài** | Dữ kiện có đơn vị; các yêu cầu a, b, c đi từ dễ đến khó | Đủ dữ kiện, chỉ có một cách hiểu |
| **Gợi ý** | Hướng tiếp cận hoặc số hiệu mục cần xem lại, không chứa đáp số | Giúp bắt đầu, không làm thay |
| **Đáp số** | Đáp số hoặc tiêu chí để người học tự chấm | Biết đúng hay sai mà chưa cần xem lời giải |

- **Lời giải** đặt tại `loi_giai/bai_x_y.md` trong thư mục chương, gồm: phân tích đề, lời giải từng bước, kiểm tra lại kết quả, sai lầm thường gặp.

## 6. Văn phong

1. **Khách quan, trực tiếp.** Gọi người đọc là "người học" ở phần mô tả; dùng câu mệnh lệnh ở lab và bài tập ("Mở...", "Tính..."). Không dùng "tôi", "bạn", "chúng ta".
2. **Mỗi câu một ý.** Câu nên dưới 30 từ. Mỗi đoạn mở đầu bằng ý chính.
3. **Định nghĩa trước khi dùng.** Thuật ngữ ghi tiếng Việt kèm tiếng Anh ở lần đầu, ví dụ: thời gian thiết lập (setup time). Sau đó dùng thống nhất một cách gọi.
4. **Giữ nguyên tiếng Anh** với thuật ngữ thông dụng trong nghề: flip-flop, pipeline, testbench, slack, bitstream. Không dịch tên lệnh, tên tín hiệu.
5. **Phân biệt mức chắc chắn.** "Phải" cho yêu cầu bắt buộc, "nên" cho khuyến nghị, "có thể" cho lựa chọn hoặc khả năng.
6. **Không dùng** khẩu ngữ, từ cảm thán, lời quảng cáo và các từ mơ hồ như "rất nhanh", "khá lớn" khi có thể ghi số.

| Không nên | Nên |
|---|---|
| Hiểu về FIFO | Thiết kế FIFO đồng bộ và kiểm chứng tại biên đầy, rỗng |
| Mạch này chạy rất nhanh | Mạch đạt 212 MHz sau implementation (số minh họa) |
| Chúng ta thấy tín hiệu bị trễ một chút | Tín hiệu `o_data` trễ 2 chu kỳ so với `i_data` |
| Đừng bao giờ dùng latch | Thiết kế trong giáo trình không dùng latch, vì phân tích timing phức tạp hơn |

## 7. Trình bày

- **Số và đơn vị:** dấu phẩy thập phân, có khoảng trắng trước đơn vị: 3,2 ns; 100 MHz. Trong mã nguồn dùng dấu chấm.
- **Ký hiệu:** t_cq (clock-to-Q), t_su (setup), t_h (hold), T (chu kỳ), F_max. Dùng thống nhất trong toàn giáo trình.
- **Hình và bảng:** đánh số theo chương (Hình 6.2, Bảng 6.1), có chú thích và được nhắc tới trong bài.
- **Công thức:** đánh số theo chương (6.1); giải thích mọi ký hiệu ngay sau công thức.
- **Khối ghi chú:** chỉ dùng ba loại: **Lưu ý** (dễ sai), **Cảnh báo** (có thể hỏng thiết bị hoặc mất dữ liệu), **Mở rộng** (có thể bỏ qua).
- **Trích dẫn:** đánh số [n], ghi tên tài liệu, phiên bản và mục. Thông số linh kiện phải dẫn datasheet hoặc user guide.
- **Nguồn gốc số liệu:** ghi rõ là số đo, số từ tài liệu hay **số minh họa**.

## 8. Mã nguồn

- Lab mô phỏng đặt trong `lab/<tên>/` của chương, gồm `rtl/`, `tb/`, `scripts/`. Bài chạy trên board đặt trong `projects/NN_ten_bai/`. Một file một module.
- Clock `clk`; reset đồng bộ mức cao `rst`; đầu vào `i_`, đầu ra `o_`; thanh ghi lưu trễ có hậu tố `_q`.
- Mỗi thiết kế ghi trạng thái: **đã lint**, **đã mô phỏng**, **đã tổng hợp**, **đã chạy trên board**. Bước chưa làm phải ghi là chưa.

## 9. Kiểm tra trước khi hoàn thành một chương

- [ ] Mỗi mục tiêu có hoạt động đánh giá tương ứng
- [ ] Mỗi mục x.y.z.t đủ kiến thức, giải thích và ví dụ; tiêu đề là cụm danh từ
- [ ] Mọi công thức nêu ký hiệu, đơn vị và điều kiện áp dụng
- [ ] Mọi ví dụ và đáp số đã được tính lại độc lập
- [ ] Mọi mã nguồn đã lint, mô phỏng; trạng thái ghi đúng thực tế
- [ ] Thông số linh kiện có nguồn; số minh họa được ghi rõ
- [ ] Thuật ngữ thống nhất và được định nghĩa ở lần dùng đầu
- [ ] Không có kiến thức dùng trước khi được dạy

## Tài liệu tham khảo

1. M. D. Merrill, "First Principles of Instruction", *Educational Technology Research and Development*, 2002. Tóm tắt: <https://en.wikipedia.org/wiki/First_Principles_of_Instruction>
2. Hiệu ứng ví dụ giải mẫu: <https://en.wikipedia.org/wiki/Worked-example_effect>
3. Hiệu ứng đảo chiều theo trình độ: <https://en.wikipedia.org/wiki/Expertise_reversal_effect>
4. S. Sentance, J. Waite, M. Kallia, nghiên cứu về PRIMM, *Computer Science Education*, 2019. Tóm tắt: <https://static.raspberrypi.org/files/curriculum/quickreads/11-Pedagogy_Summary_PRIMM_V4_2023.pdf>
5. Michigan Technological University, "Creating measurable and observable learning objectives": <https://www.mtu.edu/cfe/teaching/course-design/learning-objectives/>
6. Thông tư 35/2021/TT-BGDĐT: <https://luatvietnam.vn/giao-duc/thong-tu-35-2021-tt-bgddt-bo-giao-duc-va-dao-tao-215355-d1.html>

Với [1] – [5], bản quy ước này dựa trên các bản tóm tắt tìm được, chưa đối chiếu toàn văn bài báo gốc.

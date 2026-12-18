---
name: ent-jsc-incorporation
description: >-
  Kích hoạt khi: Có từ 3 cổ đông sáng lập trở lên muốn thành lập Công ty Cổ phần để huy động vốn linh hoạt. Hướng dẫn thiết kế cơ cấu cổ đông sáng lập, phân loại cổ phần phổ thông và ưu đãi, soạn thảo Điều lệ và hoàn thiện hồ sơ thành lập Công ty Cổ phần theo Luật Doanh nghiệp. Đầu ra: Giấy đề nghị đăng ký doanh nghiệp và Danh sách cổ đông sáng lập.
---

# Thành lập Công ty Cổ phần

> **Nhóm chuyên môn:** Pháp lý Doanh nghiệp & Đăng ký Kinh doanh | **Repository:** `vbc-official/ent-jsc-incorporation`

## 1. Khi nào kích hoạt
- Có từ 3 cổ đông sáng lập trở lên muốn thành lập Công ty Cổ phần để huy động vốn linh hoạt.
- Cần tư vấn cơ cấu cổ phần phổ thông, cổ phần ưu đãi biểu quyết hoặc cổ phần ưu đãi cổ tức khi mới thành lập.
- Cần soạn bộ hồ sơ thành lập Công ty Cổ phần nộp cho Sở Tài chính / Phòng Đăng ký kinh doanh.

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
- Luật Doanh nghiệp số 59/2020/QH14 (Chương V về Công ty Cổ phần, từ Điều 111 đến Điều 176).
- Nghị định hướng dẫn về đăng ký doanh nghiệp hiện hành.
- Quyết định 27/2018/QĐ-TTg về Hệ thống ngành kinh tế Việt Nam.

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Thông tin Cổ đông sáng lập** | Tối thiểu 03 cá nhân hoặc tổ chức; cung cấp giấy tờ pháp lý, số lượng cổ phần đăng ký mua và loại cổ phần. |
| **Vốn điều lệ & Mệnh giá cổ phần** | Tổng vốn điều lệ dự kiến, mệnh giá mỗi cổ phần (mặc định 10.000 VNĐ/cổ phần nếu Điều lệ không quy định khác) và tổng số cổ phần. |
| **Mô hình quản trị** | Lựa chọn mô hình điểm a (có Ban kiểm soát) hoặc điểm b (không có Ban kiểm soát, có Ủy ban kiểm toán) tại Điều 137 Luật Doanh nghiệp. |
| **Tên, trụ sở và ngành nghề** | Tên công ty dự kiến, địa chỉ trụ sở hợp lệ, danh sách mã ngành VSIC cấp 4 và Người đại diện theo pháp luật. |

## 4. Quy trình thực hiện từng bước
### Bước 1: Kiểm tra điều kiện cổ đông sáng lập và cấu trúc vốn
  - Đảm bảo có ít nhất 03 cổ đông sáng lập cùng nắm giữ ít nhất 20% tổng số cổ phần phổ thông được quyền chào bán tại thời điểm đăng ký.
  - Tính toán chính xác số lượng cổ phần, mệnh giá và giá trị tương ứng bằng VNĐ.

### Bước 2: Lựa chọn mô hình quản trị và soạn Điều lệ Công ty Cổ phần
  - Xác định mô hình tổ chức quản lý (ĐHĐCĐ, HĐQT, Giám đốc/TGĐ và Ban kiểm soát hoặc thành viên độc lập HĐQT).
  - Soạn thảo Điều lệ Công ty Cổ phần quy định rõ quyền hạn của ĐHĐCĐ, HĐQT và hạn chế chuyển nhượng của cổ đông sáng lập trong 3 năm đầu.

### Bước 3: Hoàn thiện biểu mẫu hồ sơ đăng ký doanh nghiệp
  - Lập Giấy đề nghị đăng ký doanh nghiệp Công ty Cổ phần và Danh sách cổ đông sáng lập.
  - Lập Danh sách cổ đông là nhà đầu tư nước ngoài (nếu có) và văn bản ủy quyền thực hiện thủ tục.

### Bước 4: Nộp hồ sơ trực tuyến và nhận Giấy chứng nhận ĐKDN
  - Kê khai và đính kèm bản scan đầy đủ chữ ký trên Cổng thông tin quốc gia về đăng ký doanh nghiệp.
  - Nhận kết quả và kiểm tra thông tin trên Giấy chứng nhận ĐKDN.

### Bước 5: Thiết lập Sổ đăng ký cổ đông và nghĩa vụ thanh toán cổ phần
  - Thanh toán đủ số cổ phần đã đăng ký mua trong vòng 90 ngày kể từ ngày được cấp Giấy chứng nhận ĐKDN.
  - Lập Sổ đăng ký cổ đông, phát hành cổ phiếu/giấy chứng nhận sở hữu cổ phần và hoàn tất khai thuế ban đầu.

## 5. Công thức & Quy tắc kiểm soát
- Công thức vốn điều lệ: Vốn điều lệ = Tổng số cổ phần đã bán x Mệnh giá cổ phần (thông thường 10.000 VNĐ).
- Tỷ lệ tối thiểu của cổ đông sáng lập: Phải cùng nhau đăng ký mua ít nhất 20% tổng số cổ phần phổ thông được quyền chào bán khi đăng ký thành lập.
- Hạn chế chuyển nhượng: Trong 03 năm đầu kể từ ngày cấp ĐKDN, cổ phần phổ thông của cổ đông sáng lập chỉ được chuyển nhượng cho người không phải cổ đông sáng lập nếu được ĐHĐCĐ chấp thuận.

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Quên điều kiện tối thiểu 03 cổ đông khi thành lập hoặc nhầm lẫn giữa cổ đông sáng lập và cổ đông phổ thông.
- [!] Không tách bạch cổ phần phổ thông và cổ phần ưu đãi biểu quyết khi khai trên Giấy đề nghị.
- [!] Chưa lập Sổ đăng ký cổ đông và không tổ chức họp HĐQT bầu Chủ tịch HĐQT ngay sau khi thành lập.

### Checklist đầu ra bắt buộc
- [ ] Giấy đề nghị đăng ký doanh nghiệp và Danh sách cổ đông sáng lập.
- [ ] Điều lệ Công ty Cổ phần hoàn chỉnh theo mô hình quản trị đã chọn.
- [ ] Biên bản họp HĐQT đầu tiên bầu Chủ tịch HĐQT và bổ nhiệm Giám đốc/Tổng giám đốc.
- [ ] Mẫu Sổ đăng ký cổ đông và Giấy chứng nhận sở hữu cổ phần.

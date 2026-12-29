# Chiến lược tăng trưởng fanpage Nhóc Lém Lỉnh

Lập ngày 29/12/2026 từ số liệu thật của trang và một đêm nghiên cứu nhiều hướng có phản biện chéo. Đây là tài liệu gốc cho đợt thử 20 ngày (29/12/2026 đến 17/1/2027, mục tiêu +100.000 lượt xem và +500 follow, không quảng cáo, không chi tiền) và cho giai đoạn sau đó.

## Đọc gì trước

| File | Nội dung | Ai dùng |
|---|---|---|
| `ke-hoach-tang-truong.md` | Kết luận, 7 quyết định cần chủ trang trả lời, kế hoạch từng ngày, quy tắc quyết định, chính sách và rủi ro, phụ lục số liệu | Chủ trang đọc mục 1; trợ lý dùng cả file |
| `kich-ban-va-prompt.md` | Biên tập ngân hàng ý tưởng, Top 25, 12 clip đầu kèm prompt tiếng Anh và caption, 3 series, lịch mùa vụ đến Tết, phong cách nhà | Trợ lý khi tạo clip; chủ trang khi duyệt ý |
| `quyet-dinh-va-nhat-ky.md` | Quyết định chủ trang đã chốt và những điều đã kiểm tận tay, mục mới nhất ở trên cùng | Trợ lý đọc đầu mỗi phiên |
| `ghi-chu/` | Ghi chú nghiên cứu gốc (phần lớn bằng tiếng Anh) và mã mô phỏng KPI | Tra cứu khi cần nguồn hoặc chạy lại dự báo |

## Sơ đồ `ghi-chu/`

| File | Chủ đề |
|---|---|
| `00_boi_canh.md`, `00b_bo_sung_du_lieu.md` | Số liệu gốc của trang, ràng buộc của chủ trang, kiểm tra người theo dõi và người chưa theo dõi |
| `01b_thuat_toan_reels.md`, `01_thuat_toan_reels.md` | Cách Facebook đếm lượt xem và xếp hạng Reels năm 2026. Bản `01` là bản nghiên cứu độc lập thứ hai, xong sau khi báo cáo đã viết; kết luận chính trùng nhau |
| `02_chuyen_doi_follow.md` | Đòn bẩy miễn phí để đổi người xem thành follow |
| `03_thi_truong_viet_nam.md` | Thị trường Việt Nam, chủ đề phụ huynh hay chia sẻ, lịch mùa vụ |
| `04_kich_cam_va_y_tuong.md` | Nguyên tắc hài không lời và 74 ý tưởng ban đầu (đã được `kich-ban-va-prompt.md` thay) |
| `05b_san_xuat_mien_phi.md` | Google Flow và các công cụ miễn phí, luật viết prompt, hậu kỳ |
| `06_dinh_dang_va_moc_so_sanh.md` | Định dạng ngoài video, mốc so sánh, thiết kế thí nghiệm |
| `07b_chinh_sach_va_rui_ro.md`, `07_chinh_sach_va_rui_ro.md` | Nhãn AI của Meta, luật Việt Nam, trẻ em trên màn hình, điều khoản công cụ. Bản `07` xong sau khi báo cáo đã viết và bổ sung: Graph API v27 có thể gắn nhãn AI khi sửa bài đã đăng, Meta không đọc dấu SynthID của Google, các mẫu trả lời khi người xem hỏi có phải AI không |
| `08_kiem_chung.md` | Kiểm chứng lại 16 nhận định quan trọng nhất |
| `09_phan_bien_va_ke_hoach_kpi.md`, `09_mo_phong_kpi.py` | Phản biện, mô phỏng xác suất đạt KPI, lịch vận hành, quy tắc quyết định |
| `11_phan_bien_huong_khac.md` | Phản biện hướng clip câm và các hướng thay thế |
| `12_phan_tich_nhom.md` | Đo sáu nhóm Facebook ngày 29/12: loại bài nào được thích và bình luận nhiều, nhóm nào đáng đăng |

## Lưu ý khi dùng

- Khi các file mâu thuẫn: `00` và `00b` đứng trên, rồi tới `08`, `09`, `kich-ban-va-prompt.md`, `11`, cuối cùng mới tới các ghi chú vòng một.
- Phần lớn nguồn bên ngoài được đọc qua trích đoạn kết quả tìm kiếm, chưa mở trang gốc. Những điểm quan trọng đã được kiểm lại ở `08_kiem_chung.md`; con số nào còn ghi "chưa kiểm chứng" thì phải thử tay trước khi dựa vào.
- Prompt và ý tưởng chưa chạy thử trong Flow, trừ clip "Ba ngủ gật".
- Repo này công khai, nên không ghi thông tin riêng tư vào đây.

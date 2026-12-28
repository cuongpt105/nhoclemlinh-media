# Nhóc Lém Lỉnh: 20 ngày tìm động cơ tăng trưởng thật

Trên số liệu hiện có, mục tiêu +100.000 lượt xem và +500 follow trong 20 ngày (29/12/2026 đến 17/1/2027) khó đạt: xác suất khoảng 8% cho lượt xem và khoảng 1% cho follow, kết quả dễ xảy ra nhất là khoảng 36.000 lượt xem và khoảng 165 follow ròng. Lý do: 20 ngày này phải lặp lại toàn bộ 23 ngày đầu của trang (143.545 lượt phát tự nhiên, +493 follow ròng) khi không còn tuần ra mắt, không còn quảng cáo và chỉ có 5 video thoại. Cách đi tốt nhất vẫn rõ: mỗi tối 20:00 một Reel đã được chủ trang duyệt; clip kịch câm 8 giây từ Google Flow là nguồn cung chính và được chạy như một thí nghiệm có luật dừng viết sẵn; mọi Reel mới bật nhãn AI của Meta; tuần đầu tìm cho ra cái gì thật sự tạo follow. Lượt xem do một điều quyết định: có hay không một Reel vượt khoảng 50.000 lượt phát mà không cần quảng cáo. Follow do việc tay của chủ trang quyết định, không do lượt xem. Mục tiêu tháng 3 (10.000 follow, 2 triệu lượt xem) gần như ngoài tầm; mức dữ liệu chống lưng được là 400.000 đến 700.000 lượt xem và 1.300 đến 2.000 follow. Giá trị thật của đợt thử là trả lời ba câu: video thoại cắt ngắn có lấy lại tỉ lệ xem hết không, clip câm có gánh được số lượng không, và động cơ follow là gì.

Nhãn độ tin cậy: **[Đo]** = đo trên trang hoặc tự tay kiểm (Insights, thử tay ngày 28/12); **[Nguồn]** = có nguồn bên ngoài; **[Suy luận]** = lập luận hoặc mô phỏng; **[Chưa KC]** = chưa kiểm chứng. Số liệu nội bộ dẫn về thư mục `ghi-chu/` (ví dụ "ghi chú 09"). Prompt, caption và bảng chấm ý tưởng nằm ở file đi kèm `kich-ban-va-prompt.md`.

## 1. Kết luận trong một trang: mục tiêu 20 ngày khó đạt, nhưng đợt thử vẫn đáng chạy

### Phán quyết về hai mục tiêu

| Mục tiêu 29/12 đến 17/1 | Kịch bản nền (mô phỏng hai nhóm, ghi chú 09) | Cách đọc lạc quan (ghi chú 06) |
|---|---|---|
| +100.000 lượt xem | Khoảng 8% (6 đến 12%). Trung vị khoảng 36.000; 80% khả năng rơi trong 15.000 đến 92.000 | 60 đến 85% nếu có 20 đến 30 Reel và lấy mẫu lại cả 23 Reel cũ; 10 đến 50% nếu chỉ lấy 12 Reel gần nhất |
| +500 follow ròng (497 lên 997) | Khoảng 1% (mô hình nền 0,3%; tổ hợp thuận lợi nhất khoảng 7%). Trung vị khoảng 165; 95 đến 275 | 250 đến 600 follow ở kịch bản giữa |
| Cả hai | Dưới 1% | Không tính |

Tất cả là **[Suy luận]** dựng trên số **[Đo]**. Mốc dễ hơn: 50.000 lượt xem có khoảng 31%, 250 follow ròng có khoảng 15%.

Báo cáo theo kịch bản nền. Hai cách đọc lệch nhau ở hai chỗ:

1. **Reel "Tít Tót" 76.727 lượt có sạch quảng cáo không.** 73% lượt xem 3 giây tự nhiên của giai đoạn 5 đến 13/12 (31.619 trên 43.145) rơi đúng ba ngày 10 đến 12/12, khi quảng cáo đổ 25.183 lượt xem 3 giây; quảng cáo dừng thì lượt tự nhiên tụt còn 567, 197, 69 mỗi ngày **[Đo]**. Trong 19 Reel không có lượt quảng cáo nào, Reel cao nhất là 19.446 lượt, trung bình 2.863 **[Đo]**. "Hào quang quảng cáo" là **[Suy luận]**, dựa trên thời điểm trùng khớp và cách đọc của chính chủ trang. Ghi chú 09 đặt 35% cho "lịch sử nguyên trạng" (nhóm A, riêng nó cho 22%) và 65% cho "chỉ Reel không quảng cáo" (nhóm B, riêng nó cho 0,2%).
2. **Ba giả định khác của 06.** Nó tính 20 đến 35 Reel, trong khi nguồn cung thực tế ước 5 video thoại cộng khoảng 10 clip câm (mục 7). Nó coi clip câm 8 giây như video thoại 24 giây, dù chưa có số đo nào và hai bài không thoại trước đây đều thất bại (hoạt hình vẽ bằng code: 245 lượt) **[Đo]**. Nó đếm lượt xem trọn đời, trong khi Reel đăng 15/1 chỉ kịp nhận khoảng 54% lượt xem trước khi hết đợt.

Muốn vượt kịch bản nền, ít nhất một trong ba việc phải xảy ra: có một Reel vượt khoảng 50.000 lượt không quảng cáo (97% các lần mô phỏng đạt 100.000 đều có một Reel như vậy); clip câm tốt ngang video thoại và lấp đủ 13 ô đăng (47% ở nhóm A, 3% ở nhóm B); hoặc, cho follow, nguồn thủ công quay lại 15 mỗi ngày và lời mời thật sự có tác dụng (khoảng 7%). Tín hiệu sớm làm đổi dự báo: một Reel không quảng cáo vượt 25.000 lượt, hoặc 2 trong 5 clip câm đầu vượt 2.500 lượt từ người chưa theo dõi.

### Ba việc quan trọng nhất

1. **Mỗi tối một Reel đã duyệt; chủ trang duyệt clip trong 12 giờ.** Mỗi clip được duyệt đáng +700 đến +3.400 lượt xem kỳ vọng; từ 6 lên 13 clip duyệt đẩy trung vị từ 36.275 lên 55.907 lượt và xác suất 100.000 từ 15% lên 26% (nhóm A) **[Suy luận]**. Tốn 2 phút mỗi ngày.
2. **Bật nhãn AI của Meta cho mọi Reel mới.** Không thêm lượt xem; đây là bảo hiểm chống mất đề xuất, thứ sẽ kết thúc KPI nếu xảy ra. Tốn 0 đến 1 phút mỗi bài.
3. **Tuần đầu tìm ra động cơ follow.** Bấm mời hằng ngày có đếm số, và chủ trang trả lời một câu về nguồn follow hồi 21 đến 25/12. Nguồn thủ công ở mức 3 hay 15 mỗi ngày là khác biệt giữa trung vị 73 và 255 follow ròng **[Suy luận]**.

### Bảy quyết định chủ trang cần trả lời

| # | Câu hỏi | Trả lời |
|---|---|---|
| 1 | KPI tính bằng lượt phát Reel như Facebook hiển thị (gồm xem lại) và follow ròng của Trang, mốc 497 ngày 28/12, đích 997 ngày 17/1? | Có / Không |
| 2 | Dời 5 video thoại sang nhịp 3 ngày (29/12, 1/1, 4/1, 7/1, 10/1), và video kế tiếp nhảy lên tối hôm sau mỗi khi có Reel bung? Không trả lời thì giữ lịch đã duyệt | Có / Không |
| 3 | Cho trợ lý bật nhãn AI trên từng Reel mới trong Chrome của anh, thử trên một Reel cũ rồi gắn nốt 22 Reel còn lại nếu được? "Không" nghĩa là anh tự bật, 1 phút mỗi bài | Có / Không |
| 4 | Thêm nhãn cấp Trang "AI-generated Page" và một dòng giới thiệu nói rõ nhà Út là nhân vật hư cấu do AI tạo? | Có / Không |
| 5 | Cái gì chủ yếu mang về 20 đến 49 follow mỗi ngày hồi 21 đến 25/12? | Bạn bè / Nhóm / Bình luận / Lời mời / Không rõ |
| 6 | Mời bạn bè trên trang cá nhân theo dõi Trang, một lần? | Có / Không |
| 7 | Cho thử một clip có giọng người không thuộc nhà Út (người dẫn chuyện hoặc người nói ngoài khung)? Trái định nghĩa kịch câm của anh nên mặc định là Không | Có / Không |

Lý do của câu 2: lượt xem chỉ tăng khoảng 2,4% ở trung vị (47.204 lên 48.349), nhưng cả 5 video sẽ có ít nhất 7 ngày số liệu trước 17/1 để quyết độ dài cho lô Higgsfield kế tiếp; theo lịch đã duyệt, video ngày 14/1 chỉ có 3,2 ngày **[Suy luận]** (ghi chú 09, A10).

## 2. Số liệu của trang nói gì: thời gian xem quyết định lượt xem, follow đi đường riêng

**Chỉ Reel mới tạo ra lượt xem.** 25 bài chữ và ảnh được khoảng 100 lượt mỗi bài (23 đến 316) **[Đo]**, đúng mức thường thấy: trang thương hiệu 1.000 đến 5.000 follow trung bình 60 đến 85 lượt mỗi bài chữ, ảnh hay album **[Nguồn]** ([Socialinsider](https://www.socialinsider.io/social-media-benchmarks/facebook)). Sáu ngày không có Reel (14 đến 19/12) cho dưới 250 lượt xem và 1 đến 5 follow mỗi ngày; tuần mỗi ngày một Reel (20 đến 26/12) cho khoảng 4.500 lượt phát và 28 follow mỗi ngày **[Đo]**. Số này chưa chứng minh Reel thứ hai trong ngày có thêm lượt xem.

**Mỗi Reel được thử trên vài trăm người lạ, rồi bung hoặc dừng** (ghi chú 00b):

| Nhóm Reel | Lượt xem từ người chưa theo dõi | Số Reel |
|---|---|---|
| Dừng ở nhóm thử | 223 đến 2.217 (trung vị 490) | 17 |
| Khoảng trống | 2.218 đến 6.587 | 0 |
| Bung | 6.588 đến 72.111 | 6 |

Mọi Reel, kể cả hai Reel mới nhất, vẫn lấy 68 đến 99% lượt xem từ người chưa theo dõi; chỉ 21 đến 235 trong 497 người theo dõi thấy một Reel bất kỳ **[Đo]**. Hai hệ quả: đến 28/12 Trang vẫn được đề xuất bình thường, nên nhãn AI chưa phải nguyên nhân của lượt xem thấp gần đây; và người theo dõi hiện có chỉ đáng vài trăm lượt mỗi bài.

**Thời gian xem và tỉ lệ xem hết là chỉ báo dự đoán.** Xếp hạng theo thời gian xem trung bình gần như trùng xếp hạng theo lượt phát (tương quan hạng 0,97; xem hết 0,95; bình luận 0,44; chia sẻ 0,14) **[Đo]** (ghi chú 06, mục 11). Xem hết dưới 15% chỉ được 245 đến 1.327 lượt; từ 35% trở lên được 7.738 đến 72.822 lượt; mọi Reel bung đều có thời gian xem trung bình từ 15,3 giây **[Đo]**. Meta cũng mô tả hệ thống xếp hạng Reels là dự đoán thời lượng xem, xem hết và lướt qua **[Nguồn]** ([Meta Transparency Center](https://transparency.meta.com/features/explaining-ranking/fb-reels/)). Đây là tương quan trên một trang, chưa phải nhân quả.

**Phân phối rất lệch.** Trung vị 1.030 lượt tự nhiên, trung bình 6.241; một Reel chiếm 51% tổng lượt tự nhiên **[Đo]**.

**Follow không tỉ lệ với lượt xem.** Hồi quy 22 ngày: follow mới mỗi ngày = 14,4 + 3,45 cho mỗi 1.000 lượt xem 3 giây tự nhiên (r = 0,67), tức khoảng 1,5 follow cho mỗi 1.000 lượt phát, cộng khoảng 14 follow mỗi ngày có đăng bài mà không phụ thuộc lượt xem **[Đo]**. Ngày lớn nhất (11/12) được 91 follow trên khoảng 52.000 lượt phát, tức 1,7 trên 1.000. Vậy 100.000 lượt xem chỉ đáng khoảng 150 follow do xem, không phải 500 **[Suy luận]** (ghi chú 09, A1). Thêm nữa: hai Reel chạy quảng cáo có 41.900 lượt mà tổng cộng 1 follow; chỉ 219 trong 538 follow gắn với một Reel; Reel đầu bảng có khoảng 30.000 lượt xem lại, thứ làm đẹp số lượt xem chứ không tạo follow **[Đo]**. Phần follow "không theo lượt xem" (20 đến 49 mỗi ngày hồi 21 đến 25/12) đã giảm còn 9, 7, 3 vào 26 đến 28/12 và chưa ai biết nguồn **[Đo]**.

**Những điều tưởng đúng nhưng số liệu không đỡ.** Chủ đề "Út với Ba Mẹ" không có lợi thế bền: từ 9/12 chủ đề này 0 trên 9 Reel vượt 2.400 lượt, còn loạt Anh Hai có 3 trên 7 **[Đo]**. Độ dài 24 giây có 3 trên 5 Reel đạt xem hết 35% so với 1 trên 16 ở 28 đến 30 giây, nhưng lẫn với tuần ra mắt và quảng cáo. Giờ đăng không quyết định: bốn Reel lớn nhất lên lúc 20:05, 07:34, 22:13 và 13:46 **[Đo]**. Lượt xem 3 giây chỉ bằng 43% lượt phát, nên nếu KPI đọc theo lượt xem 3 giây thì mục tiêu khó hơn 2,3 lần; đó là lý do của quyết định số 1.

## 3. Kế hoạch 20 ngày: mỗi tối 20:00 một Reel, mỗi ngày hai lượt tạo

Bảng ghép lịch vận hành của ghi chú 09 với thứ tự 12 clip của `kich-ban-va-prompt.md` (C1 đến C12), theo lịch video thoại đã duyệt. D = video thoại đã cắt còn 16 đến 21 giây. Mỗi ngày tạo 2 lượt Omni 1.2 Flash, 720p, 8 giây (48 trên 50 tín dụng): lượt 2 dành cho clip kế tiếp nếu lượt 1 đúng kịch bản, hoặc một lần sửa nếu lượt 1 hỏng đúng một chỗ.

| Ngày | Tạo (laptop bật, trước 20:30, tránh 21:00 đến 24:00) | Tín dụng | Đăng 20:00 | Chủ trang | Đo và mốc |
|---|---|---|---|---|---|
| T3 29/12 | C1 Ra-đa bánh. Không tốn tín dụng: tạo keyframe K7, đọc giá 360p trên nút, xem có ô khung cuối không | 48/50 | **D1** (đã lên lịch) | 15 phút một lần (7 quyết định, 4 kiểm tra) + 5 phút | Mốc nền 00:00: 497 follow. D1 lúc 2 giờ |
| T4 30/12 | C2 Bác sĩ Út: ca cấm ngọt | 48/50 | **"Ba ngủ gật"** (đã duyệt, đã lên lịch, không đổi) | 5 phút | D1 lúc 24 giờ |
| T5 31/12 | C3 Mẹ ăn vụng bánh | 48/50 | C1 nếu đã duyệt | 5 phút | "Ba ngủ gật" lúc 24 giờ: số người chưa theo dõi đầu tiên của clip câm |
| T6 1/1 | C4 Ba một bông, Mẹ một bó | 48/50 | C2 | 5 phút | D1 chốt ở 72 giờ |
| T7 2/1 | C5 Remote khủng long | 48/50 | **D2** | 5 phút | Kiểm sản xuất sau 8 lượt (QT4) |
| CN 3/1 | C6 Vịt kêu, ba cái đầu nghiêng: thử vòng lặp, khung cuối trùng khung đầu, 7 giây nếu làm được | 45 đến 48/50 | C4 | 5 phút | Kho cần 2 clip đã duyệt. Đọc lời mời lần 1 |
| T2 4/1 | C7 Út kèm Ba học (K7) | 48/50 | C3 | 5 phút | |
| T3 5/1 | C8 Gập bụng lấy bánh (K8) | 48/50 | C5 | 5 phút | D2 chốt ở 72 giờ. Reel cũ gắn nhãn xong nếu phép thử thành công |
| T4 6/1 | C9 Bài toán lớp 2 (K9) | 48/50 | **D3** | 5 phút | Đọc follow thủ công 29/12 đến 5/1 (QT7) |
| T5 7/1 | C10 Nút tạm dừng Ba (K10) | 48/50 | C7 | 5 phút | **Cổng 1 lúc 20:00.** Chạy lại mô phỏng bằng số đo thật |
| T6 8/1 | C11 Cuộc đua mang giày (K11), hoặc theo Cổng 1 | 48/50 | C6 (thêm ô 11:45 nếu Cổng 1 ra "Mở rộng" và kho từ 3) | 5 phút (6 nếu mở rộng) | Báo cáo tuần 5 dòng |
| T7 9/1 | C12 Điện thoại chuối, hai cú máy (K12), bản hai nhịp 16 giây | 48/50 | C9 | 5 phút | D3 chốt ở 72 giờ |
| CN 10/1 | Làm lại C12 nếu cần, hoặc theo Cổng 1 | 48/50 | **D4** | 5 phút | |
| T2 11/1 | Theo Cổng 1 | 48/50 | C8 | 5 phút | |
| T3 12/1 | Theo Cổng 1 | 48/50 | C10 | 5 phút | **Cổng 2 lúc 20:00** |
| T4 13/1 | Hai lượt như thường | 48/50 | Ô dự bị: C12 nếu đã xong, không thì "Bác sĩ Út: ca tăng xông" hoặc clip dự bị | 5 phút | D4 chốt ở 72 giờ. Báo cáo 5 dòng |
| T5 14/1 | Từ hôm nay clip mới vào kho cho sau 17/1 | 48/50 | **D5** | 5 phút | |
| T6 15/1 | Vào kho | 48/50 | C11 (còn 54% lượt xem kịp tính) | 5 phút | |
| T7 16/1 | Vào kho | 48/50 | Chỉ đăng nếu kho từ 2 clip (34% kịp tính) | 5 phút | |
| CN 17/1 | Không cần | 0 | Chỉ đăng nếu kho từ 3 clip (6% kịp tính) | 3 phút | Chốt số 23:59. D5 đủ 72 giờ. Báo cáo đợt thử |

Ghi chú cho bảng:

- **Sản lượng kỳ vọng** **[Suy luận]**: 5 video thoại và khoảng 10 clip câm (5 đến 14), nên sẽ có vài tối trống. Ô trống giữ trống: một ngày không đăng mất khoảng 500 lượt, tức 0,5% mục tiêu. Chủ trang tốn khoảng 125 phút cho cả đợt.
- **Nếu quyết định 2 là "Có"**: D1 đến D5 lên 29/12, 1/1, 4/1, 7/1, 10/1; clip câm dồn vào các tối còn lại theo đúng thứ tự; nhận định về độ dài video thoại có vào 13/1 thay vì 17/1.
- **Đề xuất của người tổng hợp** **[Suy luận]**: đưa C12 (bản hai nhịp duy nhất trong 12 clip đầu) vào ô dự bị 13/1 thay vì 16/1 như bản biên tập, để nó có đủ 72 giờ số liệu trước khi hết đợt.
- **Laptop tắt hoặc Flow từ chối**: không tạo; việc đăng vẫn chạy vì clip nằm trên GitHub.

## 4. Quy tắc quyết định: các cổng và luật dừng viết sẵn

Viết tắt: AWT = thời gian xem trung bình. NF = lượt phát từ người chưa theo dõi. PPF = lượt phát chia cho lượt phát đầu. F1k = follow gắn với Reel trên 1.000 lượt phát đầu. Mốc nền **[Đo]**: Reel yếu dừng ở NF 223 đến 2.217, Reel bung bắt đầu từ NF 6.588; PPF toàn trang 1,49, Reel đầu bảng 1,64; F1k trung bình 1,7, tốt nhất 3,0 đến 3,6. Các ngưỡng là **[Suy luận]** từ ghi chú 09 (mục D) và ghi chú 11 (mục 1.4, Phần 3).

**QT1. Từng video thoại, đọc ở 72 giờ.** Mạnh: xem hết từ 45% và NF từ 2.500, chạy QT5. Yếu: xem hết dưới 27% và NF dưới 1.000. Sau cả năm video: trung vị xem hết từ 35%, hoặc từ 2 video đạt 6.000 lượt, thì lô Higgsfield kế tiếp làm 16 đến 22 giây. Trung vị dưới 27% và không video nào đạt 2.500 lượt thì lô sau đổi tiền đề chứ không đổi độ dài (chỉ là cảnh báo: do may rủi cũng xảy ra 22% số lần).

**QT2. Cổng 1 cho clip câm: 5 clip đầu, mỗi clip đủ 48 giờ (khoảng 7/1).** Không dùng tỉ lệ xem hết cho clip 8 giây, vì clip ngắn thì xem hết cao một cách máy móc.
- **Mở rộng** nếu từ 2 trong 5 clip có NF từ 2.500: mở ô 11:45 khi kho có từ 3 clip, xin chủ trang thêm 1 phút mỗi ngày.
- **Tiếp tục** nếu 1 trong 5 có NF từ 2.500, hoặc trung vị NF từ 600 kèm trung vị AWT từ 6 giây và có ít nhất 1 follow gắn với Reel.
- **Đổi** nếu không clip nào có NF từ 2.500 và (trung vị NF dưới 600 hoặc trung vị AWT dưới 6 giây): 3 clip kế tiếp chuyển sang bản hai nhịp 16 giây, dùng họ gag có nhiều cảm xúc nhất trên 1.000 lượt phát.

**QT3. Cổng 2, luật dừng clip câm: 8 clip đầu, mỗi clip đủ 72 giờ (khoảng 12/1).** Dừng coi clip câm là động cơ lượt xem nếu không clip nào đạt 2.500 lượt và trung vị dưới 600; sau đó tối đa hai clip mỗi tuần, tín dụng chuyển sang làm keyframe cho lô video thoại. Luật này dừng oan một định dạng tốt khoảng 1 trên 11 lần. Dừng ngay, bất kể số clip, nếu chủ trang từ chối 4 lượt liên tiếp vì giả hoặc không buồn cười, hoặc Flow từ chối ảnh có Út hai ngày liền (khi đó chỉ làm ý của Ba, Mẹ, Bông, hoặc tạm nghỉ).

**QT4. Sản xuất.** Sau 8 lượt tạo, tỉ lệ đúng kịch bản nhân tỉ lệ duyệt dưới 0,3 thì rút gag còn 2 nhịp, 1 nhân vật chuyển động, và chuyển sang công thức nháp (3 bản nháp 360p rồi 1 bản 720p của bản nghe lời). Một gag không thử quá hai lần. Kho bằng 0 hai ngày liền: báo chủ trang một dòng. Cảnh báo sớm: tối 1/1 kho dưới 2 clip, hoặc tỉ lệ duyệt 6 lượt đầu dưới 50%.

**QT5. Khi một Reel bung (NF từ 2.500 ở bất kỳ lần chụp số nào, hoặc 3.000 lượt trong 24 giờ).** Trong 24 giờ: (1) video thoại chưa đăng kế tiếp lên 20:00 tối hôm sau, nếu quyết định 2 là "Có"; (2) phiên tạo kế tiếp làm hai lượt của một gag mới cùng tiền đề, cùng phòng, cùng "nạn nhân", không cắt ghép lại; (3) chủ trang bấm mời hai lần trong ngày; (4) trợ lý trả lời bình luận thật bằng tay và chụp số mỗi 6 giờ trong 48 giờ. Vẫn một Reel mỗi ngày. Bằng chứng cho quy tắc này mỏng: 1 trong 5 Reel đăng ngay sau một Reel bung cũng bung, so với 3 trong 14 lúc khác **[Đo]**.

**QT6. Báo động nhãn AI và đề xuất.** Hai Reel liên tiếp có NF dưới 100 ở 24 giờ, hoặc tỉ lệ người chưa theo dõi rớt dưới khoảng 50%, hoặc có thông báo trong ứng dụng nhắc đến nhãn AI: chủ trang mở "Recommendation status" (2 phút), tạm ngừng đăng, sửa nhãn trước.

**QT7. Đòn bẩy follow, đọc ngày 3/1 và 6/1.** Trong 5 ngày, nếu follow ngoài Reel không đi cùng số lời mời đã bấm (tương quan gần 0 và dưới 1 follow cho 10 lời mời) thì bấm mời hai ngày một lần. Nếu follow không giải thích được bằng lượt xem vẫn dưới 5 mỗi ngày đăng bài đến hết 5/1 thì dự báo follow hạ xuống trung vị khoảng 75 đến 120, báo chủ trang ngày 6/1.

**QT8. Luật dừng cho các thí nghiệm định dạng.**
- Vòng lặp liền 6 đến 7 giây: PPF từ 1,8 là có tác dụng, dưới 1,3 là không; PPF một mình không bao giờ là lý do để tiếp tục. So sánh sạch nhất là C1 với C6 (cùng ảnh, chỉ khác khung cuối).
- Bản hai nhịp 12 đến 16 giây: sau 3 bài, dừng nếu AWT không cao hơn clip một gag và không bài nào vượt 1.800 lượt trong khi đã có clip một gag vượt mốc đó.
- 360p: chỉ làm bản nháp 8 tín dụng để thử độ nghe lời, sau khi đã đọc giá tận tay trên nút. Đăng bản 360p phóng to chỉ được thử khi Cổng 1 ra "Mở rộng" và tín dụng thành giới hạn, trên 3 bài.
- Giọng người (chỉ khi quyết định 7 là "Có"): dừng nếu chủ trang từ chối giọng hai lượt liên tiếp, hoặc sau 3 bài cảm xúc và follow trên 1.000 lượt phát đầu không hơn trung vị clip câm.

## 5. Việc cần làm mỗi ngày

### Trợ lý

1. Khi laptop bật (bắt đầu trước 20:30, không tạo trong 21:00 đến 24:00): ghi giờ tiêu tín dụng đầu tiên và số còn lại; đặt 1 kết quả mỗi lượt; đọc số tín dụng trên nút trước khi bấm.
2. Tạo lượt 1 theo `kich-ban-va-prompt.md`. Tải về, kiểm khung hình (đủ người, đúng đạo cụ, không chữ, Bông đủ bốn chân, đúng chuỗi hành động), chạy ffmpeg kiểm đoạn câm và ảnh phổ âm, cắt 0,3 đến 0,5 giây đầu nếu hình đứng yên. Đẩy lên GitHub ngay. Ghi 5 dòng nhật ký.
3. Lượt 2 theo luật ở mục 3. Tạo trước keyframe cho các clip sắp tới (0 tín dụng).
4. 20:00: đăng clip đã duyệt cũ nhất trong kho qua Windsor; kho trống thì không đăng. Caption theo phong cách nhà. Nhãn AI phải bật trong vài phút sau khi đăng (ai bật tùy quyết định 3).
5. Chụp số từng Reel ở 2 giờ, 24 giờ, 72 giờ, 7 ngày (lượt phát, lượt phát đầu, AWT, xem hết, NF, follow, cảm xúc, bình luận, chia sẻ). Tổng trang mỗi ngày lúc 23:59.
6. Áp các quy tắc ở mục 4 mà không cần hỏi. Báo cáo 5 dòng ngày 8/1, 13/1, 17/1. Chạy lại `09_mo_phong_kpi.py` ở Cổng 1.
7. Không làm: xóa bài; đổi tên, logo, cài đặt; gửi lời mời hay tin nhắn; đăng clip chưa duyệt; viết bất cứ gì ngụ ý gia đình có thật.

### Chủ trang (5 đến 6 phút mỗi ngày)

1. Xem mỗi clip mới hai lần, có bật tiếng, trả lời "OK" hoặc "Không" kèm vài chữ trong 12 giờ: 2 phút. Trợ lý không nghe được âm thanh nên bước này không thay thế được.
2. Bấm "Mời" cho người thả cảm xúc ở 3 Reel gần nhất và gửi trợ lý con số đã bấm: 2 đến 3 phút.
3. Bật nhãn AI trên Reel tối nay: 1 phút, trừ khi đã giao cho trợ lý.

Một lần ngày 29/12 (khoảng 15 phút): trả lời 7 quyết định ở mục 1 và làm 4 kiểm tra: mở "Recommendation status" xem có mục nào cần nhãn AI; mở một Reel cũ, bấm Sửa, xem có nút nhãn AI không; mở vids.new đọc bộ đếm video AI; mở Creator Dashboard trên web (hoặc Planner trong Meta Business Suite) xem có nút mời hàng loạt không.

Việc dừng lại: chia sẻ vào nhóm và bình luận ở trang khác (6 đến 10 phút mỗi ngày, chưa đo được kết quả). Ngoại lệ duy nhất: nếu câu trả lời ở quyết định 5 cho thấy đúng một trong hai việc này đã tạo follow hồi 21 đến 25/12 thì giữ riêng việc đó, tối đa 3 phút mỗi ngày.

## 6. Chính sách và rủi ro: nhãn AI là bảo hiểm rẻ nhất

**Nhãn AI của Meta.** Quy định ngày 2/12/2026 đã được kiểm chứng: nội dung AI trông như thật mà người đăng không bật nhãn, khi hệ thống của Meta phát hiện, sẽ không còn được đề xuất cho người chưa theo dõi. Bài không bị gỡ, người đăng nhận thông báo; lặp lại nhiều lần thì cả Trang có thể mất quyền được đề xuất, và Meta không công bố ngưỡng **[Nguồn]** ([Meta Transparency Center](https://transparency.meta.com/enforcement/taking-action/transparency-for-ai-generated-media/), [Engadget](https://www.engadget.com/2333080/meta-will-start-penalizing-accounts-that-dont-label-realistic-ai-content/), [Social Media Today](https://www.socialmediatoday.com/news/facebook-expands-ai-disclosures/876232/)). Theo lời Meta, gắn nhãn là lấy lại quyền được đề xuất. Trang này đúng ví dụ Meta nêu, nhưng đến 28/12 chưa bị hạn chế **[Đo]**. Nếu bị, mỗi Reel chỉ còn lượt xem từ người theo dõi (trung vị 138), tức KPI kết thúc.

Việc cần làm:
1. Bật "Add AI label" cho mọi Reel mới. Kênh đăng Windsor không đặt được nhãn nên phải bật trong Facebook sau khi đăng **[Đo]**.
2. Thử nhãn trên một Reel cũ trước, vì chưa xác minh được Reel đã đăng có gắn nhãn sau được không **[Chưa KC]**; nếu được thì gắn 22 Reel còn lại trong một lần khoảng 10 phút.
3. Nhãn cấp Trang "AI-generated Page" dành cho Trang thường xuyên đăng người do AI tạo, bật trong phần sửa Trang ([soloop](https://www.soloop.io/blog/meta-ai-image-label-rules)). Meta nói Trang tự gắn không bị đổi phạm vi tiếp cận; đó là lời Meta, chưa ai đo **[Nguồn]** ([Relevant Audience](https://www.relevantaudience.com/meta/facebook-instagram-unlabelled-ai-content-recommendations/)). Việc này đổi cách Trang tự giới thiệu nên thuộc quyết định 4.

Nhãn có làm giảm lượt xem không? Về thuật toán, một nghiên cứu độc lập trên 1.122.309 bài Instagram không thấy bằng chứng có ý nghĩa thống kê rằng bài có nhãn bị giảm tiếp cận **[Nguồn]** ([Fanpage Karma](https://www.fanpagekarma.com/insights/ai-generated-instagram-posts-study/)). Về phía người xem, hai thí nghiệm của Copenhagen Business School thấy nhãn làm giảm tương tác, mạnh nhất ở nội dung cảm xúc ([CBS](https://www.cbs.dk/en/latest/ai-labels-reduce-social-media-engagement)). Chưa có số đo nào cho Facebook hay Việt Nam, nên trang tự so trước và sau. Bị phát hiện muộn thì tệ hơn: khi ca sĩ ảo "Tiểu Mỹ" công bố là AI, người hâm mộ kể cảm giác hụt hẫng ([VnExpress](https://vnexpress.net/than-tuong-nham-nhan-vat-ai-5040565.html)). Công khai lúc dưới 500 follow rẻ hơn nhiều so với lúc 10.000.

**Việt Nam (thông tin được đưa tin, không phải tư vấn pháp lý).** Luật Trí tuệ nhân tạo có hiệu lực từ 1/3/2026, Nghị định 142/2026/NĐ-CP từ 1/5/2026. Điều 18 khoản 1 yêu cầu thông báo rõ khi công bố nội dung AI có thể gây nhầm lẫn về tính xác thực của nhân vật; khoản 2 bắt buộc gắn nhãn khi mô phỏng người thật hoặc tái hiện sự kiện có thật; nghĩa vụ thuộc bên trực tiếp đăng **[Nguồn]** ([Thư Viện Pháp Luật](https://thuvienphapluat.vn/van-ban/EN/Cong-nghe-thong-tin/Decree-142-2026-ND-CP-elaboration-on-Law-on-Artificial-Intelligence/707219/tieng-anh.aspx), [LuatVietnam](https://luatvietnam.vn/tin-van-ban-moi/2-truong-hop-noi-dung-do-ai-tao-ra-bat-buoc-phai-gan-nhan-tu-01-5-2026-186-108836-article.html)). Với nhân vật hư cấu nhưng tả thực chưa có hướng dẫn chính thức: nghĩa vụ thông báo rất có khả năng áp dụng, nghĩa vụ gắn nhãn còn tranh luận **[Suy luận]**. Mức phạt chưa được kiểm lại; một hãng luật cho biết chưa có mức phạt riêng cho việc thiếu nhãn AI **[Chưa KC]** ([Luật Long Phan](https://luatlongphan.vn/gan-nhan-noi-dung-ai)). Một dòng rõ ràng ở phần giới thiệu Trang cộng nhãn AI của Meta đáp ứng mọi cách đọc đã tìm thấy. Gợi ý: "Chuyện vui nhà Út. Nhân vật hư cấu, hình ảnh tạo bằng AI, kịch bản do người viết."

**Trẻ em trên màn hình.** Chuẩn an toàn trẻ em của Meta áp dụng cả cho trẻ em do AI tạo, gỡ ảnh trẻ không mặc đồ dù vô tư, và gỡ cảnh bạo hành trẻ dù thật hay không **[Nguồn]** ([Meta Transparency Center](https://transparency.meta.com/policies/community-standards/child-sexual-exploitation-abuse-nudity/), [Meta, hồ sơ Oversight Board](https://transparency.meta.com/oversight/oversight-board-cases/videos-of-teachers-hitting-children/)). Luật cứng: Út luôn mặc đủ đồ; không cảnh tắm, thay tã; không ai đánh, phạt, làm Út đau hay sợ; Út không đứng trên ghế, gần bếp, ban công; không lấy cảnh trẻ khóc làm móc câu. Loại Reels AI cho trẻ khóc để xin like đã bị báo chí nêu đích danh ([Yahoo News](https://www.yahoo.com/news/us/articles/metas-ai-reels-show-crying-081100383.html)).

**Google Flow: điều khoản và điểm phụ thuộc mong manh.** Google không nhận quyền sở hữu nội dung tạo ra và không nói rõ có cho dùng thương mại hay không, chỉ dẫn về Điều khoản dịch vụ **[Nguồn]** ([professionalstoolkit](https://professionalstoolkit.com/articles/is-google-flow-free)). Rủi ro lớn hơn là bộ lọc trẻ em: có báo cáo Flow từ chối ảnh mở đầu "có thể chứa trẻ vị thành niên", kể cả ảnh do chính nó tạo ([apipass](https://apipass.dev/blogs/google-flow-errors-troubleshooting-guide)), trong khi phép thử tay ngày 28/12 lại nhận ảnh có Út **[Đo]**. Hành vi này có thể đổi bất cứ lúc nào. Cách phòng: luôn có sẵn ý do Ba, Mẹ, Bông dẫn dắt; áp QT3; không bao giờ lách bộ lọc. Chỉ dùng một tài khoản Google: điều khoản Google Workspace cấm tạo nhiều tài khoản để vượt hạn mức ([Google Workspace ToS](https://workspace.google.com/terms/premier_terms-20241016/)); chưa tìm thấy câu nào riêng cho Flow, nhưng thứ bị đặt cược là cả tài khoản cá nhân của chủ trang.

**Dấu lấp lánh.** Ở Việt Nam, dấu hiển thị ở góc phải dưới là tự động với mọi tài khoản không thuộc gói Ultra 20x, và mọi sản phẩm còn mang dấu SynthID ẩn **[Nguồn]** ([Tech Edition](https://www.techedt.com/google-adds-15-second-video-generation-and-scene-extension-features-to-flow), [Google Flow Help](https://support.google.com/flow/answer/16353333)). Giữ nguyên, không che, không cắt, không xóa.

**Không bao giờ làm.** Quảng cáo, mua follow, tương tác giả. Xin like, chia sẻ, gắn thẻ, bình chọn trong caption ([Meta Transparency Center](https://transparency.meta.com/features/approach-to-ranking/content-distribution-guidelines/engagement-bait/)). Nói hoặc trả lời như thể gia đình có thật. Tiện ích hay script bấm mời hàng loạt của bên thứ ba. Cắt ghép lại Reel cũ. Dùng Dreamina hoặc Seedance cho dàn nhân vật, vì chúng chặn mặt người tả thực ([Dreamina AI trên X](https://x.com/dreamina_ai/status/2037080616093835319)). Đổi tên, logo, xóa bài khi chưa được duyệt; đụng vào quyền quản trị hay bảo mật.

## 7. Sản xuất: 16 giây 720p mỗi ngày là toàn bộ năng lực miễn phí

**Bộ công cụ.** Google Flow là động cơ duy nhất; Nano Banana trong Flow làm keyframe; ffmpeg làm hậu kỳ. Các gói miễn phí khác hoặc chặn mặt người tả thực, hoặc cấm dùng thương mại và đóng dấu riêng, hoặc chỉ là dùng thử (ghi chú 05b, mục 4 và 5).

| Hạng mục | Con số | Độ tin |
|---|---|---|
| Tín dụng Flow miễn phí | 50 mỗi ngày, không cộng dồn | **[Nguồn]** ([WaveSpeed](https://wavespeed.ai/blog/cost-and-billing/google-flow-pricing-2026/)) và thử tay |
| Omni 1.2 Flash 720p | 3 tín dụng mỗi giây: 18 cho 6 giây, 21 cho 7, 24 cho 8 | **[Đo]** thử tay cho 4 và 8 giây ([The GenAI Magazine](https://thegenaimagazine.com/google-flow-pricing-2026-credits-cost-per-video)) |
| Omni 1.2 Flash 360p | 1 tín dụng mỗi giây (8 cho 8 giây) | **[Chưa KC]** bằng tay |
| Ảnh Nano Banana | 0 tín dụng, có trần theo ngày | **[Nguồn]** ([ToolColumn](https://www.toolcolumn.com/learn/is-google-flow-free)) |
| Khung đầu kèm khung cuối với Omni, gói miễn phí | Có nguồn nói có, chưa chắc cho Omni | **[Chưa KC]**: nhìn giao diện một lần |
| Giờ dễ bị từ chối tạo video | Khoảng 21:00 đến 24:00 giờ Việt Nam; vùng rủi ro, không phải khóa cứng | **[Nguồn]** ([aitecharchive](https://aitecharchive.com/articles/google-flow-50-free-credits-veo-3-1-guide-2026)) |

**Năng lực thật** **[Suy luận]** (ghi chú 09, A5): tín dụng không phải nút thắt. 18 ngày nhân 70% số ngày laptop bật nhân 2 lượt được 25 lượt; nhân 50% lượt đúng kịch bản nhân 70% lượt được duyệt còn 9 clip, cộng 1 clip đã duyệt là khoảng 10. Nút thắt là ngày laptop bật, độ nghe lời của công cụ, thời gian duyệt và chất lượng gag, nên không đi tìm thêm công cụ và không gộp tài khoản. Google Vids có thể cho thêm vài clip 15 giây mỗi tháng, nhưng bốn nguồn đưa bốn con số; chỉ cần mở vids.new đọc bộ đếm ([projedefteri](https://projedefteri.com/en/blog/is-google-vids-free/)).

**Luật viết prompt** (prompt đầy đủ ở Phần C của file đi kèm). Mở bằng "Use this image as the starting frame" và yêu cầu một cú máy tĩnh liên tục; chỉ tả chuyển động, không tả lại ảnh; khối thời gian kiểu [0-2s] là ngân sách chứ không phải điểm cắt; kết bằng dòng "Sound design:" rồi các phủ định ngắn như "No dialogue, no music, no on-screen text" **[Nguồn]** ([Google AI Studio docs](https://aistudio.google.com/docs/omni), [google-gemini/gemini-skills](https://github.com/google-gemini/gemini-skills/blob/main/skills/gemini-omni-flash-api/SKILL.md)). Luật nhà **[Suy luận]**: tối đa 3 nhịp, mỗi lúc một người chuyển động, một đạo cụ đổi chỗ; gọi nhân vật là the father, the mother, the toddler, the poodle; không dùng dấu nháy; ai diễn thì có mặt sẵn trong khung đầu, không ai bước vào. Lần thử hỏng duy nhất là con chó biến mất khi có hai hành động cùng lúc **[Đo]**.

**Keyframe.** Ảnh không tốn tín dụng nên làm trước, duyệt trước. Sáu clip đầu dùng nguyên 5 ảnh tĩnh đang có, mỗi clip chỉ thêm một biến số mới. K7 làm ngay 29/12 để biết công cụ ảnh có nhận em bé không; nếu không, clip 7 đến 12 chuyển sang hàng dự bị dùng ảnh có sẵn.

**Nối clip thành 16 giây.** Gói miễn phí không có Extend, nên cách làm là lưu khung cuối của clip trước làm khung đầu của clip sau ([dreamdrive](https://www.dreamdrive.ai/learn/google-labs/veo-longer-videos-flow-extend/)). Tốt hơn **[Suy luận]**: tạo ba keyframe để hai clip gặp nhau trên cùng một khung, hoặc cắt theo hành động sang góc khác. Nối bằng ffmpeg. Tốn 48 tín dụng ở 720p, không còn lượt sửa.

**Vòng lặp và hậu kỳ.** Dùng cùng một ảnh làm khung đầu và khung cuối được mô tả là cho vòng lặp liền ([morphic](https://morphic.com/resources/how-to/gemini-omni-flash-1-1-guide)); chỉ áp cho gag vốn là vòng lặp (Ra-đa bánh, Vịt kêu, Gập bụng). Hậu kỳ chỉ gồm cắt đoạn đứng yên đầu clip và kiểm âm bằng ffmpeg. Mọi clip đăng lên là 720p gốc: nguồn 360p chỉ là 360x640, các bảng thông số bên thứ ba đặt sàn cho Reel ở 540x960 ([Ayrshare](https://ayrshare.com/docs/media-guidelines/facebook_pages)), và một nhà phát triển cho biết 360p phóng to không ra cùng hình ảnh với 720p gốc ([useapi.net](https://useapi.net/blog/260826)). Veo 3.1 Lite (10 tín dụng) không dùng vì làm sai kịch bản khi thử tay **[Đo]**.

## 8. Nội dung: hài trước, ba nhịp, người lớn chịu trận

**Phong cách nhà, tóm tắt** (bản một trang ở Phần F của file đi kèm). Khung dọc 9:16, máy đứng yên ngang tầm mắt Út, tối đa ba nhân vật hoặc hai người và Bông. Một đạo cụ chính nhìn một giây là gọi được tên. Ba nhịp: 0 đến 2 giây dựng, 2 đến 6 giây hành động, 6 đến 8 giây cú đảo và phản ứng. Chữ ký của trang: Út mặt tỉnh nhìn thẳng ống kính nửa giây; người lớn không bao giờ thắng ở khung cuối. Tối đa bốn tiếng động, mỗi tiếng gắn với một hành động nhìn thấy được; không nhạc, không lời. Caption là giọng Út nói với cô chú, một hai dòng, kết bằng một câu hỏi thật, tối đa ba hashtag, không đánh số tập. Mọi ý mới phải qua năm câu hỏi gác cổng ở mục A7 của file đi kèm; quan trọng nhất: tắt tiếng người lạ có hiểu không, và ai mất thể diện (không phải người lớn thì bỏ).

**Ba series cho tháng 1** (không đánh số, mỗi series tối đa hai tập một tuần, tập nào cũng tự đứng được):

| Series | Dấu hiệu ở giây đầu | Nhịp kết | Tập mở |
|---|---|---|---|
| Bác sĩ Út | Ống nghe đồ chơi xanh, mặt Út nghiêm | Lắc đầu chậm rồi "kê đơn" bằng một hành động | Ca cấm ngọt (C2) |
| Phát minh của Út | Kính bơi vàng trên trán, một cái "máy" chĩa vào Ba | Máy chạy đúng, người hưởng lợi là Út | Nút tạm dừng Ba (C10) |
| Thế giới ngược | Út khoanh tay, người lớn ngồi chỗ của con nít | Út hút sữa một hơi, nhìn ống kính | Út kèm Ba học (C7) |

Series thứ tư "Đồng phạm Bông" chỉ bật khi C1 và C6 cho thấy Bông ở yên, đủ bốn chân. Hài không lời là thể loại lớn: kênh được xem nhiều nhất thế giới năm 2025 làm video 15 đến 60 giây không thoại, khán giả chính 25 đến 44 tuổi **[Nguồn]** ([The Star](https://www.thestar.com.my/aseanplus/aseanplus-news/2026/01/21/how-a-south-korean-youtuber-racked-up-100-million-subscribers-without-saying-a-word)). Nhưng đó là YouTube Shorts; chưa có số nào cho clip 8 giây trên Facebook Việt Nam.

**Lịch mùa vụ đến Tết.** Tết Đinh Mùi là thứ Bảy 6/2/2027, ông Táo là thứ Bảy 30/1/2027 **[Nguồn]** ([CafeF](https://cafef.vn/con-bao-nhieu-ngay-nua-den-tet-nguyen-dan-2027-188261201122023886.chn)). Nhà Út là một nhà miền Nam: mai vàng, bánh tét, dưa hấu, bao lì xì đỏ trơn; không cành đào, không bánh chưng; không đùa quanh bàn thờ, mâm ngũ quả, cá chép.

| Khoảng ngày | Clip | Vì sao đúng lúc |
|---|---|---|
| 29/12 đến 17/1 | Bảng ở mục 3; hai clip mùa thi C7 và C9 không có Anh Hai trong khung | Năm mới, mùa thi, họp phụ huynh; caption nói "mùa thi học kỳ" chung |
| 18/1 đến 29/1 | Phạt Ba úp mặt vào tường, Nút tua chậm; rồi từ 23/1: Ba nhảy với cây lau nhà, Dọn nhà lộ quỹ đen, Dọn đồ cũ | Mùa dọn nhà và thưởng Tết; năm ngoái clip quỹ đen lên báo 3 tuần và 6 ngày trước Tết ([Tuổi Trẻ](https://tuoitre.vn/bat-bai.html), [Tuổi Trẻ](https://tuoitre.vn/dau-kho.html)) |
| 30/1 đến 5/2 | Bác sĩ Út: ca heo đất; Hội chẩn dưa hấu; Ảnh Tết | Tiền Tết, chợ Tết, chụp ảnh Tết |
| 6/2 đến 10/2 | Út phát lì xì (mùng 1); Lì xì: Mẹ giữ giùm (mùng 2) | Năm ngoái một clip lì xì đăng mùng 2 đạt 3 đến 7 triệu lượt ([Znews](https://znews.vn/hot-girl-trung-ran-khoe-con-gai-duoc-li-xi-4-mieng-vang-gay-sot-post1629034.html)) |

Keyframe Tết (bộ áo dài, phát lì xì, giữ giùm) cần xong trước 15/1; chi tiết ở Phần E3 của file đi kèm.

**Đã loại và vì sao.** Trong 74 gag của vòng 1, biên tập loại 29, gộp 15 thành 9 ý, viết lại khoảng 20 (Phần A của file đi kèm). Lý do chính: nhồi 5 đến 7 hành động vào 8 giây; trò đùa nằm ở tiếng động nên tắt tiếng là mất; bắt công cụ "bịa" người hay chó không có trong khung đầu; dễ thương mà không buồn cười; sai vùng miền. Bốn series bị bỏ: "Tiếng dép của Mẹ", "Ba ngủ gật" (chỉ còn làm khách mỗi tuần một lần), "Ba lén, cả nhà biết", "Đếm ngược Tết".

**Dừng hẳn.** Bài chữ và bài ảnh như một chiến thuật tăng trưởng (20 bài nữa chỉ thêm khoảng 2% mục tiêu); thêm tập "Út với Anh Hai" (loạt đánh số tụt từ 19.446 xuống 566 và 1.800); hoạt hình vẽ bằng code; series đánh số; clip 4 giây như một định dạng chính (bản 4 giây trong file đi kèm chỉ là phương án cứu ngày); thử A/B caption và chỉnh giờ đăng, vì không chạm vào nút thắt nào.

## 9. Sau 17/1: mục tiêu tháng 3 cần gì, và clip câm làm phép thử ý tưởng

**Nói thẳng về 10.000 follow và 2 triệu lượt xem vào khoảng 6/3.** Xác suất đạt 2 triệu lượt xem là 0 đến 2%, đạt 10.000 follow là dưới 1%; kỳ vọng trung vị ngày 6/3 là 340.000 đến 470.000 lượt xem tổng và 1.250 đến 1.430 follow **[Suy luận]** (ghi chú 09, mục B và G). Phép tính: cần thêm 1.805.918 lượt xem trong 68 ngày, tức 26.558 mỗi ngày, gấp 5,8 lần giai đoạn không quảng cáo tốt nhất (4.556 mỗi ngày); cần thêm 9.503 follow, tức 140 mỗi ngày so với 23 mỗi ngày đến nay. Ba điều phải cùng đúng: khoảng 80 Reel với trung bình 22.500 lượt mỗi Reel (gấp 7,9 lần trung bình không quảng cáo); tỉ lệ đổi ra follow khoảng 5 trên 1.000 lượt phát, gấp ba ngày tốt nhất từng có; và mỗi ngày một video thoại, không phải 15 mỗi tháng. Mục tiêu dữ liệu chống lưng được cho 6/3: **400.000 đến 700.000 lượt xem tổng và 1.300 đến 2.000 follow**. Ghi chú 06 rộng tay hơn ở phần follow (1.500 đến 3.500) vì dùng tỉ lệ gộp 0,37 đến 0,62%, thứ mà mục 2 đã cho thấy là trộn hai nguồn khác nhau.

**Dùng clip câm làm phép thử rẻ cho video thoại.** Khoảng 17/1 tín dụng Higgsfield có lại. Các Reel cỡ "Tít Tót" mà mục tiêu tháng 3 cần mới chỉ đến từ video thoại, nên mỗi clip câm trong 20 ngày này là một phép thử tiền đề giá 24 tín dụng miễn phí **[Suy luận]** (ghi chú 11, Phần 3):

1. Xếp hạng các tiền đề câm theo NF, số clip bung và cảm xúc trên 1.000 lượt phát đầu.
2. Làm lại hai hoặc ba tiền đề đứng đầu thành video thoại trước tiên, với câu chốt bằng lời.
3. Độ dài lô mới theo QT1: 16 đến 22 giây nếu năm video cắt ngắn lấy lại tỉ lệ xem hết; không làm bản 30 giây nữa.
4. Giữ clip câm ở vai mà Cổng 2 cho phép: động cơ lượt xem nếu qua cổng, hoặc tối đa hai clip mỗi tuần để trang không có ngày trống.
5. Những ý công cụ miễn phí không làm nổi (đua thật, xếp tháp, múa lân tại gia) để dành cho Higgsfield.

Hai lưu ý cho giai đoạn sau. Clip dưới 10 giây và lượt xem lại không được tính tiền trong chương trình kiếm tiền của Facebook, nên kho nội dung chính về lâu dài nên từ 10 giây ([Meta for Creators](https://creators.facebook.com/blog/new-tips-to-help-you-earn-on-facebook-content-monetization)). Trước khi chạm 10.000 follow nên đọc trực tiếp Nghị định 147/2024 về việc thông báo thông tin liên hệ **[Chưa KC]** ([Thư Viện Pháp Luật](https://thuvienphapluat.vn/van-ban/Cong-nghe-thong-tin/Nghi-dinh-147-2024-ND-CP-quan-ly-cung-cap-su-dung-dich-vu-Internet-thong-tin-tren-mang-480755.aspx?anchor=dieu_57)).

**Thí nghiệm tùy chọn: giọng người không thuộc nhà Út.** Flow có tính năng Voices cho Omni Flash: giọng có sẵn và thẻ @Voice giữ một giọng qua nhiều clip ([Google Flow Help](https://support.google.com/flow/answer/16353334)). Theo các nguồn bên thứ ba, nó chỉ chạy ở chế độ Ingredients, không dùng chung với ảnh mở đầu, và không tái tạo được giọng nhà Út (ghi chú 11, mục a). Ba biến thể khả dĩ: người dẫn chuyện kiểu "Thế giới động vật", người nói ngoài khung, hoặc tiếng bập bẹ của Út kèm phản ứng của Ba. Chưa ai biết giọng tiếng Việt có tự nhiên không **[Chưa KC]**. Vì trái định nghĩa kịch câm của chủ trang, nó chỉ chạy nếu quyết định 7 là "Có", và không có gì trong kế hoạch phụ thuộc vào nó.

## 10. Điều chưa biết và cách kiểm tra rẻ nhất

| Điều chưa biết | Cách kiểm tra rẻ nhất | Khi nào biết |
|---|---|---|
| Reel trên 50.000 lượt có xảy ra được khi không có quảng cáo không | Theo dõi: một Reel không quảng cáo vượt 25.000 lượt là đủ để tin nhóm A | Bất kỳ lúc nào |
| Clip câm 8 giây phân phối ra sao trên trang này | Cổng 1 trên 5 clip đầu | Khoảng 7/1 |
| Cái gì tạo ra 20 đến 49 follow mỗi ngày hồi 21 đến 25/12 | Một câu trả lời của chủ trang (quyết định 5) | 29/12 |
| Tỉ lệ nhận lời mời theo dõi | Chủ trang gửi số lời mời mỗi ngày; so với follow ngoài Reel | 3/1 và 6/1 |
| Video thoại cắt còn 16 đến 21 giây có lấy lại xem hết 35% không | QT1 trên D1 đến D5 | 13/1 hoặc 17/1 tùy quyết định 2 |
| Reel cũ có gắn nhãn AI sau được không | Mở một Reel cũ, bấm Sửa (2 phút) | 29/12 |
| Nhãn AI có làm người xem lướt nhiều hơn không | So trước và sau: tỉ lệ người chưa theo dõi, xem hết, cảm xúc trên lượt xem, F1k | Sau 5 đến 6 Reel có nhãn |
| Trang có nút mời hàng loạt không (được đưa tin ngày 18/11/2026, [Meta for Creators](https://creators.facebook.com/blog/creator-dashboard-web-tools)) | Mở Creator Dashboard trên web và Planner trong Business Suite (3 phút) | 29/12 |
| Giá và chất lượng 360p | Đọc giá trên nút (0 tín dụng), rồi một bản nháp 8 tín dụng | 29/12 |
| Omni trên gói miễn phí có nhận khung cuối không | Nhìn giao diện Frames (0 tín dụng) | 29/12 |
| Công cụ ảnh có nhận keyframe mới có em bé không | Tạo K7 (0 tín dụng) | 29/12 |
| Google Vids cho bao nhiêu clip ở Việt Nam, có nhận ảnh có Út không | Mở vids.new đọc bộ đếm (2 phút) | 29/12 |
| Chi tiết vận hành: tín dụng làm mới theo ngày lịch hay 24 giờ trượt; lượt bị từ chối có mất tín dụng không; Windsor có trả lượt phát đầu không; Business Suite có hẹn giờ Reel kèm nút nhãn AI không | Trợ lý ghi nhật ký và xem một lần | Tuần đầu |

Tính năng "automatic invitations" được đưa tin là quyền lợi của gói trả tiền Meta One ([Social Media Today](https://www.socialmediatoday.com/news/meta-adds-more-incentives-for-paying-users/827393/)), nên không nằm trong kế hoạch. Bấm mời bằng tay vẫn giữ.

## 11. Phụ lục cho trợ lý: số, định nghĩa, ngưỡng, sơ đồ file

```
KPI (chờ chủ trang xác nhận, quyết định 1)
  Lượt xem = lượt phát Reel như Facebook hiển thị, gồm xem lại
  Follow   = follow ròng của Trang; mốc 497 (28/12/2026); đích 997 (17/1/2027)
  Đợt thử  = 29/12/2026 đến 17/1/2027; cần khoảng 5.000 lượt và 25 follow mỗi ngày
  Dài hạn  = 10.000 follow, 2.000.000 lượt xem, khoảng 6/3/2027

SỐ NỀN CỦA TRANG (23 Reel, 6/12 đến 28/12)
  Tổng lượt phát 194.082 = 143.545 tự nhiên + 50.336 quảng cáo; +493 follow ròng
  Lượt tự nhiên mỗi Reel: trung vị 1.030; trung bình 6.241; cao nhất 72.822
  19 Reel không quảng cáo: cao nhất 19.446; trung bình 2.863
  NF: yếu 223 đến 2.217 (trung vị 490); trống 2.218 đến 6.587; bung từ 6.588
  Người theo dõi thấy mỗi Reel: 21 đến 235 (trung vị 138)
  PPF trang 1,49; Reel đầu bảng 1,64. F1k trang 1,7; tốt nhất 3,0 đến 3,6
  Follow theo lượt xem: 1,5 trên 1.000 lượt phát tự nhiên (1,0 đến 2,0)
  Bỏ follow: 45 trên 538 (8,4%). Lượt xem 3 giây = 43% lượt phát
  Đuôi của kho Reel cũ: khoảng 3.000 lượt trong 20 ngày

DỰ BÁO NỀN (ghi chú 09; nhóm A 35%, nhóm B 65%)
  Lượt xem: trung vị 35.924; P10 đến P90 = 15.396 đến 92.106; P(từ 100.000) = 8,3%
  Follow ròng: trung vị 167; P10 đến P90 = 94 đến 273; P(từ 500) = 0,3%

NGƯỠNG (bản đầy đủ ở mục 4)
  Reel bung: NF từ 2.500 ở bất kỳ lần chụp, hoặc 3.000 lượt trong 24 giờ -> QT5
  Video thoại 72 giờ: mạnh = xem hết từ 45% và NF từ 2.500; yếu = dưới 27% và NF dưới 1.000
  Cổng 1 (5 clip câm, 48 giờ): mở rộng = từ 2 clip NF từ 2.500; đổi = không clip nào NF từ 2.500
    và (trung vị NF dưới 600 hoặc AWT dưới 6 giây); còn lại = tiếp tục
  Cổng 2 (8 clip câm, 72 giờ): dừng nếu không clip nào đạt 2.500 lượt và trung vị dưới 600
  Vòng lặp: PPF từ 1,8 có tác dụng, dưới 1,3 không. Hai nhịp: mốc 1.800 lượt sau 3 bài
  Báo động đề xuất: 2 Reel liền NF dưới 100 ở 24 giờ, hoặc tỉ lệ NF dưới khoảng 50%

SẢN XUẤT
  Flow 50 tín dụng mỗi ngày. Omni 1.2 Flash 720p: 24 cho 8 giây, 21 cho 7, 18 cho 6
  360p: 8 cho 8 giây (chưa kiểm tay), chỉ làm nháp. Mỗi ngày 2 lượt, tạo trước 20:30
  Đăng 20:00 qua Windsor (chỉ nhận account, video_url, description): nhãn AI bật tay sau khi đăng

CỐ ĐỊNH, KHÔNG ĐỔI KHI CHƯA HỎI
  "Ba ngủ gật" 30/12 20:00. Video thoại 29/12, 2/1, 6/1, 10/1, 14/1 lúc 20:00
  Chủ trang duyệt từng clip trên GitHub. Chỉ tạo khi laptop cá nhân bật. Trợ lý không nghe được
  Không quảng cáo, không chi tiền, không cắt ghép lại video cũ, không thêm "Út với Anh Hai"

SƠ ĐỒ chien-luoc/
  ke-hoach-tang-truong.md chiến lược, kế hoạch, quy tắc, phụ lục (file này)
  kich-ban-va-prompt.md   A gag bị loại; B Top 25; C 12 clip đầu, prompt, caption; D series;
                          E lịch mùa và keyframe; F phong cách nhà; G sáu clip đầu
  ghi-chu/00, 00b         số liệu gốc và ràng buộc
  ghi-chu/01b, 02, 03     thuật toán Reels; follow và lời mời; thị trường và mùa vụ
  ghi-chu/05b, 06, 07b    sản xuất miễn phí; cách đọc lạc quan; chính sách và rủi ro
  ghi-chu/08, 09 (+ .py)  kiểm chứng; mô phỏng, lịch, quy tắc (chạy lại .py ở Cổng 1)
  ghi-chu/11, 04          phản biện hướng khác; ngân hàng 74 gag (đã được kich-ban-va-prompt.md thay)
```

Khi các ghi chú mâu thuẫn, thứ tự ưu tiên là 00 và 00b, rồi vòng 2 (08, 09, 10, 11), rồi vòng 1. Giới hạn của dữ liệu: chỉ có 23 Reel, trong đó 4 Reel dính quảng cáo và 2 Reel chưa đủ 48 giờ, nên mọi xác suất ở đuôi đều mềm; phần lớn nguồn ngoài được đọc qua trích đoạn kết quả tìm kiếm chứ không mở trang gốc.

## 12. Nguồn

**Số liệu của trang và mô phỏng.** `ghi-chu/00_boi_canh.md`, `ghi-chu/00b_bo_sung_du_lieu.md` (Insights qua Windsor.ai), `ghi-chu/09_mo_phong_kpi.py`.

**Cách Facebook đếm và xếp hạng Reels.** [Meta Transparency Center: Facebook Reels AI system](https://transparency.meta.com/features/explaining-ranking/fb-reels/); [Meta for Creators: Introducing Views](https://creators.facebook.com/blog/introducing-views-to-simplify-content); [Rival IQ: Understanding Video Views](https://help.rivaliq.com/en/articles/10011700-understanding-video-views); [Emplifi: Facebook Reels data](https://emplifi.io/resources/facebook-reels-data/); [Shortimize](https://www.shortimize.com/blog/best-time-to-post-reels-on-facebook); [Socialinsider: Facebook benchmarks](https://www.socialinsider.io/social-media-benchmarks/facebook); [Influencer Marketing Hub, dẫn Metricool](https://www.influencermarketinghub.com/blog/instagram-reels-statistics).

**Nhãn AI của Meta.** [Meta Transparency Center: Transparency for AI-Generated Media](https://transparency.meta.com/enforcement/taking-action/transparency-for-ai-generated-media/); [Engadget](https://www.engadget.com/2333080/meta-will-start-penalizing-accounts-that-dont-label-realistic-ai-content/); [Social Media Today](https://www.socialmediatoday.com/news/facebook-expands-ai-disclosures/876232/); [Inquirer](https://technology.inquirer.net/150831/facebook-to-limit-reach-on-undisclosed-ai-content); [Relevant Audience](https://www.relevantaudience.com/meta/facebook-instagram-unlabelled-ai-content-recommendations/); [soloop](https://www.soloop.io/blog/meta-ai-image-label-rules); [Fanpage Karma](https://www.fanpagekarma.com/insights/ai-generated-instagram-posts-study/); [CBS](https://www.cbs.dk/en/latest/ai-labels-reduce-social-media-engagement); [Meta for Developers: video_reels](https://developers.facebook.com/docs/graph-api/reference/page/video_reels/); [Meta developer blog: Graph API v27](https://developers.facebook.com/blog/post/2026/11/04/introducing-graph-api-v27-and-marketing-api-v27/).

**Pháp luật Việt Nam.** [Thư Viện Pháp Luật: Decree 142/2026/ND-CP](https://thuvienphapluat.vn/van-ban/EN/Cong-nghe-thong-tin/Decree-142-2026-ND-CP-elaboration-on-Law-on-Artificial-Intelligence/707219/tieng-anh.aspx); [LuatVietnam: hai trường hợp bắt buộc gắn nhãn](https://luatvietnam.vn/tin-van-ban-moi/2-truong-hop-noi-dung-do-ai-tao-ra-bat-buoc-phai-gan-nhan-tu-01-5-2026-186-108836-article.html); [LuatVietnam: từ 1/3/2026](https://luatvietnam.vn/tin-van-ban-moi/tu-01-3-2026-hinh-anh-video-do-ai-tao-ra-phai-gan-dau-hieu-nhan-biet-186-107380-article.html); [Luật Long Phan](https://luatlongphan.vn/gan-nhan-noi-dung-ai); [Thư Viện Pháp Luật: Nghị định 147/2024](https://thuvienphapluat.vn/van-ban/Cong-nghe-thong-tin/Nghi-dinh-147-2024-ND-CP-quan-ly-cung-cap-su-dung-dich-vu-Internet-thong-tin-tren-mang-480755.aspx?anchor=dieu_57).

**Trẻ em, mồi tương tác, kiếm tiền.** [Meta: Child Sexual Exploitation, Abuse and Nudity](https://transparency.meta.com/policies/community-standards/child-sexual-exploitation-abuse-nudity/); [Meta: Oversight Board case](https://transparency.meta.com/oversight/oversight-board-cases/videos-of-teachers-hitting-children/); [Yahoo News](https://www.yahoo.com/news/us/articles/metas-ai-reels-show-crying-081100383.html); [Meta: Engagement Bait](https://transparency.meta.com/features/approach-to-ranking/content-distribution-guidelines/engagement-bait/); [Meta for Creators: monetization tips](https://creators.facebook.com/blog/new-tips-to-help-you-earn-on-facebook-content-monetization); [creatorpolicylog](https://creatorpolicylog.com/platforms/meta/).

**Lời mời theo dõi.** [Meta for Creators: Creator Dashboard web tools](https://creators.facebook.com/blog/creator-dashboard-web-tools); [Joe Youngblood: Send Invites trong Meta Business Suite](https://www.joeyoungblood.com/social-media/how-to-use-meta-business-suite-to-easily-bulk-invite-people-who-react-to-your-facebook-posts-to-follow-your-page/); [Social Media Today: Meta One](https://www.socialmediatoday.com/news/meta-adds-more-incentives-for-paying-users/827393/).

**Google Flow và sản xuất.** [Google Flow Help: watermark và điều kiện dùng](https://support.google.com/flow/answer/16353333); [Google Flow Help: Voices](https://support.google.com/flow/answer/16353334); [WaveSpeed](https://wavespeed.ai/blog/cost-and-billing/google-flow-pricing-2026/); [The GenAI Magazine](https://thegenaimagazine.com/google-flow-pricing-2026-credits-cost-per-video); [ToolColumn](https://www.toolcolumn.com/learn/is-google-flow-free); [aitecharchive](https://aitecharchive.com/articles/google-flow-50-free-credits-veo-3-1-guide-2026); [Tech Edition](https://www.techedt.com/google-adds-15-second-video-generation-and-scene-extension-features-to-flow); [dreamdrive](https://www.dreamdrive.ai/learn/google-labs/veo-longer-videos-flow-extend/); [Google AI Studio docs: Omni](https://aistudio.google.com/docs/omni); [google-gemini/gemini-skills](https://github.com/google-gemini/gemini-skills/blob/main/skills/gemini-omni-flash-api/SKILL.md); [morphic](https://morphic.com/resources/how-to/gemini-omni-flash-1-1-guide); [useapi.net](https://useapi.net/blog/260826); [Ayrshare](https://ayrshare.com/docs/media-guidelines/facebook_pages); [apipass](https://apipass.dev/blogs/google-flow-errors-troubleshooting-guide); [professionalstoolkit](https://professionalstoolkit.com/articles/is-google-flow-free); [Google Workspace ToS](https://workspace.google.com/terms/premier_terms-20241016/); [projedefteri: Google Vids](https://projedefteri.com/en/blog/is-google-vids-free/); [Dreamina AI trên X](https://x.com/dreamina_ai/status/2037080616093835319).

**Thị trường, mùa vụ, dư luận.** [The Star](https://www.thestar.com.my/aseanplus/aseanplus-news/2026/01/21/how-a-south-korean-youtuber-racked-up-100-million-subscribers-without-saying-a-word); [CafeF: lịch Tết 2027](https://cafef.vn/con-bao-nhieu-ngay-nua-den-tet-nguyen-dan-2027-188261201122023886.chn); [Tuổi Trẻ: Bắt bài](https://tuoitre.vn/bat-bai.html); [Tuổi Trẻ: Đau khổ](https://tuoitre.vn/dau-kho.html); [Znews](https://znews.vn/hot-girl-trung-ran-khoe-con-gai-duoc-li-xi-4-mieng-vang-gay-sot-post1629034.html); [VnExpress: Thần tượng nhầm nhân vật AI](https://vnexpress.net/than-tuong-nham-nhan-vat-ai-5040565.html).

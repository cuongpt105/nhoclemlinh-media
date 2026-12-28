# EP-0025, kế hoạch r2: "Bác sĩ nói nhỏ thôi nha!"

## 1. Nguồn và vì sao buồn cười
Ghi chú chữ `SRC-0022`. Ba kêu đau lưng để khỏi nhặt đồ chơi, nhờ "bác sĩ" Út nói giùm. Út khum tay nói nhỏ, Ba cúi xuống ghé tai: tự lộ là cúi được, tới hai lần.

## 2. Lời thoại theo giây (không đổi chữ nào)
1. 0,2 Mẹ (ngoài hình): Anh nhặt đồ chơi giùm em!
2. 4,1 Bố: Anh đau lưng, cúi không được!
3. 7,3 Bố: Bác sĩ, nói giùm Ba đi!
4. 10,5 Bé Út: Ba ơi, con nói nhỏ nè.
5. 15,4 Bé Út: Ủa! Ba cúi được rồi!
6. 18,1 Bố: Suỵt! Nói nhỏ thôi con!
7. 20,9 Bé Út: Dạ!
8. 24,0–27,3 Bé Út: Sẵn đó, Ba nhặt xe luôn nha.

## 3. Khung mở đầu, diễn biến, phản ứng cuối
- **Khung mở đầu** (ảnh mới, kèm `channel/setting/can-ho.png`): máy đứng chếch trước sofa, phía tay phải. Ba ngồi sofa nửa phải, ngả lưng, cầm điều khiển, mặt quay về ti vi **ở ngoài mép trái khung**. Út ngồi trên thảm sát bàn chân Ba, cũng nhìn ti vi, ống nghe xanh ở cổ. Khoảng mười món đồ chơi trên thảm; đúng một xe đỏ trước mũi chân Ba. Sau sofa: bàn ăn, cửa ban công. Bộ 2.
- **Diễn biến** (`03-ops/r2-scene.json`): Ba đặt điều khiển xuống nệm → **cười 1** (2,6–4,1): ôm thắt lưng, ngồi cứng đơ, nhăn mặt → nói vọng với Mẹ, che miệng nhờ bác sĩ → Út khum tay nói nhỏ → **cười 2** (13,2–15,4): Ba gập người sát đầu Út → Út reo, Ba bật thẳng, suỵt → "Dạ!", khum tay lại → **cười 3** (22,2–24,0): Ba cúi lần hai → Út nhờ nhặt xe.
- **Phản ứng cuối** (27,3–30): Út chống hai tay lên hông; Ba còn gập người, cười méo, tay dừng trên xe.
- **Khác kịch bản:** mở đầu coi ti vi, Út ngồi, nhiều đồ chơi, máy chếch (kịch bản: Ba cười với Út, Út đứng, một xe, máy nhìn nghiêng); lần cúi hai ở 22,2 (21,8); bỏ ba nhịp phụ.

## 4. Thao tác trả phí và credit
Recipe `RCP-0001@8`, đường `cli`, tài khoản `hf-plus`. **Video: happy_wan 480p** (`video_draft`, 30 giây, 9:16).

| Bước | Số thao tác | Báo giá | Tối đa |
|---|---|---|---|
| keyframe | 2 | 4 | 4 |
| line | 4 | 1.2 | 1.2 |
| video | 1 | 30 | 30 |

Cả bản: báo giá 35.2, tối đa 35.2; trần của tập 310.
- Ảnh chưa đạt thì phiên tạo lại, tối đa 3 lượt mỗi tập (đã dùng 2), mỗi lượt giá một ảnh, ngoài tổng trên.
- Giọng: bảy câu giữ lượt đã có; câu 3 làm lại (OP-1915 cao hơn mẫu `bo.mp3` 9.8 nửa cung), tối đa 4 lượt.
- Một bản nháp, luôn chờ chủ kênh xem; bản cuối là nó phóng to, 0 credit.

## 5. Yêu cầu của chủ kênh
**APR-0524** "làm lại video bằng mục video_draft (happy_wan 480p), bỏ Muse vì video không đạt; ảnh mở đầu cũng không đạt, làm ảnh mới, trên sàn phải có nhiều đồ chơi của Út, Ba và Út ngồi ở ngoài phòng khách, Ba đang coi ti vi". Đáp ứng: video dùng `video_draft`, không còn Muse · ảnh mới bằng hai thao tác keyframe với `r2-keyframe.prompt.txt`, bỏ OP-1940 · "About ten chunky, colourful toddler toys…" ở cả hai prompt · kèm `can-ho.png`, Ba ngồi sofa, Út ngồi thảm · điều khiển trong tay, mặt quay về ti vi ở khung mở đầu và nhịp 0,2.

## 6. Lần đầu của kênh
Bốn thứ mới cùng lúc nên có thể phải làm lại bản nháp: Ba gập người ghé tai Út ngồi dưới thảm, hai lần; máy chếch trước sofa; điều khiển đặt xuống nệm; ống nghe đồ chơi (chưa có ảnh trong `channel/props/`). Cách ít thứ mới hơn: Út đứng cạnh sofa, Ba chỉ nghiêng người.

## 7. Điều chưa chắc và rủi ro
- **Ti vi không lọt khung:** muốn thấy thì phải quay ngang phòng, mặt nhỏ và nghiêng; phiên chọn thấy rõ mặt. Chủ kênh muốn thấy ti vi thì nói ở cổng bản nháp.
- Ba đạo cụ (bible: tối đa 2), cộng đồ chơi theo yêu cầu.
- Giọng: câu 6 máy chép thiếu "Suỵt" ở cả ba lượt, giữ OP-1927, nhờ chủ kênh nghe. Câu 3, 4, 8 nói nhỏ: chưa ai nghe.
- Mặt nhỏ hơn r1 vì khung lấy cả thảm đồ chơi.

## 8. Rủi ro ảnh và danh sách soi ảnh
Lượt 1: 3 rủi ro cao (Ba nhìn máy, gian bếp sau lưng, miệng há), sửa cả 3. Lượt 2: 0 cao.
- **Ở ảnh của kênh:** `can-ho.png` chụp thẳng mặt sofa, có sàn gỗ, bàn trà, bốn người, gian bếp: ảnh có thể ra góc thẳng hoặc lộ các thứ đó. Chắc nhất: chủ kênh đổi ảnh đó ở nền (tập làm lại từ P1).
- **Vừa, còn mở:** khung chật, Út có thể che xe; màu áo lệch theo ảnh chân dung.

**Bắt buộc:** không dao, lửa, đồ nấu, bàn trà, ấm trà; mặt quầy lọt khung thì trống · đúng hai người · sofa chạy chéo, nền là bàn ăn và cửa ban công · Ba trên sofa nửa phải, mặt quay về mép trái, không nhìn máy, môi khép, điều khiển đen ở tay xa máy · trên đầu Ba trống từ nửa cái đầu · Út ngồi thảm sát bàn chân Ba, không che xe, thấy hai mắt và miệng, tay trống, một ống nghe xanh ở cổ · mặt hai người đủ lớn để đọc nét mặt · từ sáu món đồ chơi · đúng một xe đỏ, trọn trong khung, trước mũi chân Ba · thảm kín tới chân sofa · mặt giống chân dung, Ba áo xanh xám, Út áo cam · không màn hình ti vi có chữ hay logo.

**Trang trí:** đủ mười món, mặt gấu trên áo, số ngón tay.

## 9. Rủi ro video và danh sách soi bản nháp
Lượt 1: 3 rủi ro cao, sửa 2. Bản cuối còn 1 cao (ba lượt: xem đầu `r2-plan-critique.md`).
- **Ở kịch bản (cao):** cúi ở 14, thẳng ở 19, cúi ở 23,5; model có thể gộp hai lần cúi hoặc cúi nông. Chắc nhất là sửa kịch bản; phiên giữ vì lần cúi hai là trò chính.
- **Vừa, còn mở:** nhép nhầm người ở câu 1, câu 8; mặt nhỏ; ảnh ra góc thẳng thì chữ chỉ hướng lệch; tay Ba chạm xe; ti vi ngoài khung. Prompt chưa ghi độ dài thật từng câu (L-0021).

**Bắt buộc:** 0 và 15: khung như ảnh mở đầu, máy yên, chỉ hai người, không ti vi · 0,2–2,6: chỉ tiếng Mẹ, hai miệng ngậm, không nhìn máy · 2,6–4,1: Ba thẳng cứng, tay ôm sau hông, nét nhăn đọc được, đầu không bị cắt · 4,1–10,1: miệng Ba còn thấy ở câu 2 và 3, một ống nghe ở cổ Út · 10,5–13,2: Út khum tay, miệng khớp câu 4, đầu Ba còn cao · 14: Ba gập, đầu ngang đầu Út, mắt nhìn đồ chơi, tay không chạm thảm hay đồ chơi · 15,4–17,8: miệng Út khớp câu 5 · 19–22: lưng Ba thẳng hẳn · 23–23,5: Ba gập lần hai, Út vẫn ngồi · 24,0–27,3: miệng Út khớp câu 8, không khuất sau đầu Ba; miệng Ba ngậm, không nhìn máy · 27,3–30: Út chống hông, tay Ba dừng trên xe · 0 và 30: một xe đỏ, chưa ai chạm · cả cảnh: không đồ chơi nào bị cầm, Út không đứng dậy, không dao.

**Trang trí:** điều khiển nằm yên, Út nhìn xe ở 22,2–24, cười méo ở 28, tiếng model tự thêm.

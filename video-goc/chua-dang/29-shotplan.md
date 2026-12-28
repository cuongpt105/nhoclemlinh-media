# EP-0029, kế hoạch r2: "Bụng Ba kêu gì?" (làm lại video theo APR-0569)

## 1. Nguồn và vì sao buồn cười
Ghi chú chữ `SRC-0026`. Ba than bụng kêu, nhờ bác sĩ Út nghe giùm. Đang nghe, Út thấy đĩa bánh của Ba, rồi báo kết quả đúng thứ mình thèm: bụng Ba kêu Ba chia bánh cho con. Ba ôm đĩa cãi, Út bẻ lại: Ba đâu có ống nghe.

## 2. Lời thoại theo giây (kịch bản r3, APR-0572)
1. 3,0 Ba: Bác sĩ ơi, bụng Ba kêu quá.
2. 6,5 Bé Út: Để bác sĩ nghe coi.
3. 9,8 Ba: Nó kêu gì vậy?
4. 13,7 Bé Út: Nó kêu Ba chia bánh cho con.
5. 18,7 Ba: Bụng Ba đâu có nói vậy!
6. 20,9 Bé Út: Ba đâu có ống nghe!

Lời giữ nguyên từng chữ. Câu 1 đổi "!" thành "." để Ba than nhẹ, giọng trầm lại.

## 3. Khung mở đầu, diễn biến, phản ứng cuối
- **Khung mở đầu:** dùng lại ảnh `04-keyframe/OP-2102.png`, không tạo ảnh mới. Hai cha con mặc Bộ 2. Video: happy_wan 480p, 30 giây, 9:16.
- **Diễn biến** (`03-ops/r2-scene.json`): Ba coi ti vi, xoa bụng, Út tự nghe bụng mình → Ba khựng, nhìn bụng → câu 1 → Ba đưa đĩa ra đầu gối bên phải cho trống chỗ, Út áp đầu nghe lên bụng Ba, gật → câu 3 → **cười 1** (10,9–13,7) → câu 4 → **cười 2** (16,0–18,7) → câu 5 → câu 6.
- **Cười 1:** đầu Út quay hẳn sang đĩa bánh trên gối Ba, nhìn hơn một giây, rồi ngẩng lên, mắt tròn xoe, miệng hé.
- **Cười 2:** Ba nhìn đĩa, mắt to, miệng hé, hai tay kéo đĩa từ đầu gối về sát bụng, ngả người né Út.
- **Phản ứng cuối** (22,6–30): Ba nhìn đầu nghe, bật cười, đưa đĩa. Út lấy một bánh, cắn một miếng nhỏ. **Cười 3** (28–30): Út nhai, gật nghiêm y như lúc khám, Ba cười.
- **Vật đổi chỗ:** bánh: đĩa 2 → đĩa 1, tay Út 1 (25,4–26,6) → chiếc trong tay Út mất một miếng nhỏ. Đĩa: trước bụng Ba → đầu gối bên phải → sát bụng Ba → trước bụng Út, luôn trong tay Ba.
- **Khác kịch bản:** thêm việc Ba đưa đĩa ra đầu gối. Trong ảnh đĩa đã ở sát bụng nên cú kéo về khó thấy, và đầu nghe nằm ngay trên đĩa nên không rõ Út nhìn gì. Lúc nghe Út nhìn Ba, không nhìn xa. Đoạn kết sớm hơn khoảng nửa giây để đủ giờ nhai và gật.

## 4. Thao tác trả phí và credit
Recipe `RCP-0001@8`, đường `cli`, tài khoản `hf-plus`.

| Bước | Số thao tác | Báo giá | Tối đa |
|---|---|---|---|
| line | 8 | 2.4 | 2.4 |
| video | 1 | 30 | 30 |

Cả bản: báo giá 32.4, tối đa 32.4; trần của tập 310.

- Chỉ đọc lại câu 1 và câu 3 của Ba. Câu 2, 4, 5, 6 giữ lượt đọc cũ. Mỗi câu một lượt; ba lượt sửa chỉ chạy khi lượt trước sai lời hay lệch giọng.
- Một bản nháp, chờ chủ kênh xem; bản cuối là nó phóng to, 0 credit.

## 5. Yêu cầu của chủ kênh: APR-0569
| Lời chủ kênh | Bản này |
|---|---|
| "giọng Ba các câu không giống nhau, lúc trầm lúc giống Mẹ" | Đo cao độ: câu 1 và 3 cũ cao hơn mẫu nhiều nên đọc lại; câu 5 gần mẫu nên giữ. Prompt: ba câu cùng một giọng nam trầm. |
| "giọng rè, có nhạc trong video" | Rãnh thoại vốn sạch, nhạc do model video thêm. Prompt: tiếng duy nhất là rãnh, giữa các câu im lặng. Bản nháp sẽ được đo tiếng nền; vẫn còn thì làm thêm bản thay tiếng (0 credit). |
| "Út phải liếc đĩa bánh rồi tròn mắt trước khi nói" | Cười 1, nhịp riêng 2,8 giây trước câu 4. |
| "Ba phải kéo đĩa sát vào bụng" | Cười 2, nhịp riêng 2,7 giây. |
| "Ba nói quá sớm ở đầu video" | Câu 1 từ giây 2,2 dời sang 3,0; hai nhịp hình trước đó. |
| "Làm lại video bằng happy_wan" | `video_draft` = happy_wan. |

## 6. Lần đầu của kênh
- Đĩa đổi chỗ ba lần trong tay Ba: soi 6–8 và 16–26 giây. Ống nghe trong tai và cắn bánh có đếm số thì bản r1 đã làm đúng.

## 7. Điều chưa chắc và rủi ro
- **Model hay nói sớm hơn rãnh** (r1: câu 1 sớm 1,1 giây, câu 6 sớm 3,1 giây), nên nhịp cười dễ bị ngắn lại. Mỗi hành động gắn với câu nói để vẫn đúng thứ tự.
- **Nhạc và tiếng rè do model tự thêm:** prompt chỉ giảm được, không chắc hết.
- Câu 1 đọc lại dài quá 3,5 giây thì dời nhịp trước khi gửi video.
- Prompt không nhắc ti vi để khỏi có tiếng ti vi; chỉ thấy Ba nhìn ra ngoài khung.
- **Giọng Ba trong video có thể lệch rãnh:** r1 lệch theo đúng lượt đọc, nên sửa ở lượt đọc trước.
- Nếu câu 1, 3 đọc lại vẫn cao thì phiên lấy lượt gần mẫu và nêu ở báo cáo.
- Video dùng ảnh mở đầu làm ảnh tham chiếu, nên khung đầu có thể khác ảnh đôi chút.
- Câu 6: máy chép bốn lượt đọc thành "nha"; trong video r1 máy chép đúng "nghe".
- Út đứng, không ngồi thảm, vì phải với tới bụng Ba.
- Trên thảm ít món đồ chơi hơn mức tám tới mười của bible, theo ảnh đã chọn.
- Chữ cần nghe riêng: "bác sĩ", "kêu", "chia bánh", "ống nghe".

## 9. Rủi ro video và danh sách soi bản nháp
Lượt 1: 4 rủi ro cao. Hai cái về hình đã đổi dàn cảnh, còn mức vừa. Lượt 2 còn 2 cao, đều là thói quen của model, prompt không chắc sửa được:
- **Cao:** lời sớm hơn rãnh 1–3 giây, làm Ba nói sớm và ngắn mất cười 1, cười 2.
- **Cao:** tự thêm nhạc, tiếng nền. Còn thì thay tiếng, 0 credit.
- Vừa: cú kéo đĩa đi về phía máy nên khó thấy · Út quay sang đĩa mà không cúi rõ · bốn việc trong 6,2–8,0 · giọng Ba câu 3 chỉ đọc lại nguyên chữ.

**Bắt buộc:** 0–3: chưa ai nói; Ba xoa bụng, khựng, nhìn bụng · cả clip: không nhạc, không rè · 3 · 9,8 · 18,7: ba câu của Ba cùng một giọng nam trầm · 6,2–8: đĩa ra đầu gối, đầu nghe ngoài áo Ba · 10,9–13,7: Út nhìn đĩa rồi tròn mắt, xong mới nói · 16–18,7: hai tay Ba kéo đĩa về sát bụng, vẫn 2 bánh · 20,4–23,9: Út giơ đầu nghe, Ba bật cười · 23,9–26,6: Út lấy đúng 1, đĩa còn 1 · 26,6–30: bánh khuyết một miếng, Út nhai, gật nghiêm · đúng miệng người nói, không ai nhìn máy · 0 và 15: khung, phòng như ảnh, mặt bếp không nồi, dao, lửa.

**Trang trí:** cái gật ở 8–9,8, mức ngả người, gân bánh, số đồ chơi.

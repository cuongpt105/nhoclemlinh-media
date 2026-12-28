# EP-0027, kế hoạch r1: "Bông ăn đó Mẹ!"

Phiên tự duyệt theo ủy quyền APR-0494 (chủ kênh đi ngủ). Bản nháp chờ chủ kênh xem.

## 1. Nguồn và vì sao buồn cười
Ghi chú chữ `SRC-0024`, tập lẻ của loạt "Đừng nói Mẹ nha". Ba ăn hết bánh của Mẹ, dặn Út đổ cho cún Bông. Út làm đúng lời dặn; Mẹ trêu khỏi cho Bông ăn tối thì Út dang tay bênh Bông và lộ hết chuyện của Ba.

## 2. Lời thoại theo giây (đúng kịch bản r1, APR-0545)
1. 3,2 Bố: Mẹ hỏi thì nói Bông ăn nha!
2. 6,2 Mẹ (ngoài hình): Ai ăn hết bánh của Mẹ?
3. 8,5 Bé Út: Dạ, Bông!
4. 11,2 Mẹ (ngoài hình): Bông biết mở hộp hả?
5. 13,4 Bé Út: Ba mở giùm Bông.
6. 15,5 Mẹ (ngoài hình): Vậy Bông khỏi ăn tối ha?
7. 19,7 Bé Út: Bông chưa ăn bánh mà!
8. 22,4 Mẹ (ngoài hình): Sao con biết?
9. 23,9 Bé Út: Bông xin hoài, Ba đâu có cho!

Không bỏ lượt lời nào của ghi chú. Câu 7 của ghi chú là "Bông đói mà!"; chữ "đói" giọng của kênh đọc sai cả 4 lượt nên đã đổi.

## 3. Khung mở đầu, diễn biến, phản ứng cuối
- **Khung mở đầu** (`03-ops/r1-keyframe.prompt.txt`): máy ngang mắt Út, nhìn thẳng sofa. Ba ngồi sofa bên phải, đang nhai, nhìn ti vi ngoài mép trái, hộp trắng mở nắp, trống, trên đùi. Út ngồi xếp bằng trên thảm ở giữa, trước chân Ba, tay trên xe đỏ. Bông nằm thảm bên trái, ngay sau Út, cách một gang tay, ngước nhìn hộp. Bộ 2.
- **Diễn biến** (`03-ops/r1-scene.json`): Bông xin, Ba mắt vẫn coi ti vi, chìa lòng bàn tay chặn lại, Út thấy → Ba mò hộp, tay ra không → Ba dặn Út → Mẹ hỏi → "Dạ, Bông!" → **cười 1** (9,6–11,2): Út đưa tay ngửa giới thiệu Bông, Ba gật gù → Ba đóng nắp, ôm hộp trước ngực → "Ba mở giùm Bông." → Mẹ trêu → **cười 2** (17,9–19,6): Út hoảng, dang hai tay làm hàng rào trước Bông → "Sao con biết?" → Út đặt tay lên vai Bông, khai.
- **Phản ứng cuối, cười 3** (26,7–30): dứt chữ "cho!", Ba đứng hình, rồi từ từ đưa hộp lên che kín mặt (khoảng 28,4); Út vẫn giữ tay trên vai Bông.
- **Mẹ** đứng ngoài mép phải khung, gần máy. Nhìn Mẹ là quay mặt hơi chếch phải, không nhìn máy.
- **Khác nguồn:** ghi chú để Mẹ ở bếp; bếp nằm sau sofa nên Mẹ đi ra đứng phía trước, để tay Út và cái hộp chắn đúng phía Mẹ mà người xem vẫn thấy.
- **Khác chữ kịch bản, cho dễ quay:** Ba chìa tay chặn thay cho nhích hộp; tay ra không thay cho nghiêng lòng hộp về máy; bỏ cái liếc của Ba lúc dặn; Út giới thiệu bằng một tay; lúc hoảng Út mím môi thay cho há miệng (dễ sinh tiếng); câu 9 Út đặt tay lên vai Bông thay cho dang tay lần hai (bé 2 tuổi không giữ tay ngang được 6 giây), nên cảnh kết chỉ còn Ba che mặt, Út giữ Bông.

## 4. Thao tác trả phí và credit
Recipe `RCP-0001@8`, đường `cli`, tài khoản `hf-plus`. **Video: happy_wan 480p** (`video_draft`, 30 giây, 9:16).

| Bước | Số thao tác | Báo giá | Tối đa |
|---|---|---|---|
| keyframe | 2 | 4 | 4 |
| line | 36 | 10.8 | 10.8 |
| video | 1 | 30 | 30 |

Cả bản: báo giá 44.8, tối đa 44.8; trần của tập 310.
- Hai lượt ảnh cùng prompt; lượt hai chỉ chạy khi ảnh đầu không đạt. Vẫn chưa đạt thì phiên tạo lại với prompt đã sửa, tối đa 3 lượt, mỗi lượt giá một ảnh, ngoài tổng trên.
- Mỗi câu một lượt giọng; ba lượt sửa chỉ chạy khi máy chép sai.
- Một bản nháp; bản cuối là nó phóng to, 0 credit.

## 6. Lần đầu của kênh
Bản này thử ba thứ mới cùng lúc nên dễ phải làm lại bản nháp. Cách ít thứ mới hơn: bỏ động tác dựng hộp che mặt, Ba chỉ ôm hộp nhìn chỗ khác.
- Hộp dựng lên che mặt: soi 26,7–30, tay và hộp không méo, mặt khuất hẳn.
- Bông nằm trong khung suốt 30 giây cạnh một người liên tục đưa tay: soi cỡ, chỗ nằm, bốn chân.
- Út dang ngang hai tay trước Bông (17,9–22,3), rồi đặt tay lên vai Bông (23,9–30): tay không cắt mặt Bông, không lún vào lông.

## 7. Điều chưa chắc và rủi ro
- Model chỉ dùng ảnh mở đầu làm tham chiếu, nên giây 0 của video có thể khác ảnh đôi chút.
- Lời trong video có thể lệch rãnh; mỗi hành động gắn với câu nói để lệch vẫn đúng thứ tự.
- Bốn câu của Mẹ ngoài hình: model có thể cho Ba hay Út mấp máy theo.
- Giọng Ba hay cao hơn mẫu `bo.mp3`: phiên đo cao độ câu 1 trước khi nhận rãnh.
- Chữ cần nghe riêng: "giùm", "chưa ăn", "xin hoài", "Bông".
- Không gửi `channel/setting/can-ho.png`: khung gần, và ảnh đó có bốn người, bàn trà, sofa chân gỗ, dải sàn. EP-0026 làm vậy và phòng ra đúng.
- Hộp bánh và Bông chưa có ảnh riêng trong `channel/props/`, nên tả bằng chữ; một ảnh Bông sẽ giúp Bông giống nhau giữa các tập.
- Bàn trà không có trong khung (đã dời cho Út có chỗ chơi); nền là cửa ban công và ghế bàn ăn, không thấy bếp.

## 8. Rủi ro ảnh và danh sách soi ảnh
Agent nêu 8 rủi ro cao qua hai lượt, đã sửa cả 8. Còn lại: ảnh chân dung Út đang cười nên miệng có thể hé (chắc nhất: ảnh ngậm miệng ở nền).
- **Bắt buộc:** đúng hai người, một cún · Ba nửa phải, mắt ra ngoài mép trái, miệng ngậm · một hộp trắng mở nắp, trống, không chữ, đủ che mặt · Út ngồi giữa, dáng 2 tuổi, ngậm miệng, không nhìn máy, hai bên có chỗ dang tay · Bông bên trái, trong tầm tay Út, đầu không cao hơn bụng Út, thấy trọn đầu, đúng số chân · thảm kín · Bộ 2 · mặt giống chân dung · đủ ngón · không vật nhỏ, nóng, sắc.
- **Trang trí:** bản lề, vụn bánh, số đồ chơi, nền, hướng nhìn chính xác của Bông.

## 9. Rủi ro video và danh sách soi bản nháp
Agent nêu 6 rủi ro cao qua hai lượt, đã sửa cả 6. Còn mức vừa, giữ và soi: Út giữ tay ngang 4,4 giây; tay ra không ở 1,9–3,2; nắp hộp gập; hộp che mặt; miệng mấp máy theo lời Mẹ.
- **Bắt buộc:** 0–1,9 lòng bàn tay chặn Bông · 1,9–3,2 tay ra không · 3,2–6,1 thấy miệng Ba · 6,2; 11,2; 15,5; 22,4 Ba và Út ngậm miệng khi Mẹ nói · 9,6–11,2 Út giới thiệu Bông, không ai nói · từ 11,2 hộp đóng, chỉ một hộp · 17,9–22,3 mặt Út hoảng, hai tay dang, thấy mặt Bông · 23,8–30 tay trên vai Bông, không méo · 26,7–30 hộp kín mặt, giữ ít nhất 1 giây · cả clip một Bông, bốn chân; Mẹ không vào khung.
- **Trang trí:** Bông vểnh tai, Ba gật gù, tóc Ba trên hộp, đồ chơi, nền.

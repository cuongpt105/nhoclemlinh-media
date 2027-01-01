# Viết prompt đúng từ đầu, để không mất credit

Lập 1/1/2027, sau clip "Remote khủng long" bị hai cái remote và tốn 48 credit. Anh Cường yêu cầu: prompt phải cụ thể, đúng từng chi tiết trước khi bấm tạo.

## Vì sao clip đó hỏng
| Lỗi trong khâu chuẩn bị | Hậu quả |
|---|---|
| Ảnh mở đầu để khủng long ở tay XA Ba | Muốn đưa cho Ba, Út phải đổi đồ giữa hai tay |
| Prompt không ghi tay nào cầm gì | Máy tự đoán, vẽ ra hai remote |
| Bốn hành động trong 8 giây | Máy làm chồng các bước lên nhau |
| Chỉ khóa khung đầu, không khóa khung cuối | Không có gì buộc máy phải về đúng trạng thái |
| Ghi "chỉ có một remote" ở cuối prompt | Câu nhắc số lượng không cứu được động tác bị kẹt |

## Năm bước trước khi bấm Approve
1. **Diễn thử bằng bảng đồ vật.** Ghi từng mốc giây: mỗi bàn tay đang cầm gì. Món nào phải đổi từ tay này sang tay kia trong cùng một người thì sửa kịch bản, không quay.
2. **Xếp đồ đúng bên ngay trong ảnh mở đầu.** Món đưa cho ai thì nằm sẵn ở tay gần người đó. Ảnh tĩnh miễn phí nên vẽ lại tới khi đúng.
3. **Mỗi lượt tạo một hành động chính.** Câu chuyện hai hành động thì làm hai đoạn ngắn rồi ghép.
4. **Khóa cả khung đầu và khung cuối.** Vẽ trước ảnh kết của từng đoạn. Ảnh kết của đoạn 1 là ảnh mở đầu của đoạn 2.
5. **Gửi anh Cường xem ảnh khóa và kịch bản.** Anh gật rồi mới dùng credit.

## Khuôn prompt
- Mở đầu: ảnh đầu, ảnh cuối, số giây, 9:16, một cú máy đứng yên.
- **Trạng thái tay**: bên trái khung hình, bên phải khung hình, cầm gì, mấy cái. Dùng "left side of the picture", không dùng tay trái tay phải của nhân vật.
- **Một hành động**: ai, tay nào, món nào, đi từ đâu tới đâu, ai buông, ai nắm.
- **Tay còn lại làm gì**: nói rõ là đứng yên.
- **Mắt nhìn đâu**: từng người.
- **Đồ vật luôn thấy được**: không đi sau lưng, không bị che.
- Tiếng từng động tác. Không thoại, không nhạc, không chữ.
- Không tả lại phòng, quần áo: ảnh đã có.

## Bảng chấm trước khi bấm (thiếu một ô là chưa bấm)
- [ ] Không ai phải đổi đồ giữa hai tay mình
- [ ] Mỗi món ghi rõ số lượng và nằm ở tay nào, bên nào
- [ ] Đúng một hành động chính
- [ ] Có ảnh đầu và ảnh cuối, đồ vật đếm đủ ở cả hai
- [ ] Mỗi người có hướng nhìn
- [ ] Anh Cường đã xem ảnh khóa
- [ ] Giữ lại đủ credit cho một lần làm lại

Nguồn tham khảo: trợ giúp Google Flow (khung đầu và khung cuối), tài liệu Gemini Omni Flash (nội suy khung đầu cuối, 3 tới 10 giây), bài DomoAI về một hành động mỗi prompt.
Giới hạn: làm vậy giảm lỗi chứ không hết hẳn.

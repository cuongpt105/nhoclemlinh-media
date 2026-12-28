# 01. Cơ chế phân phối và xếp hạng Facebook Reels cuối 2026 (cho trang nhỏ ~500 follower)

Ghi chú nghiên cứu ngày 2026-12-28. Phục vụ KPI 20 ngày (29/12 đến 17/01): +100.000 view và +500 follower, tự nhiên, không chi tiền. Bản này được viết độc lập với `01b_thuat_toan_reels.md` trong cùng thư mục; hai bản trùng kết luận chính, bản này bổ sung phần suy luận từ số liệu trang và vài nguồn khác.

Cách đọc nhãn độ tin cậy ở đầu mỗi dòng:
- **[Meta]** = Meta tự công bố (about.fb.com, creators.facebook.com, transparency.meta.com, engineering.fb.com, tài liệu Graph API).
- **[Bên thứ ba]** = báo ngành hoặc nghiên cứu dữ liệu có nêu nguồn, cỡ mẫu.
- **[Bên thứ ba, yếu]** = blog không nêu nguồn gốc số liệu, chỉ để tham khảo.
- **[Suy luận]** = tôi tự suy ra từ các dòng trên cộng với số liệu trang trong `00_boi_canh.md`.
- **[Cũ]** = nguồn trước giữa 2025, có thể đã lỗi thời.

**Việc gấp nhất tìm được (chi tiết ở mục 9):** từ 02/12/2026 Meta loại nội dung AI trông như thật mà không gắn nhãn AI khỏi mọi bề mặt đề xuất, và có thể loại cả Trang. Trang Nhóc Lém Lỉnh ra đời 06/12, toàn video AI tả thực, và công cụ đăng qua Windsor.ai không có tham số gắn nhãn AI (tôi đã mở schema công cụ để kiểm tra). Vì gần như toàn bộ view của trang đến từ đề xuất cho người lạ, đây là rủi ro lớn nhất đối với KPI và phải kiểm tra trước mọi tối ưu khác.

---

## 1. "View" trên Facebook được đếm thế nào? Replay và vòng lặp có tính không, có bị phạt hay được thưởng không?

### Takeaway
Với Reels, một view là một lần video bắt đầu phát, không cần ngưỡng 3 giây, và lượt phát lại cũng cộng vào view. Meta không công bố hình phạt nào cho Reels ngắn lặp lại; ngược lại, "xem lặp" là một tín hiệu đầu vào của hệ thống xếp hạng, nhưng Meta có khuyên tránh video quá ngắn ít giá trị.

### Cited Findings
- [Meta] Từ 14/11/2024, Views là chỉ số chính cho reels, video, bài ảnh, bài chữ và story. Với reels và video, Plays được đổi tên thành Views, cách tính giữ nguyên (số lần reel được phát), và chỉ số Replays riêng bị bỏ đi (tức là gộp vào Views). | Nguồn: [Meta for Creators, Introducing Views](https://creators.facebook.com/blog/introducing-views-to-simplify-content)
- [Meta] Với ảnh, bài chữ và story, view là số lần bài hiện trên màn hình, tính cả lần xem lặp: một người xem một ảnh ba lần trong ngày là ba view. | Nguồn: [Meta for Creators](https://creators.facebook.com/blog/introducing-views-to-simplify-content)
- [Meta] Watch time có tính cả thời gian xem lại; các chỉ số 3-second views, 1-minute views và Reach không đổi. | Nguồn: [Meta for Creators](https://creators.facebook.com/blog/introducing-views-to-simplify-content)
- [Bên thứ ba] Theo tài liệu Graph API của Meta mà PPC Land trích lại, `fb_reels_total_plays` đếm mọi phiên phát từ 1 mili giây và gồm cả replay, còn `blue_reels_play_count` loại replay. | Nguồn: [PPC Land](https://ppc.land/video-plays/)
- [Bên thứ ba] Các công cụ đo lường định nghĩa "initial plays" là lần phát đầu tiên (từ 1 ms, không tính replay) và "replays" là lần phát lại trong cùng phiên. | Nguồn: [Sprinklr glossary](https://www.sprinklr.com/help/articles/facebook-reporting-glossary/facebook-reels-glossary/6682bc63614893335bafea48), [Rival IQ](https://help.rivaliq.com/en/articles/10011700-understanding-video-views)
- [Bên thứ ba] Từ khi mọi video trên Facebook đều là Reels (giữa 2025), view video được đếm gần như ngay khi video bắt đầu phát, thay cho ngưỡng 3 giây cũ. | Nguồn: [Social Media Today](https://www.socialmediatoday.com/news/how-social-platforms-measure-video-view-counts-infographic/751437)
- [Bên thứ ba, yếu] Facebook chỉ tự phát lặp các video từ 30 giây trở xuống (nêu trong một bài giải thích chỉ số quảng cáo ThruPlay, chưa đối chiếu được với tài liệu Meta). | Nguồn: [Relevant Audience](https://www.relevantaudience.com/facebook-ads/what-is-thruplay-meta-ads/)
- [Meta] Thẻ hệ thống Facebook Reels liệt kê "số reel người dùng xem lặp" và "reel của tác giả được xem lặp" trong các tín hiệu đầu vào cho dự đoán "xem hơn 10 giây" và "thời gian ở lại Reels sau video". Không có dòng nào mô tả phạt vòng lặp. (Bản tôi đọc được là bản lưu ghi ngày cập nhật 12/03/2025.) | Nguồn: [Transparency Center, Facebook Reels AI system](https://transparency.meta.com/features/explaining-ranking/fb-reels/)
- [Meta] Lời khuyên tháng 7/2025: video dài bao nhiêu cũng được, nhưng nên tránh video rất ngắn mang lại ít giá trị cho người xem; kể chuyện chân thực hoạt động tốt hơn. | Nguồn: [Meta for Creators, Combating unoriginal content](https://creators.facebook.com/blog/combating-unoriginal-content)

### Inferences
- [Suy luận] Con số "lượt xem (plays)" trong bảng của trang đã gồm replay (Tít Tót: 30k trên 76,7k là replay), nên KPI 100.000 view được hưởng lợi trực tiếp từ vòng lặp. Một clip 8 giây lặp mượt có thể sinh 1,5 đến 2 view cho mỗi người xem thật, trong khi video 24 giây hiếm khi được xem lại hai lần.
- [Suy luận] Replay làm tăng view nhưng không làm tăng follow: tỉ lệ follow của trang tính trên lượt phát đầu (0,17%). Clip 8 giây vì thế là công cụ kéo view, còn follow vẫn phụ thuộc vào số người mới chạm tới và việc họ nhận ra nhân vật.
- [Suy luận] Rủi ro của clip 8 giây không phải là "bị phạt vì lặp" mà là bị xếp vào nhóm "rất ngắn, ít giá trị" nếu không có mở, thắt, kết rõ ràng. Mỗi clip 8 giây nên là một trò đùa trọn vẹn, khung hình cuối nối tự nhiên về khung hình đầu.

### Gaps
- Không tìm thấy phát biểu nào của Meta về việc thời gian xem lặp được cộng thế nào vào các dự đoán xếp hạng (ví dụ xem 8 giây hai lần có được tính là "xem hơn 10 giây" hay không).
- Các câu kiểu "xem 1,5 lần là được đẩy mạnh" hay "Loop Factor" trên blog marketing ([ví dụ](https://www.socialpilot.co/blog/facebook-algorithm)) không dẫn được nguồn Meta, không nên dùng làm căn cứ.

---

## 2. Meta nêu những tín hiệu xếp hạng nào cho Reels năm 2025-2026, tín hiệu nào nặng nhất?

### Takeaway
Meta công bố danh sách dự đoán (xem bao lâu, xem hết, xem hơn 10 giây, thích, chia sẻ, follow tác giả, bỏ qua dưới 3 giây, ẩn hoặc "xem ít hơn") nhưng không công bố trọng số. Từ 01/2026 có thêm lớp "mức khớp sở thích thật" học từ khảo sát người xem, làm giảm lợi thế của nội dung chỉ câu tương tác và tăng cơ hội cho nội dung ngách, rõ chất riêng.

### Cited Findings
- [Meta] Thẻ hệ thống Facebook Reels (bản lưu 12/03/2025) nêu các dự đoán: bấm xem toàn màn hình; xem hơn 10 giây ở toàn màn hình; chia sẻ qua WhatsApp; xem hết video; bấm thích; follow tác giả; thời lượng xem; thời gian ở lại Reels sau video; xem hơn 10 giây; xem toàn màn hình hơn 5 phút. Tín hiệu đi kèm gồm: số lượt xem dưới 3 giây của người khác, tổng lượt xem của người khác, độ dài video, số lần video được xem hết, chủ đề reel, reel đã xem của cùng tác giả, tần suất người xem lướt sang reel kế tiếp sau reel của tác giả, reel xem lặp. | Nguồn: [Transparency Center](https://transparency.meta.com/features/explaining-ranking/fb-reels/)
- [Meta] Dự đoán "follow tác giả" dựa trên: reel đã thích, đã chia sẻ, đã xem hết; các tác giả mà người đó đã xem; và mức độ người đó lướt đi sau reel của một tác giả. | Nguồn: [Transparency Center](https://transparency.meta.com/features/explaining-ranking/fb-reels/)
- [Bên thứ ba] Kết quả tìm kiếm cho thấy thẻ này được cập nhật ngày 16/12/2026 và có dòng tín hiệu "tổng thời gian xem của những người xem reel đến hết", "số lần reel được người khác xem", "tác giả của reel"; các bài đọc bản 06/2026 thuật lại rằng thẻ đã có thêm dự đoán bỏ qua, ẩn, "xem ít hơn", chia sẻ qua WhatsApp hoặc Messenger (và chia sẻ cho bao nhiêu người), cùng tín hiệu "reel có nguyên bản không", độ dài và mức giống các reel khác. | Nguồn: [Social Fame](https://social-fame.com/facebook-reels), [Postprism](https://postprism.app/blog/how-facebook-algorithm-works), [Post2all](https://www.post2all.com/blog/facebook-algorithm)
- [Bên thứ ba] Meta không công bố mỗi dự đoán nặng bao nhiêu trong điểm cuối, nên mọi bảng "trọng số thuật toán Facebook" đều là phỏng đoán. | Nguồn: [Post2all](https://www.post2all.com/blog/facebook-algorithm)
- [Meta] Ngày 14/01/2026 nhóm Reels công bố mô hình User True Interest Survey (UTIS): hỏi ngẫu nhiên người xem video vừa rồi khớp sở thích của họ đến đâu, thang 1 đến 5. Heuristic cũ chỉ đạt độ chính xác 48,3%, UTIS nâng lên 63,2%. Điểm UTIS được đưa vào công thức xếp hạng cuối và cả khâu lấy ứng viên. Thử nghiệm trên hơn 10 triệu người: đánh giá cao tăng 5,4%, đánh giá thấp giảm 6,84%, tổng tương tác tăng 5,2%. | Nguồn: [Engineering at Meta](https://engineering.fb.com/2026/01/14/ml-applications/adapting-the-facebook-reels-recsys-ai-model-based-on-user-feedback/)
- [Meta] Cùng bài: like, share và thời gian xem là tín hiệu nhiễu, thiên về giá trị ngắn hạn; khớp sở thích còn phụ thuộc âm thanh, phong cách sản xuất, tâm trạng và động cơ xem; cách mới đưa lên nhiều nội dung ngách chất lượng hơn và giảm đề xuất dựa trên độ phổ biến chung chung. | Nguồn: [Engineering at Meta](https://engineering.fb.com/2026/01/14/ml-applications/adapting-the-facebook-reels-recsys-ai-model-based-on-user-feedback/)
- [Meta] Tháng 10/2025: bộ máy đề xuất đưa lên nhiều hơn 50% reel đăng trong cùng ngày; lượt lưu (Save) được dùng để tinh chỉnh đề xuất; người xem có nút báo không thích; "friend bubbles" hiện bạn bè nào đã thích reel. | Nguồn: [Meta Newsroom 10/2025](https://about.fb.com/news/2025/10/finding-sharing-reels-facebook-just-got-easier-more-fun/)
- [Bên thứ ba] Trong báo cáo quý 1/2026, Meta cho biết bài đăng cùng ngày chiếm hơn 30% số reel được đề xuất trên Facebook và Instagram, gấp đôi một năm trước. | Nguồn: [Gyre](https://gyre.pro/blog/facebook-algorithm-tips-on-how-to-increase-audience-reach), [Postprism](https://postprism.app/blog/how-facebook-algorithm-works)
- [Bên thứ ba] Quý 2/2026 Meta nói đã triển khai cải tiến xếp hạng Reels lớn nhất, mạnh nhất ở lượt chia sẻ lại. | Nguồn: [Cut.pro](https://cut.pro/en/blog/instagram-reels-stuck-at-200-views-2026)
- [Bên thứ ba] Adam Mosseri (Instagram, đầu 2025): ba tín hiệu quan trọng nhất là thời gian xem, like trên reach và lượt gửi (send) trên reach; lượt gửi nặng hơn khi phân phối cho người chưa follow. Đây là phát biểu cho Instagram, không phải Facebook. | Nguồn: [MeetEdgar](https://meetedgar.com/blog/how-instagram-and-facebook-decide-what-to-show), [Medium, Reverse-Engineering the Reels Algorithm](https://nuhmanpk.medium.com/reverse-engineering-the-reels-algorithm-what-meta-actually-publishes-and-what-everyone-else-is-60e0f836f688)
- [Bên thứ ba] Jagjit Chawla, VP sản phẩm Facebook, nói với CNET (10/2025) rằng nội dung do AI tạo được xử lý như nội dung do người làm, miễn chủ đề khiến người xem quan tâm. | Nguồn: [Metricool](https://metricool.com/facebook-algorithm-change/)

### Inferences
- [Suy luận] Với trang này, ba đòn bẩy có căn cứ nhất là: (a) giảm lượt lướt đi dưới 3 giây, (b) tăng tỉ lệ xem hết, (c) tăng lượt gửi qua Messenger. Số liệu trang khớp với điều đó: ba Reel kéo follow tốt nhất đều có 37 đến 45% xem hết, các Reel 30 giây gần đây chỉ 4 đến 13% và chết ở 250 đến 2.000 view.
- [Suy luận] Vì dự đoán "follow tác giả" dùng tín hiệu "xem hết" và "không lướt đi sau reel của tác giả", cùng một dàn nhân vật và cùng căn nhà là lợi thế thật: người đã xem hết một Reel của Út dễ được đề xuất Reel tiếp theo của Út.
- [Suy luận] UTIS thưởng cho nội dung có "chất" nhất quán (âm thanh, không khí, phong cách). Kịch câm có tiếng động rõ và hài gia đình là một ngách đủ rõ; nên giữ ổn định thay vì nhảy sang cartoon hay câu đố (cartoon của trang chỉ đạt 245 view, 5 giây xem trung bình).
- [Suy luận] Kêu gọi kiểu "gửi cho người ba hay giấu quỹ đen" nhắm đúng tín hiệu lượt gửi, nhưng phải tự nhiên; kêu gọi máy móc kiểu "like, share, tag" thuộc nhóm engagement bait bị giảm phân phối (xem mục 9).

### Gaps
- Không đọc được bản thẻ hệ thống mới nhất (16/12/2026) trực tiếp; công cụ chỉ trả về bản lưu 12/03/2025. Danh sách dự đoán 2026 ở trên dựa vào bên thứ ba thuật lại.
- Không có nguồn Meta nào xác nhận thứ tự quan trọng của tín hiệu riêng cho Facebook Reels; phát biểu của Mosseri là về Instagram.

---

## 3. Nhóm khán giả thử ban đầu của trang nhỏ hoạt động ra sao, Reel được thử bao lâu, Reel cũ có bật lên sau vài ngày không?

### Takeaway
Meta mô tả phân phối theo từng nấc (thử với nhóm nhỏ, tốt thì mở rộng dần) nhưng không công bố cỡ nhóm thử hay thời hạn. Độ tươi rất quan trọng (hơn 30% reel được đề xuất là đăng trong ngày), song khoảng 70% còn lại là reel cũ hơn, và chính số liệu của trang cho thấy một Reel có thể bùng lên 3 đến 5 ngày sau khi đăng.

### Cited Findings
- [Bên thứ ba] Instagram (30/04/2024) mô tả cách xếp hạng mới: nội dung đủ điều kiện được đưa cho một nhóm nhỏ có khả năng thích, phần tốt nhất được đưa cho nhóm rộng hơn, cứ thế tiếp tục. | Nguồn: [TechCrunch](https://techcrunch.com/2024/04/30/instagram-is-updating-its-ranking-systems-to-surface-more-content-from-smaller-original-creators) [Cũ, và là Instagram]
- [Bên thứ ba] Tháng 9/2026 Mosseri nhắc lại nguyên tắc "breaking content": bài của tài khoản nhỏ được "thử vai" với người chưa follow để đo phản ứng, và bước này lặp lại nhiều lần với vòng rộng dần; ông cũng nói tỉ trọng hiển thị dành cho nội dung dưới 24 giờ tuổi đã tăng mạnh. | Nguồn: [TrueFuture Media](https://www.truefuturemedia.com/articles/instagram-ranking-principles-brands-2026), [Triaza thuật lại Social Media Today 24/09/2026](https://triaza.com/blog/content/social-media-content-testing/)
- [Bên thứ ba] Con số "nhóm hạt giống 150 đến 300 người" và "80% tiềm năng viral quyết định trong giờ đầu" không có nguồn gốc chính thức. | Nguồn: [Cut.pro](https://cut.pro/en/blog/instagram-reels-stuck-at-200-views-2026)
- [Bên thứ ba] Không có phát biểu chính thức nào của Meta về việc reel cũ được đẩy lại; đó là quan sát của người làm nội dung. | Nguồn: [Cut.pro](https://cut.pro/en/blog/instagram-reels-stuck-at-200-views-2026)
- [Meta] Bộ máy đề xuất Facebook đưa lên nhiều hơn 50% reel đăng cùng ngày (10/2025). | Nguồn: [Meta Newsroom](https://about.fb.com/news/2025/10/finding-sharing-reels-facebook-just-got-easier-more-fun/)
- [Meta] Bài UTIS thừa nhận hệ thống còn yếu với người dùng có lịch sử tương tác thưa, và đang cải thiện đa dạng đề xuất. | Nguồn: [Engineering at Meta](https://engineering.fb.com/2026/01/14/ml-applications/adapting-the-facebook-reels-recsys-ai-model-based-on-user-feedback/)

### Inferences
- [Suy luận] Nếu hơn 30% reel được đề xuất là đăng trong ngày thì gần 70% là reel cũ hơn một ngày, nghĩa là hệ thống vẫn tiếp tục phân phối reel cũ khi tín hiệu tốt.
- [Suy luận, từ số liệu trang] Ngày 11/12 trang có 22.491 view 3 giây tự nhiên dù Reel đăng 10/12 chỉ có 947 view tự nhiên và không có Reel mới ngày 11. Lượng view đó phải đến từ các Reel đăng 06/12 đến 08/12, tức là có Reel bùng lên sau 3 đến 5 ngày. Tương tự, tập 1 "Anh Hai vs Bé Út" đăng 22/12 kéo view sang 23/12.
- [Suy luận] Với trang 500 follower, nhóm thử chủ yếu là người lạ có sở thích gần, không phải follower. Vì vậy Reel sống hay chết ở 250 đến 500 view đầu tiên; mẫu của trang rất rõ: Reel yếu dừng ở 245 đến 500 view, Reel mạnh vượt 6.000.
- [Suy luận] Không nên xoá Reel yếu trong 5 ngày đầu (và xoá bài cần chủ trang duyệt): chưa có bằng chứng xoá giúp gì, trong khi Reel vẫn có thể được thử lại.

### Gaps
- Không có tài liệu Meta riêng cho Facebook về cỡ nhóm thử, số nấc, hay thời hạn một Reel còn được xét.
- Không tìm thấy dữ liệu công khai về phân bố "tuổi" của view trên Reels Facebook cho trang nhỏ.

---

## 4. Độ dài tối ưu năm 2026 cho reach và cho tỉ lệ xem hết; 5-10 giây so với 15-30 giây

### Takeaway
Không có nghiên cứu đáng tin nào tách riêng Reels 5-10 giây với 15-30 giây trên Facebook. Dữ liệu lớn về trang thương hiệu cho thấy Reels dài có view trung bình cao hơn, nhưng dữ liệu của chính trang này nói ngược lại: 24 giây thắng, 30 giây thua, và clip 16 giây vẫn thua nếu mở đầu yếu. Độ dài là biến phụ; 3 giây đầu và tỉ lệ xem hết mới là biến chính.

### Cited Findings
- [Meta] Reels trên Facebook không giới hạn độ dài; lời khuyên là tránh video rất ngắn ít giá trị. | Nguồn: [Meta for Creators](https://creators.facebook.com/blog/combating-unoriginal-content)
- [Meta] Reels dài hơn 1 phút chiếm một phần tư số reel của nhà sáng tạo trên 10.000 follower và hơn 50% thời gian xem trên Facebook (10/2025). | Nguồn: [Meta Newsroom, bản LATAM](https://about.fb.com/ltam/news/2025/10/encontrar-y-compartir-reels-en-facebook-ahora-es-mas-facil-y-divertido/)
- [Meta] Thẻ hệ thống có hai dự đoán gắn với mốc 10 giây ("xem hơn 10 giây" và "xem hơn 10 giây ở toàn màn hình") và dùng độ dài video làm tín hiệu cho dự đoán xem hết. | Nguồn: [Transparency Center](https://transparency.meta.com/features/explaining-ranking/fb-reels/)
- [Bên thứ ba] Socialinsider, 5.821.848 Facebook Reels của thương hiệu 1K đến 1M follower, cả năm 2025: view trung bình 500 (1-30 giây), 820 (30-60 giây), 1.200 (60-120 giây), 1.350 (120-180 giây), 1.570 (trên 180 giây); tỉ lệ tương tác tăng từ 0,10% lên 0,25%. Hạn chế: số trung bình chứ không phải trung vị, không có dữ liệu giữ chân, không tách nhóm dưới 30 giây, toàn trang thương hiệu. | Nguồn: [Socialinsider](https://www.socialinsider.io/blog/how-long-can-a-video-be-on-facebook/)
- [Bên thứ ba] Một bài khác dẫn bộ benchmark 2026 của Socialinsider (5.614.592 Reels) với số khác: view trung bình 2.825 dưới 30 giây và 4.220 trên 3 phút. Hai bộ số không khớp nhau, chỉ cùng chiều. | Nguồn: [Mark Studios](https://www.markstudios.com/blog/how-long-should-a-reel-be)
- [Bên thứ ba] Với Instagram, Socialinsider (9.771.822 Reels, 01-06/2026) thấy view và tương tác cao nhất ở 45-60 giây; nghiên cứu khoảng 140.000 reel thấy reach rate cao nhất ở 30-60 giây (5,60%). | Nguồn: [Vidova](https://vidova.ai/blog/how-long-should-a-reel-be), [PC Media House](https://pcmediahouse.com/best-reel-length-for-engagement/)
- [Bên thứ ba, yếu] Các con số kiểu "dưới 15 giây đạt 53,7% xem hết" hay "15-30 giây xem hết cao hơn 45%" xuất hiện trên blog tổng hợp, không truy được phương pháp. | Nguồn: [AutoFaceless](https://autofaceless.ai/blog/facebook-reels-statistics-2026), [PostEverywhere](https://posteverywhere.ai/blog/social-media-benchmark-report)

### Inferences
- [Suy luận] Nghiên cứu "càng dài càng nhiều view" phản ánh trang thương hiệu lớn có sẵn khán giả và video dài được đầu tư; không áp dụng thẳng cho trang 500 follower làm hài 8 đến 24 giây.
- [Suy luận, từ số liệu trang] Mẫu thắng của trang: 24 giây, xem trung bình 15 đến 20 giây, xem hết 37 đến 45%. Mẫu thua: 30 giây với xem trung bình 7 đến 11 giây. Clip 16 giây ngày 28/12 chỉ đạt 5,1 giây xem trung bình và 9% xem hết, nên rút ngắn không tự cứu được video nếu 3 giây đầu không giữ người.
- [Suy luận] Vì có hai dự đoán gắn mốc 10 giây, clip 8 giây không thể tự tạo sự kiện "xem hơn 10 giây" nếu không được xem lặp (chưa rõ thời gian lặp có được cộng không). Hai cách giảm rủi ro mà không phá ràng buộc: (a) làm clip 8 giây lặp mượt; (b) nối hai clip 8 giây MỚI cùng cảnh thành một Reel 16 giây có mở và kết (48 credit Flow một ngày với Omni Flash, vừa trong hạn mức 50). Nối hai clip mới không phải là tái chế video đã đăng.
- [Suy luận] Cách kiểm chứng trong vài ngày: đăng xen kẽ clip 8 giây và clip 16 giây cùng dạng kịch câm, so sánh view trên lượt phát đầu, tỉ lệ xem hết và follow. Tiêu chí giữ lại: lượt phát đầu vượt 2.000 trong 48 giờ.

### Gaps
- Không có nghiên cứu nào có cỡ mẫu nêu rõ so sánh Reels Facebook 5-10 giây với 15-30 giây.
- Không có dữ liệu riêng cho thị trường Việt Nam hay cho thể loại hài gia đình.

---

## 5. Tần suất và giờ đăng: 1 hay 2-3 Reel một ngày, giãn cách, giờ tốt cho Việt Nam (UTC+7)

### Takeaway
Meta không công bố tần suất chuẩn; bằng chứng tốt nhất nói đăng nhiều hơn không nâng view của Reel "điển hình" nhưng tăng số Reel đột biến và tổng view. Với trang này, ngày nào không có Reel mới là ngày mất gần hết view, nên tối thiểu 1 Reel một ngày, và 2 Reel một ngày là thử nghiệm đáng làm. Không có dữ liệu giờ vàng riêng cho Việt Nam đủ tin cậy; số liệu trang cho thấy giờ đăng không quyết định thắng thua.

### Cited Findings
- [Bên thứ ba] Mosseri (09/2026, Instagram): nên đăng nhiều nhất có thể; quan niệm đăng nhiều bị phạt là sai. | Nguồn: [Cut.pro](https://cut.pro/en/blog/instagram-reels-stuck-at-200-views-2026)
- [Bên thứ ba] Buffer (01/2026) khuyên 1-2 bài một ngày cho Trang Facebook, dựa trên một nghiên cứu HubSpot với hơn 13.500 tài khoản Facebook không rõ năm; Hootsuite (04/2026) thấy tương tác mỗi bài cao nhất ở mức 2 bài một tuần. Hai con số đo hai thứ khác nhau và đều không riêng cho Reels. | Nguồn: [Omnisocials](https://omnisocials.com/how-often-to-post-on-facebook), [SkedCast](https://skedcast.com/resources/blog/how-often-to-post-on-social-media)
- [Bên thứ ba] Một bộ dữ liệu 11,4 triệu video ngắn (được thuật lại): view trung vị mỗi bài gần như đứng yên (459 đến 506) dù đăng 1 hay hơn 11 lần một tuần, nhưng bài ở phân vị 90 tăng từ 3.722 lên 14.401 view, và tổng view tăng 17% ở 2-5 bài một tuần, 29% ở 6-10 bài, 34% ở hơn 11 bài. | Nguồn: [NoobClaw](https://noobclaw.com/blog/how-many-reels-should-i-post-a-day-2026/)
- [Bên thứ ba] Metricool: tài khoản Facebook dưới 500 follower đăng trung bình 0,16 reel một ngày, tài khoản trên 50.000 follower đăng 0,38 reel một ngày. | Nguồn: [Blogging Wizard dẫn Metricool](https://bloggingwizard.com/how-often-to-post-on-social-media/) [Cũ]
- [Bên thứ ba, yếu] Có blog nói 1 Reel một ngày cho reach mỗi bài gấp 2,3 lần so với 3 Reel một ngày, nhưng chỉ dựa trên "thử nghiệm nội bộ" không nêu dữ liệu. | Nguồn: [1kreach](https://1kreach.com/blog/facebook-reels-2026-meta-overlooked-short-form-feed-doubles-reach-new-creators)
- [Meta] Ưu tiên reel đăng cùng ngày (xem mục 2). | Nguồn: [Meta Newsroom](https://about.fb.com/news/2025/10/finding-sharing-reels-facebook-just-got-easier-more-fun/)
- [Bên thứ ba] Giờ đăng: Sprout Social 2026 cho Facebook nói chung mạnh nhất thứ Ba và thứ Tư 12h đến 20h giờ địa phương, cuối tuần thấp nhất; một tổng hợp khác cho rằng Reels mạnh hơn vào 18h đến 21h và cuối tuần. Các bài tiếng Việt gợi ý 7h đến 8h30, 11h30 đến 13h, 20h đến 22h nhưng không kèm dữ liệu mẫu Việt Nam. | Nguồn: [Seodo dẫn Sprout Social](https://seodo.vn/gio-vang-facebook/), [DMA](https://www.digitalmarketingagency.sg/blog/best-time-to-post-on-facebook), [Đăng Bài Tự Động](https://dangbaitudong.vn/blog/khung-gio-dang-reels-facebook-hieu-qua-2026/)

### Inferences
- [Suy luận, từ số liệu trang] Tuần 14-19/12 không có Reel mới: dưới 250 view một ngày. Tuần 20-26/12 mỗi ngày một Reel: khoảng 4.500 view một ngày và 28 follow một ngày. Chỉ riêng việc duy trì nhịp đăng đã gần đạt tốc độ KPI (5.000 view và 25 follow một ngày), nên lịch 5 video thoại cách nhau 4 ngày là quá thưa nếu các ngày giữa không có clip kịch câm lấp vào.
- [Suy luận, từ số liệu trang] Giờ đăng không giải thích được kết quả: các Reel thắng đăng lúc 20:05, 22:13, 13:46, 07:34, 07:36 và 09:00 giờ Việt Nam; các Reel thua cũng đăng quanh 20:20 đến 20:55. Nội dung quyết định, giờ đăng chỉ là tinh chỉnh.
- [Suy luận] Thử nghiệm rẻ nhất: 10 ngày đầu đăng 2 Reel một ngày cách nhau ít nhất 8 đến 12 giờ (ví dụ 07:30 và 20:00), một video thoại hoặc clip mạnh và một clip kịch câm 8 đến 16 giây. Nếu view trung vị mỗi Reel không giảm so với giai đoạn 1 Reel một ngày thì giữ. Chi phí: 0 phút của chủ trang nếu clip đã được duyệt trước, 24 đến 48 credit Flow một ngày.
- [Suy luận] Giới hạn thật là nguồn cung clip được duyệt (50 credit một ngày tương đương 2 clip 8 giây Omni Flash, hoặc 5 clip Veo Lite nhưng chất lượng kém), không phải giới hạn của thuật toán.

### Gaps
- Không có nghiên cứu công khai nào về số Reel mỗi ngày riêng cho Trang Facebook nhỏ, và không có dữ liệu giờ vàng có cỡ mẫu cho người dùng Việt Nam.
- Không rõ hai Reel đăng cùng ngày có cạnh tranh "suất tươi" với nhau trên Facebook hay không (có báo cáo lẻ về hiện tượng này trên YouTube Shorts, không phải Facebook).

---

## 6. Caption, hashtag, âm thanh trên nền tảng, ảnh bìa và sự nhất quán chủ đề thật sự làm gì năm 2026?

### Takeaway
Hashtag gần như không kéo reach; nó chỉ là nhãn chủ đề và hỗ trợ tìm kiếm. Caption nên ngắn, đúng nội dung, không link, ít chữ in hoa, tối đa 5 hashtag. Thứ có căn cứ hơn là sự nhất quán về chủ đề và tác giả, cùng "chất" âm thanh và phong cách mà mô hình UTIS dùng để khớp sở thích.

### Cited Findings
- [Meta] Caption và hashtag nên liên quan đến nội dung; caption không có link, ít chữ in hoa và không quá 5 hashtag hoạt động tốt nhất. | Nguồn: [Meta for Creators](https://creators.facebook.com/blog/combating-unoriginal-content)
- [Bên thứ ba] Danh sách tín hiệu Meta công bố cho Reels và Search không nhắc tới hashtag; hashtag chỉ là liên kết chủ đề giúp người ta tìm thấy bài khi bấm hoặc tìm hashtag đó. | Nguồn: [Auuptools](https://auuptools.com/blog/facebook-hashtags), [BoldlyType](https://boldlytype.com/blog/facebook-hashtags)
- [Bên thứ ba] Mosseri (02/2025) nói hashtag không làm tăng reach (Instagram). | Nguồn: [Cut.pro](https://cut.pro/en/blog/instagram-reels-stuck-at-200-views-2026)
- [Bên thứ ba, yếu] Tìm kiếm của Facebook lập chỉ mục caption và chữ trên màn hình của video, nên từ khoá trong caption có ích hơn hashtag cho khả năng được tìm thấy. | Nguồn: [ContentStudio](https://contentstudio.io/blog/facebook-trends)
- [Meta] Thẻ hệ thống dùng rất nhiều tín hiệu theo chủ đề và theo tác giả: reel đã xem theo chủ đề, like theo chủ đề, reel đã xem của cùng tác giả, mức lướt đi sau reel của tác giả. | Nguồn: [Transparency Center](https://transparency.meta.com/features/explaining-ranking/fb-reels/)
- [Meta] Khớp sở thích phụ thuộc cả âm thanh, phong cách sản xuất, tâm trạng (bài UTIS). | Nguồn: [Engineering at Meta](https://engineering.fb.com/2026/01/14/ml-applications/adapting-the-facebook-reels-recsys-ai-model-based-on-user-feedback/)
- [Meta] Công cụ A/B của Facebook cho thử tối đa 4 caption hoặc ảnh bìa và tự chọn bản thắng, cho thấy Meta coi caption và ảnh bìa là thứ có ảnh hưởng tới lượt phát. | Nguồn: [Meta Newsroom 11/2023](https://about.fb.com/news/2023/11/helping-creators-test-content-and-earn-rewards/) [Cũ]
- [Bên thứ ba] Instagram (2023) nói reel tắt tiếng, độ phân giải thấp, có viền hoặc chủ yếu là chữ thì ít được hiển thị hơn. Đây là Instagram, chưa thấy văn bản tương đương cho Facebook. | Nguồn: [Cut.pro](https://cut.pro/en/blog/instagram-reels-stuck-at-200-views-2026) [Cũ]
- [Meta] Tháng 10/2025 Facebook thêm gợi ý tìm kiếm bằng AI ngay trên một số reel để người xem tìm thêm nội dung cùng chủ đề. | Nguồn: [Meta Newsroom](https://about.fb.com/news/2025/10/finding-sharing-reels-facebook-just-got-easier-more-fun/)

### Inferences
- [Suy luận] Caption nên là một câu mồi tiếng Việt tự nhiên có từ khoá mà phụ huynh hay gõ (em bé, bé 2 tuổi, hài gia đình, ba mẹ), cộng 2 đến 3 hashtag cố định của trang. Không có căn cứ để tốn công nghiên cứu hashtag.
- [Suy luận] Ảnh bìa chỉ quan trọng ở nơi Reel hiện dưới dạng ô bấm (lưới Reels của trang, một phần Feed, tìm kiếm), vì thẻ hệ thống có dự đoán "bấm xem toàn màn hình". Trong luồng Reels tự phát thì khung hình đầu tiên mới là ảnh bìa thật. Với kịch câm không chữ, khung đầu phải cho thấy ngay Út và món đồ gây chuyện.
- [Suy luận] Kịch câm có tiếng động rõ không phải là "reel tắt tiếng"; quy định của chủ trang (không lời, không chữ, có âm thanh hành động) không mâu thuẫn với bất kỳ hướng dẫn nào tìm được.
- [Suy luận] Nhất quán chủ đề và nhân vật giúp hệ thống gom đúng khán giả; nên đa dạng ý tưởng trong cùng một thế giới (nhà Út) thay vì đổi thể loại.

### Gaps
- Không có bằng chứng nào về việc dùng nhạc trong thư viện Facebook làm tăng reach năm 2026.
- Không có dữ liệu định lượng về tác động của ảnh bìa lên Reels Facebook.

---

## 7. Quy định nguyên bản 2025-2026 và việc hạ phân phối "nội dung không nguyên bản": điều gì kích hoạt, watermark bên thứ ba, đăng TikTok trước

### Takeaway
Quy định nguyên bản nhắm vào việc đăng lại nội dung của người khác; video do chính chủ Trang sản xuất (kể cả bằng AI) được coi là nguyên bản, và Meta không phạt nguồn gốc AI trong quy định này. Meta có khuyên tránh watermark bên thứ ba nhìn thấy được, nên dấu sparkle của Flow là rủi ro nhỏ chưa được Meta nói rõ; rủi ro lớn hơn nhiều là nhãn AI ở mục 9.

### Cited Findings
- [Meta] 14/07/2025: tài khoản lặp lại việc dùng video, ảnh, bài chữ của người khác không xin phép hoặc không bổ sung đáng kể sẽ mất quyền kiếm tiền một thời gian và bị giảm phân phối trên mọi thứ họ đăng; khi phát hiện video trùng, bản sao bị giảm phân phối. | Nguồn: [Meta for Creators](https://creators.facebook.com/blog/combating-unoriginal-content)
- [Meta] Cùng bài: Trang được phân phối tốt nhất khi chủ yếu đăng nội dung tự quay hoặc tự tạo; được phép đăng cùng một nội dung trên các Trang và trang cá nhân của chính mình; nên tránh watermark bên thứ ba nhìn thấy được và nội dung trông như tái chế từ ứng dụng khác; ghép clip hoặc chèn watermark của mình không được tính là bổ sung đáng kể. | Nguồn: [Meta for Creators](https://creators.facebook.com/blog/combating-unoriginal-content)
- [Meta] 13/03/2026: nội dung do chủ Trang hoặc trang cá nhân trực tiếp quay hoặc sản xuất là nguyên bản. Bị hạ ưu tiên: bài trùng lặp, chỉnh sửa nhỏ bài của người khác (viền, phụ đề, đổi tốc độ), chỉ xem cùng hoặc phản ứng bằng nét mặt, ghép nhiều clip, thuật lại điều đang hiện trên màn hình. Trang tiếp tục đăng chủ yếu nội dung không nguyên bản có thể bị coi là không đủ điều kiện đề xuất và mất kiếm tiền; có quyền khiếu nại. | Nguồn: [Meta Newsroom 03/2026](https://about.fb.com/news/2026/03/rewarding-original-creators-on-facebook/)
- [Meta] Lượt xem và thời gian xem Reels nguyên bản trên Facebook tăng khoảng gấp đôi trong nửa cuối 2025 so với cùng kỳ 2024. | Nguồn: [Meta Newsroom 03/2026](https://about.fb.com/news/2026/03/rewarding-original-creators-on-facebook/)
- [Bên thứ ba] Thông báo 03/2026 quy định về mức biến đổi nội dung chứ không về nguồn gốc, và không nói gì về nội dung do AI tạo; nhãn AI là một hệ thống riêng. | Nguồn: [Versely](https://www.versely.studio/blog/facebook-original-content-rules-march-2026)
- [Bên thứ ba] Hướng dẫn nội dung nguyên bản của Meta xếp "chèn logo hoặc đồ hoạ, kể cả watermark" vào nhóm chỉnh sửa nhỏ không làm nội dung của người khác thành nguyên bản. | Nguồn: [RecurPost](https://blog.recurpost.com/meme-marketing-what-meta-documents/), [Sirency](https://www.sirency.com/blog/facebook-unoriginal-content)
- [Bên thứ ba] Mosseri từng làm rõ (Instagram) rằng nội dung mang logo của ứng dụng khác bị giảm hiển thị, còn logo riêng của mình thì không sao; con số "watermark làm mất 90% reach" là bịa. | Nguồn: [Cut.pro](https://cut.pro/en/blog/instagram-reels-stuck-at-200-views-2026)
- [Bên thứ ba] Instagram (2023): khi có bản trùng thì chỉ bản gốc được đề xuất, và reel đã đăng rồi bị giảm hiển thị. | Nguồn: [Cut.pro](https://cut.pro/en/blog/instagram-reels-stuck-at-200-views-2026) [Cũ, Instagram]
- [Meta] Công cụ bảo vệ nội dung (content protection) tự dò bản trùng với reel gốc trên các nền tảng của Meta và cho chủ nội dung xử lý. | Nguồn: [Meta Newsroom 03/2026](https://about.fb.com/news/2026/03/rewarding-original-creators-on-facebook/)

### Inferences
- [Suy luận] Clip trang tự tạo bằng Flow từ ảnh tĩnh của chính video cũ là cảnh quay mới do chủ Trang sản xuất, nên thuộc nhóm nguyên bản. Tuy vậy "độ giống các reel khác" được thuật lại là một tín hiệu, nên mỗi clip nên đổi góc, đạo cụ và tình huống thay vì nhiều biến thể của cùng một cảnh.
- [Suy luận] Dấu sparkle nhỏ của Flow/Veo là watermark của công cụ tạo video, không phải logo của mạng xã hội khác. Chưa có phát biểu nào của Meta nói nó bị phạt, nhưng lời khuyên "tránh watermark bên thứ ba nhìn thấy được" đủ để coi đây là rủi ro nhỏ. Cắt khung hoặc che dấu này cần cân nhắc riêng: dấu đó cũng là một hình thức công khai nguồn gốc AI, và việc gỡ nó trong khi không gắn nhãn AI sẽ làm rủi ro ở mục 9 nặng thêm. Cách an toàn nhất là để nguyên và bật nhãn AI.
- [Suy luận] Đăng TikTok trước không vi phạm gì nếu bản đăng Facebook là tệp gốc không có logo TikTok; hệ thống dò trùng của Meta chỉ được mô tả trong phạm vi nền tảng của Meta. Không có bằng chứng về lợi hay hại của thứ tự đăng.
- [Suy luận] Ràng buộc "không tái chế video đã đăng" của chủ trang trùng với hướng của Meta: bản sao của video đã có trên Facebook bị giảm phân phối.

### Gaps
- Không tìm thấy phát biểu nào của Meta về watermark của công cụ AI (Veo, Flow, Sora...) trong xếp hạng. Chỉ có thể kiểm chứng bằng thử: so sánh hai clip tương đương, một có dấu, một được tạo không dấu, khi có điều kiện.
- Không có dữ liệu về việc đăng chéo sang TikTok trước hay sau ảnh hưởng đến phân phối trên Facebook.

---

## 8. Công cụ miễn phí có sẵn giúp tăng reach: A/B test Reels, "trial", series, ghim, số liệu Professional Dashboard

### Takeaway
Công cụ có căn cứ rõ nhất là các màn hình chẩn đoán (Page Status, Support home, số liệu cấp bài) vì chúng cho biết Trang có đang bị loại khỏi đề xuất không. A/B test caption và ảnh bìa có thật nhưng chỉ dùng được khi đăng tay trên điện thoại; Trial Reels trên Facebook chưa được Meta xác nhận chính thức và triển khai không đều.

### Cited Findings
- [Meta] A/B test Reels (11/2023): khi tạo Reel trên điện thoại có thể thử tối đa 4 caption hoặc ảnh bìa; kết quả hiện trong Professional Dashboard và bản thắng tự được hiển thị. | Nguồn: [Meta Newsroom](https://about.fb.com/news/2023/11/helping-creators-test-content-and-earn-rewards/) [Cũ]
- [Bên thứ ba] Bản thắng được chọn theo số lượt phát nhiều nhất, phép thử bắt đầu sau khoảng 30 phút. | Nguồn: [MediaPost](https://www.mediapost.com/publications/article/390765/meta-announces-tools-to-help-facebook-creators-tes.html) [Cũ]
- [Bên thứ ba] Một bài 2026 lưu ý công cụ A/B của Facebook chỉ có ở những tài khoản đã được cấp. | Nguồn: [NBK Social](https://www.nbksocial.com/journal/how-to-test-a-video-before-you-post-it/)
- [Meta] Trial Reels (12/2024) được công bố cho Instagram: reel được đưa cho người chưa follow trước, sau đó có thể chia sẻ cho follower. | Nguồn: [Meta Newsroom 12/2024](https://about.fb.com/news/2024/12/trial-reels-try-content-non-followers-first-see-what-perfoms-best/) [Cũ]
- [Bên thứ ba, mâu thuẫn] Một blogger (15/09/2026) đăng ảnh chụp màn hình nút Trial trong Reel Settings của Facebook (nằm giữa "Add to playlist" và "Add product", chỉ trên di động, Trang được trước, triển khai không đều, 19 trang của chính tác giả không có). Ngược lại, một bài ngày 30/10/2026 nói không tìm thấy tính năng chính thức nào như vậy trên Facebook. Không có tài liệu Meta nào xác nhận. | Nguồn: [Leslie M Lyon](https://lesliemlyon.com/facebook-trial-reels/); trái với [BestContent](https://bestcontent.ai/blog/article/instagram-trial-reels)
- [Meta] Professional Dashboard có dữ liệu 90 ngày, reach của Reels tách theo follower và người chưa follow, và điểm phân phối so với các reel khác (2023); từ 07/2025 số liệu cấp bài cho biết lý do một bài bị hạn chế phân phối, và màn hình Support home cho biết Trang có nguy cơ bị phạt đề xuất hoặc kiếm tiền không. | Nguồn: [Meta for Creators 2023](https://creators.facebook.com/blog/helping-creators-test-content-and-earn-rewards), [Meta for Creators 07/2025](https://creators.facebook.com/blog/combating-unoriginal-content)
- [Bên thứ ba] Kiểm tra trạng thái đề xuất của Trang: Professional Dashboard, Page Status, mục Extra Features, dòng Recommendations hiện "Active" hoặc "Suspended". | Nguồn: [Northwest Wine Report 02/2026](https://www.northwestwinereport.com/2026/02/primer-on-facebook-page-recommendation-suspensions.html), [CellarPass 01/2026](https://business.cellarpass.com/blog/why-facebook-no-longer-recommends-alcohol-related-business-pages-and-what-you-can-do-about-it-011226)
- [Meta] Friend bubbles: khi một người thích reel, bạn bè của họ thấy ảnh đại diện người đó trên reel và có thể mở chat ngay; lượt lưu giúp tinh chỉnh đề xuất (10/2025). | Nguồn: [Meta Newsroom](https://about.fb.com/news/2025/10/finding-sharing-reels-facebook-just-got-easier-more-fun/)
- [Meta] Content protection và công cụ báo mạo danh cho reel nguyên bản, kiểm tra quyền truy cập trong Professional Dashboard. | Nguồn: [Meta Newsroom 03/2026](https://about.fb.com/news/2026/03/rewarding-original-creators-on-facebook/)
- [Tự kiểm tra trong phiên này] Công cụ đăng Reel của Windsor.ai (`facebook_organic_create_reel`) chỉ nhận ba tham số: tài khoản, URL video, mô tả. Không có A/B test, không có ảnh bìa, không có Trial, không có nhãn AI. Công cụ sửa bài của Windsor chỉ sửa được chữ của bài đăng thường tạo qua Windsor. | Nguồn: schema công cụ Windsor.ai trong phiên làm việc, không có URL công khai

### Inferences
- [Suy luận] Mọi công cụ gốc có tác dụng (A/B, Trial nếu có, nhãn AI, playlist) đều nằm trong ứng dụng Facebook trên điện thoại hoặc Meta Business Suite, không nằm trong đường đăng qua Windsor. Đăng tự động tiết kiệm phút của chủ trang nhưng bỏ mất các công cụ này. Cần cân nhắc: những Reel quan trọng (5 video thoại) có thể đáng 2 phút đăng tay để bật nhãn AI và thử 2 đến 4 caption.
- [Suy luận] Trial Reels ít giá trị với trang 500 follower: phần lớn phân phối vốn đã là người chưa follow, và follower hiện tại không đủ đông để "bị làm phiền". Chỉ cần chủ trang nhìn một lần xem có nút Trial không (1 phút), không nên xây kế hoạch quanh nó.
- [Suy luận] Friend bubbles biến mỗi lượt like thành tín hiệu xã hội tới bạn bè người đó. Thao tác "Mời follow" người đã thả cảm xúc mà chủ trang đang làm mỗi ngày là hợp lý và nên giữ: hơn một nửa số follow của trang đến từ ngoài cửa sổ quy kết 24 giờ của Reel.
- [Suy luận] Việc 5 phút đáng làm nhất ngay ngày đầu: mở Page Status và Support home, chụp màn hình trạng thái Recommendations. Nếu "Suspended" hoặc có bài "cần nhãn AI" thì mọi tối ưu khác vô nghĩa cho tới khi xử lý xong.

### Gaps
- Không tìm thấy bằng chứng nào về tác động của Reels ghim, playlist hay series lên reach trên Facebook năm 2026.
- Không xác nhận được A/B test Reels còn tồn tại ở mọi Trang năm 2026 hay không; cần chủ trang mở trình tạo Reel trên điện thoại để xem.
- Trial Reels trên Facebook: chỉ có bằng chứng ảnh chụp từ một tài khoản, hai nguồn mâu thuẫn nhau.

---

## 9. Điều kiện được đề xuất của Trang (Recommendation Guidelines), điều gì làm Trang mất đề xuất, và quy định nhãn AI từ 02/12/2026

### Takeaway
Ngoài các lý do cũ (mua like, câu tương tác, clickbait, nội dung nhạy cảm, không nguyên bản), từ 02/12/2026 có một lý do mới áp thẳng vào trang này: nội dung AI tả thực không gắn nhãn AI bị loại khỏi đề xuất, đăng lặp lại thì cả Trang bị loại, và Trang thường xuyên có "người do AI tạo" phải gắn nhãn "AI-generated Page". Meta nói nhãn AI không làm giảm phân phối. Trang đang đăng qua công cụ không gắn được nhãn, nên đây là việc phải xử lý đầu tiên.

### Cited Findings
- [Bên thứ ba, thuật lại thông báo của Meta] Ngày 02/12/2026 Meta bắt đầu loại nội dung AI tả thực không gắn nhãn, và trong một số trường hợp cả trang cá nhân hoặc Trang đăng nội dung đó, khỏi các bề mặt đề xuất trên Facebook và Instagram. Bài vẫn hiện với follower nhưng không được đưa tới người lạ. | Nguồn: [Relevant Audience 04/12/2026](https://www.relevantaudience.com/meta/facebook-instagram-unlabelled-ai-content-recommendations/), [Kompozy](https://kompozy.io/news/facebook-unlabeled-ai-content-reach-limit), [Legit.ng](https://legit.ng/business-economy/technology/1746437-facebook-announces-rules-affect-content-creators-businesses)
- [Bên thứ ba] Phải gắn nhãn: video AI tả thực, âm thanh AI nghe như thật, và từ 02/12/2026 cả ảnh AI tả thực. Phép thử của Meta: nếu người xem có thể nhầm một cách hợp lý đó là ghi hình thật thì cần nhãn. Không cần nhãn: hoạt hình, tranh cách điệu rõ ràng, chỉnh sửa AI nhỏ. | Nguồn: [Relevant Audience](https://www.relevantaudience.com/meta/facebook-instagram-unlabelled-ai-content-recommendations/), [TechMyMoney](https://techmymoney.com/2026/12/03/meta-ai-content-labels-unlabeled-reach/)
- [Bên thứ ba] Đăng lặp lại nội dung AI tả thực không nhãn có thể khiến cả Trang và mọi nội dung của Trang mất điều kiện đề xuất. Người đăng được thông báo, xem được bài nào cần nhãn, khôi phục bằng cách gắn nhãn hoặc yêu cầu xem xét lại. | Nguồn: [Relevant Audience](https://www.relevantaudience.com/meta/facebook-instagram-unlabelled-ai-content-recommendations/), [On4t](https://on4t.com/blog/facebook-and-instagrams-new-ai-label-rule-what-creators-must-do-now)
- [Bên thứ ba] Meta nói nhãn AI là trung tính: Facebook không phạt nội dung vì có nhãn AI; hạn chế chỉ dành cho nội dung AI tả thực không nhãn. | Nguồn: [Relevant Audience](https://www.relevantaudience.com/meta/facebook-instagram-unlabelled-ai-content-recommendations/), [Versely](https://www.versely.studio/blog/meta-content-monetization-program-for-ai-creators)
- [Bên thứ ba] Meta phát hiện qua khai báo của người đăng, siêu dữ liệu chuẩn ngành C2PA hoặc IPTC trong tệp, và hệ thống riêng dò nội dung AI tả thực thiếu nhãn; Meta thừa nhận việc dò chưa hoàn hảo. | Nguồn: [Relevant Audience](https://www.relevantaudience.com/meta/facebook-instagram-unlabelled-ai-content-recommendations/), [Particle](https://particle.news/story/meta-bars-unlabeled-realistic-ai-content-from-instagram-and-facebook-recommendations)
- [Bên thứ ba] Nhãn "AI-generated Page" thay cho nhãn "AI creator" cũ, dành cho Trang thường xuyên đăng nội dung có một người do AI tạo. Trang tự gắn thì theo Meta không đổi reach; Trang bị Meta nhận diện là có người AI mà không gắn nhãn có thể bị giới hạn reach, được thông báo, và khôi phục bằng cách gắn nhãn hoặc xin xem xét lại. Trang chỉ dùng AI cho bối cảnh, sản phẩm, chữ thì không cần. | Nguồn: [Relevant Audience](https://www.relevantaudience.com/meta/facebook-instagram-unlabelled-ai-content-recommendations/), [Let's Data Science](https://letsdatascience.com/news/instagram-limits-recommendations-for-unlabeled-realistic-ai-9f9c209a)
- [Bên thứ ba] Cách gắn theo Help Center: khi tạo reel hoặc story, bật "Add AI label"; với bài thường, bấm "AI label off" trong trình soạn rồi bật lên. Nhãn Trang được thêm khi chỉnh sửa Trang trong ứng dụng Facebook trên iPhone hoặc Android. | Nguồn: [Heymark](https://heymark.ai/en/guides/meta-ai-label-photorealistic-images/)
- [Bên thứ ba, thuật lại tài liệu Graph API] Điểm cuối đăng Reel của Trang (`/{page-id}/video_reels`, bước finish) nhận tham số `is_ai_generated` để tự khai báo; tham số này không có ở đường đăng ảnh hay bài feed. | Nguồn: [Issue Postiz #2436](https://github.com/gitroomhq/postiz-app/issues/2436), [PR OpenPost #635](https://github.com/getopenpost/openpost/pull/635)
- [Bên thứ ba] Graph API v27.0 (04/11/2026) cho phép ứng dụng thêm hoặc gỡ khai báo AI khi sửa một bài đã đăng của Trang. Một nguồn cũ hơn (khoảng 10/2026) còn nói Trang Facebook không có trường nhãn AI cho bài hẹn giờ, tức là khả năng này mới xuất hiện gần đây. | Nguồn: [Kadenzo](https://kadenzo.app/blog/ai-content-disclosure); trái với [Fedica](https://fedica.com/blog/label-ai-content-scheduled-posts/)
- [Tự kiểm tra trong phiên này] Công cụ `facebook_organic_create_reel` của Windsor.ai không có tham số nào tương ứng `is_ai_generated`. | Nguồn: schema công cụ Windsor.ai trong phiên làm việc, không có URL công khai
- [Meta] Recommendation Guidelines (2020): nội dung được phép tồn tại vẫn có thể không được đề xuất; các nhóm gồm nội dung nhạy cảm hoặc chất lượng thấp, clickbait, câu tương tác, cuộc thi và tặng quà, thông tin sai, và tài khoản không đủ điều kiện đề xuất (ví dụ lặp lại việc mua like). | Nguồn: [Meta Newsroom 08/2020](https://about.fb.com/news/2020/08/recommendation-guidelines/), [Social Media Today](https://www.socialmediatoday.com/news/facebook-provides-an-overview-of-content-that-it-looks-to-exclude-from-its/584442) [Cũ]
- [Bên thứ ba] Trang "nội dung bị giảm phân phối" của Meta nêu bốn nhóm: link clickbait, engagement bait, thông tin sai đã được kiểm chứng, nội dung có khả năng vi phạm Tiêu chuẩn cộng đồng; cộng với Recommendation Guidelines và quy định nguyên bản 2026 là đủ bộ lý do một bài bị giữ lại. | Nguồn: [Postprism](https://postprism.app/blog/how-facebook-algorithm-works), [Transparency Center](https://transparency.meta.com/enforcement/taking-action/lowering-distribution-of-problematic-content/)
- [Meta] Tài khoản có hành vi spam hoặc tương tác giả bị hạ bình luận và giảm phân phối (khoảng 500.000 tài khoản trong nửa đầu 2025). | Nguồn: [Meta for Creators](https://creators.facebook.com/blog/combating-unoriginal-content)
- [Bên thứ ba] Có trường hợp Trang bị treo đề xuất do máy nhận nhầm và phải khiếu nại nhiều lần (làn sóng Trang rượu vang đầu 2026). | Nguồn: [Northwest Wine Report](https://www.northwestwinereport.com/2026/02/primer-on-facebook-page-recommendation-suspensions.html)

### Inferences
- [Suy luận] Trang Nhóc Lém Lỉnh rơi đúng vào cả hai quy định: video AI tả thực mà "đa số người xem tưởng là người thật" (cần nhãn AI cho từng Reel) và một dàn nhân vật người do AI tạo xuất hiện đều đặn (cần nhãn "AI-generated Page"). Vì 23 Reel đã đăng đều sau ngày 02/12 và công cụ đăng không gắn nhãn, trừ khi chủ trang đã tự bật nhãn bằng tay, trang đang ở trạng thái "đăng lặp lại không nhãn".
- [Suy luận, chưa kiểm chứng] Chuỗi Reel gần nhất tụt về 245 đến 570 view (25/12 đến 28/12) có thể do nội dung yếu, nhưng cũng khớp với kịch bản Trang hoặc bài bị loại khỏi đề xuất. Hai giả thuyết phân biệt được trong 5 phút bằng Page Status, Support home và thông báo "cần nhãn AI" ở từng bài. Tệp Flow/Veo nhiều khả năng mang siêu dữ liệu nguồn gốc AI mà Meta đọc được, nên các clip Flow sắp đăng (từ 30/12) dễ bị nhận diện hơn video cũ.
- [Suy luận] Thứ tự hành động đề xuất, tất cả miễn phí: (1) chủ trang kiểm tra trạng thái đề xuất và các bài bị gắn cờ, khoảng 5 phút; (2) bật nhãn AI cho các Reel đã đăng nếu giao diện cho phép, ưu tiên Reel còn đang có view; (3) quyết định nhãn "AI-generated Page" (đây là thay đổi định vị Trang nên cần chủ trang duyệt); (4) với Reel mới, hoặc đăng tay trên điện thoại và bật "Add AI label", hoặc tìm đường đăng qua API có `is_ai_generated` (Windsor hiện không có; hỏi Windsor hoặc dùng công cụ khác là việc cần chủ trang quyết). Mỗi Reel đăng tay tốn khoảng 2 phút.
- [Suy luận] Meta nói nhãn không làm giảm reach, nhưng người xem thấy "AI info" có thể phản ứng khác (bình luận, mức tin). Đây là đánh đổi không tránh được: không nhãn thì mất hẳn kênh đề xuất, là nguồn của gần như toàn bộ view. Nên theo dõi tỉ lệ xem hết và follow trước và sau khi gắn nhãn.
- [Suy luận] Các việc khác cần tránh để giữ điều kiện đề xuất: caption kêu gọi like, share, tag máy móc; tặng quà, mini game; chia sẻ dồn dập vào nhiều nhóm với cùng nội dung (có thể bị coi là spam); mọi hình thức mua tương tác.

### Gaps
- Không mở được hai trang gốc của Meta về quy định nhãn AI vì yêu cầu cấp quyền truy cập không ai trả lời trong đêm: `https://about.fb.com/news/2024/04/metas-approach-to-labeling-ai-generated-content-and-manipulated-media/` và `https://creators.facebook.com/blog/evolving-our-approach-to-labeling-ai-generated-content`. Một trang chép lại nguyên văn (`elevenforum.com`) bị robots chặn. Toàn bộ phần nhãn AI ở trên dựa vào nhiều nguồn thứ cấp thuật lại giống nhau; nên có người đọc lại bản gốc trước khi quyết định về nhãn Trang.
- Chưa biết trang hiện có đang bị loại khỏi đề xuất hay có bài nào bị gắn cờ không; chỉ chủ trang xem được trong ứng dụng.
- Chưa biết Meta cần bao nhiêu bài không nhãn thì hạn chế cả Trang, mức giảm reach bao nhiêu, và việc gắn nhãn sau có khôi phục phân phối cho Reel cũ hay không.
- Chưa xác minh trực tiếp trên developers.facebook.com tham số `is_ai_generated` và khả năng sửa nhãn bài cũ ở Graph API v27.0; thông tin đến từ các kho mã nguồn và blog công cụ.
- Chưa nghiên cứu liệu nội dung lấy trẻ nhỏ làm nhân vật chính (kể cả trẻ do AI tạo) có chịu thêm giới hạn đề xuất nào của Meta hay không; đây là điểm nên tra tiếp.

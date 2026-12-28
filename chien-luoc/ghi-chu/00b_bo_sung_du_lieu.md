# 00b. Data addendum from the coordinator (2026-12-28, after round 1)

Round 1 researchers raised a hypothesis: Meta's rule of 2026-12-02 (realistic AI content without an AI label is not recommended to non-followers) may already be limiting this page, because the last two Reels got only 282 and 245 plays.

The coordinator tested this against the page's own Insights (field `post_impressions_fan` = views by people who already follow the Page, versus organic views). Result: **the hypothesis is not supported so far.** Every Reel, including the two most recent, still gets most of its views from non-followers. The weak Reels simply stop after a small test audience of roughly 200 to 800 non-followers.

| Posted (UTC) | Total | Organic | From followers | % followers | From non-followers | Caption start |
|---|---|---|---|---|---|---|
| 12-06 06:46 | 7744 | 7739 | 184 | 2 | 7555 | Bố cứ tưởng nuôi con là tốn tiền ăn |
| 12-06 13:05 | 76727 | 72824 | 713 | 1 | 72111 | Khi mẹ mải coi Tít Tót |
| 12-07 02:08 | 1032 | 1032 | 234 | 23 | 798 | Nhà có một vị sếp nhỏ |
| 12-08 15:13 | 21019 | 14830 | 198 | 1 | 14632 | Ba đi làm mà chưa được Bé Út cho phép |
| 12-09 00:44 | 507 | 506 | 114 | 23 | 392 | Út cứ tưởng ba sợ mẹ |
| 12-10 03:06 | 33214 | 948 | 187 | 20 | 761 | Út dạy Bông ăn (ads) |
| 12-12 01:45 | 8682 | 560 | 138 | 25 | 422 | Hai anh em mới vào nghề (ads) |
| 12-12 04:18 | 2364 | 2364 | 147 | 6 | 2217 | Mẹ dặn Út nghe điện thoại |
| 12-12 13:42 | 503 | 501 | 118 | 24 | 383 | Út phát hiện mình có siêu năng lực |
| 12-13 08:33 | 380 | 377 | 98 | 26 | 279 | Ba tưởng cuối tuần được nghỉ ngơi |
| 12-13 13:04 | 878 | 876 | 156 | 18 | 720 | Ba Mẹ cứ yên tâm |
| 12-20 03:56 | 429 | 428 | 131 | 31 | 297 | Chưa đi làm ngày nào mà Út đã xin nghỉ phép |
| 12-20 10:28 | 1331 | 1328 | 138 | 10 | 1190 | Cùng hắt xì |
| 12-21 13:27 | 1814 | 1812 | 176 | 10 | 1636 | Mẹ chỉ muốn ngủ một giấc bình yên |
| 12-22 00:34 | 19448 | 19448 | 189 | 1 | 19259 | Anh Hai vs Bé Út Tập 1 |
| 12-23 00:36 | 6851 | 6844 | 235 | 3 | 6609 | Tập 2 |
| 12-23 13:19 | 486 | 484 | 153 | 32 | 331 | Tập 3 |
| 12-24 13:21 | 1074 | 1074 | 106 | 10 | 968 | Tập 4 |
| 12-25 02:00 | 6704 | 6702 | 114 | 2 | 6588 | Tập 5 |
| 12-25 23:31 | 570 | 568 | 78 | 14 | 490 | Tập 6 |
| 12-26 14:53 | 1801 | 1801 | 94 | 5 | 1707 | Tập 7 |
| 12-27 13:53 | 283 | 282 | 59 | 21 | 223 | Mai anh Tony thi |
| 12-28 02:35 | 247 | 247 | 21 | 9 | 226 | Út nộp đơn khiếu nại Ba (the code-drawn cartoon) |

Reading:
- As of 2026-12-28 the Page is still being recommended to non-followers. The AI-label rule is a real future risk to manage, not a proven current cause of low plays.
- Each Reel gets a test audience of a few hundred non-followers; whether it expands depends on how that audience watches. This matches the completion-rate pattern in the brief.
- Only 20 to 235 of the 497 followers see any given Reel, so follower reach alone is worth at most a few hundred views per post.
- The posting pipeline (Windsor.ai connector) cannot set Meta's AI label: its create_reel action accepts only account, video_url and description. Labels would have to be switched on by hand in Facebook after posting, or the Page-level "AI-generated Page" label used, which needs the owner's approval.

Also verified by hand on 2026-12-28 in Google Flow: Omni 1.2 Flash 8 s at 720p cost 24 credits and followed the gag script; Veo 3.1 Lite 8 s cost 10 credits and went off script. The 360p price (1 credit per second) is reported by research, not yet verified by hand.

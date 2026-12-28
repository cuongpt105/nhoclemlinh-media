# 09. Red team and KPI operating plan (Nhóc Lém Lỉnh, 29/12/2026 to 17/01/2027)

Written 2026-12-28 by the KPI strategist / red team. Inputs: `00_boi_canh.md`, `00b_bo_sung_du_lieu.md`, notes 01b, 02, 05b, 06, 07b (read in full), 03 and 04 (skimmed: takeaways, top-15 list, series section), plus the shot plans of the five unposted videos in `video-goc/chua-dang/`. Four web searches were used to settle specific doubts (no page fetches). The simulation code is `09_mo_phong_kpi.py` in this folder; every number in section B comes from running it.

Tags used throughout: **[M]** = measured on this page (Insights via the brief). **[B]** = outside benchmark. **[A]** = my assumption or inference.

## Bottom line (read this first)

1. **The KPI asks the page to repeat its entire first 23 days in 20 days, without the two things those days had.** [M] First 23 days: 143,545 organic plays and +493 net followers. Those days contained a launch week and an ad burst, and the page now has no dialogue production.
2. **The page's "organic" record is entangled with ads.** [M] 31,619 of the 43,145 organic 3-second views of 5-13 Dec (73%) fell on 10-12 Dec, the three days on which 25,183 ad 3-second views were delivered. Organic views collapsed to 567, 197, 69 a day when ads stopped. [M] Among the 19 Reels that had zero ad plays, the best is 19,446 plays and the mean is 2,863. The owner himself has said the high-view videos were high because of ads. This is the most important input in the whole forecast and none of the seven notes builds on it.
3. **Follows are not proportional to views on this page.** [M] Daily follows = 14.4 + 3.45 per 1,000 organic 3-second views (22 days, r = 0.67), which is about 1.5 follows per 1,000 plays plus roughly 14 follows per posting day that do not depend on views. On the biggest day (11 Dec) the page gained 91 followers on about 52,000 plays: 1.7 per 1,000. So 100,000 views is worth about 150 view-driven follows, not 500.
4. **Verdict.** Probability of +100,000 views: about 8% (22% if the history is taken at face value, under 1% if the no-ad record is the truth). Probability of +500 net followers: about 1% (0.3% in the base model), at most about 7% in the most favourable combination (history at face value, invites new and working, manual follows back at 15 a day). Most likely finish: about 36,000 views (10th to 90th percentile 15,000 to 92,000) and about 165 net followers (95 to 275).
5. **The plan that gives the best chance:** post the five dialogue videos every 3 days (not every 4), run silent clips as a measured experiment with a pre-written stop rule, keep one dialogue video in reserve for the day after any hit, put Meta's AI label on every new Reel, keep owner time to 5 to 6 minutes a day, and find out within one week what actually produced the 20 to 49 follows a day of 21-25 Dec.

---

## A. Disagreements with the research notes

### A1. "100,000 views and 500 followers are mutually consistent"
- Claim: "+500 follows at the blended 0.48% per play needs about 104,000 plays" (02, Q0). "+100,000 views implies roughly 370 to 620 new followers at current conversion" (06, section 8).
- Counter [M]: the blended rate mixes two different things. Regressing daily new follows on daily organic 3-second views (6-27 Dec, 22 days) gives follows = 14.4 + 0.00345 x views, r = 0.67. The page's 3-second views are 43% of plays (61,468 / 143,545), so the slope is 0.00345 x 0.43 = 1.48 follows per 1,000 plays. Check on the biggest day: 11 Dec, 91 follows on 22,491 3-second views (about 52,300 plays) = 1.74 per 1,000 plays. Check on the week 20-26 Dec: 196 follows; view-driven part 17,652 x 0.0033 = 58; the other 138 (19.7 a day) did not come with views.
- Plan should assume: view-driven follows 1.5 per 1,000 organic plays (range 1.0 to 2.0), plus a manual, posting-day baseline of 3 to 18 a day that is the owner's own work and has been falling (9, 7, 3 on 26-28 Dec). At exactly 100,000 plays: 150 + 20 x (3 to 18) = 210 to 510 gross, minus about 40 unfollows ([M] 45 unfollows on 538 follows, 8.4%).

### A2. "Inviting reactors is the main follow path"
- Claim: "manual invites plausibly explain most of the non-attributed follows" and the lever ranking puts daily invites first (02, Q0).
- Counter [M]: (a) 21 Dec had 49 new follows while the Reels posted on 20-21 Dec collected 27 + 45 + 42 = 114 reactions in their whole life. Invites alone would need 43% acceptance; the only benchmark in the note is 15 to 20% from 2016 [B]. (b) In 20-28 Dec non-attributed follows were 177 against 467 reactions (38%); in 5-13 Dec they were 125 against 1,161 reactions (11%). One mechanism cannot give both ratios. (c) [A] It is not established that invites were being pressed systematically before 28/12; the 28/12 plan lists it as a daily owner task going forward.
- Plan should assume: invites are worth between 0 and +0.9 follows per 1,000 plays ([A] 0.8% of plays react, 75% get invited, 0 to 15% accept). Keep them because they cost 2 to 3 minutes, but measure them (owner sends one number a day: invites pressed). Do not build the follower forecast on them.

### A3. "Group shares and comments on other Pages yield nothing, drop them"
- Claim: "each group share returned on the order of tens of plays and about zero follows" (02, Q6); "the cheap decision is to keep only Invite to follow" (01b, section 9).
- Counter [M]: the unexplained 14 to 20 follows per posting day (A1) are larger than everything views produced in 20-26 Dec (138 versus 58). Something the owner did by hand produced them, and its fade (9, 7, 3) matches his own report of "little result lately". The notes infer "zero follows" from share counts and plays, which is the wrong evidence: these follows never show up as Reel plays.
- Plan should assume: unknown source, possibly a finite pool (friends, colleagues, one-time group posts). Ask the owner one question (section F). Keep whichever action produced it if it is repeatable in 3 minutes a day; drop the rest. Do not declare the manual work worthless before identifying it.

### A4. "Late take-off is proven on this page; judge a Reel at day 7"
- Claim: "The surge therefore came from a Reel that was three to five days old ... judge a Reel at day 7, not day 1" (01b, section 3). Note 06 (section 5) flags the ad overlap as ambiguous and moves on.
- Counter [M]: organic 3-second views by day, 6-13 Dec: 2,836, 811, 3,088, 4,186, 2,683, **22,491**, 6,445, 567. Ad 3-second views the same days: 285, 766, 9, 0, 13,144, **9,066**, 2,973, 2,420. The "late wave" sits exactly on the ad burst. [M] In the no-ad period every hit showed itself in its first day: "Tập 1" was posted 22/12 at 07:34 Vietnam time and the page logged 7,321 organic 3-second views that same day. [M] The no-ad Reel with the best retention on the page (Tập 1: 24.3 s average watch, 39% completion) reached 19,446 plays; "Tít Tót" with similar retention (20.6 s, 45%) reached 72,822 during the ad days. [A] The likely mechanism is a halo: ads delivered about 25,000 3-second views of the page's Reels in three days, and the recommender then served that audience the page's best Reel organically. One search found no published study that confirms or refutes such a halo, so this stays an inference, supported by the timing and by the owner's own reading.
- Plan should assume: first read at 24 h, verdict at 72 h, final log at day 7, never delete. For forecasting, use two pools: Pool A (all 23 Reels as Insights labels them) and Pool B (the 19 Reels with zero ad plays). I put 35% on A and 65% on B.

### A5. "100,000 views is roughly a coin flip at 25 to 30 Reels"
- Claim: "60% to 85% at 20 to 30 Reels" on the full history, "about 40 Reels of historical quality gives better than 80% under every model", realistic supply "15 to 30" silent clips (06, section 10).
- Counter: three assumptions fail. (a) It resamples "Tít Tót" at 1 in 23 per Reel as if it were a no-ad result (A4). (b) It treats silent 8 s clips as draws from the dialogue distribution. (c) Supply: [A] 18 generation days x 70% laptop-on x 2 takes at 720p = 25 takes; x 50% that obey the script x 70% that the owner approves = 9, plus the one already approved = about 10 silent clips (range 5 to 21). (d) It counts lifetime plays, but a Reel posted on 14/1 has 3 days to collect them.
- Plan should assume: 15 Reels in total (5 dialogue + about 10 silent). My numbers for that: 22% in Pool A, 0.2% in Pool B (section B).

### A6. "8-second loops are the cheapest views; build every clip to loop"
- Claim: "short looping Reels raise the KPI number directly" (01b, section 1); "khung cuối quay về khung đầu ở mọi gag có thể" (04, B0 rule 4); "short loops are the cheapest views this page can make" (06, section 9).
- Counter: (a) [B] the notes' own benchmarks point both ways: Emplifi's loop gain is for brand clips of 7 s or less; Shortimize finds Reels under 15 s get about 26% fewer views than the same account's other Reels; speech in the first 3 seconds lifts 10-second retention by about 25%, and silent clips have none. (b) [M] every one of the six hits had average watch time of 15.3 s or more; an 8 s clip needs two full loops to deliver that. The page's data cannot tell whether completion or watched seconds drives distribution, because all videos were 24 to 30 s. (c) [A] completion on an 8 s clip is mechanical: an audience that gives 13% completion at 30 s gives about 58% at 8 s under a simple exponential drop-off, so high completion on silent clips will prove nothing. (d) Forcing the last second to reset to the first frame spends it on a reset instead of the reaction shot, which is what earns the Haha that feeds invites. (e) [M] replays do not make followers: the top Reel had about 30,000 replays in 76,727 plays.
- Direct answer to "will 8 s silent clips beat 24 s dialogue videos on this page": per Reel, probably not. My prior: 35% they flop (median near 350 plays, like the cartoon's 245), 45% they are weak (same base as dialogue, half the hit rate), 20% they match or beat dialogue. But they do not compete with dialogue for a slot; dialogue supply is fixed at five.
- Plan should assume: loop endings only where the gag is a loop by nature. Report first plays next to plays so that loop inflation is visible. Judge silent clips on non-follower plays and follows, not on completion.

### A7. "One Reel a day is the floor; test two a day" and the owner's idea of three a day
- Claim: 01b section 5 proposes 11:30 and 20:00; 06 section 9 says "doubling Reel count should roughly double expected views".
- Counter: with about 0.55 approved clips per day (A5) the question does not arise in week 1. [M] On the six days with two Reels, the later one did better three times and worse three times. [A] Volume only pays if quality holds: 26 diluted silent clips give 35% in Pool A against 22% for 10 normal ones, while 26 clips as good as the dialogue history would give 85% (Pool A) or 29% (Pool B). In Pool B that last case is the only route above 5%.
- Plan should assume: one Reel a day at 20:00. A second slot at 11:45 opens only when Gate 1 (section D) is passed and the bank holds 3 or more approved clips. Never fill a slot with an unapproved or weak clip: an empty day costs about one median clip, roughly 500 plays or 0.5% of the target.

### A8. "360p plus upscaling is the single highest-leverage test"
- Claim: 05b, top finding 1.
- Counter: credits are not the binding constraint. 48 credits already buy two native 720p takes a day, 36 takes in 18 days, against about 10 approved clips expected. What binds is laptop-on days, the obey rate, the owner's review and the quality of the gag. A 360p source is 360 x 640; third-party spec sheets put the floor for Reel uploads at 540 x 960 ([Ayrshare](https://ayrshare.com/docs/media-guidelines/facebook_pages), [Postiz](https://postiz.com/blog/facebook-reel-size)) and one puts it at 720 x 1280 ([Aiarty](https://www.aiarty.com/knowledge-base/facebook-reel-size.htm)); a Dash Hudson guide lists blur from low resolution among the things to keep out of Reels ([Dash Hudson](https://www.dashhudson.com/blog/facebook-reels-algorithm)). Note 05b itself cites a developer who says upscaled 360p is not the same picture as native 720p, and found no seed control, so a good 360p draft does not guarantee the same take at 720p.
- Plan should assume: all posted clips are native 720p. 360p is used only as an 8-credit obedience draft for risky gags (dog moving, three actors). Posting upscaled 360p is tested only if silent clips pass Gate 1 and supply becomes the limit, and then on 3 posts, not 1.

### A9. "Check AI labels before anything else; nothing else matters until that is fixed"
- Claim: 01b (reading guide and summary item 1); 07b section 0 lists as MUST: label all 23 old Reels, add the Page label, add a caption line, today.
- Counter [M]: 00b shows every Reel, including the two newest, still gets 68 to 99% of its views from non-followers (79% and 91% for the last two). Their low plays are explained by retention (7.0 s and 5.1 s average watch). The diagnosis "labels are why plays are low" is refuted for now.
- But I agree with labelling everything new, from the first post. Reasons: this plan may not recommend breaking Meta policy; the downside is total (a Page that loses recommendations gets follower views only, [M] median 138 per Reel, which ends the KPI); Meta says the label is neutral and note 08 found an independent Instagram measurement with no significant reach penalty [B]. The Flow clips are the most exposed, because they carry a visible sparkle and SynthID.
- Plan should assume: (1) every new Reel gets Meta's AI label within minutes of publishing; (2) the 23 old Reels are labelled in one 10-minute batch during week 1 (they earn about 170 plays a day in total, so the reason is the "repeated unlabelled posts" counter, not their reach); (3) the Page-level label and an intro line are the owner's decision (section F); (4) non-follower share is watched on every post as the alarm (section D). The Windsor action cannot set the label. Native scheduling of Reels exists in Meta Business Suite ([Lilach Bullock](https://www.lilachbullock.com/how-to-schedule-a-facebook-reel/), [SocialBee](https://socialbee.com/blog/can-you-schedule-reels-on-facebook/)); whether its desktop composer shows the AI label switch is unconfirmed (one guide only says the Facebook label is applied in-app or through the Graph API field: [Kompozy](https://kompozy.io/how-to/label-ai-content-instagram-facebook)). Check once on 29/12.

### A10. Spread the five dialogue videos or front-load them
- Claim: the approved schedule is every 4 days (29/12, 2/1, 6/1, 10/1, 14/1); 01b section 3 says "back-loading the best ideas wastes tail views".
- Counter with numbers: moving to every 3 days (29/12, 1/1, 4/1, 7/1, 10/1) raises median views from 47,204 to 48,349 (+2.4%) and P(100k) from 21.1% to 22.3% in Pool A. The views effect is real but small; nobody should present it as a lever.
- Why I still recommend every 3 days: (a) information. All five then have 7 or more days of data by 17/1, in time to tell the owner how long to cut the next Higgsfield batch. Under the approved dates the 14/1 video has 3.2 days. (b) They are the control arm against which silent clips are read, so they must stay interleaved, not fired in a block. (c) Reserve rule: the next unposted dialogue video moves to the evening after any hit (section D).
- Suggested order after whatever is already queued for 29/12 [A, low confidence, from the shot plans, I cannot hear them]: 27 "Bông ăn đó Mẹ!" (Út exposes Ba to Mẹ, closest to the proven pattern), 29 "Bụng Ba kêu gì?" (shortest, 16.3 s), 25, 26, 28 (longest, 21.3 s).

### A11. "Út versus Ba/Mẹ outperforms" and "24 seconds is the proven format"
- Claim: brief, "What the data says"; 02 Q3; 01b section 4.
- Counter [M]: the three parent-theme hits were the 1st, 2nd and 4th Reels the page ever posted (6-8 Dec), and two of them were touched by ads. Since 9 Dec the same theme is 0 for 9 above 2,400 plays (504, 2,363, 500, 376, 875, 427, 1,327, 1,811, 280), while the Anh Hai series had 3 hits in 7. The follow-rate gap (1.8 versus 0.7 attributed follows per 1,000 organic plays) rests on 181 of 191 parent-theme follows that came from those three launch-week Reels. On length: 3 of 5 Reels at 24 s reached 35% completion against 1 of 16 at 28 to 30 s (Fisher p = 0.03), but length is confounded with launch week and ads.
- Plan should assume: no theme premium; dialogue hit rate 21 to 27% with wide error. The five trimmed videos (16.3 to 21.3 s, all parent theme) are the clean test of length, which is one more reason to finish them by 10/1.

### A12. The idea bank's ratings, order and series (04)
- "Mức tạo: Dễ, Rủi ro: Thấp" is given to gags with 4 to 6 beats and 3 actors in 8 seconds. G01 has a creak, a squeak, a door click, a wake-up and a walk back. G08 has Ba peeking, Út pointing, Bông peeking, Út pointing again, a plea, a head shake and a reset. Note 05b section 6 says one action chain, at most three beats, and that two simultaneous actions is where the tool failed. Assume instead: 3 beats, at most 2 moving characters, Bông still or absent in week 1.
- "Bắt đầu bằng gag gần như bất động để học công cụ" optimises production ease. The first clips get the longest tail and set the owner's trust; lead with the strongest two-person gags (G41 "Ba thử giùm", G46 "Điện thoại chuối", G04 "Ngủ trưa giả vờ").
- Date-bound gags (G62 for the night of 31/12) have a one-day shelf life and need generation, approval and posting on exact days with no slack. Skip them. G63 works for any day in early January.
- Eight numbered series ("Ba ngủ gật #N") conflict with [M] the record of the only numbered series (episodes 1 to 7: 19,446, 6,843, 483, 1,073, 6,701, 566, 1,800), with 01b section 6 on episode captions, and with the 17 Dec mass-produced rule in 07b. Recurring premises are fine; numbering is not.
- 4-second clips at 12 credits cannot hold a setup and a reversal. Not in this trial.

### A13. "The Reels A/B test is the best free lever for the five dialogue Reels"
- Claim: 01b section 8 and summary item 4.
- Counter: it lives in the mobile composer, so the owner would have to post each Reel by hand at 20:00 (about 2 minutes each, and no timed posting). [M] Weak Reels here get 223 to 2,217 non-follower views in total, so each of 2 to 4 variants would be judged on a few hundred views. Reels autoplay; caption and cover move little. Skip.

### A14. Stories, albums, comment replies, cross-posting
- Claim: 02 ranks 6, 7 and 12; 06 section 11 proposes album and Story test arms.
- Counter with the notes' own arithmetic: Stories add 200 to 1,000 views in 20 days, albums about 85 views each [B], cross-posting adds nothing to a Facebook KPI. Together under 2% of the target. Facebook's own AI already replies to comments.
- Plan should assume: none of these is planned work. The assistant replies to comments by hand only on a hit.

### A15. Posting time
- 03 section 8 suggests alternating silent clips between noon and early morning; 01b section 5 says to stop spending effort on timing; 06 section 11 says keep the time constant. They cannot all be followed. [M] The four biggest Reels went out at 20:05, 07:34, 22:13 and 13:46. Assume: everything at 20:00, so format is the only variable.

### A16. What the "Follow 24h" column and the word "views" mean
- [M] The first three Reels show 161 "Follow 24h" follows, but the whole page gained 133 follows on 5-7 Dec and 141 through 8 Dec. The column cannot be a strict 24-hour count; treat it as lifetime Reel-attributed follows. So "follows per 1,000 first plays" divides early-network follows by plays that arrived days later.
- [M] 3-second views are 43% of plays. The brief's baseline (194,000) and pace (5,000 a day) are in plays. If the owner reads the KPI as 3-second views, the target is 2.3 times harder. Section F asks him to confirm.

---

## B. Quantitative model

### Method
Monte Carlo, 200,000 runs per scenario, fixed seed, in `09_mo_phong_kpi.py`.
- [M] No Reel on this page ended between 2,364 and 6,700 organic plays, so each new Reel is either a "hit" (resampled from the page's hits) or "base" (resampled from the non-hits), with lognormal jitter (sigma 0.3).
- Pool A: all 23 Reels as labelled. 6 hits (6,701 to 72,822, mean 21,396), 17 base (mean 892, median 566). Dialogue hit rate drawn from Beta(6.5, 17.5), mean 27%.
- Pool B: the 19 Reels with zero ad plays. 4 hits (6,701 to 19,446, mean 10,182). Hit rate from Beta(4.5, 15.5), mean 23%.
- [A] Silent clips: three states. Flop: hit rate 2%, base x0.6. Weak: hit rate 12%, base x1.0. Good: hit rate 25%, base x1.3. Prior weights 35 / 45 / 20.
- [B/A] Only plays that arrive inside the window count: share = 1 - exp(-age / 2.8 days), about 30% in 24 h, 66% in 72 h, 92% in 7 days (shape of the Instagram curve in 06; not measured here).
- [M] Old catalogue tail: +3,000 plays (73 organic 3-second views a day in 14-19 Dec / 0.43 x 20).
- Follows: manual baseline per posting day, triangular 3 / 8 / 18 [A, anchored on M: 14 to 20 in 20-25 Dec, 6 on 26-27 Dec]; view-driven 1.5 per 1,000 organic plays, sd 0.35 [M]; silent clips convert at 0.3 to 0.9 of that [A]; unfollows Poisson 40 [M]. Net follows is what is compared with 500.

### Results, 29/12 to 17/1 (views = Reel plays, replays included)

Pool A (history taken at face value)

| Scenario | Reels | Views median | Views P10 to P90 | P(views >= 100k) | Net follows median | P10 to P90 | P(net follows >= 500) |
|---|---|---|---|---|---|---|---|
| S1 dialogue only, approved dates | 5 | 19,235 | 6,627 to 83,593 | 5.9% | 79 | 43 to 172 | 0.0% |
| S2 approved dates + 6 silent (hit 10%) | 11 | 33,055 | 13,476 to 108,433 | 12.6% | 138 | 76 to 243 | 0.1% |
| S3 every 3 days + 10 silent, flop | 15 | 28,583 | 12,462 to 101,063 | 10.3% | 163 | 89 to 274 | 0.2% |
| S4 every 3 days + 10 silent, weak | 15 | 48,349 | 20,657 to 134,828 | 22.3% | 183 | 102 to 304 | 0.5% |
| S5 every 3 days + 13 silent, good | 18 | 94,103 | 40,305 to 191,342 | 46.7% | 259 | 150 to 416 | 3.5% |
| S6 volume: 26 silent, diluted (hit 8%, base x0.8) | 31 | 73,486 | 34,294 to 166,577 | 35.3% | 224 | 128 to 360 | 1.3% |
| S7 volume: 26 silent as good as dialogue history | 31 | 173,030 | 87,078 to 296,758 | 84.8% | 348 | 210 to 547 | 15.6% |

Pool B (no-ad Reels only)

| Scenario | Reels | Views median | Views P10 to P90 | P(views >= 100k) | Net follows median | P10 to P90 | P(net follows >= 500) |
|---|---|---|---|---|---|---|---|
| S1 | 5 | 13,547 | 6,325 to 31,914 | 0.0% | 68 | 40 to 105 | 0.0% |
| S2 | 11 | 24,212 | 12,650 to 46,169 | 0.0% | 118 | 69 to 179 | 0.0% |
| S3 | 15 | 21,377 | 11,955 to 42,109 | 0.0% | 143 | 81 to 220 | 0.0% |
| S4 | 15 | 34,141 | 18,815 to 59,116 | 0.2% | 154 | 91 to 233 | 0.0% |
| S5 | 18 | 54,849 | 33,474 to 84,667 | 3.3% | 204 | 126 to 300 | 0.0% |
| S6 | 31 | 49,387 | 30,691 to 77,738 | 1.7% | 188 | 112 to 281 | 0.0% |
| S7 | 31 | 85,156 | 56,427 to 121,920 | 29.0% | 240 | 154 to 344 | 0.1% |

Blended belief (silent prior 35 / 45 / 20 over S3 / S4 / S5)

| Weight on Pool A | Views median | Views P10 to P90 | P(>= 100k) | P(>= 50k) | Net follows median | P10 to P90 | P(>= 500) | P(>= 250) |
|---|---|---|---|---|---|---|---|---|
| 25% | 34,928 | 15,271 to 82,262 | 6.3% | 28.7% | 164 | 93 to 265 | 0.2% | 13.4% |
| **35% (my weight)** | **35,924** | **15,396 to 92,106** | **8.3%** | 31.1% | **167** | **94 to 273** | **0.3%** | 14.8% |
| 50% | 37,796 | 15,684 to 108,334 | 11.9% | 34.9% | 171 | 95 to 287 | 0.5% | 17.4% |

### Which input matters most
Sensitivity around S4, Pool A, one input changed at a time:

| Change | Views median | P(views >= 100k) | Net follows median | P(net >= 500) |
|---|---|---|---|---|
| Baseline S4 | 48,562 | 22.5% | 183 | 0.5% |
| **No Reel above 50,000 possible** | 38,641 | **0.5%** | 160 | 0.0% |
| Dialogue hit rate 10% / 40% | 33,783 / 62,523 | 12.5% / 30.0% | 160 / 201 | 0.1% / 0.9% |
| Silent hit rate 2% / 25% | 31,847 / 77,650 | 11.3% / 38.2% | 166 / 204 | 0.2% / 1.0% |
| Silent base x0.6 / x2.0 (loops, replays) | 45,392 / 55,934 | 21.1% / 25.7% | 180 / 189 | 0.4% / 0.5% |
| 6 / 13 / 26 silent clips, same quality | 36,275 / 55,907 / 99,721 | 15.3% / 25.9% / 49.9% | 119 / 210 / 244 | 0.1% / 0.9% / 2.4% |
| Plays arrive faster / slower (tau 1.5 / 5 days) | 49,828 / 44,338 | 23.7% / 18.0% | 184 / 177 | 0.5% / 0.3% |
| Manual follows 3 / 15 per posting day | unchanged | unchanged | 73 / 255 | 0.1% / 1.3% |
| View-driven follows 2.4 per 1,000 (invites new and working) | unchanged | unchanged | 216 | 3.3% |
| 2.4 per 1,000 and 15 manual a day | unchanged | unchanged | 286 | 7.1% |

Plainly:
- **Views are decided by one thing: whether a Reel above about 50,000 plays can happen without ads.** In S4 / Pool A, 31% of runs contain such a Reel; 70% of those runs reach 100,000; without one the chance is 1.0%; 97% of all successful runs contain one. Remove that possibility and the chance falls from 22.5% to 0.5%. The page has one such Reel in 23 and it happened during the ad burst.
- Second: the silent clips' hit rate (11% to 38%). Third: the number of approved clips of equal quality (15% to 50%). Loop inflation of the base (x0.6 to x2.0) barely moves the result: 21% to 26%.
- **Follows are decided by the manual baseline**, not by views: 3 a day gives a median of 73, 15 a day gives 255. No single input brings the follower target above 8%.

### The 3-month goal (2,000,000 views and 10,000 followers by 2027-03-06)
Same engine, 68 days from 29/12. Added from 21/1: 24 new dialogue Reels (the owner's workflow, about 15 a month). Silent clips continue only if they were "weak" (24 more) or "good" (38 more). Starting point: 194,082 views, 497 followers.

| Model | Total views median | P10 to P90 | P(>= 2M) | P(>= 1M) | Followers median | P10 to P90 | P(>= 10k) | P(>= 2k) |
|---|---|---|---|---|---|---|---|---|
| Pool A | 471,803 | 318,201 to 717,895 | 0.00% | 0.6% | 1,417 | 1,102 to 1,805 | 0.00% | 3.2% |
| Pool A with a Pareto tail (alpha 1.18 fitted to the 6 hits, cap 3M) | 467,255 | 313,148 to 890,093 | 1.95% | 7.6% | 1,430 | 1,097 to 1,979 | 0.00% | 9.5% |
| Pool B | 342,826 | 272,777 to 459,238 | 0.00% | 0.0% | 1,253 | 1,002 to 1,564 | 0.00% | 0.0% |

Even with the page's lifetime blended rate of 3.75 follows per 1,000 plays applied to every play, P(10,000 followers) is 0 to 1.1%. Arithmetic of what is required: +1,805,918 views in 68 days = 26,558 a day, against 4,556 a day in the best no-ad stretch (5.8 times). +9,503 followers = 140 a day against 23 a day so far (6 times).

---

## C. Operating plan, day by day

### Fixed recipes (Google Flow, free tier, 50 credits a day)
- **R-A (default, 48 of 50 credits):** 2 x Omni 1.2 Flash, 720p, 8 s, image-to-video (24 + 24). Take 1 = gag of the day. Take 2 = a different gag if take 1 obeyed the script; one corrected retry if take 1 failed on a single fixable point. Start frames come from Nano Banana inside Flow (0 credits).
- **R-B (draft day, 48 of 50):** 3 x Omni 360p 8 s drafts (8 each, price to be read on the button first, it is not yet verified by hand) for three risky gags, then 1 x Omni 720p 8 s of the one that obeyed (24). Used when the obey rate so far is under 40%.
- **R-C (two-beat, 48 of 50):** 2 x Omni 720p 8 s that meet on one shared keyframe, cut on the action into one 16 s Reel. Only if Gate 1 says "change".
- Not used: Veo 3.1 Lite (went off script in the hand test), 4 s clips, posting upscaled 360p.
- Every gag: 3 beats, at most 2 moving characters, one prop recognisable at a glance, a named sound for each action, no speech, no text, Bông still or absent until week 2.

### Standing rules
- Generation happens in the first window in which the laptop is on, never between 21:00 and 24:00 Vietnam time, and never started after 20:30. The assistant logs the time of the first spend and the credit counter each day to learn whether the refresh is by calendar day or rolling.
- Laptop off or generation refused: nothing is generated, posting is unaffected (clips sit on GitHub, posting runs from the cloud). The schedule has 14 silent slots for about 10 expected clips; the 4 spare slots are the slack.
- A silent slot is filled with the oldest approved clip in the bank. Bank empty = no post that day. Nothing unapproved is ever posted.
- After each download the assistant checks frames (head count, props, no text, action as scripted) and runs ffmpeg level and silence checks. It cannot judge sound; the owner listens.
- Owner routine, 5 to 6 minutes a day: (1) watch each new clip twice with sound and answer "OK" or "Không" plus a few words, 2 min; (2) press Invite on the reactors of the last 3 Reels and send the number pressed, 2 to 3 min; (3) switch on the AI label on tonight's Reel, 1 min, unless he lets the assistant do it (section F).
- Snapshots for every Reel at 2 h, 24 h, 72 h and 7 days: plays, first plays, average watch time, completion, plays from followers and non-followers, Reel-attributed follows, reactions, comments, shares. Page totals every day at 23:59.

D = dialogue video (trimmed, 16 to 21 s). S = silent clip (8 s). All posts at 20:00 Vietnam time. Dialogue dates assume the owner says yes to "every 3 days"; if not, D2 to D5 go on 2/1, 6/1, 10/1, 14/1 and the silent slots shift accordingly.

| Date | Generate (laptop on, outside 21:00-24:00) | Post at 20:00 | Owner | Measure / checkpoint |
|---|---|---|---|---|
| Tue 29/12 | R-A, 48/50: G41 "Ba thử giùm", G46 "Điện thoại chuối". Read the 360p price on the button (0 credits) | **D1** (already queued) | 15 min once: the seven answers in section F, look for "Send Invites" in Business Suite Planner and for the auto-invite waitlist. Then the 5-min routine | Baseline at 00:00: 497 followers, page plays. D1 at 2 h. Check whether Business Suite's Reel composer has scheduling plus the AI label switch |
| Wed 30/12 | R-A, 48/50: G04 "Ngủ trưa giả vờ", G01 "Rón rén rời phòng" (3-beat version) | **S1** "Ba ngủ gật" (approved) | 5 min | D1 at 24 h against the dialogue thresholds. S1 at 2 h |
| Thu 31/12 | R-A, 48/50: G11 "Út đợi Ba mang giày", G08 without the dog's move | **S2** if approved | 5 min | S1 at 24 h: first non-follower count for a silent clip |
| Fri 1/1 | R-A, 48/50: G63 "Quyết tâm năm mới" (Ba and Út only), plus retry slot | **D2** | 5 min | D1 verdict at 72 h |
| Sat 2/1 | R-A or R-B, 48/50 | **S3** | 5 min | **Production check** after 8 takes: obey rate and approval rate. If their product is under 0.3, cut gags to 2 beats and 1 moving character and use R-B |
| Sun 3/1 | R-A, 48/50 | **S4** | 5 min | Bank target: 2 approved clips ahead. First invites read: invites pressed versus non-attributed follows, 29/12 to 2/1 |
| Mon 4/1 | R-A, 48/50 | **D3** | 5 min | D2 verdict at 72 h |
| Tue 5/1 | R-A, 48/50. Add Bông as a still witness (G38) if the obey rate is 60% or more | **S5** | 5 min | Old Reels labelled by now (one 10-min batch, whoever section F says) |
| Wed 6/1 | R-A, 48/50 | **S6** | 5 min | Manual-follow read: follows per posting day not explained by views, 29/12 to 5/1 |
| Thu 7/1 | R-A, 48/50 | **D4** | 5 min | **Gate 1 at 20:00** (S1 to S5 each have 48 h or more). Rerun the simulation with measured silent numbers. D3 verdict |
| Fri 8/1 | By Gate 1: continue R-A, change to R-C, or scale (two different gags a day, both for posting) | **S7** (+ 11:45 slot if "scale" and bank is 3 or more) | 5 min (6 if scaling) | 5-line week report to the owner: views, followers, what passed, what stopped |
| Sat 9/1 | as 8/1, 48/50 | **S8** | 5 min | |
| Sun 10/1 | as 8/1, 48/50 | **D5** | 5 min | D4 verdict at 72 h |
| Mon 11/1 | as 8/1, 48/50 | **S9** | 5 min | |
| Tue 12/1 | as 8/1, 48/50 | **S10** | 5 min | **Gate 2 at 20:00** (first 8 silent clips each have 72 h): stop rule for silent clips |
| Wed 13/1 | R-A, 48/50 | **S11** | 5 min | **Dialogue verdict** (D1 to D5 all at 72 h or more): one page to the owner on length and theme for the Higgsfield batch |
| Thu 14/1 | R-A, 48/50: from today takes go to the bank for after 17/1 | **S12** | 5 min | |
| Fri 15/1 | R-A, 48/50 (bank) | **S13**: last post that still counts for much (54% of its plays arrive before the window closes) | 5 min | |
| Sat 16/1 | R-A, 48/50 (bank) | **S14** only if the bank is 2 or more (34% arrives in time) | 5 min | |
| Sun 17/1 | none needed | post only if the bank is 3 or more (6% arrives in time) | 3 min | Final snapshot at 23:59. Trial report: result against KPI, measured silent distribution, measured invite yield, recommendation for the next month |

Expected output of this table [A]: 5 dialogue + about 10 silent posts (range 5 to 14), and about 125 owner minutes over the 20 days (20 x 5.5 plus the one-off 15).

---

## D. Decision rules, written in advance

Abbreviations: AWT = average watch time. NF = plays from non-followers. PPF = plays per first play. F1k = Reel-attributed follows per 1,000 first plays.

Page baselines [M]: weak Reels end at 223 to 2,217 NF plays (median 490); no Reel ended between 2,218 and 6,587 NF plays; hits start at 6,588. Page PPF 1.49 (194,082 / 130,000), top Reel 1.64. Page F1k 1.7, best Reels 3.0 to 3.6. For 24-30 s videos every hit had AWT of 15.3 s or more and completion of 25% or more.

### D1. Each dialogue video (16 to 21 s), read at 72 h
Thresholds are the old 30 s cut-offs moved to 19 s with an exponential drop-off [A]: 13% at 30 s is about 27% at 19 s; 27% is about 44%.
- Strong: completion 45% or more and NF 2,500 or more. Hit protocol (D5).
- Weak: completion under 27% and NF under 1,000.
- After all five (13/1): if the median completion is 35% or more, or 2 or more of 5 reach 6,000 plays, tell the owner to make the next batch at 16 to 22 s. If the median is under 27% and none reaches 2,500 plays, length was not the problem ([A] this happens by chance 22% of the time even at the historical hit rate, so treat it as a warning, not proof); then the next batch should vary premise, not length.

### D2. Gate 1 for silent clips: first 5 posted, each with 48 h or more (about 7/1)
Completion is ignored for 8 s clips (A6). Read these four:
- **Scale** if 2 or more of 5 have NF 2,500 or more. Open the 11:45 slot when the bank is 3 or more; ask the owner for one more minute a day; test upscaled 360p on 3 posts only if credits become the limit.
- **Continue** unchanged if 1 of 5 has NF 2,500 or more, or the median NF is 600 or more with median AWT of 6 s or more and at least 1 attributed follow in total.
- **Change** if none has NF 2,500 or more and (median NF under 600 or median AWT under 6 s): switch the next 3 clips to the 16 s two-beat format (R-C) with the gag family that earned the most reactions per 1,000 plays.
- Also log PPF: 1.8 or more means the loop is working; under 1.3 means it is not. PPF alone never justifies continuing.

### D3. Gate 2, the stop rule for silent clips: first 8 posted, each with 72 h or more (about 12/1)
- **Stop** silent clips as a views engine if none of the 8 has reached 2,500 plays and the median is under 600. From then on: at most two a week to keep the page alive until dialogue returns, and credits go to building start frames and props for the owner's next dialogue batch. [A] If silent clips were truly as good as the dialogue history (6 of 23 above 2,500), zero in 8 would happen 9% of the time, so the rule wrongly stops a good format about 1 time in 11.
- **Stop at once**, at any count, if the owner rejects 4 takes in a row for looking fake or unfunny, or if Flow starts refusing start frames with the toddler on two consecutive days (then only Ba, Mẹ and Bông ideas, or pause).

### D4. Production rules
- After 8 takes: obey rate x approval rate under 0.3 means simplify (2 beats, 1 moving character) and switch to R-B.
- The same gag is never attempted more than twice.
- Bank at 0 for 2 days running: the assistant tells the owner in one line, nothing else changes.

### D5. If a Reel takes off (trigger: NF 2,500 or more at any snapshot, or 3,000 plays inside 24 h)
Within 24 hours:
1. The next unposted dialogue video moves to the next evening at 20:00, whatever its planned date. This is why one dialogue video is always held back until 10/1.
2. Next generation session: two takes of a new gag with the same premise, room and victim (a new joke, never a re-cut). The owner is asked to review within 12 h.
3. Owner: Invite pressed twice that day (about 3 min each). A 20,000-play Reel brings 100 to 200 reactors.
4. The assistant pins the hit on the Page if the tools allow, answers real comments by hand within a few hours (never implying the family is real), and takes snapshots every 6 h for 48 h.

Within 48 hours:
5. The same-premise silent clip goes out at 20:00 if approved.
6. No flooding: still one Reel a day unless Gate 1 "scale" is on.

Evidence for this rule is thin and I say so: Meta documents a same-author signal (01b section 2); on this page [M] 1 of the 5 no-ad Reels posted within 36 h after a hit became a hit, against 3 of 14 otherwise, which is no difference.

### D6. AI-label and recommendation alarm
- [M] Every Reel so far reached at least 223 non-followers. If two consecutive Reels have NF under 100 at 24 h, assume a recommendation restriction: the owner opens the Page's recommendation status (2 min), posting pauses until it is cleared, labels are fixed first.
- Any in-app notice mentioning an AI label: same procedure, same day.

### D7. Follower levers, read on 3/1 and 6/1
- Invites: if non-attributed follows per day do not move with invites pressed over 5 days (correlation near zero and under 1 follow per 10 invites), cut the routine to every second day.
- Manual baseline: if follows not explained by views stay under 5 per posting day through 5/1, the follower forecast drops to a median of about 75 to 120 and the owner is told so on 6/1.

---

## E. Five highest-leverage moves, and five things to stop

Ranked by expected KPI gain per owner minute.

| # | Move | Expected effect (range) | Owner cost | How fast we learn |
|---|---|---|---|---|
| 1 | **Review clips within 12 hours.** The owner's "OK" is the gate for all new supply | Each approved clip is worth +700 to +3,400 expected plays (typical clip: about 500). Going from 6 to 13 approved clips moves the median from 36,275 to 55,907 views and P(100k) from 15% to 26% (Pool A) | 2 min a day, 40 min in total | Day 2 (approval rate) |
| 2 | **Daily invites, measured, plus one question answered:** what produced the 20 to 49 follows a day on 21-25 Dec | Invites: +0 to +0.9 follows per 1,000 plays, so +0 to +45 at 50,000 plays. The manual source is the biggest follower lever: 3 versus 15 a day is a median of 73 versus 255 net follows | 2 to 3 min a day; 1 min once for the question; 3 min once for the bulk "Send Invites" and waitlist checks | 5 to 7 days |
| 3 | **Dialogue videos every 3 days, one always in reserve for the evening after a hit** | +2.4% median views (+1,145); P(100k) +1.2 points. Main gain is a usable verdict on length by 13/1 for the next 24 videos. Hit follow-up: 0 to +10,000 views, unproven | 0 min (one "yes") | 13/1 |
| 4 | **Meta's AI label on every new Reel** | No gain. Insurance against losing recommendations. [A] If that risk is 5 to 20% in 20 days, it is worth +1,800 to +7,000 expected views at a 36,000 median | 0 to 1 min per post | Every post (non-follower share) |
| 5 | **One-time "Invite friends" from the owner's profile, if he is willing** | [A] Unknown: a few to about 150 follows, depending on how many friends were never invited. These count toward 500 but are not the audience the page needs later | 5 min once | 3 days |

Assistant-side moves that cost the owner nothing and matter more than items 3 to 5: choosing gags for comedy first and for 3 beats, keeping two approved clips in the bank, and rerunning the simulation at Gate 1.

Five things to stop:
1. **Text and photo posts, Story-only content, cross-posting.** [M] 25 posts at about 100 views each; 20 more would add 2% of the target.
2. **Numbered series, date-bound one-day gags, 4-second clips, code-drawn cartoons and puzzles.** [M] The numbered series opened at 19,446 and its last two episodes got 566 and 1,800; the cartoon got 245 plays.
3. **Quoting "100,000 views means 500 followers", and judging silent clips by completion.** Both numbers mislead (A1, A6).
4. **Looking for more free generators, pooling accounts, cropping the watermark, posting upscaled 360p, A/B-testing captions, tuning posting hours.** None touches a binding constraint.
5. **30-second edits, and manual promotion that cannot be traced to follows.** The next Higgsfield batch should be 16 to 24 s. Commenting on other Pages and repeated group shares stop once the 21-25 Dec source is identified, unless it turns out to be one of them.

---

## F. Decisions

### For the owner (one word each)
1. The KPI is read as Reel plays ("Views" in Insights, replays included) and as net followers, 997 on 17/1. **Yes / No**
2. Move the dialogue videos to 29/12, 1/1, 4/1, 7/1, 10/1, with the rule that the next one jumps to the evening after any hit. **Yes / No** (no answer = the approved dates stay)
3. May the assistant switch on Meta's AI label on each new Reel in your Chrome, or schedule Reels in Meta Business Suite with the label on, and label the 23 old Reels once? **Yes / No** (No = you switch it on yourself, 1 minute per post)
4. Add the Page-level "AI-generated Page" label and one intro line saying the family is fictional and AI-made. **Yes / No**
5. Before 28/12, were you already pressing Invite on reactors most days? **Yes / No**
6. What mostly brought the 20 to 49 follows a day on 21-25 Dec? **Friends / Groups / Comments / Invites / Unknown**
7. One-time "Invite friends" to the Page from your personal profile. **Yes / No**

### What the assistant just does
- Generates, checks, downloads and pushes clips to GitHub the moment they exist; posts only what the owner approved; never posts filler.
- Chooses and orders gags and dialogue videos; writes captions (one line that names the situation, 2 to 4 relevant hashtags, no request to like, tag or share, no episode numbers).
- Takes all snapshots, keeps the log of takes (obeyed or not, approved or not, credits, time of first spend), applies the rules in section D without asking, and reports in 5 lines on 8/1, 13/1 and 17/1.
- Reruns `09_mo_phong_kpi.py` at Gate 1 with measured silent numbers and tells the owner the new odds.
- Runs the hit protocol, including moving the reserve dialogue video.
- Does not: delete anything, change name, logo or settings, touch the Higgsfield workflow, send invites or messages, or write anything that implies the family is real.

---

## G. Honest verdict

### The 20 days
- **+100,000 views: about 8%.** Range 6 to 12% depending on how much weight the ad-era history deserves. 22% if Insights' "organic" label on the 72,822-play Reel is taken at face value; 0.2% if the no-ad record (best 19,446, mean 2,863) is the truth. If silent clips turn out as good as dialogue and all 13 slots are filled, 47% and 3% respectively.
- **+500 net followers: about 1%.** 0.3% in the blended base model. In the favourable case (history at face value): about 3% if invites are new and add 0.9 follows per 1,000 plays, about 7% if in addition the manual baseline returns to 15 a day. Only a scenario with 26 clips as good as the old dialogue videos reaches 16%.
- **Both: under 1%.**
- **Most likely result:** 36,000 views (15,000 to 92,000) and 165 net followers (95 to 275). 50,000 views has about a 31% chance; 250 net followers about 15%.
- Why so low: the target equals the page's whole first 23 days (143,545 organic plays, +493 net followers). Those days had a launch week, 50,336 ad plays with an organic wave on the same three days, and ten dialogue videos. The next 20 days have five dialogue videos and an untested format. [M] The only period in which this page ran at the required pace coincided with paid distribution, and this plan does not use it.
- What would change my mind within a week: a Reel passing 25,000 plays with no ads (Pool A becomes believable); 2 of the first 5 silent clips passing 2,500 non-follower plays (the "scale" branch opens); or the manual follow source turning out to be repeatable.

### The 3-month goal (10,000 followers and 2,000,000 views by about 6 March)
- Probability of 2,000,000 views: 0 to 2%. Probability of 10,000 followers: under 1%. Median expectation on 6 March: 340,000 to 470,000 total views and 1,250 to 1,430 followers.
- What would have to be true, all at once:
  1. About 80 Reels in 68 days averaging 22,500 plays each (1,805,918 / 80). That is 7.9 times the no-ad mean (2,863) and 3.6 times the all-history mean (6,241). Equivalently: four or five Reels of 300,000 plays or more, on a page whose no-ad best is 19,446.
  2. Follow conversion of about 5 per 1,000 plays on cold traffic, three times what the biggest day delivered (1.7), or 5.6 to 6.3 million plays at the measured rate.
  3. Dialogue production at one video a day or more, not 15 a month, at the hit rate of the first week, with no fatigue of the kind the Anh Hai series showed.
- A target the data can support for 6 March: 400,000 to 700,000 total views and 1,300 to 2,000 followers. The honest use of the 20-day trial is to find out which of the three conditions can move at all: whether trimmed dialogue restores 35% completion, whether silent clips can carry volume, and what the follow engine really is.

---

## Appendix: caveats on the numbers
- n is 23 Reels, of which 4 were touched by ads and 2 are under 48 hours old. Every tail probability here is soft.
- The split between Pool A and Pool B rests on timing (measured) and on a causal reading (mine, shared by the owner). A no-ad Reel above 25,000 plays would overturn it.
- All silent-clip parameters are assumptions until Gate 1. The first approved clip was rated "tạm được" by the owner, which is one data point.
- The accrual curve is borrowed from Instagram. With slower accrual (tau 5 days) P(100k) in S4 / Pool A is 18.0% instead of 22.5%.
- Insights days are assumed to match the brief's dates; a time-zone offset of a few hours would not change any conclusion above.
- Note 11 (still in progress when this was written) reports that Flow's Omni model has a "Voices" option in Ingredients mode. If that ever gives the family consistent Vietnamese voices on the free tier, dialogue supply stops being fixed at five and the volume scenario S7 becomes the relevant one. It is untested, the brief's constraint 3 says voices cannot be reproduced, and nothing in this plan depends on it.
- To rerun: `python3 09_mo_phong_kpi.py` (numpy only, about a minute). Replace the silent hit rate and base multiplier in the `trial(...)` calls with measured values at Gate 1.

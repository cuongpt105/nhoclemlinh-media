# 01b. How Facebook Reels distribution and ranking work in late 2026 (Nhóc Lém Lỉnh)

Researcher notes, written 2026-12-28. Scope: the mechanics that decide how many views a Reel gets on Facebook in 2026 and what a 500-follower Vietnamese page posting AI-generated photorealistic family comedy (8 to 24 s) can do about each one, in service of the KPI (+100,000 views and +500 followers in 20 days, organic, no spend).

Reading guide for the report writer:
- Method limit: tonight I was allowed WebSearch only, no page fetches. Every finding below comes from search-result text. Where a Meta page is cited, the wording reached me either as a snippet of the Meta page itself or as a third party restating it. I mark this.
- Evidence tags on each finding: **[Meta]** = documented by Meta (newsroom, creators blog, Transparency Center, engineering blog, developer docs). **[Meta via 3P]** = a third party restating a Meta page that I could not open. **[3P]** = third-party study or reporting. Inferences sit in their own sub-section. "Own data" = numbers from `00_boi_canh.md`.
- Age flags: anything older than mid-2025 is marked **(old)**.
- Public studies are almost all brand pages on paid tools. Treat them as weak priors for a 500-follower comedy page; the page's own 23 Reels are better evidence where they conflict.
- Vendor blogs that state precise thresholds with no source ("first 500 impressions", "45% completion unlocks the next tier", "2 to 6 hour window", "12-hour velocity boost", "16 to 29 s dead zone", "trending audio boost") were seen and deliberately not used as findings.
- THE MOST IMPORTANT FINDING IS IN SECTION 7: since 2026-12-02 Meta stops recommending realistic AI content that carries no AI label, and can drop the whole Page from recommendations. This page launched on 2026-12-06 and is photorealistic AI. Check labels before anything else.

## 1. What counts as a "view", and do replays and loops count

### Takeaway
A Reel view is a play, counted when playback starts, and every replay or loop adds another view, so short looping Reels raise the KPI number directly. No Meta document describes a penalty for loops; the ranking system card does track total viewing and watch time of people who finished, and only the monetization program excludes repeat views.

### Cited Findings
- [Meta] On 2024-11-14 Meta made Views the primary Facebook metric. Reel and video "Plays" were renamed Views with the calculation unchanged, and the separate replays metric disappeared from Insights. For photo, text and Story posts, Views replaced Impressions and count each on-screen display, repeats included. (old, still in force) [Meta for Creators](https://creators.facebook.com/blog/introducing-views-to-simplify-content)
- [3P] Kolsquare's reading of the change: a Reel view registers each time the video starts playing, replays included, with no minimum watch duration. [Kolsquare](https://www.kolsquare.com/en/blog/views-are-the-new-impressions-what-metas-metrics-shift-means-for-influencer-marketing)
- [3P] After all Facebook videos became Reels (June 2025), non-Reel video lost its old 3-second threshold; video views now register at about playback start, in line with Reels. [Social Media Today](https://www.socialmediatoday.com/news/how-social-platforms-measure-video-view-counts-infographic/751437)
- [3P] Analytics APIs still expose a replay-free number: Rival IQ documents "Initial Plays" as first plays in a Reels session of 1 millisecond or more, excluding replays. This matches the brief's split between plays and first plays. [Rival IQ help](https://help.rivaliq.com/en/articles/10011700-understanding-video-views)
- [Meta via 3P] In Facebook Content Monetization, not every view is paid: repeat views and views shorter than five seconds are excluded from qualified views. This is a payout rule, not a ranking rule. [Social Media Today](https://www.socialmediatoday.com/news/meta-shares-new-facebook-content-monetization-tips/816163/)
- [Meta] The Facebook Reels system card lists, among input signals, the total watch time from people who watched the Reel to the end and how many times the Reel has been viewed by others. [Meta Transparency Center](https://transparency.meta.com/features/explaining-ranking/fb-reels/)
- [3P] Emplifi (published 2026-03-19; 10,110 Facebook Reels from 704 brand Pages): for micro-length videos of up to 7 seconds, seamless loops went with +18.7% replay rate, +23.6% reach and +16.1% engagement. [Emplifi](https://emplifi.io/resources/facebook-reels-data/), [Yahoo Tech / Social Media Today](https://tech.yahoo.com/social-media/articles/human-speech-presence-help-drive-193108789.html)

### Inferences
- Because the KPI is "views" and a view is a play, an 8 s clip that loops cleanly earns more views per viewer than a 24 s clip. Own data shows the size of the effect: the top Reel had about 30,000 replays inside 76,700 plays (39%).
- No documented loop penalty exists. The only documented exclusion of repeat views is for payouts, which does not apply to a page that is not monetized.
- Loops alone will not carry distribution: the system card's predictions are about how long a person watches, whether they finish, and whether they skip (section 2). An 8 s clip caps watch seconds per play at 8, so it has to win on completion, replays and shares.
- Practical step for the 8 s Flow clips: make the last frame flow back into the first (same framing, action that restarts) so the replay is free. Cost: zero credits, a line in the prompt. Check after 48 h: plays divided by first plays (replay ratio) versus the 24 s hits.

### Gaps
- Meta does not say whether replays weigh more or less than first plays in ranking. Nothing found either way.
- I could not confirm from Meta's own page how Insights "average watch time" treats replays; own data (20.6 s average on a 24 s Reel with 45% completion) suggests replay time is included.

## 2. Ranking signals Meta names for Facebook Reels (2025 to 2026), and which matter most

### Takeaway
Meta's own system card describes Reels ranking as a set of predictions dominated by watching (watch duration, finish, not skip, keep watching more Reels) plus private sharing (Messenger, WhatsApp), likes and negative feedback, with originality, length and topic match as inputs. Meta publishes no weights. Since January 2026 a survey-trained "true interest" model (UTIS) also boosts Reels that match what viewers say they care about, and since October 2025 the system favours same-day Reels.

### Cited Findings
- [Meta] The system card describes a pipeline: gather candidate Reels (from accounts the viewer follows and Reels similar to ones they interacted with), apply integrity processes that reduce problematic content, use input signals such as Reel length, similarity to other Reels and match with the viewer's interests, make predictions, then rank. Models and signals change frequently. [Meta Transparency Center](https://transparency.meta.com/features/explaining-ranking/fb-reels/)
- [Meta via 3P] The card's predictions, as listed by a third party that counted ten: watch duration; keep watching Reels after opening one in full screen; tap a Reel in Feed to open it full screen; like; watch rather than skip; watch to completion; ask to see less like this; hide; and click in then leave straight away. [NBK Social](https://www.nbksocial.com/journal/how-facebook-decides-which-reels-to-show/)
- [Meta via 3P] The card (reported as last updated 2026-06-19) also predicts sharing a Reel via Messenger and to WhatsApp, and notes that Facebook Reels can include recommended content from Instagram. [Post2All](https://www.post2all.com/blog/facebook-algorithm)
- [Meta via 3P] Signals behind those predictions include how often others skipped the Reel, its length, and whether it is original content. [PostBoost](https://postboost.co/learn/facebook-reels-not-getting-views)
- [Meta via 3P] Per person, the system narrows candidates to roughly 10 to 100 Reels before ranking. [AdSync Solutions](https://www.adsyncsolutions.com/how-to-get-viral-on-facebook/)
- [Meta via 3P] Meta publishes predictions and signals but not weights. [PostEverywhere](https://posteverywhere.ai/blog/how-the-facebook-algorithm-works)
- [Meta] Engineering at Meta, 2026-01-14: the User True Interest Survey (UTIS) model is trained on in-feed survey answers about how well a video matches the viewer's interests, is used at retrieval and ranking stages, and helps surface more niche, high-quality content while lifting engagement, retention and satisfaction. [Engineering at Meta](https://engineering.fb.com/2026/01/14/ml-applications/adapting-the-facebook-reels-recsys-ai-model-based-on-user-feedback/)
- [Meta via 3P] Details of the UTIS post: a five-point survey shown at random; older interest heuristics identified true interests with only 48.3% precision. [PPC Land](https://ppc.land/meta-shifts-facebook-reels-beyond-engagement-metrics-with-new-user-survey-model/). Reported test results on 10 million plus users: high-interest ratings +5.4%, low-interest ratings -6.84%, total engagement +5.2%. [ContentStudio](https://contentstudio.io/blog/facebook-algorithm)
- [Meta] October 2025: the recommendation engine began surfacing 50% more Reels published that same day; "friend bubbles" show which Reels and posts a viewer's friends liked and open a private chat on tap; "Not Interested" feedback feeds the recommendations. [Meta Newsroom](https://about.fb.com/news/2025/10/finding-sharing-reels-facebook-just-got-easier-more-fun/)
- [Meta via 3P] Meta's Q4 2025 report said Facebook was surfacing 25% plus more same-day Reels than in the previous quarter. [DesignRush](https://www.designrush.com/agency/social-media-marketing/trends/facebook-algorithm)
- [3P, Meta executive quoted] Facebook VP of Product Jagjit Chawla told CNET (October 2025) that AI-generated video is treated like human-made video by the recommendation algorithm; interest in the topic decides. [CNET via AOL](https://www.aol.com/articles/facebooks-algorithm-aims-show-reels-160000800.html)
- [3P] (old, 2023) "Show more" and "Show less" on a Reel temporarily raise or lower the ranking score of that Reel and similar ones. [TechCrunch](https://techcrunch.com/2023/05/02/meta-rolls-out-new-discovery-and-personalization-controls-for-facebook-reels)
- [3P] The often-quoted "watch time, likes per reach, sends per reach" ranking is Adam Mosseri speaking about Instagram, not Facebook. [Medium, N. Pk](https://nuhmanpk.medium.com/reverse-engineering-the-reels-algorithm-what-meta-actually-publishes-and-what-everyone-else-is-60e0f836f688)

### Inferences
- Most of the named predictions are about the first seconds and the watch: skip versus watch, watch duration, completion, session continuation. For this page the measurable proxies are average watch seconds and completion. Own data agrees: every Reel above 6,000 organic plays had 25% or more completion and 15 s or more average watch; every Reel under 1,100 plays had 17% or less.
- Private shares are the only "active" engagement Meta names twice (Messenger and WhatsApp). Comments and follows did not appear as predictions in any restatement of the Facebook card that I saw. So "send this to your spouse" type content (Út exposing Ba or Mẹ) is better aligned with named signals than comment-farming. Own data: shares are very low (0 to 15 per Reel), which is the weakest of the page's signals and the clearest room to improve.
- UTIS rewards interest match beyond topic (third-party summaries mention audio, production style and mood). A consistent family-comedy identity should help the system find the right viewers; an abrupt switch to cartoons broke that match (own data: 245 plays, 5 s average watch).
- Friend bubbles turn a like into visible social proof for the liker's friends. This is a display feature, not a documented ranking boost, but it gives likes from local parents some extra reach value.
- Same-day preference means every day without a new Reel gives up the freshest slot. Own data agrees strongly (under 250 views a day with no Reel versus about 4,500 a day with one).

### Gaps
- I could not open the system card, so I cannot confirm the complete prediction list or whether "comment" and "follow the author" appear on the Facebook Reels card (they do on Instagram's).
- No Meta statement ranks the signals by weight for Facebook.

## 3. Initial test audience, how long a Reel stays in play, and late take-offs

### Takeaway
Meta documents no fixed "test batch" for Facebook; candidates are chosen per viewer by interest similarity, so follower count is not a gate. Third-party lifecycle data and the page's own history both show Facebook Reels can start slowly and take off days later, so weak first-day numbers are not final.

### Cited Findings
- [Meta] Candidate Reels for a viewer come from accounts they follow and from Reels similar to those they recently interacted with; ranking then orders them. Nothing in the card ties eligibility to follower count. [Meta Transparency Center](https://transparency.meta.com/features/explaining-ranking/fb-reels/)
- [Meta via 3P, Instagram only] Instagram's creators blog (February 2025) describes staged expansion for non-followers: a small audience first, then the best performers go to progressively wider groups. Meta has published this for Instagram; I found no equivalent Facebook text. (old, Instagram) [Reelxo](https://www.reelxo.tech/blog/instagram-reels-algorithm)
- [3P] Measure Studio lifecycle study (about August 2025, "hundreds of thousands of posts" across platforms; lifespan = time to 95% of lifetime views): Facebook Reels average about 65 days, start slowly, and gain about 30% of their growth after the first month; TikTok and Shorts top out around 35 days. [Measure Studio](https://www.measure.studio/blog/tiktok-vs-reels-vs-shorts), [Measure Studio](https://www.measure.studio/blog/social-media-dashboard)
- [3P, Instagram only] Metricool 2026: Instagram Reels collect about 65% of views in the first three days and about 30% on day one. [Influencer Marketing Hub](https://www.influencermarketinghub.com/blog/instagram-reels-statistics)
- [3P] Shortimize measured Facebook Reel views 6 to 8 days after posting, treating that as a stable comparison point. [Shortimize](https://www.shortimize.com/blog/best-time-to-post-reels-on-facebook)
- [3P] Meta is testing a Reels-first opening screen for Facebook in India (October 2026), first outlined by Facebook head Tom Alison in July 2026 for "video-heavy countries"; no Vietnam test reported. [TechCrunch](https://techcrunch.com/2026/10/06/facebook-tests-going-reels-first-in-india/)

### Inferences
- Own data shows a late take-off on this very page: the two early hits were posted 12-06 and 12-08, yet the page's biggest organic day was 12-11 (22,491 three-second views), when the Reels posted on 12-09 and 12-10 had under 1,000 organic plays each. The surge therefore came from a Reel that was three to five days old (the 12-06 "Tít Tót" Reel or the 12-08 Reel).
- So: do not delete or write off a Reel in its first days, and judge a Reel at day 7, not day 1. Deleting also needs owner approval per the brief.
- Since older Reels keep earning, the 20-day KPI benefits from every good Reel posted early in the window; back-loading the best ideas wastes tail views.
- A 500-follower page is not structurally blocked: 146k organic plays in 23 days on under 500 followers is the proof.

### Gaps
- No Meta document on the size or duration of any initial audience on Facebook. All specific numbers online are unsourced.
- No data on what re-triggers distribution of an older Reel (new comments, shares, or a later hit on the same page). Worth watching in own data: do older Reels rise on days when a new Reel hits?

## 4. Optimal Reel length in 2026: very short (5 to 10 s) versus 15 to 30 s

### Takeaway
The brand-page studies say sub-15 s Reels get fewer views than longer ones and that 45 to 60 s is a sweet spot, but one study finds seamless loops give Reels of 7 s or less a clear lift. For this page the own data is stronger evidence: 24 s with 37 to 45% completion is the proven format; 8 s clips are an experiment that must be built as loops, and must not be judged by brand benchmarks.

### Cited Findings
- [3P] Shortimize (5,136 public Facebook Reels, 1,946 accounts, 2026-01-01 to 2026-10-15, compared within each account, mostly brands and agencies): Reels under 15 s got about 26% fewer views than the same account's other Reels; 1 to 3 minute Reels got about 28% more. [Shortimize](https://www.shortimize.com/blog/best-time-to-post-reels-on-facebook)
- [3P] Socialinsider (2026-08-21, Facebook Reels by length, brand pages): two lengths lead on engagement and views, 45 to 60 s and 120 to 180 s; beyond 180 s both fall below even the shortest videos. Facebook Reels engagement by followers runs 0.15% to 0.30%. [Socialinsider](https://www.socialinsider.io/blog/social-media-video-statistics/)
- [3P] Emplifi (10,110 Facebook Reels, 704 brand Pages, March 2026): loops on videos of 7 s or less: replay rate +18.7%, reach +23.6%, engagement +16.1%. [Emplifi](https://emplifi.io/resources/facebook-reels-data/)
- [3P] Same Emplifi study: Reels where human speech starts within the first three seconds beat music-only Reels, with 10-second retention up almost 25%; a person on screen for at least one second in the first three adds about 10% to 10-second retention, but 30-second views are 2.4% lower; vertical beats square and horizontal. [Social Media Today](https://www.socialmediatoday.com/news/human-speech-and-presence-help-drive-reels-engagement/815381/), [Yahoo Tech](https://tech.yahoo.com/social-media/articles/human-speech-presence-help-drive-193108789.html)
- [Meta] Reel length is an explicit input signal in the system card, alongside predictions of watch duration and completion. [Meta Transparency Center](https://transparency.meta.com/features/explaining-ranking/fb-reels/)
- [Meta via 3P] Since June 2025 all Facebook videos are Reels with no length limit. [PostEverywhere](https://posteverywhere.ai/blog/how-the-facebook-algorithm-works)

### Inferences
- The two brand studies conflict in direction with Emplifi's loop finding, and all three samples are brand content where longer often means explainer or story. None isolates comedy or small pages. Conflict noted, not resolved.
- Own data beats them for this page: the three best follow-earners were 24 s at 37 to 45% completion; 30 s Reels mostly sat at 8 to 27%. The one 16 s Reel (9% completion, 5.1 s average) failed on content, so it says nothing about length.
- Expected profile of an 8 s silent clip: high completion and replay ratio, low watch seconds per play, probably fewer follows per view (less time with the characters). It can add views cheaply; it is unlikely to replace the 24 s dialogue Reels for follows.
- The Emplifi speech finding is a risk for "kịch câm": the measured comparison is speech versus music-only, and silent comedy with clear action sounds is neither. Mitigation that respects the owner's rules: put the toddler's face and a clear sound event in the first second.
- Option worth testing within 50 Flow credits a day: two 8 s Omni clips (48 credits) joined into one 16 s two-beat gag, versus one 8 s loop. Both use only new footage, so the no-recycling rule holds. Compare at day 7 on plays, replay ratio, completion and follows.

### Gaps
- No public dataset on Reel length for comedy or for pages under 1,000 followers on Facebook.
- No Meta statement on whether completion is normalised by length on Facebook (Instagram's card compares watch against others' watch on same-length Reels).

## 5. Posting frequency, spacing and best hours (Vietnam, UTC+7)

### Takeaway
Tool vendors converge on 1 to 2 Facebook posts a day, but that advice rests on old, non-Reel data; the solid facts are Meta's same-day freshness preference and the page's own data that a Reel a day multiplies views about 18 times. No real hour-of-day data exists for Vietnamese Reels; the one Reels-specific study found timing effects too small to detect.

### Cited Findings
- [3P] Buffer's 2026 frequency guide recommends 1 to 2 posts a day on Facebook, citing a HubSpot study of 13,500 plus users (not Reels-specific, older). [Buffer](https://buffer.com/resources/social-media-frequency-guide/)
- [3P] Hootsuite's April 2026 benchmarks, as summarised by a third party: engagement per post peaks at 2 posts a week (2.08%). [Omnisocials](https://omnisocials.com/how-often-to-post-on-facebook)
- [3P] Buffer's 2026 data: weeks with no post slowed growth; steadiness matters more than volume. [Cutroom](https://cutroomai.com/guides/how-often-to-post-on-social-media)
- [Meta] Same-day Reels get 50% more surfacing since October 2025. [Meta Newsroom](https://about.fb.com/news/2025/10/finding-sharing-reels-facebook-just-got-easier-more-fun/)
- [3P] Shortimize (5,136 Facebook Reels, 2026): no weekday reliably wins; day-to-day gaps could not be told apart from chance. [Shortimize](https://www.shortimize.com/blog/best-time-to-post-reels-on-facebook)
- [3P] Buffer (14 million Facebook posts of all types, 2026, audience local time, engagement rate): Thursday 9 a.m. is the top slot and mornings 6 to 11 a.m. are strongest on most weekdays; Monday's best hours are 9 p.m., 10 p.m. and 7 p.m. [Buffer](https://buffer.com/resources/best-time-to-post-on-facebook/), [Upload-Post (Vietnamese summary)](https://www.upload-post.com/vi/best-time-to-post/facebook/)
- [3P] Sprout Social (March 2026, about 307,000 profiles, measures engagement volume): midday to evening windows, for example Tuesday and Wednesday noon to 8 p.m. The two studies differ because one measures rate and the other volume. [Upload-Post (Vietnamese summary)](https://www.upload-post.com/vi/best-time-to-post/facebook/)

### Inferences
- Own data on hours shows no pattern: the four biggest organic Reels went out at about 20:05, 07:34, 22:13 and 13:46 Vietnam time. Content decided the outcome, not the clock. Keep 20:00 for the scheduled dialogue Reels and stop spending effort on timing.
- One Reel a day is the floor (own data). Whether a second Reel a day adds or cannibalises is unknown; no Meta statement on a per-page cap or on Reels competing with each other was found. Given late take-offs (section 3), spacing two Reels by 8 hours or more (for example 11:30 and 20:00) is a cheap test: run it for 5 days and compare total daily plays against the one-a-day week (about 4,500 a day).
- Flow free generation is unreliable from 21:00 to 24:00 Vietnam time (brief), so generation should happen earlier in the day regardless of posting hour.

### Gaps
- No Vietnam-specific hour-of-day dataset for Facebook Reels found. All "golden hour" lists are global and for all post types.
- No evidence either way on 1 versus 2 to 3 Reels a day for small pages on Facebook.

## 6. Captions, hashtags, audio, covers and topic consistency in 2026

### Takeaway
Meta's documented guidance is modest and mostly about avoiding harm: short relevant captions, at most five relevant hashtags, no links, no engagement bait, no third-party watermarks. Nothing from Meta says hashtags, trending audio or covers lift a Reel; topic match and interest match are named ranking inputs, so consistency matters more than metadata.

### Cited Findings
- [Meta] April 2025 anti-spam post: keep captions and hashtags relevant to the content; content with no more than five hashtags performs best; irrelevant hashtags can hurt reach over time. (old by two months, still referenced in 2026) [Meta for Creators](https://creators.facebook.com/blog/cracking-down-on-spammy-content)
- [Meta via 3P] Meta's creator guidance on captions: avoid links, keep capital letters to a minimum, use no more than five relevant hashtags. [Creators Suite](https://creatorssuite.ai/blog/facebook-reels-not-getting-views)
- [Meta via 3P] Meta also advises against "watch till the end" style bait. [Social Fame](https://social-fame.com/facebook-reels)
- [Meta via 3P] Facebook's Recommendations Guidelines exclude engagement bait and content promoting a contest or giveaway from recommendations. [Facebook Help Center copy filed as a court exhibit](https://www.motleyrice.com/sites/default/files/social-media-documents/new-mexico-trial-exhibits/bench-trial/DX2325.pdf)
- [Meta] The October 2025 update added AI-powered search suggestions on Reels that lead viewers to more clips on the same subject. [Meta Newsroom](https://about.fb.com/news/2025/10/finding-sharing-reels-facebook-just-got-easier-more-fun/)
- [3P] Metricool's advice after that update: put clear searchable keywords in captions, hashtags and on-screen text (vendor advice, not a Meta statement). [Metricool](https://metricool.com/facebook-algorithm-change/)
- [Meta] Topic match with what the viewer tends to interact with, and similarity to other Reels, are input signals; "tap a Reel in Feed to view it full screen" is a prediction. [Meta Transparency Center](https://transparency.meta.com/features/explaining-ranking/fb-reels/)
- [3P] Audio: speech in the first three seconds beats music-only openings on 10-second retention by almost 25% (Emplifi, 10,110 brand Reels). [Social Media Today](https://www.socialmediatoday.com/news/human-speech-and-presence-help-drive-reels-engagement/815381/)
- [Meta] (old, 2021) Meta's video best practices: replying to comments can prompt more comments, and more comments can lead to more distribution. [Meta for Creators](https://creators.facebook.com/blog/10-video-best-practices)

### Inferences
- Caption recipe supported by the evidence: one short Vietnamese line that names the situation (searchable words such as "em bé", "ba mẹ", "hài gia đình"), 2 to 4 relevant hashtags, no link, no "comment X" or "tag someone" request, no all-caps. Cost: one minute.
- A caption that asks a genuine question about the joke is fine; a caption that demands engagement is the documented risk.
- Because "tap in Feed" is a prediction, the first frame and the cover matter for Feed distribution: start on the toddler's face mid-action, not on an empty room or title card. The owner's rule of no on-screen text fits Meta's guidance well.
- Episode-style captions ("Tập 4", "Tập cuối") make a Reel depend on earlier ones and may have contributed to the series decay from 19k to under 2k; a stranger in the Reels feed cannot use that context.
- Topic consistency: stay inside "Út and family" so both the topic-match signal and UTIS interest match keep pointing at the same audience; vary the gag, not the genre.

### Gaps
- No Meta statement found on trending or licensed audio affecting Facebook Reels reach, or on original audio being favoured.
- No Meta statement that a custom cover changes ranking. Only the A/B tool (section 8) implies thumbnails change plays.
- No evidence on whether silent-comedy sound design (no speech, no music) performs differently on Facebook.

## 7. Originality rules, unoriginal-content demotion, watermarks, AI labels, TikTok-first

### Takeaway
The originality crackdown (July 2025, tightened March 2026) targets reposting other people's content, which this page does not do, so it is low risk. The real exposure is new: from 2026-12-02 realistic AI content without an AI label is not recommended, repeat cases can make the whole Page non-recommendable, and Pages built on AI-generated people are expected to carry an "AI-generated Page" label. Meta says the label itself costs no reach.

### Cited Findings
- [Meta] July 2025: accounts that repeatedly reuse others' videos, photos or text without permission or meaningful enhancement lose monetization for a period and get reduced distribution on everything they share; duplicate videos detected on Facebook have the copies demoted; stitching clips or adding your own watermark is not meaningful enhancement. [Meta for Creators](https://creators.facebook.com/blog/combating-unoriginal-content)
- [Meta] March 2026: content that duplicates or only lightly edits another creator's post is unoriginal and deprioritized; accounts posting primarily unoriginal content may be made non-recommendable and demonetized; transformed content stays eligible for Reels and Feed recommendation. [Meta Newsroom](https://about.fb.com/news/2026/03/rewarding-original-creators-on-facebook/)
- [Meta via 3P] Meta's definition of original: content the Page or profile owner filmed or produced, or has the right to publish first; the March 2026 update also says views and time on original Reels roughly doubled in H2 2025 versus H2 2024. [MediaPost](https://www.mediapost.com/publications/article/413530/), [Post2All](https://www.post2all.com/blog/facebook-algorithm)
- [Meta via 3P] Meta states that the same content may be shared across any of your own Pages or profiles. [Sam and Sain](https://samandsain.com/media/guides/post-everywhere)
- [Meta via 3P] Meta's creator tip on watermarks: avoid visible third-party watermarks and content visibly recycled from other apps or sources. [FYProof](https://fyproof.com/guides/tiktok-watermark-instagram-reels), [PostBoost](https://postboost.co/learn/facebook-reels-not-getting-views)
- [3P] July 2025 reporting: Meta also tested links on duplicates that point viewers to the original. [TechCrunch](https://techcrunch.com/2025/07/14/following-youtube-meta-announces-crackdown-on-unoriginal-facebook-content)
- [Meta via 3P] 2026-12-02: Meta began making unlabeled realistic AI content, and in some cases the profiles posting it, ineligible for recommendations on Instagram and Facebook; photorealistic images joined video and realistic audio in the disclosure requirement. [AITuber, quoting the newsroom note](https://aituber.app/blog/instagram-ai-label-rules/), [Particle](https://particle.news/story/instagram-and-facebook-bar-unlabeled-realistic-ai-images-from-recommendations)
- [Meta via 3P] Under that rule the creator gets an in-app notice when unlabeled AI is detected, and eligibility returns after adding the label or winning a review; repeated cases can remove a whole Facebook Page and all its content from recommendations. [Relevant Audience](https://www.relevantaudience.com/meta/facebook-instagram-unlabelled-ai-content-recommendations/), [Particle](https://particle.news/story/instagram-and-facebook-bar-unlabeled-realistic-ai-images-from-recommendations)
- [Meta via 3P] Facebook replaced the "AI creator" label with "AI-generated Page" for Pages that feature AI-generated people, and limits the reach of Pages that regularly feature an AI-generated person without it. [Relevant Audience](https://www.relevantaudience.com/meta/facebook-instagram-unlabelled-ai-content-recommendations/), [Pivot News](https://pivotnews.ai/five/meta-to-pull-unlabeled-realistic-ai-content-from-instagram)
- [Meta via 3P] Meta's stated position: a label alone does not reduce distribution; the test for needing one is whether a reasonable person could mistake the content for a real photo, video or recording; clearly stylised content such as cartoons needs no disclosure. [Influencer Marketing News](https://www.influencermarketingnews.co.uk/meta-ai-label-creator-reach/), [Pivot News](https://pivotnews.ai/five/meta-to-pull-unlabeled-realistic-ai-content-from-instagram)
- [3P] Meta can apply the AI label automatically when an uploaded file still carries Content Credentials (C2PA) metadata. [Versely](https://www.versely.studio/blog/meta-ai-labels-and-reels-bonuses)
- [3P, Meta executive quoted] AI-generated video is ranked like any other video (Chawla, October 2025). [CNET via AOL](https://www.aol.com/articles/facebooks-algorithm-aims-show-reels-160000800.html)

### Inferences
- This page is squarely inside the December 2026 rule: photorealistic AI people whom "most viewers take for real". It launched four days after the rule started. If its Reels and the Page are not labeled, loss of recommendations is the documented consequence, and it would look exactly like the last two Reels (282 and 245 plays on about 497 followers, i.e. roughly follower-only reach). This is a hypothesis, not a diagnosis; the same numbers fit weak content. It is checkable in minutes and should be checked first.
- Checks, in order: (1) Professional Dashboard, Page Quality or recommendation status; (2) notifications about AI labels or limited reach; (3) whether each posted Reel shows an AI label; (4) whether the Page has the "AI-generated Page" label available in settings. Applying the Page label changes how the Page is presented, so it needs the owner's approval under the brief. Reels are posted through an API connector, which may not set the AI disclosure; it may have to be added in the Facebook app afterwards.
- Labeling is the reach-safe choice by Meta's own statement, and the honest one. Do not crop or hide the Flow sparkle to pass the clips off as real footage: an unlabeled realistic AI Reel is the one case Meta says it will stop recommending.
- The Google sparkle watermark: Meta's watermark tip is about third-party marks that show content was recycled from other apps. No source says an AI-generator mark triggers demotion. The mark is small and discloses AI use, consistent with the label. Treat "sparkle reduces reach" as unproven; if wanted, test one clip where the frame composition simply keeps the corner unobtrusive.
- Originality proper: the page produces its own videos, so the unoriginal-content rules should not bite. The owner's no-recycling rule matches Meta's dislike of duplicates. Re-uploading an old Reel as new would risk the duplicate demotion.
- TikTok first: Meta's duplicate detection is described for copies on Facebook, and Meta allows the same content across your own accounts. No source says upload order across platforms matters. The risk is only uploading a file exported from TikTok with its watermark; always upload the clean original.

### Gaps
- I could not open Meta's own 2026-12-02 post; all details come from trade coverage that agrees with itself.
- Not found: how to set the AI label when publishing a Reel through the Graph API or a connector, and whether Meta auto-detects Google Flow or Veo output.
- Not found: any statement or test on AI-generator watermarks (Veo sparkle, Sora mark) and Facebook distribution.
- Not researched tonight: whether Meta's protections for accounts that mainly feature young children affect recommendation of a Page whose main character is an AI-generated toddler. Worth one targeted check.

## 8. Free native tools: A/B tests, trial Reels, Series, pins, Professional Dashboard

### Takeaway
Two free tools can raise views without new footage: the Reels A/B test for captions and thumbnails, and (if the Page has it) Trial Reels. Both live in the mobile composer, so they need the owner's phone for a minute rather than the API posting flow. Series is still a limited test. The Professional Dashboard's recommendation status is the diagnostic to check first.

### Cited Findings
- [Meta] (old, November 2023) Reels A/B testing: on mobile, test up to four captions or thumbnails; results show in Professional Dashboard and the winning variant is displayed automatically unless changed. [Meta for Creators](https://creators.facebook.com/blog/helping-creators-test-content-and-earn-rewards)
- [3P] (old) The test starts after 30 minutes and the winner is chosen by most plays. [MediaPost](https://www.mediapost.com/publications/article/390765/meta-announces-tools-to-help-facebook-creators-tes.html)
- [Meta] An A/B Testing API for Reels and videos published on a Facebook Page is documented, updated 2026-06-30, so the feature is alive in 2026. [Meta for Developers](https://developers.facebook.com/documentation/video-api/ab-testing)
- [3P] (old, 2024) Meta also tested an automatic "Auto A/B" option in the Page Reels composer that varies captions and covers. [Social Media Today](https://www.socialmediatoday.com/news/metas-testing-automated-creative-variations-for-reels/719574/)
- [3P, single blogger with screenshots] Facebook has Trial Reels ("share to non-followers first") for some accounts as of August to October 2026; rollout is uneven; it needs professional mode or a business Page and sits as a Trial row in Reel Settings in the mobile composer; a cross-posted Instagram trial is not a Facebook trial. [Leslie M. Lyon](https://lesliemlyon.com/trial-reels-on-facebook/), [Leslie M. Lyon](https://lesliemlyon.com/facebook-trial-reels/)
- [3P] Series: Meta confirmed in June 2026 a test with select creators on Instagram and Facebook that groups new and old Reels as episodes with a hub on the profile and a way to open the whole series from any episode; no wider rollout date. [TechCrunch](https://techcrunch.com/2026/06/02/meta-tests-series-for-episodic-reels-on-instagram-and-facebook/), [eMarketer](https://www.emarketer.com/content/meta-series-feature-could-turn-reels-appointment-viewing)
- [3P] (old, 2023) Professional Dashboard Reels insights include reach split by followers and non-followers, a distribution score comparing a Reel with your other Reels, and 90 days of history. [Siasat](https://www.siasat.com/meta-lets-creators-test-different-versions-of-reels-on-facebook-2795247/), [MediaPost](https://www.mediapost.com/publications/article/390765/meta-announces-tools-to-help-facebook-creators-tes.html)
- [Meta via 3P] Recommendation status for a Page is under the Page Quality tab (announced May 2023), with warnings when content is at risk of not being recommended. [PostBoost](https://postboost.co/learn/facebook-reels-not-getting-views)
- [3P] Status labels seen in 2026: Recommendable, Recommendable but at risk, Recommendations suspended, Not recommendable. [Izoate](https://www.izoate.com/blog/how-to-fix-recommendable-but-at-risk-on-facebook-and-get-recommendations-back-2026/)

### Inferences
- A/B test is the best free lever for the five scheduled dialogue Reels: same video, two to four caption or thumbnail variants, winner picked by plays. It costs the owner about two minutes per Reel on the phone, or nothing if the connector can call the A/B Testing API (unknown). Success measure: the test report in Professional Dashboard.
- Trial Reels would suit the 8 s experiments (followers never see the flops), but with 497 followers the protection is worth little, and the feature may not exist on this Page. Check once whether the Trial row appears; do not plan around it.
- Followers versus non-followers split in the dashboard is the quickest read on whether a Reel is being recommended at all, and therefore on the section 7 hypothesis.
- Series is not worth chasing: limited test, and the owner has ended the only series.

### Gaps
- Pinned or featured Reels on a Page: my search returned nothing usable for 2026. Not confirmed either way.
- "Link a Reel" on Facebook (as opposed to Instagram): reports say Meta launched linked Reels in 2025 but I could not confirm Facebook availability.
- Whether the Windsor.ai connector exposes A/B tests, covers or the AI label: not researched (tooling question).

## 9. Meta's Recommendations Guidelines: what makes a Page or Reel non-recommendable

### Takeaway
Recommendation eligibility is stricter than the Community Standards and applies at both content and Page level; a non-recommendable Page reaches followers only, which for a 500-follower page means near zero. The relevant tripwires here are undisclosed realistic AI, engagement bait or giveaways, unoriginal reposts, and artificial follower-building.

### Cited Findings
- [Meta via 3P] The guidelines hold recommended content to a higher standard than the Community Standards because it reaches people who did not choose to follow the source, so allowed content is not always recommendable. [Facebook Help Center copy filed as a court exhibit](https://www.motleyrice.com/sites/default/files/social-media-documents/new-mexico-trial-exhibits/bench-trial/DX2325.pdf)
- [Meta via 3P] Content Meta avoids recommending includes engagement bait, contest or giveaway promotion, links to low-quality or deceptive pages, and unoriginal content repurposed without material added value. [Facebook Help Center copy filed as a court exhibit](https://www.motleyrice.com/sites/default/files/social-media-documents/new-mexico-trial-exhibits/bench-trial/DX2325.pdf)
- [Meta via 3P] Accounts and Pages are generally not recommended if they recently broke Community Standards, repeatedly or recently shared non-recommendable content, or repeatedly used misleading ways to build a following such as buying likes. [PostBoost](https://postboost.co/learn/facebook-reels-not-getting-views)
- [Meta via 3P] The guidelines now also list undisclosed photorealistic AI content. [BulkFollows tools blog](https://tools.bulkfollows.com/blog/instagram-recommendation-eligibility-account-status)
- [Meta via 3P, Instagram wording] If an account is not eligible, none of its content is recommended, whatever the individual posts contain; followers still see it. [Abondy](https://abondy.app/guides/instagram-cant-be-recommended)
- [3P] (old, 2020) Original five categories: content that impedes a safe community, sensitive or low-quality health and finance content, content users broadly dislike (clickbait, engagement bait, contests), low-quality publishing (unoriginal content), and false or misleading content. [TechCrunch](https://techcrunch.com/?p=2037990)
- [Meta] In H1 2025 Meta acted on about 500,000 accounts for spammy behaviour or fake engagement, with measures including demoted comments and reduced distribution. [Meta for Creators](https://creators.facebook.com/blog/combating-unoriginal-content)

### Inferences
- The owner's hard rules (no bought followers, no fake engagement, no recycling) already match the Page-level tripwires. Keep "like and share to win" mechanics off the page entirely: giveaways are named as non-recommendable.
- The only tripwire the page may actually be touching is AI disclosure (section 7).
- Manual tactics in use (inviting reactors to follow, sharing to groups, commenting on other pages) are not named in the guidelines I saw. Repeating the same share or comment in many places resembles what Meta's spam work targets, and the brief says these tactics yield little, so the cheap decision is to keep only "Invite to follow".

### Gaps
- I could not open the current Facebook Help Center page; the list above comes from a court-exhibit copy and third-party restatements, and may miss 2026 edits.
- No documentation found on how long a Page stays non-recommendable after a fix.

## Cross-cutting summary for the report writer (inference, ranked by expected effect on the KPI)

1. Verify recommendation status and AI labels today (section 7 and 8). If the Page is unlabeled, nothing else in this note matters until that is fixed. Owner time: 5 minutes. Signal within 48 h: non-follower share of views on the next Reel.
2. Post at least one Reel every day; same-day Reels are favoured and own data shows an 18-fold difference (sections 2 and 5).
3. Optimise for the named predictions: no skip in second one, completion, replays, private shares. Use the 24 s "Út versus Ba or Mẹ" format as the control and loop-built 8 s clips as the experiment (sections 1, 2, 4).
4. Use the A/B test on the five scheduled dialogue Reels (section 8).
5. Keep captions short, relevant, with at most five hashtags, no bait, no links (section 6).
6. Judge each Reel at day 7 and never delete early; late take-offs are documented in own data (section 3).

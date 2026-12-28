# 08. Kiểm chứng (fact-check of round 1 claims)

Written 2026-12-28 by the fact-checker. Status: COMPLETE (30 web searches, the agreed budget).

**Method and its limit.** WebSearch only, no page was opened. Every verdict below is judged from search result text (titles, extracts, page ages). That is weaker than reading the full page: an extract can omit a qualifier. Where a primary page (Meta, Google, the decree text) showed its own wording in the result, I say "primary source seen in search extract". Dates written as "about" are derived from the page age shown by the search engine. Many of these facts are from November and December 2026 and change quickly.

Verdict scale used: **Primary** (confirmed by a primary source seen in search extract) / **2+ secondary** (confirmed by two or more independent secondary sources) / **Single-source** / **Contradicted** / **Could not verify**.

## Summary table

| # | Claim | Verdict | What the strategy may assume |
|---|---|---|---|
| 1 | Meta rule of 2026-12-02: realistic AI without AI label is not recommended to non-followers; repeat cases hit the whole Page | **Primary + 2+ secondary.** One correction: the penalty applies when Meta's systems detect the missing label, not automatically | Real rule, live since 2026-12-02. Not yet biting this Page (see 00b). Labelling restores eligibility in Meta's own words |
| 2 | "AI-generated Page" label exists; Meta says adding it does not reduce reach | **Primary + 2+ secondary** for existence and for Meta's statement. The "no reach change" part is Meta's claim only | This Page fits the definition. Without the Page label it can be made ineligible for recommendations |
| 3 | Graph API `video_reels` has `is_ai_generated`; disclosure can be added to an existing post | **Primary** for both the create flag and the v27.0 edit flag. **Could not verify** that the edit flag works on an already published Reel | The flag exists. Do not assume the 23 old Reels can be labelled through the API until tested on one |
| 4 | AI label by itself does not reduce distribution; independent measurement | Meta's statement: **2+ secondary**. Independent measurement: **exists** (one study, Instagram only). Round 1 said none exists: **Contradicted** | No evidence of an algorithmic penalty for the label. Viewer reaction to the label is a separate, untested risk |
| 5 | Reel view counted at play start; each replay counts; no documented loop penalty | **2+ secondary** plus the Page's own Insights. "No penalty" is absence of evidence | Loops add to the view count. Fix which Insights field is "the KPI view" before the trial starts |
| 6 | Emplifi: 10,110 Reels; loops on clips of 7 s or less: +18.7% replays, +23.6% reach; early speech lifts retention | **Primary (Emplifi page) + 2+ secondary.** Numbers correct. Brand Pages, correlational | A hint, not a forecast. Worth one cheap test |
| 7 | Shortimize: Reels under 15 s get about 26% fewer views | **Single-source** (vendor's own page). Numbers and method as round 1 reported: views per Reel, within-account | Weak evidence. Do not use it to rule out 8 s clips |
| 8 | Google Flow free tier details (8 sub-claims) | 6 of 8: **2+ secondary** citing Google help pages, 720p prices also verified by hand. First+last frame on free: **reported, model unclear**. Watermark: correct, the exempt plan is "Ultra 20x" | Plan on 50 credits a day and the 21:00-24:00 VN risk window. Hand-check the 360p price and the end-frame option once |
| 9 | Dreamina/Seedance blocks uploads with realistic human faces | **Primary (Dreamina official post, BytePlus doc quoted) + 2+ secondary** | Not usable for Út, Anh Hai, Ba, Mẹ. Realistic AI faces are blocked too |
| 10 | Google Vids gives free Omni/Veo video to ordinary accounts; how much; Vietnam | Free allowance exists: **2+ secondary**. Amount: **conflicting** (3 clips of 15 s, or 60 s a month, or 10 a month on the Vietnamese help page; a "25 until 2027-01-31" promo is **Single-source**). Works in Vietnam: **Could not verify** | Treat as a bonus of a few clips a month until the owner reads the counter in the Vids UI |
| 11 | Invite to follow: reactors can be invited; cap about 1,000 a day; bulk "Send invites"; "automatic invitations" beta | Reactor invites and bulk "Send invites": **2+ secondary**, no Meta page seen. Cap 1,000: **secondary, one likely origin**. Automatic invitations: exist, but reported from August 2026 as a **paid Meta One perk** | Keep manual and bulk invites. Do NOT plan on automatic invitations: it appears to cost money |
| 12 | Engagement-bait definition; "watch until the end" added March 2026 | Definition: **Primary** (Meta Transparency Center). "Watch until the end": **2+ secondary**, but it is a conditional line in Meta's monetization tips of 2026-03-30, not shown to be a change to the formal definition | Never ask for likes, comments, shares, tags, votes. Avoid "xem đến cuối" wording unless the payoff is real |
| 13 | Vietnam AI Law in force 2026-03-01; Decree 142/2026 Art. 18 duties | **Primary (decree text seen in extract) + 2+ secondary.** Decree effective 2026-05-01. Treatment of fictional but realistic characters: no official guidance found | Clear notice is very likely required for this Page; the mandatory label clause is arguable. Label anyway |
| 14 | Tết Đinh Mùi = 2027-02-06; 23 tháng Chạp = 2027-01-30 | **2+ secondary** and arithmetic check. One outlier page says 31/01 for 23 tháng Chạp; it is wrong | Use Sat 2027-01-30 and Sat 2027-02-06 |
| 15 | Content Monetization: Reels under 10 s not paid; views under 5 s not qualified; mass-produced rule December 2026 | Thresholds: **2+ secondary** citing Meta's blog of 2026-03-30 and Business Help. Mass-produced rule: text quoted by 2+ secondary; the date 2026-12-17 rests on one tracker | Both thresholds are real ("10 s" is Reel length, "5 s" is watch time). Irrelevant to the 20-day KPI |
| 16 | Since October 2025: 50% more same-day Reels; friend bubbles | **2+ secondary** quoting Meta's announcement of 2025-10-07 | True as an aggregate statement. It is not "+50% reach for a Reel on its first day" |

---

## 1. Meta's 2026-12-02 rule on unlabelled realistic AI content

**Verdict: Confirmed. Primary source seen in search extract (Meta Transparency Center page, Meta's own announcement text reproduced by a news site) plus several independent secondary sources (Engadget, Social Media Today). One correction to round 1's wording.**

### Cited findings
- Date: Meta announced and began rolling out the change on Wednesday 2026-12-02; Meta's own text says the rollout starts that day. [Inquirer, reproducing Facebook's announcement, about 2026-12-03](https://technology.inquirer.net/150831/facebook-to-limit-reach-on-undisclosed-ai-content); [Engadget, 2026-12-02](https://www.engadget.com/2333080/meta-will-start-penalizing-accounts-that-dont-label-realistic-ai-content/). One trade page gives the hour as 8:00 AM Pacific time (single source). [Kompozy](https://kompozy.io/news/facebook-unlabeled-ai-content-reach-limit)
- Which content: realistic AI-made or AI-edited images, video and audio. Meta's test is whether a person could reasonably take it for a real photo, video or audio recording. Before this date creators were asked to label but nothing happened if they did not. [Engadget](https://www.engadget.com/2333080/meta-will-start-penalizing-accounts-that-dont-label-realistic-ai-content/); [Yahoo Tech, 2026-12-02](https://tech.yahoo.com/ai/meta-ai/articles/facebook-instagram-penalize-accounts-dont-195032891.html)
- Meta's own examples of content that needs disclosure include a realistic-looking video of an AI-generated person talking; a cartoon or comic strip made with AI is listed as not needing it. [Meta Transparency Center, "Transparency for AI-Generated Media", updated about 2026-12-02](https://transparency.meta.com/enforcement/taking-action/transparency-for-ai-generated-media/)
- Which surfaces: an affected post drops out of Explore, Reels suggestions and Feed recommendations. It is not removed and followers still see it. [Meta Transparency Center](https://transparency.meta.com/enforcement/taking-action/transparency-for-ai-generated-media/); [Kompozy](https://kompozy.io/news/facebook-unlabeled-ai-content-reach-limit)
- **Trigger (correction to round 1):** the Transparency Center wording is conditional: the post loses eligibility if the creator did not disclose AND Meta's systems detect it. Meta also says creators get a notification when this happens. [Meta Transparency Center](https://transparency.meta.com/enforcement/taking-action/transparency-for-ai-generated-media/); [Social Media Today, about 2026-12-03](https://www.socialmediatoday.com/news/facebook-expands-ai-disclosures/876232/)
- The in-app notice reads: "can't be recommended to non-followers because it needs an AI label". [Engadget](https://www.engadget.com/2333080/meta-will-start-penalizing-accounts-that-dont-label-realistic-ai-content/)
- Creator-applied versus automatic: the rule is about the creator switching on "Add AI label" when posting. Separately Meta applies a label itself when the file carries industry metadata signals, and one secondary source reading the page updated on 2026-12-02 says content that already carries such a metadata-based label does not need self-disclosure. [Engadget](https://www.engadget.com/2333080/meta-will-start-penalizing-accounts-that-dont-label-realistic-ai-content/); [+Melo agency, about 2026-12-09](https://masmeloagency.com/en/blog/etiqueta-contenido-ia-instagram-facebook-que-revisar)
- Repeat cases: after repeated failures, content across the whole profile or Page can lose recommendation eligibility, and one source says that includes posts that were labelled. No threshold number is published. [Social Media Today](https://www.socialmediatoday.com/news/facebook-expands-ai-disclosures/876232/); [GenHQ, about 2026-10-20, updated](https://join.genhq.io/post/do-you-have-to-label-ai-video-youtube-tiktok-meta)
- Does labelling restore eligibility: yes in Meta's words. Creators regain eligibility by self-disclosing or by requesting a review if Meta was wrong. [Natural News quoting the Instagram Creators blog, 2026-12-20](https://www.naturalnews.com/2026-12-20-meta-label-realistic-ai-content-limit-unlabeled.html); [aituber.app quoting Meta, about 2026-12-03](https://aituber.app/blog/instagram-ai-label-rules/); [heymark.ai](https://heymark.ai/en/guides/meta-ai-label-photorealistic-images/)
- Where to look: Instagram has "Profile status" with a "Needs an AI label" list; on Facebook the screen is called "Recommendation status". [aituber.app](https://aituber.app/blog/instagram-ai-label-rules/); [zeralytics](https://zeralytics.in/blog/social-media/instagram-ai-label)
- Timing after a fix: one guide (Instagram) says the status can take up to 24 hours to update after the label is added. Single source. [pcmonks, about 2026-12-21](https://www.pcmonks.net/social-media/instagram-post-needs-ai-label-fix/)
- Minor disagreement between secondaries: one says Facebook's documented rule for still images was not extended the way Instagram's was. Irrelevant for a video Page. [Kompozy how-to](https://kompozy.io/how-to/label-ai-content-instagram-facebook)

### What the strategy should assume
- The rule is real, in force, and this Page's content (photorealistic AI people that viewers take for real) is exactly the example Meta gives.
- The Page is not currently restricted: 00b shows 79 to 99% of each Reel's views still come from non-followers. That is consistent with the rule's trigger: nothing has been detected or flagged yet.
- A restriction can arrive at any time and would cut reach to roughly the follower base (20 to 235 views a Reel per 00b). That would end the trial KPI. This is the single largest avoidable risk.
- Labelling the Reel, and the Page (claim 2), removes the risk according to Meta.

### What it should not assume
- That any past weak Reel was weak because of this rule. No evidence.
- That Meta will fail to detect. Detection quality is unknown and Meta admits it errs in both directions.
- That lost distribution is given back after a late label. No source says so.

### Gaps
- No published number of misses before Page-level action, and no recovery time.
- The exact Facebook tap sequence for adding the label to a Reel that is already published was not found. Sources describe the toggle at creation and the status screen. See claim 3.

---

## 2. "AI-generated Page" label

**Verdict: Confirmed that the label exists and that Meta says proactive labelling does not change reach (primary text reproduced by Inquirer, plus Social Media Today and others). The "no reach change" statement is Meta's claim; nobody has measured it for Pages.**

### Cited findings
- Facebook replaced the "AI creator" label with "AI-generated Page", for Pages that regularly post content featuring an AI-generated person. It exists for Pages only, not profiles (including professional-mode profiles). [Social Media Today, about 2026-12-03](https://www.socialmediatoday.com/news/facebook-expands-ai-disclosures/876232/); [A Digital Boom, about 2026-12-06](https://adigitalboom.com/news/facebook-instagram-unlabelled-ai-content-reach/)
- Meta's announcement says it limits the reach of Pages that regularly post such content without the label. [Inquirer, reproducing Meta's text](https://technology.inquirer.net/150831/facebook-to-limit-reach-on-undisclosed-ai-content)
- Stronger wording on the policy page: an unlabelled account that features an AI-generated person is ineligible for recommendations until the label is added or an appeal succeeds. [Meta Transparency Center](https://transparency.meta.com/enforcement/taking-action/transparency-for-ai-generated-media/); [quqi.io quoting it, about 2026-12-25](https://www.quqi.io/blog/instagram-ai-label)
- Meta says Pages that add the label themselves see no change in reach. [Relevant Audience, about 2026-12-04](https://www.relevantaudience.com/meta/facebook-instagram-unlabelled-ai-content-recommendations/); [On4t, about 2026-12-06](https://on4t.com/blog/facebook-and-instagrams-new-ai-label-rule-what-creators-must-do-now)
- Meta's stated reason: in tests people disliked discovering later that a Page's apparent real person was AI-generated. [Relevant Audience](https://www.relevantaudience.com/meta/facebook-instagram-unlabelled-ai-content-recommendations/)
- How to add it: in the Facebook phone app, open the Page, Edit Page, Edit next to "AI-generated Page", Save. Secondary sources reading Meta's Help Center. [soloop, about 2026-12-05](https://www.soloop.io/blog/meta-ai-image-label-rules); [heymark.ai](https://heymark.ai/en/guides/meta-ai-label-photorealistic-images/)
- "Regularly" is not defined by Meta. [AIFilm, about 2026-12-16](https://aifilm.shorttalesforyou.com/facebook-monetization-ai-videos/)

### Should assume
- The Page label applies to this Page (a recurring photorealistic cast in every Reel). Of the two labels, the Page label carries the harder consequence in Meta's policy text.
- Adding it needs the owner's approval (brief, constraint 11). It is the one approval worth asking for before 29/12.

### Should not assume
- That reach is truly unchanged after adding it. That is Meta's statement. Measure follower versus non-follower views before and after.

### Gaps
- Vietnamese interface wording of the setting not confirmed.
- No data on how viewers react to the Page label on a family comedy Page.

---

## 3. Graph API AI disclosure parameter, and adding disclosure to an existing post

**Verdict: Confirmed by primary sources seen in search extract (Meta's reference page and Meta's developer blog). Could not verify one practical point: whether the edit works on an already published Reel.**

### Cited findings
- The Graph API reference for Page Video Reels lists a boolean `is_ai_generated`, described as the developer's self-claim that the video was made with AI. [Meta for Developers, reference page (v26.0 shown)](https://developers.facebook.com/docs/graph-api/reference/page/video_reels/)
- Developers send `is_ai_generated=true` on the finish step of the `video_reels` upload, for immediate and scheduled Reels. [openpost PR 635](https://github.com/getopenpost/openpost/pull/635); [taiznews-ai PR 9](https://github.com/eyjbaq/taiznews-ai/pull/9); [astrolove-ops PR 169, citing Meta's Reels publishing guide](https://github.com/caliserdar-maker/astrolove-ops/pull/169)
- Existing posts: from Graph API v27.0 (released 2026-11-04) the post edit endpoints `POST /{post-id}` and `POST /{page-post-id}` accept an optional boolean `is_ai_generated`: true adds the disclosure, false clears it, omitted keeps the current value. [Meta developer blog, 2026-11-04](https://developers.facebook.com/blog/post/2026/11/04/introducing-graph-api-v27-and-marketing-api-v27/); [ppc.land, about 2026-11-05](https://ppc.land/metas-api-v27-may-add-catalog-products-to-new-ads-by-default/)
- It does not exist on API versions before v27.0. [postqueen-app PR 430](https://github.com/GkhanKINAY/postqueen-app/pull/430)
- Caution: one tool that implemented the edit path offers it for text, link and photo posts and disables it for video posts. The extract does not say whether that is Meta's limit or the tool's choice. [postqueen-app PR 430](https://github.com/GkhanKINAY/postqueen-app/pull/430)
- In the Facebook interface the "Add AI label" switch is documented at creation time (post composer; Reel publishing screen; Story settings). A pre-December guide says Facebook's help describes it only at creation, not afterwards. [A Digital Boom](https://adigitalboom.com/news/facebook-instagram-unlabelled-ai-content-reach/); [scrubphoto, about 2026-10-12](https://scrubphoto.com/guides/remove-ai-info-from-facebook-post/)

### Should assume
- A tool that calls Meta's API directly can label a new Reel at publish time. Windsor's `create_reel` does not expose the field (00b), so today the label must be set another way.
- Options, in order of certainty: (a) owner publishes Reels natively with the toggle on; (b) ask Windsor.ai support to pass `is_ai_generated`; (c) label after publishing in the app, if the app offers it for a live Reel.

### Should not assume
- That the 23 published Reels can be labelled in bulk, by API or by hand. **Could not verify.** Test on one old Reel first.
- That a label added later ranks the same as one set at upload. No source.

### Gaps
- Whether the v27.0 edit flag accepts Reel or video post IDs.
- Whether the Facebook app shows an "AI label" control when editing a live Reel that Meta has not flagged.

---

## 4. Does an AI label by itself reduce distribution?

**Verdict: Meta's statement is confirmed by several secondary sources. Round 1's line "no independent study has measured the label's reach effect" is contradicted: one independent study exists. It covers Instagram, not Facebook.**

### Cited findings
- Meta says a properly applied AI label is informational and content is not penalised for carrying it. [social-lady, 2026-12-03](https://social-lady.com/instagram-ai-label-recommendations/); [Kompozy](https://kompozy.io/news/facebook-unlabeled-ai-content-reach-limit); [BigGo Finance, about 2026-12-02](https://finance.biggo.com/news/cb61a7d8-2448-4c8c-a1da-58361e5e7aa0)
- Independent measurement: Fanpage Karma analysed 1,122,309 Instagram posts published 2026-10-19 to 2026-11-15. Under 1% carried an AI label. Within the same accounts it found no statistically significant evidence that labelled posts got less reach. The biggest gap in its data was for labelled Reels; the extract does not give its size or direction. [Fanpage Karma, about 2026-12-03](https://www.fanpagekarma.com/insights/ai-generated-instagram-posts-study/)
- Viewer-side evidence points the other way: a 2026 paper in Electronic Markets (two online experiments, n = 325 and n = 371) is summarised as finding that an AI label lowers engagement, most on emotional content. Reported second-hand. [frameos.studio, about 2026-08-16](https://frameos.studio/blog/ai-vs-human-content-performance)
- Academic survey work is mixed: stand-alone AI-origin labels reduced belief in misleading posts but had little effect on engagement intentions. [arXiv 2611.39021](https://arxiv.org/pdf/2611.39021)

### Should assume
- No evidence that Meta's ranking punishes the label. One large observational study supports Meta's statement for Instagram.
- People may react differently once they see "AI content" on a toddler clip. That is a human effect, not an algorithm effect, and it is the real unknown for this Page.

### Should not assume
- That the Instagram result transfers to Facebook Reels, to Vietnam, or to a Page whose appeal partly rests on viewers believing the family is real.
- That the study covers the post-2026-12-02 regime. Its window ends before enforcement began.

### Gaps
- No Facebook-specific measurement. The Page must run its own before/after comparison (completion, reactions per view, follow rate, share of non-follower views).

---

## 5. How a Facebook Reel view is counted

**Verdict: Confirmed by two or more secondary sources that cite Meta's November 2024 "Views" change, and by this Page's own Insights. "No documented penalty for loops" is absence of evidence, not proof.**

### Cited findings
- Since Meta made Views the main metric (announced 2024-11-14), a Reel view is counted when the video starts to play, with no minimum watch time, and the separate replays metric was removed. [Scouty, about 2026-12-23](https://tryscouty.com/blogs/what-counts-as-a-view-creator-pay); [30 Second Productions, about 2026-09-30](https://www.30secondproductions.com/news/explainer-videos/what-counts-as-a-view-youtube-facebook-instagram-tiktok); [Publora, about 2026-09-27](https://publora.com/glossary/views)
- Replays: several sources state that replays add views on Facebook. One careful source notes that Facebook's own Reels help only says a view is the number of times the reel was played, and marks replay counting on Facebook as not explicitly stated. [Maeve Social, about 2026-08-07](https://maevesocial.com/blog/why-dont-facebook-and-instagram-view-counts-match); [socialapis.io, about 2026-11-29](https://socialapis.io/blog/how-facebook-and-instagram-count-views)
- A replay-free number still exists in the API: "initial plays" (first play in a Reel session, 1 millisecond or more). [Rival IQ help](https://help.rivaliq.com/en/articles/10011700-understanding-video-views)
- Own data (brief): the top Reel shows 76.7k plays of which about 30k are replays, so the Page's "plays" figure includes replays.
- For payouts, repeat views do not count (claim 15). That is the only documented exclusion of replays found.

### Should assume
- A clean loop raises the play count per viewer.

### Should not assume
- That replays help ranking. Meta publishes nothing on how replays are weighted.
- That every dashboard number is the same metric. The brief uses "plays" (with replays), "first plays" and "3-second views" side by side. **Decide now which field counts toward the +100,000 KPI**, or the trial result will be arguable.

### Gaps
- Meta's own wording on replay counting for Facebook Reels was not seen directly.

---

## 6. Emplifi study

**Verdict: Numbers and sample confirmed (Emplifi's own page seen in search, plus Social Media Today and others).**

### Cited findings
- Sample: 10,110 Facebook Reels published by 704 brand Pages. Published about 2026-03-17 to 19. [Social Media Today, about 2026-03-23](https://www.socialmediatoday.com/news/human-speech-and-presence-help-drive-reels-engagement/815381/); [Emplifi](https://emplifi.io/resources/facebook-reels-data/)
- Loops: for clips up to 7 seconds, seamless loops went with replay rate +18.7%, engagement rate +16.1% and reach +23.6%. [Yahoo Tech, republishing Social Media Today](https://tech.yahoo.com/social-media/articles/human-speech-presence-help-drive-193108789.html); [LunaBloom, about 2026-12-07](https://blog.lunabloomai.com/seamless-looping-video/)
- Speech: human speech starting within the first three seconds went with almost 25% higher 10-second retention than music-only Reels and a 5.6% higher engagement rate. [Social Media Today](https://www.socialmediatoday.com/news/human-speech-and-presence-help-drive-reels-engagement/815381/)
- Person on screen for at least one second within the first three: about +10% on 10-second retention, but 30-second views 2.4% lower. [Yahoo Tech](https://tech.yahoo.com/social-media/articles/human-speech-presence-help-drive-193108789.html)
- Vertical format: about 21% more reach. [Stacked Marketer, about 2026-03-24](https://www.stackedmarketer.com/news/human-voice-boosts-reel-retention-and-instagram-can-now-turn-your-photos-into-videos/)
- Unverified lead, single secondary source: in Emplifi's ranking by style, talking to camera (44.3% of the sample) sits lowest and a person doing something on camera without speaking sits highest. If true it favours "kịch câm". [mapped.ro, about 2026-11-26](https://mapped.ro/en/authentic-or-ai-generated-content/)

### Should assume
- The figures are what Emplifi published. They describe brand Pages and are correlations.

### Should not assume
- That an 8 s loop on this Page gains 23.6% reach. The study does not isolate comedy, small Pages or Vietnam, and loop Reels may differ from non-loop Reels in other ways.
- That the speech finding condemns silent comedy. The comparison was speech versus music-only; action sound was not a category.

### Gaps
- Absolute baselines (what the percentages are relative to) and significance tests were not visible.

---

## 7. Shortimize finding on Reels under 15 seconds

**Verdict: Single-source. The vendor's own page confirms the number, the sample and the method exactly as round 1 reported. No second source replicates it.**

### Cited findings
- Random sample of 5,136 public Facebook Reels posted 2026-01-01 to 2026-10-15 from 1,946 accounts tracked in Shortimize. Metric: each Reel's view count 6 to 8 days after posting, so it is views per Reel. Comparison is within account. Reels under 15 s: about 26% fewer views than the same account's other Reels; 1 to 3 minute Reels: about 28% more. Published about 2026-11-23. [Shortimize](https://www.shortimize.com/blog/best-time-to-post-reels-on-facebook)
- Arithmetic: 5,136 / 1,946 is about 2.6 Reels per account, so the within-account comparison rests on very few Reels per account. (Inference.)
- Opposite anecdote: one creator reports Facebook's own dashboard telling them their Reels under 15 s got 146% more views. One account only. [The Monetizer, about 2026-08-13](https://www.themonetizer.com/p/optimize-facebook-reels-before-posting)
- Another brand dataset (Socialinsider, first half of 2026) puts the Facebook Reels view peak beyond 3 minutes. [Mark Studios, about 2026-12-20](https://www.markstudios.com/blog/how-long-should-a-reel-be)

### Should assume
- Among accounts that use a tracking tool (mostly brands and agencies), very short Reels tend to get fewer views.

### Should not assume
- That 8 s silent comedy on this Page will get 26% fewer views. The Page's own first 8 s clip on 30/12 is better evidence than this study.
- That Emplifi and Shortimize contradict each other. They measure different things (loop versus no loop among very short clips; short versus long within an account).

### Gaps
- No significance figure for the length effect was visible; no breakdown by content type.

---

## 8. Google Flow free tier, December 2026

**Verdict: mostly confirmed by many secondary sources that cite Google's Flow help pages, and the 720p prices were verified by hand (00b). Two sub-claims need a hand check.**

| Sub-claim | Verdict | Sources |
|---|---|---|
| 50 credits a day, no rollover | Confirmed, 2+ secondary + hand | [WaveSpeed, checked 2026-12-15](https://wavespeed.ai/blog/cost-and-billing/google-flow-pricing-2026/); [freakyjolly, about 2026-12-14](https://freakyjolly.com/is-veo-free/) |
| Omni Flash 1.2: 1 credit/s at 360p, 3 credits/s at 720p, clips up to 10 s on free | Confirmed, 2+ secondary; 720p verified by hand, 360p not yet | [trendarium, about 2026-12-03](https://trendarium.com/google-flow/); [The GenAI Magazine, about 2026-12-01](https://thegenaimagazine.com/google-flow-pricing-2026-credits-cost-per-video); [aisuites, about 2026-12-24](https://www.aisuites.ai/insights/google-flow-credits-per-plan/) |
| Veo 3.1 Lite: flat 10 credits for 4, 6 or 8 s at 720p | Confirmed, 2+ secondary + hand | [WaveSpeed](https://wavespeed.ai/blog/cost-and-billing/google-flow-pricing-2026/); [ToolColumn, about 2026-12-09](https://www.toolcolumn.com/learn/is-google-flow-free) |
| Images (Nano Banana) cost 0 credits, with daily caps | Confirmed, 2+ secondary citing Google's image help page. Caps: up to 20 Nano Banana 3 images a day at 1K, up to 400 a day across Nano Banana 2.1 and 2 Lite | [ToolColumn](https://www.toolcolumn.com/learn/is-google-flow-free); [felloai, about 2026-12-25](https://felloai.com/google-flow/); [saascrmreview, about 2026-12-27](https://saascrmreview.com/google-flow-free/) |
| Frames to video available on free tier | Confirmed, 2+ secondary. Web version only | [trendarium](https://trendarium.com/google-flow/); [Tech Edition, about 2026-12-01](https://www.techedt.com/google-adds-15-second-video-generation-and-scene-extension-features-to-flow) |
| First AND last frame on free tier | **Reported, not settled.** A tutorial describes a start frame plus an optional end frame for a no-subscription account, but ties the mode to Veo 3.1 Lite lengths. Whether Omni Flash 1.2 takes an end frame on free is not established | [saascrmreview tutorial, about 2026-12-02](https://saascrmreview.com/how-to-use-google-flow/) |
| "Extend" is paid | Confirmed, 2+ secondary: extending a clip by 3 to 10 s needs Plus, Pro or Ultra | [AI Media Studio, about 2026-12-01](https://www.ai-media-studio.com/google-flow-pricing); [trendarium](https://trendarium.com/google-flow/) |
| Free-user peak lockout 14:00-17:00 UTC | Confirmed, 2+ secondary quoting Google's help text. The wording is "roughly" and "may not be able to": a risk window, not a fixed block. Images and the Flow Agent still work | [aitecharchive, about 2026-12-01](https://aitecharchive.com/articles/google-flow-50-free-credits-veo-3-1-guide-2026); [Masai School, about 2026-12-25](https://www.masaischool.com/blog/google-flow-ai-video-tool-guide/); [relayme, about 2026-11-17](https://www.relayme.ai/blog/google-flow-pricing) |
| Visible watermark cannot be turned off on free tier (Vietnam) | Confirmed, 2+ secondary. Precise scope: in India, South Korea and Vietnam the visible mark is automatic for everyone not on the **Ultra 20x** plan (round 1 wrote "AI Ultra"). Elsewhere there is a toggle. Every output also has invisible SynthID | [Tech Edition](https://www.techedt.com/google-adds-15-second-video-generation-and-scene-extension-features-to-flow); [AI Media Studio](https://www.ai-media-studio.com/google-flow-pricing); [shortstack.tools](https://shortstack.tools/tools/google-flow-veo/) |

Other facts seen in passing: a Flow agent that assembles multi-shot videos up to 60 s was released on 2026-12-15 (single source, cost per shot not stated). [dev.to, about 2026-12-27](https://dev.to/luck_o_ccb3996815800b4c12/google-flows-50-free-credits-a-day-plan-a-new-year-multi-shot-video-without-overspending-2fhe)

### Should assume
- 50 credits a day; 24 credits per 8 s Omni clip at 720p; avoid generating between 21:00 and 24:00 Vietnam time; the sparkle watermark stays.
- A free workaround for "extend": save the last frame of clip 1 and use it as the start frame of clip 2. [saascrmreview tutorial](https://saascrmreview.com/how-to-use-google-flow/)

### Should not assume
- That an end frame can be set with Omni Flash 1.2 on the free tier. Check the Frames UI once; it costs nothing to look.
- That the 360p price is 1 credit a second until one 360p generation has been made by hand (00b already flags this).
- That any of this holds in a month. Models were retired on 5 and 8 December and limits changed on 8 December.

### Gaps
- Almost every source checked a US account. Nothing states that Vietnam's free tier is identical; the hand test matches so far.
- Google's own help pages were not seen directly, only quoted.

---

## 9. Dreamina / Seedance face block

**Verdict: Confirmed. Primary source seen in search extract (Dreamina's official account) plus the provider's documentation as quoted by secondaries, plus several independent reports.**

### Cited findings
- Dreamina's official account stated (about 2026-03-26) that uploads of image or video material containing realistic human faces are not supported and are blocked automatically, citing compliance. [Dreamina AI on X](https://x.com/dreamina_ai/status/2037080616093835319)
- BytePlus ModelArk documentation (updated 2026-11-03) is quoted as saying Seedance 2.0 and 2.5 series models do not accept directly uploaded reference images or videos with real human faces. [brioi, updated 2026-11-01](https://brioi.com/en/articles/seedance-real-face/); [seedrouter, about 2026-09-29](https://seedrouter.ai/blog/seedance-real-person-error)
- The filter looks for photorealism, not identity: realistic AI-generated faces are refused too, including frames the model produced itself. [ComfyUI frontend PR 19638](https://github.com/Comfy-Org/ComfyUI_frontend/pull/19638); [cellcog, about 2026-09-21](https://cellcog.ai/blog/seedance-2-5-face-likeness-character-consistency/)
- One February 2026 guide said AI-generated portraits were accepted. Later sources say they are blocked. Treat the older report as superseded. [vicsee, about 2026-02-25](https://vicsee.com/blog/seedance-2-0-face-workaround)

### Should assume
- Dreamina, CapCut and other Seedance hosts cannot animate start images of this cast.

### Should not assume
- Nothing further. Do not try to trick the filter.

### Gaps
- None that matter for the strategy.

---

## 10. Google Vids free video generation

**Verdict: the free allowance for ordinary Google accounts is confirmed by two or more secondary sources citing Google's announcement of 2026-11-05. The amount is conflicting. Availability of AI video generation in Vietnam for a personal account: could not verify.**

### Cited findings
- Since 2026-11-05 Vids uses Gemini Omni 1.2 Flash, with clips up to 15 s and native audio, for anyone with a Google account or Workspace subscription. [zentor.ai, about 2026-11-06](https://zentor.ai/blog/google-vids-free-omni-12-2026); [chatcut, about 2026-12-23](https://chatcut.io/blog/can-gemini-make-videos)
- Amount, version A: Google's announcement says up to three 15-second videos a month. [note.com, confirmed 2026-11-11](https://note.com/lucid_oxalis8838/n/nda5e5b401eb4?hl=en); [dev.to](https://dev.to/neuraitool/google-vids-now-makes-free-ai-videos-3-clips-a-month-no-card-needed-48h0)
- Amount, version B: Google's limits page gives a personal account 60 seconds of AI video a month, in clips of 3 to 15 s, reset on the first of the month. [projedefteri, about 2026-12-07](https://projedefteri.com/en/blog/is-google-vids-free/); [plainaidaily, about 2026-11-08](https://plainaidaily.com/explained/gemini-omni-1-2-flash-explained)
- Amount, version C: the Vietnamese-language Google help page, as extracted by search, shows 10 AI video clips a month for a personal account. The extract may be stale. [Google Docs Editors Help, tiếng Việt](https://support.google.com/docs/answer/15609411?hl=vi)
- Amount, version D (single source, a reader comment): a Google announcement of 2026-12-16 allegedly raises the allowance to 25 AI videos until 2027-01-31, up from a usual 4 a month. Not confirmed by any article found. [comment under dev.to post](https://dev.to/franklinai/google-vids-adds-a-limited-free-allowance-for-ai-video-2771)
- History explains the confusion: 10 Veo 3.1 generations a month from April 2026, 6 a month from September (Omni 1.1), then the November change. [projedefteri](https://projedefteri.com/en/blog/is-google-vids-free/); [TechRepublic, about 2026-09-24](https://www.techrepublic.com/article/news-google-vids-free-ai-video-generation-limits/)
- Vietnam: Vietnamese press described the free feature without mentioning any regional block, and Google publishes the help page in Vietnamese. That is indirect. [CafeF, 2026-04-04](https://cafef.vn/google-nang-cap-cong-cu-lam-video-ai-them-nhan-vat-ao-dieu-khien-188260404131858848.chn); [coin68, about 2026-09-29](https://coin68.com/google-mo-mien-phi-cong-cu-tao-video-ai/)

### Should assume
- At least a few 15 s clips a month may be available at no cost, on a separate quota from Flow. A 15 s single take is longer than anything Flow gives free.

### Should not assume
- Any specific number, or that it works on the owner's account in Vietnam, or that it accepts a start image with the toddler, until the owner opens vids.new and reads the counter. This is a two-minute check with a possibly large payoff if version D is true (25 clips before 31 January would cover much of the trial).
- That output is free of the visible watermark in Vietnam. Not found.

---

## 11. "Invite to follow"

**Verdict: inviting reactors and the bulk "Send invites" button are confirmed by two or more secondary sources; no Meta help page was seen. The 1,000 a day cap is secondary and probably traces to one or two write-ups. "Automatic invitations" exists but is reported as a paid Meta One feature, which round 1 missed.**

### Cited findings
- Bulk invite in Meta Business Suite: a "Send Invites" button for people who reacted, reached through Planner; the same write-up gives the limit as 1,000 invites per day per Page. [Joe Youngblood, about 2025-06-21](https://www.joeyoungblood.com/social-media/how-to-use-meta-business-suite-to-easily-bulk-invite-people-who-react-to-your-facebook-posts-to-follow-your-page/)
- Other locations of the same tool: a "Grow your audience" block with "Invites", or a "Reach out to people who interacted with your content" block with "Send invites". An October 2026 guide says this list covers people who reacted or commented, with a separate Comments tab. [McGrinsey, about 2026-09-09](https://mcgrinsey.com/magazin/invite-facebook-post-likers-to-like-page/); [Go Local Arizona, about 2026-10-23](https://www.golocalarizona.com/videos/how-to-invite-people-who-reacted-to-your-facebook-posts-to-like-your-page)
- Cap: an older guide says the daily limit is per editor, not per Page. Another says Meta does not publish the limit at all. [go2share, about 2025-08-17](https://www.go2share.net/article/how-to-invite-people-to-like-a-facebook-page); [Izoate, about 2026-03-20](https://www.izoate.com/blog/how-to-invite-friends-to-like-your-facebook-page-2026-quick-guide-for-mobile-desktop/)
- Automatic invitations, beta with waitlist in Meta Business Suite. [Spilno Agency, updated about 2026-10-10](https://spilnoagency.com.ua/en/news-en/meta-business-suite-automatic-page-follower-invitations)
- **Automatic invitations as a paid perk:** in August 2026 Meta began telling Meta One subscribers they can set up automatic follow invitations for people who interact with their posts, promoted as growing followers automatically. [Social Media Today, about 2026-08-10](https://www.socialmediatoday.com/news/meta-adds-more-incentives-for-paying-users/827393/); [BetaNews, about 2026-08-10](https://betanews.com/article/meta-one-is-getting-extra-features-such-as-enhanced-profiles-to-encourage-subscribers/)
- A September 2026 write-up of the Meta One plan lists follow invitations, a bolder Follow button on Reels and wider distribution among the paid benefits, at roughly 42 GBP or 50 USD a month for the Advanced tier. [Dan Slee, 2026-09-25](https://danslee.co.uk/2026/09/25/meta-one-part-one-prepare-for-the-biggest-change-to-facebook-in-almost-20-years-heres-what-you-need-to-know/); [NAISE, about 2026-09-18](https://naise.ai/blog/how-the-meta-one-advanced-subscription-kills-free-organic-reach)

### Should assume
- Manual invites of reactors work and are free. The bulk button probably exists somewhere in the owner's Meta Business Suite; it may also cover commenters.
- The cap is far above this Page's volume whatever its exact value.

### Should not assume
- **That "automatic invitations" is a free lever.** The better-dated evidence says it belongs to a paid subscription. Under the owner's no-spend rule it is out. If a free waitlist banner does appear, joining costs nothing, but do not put it in the plan.
- The 2016 figure of 15 to 20% acceptance. It is one practitioner's number from ten years ago. Measure the Page's own rate.

### Gaps
- No Meta Help Center text seen for the cap, the 100k-follower eligibility rule or the invite window.
- Whether the free waitlist version and the Meta One version are the same feature.

---

## 12. Engagement bait in 2026

**Verdict: the definition is confirmed by a primary source seen in search extract (Meta Transparency Center). "Watch until the end" is confirmed as a line in Meta's monetization tips of 2026-03-30, but round 1 overstated it as an addition to the definition.**

### Cited findings
- Meta's Content Distribution Guideline covers posts that explicitly ask for engagement (votes, shares, comments, tags, likes or other reactions) for purposes other than a specific call to action such as finding a missing person, fundraising or a petition. Meta reduces their distribution. [Meta Transparency Center, Engagement Bait](https://transparency.meta.com/features/approach-to-ranking/content-distribution-guidelines/engagement-bait/)
- Pages that use it repeatedly are demoted further; the rule has covered comments and, since 2019, bait spoken in a video's audio. [RedReplier, about 2026-10-24](https://redreplier.com/blog/engagement-farming); [RecurPost, about 2026-11-09](https://blog.recurpost.com/social-media-call-to-action-what-platforms-document/)
- 2026-03-30: Meta's Content Monetization tips list prompts such as telling people to watch until the end as possible engagement bait unless the payoff is meaningful and relevant to the viewer. [Social Media Today, 2026-03-30](https://www.socialmediatoday.com/news/meta-shares-new-facebook-content-monetization-tips/816163/); [lumiflo, about 2026-11-10](https://lumiflo.io/creators/facebook-content-monetization/)
- No figure exists for how much distribution is reduced, and no notification tells a Page that a post was affected. [RecurPost](https://blog.recurpost.com/social-media-call-to-action-what-platforms-document/)

### Should assume
- Captions and spoken lines must not ask for likes, comments, shares, tags or votes. A genuine question that people answer in their own words is not what the rule describes.
- "Xem đến cuối" style hooks are risky when the ending is weak.

### Should not assume
- That Meta formally added "watch until the end" to the Content Distribution Guideline in March 2026. The evidence is a creator tips post.

---

## 13. Vietnam: AI Law and Decree 142/2026/NĐ-CP

**Verdict: Confirmed. The decree text itself appears in the search extract of a legal database, and many Vietnamese legal and press sources agree. For fictional but realistic AI characters there is no official guidance; what follows is a reading of the text, not legal advice.**

### Cited findings
- Law on Artificial Intelligence No. 134/2025/QH15: passed 2025-12-10, in force 2026-03-01 (Article 34). [bigocoding, about 2026-12-01](https://bigocoding.com/bai-viet/luat-tri-tue-nhan-tao/); [VietnamPlus, about 2026-03-05](https://www.vietnamplus.vn/dua-luat-tri-tue-nhan-tao-vao-cuoc-song-lap-khung-quan-tri-toan-dien-cho-ai-post1097011.vnp)
- Law Article 11(3): the deployer must give clear notice when making public AI-generated or AI-edited text, audio, images or video that could cause confusion about the authenticity of an event or a character. [LuatVietnam, about 2026-03-02](https://luatvietnam.vn/tin-van-ban-moi/tu-01-3-2026-hinh-anh-video-do-ai-tao-ra-phai-gan-dau-hieu-nhan-biet-186-107380-article.html); [Luật sư Quảng Ngãi, about 2026-08-08](https://luatsuquangngai.org/khong-gan-nhan-video-hinh-anh-ai-co-bi-xu-ly-hinh-su-khong/)
- Decree 142/2026/NĐ-CP: dated 2026-04-30, effective 2026-05-01. [LuatVietnam, about 2026-05-07](https://luatvietnam.vn/tin-van-ban-moi/2-truong-hop-noi-dung-do-ai-tao-ra-bat-buoc-phai-gan-nhan-tu-01-5-2026-186-108836-article.html); [Sở Tư pháp Đắk Lắk](https://sotuphap.daklak.gov.vn/nghi-dinh-so-1422026nd-cp-quy-dinh-ro-trach-nhiem-gan-nhan-noi-dung-ai-tao-ra-thiet-lap-cong-thong-tin-mot-cua-ve-ai-15210.html)
- Article 18(1): clear notice is required for public AI content likely to cause confusion about the authenticity of an event, a character, or the origin of the content. [Thư Viện Pháp Luật, decree text](https://thuvienphapluat.vn/van-ban/EN/Cong-nghe-thong-tin/Decree-142-2026-ND-CP-elaboration-on-Law-on-Artificial-Intelligence/707219/tieng-anh.aspx)
- Article 18(2): an easily recognisable label is mandatory for AI audio, image or video in two cases: (a) it simulates the appearance or voice of a real person («người thật»); (b) it recreates a real event. [Thư Viện Pháp Luật, decree text](https://thuvienphapluat.vn/van-ban/EN/Cong-nghe-thong-tin/Decree-142-2026-ND-CP-elaboration-on-Law-on-Artificial-Intelligence/707219/tieng-anh.aspx); [Luật Long Phan, about 2026-11-07](https://luatlongphan.vn/gan-nhan-noi-dung-ai)
- Article 18(4) exempts some cases; 18(5) lets the deployer choose a form of notice and label suited to the content and the delivery channel; 18(6) puts the duty on the party that directly publishes the content. [LuatVietnam, about 2026-09-29](https://luatvietnam.vn/linh-vuc-khac/hinh-anh-video-giong-noi-do-ai-gia-lap-nguoi-that-phai-gan-nhan-the-nao-883-112963-article.html)
- A legal commentary reads Article 18 as aimed at content the public could mistake for a real event, a real character or a real origin. [Báo Pháp Luật TP.HCM via Báo Mới, about 2026-05-11](https://baomoi.com/ai-phai-gan-nhan-nhan-biet-noi-dung-do-ai-tao-ra-c55126518.epi)
- One consultancy's table treats clearly fictional creative work as "label in a suitable way", pointing to a creative-works provision in Law Article 11(4). Single source. [MWY Consulting, about 2026-10-26](https://mwyconsulting.com/vi/kien-thuc/ai-cho-doanh-nghiep/gan-nhan-noi-dung-ai)

### What is mandatory for fictional but realistic AI characters (reading, not advice)
- Clear notice under Law 11(3) and Decree 18(1): **very likely yes.** The brief says most viewers take the family for real people, which is confusion about the authenticity of a character.
- Easily recognisable label under 18(2): **arguable.** On the plain words it targets simulation of a real person or a real event, and these characters are invented. A stricter reading is possible. No ministry guidance or enforcement case on invented realistic characters was found.
- The page owner, as the party that publishes, carries the duty (18(6)).

### Should assume
- A plain Vietnamese notice that the characters are AI-made and fictional (caption line and Page intro), together with Meta's AI label, satisfies the notice duty on any reading found and costs nothing.

### Should not assume
- That a hashtag buried at the end of a caption is "clear". Article 18(3) (per round 1, not re-checked tonight) requires clarity and timing at or before viewing.
- That there is no penalty. **Penalties were not re-checked in this pass**; round 1 found no dedicated fine. Treat as unverified.

---

## 14. Tết dates 2027

**Verdict: Confirmed by many independent Vietnamese sources and by arithmetic.**

- Mùng 1 Tết Đinh Mùi: Saturday 2027-02-06. 23 tháng Chạp (ông Công ông Táo): Saturday 2027-01-30. Tất niên is 29 tháng Chạp, Friday 2027-02-05, because the month has 29 days (no 30 Tết). [CafeF, 2026-12-01](https://cafef.vn/con-bao-nhieu-ngay-nua-den-tet-nguyen-dan-2027-188261201122023886.chn); [Xem Lịch Âm](https://www.xemlicham.com/app/dem-nguoc-tet); [VTC News, 2026-11-26](https://vtcnews.vn/tet-nguyen-dan-2027-la-ngay-nao-duong-lich-ar1053523.html); [Hoàng Hà Mobile](https://hoanghamobile.com/tin-tuc/2027-menh-gi/)
- Check: 29 tháng Chạp = 05/02, so 23 tháng Chạp = 05/02 minus 6 days = 30/01. 2027-01-01 is a Friday, so 30/01 and 06/02 are Saturdays.
- Outlier: one law-firm page lists 23 tháng Chạp as Sunday 31/01/2027. It contradicts its own other rows and every other source. Ignore it. [Luật Minh Khuê](https://luatminhkhue.vn/ngay-mung-1-tet-dinh-mui-va-nhung-dieu-can-luu-y.aspx)
- Both dates fall after the 20-day trial (ends 2027-01-17).

---

## 15. Content Monetization thresholds and the mass-produced rule

**Verdict: thresholds confirmed by two or more secondary sources citing Meta's creator blog of 2026-03-30 and Meta Business Help. Mass-produced rule confirmed by two or more secondary sources quoting Meta's policy text; the exact date 2026-12-17 comes from one policy tracker that others repeat.**

### Cited findings
- Both reported thresholds are real and are different things: a Reel shorter than 10 seconds is not eligible; and on any content a view with under 5 seconds of watch time is not a qualified view. Repeat views by the same person do not qualify either. [clipspeed, about 2026-11-23](https://www.clipspeed.ai/blog/facebook-reels-monetization-2026.html); [usenaive, about 2026-12-13](https://usenaive.ai/blogs/does-facebook-pay-for-ai-videos); [lumiflo](https://lumiflo.io/creators/facebook-content-monetization/); [zimni.bio, about 2026-12-23](https://zimni.bio/blog/facebook-page-monetization)
- Some sources narrow "repeat views" to repeats within one session. [trybeacademy, about 2026-12-17](https://trybeacademy.com/how-to-make-money-on-facebook-reels/)
- The program is invite-only with no published follower or watch-time threshold. [safesmm, about 2026-12-10](https://safesmm.net/blog/facebook-60000-minutes-explained)
- Mass-produced rule: Facebook's Partner Monetization Policies now say that creators and publishers sharing mass-produced content at high volume may be ineligible or lose monetization eligibility, whatever tool made it. Reported as added on 2026-12-17. [creatorpolicylog](https://creatorpolicylog.com/platforms/meta/); [UGC Playground, about 2026-12-24](https://ugcplayground.com/articles/meta-mass-produced-content-monetization-rule/); [futuretweets, about 2026-12-25](https://futuretweets.com/meta-creator-dashboard-bulk-post-policy-2026/)
- Instagram's monetization policies gained a similar repetitive mass-posting rule in December 2026. [awarexone, about 2026-12-21](https://www.awarexone.com/research/instagram-monetization-ineligible-repetitive-mass-posting-templates)

### Should assume
- 8 s clips can never earn, and loop replays do not count for pay. This matters only if the Page is later invited.
- The mass-produced rule is about monetization eligibility. Nothing found says it reduces reach.

### Should not assume
- That any of this affects the 20-day KPI. The Page is not monetized.
- That Vietnam is an eligible country. Not checked tonight; round 1 could not confirm it either.

---

## 16. Same-day Reels and friend bubbles (October 2025)

**Verdict: Confirmed by many independent secondary sources reporting Meta's announcement of 2025-10-07. Round 1 cites Meta's Newsroom post directly; I did not see that page.**

### Cited findings
- Meta said its upgraded recommendation system now shows 50% more Reels from creators that were posted the same day. [Yahoo Tech, republishing TechCrunch, 2025-10-07](https://tech.yahoo.com/social-media/articles/facebook-updates-algorithm-users-more-171652398.html); [Investing.com, about 2025-10-07](https://www.investing.com/news/stock-market-news/meta-enhances-facebook-reels-with-smarter-recommendations-and-social-features-93CH-4275462); [Yahoo Finance, 2025-10-11](https://ca.finance.yahoo.com/news/meta-improves-facebook-reels-features-133523983.html)
- Friend bubbles appear on Reels and Feed posts, show which friends liked the item, and open a private chat when tapped. [Investing.com](https://www.investing.com/news/stock-market-news/meta-enhances-facebook-reels-with-smarter-recommendations-and-social-features-93CH-4275462); [WinBuzzer, 2025-10-07](https://winbuzzer.com/2025/10/07/facebook-overhauls-reels-with-smarter-ai-recommendations-and-new-social-features-xcxwbn/)
- A separate "45% freshness" figure in circulation refers to Instagram Reels, not Facebook. [publisherinabox, about 2026-10-28](https://publisherinabox.com/facebook-generative-retrieval-new-posts-reach-2026)

### Should assume
- Fresh Reels have a real advantage, and the Page's own data agrees (no Reel, no views).

### Should not assume
- That a given Reel gets 50% more reach on day one. The figure describes the mix of what users see across Facebook.
- That friend bubbles are a ranking boost. They are a display feature in the October 2025 announcement.

---

## Other round 1 claims that look wrong or overstated

Ordered by how much they could distort the strategy.

1. **02, levers table row 2 and Q1: "join the automatic invitations waitlist", described as a possible permanent zero-minute invite path.** Likely a paid Meta One feature since August 2026 (claim 11). It conflicts with the no-spend rule. Remove it from the plan or mark it "only if offered free".
2. **07b lines 61 and 72: "no independent study has measured the label's reach effect".** Wrong as of early December 2026: Fanpage Karma's 1.12 million-post Instagram study exists (claim 4). The corrected statement is: one observational Instagram study found no significant penalty; nothing exists for Facebook.
3. **07b lines 8, 45 and 66: unlabelled realistic AI "stops being recommended" since 2026-12-02, with late-December low plays offered as possibly caused by it.** The policy text is conditional on Meta detecting the missing label and it notifies the creator. 00b already shows the Page is still recommended. Keep it as a future risk only.
4. **02 line 161: "in 2026 Meta added 'watch until the end' style prompts to the examples" of engagement bait.** Overstated. It is a conditional sentence in a monetization tips post (claim 12).
5. **01b line 124: "Same-day Reels get 50% more surfacing".** Misreads an aggregate statistic as a per-Reel boost (claim 16).
6. **01b line 118: "a Reel a day multiplies views about 18 times".** This compares days with and without a new Reel on a 23-day-old Page. It shows that views come from new Reels, which is nearly a tautology for a Page with dead text posts. It does not show that a second daily Reel, or daily cadence as such, adds views.
7. **05b line 7: frames-to-video "accepts a first AND a last frame on the free tier".** Not settled for Omni Flash 1.2 (claim 8). Hand-check before building ideas on end frames.
8. **05b line 15 and 49: watermark exemption stated as "AI Ultra".** Sources say the exempt plan is "Ultra 20x". No practical effect for a free account.
9. **05b line 108: Vids "about 60 s a month".** One of four conflicting figures (claim 10). Read the counter.
10. **02 lines 16 and 20: the 15 to 20% invite acceptance figure (2016) used to explain non-attributed follows.** One practitioner, ten years old. The match with the Page's 20% ratio is a coincidence until measured.
11. **02 line 56: "1,000 per day per Page is the figure given by three independent write-ups".** Their independence is not shown, and an older guide says the cap is per editor. Harmless at this volume.
12. **01b line 105: Emplifi and the brand length studies described as conflicting.** They answer different questions (claim 7).
13. **02 line 222: the "Friend Bubbles" engineering post of 2026-03-18 (close friends' interactions pull Reels into the candidate pool).** Single secondary source in round 1, not re-checked tonight. Treat as unverified.

## Three zero-cost checks that would close the biggest gaps

1. Owner opens the Page's Recommendation status (Professional Dashboard) and confirms nothing is listed as needing an AI label. One minute.
2. Owner opens one old Reel in the Facebook app, taps Edit, and reports whether an AI label control is offered. This decides whether the 23 old Reels can be labelled at all.
3. Owner opens vids.new and reads the AI video counter. This settles claim 10 for Vietnam and may reveal extra free clips before 31 January.

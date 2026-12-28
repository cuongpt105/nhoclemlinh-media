# 06. Formats beyond video Reels, and realistic growth benchmarks (Nhóc Lém Lỉnh)

Researcher notes, written 2026-12-28. Scope: (1) which non-video formats can add organic views for a ~500-follower Facebook Page in 2026, (2) honest view and follower expectations for 20 and 90 days, (3) how to run experiments with very few posts.

Reading guide for the report writer:
- "Cited Findings" are facts from named sources. "Inferences" are my reasoning, including calculations on the page's own numbers from `00_boi_canh.md` (marked "own data").
- Most public benchmarks come from brand pages using paid social tools (Socialinsider, Buffer, Metricool, Emplifi). They describe pages with 1,000 to 1,000,000 followers, mostly not entertainment. Treat them as weak priors for a 500-follower comedy page. I say so again wherever it matters.
- One page I wanted could not be opened (permission prompt timed out): `https://www.socialinsider.io/blog/social-media-reach/` (Socialinsider reach-rate study by format and page size). Only search snippets of it are used, and they are marked.
- Vendor blogs that state precise algorithm rules without a source (for example "watch 1.5 times", "12-hour velocity boost", "trending audio boost") were found and deliberately not used.

## 1. How Facebook counts "views" across formats in 2026, and do photo, multi-photo, text and Story views count

### Takeaway
Yes: since November 2024 "Views" is one metric across Reels, videos, photo posts, text posts and Stories, so every format adds to the Page-level Views number. A Reel view is a play (replays included) and a photo, text or Story view is an on-screen display (repeats included), so the counting is equally "cheap" for all formats. What differs is distribution, not counting.

### Cited Findings
- Meta announced on 2024-11-14 that Views is the primary metric for reels, videos, posts and stories. For reels and videos, "Plays" was renamed "Views" with unchanged calculation, and the separate replays metric was removed. Source: [Meta for Creators](https://creators.facebook.com/blog/introducing-views-to-simplify-content)
- For Stories, photo posts and text posts, Views replaced Impressions and is the number of times the content appeared on a screen, repeat views included. Source: [Meta for Creators](https://creators.facebook.com/introducing-views-to-simplify-content?locale=en_US)
- Meta's own example: one person viewing a photo three separate times in a day counts as three Views, so Views run higher than the old impression counts. Source: [Social Media Today](https://www.socialmediatoday.com/news/facebook-switches-views-primary-metric/732979/)
- In Meta's Widely Viewed Content Report methodology, a person does not need to watch a Reel or video for it to count as a view, and when a post holds several pieces of content the view is assigned to the post. Source: [Meta Transparency, Companion Guide](https://transparency.meta.com/reports/widely-viewed-content-report/companion-guide/), [Meta Transparency, WVCR](https://transparency.meta.com/reports/widely-viewed-content-report/)
- Page-level Views in the Graph API as documented by third-party tools: number of times content was played or displayed, where content includes reels/videos, posts and stories (and ads), with breakdowns Followers vs Non-followers and Organic vs Paid. Source: [Measure Studio help](https://intercom.help/measurestudio/en/articles/12831016-deprecation-of-facebook-impressions-reach-and-page-likes-metrics-introduction-of-new-metrics-what-you-need-to-know), [Brandwatch help](https://social-media-management-help.brandwatch.com/hc/en-us/articles/31742512011549-Facebook-Views-Metric-Changes-in-Measure)
- Metricool defines its Facebook "Views" as total views across posts, reels and stories in the period, organic plus paid. Source: [Metricool help](https://help.metricool.com/facebook-metrics-8gdta)
- Facebook deprecated post Impressions on 2025-11-13 and several Reach metrics on 2026-06-15; Reach now rests on a "unique media views" method. Source: [Brandwatch help](https://social-media-management-help.brandwatch.com/en/articles/12767939), [Brandwatch reach changes](https://social-media-management-help.brandwatch.com/en/articles/15192084-facebook-reach-metric-changes-in-measure), [SocioLocal help](https://intercom.help/sociolocal/en/articles/17000563-facebook-metrics-update-june-july-2026)
- Stories have their own view fields in the API (story media views, unique story viewers). Source: [SocioLocal help](https://intercom.help/sociolocal/en/articles/17000563-facebook-metrics-update-june-july-2026)
- Distribution side: in US Feed, recommended ("unconnected") posts were 39.0% of organic Feed views in Q1 2026 and 36.6% in Q2 2026; posts from followed Pages were 14.7% and 14.8%; friends 19.2% and 20.2%; groups 14.3% and 14.6%. About 99% of Feed views were on posts without links. The report does not split views by format. Source: [Meta Transparency, WVCR](https://transparency.meta.com/reports/widely-viewed-content-report/)
- The unconnected share was 8% in Q2 2021 and 24% in Q3 2023. Source: [HKS Misinformation Review, DiResta and Goldstein 2024](https://misinforeview.hks.harvard.edu/?p=12878)
- Meta's 2026 originality guidance speaks of content being eligible for recommendation "in Feed and Reels", i.e. Feed recommendations are a separate surface from the Reels system. Source: [Meta for Creators, 2026-03-13](https://creators.facebook.com/blog/supporting-original-content-on-facebook), [Meta Newsroom, March 2026](https://about.fb.com/news/2026/03/rewarding-original-creators-on-facebook/)
- Reels are shown to followers in Feed and the Reels tab and can be recommended to new audiences in both places. Source: [Meta for Creators](https://creators.facebook.com/blog/making-it-easier-to-create-videos-on-facebook)

### Inferences
- If the KPI is read from the Page-level "Views" number (Professional Dashboard, or Windsor's page views field), photo, multi-photo, text and Story views all count toward the +100,000. If it is read from Reel plays or from the "View 3s" column used in the daily table of the brief, they do not. The coordinator should fix which field is the KPI before choosing formats. This is the single most important definitional point in this note.
- Because a Reel view is counted at play start and includes replays, short looping Reels inflate views per viewer. Own data: the top Reel had about 30,000 replays inside 76,700 plays (39%).
- Counting is not the bottleneck for photo posts. Distribution is: the page's 25 photo and text posts got 23 to 316 views each, which looks like follower-only distribution with no pickup by Feed recommendations.

### Gaps
- No Meta document found that states whether swiping through a multi-photo post counts one view for the post or one per photo in Page Insights.
- No official figure for the share of unconnected Feed views by format (photo vs video vs text), and nothing for Vietnam (the transparency report is US only).

## 2. Evidence on format reach for Pages in 2025-2026 (Reels vs photo vs multi-photo vs text vs links vs Stories)

### Takeaway
Large brand datasets say Facebook format gaps in engagement are small and that albums (multi-photo) are the best non-video format for small pages, but typical non-video views for small pages are only tens to low hundreds per post. That matches this page's roughly 100 views per photo post, so those posts were normal, not penalised. Only Reels have a documented, routine path to non-followers at this page size; photo posts can be recommended in Feed, but no study shows that happening reliably for tiny pages.

### Cited Findings
- Socialinsider 2026 Facebook benchmarks: 24,958,754 posts from 139,530 business pages, January 2025 to September 2026, organic only; the 1-5K follower bucket holds 1,123,059 posts from 20,387 pages. Source: [Socialinsider](https://www.socialinsider.io/social-media-benchmarks/facebook)
- Same study, average views per post for pages with 1-5K followers, as extracted: status 60, album 85, image 60, link 20, reel 10. For 5-10K: status 100, album 170, image 125, link 27, reel 50. The article text says albums lead on views and shares at every page size and that albums do best for pages under 10K followers. Source: [Socialinsider](https://www.socialinsider.io/social-media-benchmarks/facebook), [Socialinsider](https://www.socialinsider.io/blog/facebook-reels-algorithm/)
- Caution on that table: the page's tables are badly labelled when scraped (headers mix "likes" and "comments"), and the reel column (10 views for small pages) contradicts Socialinsider's own summary elsewhere that on Facebook Reels win views while text posts win engagement. Source: [Socialinsider statistics 2026](https://www.socialinsider.io/blog/social-media-statistics-2026/)
- Same study, engagement rate by followers: status 0.20%, album 0.18%, reel 0.18%, image 0.15%, link 0.05% (2025 values); by Q3 2026 album 0.10%, status 0.10%, image 0.08%, link 0.05%. Brands post 39 times a month on average, down 22% year on year. Source: [Socialinsider](https://www.socialinsider.io/social-media-benchmarks/facebook)
- Socialinsider's separate reach study includes 591,391 Facebook posts from 23,627 business pages with fewer than 5,000 followers (search snippet only; page could not be opened). A secondary summary of it reports reach of about 1.25% of followers per post overall and 4.35% for small pages. Source: [Socialinsider snippet](https://www.socialinsider.io/blog/social-media-reach/?afsrc=1), [Webtonic summary](https://www.webtonic.io/blog/social-media-reach-statistics)
- Buffer 2026 (52M+ posts, 200,000+ accounts, 10 platforms, January 2024 to December 2025): Facebook median engagement rate by format is images 5.2%, video 4.84%, text 4.76%, links 4.43%. Buffer calls Facebook the most format-agnostic platform in its data. No Facebook reach-by-format data is given. Source: [Buffer, format study](https://buffer.com/resources/data-best-content-format-social-media/), [Buffer, data summary](https://buffer.com/social-media-benchmarks/state-of-social-media-engagement-2026)
- Metricool "State of Social Media 2027" (317,622,713 posts, 2,201,834 accounts, all platforms, January to September 2026 vs 2025): on Facebook, accounts posted 14% less, views or impressions per post rose 19% to an average of about 9,176, reach per post fell 47%, interactions per post rose 34%, Reel interactions rose 49% and photo interactions 24%, shares fell 45%. Metricool warns that Facebook changed its view and reach counting inside the window. Source: [PPC Land](https://ppc.land/brands-posted-37-more-on-tiktok-and-got-48-fewer-views-per-post/), [Tubefilter](https://tubefilter.com/2026/12/02/impressions-fell-48-on-tiktok-in-2026-it-still-beat-out-every-other-platform/)
- Meta paid creators nearly $3 billion on Facebook in 2025; 60% went to Reels and the rest to Stories, photos and text posts. Source: [Meta for Creators, 2026-03-30](https://creators.facebook.com/blog/new-tips-to-help-you-earn-on-facebook-content-monetization)
- Meta's own tip list for creators includes experimenting with different content types (Reels, Stories, photos, text). Source: [Social Media Today](https://www.socialmediatoday.com/news/meta-shares-new-facebook-content-monetization-tips/816163/)
- Meta reported that Q4 2025 feed and video ranking changes lifted views of organic feed and video posts by 7%. Source: [Meta Newsroom, January 2026](https://about.fb.com/news/2026/01/2026-ai-drives-performance/?noamp=mobile)
- Photo posts can be recommended to non-followers at scale: a peer-reviewed study of 125 Pages posting AI images (median 81,000 followers) found Feed showing their images to people who did not follow them; one AI image post reached 40 million views in Q3 2023. Source: [HKS Misinformation Review](https://misinforeview.hks.harvard.edu/?p=12878)
- Forum practitioners in 2026 describe the same split: Reels bring cold reach, text and image posts build community among people already reached. Anecdotal, unverifiable. Source: [BlackHatWorld thread](https://www.blackhatworld.com/posts/21242203/)

### Inferences
- Benchmark check against own data: small brand pages (1,000 to 5,000 followers) average roughly 60 to 85 views on a status, image or album post. This page got about 100 per post with 300 to 500 followers. So the page's photo and text posts are at or above the small-page norm. The "dead" result is the normal result for this format at this size.
- Scale check: even at 150 views per post, 20 daily photo posts add about 3,000 views in 20 days, 3% of the KPI. Non-video posts only matter for the views KPI if one is picked up by Feed recommendations, which is a lottery ticket, not a plan.
- If a non-video format is tested, multi-photo (album) is the best-supported choice for a small page (highest views and shares in the Socialinsider data), ahead of single image and far ahead of links.
- The 40% of Meta payouts going to non-Reel formats shows that photos, text and Stories do earn large qualified-view volumes for some creators, but those are established, monetised accounts. It says nothing about a 500-follower page.
- The 2023-2024 AI-image boom shows the mechanism exists, but Meta's 2025-2026 originality and anti-spam push was aimed at exactly that content class, so 2024 results should not be assumed for 2026.

### Gaps
- No 2025-2026 study isolates the non-follower share of views by format for pages under 1,000 followers. Whether Feed recommends photo posts from tiny pages "at all" is unproven either way; own data (max 316 views) suggests it has not happened here yet.
- No Vietnamese-market format-reach dataset found.
- Hootsuite, Rival IQ, Later and Emplifi 2026 Facebook format-reach tables were not found or not opened; Emplifi's usable 2026 item is the Reels creative study in section 9.

## 3. Meme-style images and comic strips with recurring characters on Vietnamese Facebook

### Takeaway
Vietnam has well-documented character pages that grew on short image comics, but they grew over years in the 2014-2021 era of higher image reach, and one of their own creators called the niche saturated. I found no documented 2025-2026 case of a new Vietnamese page growing fast on image memes, so "family meme" images from the photorealistic characters are a cheap experiment, not an evidence-backed lever.

### Cited Findings
- Thỏ Bảy Màu launched in 2014 as short comic strips on Facebook and is credited with opening that trend in Vietnam; it reached about 4.3 million Facebook followers. Source: [Brands Vietnam](https://www.brandsvietnam.com/congdong/topic/343793-suc-manh-cua-community-trong-influencer-marketing-tu-case-study-lien-quan-mobile-x-tho-bay-mau)
- Its follower counts over time in the press: over 3.5 million at the end of 2021, 3.7 million after 8 years, 4.2 million in April 2023. Source: [Advertising Vietnam](https://advertisingvietnam.com/khach-hang-chi-duoc-feedback-cac-yeu-to-truyen-thong-con-cau-chuyen-do-chung-toi-quyet-dinh-l18669), [VOH](https://voh.com.vn/phim/tho-bay-mau-goi-von-de-san-xuat-hoat-hinh-dai-tap-btv198-456824.html), [Diễn đàn Doanh nghiệp](https://diendandoanhnghiep.vn/chuyen-tho-7-mau-di-goi-von-240459.html)
- Its creator Huỳnh Thái Ngọc said the fictional-character comic market in Vietnam had become saturated, with many pages appearing and many dying. Source: [Vietcetera](https://vietcetera.com/vn/cha-de-tho-bay-mau-dau-tien-dung-thoa-hiep)
- Én (comic page, founded 2018) had a little over 500,000 followers after about four years; its creator said the page gained life once it had one main character with its own world. Source: [Advertising Vietnam](https://advertisingvietnam.com/article/creator-en-toi-trung-thanh-voi-hinh-anh-mot-con-chim-ngoc-nghech-phi-logic-l19069)
- Điều Nhỏ Xíu Xiu (daily-life comics, founded 2017) passed 900,000 followers in under three years; Cám Chăm Chỉ grew on edited stills from an existing fairy-tale series. Source: [Brands Vietnam](https://www.brandsvietnam.com/congdong/topic/25542-Tong-hop-danh-sach-Community-Fanpage-duoc-gioi-tre-yeu-thich-2020)
- Vietcetera's list of popular Vietnamese humour pages includes several comic pages (for example Vàng Xám Comic) built on short funny dialogues with recurring characters. Source: [Vietcetera](https://vietcetera.com/vn/cuoi-la-ca-nguoi-voi-9-fanpage-giai-tri-hai-huoc-bac-nhat-tai-viet-nam)
- Vietnamese trade press in 2025-2026 treats memes mainly as a brand tactic (examples: Con Bò Cười, Oatside, Be) and distinguishes fast "trending memes" from slower "original memes" owned by a brand. Source: [Diễn đàn Doanh nghiệp](https://diendandoanhnghiep.vn/tiep-thi-hai-huoc-len-ngoi-10171340.html), [Advertising Vietnam](https://advertisingvietnam.com/article/meme-marketing-ugc-tu-noi-dung-de-cuoi-thanh-he-thong-lan-toa-co-ky-luat-p27249)
- In the AI-image page study, images of children were one of the most common themes (28 of 125 pages), next to houses, wood carvings and religious images. Source: [HKS Misinformation Review](https://misinforeview.hks.harvard.edu/?p=12878)
- AI content showing children is under hostile press scrutiny in late 2026 (reports on abusive AI child videos on Facebook and Meta's moderation). Source: [Futurism, 2026-10-07](https://futurism.com/artificial-intelligence/meta-ai-generated-videos-graphic-child-abuse.md)
- Vietnamese reporting in 2026 says Facebook's creator payouts in Vietnam favour original content and exclude re-up pages even when their engagement is large. Source: [VnReview](https://vnreview.vn/threads/den-duong-cung-facebook-moi-tra-tien-cho-nguoi-dung-viet.83324/latest)

### Inferences
- The Vietnamese precedents prove that recurring characters plus short relatable jokes can build very large followings from images, but over 3 to 8 years and mostly before Reels dominated Feed. They are not a benchmark for a 20-day window.
- A "relatable family meme" (one new still of Út with a one-line caption in the post text, or a 3 to 4 image album that tells a mini story) costs almost nothing if free image generation keeps the faces consistent. Expected result from section 2: about 50 to 300 views per post unless Feed recommends it. Worth 4 to 6 posts as a test, not a pillar.
- The owner's dislike of on-screen text applies to silent videos. For image posts the joke can live in the caption above the image, which avoids text inside the picture entirely. A 4-panel strip with speech bubbles is a different product and needs his approval.
- Stills cut from already posted videos would likely break the "no recycling" rule. New images are needed, so the practical question is whether a free tool can produce consistent stills of the five characters. That needs a hands-on test; I found no source for it.
- Tone risk: keep all child imagery clearly wholesome. AI child content is a sensitive category for both moderation and press in 2026.

### Gaps
- No documented 2025-2026 Vietnamese page that grew from zero on image memes or 4-panel comics, with numbers.
- No data on how Vietnamese audiences react to photorealistic AI family stills as memes (as opposed to drawn characters).

## 4. Photo-based Reels (slideshows, photo dumps with audio, single image with motion)

### Takeaway
Anything uploaded as video is a Reel and goes through the same ranking system, so a slideshow is eligible for the same non-follower distribution, but that system rewards watch time, completion and replays, which still images earn poorly. I found no data study comparing photo Reels with video Reels on Facebook, and the page's one low-motion test (the code-drawn cartoon, 245 plays, 5 s average watch) points the wrong way.

### Cited Findings
- Since mid-2025 all videos on Facebook publish as Reels and share one distribution system in Feed and the Reels tab. Source: [Meta for Creators](https://creators.facebook.com/blog/making-it-easier-to-create-videos-on-facebook), [Socialinsider](https://www.socialinsider.io/blog/facebook-reels-vs-instagram-reels/)
- Meta's published description of the Facebook Reels ranking system lists predicted outcomes such as watching more than 10 seconds, watching to completion, liking, sharing, following the creator and total watch duration, with signals such as how often other people left within 3 seconds and how many watched fully. No signal about "photo vs video" is listed. Source: [Meta Transparency, Facebook Reels AI system](https://transparency.meta.com/features/explaining-ranking/fb-reels/)
- Emplifi's 2026 study of brand Facebook Reels (10,110 Reels, 704 brand pages per press coverage): music-only Reels get about 12% more replays than speech Reels, and speech Reels have 3.3% lower reach but much better 10-second retention (+24.7%). Text overlays help music-based Reels (3 s +4%, 10 s +6.6%, 30 s +9.8%) and hurt speech-driven ones. Vertical video reaches 20.9% more than non-vertical. Source: [Emplifi](https://emplifi.io/resources/facebook-reels-data/), [TechJuice](https://www.techjuice.pk/?p=226042)
- How-to blogs say the Facebook Reels composer turns several selected photos into an automatic slideshow with music. Low-quality sources, no performance data. Source: [izoate](https://www.izoate.com/blog/how-to-make-a-slideshow-on-facebook-in-2026-best-way-to-create-photo-slideshows-with-music/)
- On Instagram (not Facebook), carousels match or beat Reels on views in several 2026 datasets, for example Dash Social reports 24% more views per post for carousels. Source: [Dash Social via GlobeNewswire](https://www.taiwannews.com.tw/en/news/6477629)

### Inferences
- A photo Reel is "cheaper" to make but not cheaper per view: it competes in the same ranking on watch metrics. Own data shows plays track completion almost perfectly (section 11), and stills hold attention worse than action.
- The format conflicts with two owner rules: his silent-comedy definition needs clear action sounds (a music slideshow has none), and slideshow jokes usually need on-screen text. A slideshow of frames from posted videos would also be recycling.
- If tested at all, the only variant that fits the rules is a 6 to 10 second "photo story" of 3 to 4 new images with a clear visual punchline and sound effects, posted as a Reel. Treat as one or two trial posts at most; the 24 Flow credits for a real 8 s clip are probably better spent.

### Gaps
- No 2025-2026 data on Facebook photo or slideshow Reels versus video Reels. No Meta statement on whether still-image Reels are treated differently.

## 5. Re-sharing own older Reels, revival of old Reels, remix features

### Takeaway
Re-sharing an existing Reel adds views to the original post, but only from the small audience that sees the share (followers, Story viewers), so it is worth a few dozen views, not thousands. There is real but unquantified evidence that old Reels can be picked up again by recommendations; nothing shows that a creator can trigger it.

### Cited Findings
- In Meta's Feed measurement, views and viewers of a reshare are attributed to the original post, the root of the reshare chain. Source: [Meta Transparency, Companion Guide](https://transparency.meta.com/reports/widely-viewed-content-report/companion-guide/)
- A Reel can be shared to a Story; the Story is available for 24 hours. Source: [Meta Transparency, Facebook Reels AI system](https://transparency.meta.com/features/explaining-ranking/fb-reels/), [ShortsFast](https://shortsfast.com/blog/how-long-do-reels-stay-on-facebook/)
- The Reels ranking system uses author-level history: how many of the same author's Reels a viewer watched, which authors' Reels they completed, and whether they kept watching after that author's Reel. Source: [Meta Transparency, Facebook Reels AI system](https://transparency.meta.com/features/explaining-ranking/fb-reels/)
- Meta deprioritises duplicative content and content with minor edits, and accounts that mainly post unoriginal content can become non-recommendable. The stated target is copying other creators. Source: [Meta Newsroom, March 2026](https://about.fb.com/news/2026/03/rewarding-original-creators/)
- Metricool's study material cites a team whose Christmas craft videos from the previous year became some of their most-viewed Facebook Reels without being republished. Source: [El Financiero (Costa Rica), reporting Metricool](https://www.elfinancierocr.com/tecnologia/facebook-consigue-mas-interacciones-pero-pierde/UOUT6NJ77BBKNIDZIXMDT7SI7E/story/)
- A practitioner reports Reels staying flat for 48 hours and then gaining 30,000 views on day four, and says Reels can keep being surfaced for 48 hours to several weeks. Anecdote, Instagram-centred. Source: [Lilach Bullock](https://www.lilachbullock.com/?p=119641)
- Facebook has offered a native Reels A/B test since November 2023 (up to four caption or thumbnail variants per Reel, winner picked on plays after a test window), and a Graph API for A/B tests on Page Reels was documented as updated in June 2026. Source: [Meta for Creators](https://creators.facebook.com/blog/helping-creators-test-content-and-earn-rewards?locale=en_US), [MediaPost](https://www.mediapost.com/publications/article/390765/meta-announces-tools-to-help-facebook-creators-tes.html), [Meta for Developers](https://developers.facebook.com/documentation/video-api/ab-testing)

### Inferences
- Because the ranking model uses same-author watch history, a new hit plausibly lifts the page's other Reels for the people who watched it. This is the one "revival" mechanism supported by a primary source, and it works through new hits, not through re-shares.
- Own data shows a delayed take-off: the top Reel was posted 6 December, but the page's biggest organic day was 11 December (22,491 organic 3-second views, versus 800 to 4,200 on 7 to 10 December). Ads were running on other Reels on 10 to 12 December, so the cause is ambiguous (late recommendation wave, ad halo, or both). Either way, judging a Reel at 24 hours can be wrong.
- Sharing each new Reel to the Page Story is free and automatable (the Windsor connector in this workspace exposes photo-story and video-story creation). Expected gain is small (section 6). Re-sharing old Reels as new feed posts is what the owner's no-recycling rule forbids, and it would also add little.
- Seasonal content can revive: a Tết-themed Reel may get a second life at the next Tết. Not relevant to the 20-day KPI but relevant to what is worth making in January (Tết 2027 is early February).

### Gaps
- No 2026 source found on Facebook "Remix" or "inspired by" features for Reels and their effect on reach. No quantified probability that an old Reel revives.
- Whether a Page's share of its own Reel to its Story is shown to non-followers: no source.

## 6. Facebook Stories for a Page with about 500 followers

### Takeaway
Story views count in the Page's Views, and Page Stories are public, but I found no evidence that Facebook recommends Page Stories to non-followers and no Facebook Story reach benchmark. Expect a handful to a few dozen views per Story at this size: harmless, nearly free, and immaterial to a 100,000-view target.

### Cited Findings
- Views is the metric for Stories too, counted as times on screen. Source: [Meta for Creators](https://creators.facebook.com/introducing-views-to-simplify-content?locale=en_US)
- Page-level Views and its follower and non-follower breakdowns include stories. Source: [Brandwatch help](https://social-media-management-help.brandwatch.com/hc/en-us/articles/31742512011549-Facebook-Views-Metric-Changes-in-Measure)
- Page Stories are generally public: anyone who can view the Page can view its active Stories. Source: [SocialBee](https://socialbee.com/blog/facebook-stories/)
- Stories are a paid format in Facebook Content Monetization, with watch time affecting payout. Source: [Meta for Creators, 2026-03-30](https://creators.facebook.com/blog/new-tips-to-help-you-earn-on-facebook-content-monetization)
- The nearest benchmark is for Instagram and large brands: Story reach rate around 2% of followers, against 12% for posts. Source: [Hootsuite](https://blog.hootsuite.com/instagram-metrics/')

### Inferences
- At 500 followers, a 2% to 10% Story reach means 10 to 50 viewers per Story. Daily Stories for 20 days would add roughly 200 to 1,000 views in total. They may still help followers notice a new Reel in its first hour, which is when early signals are gathered.
- Best use: an automatic Story for each new Reel (zero owner minutes). Do not spend Flow credits on Story-only content.

### Gaps
- No 2025-2026 Facebook Page Story reach benchmark by page size. No statement from Meta on Story distribution beyond followers.

## 7. Long-tail behaviour of Reels

### Takeaway
Most Reel views arrive in the first 1 to 3 days. The only quantified curves are for Instagram (about 30% of lifetime views on day one and about 65% within three days), and Meta's own remarks point to even more front-loading in 2026. On this page the tail is thin: without a new Reel the whole back catalogue produced 10 to 200 three-second views a day.

### Cited Findings
- Metricool 2026 (Instagram): Reels collect about 65% of their views and 61% of interactions in the first three days, and day one is about 30% of lifetime views. Source: [Influencer Marketing Hub, citing Metricool](https://www.influencermarketinghub.com/blog/instagram-reels-statistics), [Metricool press release](https://metricool.com/press-release-instagram-study-2026/)
- Socialinsider (Instagram only, 25.5 million Reels, 2025): average views are highest in the first five days (about 17,100), about 14,600 around day 10, and plateau near 8,000 by day 20, with a 45% drop after day 10. The page's sample description is internally inconsistent. Source: [Socialinsider](https://www.socialinsider.io/blog/how-long-does-it-take-for-reels-to-get-views/)
- Meta's CFO said on the Q3 2026 earnings call that almost 45% of recommended Instagram Reels are less than one day old, up more than 11 points from Q2, and that Facebook's newer recommendation architecture surfaces fresher content (no Facebook number given). Source: [Social Media Today, 2026-10-22](https://socialmediatoday.com/news/meta-offers-insights-on-individual-platform-growth/833807)
- Academic work on online video: daily views decay as a power law after the peak across all popularity levels, and early view counts predict later ones only with heavy-tailed errors. Source: [Springer, Artificial Life and Robotics 2025](https://link.springer.com/article/10.1007/s10015-025-01007-3), [Miotto et al., arXiv 1609.06399](https://arxiv.org/pdf/1609.06399)
- Third-party guides place the main distribution decision in the first 24 to 48 hours. Vendor content, not primary. Source: [ContentStudio](https://contentstudio.io/blog/facebook-reel-analytics)

### Inferences
- Own data: after the last Reel of 13 December, organic 3-second views fell to 197, 69, 27, 36, 10 and 101 on 14 to 19 December. With 11 Reels in the catalogue, the tail was worth about 70 views a day. Over 20 days the existing 23 Reels will contribute perhaps 1,000 to 5,000 views. The KPI must come from new Reels.
- Practical readout times: 24 hours for a first look, 72 hours for a verdict, with the caveat from section 5 that one Reel took off around day five.
- The fresher-content trend on Meta's recommendation systems means daily posting matters more than a year ago: each Reel's window is short, so a day without a new Reel is close to a zero day (own data agrees).

### Gaps
- No Facebook-specific lifetime curve (share of views at 24 h, 7 d, 30 d), and none for small pages. The Instagram curves are means dominated by large brand accounts.

## 8. Benchmarks: view distributions, follower growth, follow-per-view, zero-to-10k case studies

### Takeaway
There is no trustworthy public benchmark for a new, small, organic entertainment page. Brand benchmarks (about 23% follower growth per year) are irrelevant, and case studies of explosive growth are TikTok-centred, self-reported and survivor-biased. The page's own 23 days are the best baseline: about 0.4% to 0.6% of organic views turn into followers through all routes, and views per Reel are extremely skewed.

### Cited Findings
- Brand-page follower growth: Facebook pages with 1-5K followers grew 22.73% over 2025 (18.70% in 2024); all sizes averaged 23.20%. Source: [Socialinsider](https://www.socialinsider.io/social-media-benchmarks/facebook)
- Buffer (Instagram, not Facebook): weekly follower growth rises from 0.12% at 1 to 2 posts a week to 0.66% at 10 or more. Source: [Buffer](https://buffer.com/resources/how-often-post-social-media/)
- Skew is the norm in short video: on Kuaishou (248 million videos) attention is highly concentrated at the video level; on YouTube the bottom 90% of videos fit a log-normal and the top follows a power law. Source: [arXiv 2410.16058](https://arxiv.org/html/2410.16058v1), [Springer 2025](https://link.springer.com/article/10.1007/s10015-025-01007-3)
- Buffer on TikTok: median views per post stay roughly flat as accounts post more; the gain from posting more is mainly more chances at a breakout. Source: [Buffer](https://buffer.com/resources/how-often-post-social-media/)
- Meta's Reels system explicitly predicts "follow the creator", using signals such as past completed watches of that author and whether the viewer kept watching after the author's Reel. Source: [Meta Transparency](https://transparency.meta.com/features/explaining-ranking/fb-reels/)
- AI-content case, Facebook images (2023-2024): the Page "Life Nature" had about 9,400 followers, was renamed on 29 December 2023 and gained roughly 300,000 followers in one week of AI-image posting. The authors class many such pages as spam or scam, where follower growth may be inauthentic. Source: [HKS Misinformation Review](https://misinforeview.hks.harvard.edu/?p=12878)
- AI-content case, TikTok (mid-2025, self-reported): new accounts posting AI baby videos gained tens of thousands of followers and millions of views within days; one video passed 1 million views in under 24 hours. Source: [Substack, "Born to be viral"](https://tracysachs.substack.com/p/born-to-be-viral)
- AI-content case, vendor claim: AI character accounts reached over 100 million views across platforms in 21 days; one gained over 350,000 TikTok followers in a week. Self-reported by the tool vendor. Source: [Medium](https://medium.com/@renzo7/the-first-native-ai-influencer-just-hit-one-million-fans-guess-who-an-ai-grandma-f888bf266b62)
- Generic 2026 playbook: 10,000 Facebook followers in 6 to 12 months for active pages that also spend $200 to $1,000 a month on ads. Low-quality blog, but it shows what ordinary advice considers normal. Source: [unil.ink](https://unil.ink/blog/how-to-grow-facebook-page-2026)
- Forum anecdotes in 2026: "2k followers in a week" from short Reels; "3 to 4 Reels daily for 2 to 3 months" to grow a page. Unverifiable. Source: [BlackHatWorld](https://www.blackhatworld.com/posts/21242203/), [BlackHatWorld](https://www.blackhatworld.com/posts/21231306/)
- Rule-of-thumb view ranges for small Instagram accounts (views of 3 to 5 times the follower count is "good" under 1,000 followers) come from a single practitioner blog. Source: [Lilach Bullock](https://www.lilachbullock.com/good-number-of-views-instagram-reels/)

### Inferences
- Own data, distribution: 23 Reels, organic plays median 1,030, mean 6,241. The top Reel is 51% of all organic plays and the top five are 85%. Six of 23 passed 6,000 organic plays and three passed 10,000. A "typical" Reel is the median, not the mean.
- Own data, conversion through all routes: 538 follows on about 146,000 organic plays is 0.37%. In the week of 20 to 26 December it was about 28 follows a day on 4,500 plays a day, 0.62% (manual invites included). Reel-attributed 24-hour follows alone are 0.17% of first plays.
- So +100,000 views implies roughly 370 to 620 new followers at current conversion. The two halves of the 20-day KPI are consistent only at the upper end: +500 followers needs either about 135,000 views at 0.37% or sustained 0.5% conversion. Ads plays convert at close to zero, so only organic views count here.
- The 3-month goal: 10,000 followers by early March means about +9,500 in 68 days, 140 a day against 22 a day so far (six times faster). At 0.37% to 0.62% it needs 1.5 to 2.6 million more organic views, 22,000 to 38,000 a day against 4,500 a day in the best recent week. That requires several hits at or above the size of the top Reel, not just steady posting.
- A defensible 90-days-from-launch range if the current regime holds with 1 to 2 Reels a day: about 100 more Reels times a mean of 3,400 to 6,200 gives +340,000 to +620,000 views and roughly 1,500 to 3,500 followers in total, with a small chance of far more if a 200,000+ hit lands. Wide uncertainty; n is 23.
- Follow-per-view norms: I found no reliable public benchmark. The page's own 0.17% (attributed) and 0.4% to 0.6% (all routes) are the reference; the best three Reels reached 0.3% to 0.36% attributed.

### Gaps
- No documented 2025-2026 case of a Facebook Page going from zero to 10,000 followers organically with full posting logs. No case for an AI family-comedy page on Facebook. Everything found is anecdote, TikTok, or possibly inauthentic.
- No public distribution of views per Reel for small Facebook pages (median, mean, share that go 10x).

## 9. Posting volume versus results, and very short Reels

### Takeaway
Available evidence (Instagram and TikTok, correlational) says posting more does not reduce per-post reach and mostly buys more chances at a hit, so total views scale roughly with Reel count as long as quality holds. For clips under about 7 seconds, seamless loops raise replays and reach in brand data, and since replays count as views, short loops are the cheapest views this page can make.

### Cited Findings
- Buffer (Instagram): versus 1 to 2 posts a week, median reach per post is about 12% higher at 3 to 5, 18% higher at 6 to 9, and 24% higher at 10 or more posts a week. Correlational; sample size not stated on the page. Source: [Buffer](https://buffer.com/resources/how-often-post-social-media/)
- Buffer (TikTok): views per post up to 17% higher at 2 to 5 posts a week, 29% at 6 to 10, 34% at 11 or more, with median views roughly flat and the benefit described as more shots at a breakout. Source: [Buffer](https://buffer.com/resources/how-often-post-social-media/)
- Buffer has no Facebook frequency data of its own; its "1 to 2 posts a day" advice for Facebook rests on an older HubSpot study. Source: [Buffer](https://buffer.com/resources/how-often-post-social-media/)
- Buffer consistency study (100,000+ users, 26 weeks): accounts that posted in most weeks got about five times the engagement per post of inconsistent ones; the effect plateaued after about 20 weeks. Correlational. Source: [Buffer](https://buffer.com/resources/consistent-posting-study/?edition=starter)
- Market level, 2026: brands posted 14% less on Facebook and saw 19% more views per post, while on TikTok they posted 37% more and saw 48% fewer views per post. Not causal, and the Facebook metric definition changed. Source: [PPC Land](https://ppc.land/brands-posted-37-more-on-tiktok-and-got-48-fewer-views-per-post/)
- The AI-image pages studied by Stanford and Georgetown posted at high frequency, in line with Meta's own advice to creators that frequent posting helps algorithmic pickup, as the authors describe it. Source: [UPI, authors' article](https://www.upi.com/Voices/2024/04/24/artificial-intelligence-generated-images-social-media/6141713964302/)
- Emplifi 2026, brand Facebook Reels: for micro-length videos up to 7 seconds, seamless loops raised replay rate 18.7%, reach 23.6% and engagement rate 16.1%; the benefit fades as videos get longer. A replay is counted when any segment is watched more than once. Source: [Emplifi](https://emplifi.io/resources/facebook-reels-data/)
- Same study: speech in the first 3 seconds lifts retention (3 s +11.7%, 10 s +24.7%) but speech Reels reach 3.3% less; a person on screen in the first 3 seconds lifts 3 s retention 3.6% and 10 s retention 10.1%. Source: [Emplifi](https://emplifi.io/resources/facebook-reels-data/)
- Meta's ranking system separately predicts "watch more than 10 seconds" and "watch to completion", and uses reel length as a signal. Source: [Meta Transparency](https://transparency.meta.com/features/explaining-ranking/fb-reels/)
- For monetisation only (not distribution): views under 5 seconds, repeat views, and content under 10 seconds do not count as qualified views. Source: [Meta for Creators, 2026-03-30](https://creators.facebook.com/blog/new-tips-to-help-you-earn-on-facebook-content-monetization)

### Inferences
- Own data on same-day double posting is mixed: across six days with two or more Reels, the later Reel did better three times and worse three times. No sign of cannibalisation at two a day, and no proof against it. With views per Reel this skewed, doubling Reel count should roughly double expected views, but the median outcome improves more slowly than the mean (section 10).
- For 8-second Flow clips: design the last frame to flow back into the first (loop), because replays add views directly and loops correlate with reach in the only Facebook data available. An 8 s clip cannot pass the "more than 10 seconds" prediction on a single watch, so a loop or a second watch is how it earns that signal.
- The 10-second monetisation floor is irrelevant now (the page is not monetised) but will matter later; it is a reason not to build the whole catalogue from sub-10-second clips.
- Quality floor matters more than count: own data shows Reels with under 15% completion never passed 1,400 plays. Forty weak clips at 300 plays each are worth 12,000 views.

### Gaps
- No causal evidence, and nothing Facebook-specific or small-page-specific, on whether doubling Reel count doubles views. No published plays-per-reach figures for sub-10-second Facebook Reels.

## 10. Expectation setting: how many Reels for a good chance of 100,000 views in 20 days

### Takeaway
On the page's own distribution, 100,000 views in 20 days is roughly a coin flip at 25 to 30 Reels, and it depends almost entirely on landing at least one Reel above about 20,000 plays. Counting on the full history (including the 73,000 hit) gives 60% to 85% at 20 to 30 Reels; counting on the recent regime gives 10% to 50%. About 40 Reels of historical quality gives better than 80% under every model I ran, but the new 8-second silent format has no track record at all.

### Cited Findings
- Heavy-tailed popularity is the documented norm for online video: log-normal body with a power-law top on YouTube, strong concentration on Kuaishou, heavy-tailed growth even conditional on early views. Source: [Springer 2025](https://link.springer.com/article/10.1007/s10015-025-01007-3), [arXiv 2410.16058](https://arxiv.org/html/2410.16058v1), [arXiv 1609.06399](https://arxiv.org/pdf/1609.06399)
- Buffer's TikTok analysis describes the same thing in practice: typical views stay flat, more posts mean more chances at an outlier. Source: [Buffer](https://buffer.com/resources/how-often-post-social-media/)
- Page data used below (23 Reels, organic plays per Reel, daily views and follows). Source: project file `00_boi_canh.md` in this folder.

### Inferences
All figures are my calculations on the page's 23 organic play counts (bootstrap resampling with 200,000 draws, and a log-normal fit). They assume new Reels are independent draws from the past distribution, which is the main weakness.

- Shape of the distribution: median 1,030, mean 6,241, top Reel 51% of the total. Without the top Reel the mean is 3,215. For the 12 Reels since 20 December: median 1,200, mean 3,417. Log-normal fit: sigma about 1.4 to 1.5 in natural-log units, which means the 90th percentile Reel is about 6 to 7 times the median.
- At the median, 100,000 views would need about 97 Reels. At the mean of the full history, 16. That gap is the whole story: the outcome is decided by whether a hit occurs.
- Probability of at least 100,000 organic views from N new Reels:

| Model | N=20 | N=25 | N=30 | N=40 | N=60 |
|---|---|---|---|---|---|
| Bootstrap, all 23 Reels (hit included) | 60% | 74% | 85% | 97% | ~100% |
| Bootstrap, without the top Reel | 7% | 21% | 42% | 82% | ~100% |
| Bootstrap, last 12 Reels only (since 20 Dec) | 10% | 28% | 51% | 86% | ~100% |
| Log-normal fit, all 23 | 35% | 56% | 75% | 96% | ~100% |
| Log-normal fit, last 12 | 14% | 27% | 45% | 80% | ~100% |

- Middle 50% of total views (bootstrap): for 25 Reels, 97,000 to 204,000 on the full history but 66,000 to 102,000 on the recent regime; for 30 Reels, 127,000 to 237,000 versus 82,000 to 121,000.
- Chance of at least one top-Reel-sized hit if the true rate is 1 in 23: 59% in 20 Reels, 74% in 30, 83% in 40. Chance of at least one Reel above about 14,000 plays if the rate is 3 in 23: 94% in 20 Reels.
- Planned supply: 5 finished dialogue Reels plus Flow clips. Fifty credits a day buys two 8-second Omni clips (48 credits), so the ceiling is about 40 silent clips in 20 days and a realistic count after failed generations and owner review is 15 to 30. That gives 20 to 35 Reels in total, which sits in the 25% to 85% band above depending on the model.
- Reasons the real odds may be lower: the strong early results (3 of the first 4 Reels above 7,000) may reflect a new-page boost or fresher ideas; the recent regime is weaker; the silent 8-second format is untested (the only non-dialogue precedents, the cartoon and the puzzle, did badly); the two newest Reels are under 48 hours old and drag the recent sample down slightly.
- Reasons they may be higher: views include replays, and 8-second loops can earn more plays per viewer than 24 to 30 second dialogue Reels; daily posting reduces zero days; the tail from 20 to 35 new Reels plus the old catalogue adds a few thousand views.
- Honest three-case range for 29 December to 17 January, 25 to 35 Reels: weak case (silent clips land at 300 to 800 plays, no hit) 20,000 to 45,000 views and 80 to 250 follows; base case (recent regime continues) 65,000 to 120,000 views and 250 to 600 follows; strong case (one Reel above 50,000) 150,000 to 250,000 views and 500 to 1,200 follows.
- Planning implication: maximise the number of independent, genuinely different "shots" that clear a quality floor, rather than polishing a few. Varied premises raise the chance that one draws from the top of the distribution; a series of near-identical episodes behaves like correlated draws (the "Út tricks Anh Hai" series decayed from 19,000 to under 2,000).

### Gaps
- With 23 data points and one extreme value, the tail probability is very poorly estimated; the true hit rate could plausibly be anywhere from 1 in 60 to 1 in 10.
- No data yet for the silent 8-second format. The first 3 to 5 clips should be used to re-estimate everything in this section.

## 11. Experiment design for a tiny page

### Takeaway
Plays are too noisy to compare formats with a handful of posts: with this page's variance, about 12 posts per arm are needed to detect a 5-fold difference and about 65 to detect a 2-fold one. Compare arms on rate metrics instead. On this page, average watch time and completion rate rank Reels almost exactly as final plays do, so they are the working early indicators.

### Cited Findings
- Meta's ranking system for Facebook Reels predicts watching past 10 seconds, completion, likes, shares, follows and watch duration; inputs include how often others left within 3 seconds, how many watched fully, total shares, and same-author history. Source: [Meta Transparency](https://transparency.meta.com/features/explaining-ranking/fb-reels/)
- Meta's creator tips say to grow qualified views and watch time, experiment with length, and avoid engagement bait unless the payoff is real. Source: [Meta for Creators, 2026-03-30](https://creators.facebook.com/blog/new-tips-to-help-you-earn-on-facebook-content-monetization)
- Facebook's native Reels A/B test compares up to four captions or thumbnails on one Reel and picks the winner on plays. Source: [Meta for Creators](https://creators.facebook.com/blog/helping-creators-test-content-and-earn-rewards?locale=en_US), [MediaPost](https://www.mediapost.com/publications/article/390765/meta-announces-tools-to-help-facebook-creators-tes.html)
- A Graph API for A/B tests on Page Reels and videos exists (documentation updated June 2026). Source: [Meta for Developers](https://developers.facebook.com/documentation/video-api/ab-testing)
- Emplifi's Reels study measures creative effects on 3-second, 10-second and 30-second retention, replay rate, reach and engagement, which is a usable metric set. Source: [Emplifi](https://emplifi.io/resources/facebook-reels-data/)
- Instagram data puts about 65% of views within three days, which supports a 72-hour readout. Source: [Influencer Marketing Hub, citing Metricool](https://www.influencermarketinghub.com/blog/instagram-reels-statistics)

### Inferences
- Own data, which metric tracks reach (21 organic-dominated Reels; rank correlation with organic plays): average watch time 0.97, share of the video watched 0.97, completion rate 0.95, comments 0.44, shares 0.14.
- Own data, thresholds: completion under 15% gave 245 to 1,327 plays (9 Reels, median 483); 15% to 25% gave 566 to 1,811; 25% to 35% gave 1,800 to 6,843; 35% and above gave 7,738 to 72,822 (4 Reels, median about 17,000). By average watch time on 24 to 30 second Reels: under 11 s, at most about 1,000 plays; 15 s and above, 1,800 to 72,800.
- Caveats on those correlations: they use final metrics, not first-hour metrics, and are correlations within one page. They do not prove that watch time causes reach, though Meta's own description of the system says it is an input. Shares may be polluted by the owner's manual shares to groups, which would explain why shares do not track plays here.
- Sample-size arithmetic (two arms, 80% power, 5% two-sided, log-plays standard deviation 1.4 to 1.5): about 62 to 70 posts per arm to detect a 2-fold difference in typical plays, 25 to 28 for 3-fold, 12 to 13 for 5-fold, 6 for 10-fold. With 3 to 5 posts per arm, plays can only reveal order-of-magnitude effects.
- Recommended design:
  1. One variable per test (format, or hook, or length). Keep constant: posting time (20:00), characters and setting, caption style, length band, and the audio approach.
  2. Interleave arms (A, B, A, B) instead of running blocks, so that page-level drift and day-of-week effects hit both arms.
  3. Minimum 4 posts per arm, preferably 5 to 6, before any conclusion. Fewer than that only supports "kill" decisions for clear failures.
  4. Primary readout at 72 hours: share of video watched (average watch time divided by length) and completion rate. Secondary: 3-second view rate (3-second views divided by plays), replays per first play, follows per 1,000 first plays. Plays are reported but not used to pick winners unless the gap is 5-fold or more.
  5. Compare length-sensitive metrics only within the same length band. An 8-second clip will show far higher completion than a 30-second one, so for silent clips track loops (plays per viewer) and 3-second rate, and build a separate baseline from the first 3 to 5 clips.
  6. Write decision rules before posting. Example from own data for 24 to 30 second Reels: under 15% completion at 24 hours is a miss; over 35% is a candidate hit worth following with a same-premise sequel.
  7. For hooks specifically, the native A/B tool can only vary caption and thumbnail. It cannot test different openings of the video. Whether the Windsor connector can start such a test is unknown.
  8. Format arms worth running in this window, in order of evidence: (a) 8-second silent loop Reels versus the 16 to 21 second dialogue Reels already scheduled; (b) multi-photo "mini story" posts versus single-image meme posts, 4 each, read on views and follower-versus-non-follower split; (c) an automatic Story per new Reel versus none, read on first-hour views of the Reel.
- First-hour predictors (3-second rate, shares per reach in the first hours) are widely recommended by vendors, but I found no primary source or dataset that validates specific first-hour thresholds. Treat any threshold as something to learn from this page's own next 10 Reels.

### Gaps
- Hour-by-hour data for this page was not available to me, so I could not test how early the watch metrics stabilise. Pulling 1-hour, 6-hour and 24-hour snapshots for the next Reels would close this.
- No published, validated early-signal thresholds for Facebook Reels on small pages.

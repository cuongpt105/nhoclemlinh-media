# 07. Policy, trust and account-safety risks for an AI-generated family page (state: 2026-12-28)

Researcher notes for the report writer. Scope: rules and risks that can cut organic distribution or remove content for "Nhóc Lém Lỉnh", plus a must / should / avoid list. This reports what the rules say and is not legal advice.

File note: this file was assigned to `nhoclemlinh-media/research_notes/...`; that folder was moved to `nghien-cuu-goc/research_notes/...` while the research was running, so it is saved here. A sibling file `07b_chinh_sach_va_rui_ro.md` covers the same topic and was used for the final plan. This file was researched independently; where the two differ it is said in the Gaps.

Reading guide:
- "Primary" = Meta, Google or a legal text read directly. "Secondary" = press or a blog reporting the primary text. Several Meta primary pages could not be opened (permission prompt with nobody to answer), so the most important December 2026 rules are cited from several agreeing secondary reports. Blocked pages are listed in the Gaps of each section.
- Every "Inference" is mine, not a source's.
- KPI link in one line: the page has about 497 followers and got about 146,000 organic plays, so almost all views come from recommendations to non-followers. Anything that makes a Reel or the Page "not recommendable" is a direct KPI failure, far larger than any small effect of a label.

## 1. Meta's rules on labelling AI content: when to disclose, what counts, penalties, and whether the label costs reach

### Takeaway
Since 2 December 2026 Meta makes unlabelled realistic AI content ineligible for recommendations on Facebook and Instagram, can extend that to the whole Page after repeated cases, and has a separate Page-level label ("AI-generated Page") for Pages that regularly feature an AI-generated person. This page fits both rules exactly: photorealistic video, realistic voices, a recurring AI cast, and most Reels unlabelled. Meta states the label itself does not reduce distribution, and the one independent measurement found (Instagram only) saw no reach penalty.

### Cited Findings
Baseline rule (2024, still the foundation):
- Feb 2024: Meta said it labels images when it detects industry-standard AI indicators, and added a way for people to disclose AI-generated video or audio so Meta can label it, because video and audio signals were not yet detectable at scale. [Meta Newsroom, 6 Feb 2024](https://about.fb.com/news/2024/02/labeling-ai-generated-images-on-facebook-instagram-and-threads/?frame=0)
- 2024: Meta's policy requires users who post photorealistic AI video or realistic-sounding audio to tell Meta. [TechCrunch, Feb 2024](https://techcrunch.com/?p=2660923)
- 2024: the label was renamed from "Made with AI" to "AI info"; for content only edited by AI the label moved into the post menu, while content detected as AI-generated keeps the visible label, and Meta shows whether the label came from industry signals or self-disclosure. [Meta Newsroom, Apr 2024, updated](https://about.fb.com/news/2024/04/metas-approach-to-labeling-ai-generated-content/) and [TechCrunch](https://techcrunch.com/?p=2877344)
- Instagram's help text in 2024 warned that penalties may apply when required labels are missing. [Laptop Mag](https://www.laptopmag.com/ai/meta-ai-generated-image-labels-warning?rand=25963)

The 2 December 2026 update (Facebook and Instagram):
- Meta announced on 2 Dec 2026 that unlabelled realistic AI content, and in some cases the profiles and Pages posting it, become ineligible for recommendations on both apps; rollout started that day. [ElevenForum reproduction of Meta's text, search excerpt](https://www.elevenforum.com/t/instagram-and-facebook-will-exclude-unlabeled-realistic-ai-content-from-recommendations.51316/) and [TechCrunch, 2 Dec 2026](https://techcrunch.com/2026/12/02/instagram-cracks-down-on-undisclosed-realistic-ai-generated-content/)
- The test Meta gives: content needs a label if a person could reasonably mistake it for a real photo, video or audio recording. Realistic AI images were added to the existing duty for photorealistic video and realistic-sounding audio. [Let's Data Science, Dec 2026](https://letsdatascience.com/news/instagram-limits-recommendations-for-unlabeled-realistic-ai-9f9c209a) and [Relevant Audience, Dec 2026](https://www.relevantaudience.com/meta/facebook-instagram-unlabelled-ai-content-recommendations/)
- Exempt: clearly stylised content such as cartoons or animation, and content with only minor AI edits. AI-written captions or scripts are not covered. [Relevant Audience](https://www.relevantaudience.com/meta/facebook-instagram-unlabelled-ai-content-recommendations/) and [Kompozy how-to](https://kompozy.io/how-to/label-ai-content-instagram-facebook)
- Post-level consequence: the unlabelled post loses recommendation eligibility (it is not removed) until it is labelled. Reports describe this as no longer being shown to non-followers in recommendation surfaces. [TechCrunch](https://techcrunch.com/2026/12/02/instagram-cracks-down-on-undisclosed-realistic-ai-generated-content/) and [Let's Data Science](https://letsdatascience.com/news/instagram-limits-recommendations-for-unlabeled-realistic-ai-9f9c209a)
- Account-level consequence: if a creator repeatedly shares such content, the whole profile or Page and all its content may become ineligible. Meta did not say how many cases count as "repeatedly". [Relevant Audience](https://www.relevantaudience.com/meta/facebook-instagram-unlabelled-ai-content-recommendations/) and [Legit.ng, Dec 2026](https://legit.ng/business-economy/technology/1746437-facebook-announces-rules-affect-content-creators-businesses)
- Notification and repair: creators are notified when content, a profile or a Page becomes ineligible; adding the label restores eligibility; a review can be requested if Meta was wrong; creators can check their recommendation status at any time. [Relevant Audience](https://www.relevantaudience.com/meta/facebook-instagram-unlabelled-ai-content-recommendations/) and [Social Media Today, 2 Dec 2026](https://socialmediatoday.com/news/facebook-expands-ai-disclosures/876232)
- Facebook upload control: the Reel composer has an "Add AI label" toggle for AI-created or AI-edited content. [Wccftech, 3 Dec 2026](https://wccftech.com/instagram-declares-war-on-undisclosed-ai-generated-content-will-restrict-the-reach-of-posts-and-repeat-offenders/)

The Page-level label ("AI-generated Page"), also 2 Dec 2026:
- Facebook replaced the earlier "AI creator" label with "AI-generated Page" for Pages that regularly post content featuring an AI-generated person, and limits the reach of such Pages if they do not add it. [ElevenForum excerpt of Meta's text](https://www.elevenforum.com/t/instagram-and-facebook-will-exclude-unlabeled-realistic-ai-content-from-recommendations.51316/) and [Social Media Today](https://socialmediatoday.com/news/facebook-expands-ai-disclosures/876232)
- How it works per the Facebook post as reported: added by editing the Page; shows on the Page and beside its content unless that content already carries an AI label; profiles (including professional mode) cannot add it; creators who merely use AI tools without regularly featuring an AI-generated person do not need it. [Relevant Audience](https://www.relevantaudience.com/meta/facebook-instagram-unlabelled-ai-content-recommendations/)
- Pages that add it proactively see no change to reach; Pages Meta identifies without it may see reduced distribution and lose recommendation eligibility, are notified, and can restore eligibility by adding the label or requesting review. [TechCrunch](https://techcrunch.com/2026/12/02/instagram-cracks-down-on-undisclosed-realistic-ai-generated-content/) and [Relevant Audience](https://www.relevantaudience.com/meta/facebook-instagram-unlabelled-ai-content-recommendations/)
- Meta's stated reason: its test of the "AI creator" label showed people dislike finding a Page that seems to feature a real person and learning later that the person is AI-generated. [Relevant Audience](https://www.relevantaudience.com/meta/facebook-instagram-unlabelled-ai-content-recommendations/)
- Precedent on Instagram, 31 Aug 2026 (primary): the "AI creator" label became "AI-generated profile"; unlabelled profiles featuring an AI-generated person get limited reach; proactive labelling brings no reach change; two ways back are adding the label or appealing. [Instagram for Creators, 31 Aug 2026](https://creators.instagram.com/blog/ai-generated-profile-label) and [TechCrunch, 31 Aug 2026](https://techcrunch.com/2026/08/31/instagram-puts-new-limits-on-undisclosed-ai-profiles/)

Does the label reduce distribution?
- Meta's position (Dec 2026): labels are informational and do not affect distribution; Facebook does not penalise content for carrying one. [TechCrunch](https://techcrunch.com/2026/12/02/instagram-cracks-down-on-undisclosed-realistic-ai-generated-content/) and [Relevant Audience](https://www.relevantaudience.com/meta/facebook-instagram-unlabelled-ai-content-recommendations/)
- Independent measurement: Fanpage Karma compared labelled and unlabelled posts inside the same accounts across 1,122,309 Instagram posts (19 Oct to 15 Nov 2026). Median difference in reach per follower: 0.00 points for images (710 accounts), +0.23 for Reels (426 accounts), 0.00 for carousels (538 accounts); no statistically significant disadvantage in any format. Instagram only, reach only, Facebook not covered. [Fanpage Karma](https://www.fanpagekarma.com/insights/ai-generated-instagram-posts-study/)
- Viewer-side effect (lab, not platform data): two online experiments with almost 700 participants at Copenhagen Business School found lower engagement intent when identical posts were labelled AI-generated, strongest for emotional content (about 46 points lower emotional engagement for "AI-generated", about 24 for "AI-enhanced"). Published in Electronic Markets; press release dated 3 Aug 2026. [CBS](https://www.cbs.dk/en/articles/ai-labels-reduce-social-media-engagement)
- Anecdote from TikTok: in an a16z partner's experiment, 8 of 20 videos of an AI character were auto-labelled as AI and the author saw no visible effect on performance or comments. [a16z, 18 Aug 2026](https://a16z.com/your-favorite-creator-isnt-real-does-it-matter/)

### Inferences
- This page is inside every definition: photorealistic video (viewers take the family for real), realistic synthetic voices, and a recurring AI-generated cast. Both the per-Reel label and the Page label apply. A hashtag #VideoAI in the caption is not the platform label and nothing found says Meta treats a hashtag as disclosure.
- With 23 Reels posted and most unlabelled, the page is exposed to the "repeatedly" clause. The page launched on 6 Dec, four days after enforcement began, so its whole history falls under the new regime.
- Expected KPI effect of labelling: Meta says zero reach change, and the only field measurement agrees. The lab study suggests some viewers engage less once they see a label, so a small drop in reactions is possible, but that is minor next to losing recommendations, which supply nearly all of this page's views.
- The recent collapse to 245 to 282 plays on the 27 and 28 Dec Reels cannot be attributed to a penalty from the data in hand (the context brief shows weak completion on those clips). It is still worth two minutes to check whether Meta has already sent a "reach limited" notification, because that would change the diagnosis of the last week.
- Adding the Page label is a change to how the Page presents itself, so under the owner's rule 11 it needs the owner's approval. It is the single highest-value decision in this file.

### Gaps
- Could not open the two primary posts: https://creators.facebook.com/blog/evolving-our-approach-to-labeling-ai-generated-content and https://creators.instagram.com/blog/evolving-our-approach-to-labeling-ai-generated-content (permission prompt, no one to answer). ElevenForum's copy refused automated access. Exact wording, the menu path for the Page label, and the exact place to check "recommendation status" are therefore unverified; secondary reports point to Support home, Professional dashboard and Page Status in general terms.
- Meta has not published the threshold for "repeatedly", the size of the reach limit for an unlabelled AI Page, or review turnaround times.
- No independent measurement of label effect on Facebook Reels was found (the Fanpage Karma study is Instagram only).
- Whether a family with a toddler counts as "featuring an AI-generated person" was not addressed in any source, but nothing limits the rule to adult influencers.

## 2. Automatic detection: C2PA, IPTC, SynthID, re-encoding, and labelling through the Graph API

### Takeaway
Meta's automatic labelling relies on C2PA and IPTC metadata plus its own detection, not on Google's SynthID, and metadata normally does not survive re-encoding, so the page cannot count on Meta to label Flow, Higgsfield or Seedance clips by itself. The label has to be set deliberately. For API publishing, Graph API v27 (4 Nov 2026) added an `is_ai_generated` Boolean on the post-edit endpoints, which gives a documented "publish, then edit the post to add the disclosure" route that also works for back-labelling old Reels.

### Cited Findings
- Meta says it uses industry-standard signals (C2PA and IPTC) plus creator disclosure, and admits detection can miss AI content and can make mistakes. [Digital Trends, 2 Dec 2026](https://www.digitaltrends.com/social-media/instagram-unlabeled-ai-posts-recommendations/) and [Neoteo, Dec 2026](https://www.neoteo.com/en/how-metas-ai-labels-affect-reach-on-instagram-and-facebook)
- Since Dec 2026 Instagram and the Edits app warn creators before publishing when an uploaded file contains industry-standard AI signals. [TechCrunch](https://techcrunch.com/2026/12/02/instagram-cracks-down-on-undisclosed-realistic-ai-generated-content/)
- Meta is not using Google's SynthID; it uses its own watermark for Meta-made media. Google's and Meta's detectors do not read each other's marks. [EBU Spotlight](https://spotlight.ebu.ch/p/ai-detection-tools-google-openai-meta-tiktok-nvidia) and [Cybernews](https://cybernews.com/ai-news/google-meta-ai-detectors-blind-to-each-other/)
- Google Flow: every output from Veo, Omni or Nano Banana carries an invisible SynthID watermark; a visible watermark is applied automatically for users in Vietnam (also India and South Korea) unless they are on the top Ultra plan; the help page does not mention C2PA. [Google Flow Help, retrieved 26 Dec 2026](https://support.google.com/flow/answer/16353333?hl=en)
- Google and OpenAI plan to mark content with both SynthID and Content Credentials, and Google is adding C2PA to more of its apps. [heise](https://heise.de/-11302400)
- Re-encoding: C2PA manifests are signed metadata and are lost by a screenshot or re-encode; SynthID sits in the pixels and audio and is built to survive, though heavy compression or editing can weaken detection. [PPC Land explainer](https://ppc.land/explaining-synthid/) and [EBU Spotlight](https://spotlight.ebu.ch/p/ai-detection-tools-google-openai-meta-tiktok-nvidia)
- Meta's own engineers have said metadata tags can be lost when a video is edited or re-encoded. [Social Media Today on Meta's invisible watermarking](https://www.socialmediatoday.com/news/meta-outlines-invisible-watermarking-ai-generated-content/804700/)
- An independent test (Indicator, March 2026, summarised by IPTC) found platform labelling still patchy; Instagram appeared to read the IPTC DigitalSourceType field but not C2PA manifests. This partly conflicts with Meta's statement that it reads C2PA. [IPTC summary](https://iptc.org/?p=9040)
- Graph API v27.0 (primary, 4 Nov 2026): `POST /{post-id}` and `POST /{page-post-id}` accept an optional Boolean `is_ai_generated`; true adds the AI self-disclosure, false clears it, omitted keeps the current value; not available on older API versions. [Meta developer blog](https://developers.facebook.com/blog/post/2026/11/04/introducing-graph-api-v27-and-marketing-api-v27/) and [Graph API v27 changelog](https://developers.facebook.com/documentation/development/graph-api/changelog/version27.0)
- Reels Publishing API guide (primary, updated 30 Jul 2026): the finish phase of `/{page-id}/video_reels` lists `video_id`, `upload_phase`, `video_state`, `description`, `title`, `place`, `privacy`; the guide shows no AI disclosure parameter. Limits: 30 API-published Reels per 24 hours; 9:16; 1080x1920 recommended, 540x960 minimum; 24 to 60 fps; 3 to 90 seconds. [Meta developers](https://developers.facebook.com/documentation/video-api/guides/reels-publishing)
- A secondary analysis reads the v27 change as edit-only and Page-only, and notes that clearing your own flag is not documented to remove a label Meta applied from detection. [Kompozy, 3 Dec 2026](https://kompozy.io/news/facebook-ai-content-disclosure-api)
- Third-party publishers already expose a create-time flag: bundle.social documents an `isAiGenerated` field that adds Facebook's AI disclosure for Reels. [bundle.social API docs](https://info.bundle.social/api-reference/platforms/facebook.md)
- Unverified claim: a feature request on another tool says the Graph API accepts `video_labels: ["LABELED_AI_GENERATED"]` on the video endpoint. Not found in Meta's docs. [Zernio feature request](https://zernio.featurebase.app/p/feature-request-ai-generated-content-disclosure-for-facebook-and-pinterest)
- Instagram's publishing API, by contrast, accepts `is_ai_generated` at container creation. [Instagram Platform changelog](https://developers.facebook.com/documentation/instagram-platform/changelog)

### Inferences
- The 16 to 21 second trims made with ffmpeg have very likely dropped any C2PA or IPTC metadata the source files carried, so no automatic "AI info" label should be expected on them. That makes the manual label more important, not less.
- Because Meta also runs its own detection and can flag unlabelled realistic AI content after the fact, "no metadata" is not protection. It only means the page finds out by a reach-limited notice instead of a pre-publish prompt.
- Practical routes to label a Reel posted through Windsor.ai: (a) if the connector's Reel or post-update action exposes an AI flag, set it; (b) otherwise call the v27 post-edit endpoint, which needs a Page access token and v27; (c) otherwise the owner or assistant turns on the label in the Facebook app or Meta Business Suite right after posting (seconds per Reel). Route (b) or (c) also back-labels the 23 existing Reels.
- Keeping the Flow sparkle watermark and the SynthID mark intact is consistent with Google's, Higgsfield's and Vietnamese rules (sections 5 and 6). Nothing in this file should be read as a reason to crop, blur or strip them.

### Gaps
- Difference from sibling note 07b: 07b reports that the Graph API reference page for `POST /{page-id}/video_reels` lists `is_ai_generated` at publish time and that developers send it on the finish request. I did not open that reference page; the publishing guide I read does not list it, and bundle.social's create-time field is consistent with 07b. Treat create-time support as likely but confirm on the reference page. The v27 post-edit parameter is confirmed from Meta's own blog and changelog either way.
- Not verified: whether Windsor.ai's `facebook_organic_create_reel` or `update_post` actions pass `is_ai_generated`, and which Graph API version Windsor calls.
- Could not open https://indicator.media/p/ai-labeling-is-still-very-much-a-work-in-progress (permission prompt), so there is no measured labelling rate for Veo video uploaded to Facebook.
- No source states whether Flow, Kling, Seedance or Higgsfield video files carry C2PA manifests that Facebook reads. Treat automatic labelling as unreliable.

## 3. Recommendation Guidelines and Content Distribution Guidelines: what makes a Reel or Page non-recommendable (originality, watermarks, engagement bait, low quality, "AI slop")

### Takeaway
Meta's 2025 and 2026 originality rules target reposted or lightly edited content from other creators, not AI as such; content the Page produces itself counts as original, including AI-made material. The live risks for this page are different: missing AI labels (section 1), visible third-party watermarks, low-resolution video, engagement-bait captions, and looking like a mass-produced spam account.

### Cited Findings
- 14 Jul 2025 (primary): Meta defined unoriginal content as repeatedly reusing another creator's work without credit or meaningful enhancement; repeat offenders lose monetisation for a period and get reduced distribution on everything they share; duplicates are demoted in favour of the original. Meta said it acted on about 500,000 accounts for spammy behaviour or fake engagement in the first half of 2025 and removed about 10 million impersonator profiles. [Facebook for Creators, 14 Jul 2025](https://creators.facebook.com/blog/combating-unoriginal-content) and [TechCrunch](https://techcrunch.com/2025/07/14/following-youtube-meta-announces-crackdown-on-unoriginal-facebook-content)
- Same post, best practices: avoid visible third-party watermarks and content visibly recycled from other apps; keep captions and hashtags relevant; simply stitching clips or adding your own watermark is not a meaningful enhancement. [Facebook for Creators](https://creators.facebook.com/blog/combating-unoriginal-content)
- 13 Mar 2026 (primary): content filmed or produced directly by the Page owner is original; re-uploads and low-value edits (borders, captions, speed changes), watch-along reactions and clip stitching are unoriginal and deprioritised; accounts that keep posting primarily unoriginal content may be made non-recommendable and demonetised; decisions can be appealed. Meta said views and watch time on original Reels roughly doubled in the second half of 2025 year on year. [Meta Newsroom, Mar 2026](https://about.fb.com/news/2026/03/rewarding-original-creators-on-facebook/)
- The March 2026 post does not mention AI-generated content, watermarks or mass production. [Meta Newsroom](https://about.fb.com/news/2026/03/rewarding-original-creators-on-facebook/)
- Meta's "limited originality" help article, as summarised by a secondary source reading it on 1 Oct 2026: flagged content cannot be monetised or recommended beyond followers, and a flagged Page usually faces a 90-day demonetisation that further cases can extend. [Sirency](https://www.sirency.com/blog/facebook-unoriginal-content)
- AI and originality: Facebook's Creator Fast Track accepts AI-generated material as long as it is original to the creator. [The Next Web](https://thenextweb.com/news/facebook-creator-fast-track)
- Meta did not announce a general "AI slop" rule in 2026: when Instagram enforced the AI-profile label, Engadget noted the app was not cracking down on other kinds of AI slop. [Engadget, Aug 2026](https://engadget.com/2246914/instagram-will-demote-ai-generated-influencers-if-they-dont-clearly-label-their-account/)
- Trade press reads the originality push as partly aimed at mass-produced AI content, following YouTube's "mass-produced and repetitive" clarification. This is commentary, not Meta's wording. [Search Engine Journal](https://www.searchenginejournal.com/meta-follows-youtube-in-crackdown-on-unoriginal-content/551096/) and [eMarketer](https://www.emarketer.com/content/meta-tightens-facebook-rules-favor-original-content-protect-creator-value)
- Watermarks from other apps: Instagram's head said Reels carrying logos from other apps are not recommended, while a creator's own logo is fine. Such Reels still reach followers. [Social Media Today](https://www.socialmediatoday.com/news/instagram-clarifies-including-your-own-logo-on-a-reel-is-ok/730852/)
- Low video quality: Instagram said blurry, low-resolution Reels and content visibly recycled from other apps are recommended less to non-followers. [Tubefilter, 2021](https://www.tubefilter.com/?p=155614)
- Engagement bait (primary guideline, undated page): posts that explicitly ask for votes, shares, comments, tags, likes or reactions for reasons other than a specific call to action get reduced distribution; exceptions include missing-person appeals, fundraising and petitions. [Meta Transparency Center](https://transparency.meta.com/features/approach-to-ranking/content-distribution-guidelines/engagement-bait/)
- Original 2017 announcement: individual posts are demoted, Pages that repeatedly use it see larger reach drops, and since 2019 bait spoken in a video's audio is demoted too. Five types: vote, react, share, tag and comment bait. [Meta Newsroom, Dec 2017, updated 2019](https://about.fb.com/news/2017/12/news-feed-fyi-figh) and [Search Engine Journal](https://searchenginejournal.com/facebook-demoting-engagement-bait/228071)
- Recommendation Guidelines (older summary): not recommended categories include clickbait, engagement bait, contests or giveaways, and unoriginal content largely repurposed from another source; updates from a non-recommendable account are not recommended either. [Social Media Today](https://www.socialmediatoday.com/news/facebook-provides-an-overview-of-content-that-it-looks-to-exclude-from-its/584442)
- Meta states it avoids recommending content that may be low-quality, objectionable, sensitive or inappropriate for younger viewers, and that low-quality content includes clickbait and engagement bait. [Meta Transparency Center](https://transparency.meta.com/enforcement/taking-action/lowering-distribution-of-problematic-content/)

### Inferences
- The page's own AI videos are "original" under Meta's definition, and the owner's no-recycling rule already matches the originality rules. Re-cutting old Reels into new posts would move toward "duplicative" territory.
- The Flow sparkle watermark is a visible third-party mark. Meta's guidance is written about recycled content from other apps (TikTok-style logos); no source says whether a generator's AI mark is treated the same way. This is ambiguous and should be handled as a test: watch whether the 30 Dec Flow clip gets a normal share of non-follower plays.
- Flow output at 720x1280 is above Meta's 540x960 minimum but below the recommended 1080x1920, so it is allowed but not ideal for quality signals.
- Looking like a content farm is the realistic "AI slop" exposure: many near-identical clips, templated captions, giveaway or follow-begging text. Varied ideas and one considered Reel a day are on the safe side.
- Risky Vietnamese caption patterns under the engagement-bait guideline: "Thả tim nếu...", "Tag ngay đứa bạn...", "Chia sẻ để...", "Bình luận số 1 để xem phần 2", "Ai đồng ý bấm like". Safer: a genuine question tied to the joke ("Nhà bạn ai là người hay bị Út bóc phốt nhất?"), since the guideline targets explicit requests for interaction, not questions.

### Gaps
- Could not open the Content Distribution Guidelines index (https://transparency.meta.com/features/approach-to-ranking/content-distribution-guidelines/), so the full 2026 list of demoted categories is not reproduced here. The engagement-bait page shows no change-log date.
- Did not read Facebook's own Recommendation Guidelines help page; the category list above is from an older secondary summary.
- No Meta text found that defines "mass-produced" or "AI slop" or sets a posting-frequency limit.
- The exact caption advice that follows "keep captions and hashtags relevant" in the July 2025 post was cut off in the excerpt available.

## 4. Children on screen: Meta's child-safety rules for an AI-generated toddler

### Takeaway
Meta's child-safety standard is written to cover non-real depictions with a human likeness, including AI-generated children, so the rules on child nudity, sexualised context and depictions of child abuse apply to Út as if he were real. Ordinary clothed family comedy is fine; bath, diaper and any nude or semi-nude toddler scenes, and "funny" scenes of a child being hit or put in danger, should be avoided entirely.

### Cited Findings
- Scope (primary): the Child Sexual Exploitation, Abuse and Nudity standard covers real minors, toddlers and babies and also non-real depictions with a human likeness such as art, AI-generated content, fictional characters and dolls. [Meta Transparency Center, en-gb](https://transparency.meta.com/en-gb/policies/community-standards/child-sexual-exploitation-abuse-nudity/)
- Child nudity (primary): prohibited content includes real or non-real nude toddlers showing visible genitalia (even under transparent clothing) or a close-up of fully nude buttocks, and close-ups of children's genitalia. Meta also prohibits content, Pages and profiles that sexualise real or non-real children. [Meta Transparency Center](https://transparency.meta.com/policies/community-standards/child-sexual-exploitation-abuse-nudity) and [US version](https://transparency.meta.com/en-us/policies/community-standards/child-sexual-exploitation-abuse-nudity)
- Non-sexual child abuse (primary): videos or photos depicting real or non-real non-sexual child abuse are prohibited regardless of sharing intent, with an exception for real-world art, cartoons, films or video games. [Meta Transparency Center, en-gb](https://transparency.meta.com/en-gb/policies/community-standards/child-sexual-exploitation-abuse-nudity/)
- Enforcement context: Futurism reported in Sept and Oct 2026 that Facebook hosted many AI-generated videos of children being beaten, burned or caged; Meta said it has strict rules against content depicting physical harm to children, removed most flagged videos but left some up. [Futurism, 9 Sep 2026](https://futurism.com/artificial-intelligence/facebook-meta-ai-generated-violent-child-abuse) and [Futurism, 7 Oct 2026](https://futurism.com/artificial-intelligence/meta-ai-generated-videos-graphic-child-abuse.md)
- A related abuse pattern reported in Oct 2026: AI Reels showing crying children "arrested" and telling viewers the child goes free if they like and follow. [Futurism, 9 Oct 2026](https://futurism.com/artificial-intelligence/meta-facebook-ai-generated-videos-sobbing-children-begging-arrested)
- Accounts that primarily feature children (primary, 23 Jul 2025, updated 23 Oct 2025): Instagram places adult-managed accounts that primarily feature children into its strictest message settings, turns on Hidden Words comment filtering, avoids recommending them to potentially suspicious adults, makes them harder for those adults to find in search and hides those adults' comments. An earlier update stopped such accounts offering subscriptions or receiving gifts. [Meta Newsroom](https://about.fb.com/news/2025/07/sharing-latest-updates-metas-child-safety-work/)
- Those protections are described for Instagram; the post does not say they apply to Facebook Pages and does not mention AI-generated children. [Meta Newsroom](https://about.fb.com/news/2025/07/sharing-latest-updates-metas-child-safety-work/)
- Meta avoids recommending content that may be inappropriate for younger viewers and hides non-age-appropriate content from teens. [Meta Transparency Center](https://transparency.meta.com/policies/age-appropriate-content)
- Generator side: Google Flow has precautions to protect minors and some prompts will not generate; Google's Generative AI Prohibited Use Policy (last modified 17 Dec 2024) bans content relating to child sexual abuse or exploitation and sexually explicit content. [Google Flow Help](https://support.google.com/flow/answer/16353333?hl=en) and [Google policy](https://policies.google.com/terms/generative-ai/use-policy)
- Vietnamese press and regulators are alert to AI content built around children: reports on AI "rác" aimed at children, and on fabricated poor or abandoned children used for views or sales. [VTC News, 18 Aug 2026](https://vtcnews.vn/video-ai-rac-bua-vay-tre-em-tren-mang-xa-hoi-ar1034950.html) and [Tiền Phong](https://tienphong.vn/canh-bao-chieu-tro-lua-tien-tu-video-nhan-vat-ai-tren-mang-post1889024.tpo)

### Inferences
- Avoid entirely: bath scenes, diaper changes, potty scenes, shirtless or underwear-only toddler shots, swimwear close-ups, camera framing that lingers on a child's body, kissing on the mouth, and any gag where a child is slapped, spanked, locked in, tied, burned, or shown in real danger. Automated classifiers and reporters will not care that the child is synthetic, and the written policy does not either.
- Sleep and eating scenes are fine when the child is fully clothed and the framing is ordinary. Mild slapstick should land on the adults, not the child. A crying toddler as the punchline of adult cruelty is the pattern most likely to be reported.
- Never tie a child character's distress to an ask ("follow để Út hết khóc"). It combines engagement bait with a pattern that journalists have just exposed.
- Moderate comments: hide or delete sexualised or creepy comments about the child characters quickly. Pages that tolerate them risk being read as the kind of account Meta restricts.
- It is plausible that Meta's classifiers treat this as a Page "primarily featuring children", which could bring comment filtering and narrower recommendation to some adults, and could block Stars, gifts or subscriptions later. No source confirms or denies this for Facebook Pages or AI children.

### Gaps
- No Meta statement found on whether "accounts primarily featuring children" protections apply to Facebook Pages or to AI-generated child characters.
- The child-safety policy page was readable only as a long multi-version text; the current change-log date and exact current wording of each bullet were not confirmed. The first attempt at the trailing-slash URL was blocked by a permission prompt.
- Vietnamese child-protection law (Luật Trẻ em 2016 and related decrees) was not researched; it concerns real children's images and private information, and its application to fictional AI children is unknown.

## 5. Deception and impersonation: Meta policy and Vietnamese law on a fictional AI family that viewers take for real

### Takeaway
On Meta, presenting AI people as if real is no longer a grey area: it is exactly what the December 2026 Page label and the per-post label address, with reach penalties rather than removal. In Vietnam, the AI Law (in force 1 March 2026) and Decree 142/2026 (in force 1 May 2026) put a notification duty on "deployers" who publish AI content likely to confuse people about the authenticity of events or characters, and a mandatory label for content imitating real people or real events. How that applies to fictional characters and to a not-yet-commercial page is ambiguous, but clear disclosure in the caption and bio satisfies the accepted forms of notice at almost no cost.

### Cited Findings
Meta:
- Meta's stated rationale for the Page label is that people dislike discovering later that a seemingly real person is AI-generated. [Relevant Audience, Dec 2026](https://www.relevantaudience.com/meta/facebook-instagram-unlabelled-ai-content-recommendations/) and [Instagram for Creators, 31 Aug 2026](https://creators.instagram.com/blog/ai-generated-profile-label)
- Meta's general approach since 2024 is to label rather than remove AI content, adding a more prominent label where there is a high risk of materially deceiving the public on a matter of importance. [Meta Newsroom, Apr 2024](https://about.fb.com/news/2024/04/metas-approach-to-labeling-ai-generated-content/)
- Google's Generative AI Prohibited Use Policy forbids misrepresenting the provenance of generated content by claiming it was created solely by a human in order to deceive. [Google policy, last modified 17 Dec 2024](https://policies.google.com/terms/generative-ai/use-policy)

Vietnam:
- The Law on Artificial Intelligence (Luật Trí tuệ nhân tạo, No. 134/2025/QH15) was passed on 10 Dec 2025 and took effect on 1 Mar 2026. [VnReview](https://vnreview.vn/threads/luat-tri-tue-nhan-tao-chinh-thuc-co-hieu-luc-tu-01-3-dinh-hinh-hanh-lang-phap-ly-cho-ai-va-bao-ve-nguoi-dung.79722/latest) and [Báo Lâm Đồng, 2 Mar 2026](https://baolamdong.vn/luat-tri-tue-nhan-tao-2025-bat-buoc-gan-nhan-noi-dung-do-ai-tao-ra-tu-thang-32026-427428.html)
- Article 11: providers must technically mark AI-generated audio, images and video; deployers must clearly notify the public when they publish AI-generated or AI-edited content that could mislead about the authenticity of an event or character; content imitating a real person's appearance or voice, or recreating a real event, must be labelled to distinguish it from genuine content; films and artistic works are labelled in a way suited to their nature. [LuatVietnam overview, 2026](https://luatvietnam.vn/linh-vuc-khac/tong-hop-cac-chinh-sach-phap-ly-ve-ai-du-lieu-va-chuyen-doi-so-nam-2026-883-117512-article.html)
- Decree 142/2026/NĐ-CP (in force 1 May 2026), Article 18: notices and labels must be clear and shown before or when the viewer reaches the content; accepted forms include directly on the content, in the title, description or caption, on the platform interface, or by audio notice; for film and creative works the label may sit in the opening, ending, credits or description; whoever directly publishes the content is responsible for the notice and label. [Luật sư Việt Nam, 12 May 2026](https://lsvn.vn/thong-bao-va-gan-nhan-nhan-biet-noi-dung-do-ai-tao-ra-the-nao-a172678.html)
- Who is a "deployer" (bên triển khai): an organisation or individual using an AI system in professional, commercial or service activity; personal, non-commercial use is excluded, though personal posters remain subject to laws on online information, image, honour and crime. [Thư Viện Pháp Luật, 31 Jul 2026](https://thuvienphapluat.vn/phap-luat/khong-gan-nhan-video-hinh-anh-ai-co-bi-xu-ly-hinh-su-khong-869794-283655.html)
- A law firm's reading: the mandatory label under Article 18(2) applies in two cases only (imitating a real person, recreating a real event), and KOLs or KOCs fall under the duty when their activity is commercial. [Luật Long Phan PMT](https://luatlongphan.vn/gan-nhan-noi-dung-ai)
- Article 7(5) of the AI Law prohibits concealing information that must be made transparent and erasing or falsifying mandatory labels and warnings. [Thư Viện Pháp Luật](https://thuvienphapluat.vn/phap-luat/khong-gan-nhan-video-hinh-anh-ai-co-bi-xu-ly-hinh-su-khong-869794-283655.html)
- Penalties as of mid 2026: Decree 174/2026/NĐ-CP has no stand-alone fine for failing to label AI content; fines apply when the content is also false, distorted, defamatory or insulting (for sharing false information on social networks, 20 to 30 million VND for organisations and half for individuals; 30 to 50 million VND where it causes alarm or damage, with possible takedown and account or page locking). Failure to label is not a crime by itself. [Thư Viện Pháp Luật](https://thuvienphapluat.vn/phap-luat/khong-gan-nhan-video-hinh-anh-ai-co-bi-xu-ly-hinh-su-khong-869794-283655.html)
- Systems operating before 1 Mar 2026 have a 12 to 18 month transition, ending between 1 Mar and 1 Sep 2027; new AI content must comply from the effective date. [Luật Minh Khuê](https://luatminhkhue.vn/yeu-cau-bat-buoc-doi-voi-noi-dung-tao-boi-ai-tu-1-3-2026.aspx)
- Enforcement mood: in Lâm Đồng in 2026, several people were fined for using AI to publish hundreds of fabricated sensational videos on YouTube. [OECD AI Incidents Monitor](https://oecd.ai/en/incidents/2026-04-02-f84f)
- For the later selling phase: the amended Advertising Law (No. 75/2025/QH15, in force 1 Jan 2026) creates duties for the "người chuyển tải sản phẩm quảng cáo" (anyone who directly advertises or recommends products online), including announcing that a post is advertising before and during it, and requires advertising content to be truthful, clear and not misleading. [LuatVietnam](https://luatvietnam.vn/linh-vuc-khac/diem-moi-cua-luat-quang-cao-sua-doi-2025-883-102813-article.html) and [Brands Vietnam](https://www.brandsvietnam.com/congdong/topic/luat-quang-cao-ap-dung-tu-2026-influencer-marketing-can-luu-y)

### Inferences
- Ambiguity 1, fictional characters: Út's family are not real people and the sketches are not real events, so on the law firm's reading the mandatory label of Article 18(2) is not triggered. The broader notification duty covers content likely to confuse about the authenticity of a "nhân vật", and viewers here do believe the family is real, so the safer reading is that a notice is expected.
- Ambiguity 2, deployer status: today the page earns nothing, which leans toward personal, non-commercial use. Once it sells products or runs affiliate posts it is plainly commercial activity. Building the disclosure habit now avoids a retroactive clean-up.
- A caption line such as "Nhân vật và video được tạo bằng AI" plus the platform's AI label matches the forms Decree 142 lists (description or caption, platform interface). The Flow visible watermark is an on-content mark and should stay.
- Comedy fiction with disclosed AI characters is far from the fact patterns that have drawn fines (false news, defamation, fake charity). The realistic exposure is reputational and platform-side, not legal, provided nothing claims the family is real.
- Prudent wording, to be approved by the owner. Bio: "Gia đình Út là các nhân vật AI. Truyện hài gia đình, kịch bản do người viết." Caption footer: "Nhân vật AI | #VideoAI". Avoid any first-person claim of being a real family ("nhà mình", "con trai mình ngoài đời").

### Gaps
- The full official text of Article 11 of the AI Law and Article 18 of Decree 142/2026 was not read; the summaries above come from legal news sites, and the clause numbering differs slightly between them (one source cites Article 16 of the decree).
- Not researched: Nghị định 147/2024/NĐ-CP on online information, Luật Dữ liệu, and the AI provisions of Luật Công nghiệp công nghệ số (in force 1 Jan 2026, shown as partly expired on LuatVietnam). No page-owner duty beyond the AI Law was identified, and this is a gap, not a finding of absence.
- No official guidance found on whether fictional photorealistic characters fall under the notification duty, or what counts as "commercial" for a page that is pre-monetisation.
- No rule found requiring a specific Vietnamese wording or icon for the label; the Ministry of Science and Technology is to publish reference technical guidance, which was not located.

## 6. Tool terms: Google Flow / Veo free tier, Higgsfield, Dreamina

### Takeaway
Nothing found forbids posting free-tier Google Flow output on a Facebook Page, and Google says it does not claim ownership of generated content, but Google's pages send commercial-use questions to its Terms of Service without a plain yes for the free tier. The visible watermark is automatic for users in Vietnam and every output carries SynthID. Higgsfield's help centre says outputs are yours and commercial use is not restricted. Dreamina's commercial terms were not verified.

### Cited Findings
- Google Flow access: 18 or older with verified age; without a subscription, 50 credits per day; qualifying Workspace plans also get 50 daily credits. [Google Flow Help, retrieved 26 Dec 2026](https://support.google.com/flow/answer/16353333?hl=en)
- Watermarks: all Flow outputs from Veo, Omni or Nano Banana include invisible SynthID; a visible watermark is applied automatically for users in Vietnam, India and South Korea who are not on the Google One AI Ultra 20x plan; elsewhere it is a toggle. [Google Flow Help](https://support.google.com/flow/answer/16353333?hl=en)
- Ownership and commercial use: the help page says Google does not claim ownership of original content generated with its services and refers to the Terms of Service for commercial use. [Google Flow Help](https://support.google.com/flow/answer/16353333?hl=en)
- Prohibited uses (last modified 17 Dec 2024): content relating to child sexual abuse or exploitation, sexually explicit content, harassment, violence, privacy violations such as using someone's image without consent, fraud and deception, and misrepresenting generated content as solely human-made in order to deceive. Repeated violations can restrict access. [Google Generative AI Prohibited Use Policy](https://policies.google.com/terms/generative-ai/use-policy) and [Google's enforcement page](https://support.google.com/gemini/answer/16625148?hl=en)
- A user asked Google's developer forum on 3 Jun 2026 whether free-tier Flow output may be used commercially with the watermark kept; the thread had no answer when retrieved. [Google AI Developers Forum](https://discuss.ai.google.dev/t/inquiry-about-commercial-use-of-videos-generated-via-google-labs-flow-free-tier-for-a-contest/169174)
- Higgsfield: its help centre says users own their outputs, the Terms of Use do not restrict commercial use of outputs and do not tie commercial rights to a plan, and that watermarked output may be unsuitable for commercial publishing. [Higgsfield help centre](https://higgsfield.ai/creator-hub/help-center/account/who-owns-my-generations-and-can-i-use-them-commercially)
- Conflict: Higgsfield's own comparison article (Nov 2026) lists Higgsfield commercial use as starting at paid plans, and says its terms ask users to disclose AI-generated output where the law requires and not to remove provenance markings. [Higgsfield blog](https://higgsfield.ai/blog/ai-video-commercial-use)
- Other tools, per that comparison: Kling, Pika and HeyGen exclude commercial use on free plans; Runway allows it on every plan with a watermark on Free. [Higgsfield blog](https://higgsfield.ai/blog/ai-video-commercial-use) and [HackerNoon](https://hackernoon.com/can-you-use-ai-generated-video-commercially-heres-the-checklist-tool-by-tool)
- Dreamina: separate Terms of Service from CapCut, last updated 22 Jan 2026, distinguishing free services from paid tiers. [Dreamina Terms of Service](https://dreamina.capcut.com/clause/dreamina-terms-of-service?lang=en)

### Inferences
- The page's earlier Higgsfield videos were made on paid credits, so both readings of Higgsfield's terms allow their use.
- Flow free-tier clips on a non-monetised entertainment Page are low risk. Before the Page sells products or joins Content Monetization, the owner should read the Google Terms of Service section on generated content once, because the help page stops short of a clear free-tier commercial grant.
- Flow's start-image feature accepts stills of the existing cast. Those are AI-generated characters, not real people, so Google's rule about using someone's image without consent is not engaged, but the minors precaution may still block some prompts, which the context brief already observed as hit-and-miss generation.
- The automatic Vietnam watermark and SynthID should be left as they are. Removing or hiding them would conflict with Article 7(5) of Vietnam's AI Law where a label is mandatory, with Higgsfield's stated terms, and with this project's own constraint.

### Gaps
- Google's Terms of Service text on commercial use of Flow output was not read; the Flow FAQ URL redirected and was not followed.
- Dreamina's clauses on commercial use and watermarks for free generations were not read.
- No statement found on whether Flow free-tier output may be used on a monetised Page specifically.

## 7. Audience trust: backlash cases, and openly labelled AI characters that kept growing

### Takeaway
The documented pattern in 2025 and 2026 is that accounts presenting AI people as real grow fast and then get exposed by press or commenters, while Meta's own user research says people resent finding out late. Openly AI characters can still build large followings. No case was found of an AI family-comedy page being removed for non-disclosure alone; the measurable risk is reach loss plus a hostile comment section, and the cheap protection is to say "nhân vật AI" up front and make the humour the reason to follow.

### Cited Findings
- Meta's own finding (2026): users do not like seeing a profile or Page that seems human and learning later that the person is AI-generated; they want to know up front. [Instagram for Creators, 31 Aug 2026](https://creators.instagram.com/blog/ai-generated-profile-label)
- Exposed case: an undisclosed AI "conjoined twins" Instagram account reached about 296,000 followers within weeks of its first post on 12 Dec 2025, with Reels in the millions of views, before press and an AI expert publicly identified it as generated in Feb 2026. [People via AOL](https://www.aol.com/lifestyle/ai-generated-conjoined-twins-valeria-182453836.html) and [404 Media](https://404media.co/two-heads-three-boobs-the-ai-babe-meta-is-getting-surreal)
- Disappeared case: an AI-generated political influencer account that grew to 10,000 followers in a month and sold merchandise can no longer be found on social platforms. [Fox News, citing Wired](https://www.foxnews.com/media/didnt-exist-money-real-influencer-sounds-alarm-ai-deception.amp)
- Backlash is visible in comments: the BBC reported that furious comments decrying AI content are now common under viral AI videos. [BBC via AOL](https://www.aol.com/articles/ai-slop-transforming-social-media-152212083.html)
- AI baby content has a spam reputation on Facebook: researchers and fact-checkers documented Pages posting AI babies and families to farm congratulations and engagement, likely for ad revenue or page resale. [UPI / The Conversation, Apr 2024](https://www.upi.com/Voices/2024/04/24/artificial-intelligence-generated-images-social-media/6141713964302/) and [AAP FactCheck, 6 Jun 2025](https://www.aap.com.au/factcheck/congratulations-your-new-baby-looks-just-like-an-ai-scam/)
- Openly AI characters that grew: the "AI grandma" account Grannyspills reportedly passed one million Instagram followers in 22 days after launching in July 2025 and approached two million; the same article notes many similar AI-grandma accounts stall after an early surge. [Medium, 11 Nov 2025](https://medium.com/@renzo7/the-first-native-ai-influencer-just-hit-one-million-fans-guess-who-an-ai-grandma-f888bf266b62)
- Disclosed AI models: two AI influencers with 386,000 and 541,000 Instagram followers carry a disclaimer that the content is AI-generated. [Media.am, 23 Dec 2025](https://media.am/en/verified/2025/12/23/44439/)
- Reaction when viewers suspect AI (TikTok experiment, Aug 2026): an unlabelled AI character gained about 1,300 followers in a week; comments split roughly 70/30 between praise and calling her AI; viewers kept engaging and critiqued the writing; after the creator revealed it, feedback was mostly positive with some calling it creepy. [a16z](https://a16z.com/your-favorite-creator-isnt-real-does-it-matter/)
- Lab evidence: revealing an AI label after viewing softened the engagement drop for AI-enhanced content only; for fully AI-generated content timing made no difference. [CBS](https://www.cbs.dk/en/articles/ai-labels-reduce-social-media-engagement)
- Vietnam: mainstream press describes 2026 as a year when users cannot tell real from fake and are frustrated by unlabelled AI content. [VnExpress](https://vnexpress.net/internet-nam-2026-vang-thau-lan-lon-5158253.html) and [VnExpress International](https://e.vnexpress.net/news/tech/tech-news/users-grow-frustrated-as-ai-generated-trash-floods-social-media-4914474.html)
- Vietnam: AI short dramas drew millions of views across Facebook, TikTok and YouTube in 2026, alongside regulator warnings. [Tiền Phong](https://tienphong.vn/mot-nam-tong-tai-than-y-hoa-qua-biet-noi-khuynh-dao-man-hinh-doc-post1903880.tpo)
- China removed more than 300,000 short videos and acted on more than 64,000 accounts for using AI to fake people and stories for profit, including fabricated poor or abandoned children. [VnReview](https://www.vnreview.vn/threads/video-ngan-ai-gia-nguoi-that-tran-lan-can-xu-ly-truoc-khi-qua-muon.95751/)
- Supply glut: a Vietnamese business outlet reported TikTok's CEO saying AI-made videos now outnumber the audience for them and that viewers do not stay without emotional connection. [CafeF, Nov 2026](https://cafef.vn/da-qua-thoi-kiem-tien-nghin-do-tu-video-ai-188261106144914477.chn)

### Inferences
- The worst trust outcome for this page is a viral "trang này lừa người xem, em bé là AI" comment or post while the Page itself says nothing. A bio line and a pinned cast-introduction post turn that discovery into a non-event, because the Page said so first.
- Disclosure style that fits the evidence: early, light and in character. Bio: "Gia đình Út là nhân vật AI". Pinned post: a short "Giới thiệu cả nhà Út (các nhân vật AI)" introduction with one line per character. Caption footer: "Nhân vật AI". No long apology and no hiding.
- Since text and photo posts are dead on this page (about 100 impressions), the pinned introduction works better as a short Reel or a pinned comment on the top Reel. The Reel version would be new footage, not a recut, to respect the no-recycling rule.
- Some followers who believed the family was real may leave when the label appears. Unfollows are already tracked daily (1 to 9 a day), so the effect will be visible within a week. Because Meta's limits bite on recommendations, a small one-off loss is the cheaper side of the trade.
- Parents are the core audience, and their sensitivity about real children's privacy can become a selling point: no real child is being filmed for content.

### Gaps
- No documented 2025 to 2026 case was found of a photorealistic AI baby or family comedy page losing its account or being mass-reported specifically because viewers discovered it was AI. The cases above are adjacent (influencers, spam pages, abuse content).
- No Vietnamese example was found of an openly labelled AI family or baby page with published growth numbers.
- Whether Grannyspills carries a platform AI label, as opposed to being widely known as AI, was not confirmed.
- No data on how Vietnamese Facebook audiences specifically react to the "AI-generated Page" label, which is under a month old.

## 8. Monetisation and the long-term plan to sell products

### Takeaway
AI-made content is not excluded from Facebook monetisation; the gate is originality plus compliance with the Partner and Content Monetization Policies, and a Page that is non-recommendable for missing AI labels loses the reach that monetisation and selling both depend on. The choices that keep the door open are: label now, never repost others' clips, avoid spam patterns, keep the child characters inside the child-safety rules, and follow Vietnam's 2026 advertising rules when selling starts.

### Cited Findings
- Facebook Content Monetization sits under two rule sets: Partner Monetization Policies (the renamed Monetization Eligibility Standards, judging the Page and its owner) and Content Monetization Policies (judging the content). [Lilach Bullock, 2026 guide](https://www.lilachbullock.com/facebook-partner-monetization-policies/)
- Meta's March 2026 post: accounts that keep posting primarily unoriginal content may be made non-recommendable and demonetised; original creators get more distribution and payout opportunities. [Meta Newsroom, Mar 2026](https://about.fb.com/news/2026/03/rewarding-original-creators-on-facebook/)
- "Limited originality" flags usually bring a 90-day demonetisation and can become permanent after repeated cases, per a secondary reading of Meta's help article. [Sirency](https://www.sirency.com/blog/facebook-unoriginal-content)
- AI content is eligible when original: Creator Fast Track accepts AI-generated material original to the creator. [The Next Web](https://thenextweb.com/news/facebook-creator-fast-track)
- A secondary guide summarises the 2026 position as: no ban on AI in monetisation; originality and authorship decide; labelling and monetisation are separate systems and the AI info label does not demonetise by itself; mass-produced near-identical output is treated as spam. [Cinerads](https://www.cinerads.com/blog/facebook-ai-content-monetization-policy)
- Unlabelled AI personas becoming non-recommendable reduces their ability to monetise. [MediaPost, Sept 2026](https://www.mediapost.com/publications/article/417580/instagram-limits-creators-reach-for-profiles-with.html)
- Accounts primarily featuring children were barred from offering subscriptions or receiving gifts (Instagram, 2024 update referenced in 2025). [Meta Newsroom, Jul 2025](https://about.fb.com/news/2025/07/sharing-latest-updates-metas-child-safety-work/)
- Inauthentic behaviour ends monetisation outright: in an Oversight Board case, a Facebook Page eligible for Stars was removed after Meta disabled linked accounts for engagement abuse and inauthenticity. [Oversight Board decision excerpt](https://www.oversightboard.com/attachment/913936534338092)
- Where to check standing: Support home, the Professional dashboard, Policy issues in Meta Business Suite, and Page Status list restrictions, recommendation or monetisation risk and appeal routes. [Sirency](https://www.sirency.com/blog/facebook-unoriginal-content)
- Selling in Vietnam: from 1 Jan 2026 people who promote products online must disclose that a post is advertising and keep claims truthful and not misleading, with administrative or criminal liability for false advertising. [LuatVietnam](https://luatvietnam.vn/linh-vuc-khac/diem-moi-cua-luat-quang-cao-sua-doi-2025-883-102813-article.html)

### Inferences
- The owner's standing rules (no bought followers, no fake engagement, no recycling) already protect monetisation eligibility. The gap is the missing AI labels.
- If Meta treats the Page as primarily featuring children, Stars, gifts or subscriptions may be unavailable. Product sales through posts, a shop or links would not depend on those features, so the selling plan is less exposed than a creator-payout plan.
- When products appear, an AI toddler "recommending" a product to parents is the highest-risk format: it combines advertising disclosure duties, AI disclosure, and the pattern Vietnamese press has flagged (AI child characters used to sell). Safer: the adult characters or plain product posts carry the pitch, marked as advertising, with the AI nature stated.
- Followers won under an honest "nhân vật AI" framing are worth more for selling later than followers who feel tricked once the label appears.

### Gaps
- Current numeric thresholds for Facebook Content Monetization in Vietnam (followers, views, availability by country) were not verified.
- The Partner Monetization Policies and Content Monetization Policies were not read directly; no clause specific to AI-generated children was found or ruled out.
- Whether the "AI-generated Page" label affects eligibility for any monetisation product was not stated in any source.

## 9. Practical checklist: per-Reel settings, captions to avoid, and answering "is this AI?"

### Takeaway
One Page-level decision (add the "AI-generated Page" label and a bio line) and one per-Reel habit (AI label on, "Nhân vật AI" in the caption, no engagement bait) cover nearly all of the reach risk found in this research. Each item below is tagged with the section whose sources support it.

### Cited Findings
- Per-post label restores or preserves recommendation eligibility; Page label carries no reach cost when added proactively. [TechCrunch, 2 Dec 2026](https://techcrunch.com/2026/12/02/instagram-cracks-down-on-undisclosed-realistic-ai-generated-content/)
- API route for the label: `is_ai_generated` on post edit in Graph API v27. [Meta developer blog, 4 Nov 2026](https://developers.facebook.com/blog/post/2026/11/04/introducing-graph-api-v27-and-marketing-api-v27/)
- Reel technical limits for API posts: 9:16, at least 540x960, 3 to 90 seconds, at most 30 API Reels per day. [Meta developers, updated 30 Jul 2026](https://developers.facebook.com/documentation/video-api/guides/reels-publishing)
- Avoid third-party watermarks and recycled content; keep captions and hashtags relevant. [Facebook for Creators, 14 Jul 2025](https://creators.facebook.com/blog/combating-unoriginal-content)
- Explicit requests for likes, comments, shares, tags or votes are demoted. [Meta Transparency Center](https://transparency.meta.com/features/approach-to-ranking/content-distribution-guidelines/engagement-bait/)
- Vietnamese notice forms include caption or description and platform interface labels. [Luật sư Việt Nam, 12 May 2026](https://lsvn.vn/thong-bao-va-gan-nhan-nhan-biet-noi-dung-do-ai-tao-ra-the-nao-a172678.html)

### Inferences
MUST DO (protects recommendation eligibility, which is the KPI)
1. Owner decision, one time, about 2 minutes: add the "AI-generated Page" label by editing the Page. Sources: section 1. Needs owner approval under rule 11.
2. Label every new Reel as AI at or right after posting: the "Add AI label" toggle in the app, or `is_ai_generated=true` through the API if the posting tool supports it. About 10 seconds per Reel. Sources: sections 1 and 2.
3. Back-label the 23 existing Reels, since repeated unlabelled posts are what trigger Page-wide ineligibility. About 5 to 10 minutes once by hand, or scripted through the v27 post-edit endpoint. Sources: sections 1 and 2.
4. Check for existing penalties: Page Status, Support home and Professional dashboard, plus notifications, for any "reach limited" or "not recommendable" notice. About 2 minutes. If one exists, label the flagged posts and it clears. Sources: sections 1 and 8.
5. Keep all child characters fully clothed, and no scene of a child being hit, confined or endangered. Sources: section 4.
6. Leave the Flow watermark, SynthID and any metadata untouched. Sources: sections 2, 5 and 6.

SHOULD DO (trust and future-proofing, minutes of effort)
7. Bio line: "Gia đình Út là các nhân vật AI. Hài gia đình mỗi ngày." Sources: sections 5 and 7.
8. Caption footer on every Reel: "Nhân vật AI | #VideoAI". Put it on all Reels, not some. Sources: section 5.
9. A pinned introduction of the cast as AI characters, best as a short new Reel or a pinned comment, since text posts get about 100 impressions on this page. Sources: section 7.
10. Check how Facebook's automatic comment replies answer "đây là AI hả?". If the auto-reply could imply the family is real, adjust its instructions or turn it off for that question. This is a Page setting, so it needs the owner. Source: context brief item 9; no external source.
11. Hide or delete sexualised or creepy comments about the child characters the same day. Sources: section 4.
12. Before selling anything: read Google's Terms of Service on generated content once, mark product posts as advertising, and keep the toddler character out of direct product claims. Sources: sections 5, 6 and 8.

AVOID
13. Captions that ask for interaction outright: "Thả tim nếu...", "Tag người...", "Chia sẻ ngay...", "Bình luận 1 để xem tiếp", "Follow để Út vui". A real question about the joke is fine. Sources: section 3.
14. Any claim or implication that the family is real, including replies in comments. Sources: sections 1, 5 and 6.
15. Bath, diaper, potty, shirtless-toddler, swimwear close-up scenes; child-in-distress as a hook; "like để cứu bé" formats. Sources: section 4.
16. Reposting or lightly editing other creators' clips, and recutting the page's own old Reels into new posts. Sources: section 3.
17. Clips carrying another social app's logo (TikTok, CapCut end cards). Sources: section 3.
18. Near-identical mass output or several low-effort Reels a day to chase volume. Sources: sections 3 and 8.

How to answer "Đây là AI hả?" (suggested replies, all inference; keep them short, honest and in the page's voice)
- "Dạ đúng rồi ạ, cả nhà Út là nhân vật AI, còn kịch bản thì tụi mình tự viết. Cảm ơn bạn đã ghé xem!"
- "Út là nhân vật AI nha bạn, nhưng độ lầy thì lấy cảm hứng từ mấy bé ngoài đời đó 😄"
- If someone is upset at having been fooled: "Xin lỗi vì làm bạn nhầm nha. Trang đã ghi rõ là nhân vật AI ở phần giới thiệu, tụi mình sẽ ghi rõ hơn ở từng video."
- Do not argue, delete honest "this is AI" comments, or dodge. A pinned honest reply under the top Reels answers the question once for everyone.

How we will know within days
- Recommendation health: share of plays from non-followers on new Reels, and the absence of any reach-limited notice in Page Status.
- Trust cost: daily unfollows (baseline 1 to 9 a day in the context brief) in the week after the label and bio line go live.
- Watermark question: compare non-follower plays on the 30 Dec Flow clip with similar-completion Reels that have no watermark.

### Gaps
- The exact menu path for the "AI-generated Page" label and for recommendation status on Facebook was not confirmed from a Meta help page.
- Whether the Windsor.ai connector can set the AI disclosure when creating or updating a Reel is untested (sibling note 07b says the Windsor action lacks the flag).
- Whether Facebook's automatic comment-reply feature lets the Page fix a standard answer to the AI question was not researched.
- None of the suggested wordings has been tested on this audience; they are drafts for the owner to approve.

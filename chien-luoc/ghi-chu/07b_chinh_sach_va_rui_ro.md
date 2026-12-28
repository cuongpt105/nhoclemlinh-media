# 07b. Policy, trust and account-safety risks for an AI photorealistic family page with a toddler (as of 2026-12-28)

Method note: 25 web searches (search-result text only, no page fetches, per tonight's working rule) plus one first-hand check of the Windsor.ai tool schema available in this workspace. Many Meta rules below are reported through secondary pages that describe or quote Meta's own pages; where the primary Meta or Vietnamese government page itself appeared in results it is linked directly. Everything here reports what rules say; it is not legal advice. Dates are given for each policy. Suggested Vietnamese wording is my own drafting, not taken from any source.

## 0. Overall answer: must do / should do / avoid

### Takeaway
The single biggest reach risk for this page is not that it uses AI; it is that it posts photorealistic AI people without Meta's AI label. Since 2026-12-02 (four days before the page launched) Meta removes unlabelled realistic AI posts from recommendations to non-followers, can extend that to the whole Page after repeated misses, and expects Pages that regularly feature an AI-generated person to carry a Page-level "AI-generated Page" label. Meta states the label itself costs no reach. The current posting pipeline (Windsor.ai `facebook_organic_create_reel`) has no AI-label field, so today every Reel goes out unlabelled unless someone adds the label in Facebook afterwards.

### Cited Findings
- Meta's 2026-12-02 rule, the Page label and the "labels are neutral" statement: see section 1.
- Graph API `is_ai_generated` flag exists for Page Reels: see section 2.
- Vietnamese notification and labelling duties: see section 5.

### Inferences (the checklist)
MUST DO (each protects recommendation eligibility or legal standing):
1. Put Meta's own AI label on every photorealistic Reel, including the 23 already posted and the 5 scheduled ones. A caption hashtag such as #VideoAI is not Meta's disclosure tool and, on the sources found, does not satisfy the rule.
2. Add the "AI-generated Page" label (Edit Page). This changes how the Page presents itself, so it needs the owner's approval under constraint 11 of the context brief. Meta says Pages adding it proactively see no change in reach.
3. Open the Page's recommendation status screen (Professional Dashboard) and clear any "needs an AI label" items; request review only for genuine mistakes.
4. State in plain Vietnamese, in the caption and in the Page intro, that the characters are fictional and AI-generated (Vietnam AI Law Art. 11.3 and Decree 142/2026 Art. 18.1: clear notice when AI content could confuse viewers about whether a character is real).
5. Keep the toddler fully clothed in every frame; no nudity in bath, changing or potty scenes; no scene where the child is hit, hurt or shown in distress as the hook. Meta's child policy covers AI-generated children.
6. Never present a clip as a real event, a real family or a real child, in captions, comments or the automated comment replies.

SHOULD DO:
- Answer "is this AI?" honestly and warmly every time; pin one comment or post that explains the page.
- Keep provenance marks (SynthID, C2PA, visible sparkle) as generated; if the visible mark is unwanted, use only the generator's own setting.
- Write captions that describe the joke; at most a few relevant hashtags; no "watch to the end", no "comment YES", no "share if you love your kids".
- Keep ideas and formats varied and scripts self-written (originality and the 2026-12-17 mass-produced rule).
- For later monetisation keep some Reels at 10 seconds or longer and keep the Page free of originality or labelling strikes.
- Before the Page reaches 10,000 followers, read Decree 147/2024 on contact-information notification (section 5 gaps).

AVOID:
- Sympathy or outrage bait with children (crying, "arrested", hospital, begging), which is the pattern journalists and fact-checkers single out as AI slop.
- Removing or hiding watermarks or metadata with third-party tools, or any attempt to get around generator safety filters for minors.
- Reposting others' clips, re-cutting old Reels, visible logos of other social apps.
- Dreamina free-tier output if the Page will be monetised (its terms reportedly describe non-commercial use).
- Naming the Page or describing it in ways that claim a real family, or anything resembling a press outlet.

### Gaps
- No source measured how much reach an unlabelled Page of this exact kind has already lost; the Page's own status screen is the only way to know.

## 1. Meta's rules on labelling AI-generated content (2025-2026)

### Takeaway
From 2026-12-02 disclosure is enforced with reach: realistic AI image, video or audio that could reasonably be mistaken for a real recording must carry the creator-applied AI label, or it stops being recommended to non-followers; repeat cases can make the whole Page non-recommendable. Meta says the label itself is neutral, and no independent measurement was found either way.

### Cited Findings
- Policy base (Misinformation Community Standard, wording in place since 2024): organic posts with photorealistic video or realistic-sounding audio that was digitally created or altered must be disclosed with Meta's AI-disclosure tool, and Meta reserves penalties for failures. [Oakgen, quoting Meta's policy, 2026-10](https://oakgen.ai/blog/ai-influencer-disclosure-rules-by-platform); [RecurPost, 2026-11](https://blog.recurpost.com/meta-ai-label-what-it-actually-catches/)
- 2026-12-02 enforcement change: accounts that skip the "AI label" option on realistic AI images, video or audio get restricted reach, with an in-app notice reading "can't be recommended to non-followers because it needs an AI label". Before this date non-labelling carried no penalty. [Engadget, 2026-12-02](https://www.engadget.com/2333080/meta-will-start-penalizing-accounts-that-dont-label-realistic-ai-content/); [Yahoo Tech, 2026-12-02](https://tech.yahoo.com/ai/meta-ai/articles/facebook-instagram-penalize-accounts-dont-195032891.html)
- Meta's test for "realistic": a label is needed when a person could reasonably take the AI content for a real photo, video or audio recording. [Engadget via Yahoo, 2026-12-02](https://tech.yahoo.com/ai/meta-ai/articles/meta-start-penalizing-accounts-dont-160000642.html)
- Scope widened on 2026-12-02 to photorealistic images; video and audio were already covered. [nowosci.ai, 2026-12-04](https://nowosci.ai/en/article/meta-limits-reach-unlabeled-realistic-ai-content)
- Exempt: clearly stylised content such as cartoons, comics and animation, and content with only minor AI edits. Meta's Transparency Center lists a realistic video of an AI-generated person talking as an example that needs disclosure and an AI-generated cartoon as one that does not. [Meta Transparency Center, "Transparency for AI-Generated Media", updated about 2026-12-02](https://transparency.meta.com/enforcement/taking-action/transparency-for-ai-generated-media/); [nowosci.ai](https://nowosci.ai/en/article/meta-limits-reach-unlabeled-realistic-ai-content)
- Post-level consequence: an unlabelled realistic AI post stays visible to existing followers but leaves Explore, Reels suggestions and Feed recommendations until labelled. [aituber.app quoting the Transparency Center, 2026-12-03](https://aituber.app/blog/instagram-ai-label-rules/); [A Digital Boom, 2026-12-06](https://adigitalboom.com/news/facebook-instagram-unlabelled-ai-content-reach/)
- Account-level consequence: after repeated unlabelled posts, the profile or Page and all of its content may lose recommendation eligibility; Meta gives no threshold number. [aituber.app](https://aituber.app/blog/instagram-ai-label-rules/); [Social Media Today, 2026-12-03](https://www.socialmediatoday.com/news/facebook-expands-ai-disclosures/876232/)
- Remedy: adding the disclosure restores eligibility for the post and the account; a review can be requested if Meta flagged real content by mistake. Meta concedes its detection is imperfect in both directions. [Meta Transparency Center](https://transparency.meta.com/enforcement/taking-action/transparency-for-ai-generated-media/); [Particle, 2026-12-03](https://particle.news/story/meta-bars-unlabeled-realistic-ai-content-from-instagram-and-facebook-recommendations); [pivotnews, 2026-12-03](https://pivotnews.ai/five/meta-to-cut-reach-of-unlabeled-realistic-ai-posts-on)
- Page-level label: Facebook replaced "AI creator" with "AI-generated Page". Disclosure is required for accounts that regularly feature AI-generated people, through the account disclosure tool (Edit Page). The label exists for Pages only, not profiles. Meta says Pages that add it themselves see no change in reach, while Pages it identifies as featuring an AI person without the label may be limited. "Regularly" is undefined. [Meta Transparency Center](https://transparency.meta.com/enforcement/taking-action/transparency-for-ai-generated-media/); [Relevant Audience, 2026-12-04](https://www.relevantaudience.com/meta/facebook-instagram-unlabelled-ai-content-recommendations/); [A Digital Boom](https://adigitalboom.com/news/facebook-instagram-unlabelled-ai-content-reach/); [getrella, 2026-12-18](https://getrella.com/blog/instagram-ai-label-rules)
- Where to check: a Page's recommendation status screen lists content that needs an AI label. [heymark.ai, 2026-12-03](https://heymark.ai/en/guides/meta-ai-label-photorealistic-images/); [aituber.app](https://aituber.app/blog/instagram-ai-label-rules/)
- How to label on Facebook: in the Reel composer an "Add AI label" toggle; for a post, the drop-down next to "AI label off". [A Digital Boom](https://adigitalboom.com/news/facebook-instagram-unlabelled-ai-content-reach/); [soloop, 2026-12-05](https://www.soloop.io/blog/meta-ai-image-label-rules)
- Label display: labelled posts now show "AI content"; the older "AI info" entry sits in the post menu. [nowosci.ai](https://nowosci.ai/en/article/meta-limits-reach-unlabeled-realistic-ai-content)
- Does the label reduce distribution? Meta's announcement calls AI labels neutral and informational and says content is not penalised for carrying one. [growup.app quoting Meta, 2026-12-08](https://growup.app/blog/instagram-ai-label); [influencermarketingnews.co.uk, 2026-12-04](https://www.influencermarketingnews.co.uk/meta-ai-label-creator-reach/)
- Independent measurement: one review states that no independent study has measured the label's reach effect. [postnext, 2026-12-07](https://postnext.io/blog/remove-ai-label/)
- Background: Instagram introduced the same account-label logic in August 2026 ("AI-generated profile"), saying users dislike learning later that someone they believed real was AI. [Gulf News, 2026-09](https://gulfnews.com/technology/media/instagram-cracks-down-on-ai-influencers-pretending-to-be-real-people-1.500659801); [freshmovemedia, 2026-12-05](https://freshmovemedia.com/instagram-ai-label-rules/)

### Inferences
- This Page is squarely inside the rule: photorealistic video, recurring AI-generated people, and by the owner's own account most viewers believe they are real. Both labels apply (per-Reel and Page-level).
- The Page launched on 2026-12-06, after enforcement began, and most Reels carry no Meta label. It is plausible, though unproven, that some of the recent very low plays (245 to 570 on several late-December Reels) reflect posts or the Page dropping out of non-follower recommendations. This is testable today by opening the recommendation status screen. Content quality (4 to 13% completion on 30 s videos) is an equally plausible cause, so do not attribute the drop to labelling without that check.
- A caption hashtag is not the "AI-disclosure tool". It helps viewers and Vietnamese law, but it should not be expected to lift a Meta recommendation restriction.
- Labelling retroactively should restore eligibility going forward; no source says past lost distribution is given back.

### Gaps
- No Meta number for how many unlabelled posts trigger Page-level ineligibility, or how long recovery takes after labelling.
- No independent before/after measurement of labelled versus unlabelled reach on Facebook Reels. Meta's "neutral" claim is unverified.
- Whether viewers scroll past more often when they see "AI content" on a family clip is not measured anywhere found; needs an own test (compare completion and follow rate before and after labelling).
- The exact in-app path for "AI-generated Page" in the Vietnamese interface was not confirmed.

## 2. Automatic detection, provenance signals and the API

### Takeaway
Meta auto-labels from C2PA and IPTC metadata when it is present and also runs its own imperfect detection, but metadata is fragile and several generators the page used do not attach it, so the label cannot be left to automation. A Reel published through the Graph API can carry the disclosure (`is_ai_generated` on `video_reels`), but the Windsor.ai action this project uses does not expose that field.

### Cited Findings
- Meta applies its label from industry signals (C2PA, IPTC) or from self-disclosure, and since 2026-12-02 shows a pre-publication notice when an uploaded file carries such signals. [blckalpaca, 2026-10](https://blckalpaca.at/en/knowledge-base/social-media/social-media-content-creation-formats/ai-video-generators-veo-sora-kling); [Particle, 2026-12-03](https://particle.news/story/meta-bars-unlabeled-realistic-ai-content-from-instagram-and-facebook-recommendations)
- Meta's 2026-12-02 material says files can lack those signals even when AI was used, which is the stated reason for requiring self-labelling. [zeralytics citing the Instagram Creators blog, 2026-12-06](https://zeralytics.in/blog/instagram-ai-label)
- Independent test of 35 files from 21 models (published 2026-09, updated 2026-11): Veo 3.1 clips carried a Google-signed C2PA manifest that validated against the C2PA trust list; Kling and Seedance clips obtained through an API host carried no C2PA label at all; a lossless container copy with ffmpeg removed the manifest from the Veo clip, and web re-encoding removed it from all labelled clips tested. [Leaxor study](https://leaxor.com/blog/ai-content-labels-study-2026); [same study on dev.to](https://dev.to/leaxor/i-checked-21-ai-image-and-video-models-for-c2pa-labels-only-googles-verify-41i3)
- Academic audit (arXiv 2609.38571, 2026-09): a Gemini video sample carried C2PA metadata, verified Content Credentials, a SynthID signal and a visible watermark; a CapCut/Dreamina Seedance video carried C2PA metadata with only partial verification and no SynthID. [arXiv](https://arxiv.org/pdf/2609.38571)
- Google states every Flow output from Veo, Omni or Nano Banana contains an invisible SynthID watermark embedded in the content itself, and a visible watermark can also be added. [Google Flow Help, read 2026-12](https://support.google.com/flow/answer/16353333?hl=en&co=GENIE.Platform%3DAndroid)
- Invisible pixel watermarks such as SynthID are described as surviving cropping, filters, frame-rate change and lossy compression better than metadata does. [blckalpaca](https://blckalpaca.at/en/knowledge-base/social-media/social-media-content-creation-formats/ai-video-generators-veo-sora-kling)
- Graph API reference for `POST /{page-id}/video_reels` (v26.0 page) lists a boolean `is_ai_generated`, described as a flag for developers to self-claim that the video was created with AI. [Meta for Developers](https://developers.facebook.com/docs/graph-api/reference/page/video_reels/)
- Developers report sending `is_ai_generated=true` on the finish request of `video_reels`, for immediate and scheduled Reels, and the Page Stories API has an equivalent optional field. [openpost PR 635](https://github.com/getopenpost/openpost/pull/635); [laundry-social-auto-poster PR 207](https://github.com/39211/laundry-social-auto-poster/pull/207); [TryPost issue 645, 2026-12-22](https://github.com/trypostit/trypost/issues/645)
- Graph API v27.0 (released 2026-11-04) added the ability to add or remove the AI-generated self-disclosure when editing an existing Page post. [Kadenzo, 2026-11](https://kadenzo.app/blog/ai-content-disclosure); [TryPost issue 645](https://github.com/trypostit/trypost/issues/645)
- First-hand check (tool schema loaded in this workspace on 2026-12-28): Windsor.ai `facebook_organic_create_reel` accepts only `account`, `video_url` and `description`; `facebook_organic_update_post` only replaces post text and only for posts created through Windsor's post actions. Neither exposes an AI-disclosure flag. Source: the tool definitions themselves, no URL.

### Inferences
- Higgsfield-made Reels (Kling or Seedance models) most likely reached Facebook with no C2PA manifest, so Meta would only label them through its own classifier, if at all. Flow clips carry SynthID and probably C2PA at download, but the project's trimming step re-encodes the file and the GitHub and URL pipeline may or may not preserve the manifest. Either way the safe assumption is "no automatic label".
- Because the Windsor action lacks the flag, the practical route is: publish through Windsor, then the owner (or the assistant through the Facebook interface, with approval) switches on the AI label on the published Reel. Because early distribution matters, do it within minutes of publishing. Alternative: ask Windsor.ai support to add `is_ai_generated`, or publish Reels natively.
- Stripping marks is the wrong direction on every axis: it raises the chance of an unlabelled-AI restriction and may breach generator terms.

### Gaps
- No source found says whether Meta reads SynthID specifically. Sources name only C2PA and IPTC plus Meta's own classifiers.
- Not verified whether Omni 1.2 Flash output in Flow carries a C2PA manifest (the test covered Veo), or whether Facebook keeps the manifest when it fetches a file by URL through the API.
- Not verified whether a label added after publishing is treated identically to one set at upload for ranking purposes.

## 3. Recommendation Guidelines, originality and "AI slop" (2025-2026)

### Takeaway
Meta's 2026 rules do not make AI content non-recommendable as such; they demote unoriginal, repurposed, bait-driven and mass-templated content and, since December 2026, unlabelled realistic AI. Self-scripted AI comedy counts as original, so this Page's exposure is mainly labelling, bait wording, visible third-party marks and repetitive templated output.

### Cited Findings
- July 2025: Meta announced that accounts repeatedly reusing others' videos, photos or text lose access to monetisation for a period and get reduced distribution on everything they post. [debunk.org summary](https://www.debunk.org/explained/what-is-ai-slop); [socialocca playbook](https://socialocca.com/playbook/2027/facebook)
- 2026-03-13 ("Rewarding Original Creators on Facebook"): original content is content filmed or produced directly by the creator or the owner of the Profile or Page; unoriginal content is likely to be deprioritised in Feed and Reels. [post2all, 2026-12](https://www.post2all.com/blog/facebook-original-content-rules); [webleveling, 2026-09](https://webleveling.com/blog/facebook-page-reach-dropped-meta-feed-change/)
- Listed as unoriginal in the March 2026 update: re-uploads, watch-alongs, reaction faces only, stitched clips, narration that merely describes the clip, and minor edits such as borders, captions, watermarks or speed changes. [creatorssuite, 2026-12](https://creatorssuite.ai/blog/facebook-reels-not-getting-views); [The Droid Guy, 2026-12](https://thedroidguy.com/facebook-limited-originality-violation-fix-1308209)
- Accounts posting mostly unoriginal content may be made non-recommendable and demonetised; the dashboard can show a "recommendable but at risk" state. [postprism, 2026-10](https://postprism.app/blog/how-facebook-algorithm-works); [izoate, 2026-08](https://www.izoate.com/blog/how-to-fix-recommendable-but-at-risk-on-facebook-and-get-recommendations-back-2026/)
- The March 2026 announcement was framed by press as a response to complaints about spammy reposts, impersonators and AI slop. [NewzTodays, 2026-03-14](https://newztodays.com/meta-tightens-facebook-rules-on-ai-slop/)
- Meta's guidance does not say AI-generated content is excluded from recommendations; the same originality standard applies. [izoate](https://www.izoate.com/blog/how-to-fix-recommendable-but-at-risk-on-facebook-and-get-recommendations-back-2026/); [The Droid Guy](https://thedroidguy.com/facebook-limited-originality-violation-fix-1308209)
- Recommendations Guidelines also list largely repurposed content and long captions unrelated to the content as non-recommendable. [postprism](https://postprism.app/blog/how-facebook-algorithm-works)
- Engagement bait under the Content Distribution Guidelines: posts that explicitly ask for likes, shares, comments, tags or votes are reduced; clickbait is also reduced. [synlighetsverket, 2026-10](https://synlighetsverket.se/en/insights/hur-fungerar-algoritmerna-i-sociala-medier); [creatorssuite](https://creatorssuite.ai/blog/facebook-reels-not-getting-views)
- Meta's best-practice pages advise against "watch until the end" prompts unless the payoff is really worth it for the viewer. [lumiflo, 2026-11](https://lumiflo.io/creators/facebook-content-monetization/); [publisherinabox, 2026-10](https://publisherinabox.com/facebook-generative-retrieval-new-posts-reach-2026)
- Watermarks: Meta's tip is to avoid visible third-party watermarks and content visibly recycled from other apps. [postboost, 2026-12](https://postboost.co/learn/facebook-reels-not-getting-views)
- 2026-12-17: Facebook's Partner Monetization Policies gained a mass-produced content rule: sharing repetitive, template-based or automated content at high volume can cost monetisation eligibility, whatever tool (AI included) made it. [creatorpolicylog, 2026-12-17](https://creatorpolicylog.com/platforms/meta/); [UGC Playground, 2026-12-24](https://ugcplayground.com/articles/meta-mass-produced-content-monetization-rule/)

### Inferences
- The Page's own scripts, characters and edits meet the "produced directly by the Page owner" definition. The owner's no-recycling rule (constraint 5) also matches Meta's originality direction.
- The small Flow sparkle is a generator mark, not another social app's logo. Meta's tip is aimed at recycled TikTok-style logos, so the risk looks low, but no source addresses generator watermarks directly (ambiguous).
- One Reel a day with varied ideas is far from "high volume templated". A numbered series with identical structure repeated daily is closer to the pattern the 2026-12-17 rule describes; variety is protective.
- Captions currently used ("Tập 4 | ...", story teasers) are not bait. Risk would come from adding "xem đến cuối", "thả tim nếu...", "tag ba mẹ" style asks.

### Gaps
- The full current text of the Recommendations Guidelines was not read directly; category wording comes from secondary summaries.
- No 2026 Meta statement was found that uses the phrase "AI slop" as policy language, and no rule was found against "low-quality AI content" as a category separate from originality, labelling and mass production.
- No source on whether a generator's visible watermark affects Reels ranking.

## 4. Children on screen

### Takeaway
Meta's child-safety standard explicitly covers non-real, AI-generated children with a human likeness, removes child nudity even when innocent, and removes depictions of non-sexual child abuse whether real or not. Ordinary clothed family comedy is fine; nudity in bath or changing scenes and any hitting or distress of the toddler are removal risks, not just reach risks.

### Cited Findings
- The Child Sexual Exploitation, Abuse and Nudity standard applies to real minors, toddlers and babies and to non-real depictions with a human likeness, naming AI-generated content, art, fictional characters and dolls. It lists close-ups of real or non-real children's genitalia and real or non-real nude minors among prohibited imagery. [Meta Transparency Center, page dated about 2026-07](https://transparency.meta.com/policies/community-standards/child-sexual-exploitation-abuse-nudity/)
- Meta removes non-sexualised child nudity as a matter of choice, to limit misuse by others, and may disable the sharing account unless intent was clearly not malicious. [Meta enforcement report page](https://transparency.meta.com/reports/community-standards-enforcement/child-nudity-and-sexual-exploitation/)
- Meta says it generally removes nude images parents share of their own children with good intentions. [summary of Meta's policy, 2026-12](https://saidmediagency.com/blog/instagram-suspended-cse-by-mistake/)
- Videos or photos depicting real or non-real non-sexual child abuse are removed regardless of the sharer's intent, with no exceptions. [Meta, Oversight Board case page, 2025](https://transparency.meta.com/oversight/oversight-board-cases/videos-of-teachers-hitting-children/)
- 2025-07-23: Meta extended some teen-account protections to adult-managed accounts that primarily feature children under 13 (parents, talent managers): strictest message settings, Hidden Words comment filtering, and steps to keep such accounts away from potentially suspicious adults in recommendations and search. The announcement was framed around Instagram. [MediaNama, 2025-07](https://www.medianama.com/2025/07/223-meta-expands-teen-protection-features-removes-600k-predatory-accounts/); [MediaPost, 2025-07-25](https://mediapost.com/publications/article/407636/meta-tightens-restrictions-on-child-facing-account.html?edition=); [medianews4u, 2025-07](https://www.medianews4u.com/meta-expands-teen-account-protections-and-child-safety-features/)
- One outlet reported that such accounts "will not be recommended" at all when they feature under-13s; other coverage describes a narrower measure (not recommending them to suspicious adults). [VOI, 2025-07](https://voi.id/en/technology/498276); contradicted by [MediaNama](https://www.medianama.com/2025/07/223-meta-expands-teen-protection-features-removes-600k-predatory-accounts/)
- Journalists documented AI Reels on Facebook and Instagram showing crying children being "arrested" and told they will be freed if viewers like and follow, with commenters taking them as real. [Yahoo News, 2026-10](https://www.yahoo.com/news/us/articles/metas-ai-reels-show-crying-081100383.html)
- Earlier reporting showed Facebook recommending AI images of suffering or mutilated children from like-farming pages. [404 Media, 2024](https://www.404media.co/ai-images-of-dying-drowning-mutilated-children-go-viral-on-facebook/)

### Inferences
- Scenes to avoid entirely: any nudity or see-through clothing on Út or Anh Hai (bath, shower, potty, nappy change); close framing on a child's body; a child being smacked, shaken, tied, locked in, scalded or otherwise hurt even as slapstick; a child in real-looking danger (windows, knives, medicine, hot stoves) played for shock; children crying in distress as the thumbnail or hook.
- Safer staging for routine scenes: bath jokes told from outside the bathroom door or with the child in a towel robe or pyjamas afterwards; sleep scenes in pyjamas with a normal camera distance; eating scenes are unproblematic.
- Because the standard names AI-generated children explicitly, "it is only AI" is not a defence in an appeal.
- If the July 2025 protections reach Facebook Pages, the main visible effects would be filtered comments and stricter messaging, not a general recommendation ban. The Page's 76.7k-play Reel shows it has been recommendable.
- Comment hygiene matters: sexualising or creepy comments under child content are a reporting and safety signal; hide or remove them quickly.

### Gaps
- No source states whether the "accounts primarily featuring children" protections apply to Facebook Pages (as opposed to Instagram accounts) or to accounts whose children are AI-generated.
- The detailed sub-list of what counts as child nudity (for example toddlers in swimwear or nappies) was truncated in results; the policy page should be read directly before producing any pool, beach or changing scene.
- No Meta statement found on whether recommending AI-generated children content is treated differently from real children content.

## 5. Deception: fictional AI family presented as real (Meta and Vietnamese law)

### Takeaway
Under Meta's rules the problem is defined operationally: realistic AI people without the post and Page labels. Under Vietnamese law a fictional photorealistic family very likely triggers the duty of clear notice (content that may confuse viewers about whether a character is real), while the stricter "easily recognisable label" duty is written for content simulating a real person or recreating a real event, which this Page does not do. No specific fine for a missing AI label was found in force, but false-information fines apply if a clip is passed off as real.

### Cited Findings
- Law on Artificial Intelligence No. 134/2025/QH15: passed 2025-12-10, in force 2026-03-01; transparency duties are in Article 11. [Luật sư Quảng Ngãi, 2026-08](https://luatsuquangngai.org/khong-gan-nhan-video-hinh-anh-ai-co-bi-xu-ly-hinh-su-khong/); [dykhoa, 2026-11](https://dykhoa.com/blog/influencer-ao-ai-co-phai-gan-nhan/)
- Article 11(3): the deployer (bên triển khai) must give clear notice when making public AI-generated or AI-edited text, audio, images or video that may cause confusion about the authenticity of an event or a character (nhân vật), unless the law provides otherwise. [Pháp Luật TP.HCM, 2026-05](https://plo.vn/huong-dan-moi-ve-viec-gan-nhan-nhan-biet-noi-dung-do-ai-tao-ra-post907577.html); [Luật sư Việt Nam, 2026-05](https://lsvn.vn/thong-bao-va-gan-nhan-nhan-biet-noi-dung-do-ai-tao-ra-the-nao-a172678.html)
- Decree 142/2026/NĐ-CP: signed 2026-04-30, effective 2026-05-01, published in Công báo no. 278 of 2026-05-18. [Công báo PDF](https://congbaocdn.chinhphu.vn/180507251028987904/2026/5/18/469480-1778814202_v1_1779067280_signed.pdf); [LuatVietnam, 2026-05](https://luatvietnam.vn/tin-van-ban-moi/tu-01-5-2026-noi-dung-ai-gia-giong-noi-hinh-anh-nguoi-that-phai-gan-nhan-186-108844-article.html)
- Decree Article 18(1) repeats the clear-notice duty and adds confusion about the origin of the content. [Thư Viện Pháp Luật](https://thuvienphapluat.vn/chinh-sach-phap-luat-moi/vn/ho-tro-phap-luat/chinh-sach-moi/111755/quy-dinh-moi-ve-thong-bao-va-gan-nhan-hien-thi-voi-noi-dung-do-ai-tao-ra-tu-ngay-01-5-2026)
- Article 18(2): an easily recognisable label is mandatory for AI audio, image or video in exactly two cases: (a) «mô phỏng hoặc giả lập ngoại hình, giọng nói của người thật»; (b) «tái hiện sự kiện thực tế». [Công báo PDF](https://congbaocdn.chinhphu.vn/180507251028987904/2026/5/18/469480-1778814202_v1_1779067280_signed.pdf); [LuatVietnam](https://luatvietnam.vn/tin-van-ban-moi/2-truong-hop-noi-dung-do-ai-tao-ra-bat-buoc-phai-gan-nhan-tu-01-5-2026-186-108836-article.html)
- Article 18(3) requirements for notice and label: clear, understandable and easy to recognise; given before or at the moment the viewer accesses the content; not designed to hide or weaken recognition of the content's nature; suited to the content type and delivery method; not significantly obstructing display or use. [Thư Viện Pháp Luật, English and Vietnamese text](https://thuvienphapluat.vn/van-ban/EN/Cong-nghe-thong-tin/Decree-142-2026-ND-CP-elaboration-on-Law-on-Artificial-Intelligence/707219/tieng-anh.aspx); [LuatVietnam](https://luatvietnam.vn/tin-van-ban-moi/2-truong-hop-noi-dung-do-ai-tao-ra-bat-buoc-phai-gan-nhan-tu-01-5-2026-186-108836-article.html)
- Article 18(4) exemptions: technical edits that improve audio or picture quality without changing the nature or main context; text processed for spelling, grammar, summary or translation without distorting the original. [Công báo PDF](https://congbaocdn.chinhphu.vn/180507251028987904/2026/5/18/469480-1778814202_v1_1779067280_signed.pdf); [noobclaw, 2026-10](https://noobclaw.com/vi/blog/quy-dinh-gan-nhan-ai-vi-2026/)
- Permitted forms (the deployer may choose): shown directly on the content; in the title, description or caption; on the platform interface; or by an audio announcement. For films, art programmes or creative content the notice may sit in the opening, ending, credits, description or accompanying material. [noobclaw](https://noobclaw.com/vi/blog/quy-dinh-gan-nhan-ai-vi-2026/); [Công báo PDF](https://congbaocdn.chinhphu.vn/180507251028987904/2026/5/18/469480-1778814202_v1_1779067280_signed.pdf); [LexNovum, 2026-06](https://lexnovum.com.vn/nghi-dinh-142-2026-nd-cp-huong-dan-luat-tri-tue-nhan-tao-2025-doanh-nghiep-can-luu-y-gi/)
- One commentator's reading: a platform's own AI label counts as a valid form under the "platform interface" option. This is opinion, not official guidance. [noobclaw](https://noobclaw.com/vi/blog/quy-dinh-gan-nhan-ai-vi-2026/)
- The Ministry of Science and Technology is to publish reference technical guidance on notice and label formats. [Thư Viện Pháp Luật](https://thuvienphapluat.vn/chinh-sach-phap-luat-moi/vn/ho-tro-phap-luat/chinh-sach-moi/111755/quy-dinh-moi-ve-thong-bao-va-gan-nhan-hien-thi-voi-noi-dung-do-ai-tao-ra-tu-ngay-01-5-2026)
- Who is a "bên triển khai": described as an organisation or individual using an AI system in professional or commercial activity (Law Art. 3(5)). [dykhoa](https://dykhoa.com/blog/influencer-ao-ai-co-phai-gan-nhan/)
- Penalties: the adopted law contains no fine amounts (Art. 29 refers to administrative or criminal handling); Decree 174/2026/NĐ-CP (signed 2026-05-15, effective 2026-07-01) does not contain the phrase "trí tuệ nhân tạo" according to one full-text check on 2026-09-27; a law firm states no dedicated administrative fine for a missing AI label exists yet. [noobclaw](https://noobclaw.com/vi/blog/quy-dinh-gan-nhan-ai-vi-2026/); [Luật Long Phan, 2026-11](https://luatlongphan.vn/gan-nhan-noi-dung-ai). Contradicted by pages citing fines up to 1 billion VND for individuals and 2 billion for organisations, figures that trace to the November 2025 draft law: [Luật Minh Khuê, 2026-03](https://luatminhkhue.vn/quy-dinh-bat-buoc-gan-nhan-minh-bach-cho-noi-dung-tao-bang-ai-tu-1-3-2026.aspx); [Tuổi Trẻ on the draft, 2025-11-21](https://tuoitre.vn/lan-dau-trinh-quoc-hoi-luat-ve-tri-tue-nhan-tao-phat-toi-da-2-ti-dong-hanh-vi-vi-pham-ve-ai-20251121085727822.htm)
- General false-information fine: Decree 174/2026 Art. 95(1)(a) sets 10 to 25 million VND for individuals who use social networks to share fake or untrue information (double for organisations). [Công an Cà Mau, 2026-07](https://congan.camau.gov.vn/ch26/1349-Canh-giac-voi-hanh-vi-loi-dung-tri-tue-nhan-tao-AI-de-gia-mao-video-hinh-anh-giong-noi-cua-nguoi-khac.html)
- Enforcement example: in March 2026 Điện Biên police fined the admin of a 54,000-follower fanpage for an 8-second AI video falsely showing a boy being kidnapped. [Người Lao Động, 2026-03-29](https://tuoitre.vn/nld/dang-tin-be-trai-bi-nguoi-la-bat-coc-de-tang-tuong-tac-keu-goi-quyen-gop-tu-thien-196260329162620265.htm)
- Lawyers caution that a missing "AI" word does not by itself establish a violation; it depends on whether the content falls into the notice or label cases. [Luật sư Quảng Ngãi](https://luatsuquangngai.org/khong-gan-nhan-video-hinh-anh-ai-co-bi-xu-ly-hinh-su-khong/)
- Decree 147/2024/NĐ-CP (effective 2024-12-25): platforms must verify accounts by Vietnamese mobile number or personal ID, and only verified accounts may post, comment or livestream; owners of accounts, pages and channels are responsible for the content on them and may not use names that could be confused with press outlets. [Bộ Tư pháp](https://www.moj.gov.vn/qt/tintuc/Pages/van-ban-chinh-sach-moi.aspx?ItemID=4919); [Báo Thái Nguyên](https://baothainguyen.vn/van-ban-chinh-sach-moi/202412/quy-dinh-ve-xac-thuc-tai-khoan-mang-xa-hoi-tu-25122024-2fb1cec/); [Phụ Nữ Việt Nam](https://phunuvietnam.vn/su-dung-mang-xa-hoi-co-trach-nhiem-bai-2-quy-dinh-moi-ve-livestream-ma-nguoi-kinh-doanh-online-can-biet-20241206135340024.htm)
- Decree 147/2024, as summarised by one legal database page: accounts, community pages and channels with 10,000 or more followers must notify their contact information to the ministry using Form 05; below 10,000 the notification is needed only to livestream or to take part in revenue-generating services. [Thư Viện Pháp Luật](https://thuvienphapluat.vn/van-ban/Cong-nghe-thong-tin/Nghi-dinh-147-2024-ND-CP-quan-ly-cung-cap-su-dung-dich-vu-Internet-thong-tin-tren-mang-480755.aspx?anchor=dieu_57)
- Google's Generative AI Prohibited Use Policy bars misrepresenting the provenance of generated content as solely human-made in order to deceive. [genmagic, read 2026-12-08](https://genmagic.co/blog/ai-video-commercial-use)

### Inferences
- Ambiguity 1 (which duty applies): the characters are not real people, so Article 18(2)(a) on its natural reading (and as law firms read it) does not apply. But viewers believing Út is a real child is exactly "confusion about the authenticity of a character", so the clear-notice duty in Art. 11(3) and 18(1) plausibly does. A stricter reading of "ngoại hình người thật" as "realistic human appearance" is possible; labelling visibly satisfies both readings.
- Ambiguity 2 (who is a deployer): an unmonetised hobby page run by an individual may sit outside "professional or commercial activity"; a Page that seeks monetisation or sells anything would sit inside. Complying now removes the question.
- A lone #VideoAI among other hashtags at the end of a long caption is weak against "clear, easy to recognise, not designed to hide". A plain sentence is stronger. Because the owner's silent-comedy rule forbids on-screen text, the workable combination is: Meta's AI label (platform interface) plus a caption line plus the Page intro.
- Draft caption line (Vietnamese, my wording): "Video tạo bằng AI. Út, Anh Hai, Ba, Mẹ và Bông là nhân vật hư cấu." plus #VideoAI.
- Draft Page intro line: "Chuyện vui nhà Út. Nhân vật hư cấu, hình ảnh tạo bằng AI, kịch bản do người viết."
- The realistic legal exposure is not the comedy itself but any clip that reads as a real incident (accident, kidnapping, illness, charity appeal). Keep stories obviously domestic and comic.

### Gaps
- No official guidance or case found on AI-generated fictional human characters under Article 11 or Decree 142; all interpretation above is from law-firm and media commentary.
- The Ministry's technical guidance on label wording was not found; no mandated wording or size was found.
- Whether a decree with specific fines for AI transparency violations was issued after September 2026 could not be confirmed.
- The exact article and conditions of the 10,000-follower contact notification in Decree 147/2024 need a direct read; the summary found is from a database page, and a September 2026 proposal about owners with one million or more total followers suggests the regime is being revised. [Doanh Nhân ASEAN, 2026-09](https://doanhnhanasean.com/de-xuat-quy-dinh-moi-lien-quan-den-mang-xa-hoi-nguoi-dung-co-tai-khoan-facebook-tiktok-can-chu-y-a329836.html)

## 6. Generator terms: Google Flow / Veo (free), Higgsfield, Dreamina

### Takeaway
Google does not claim ownership of Flow output and points commercial-use questions to its general terms and Prohibited Use Policy; nothing found forbids posting free-tier output on a Page, but every output carries SynthID and Google's child-safety filters are known to block photorealistic minors, which makes the toddler workflow fragile. Higgsfield's own pages conflict on commercial use for the free plan; Dreamina's terms reportedly describe non-commercial use.

### Cited Findings
- Flow access: age-verified users of 18 or over; without a subscription, basic generation and editing features with 50 credits a day. [Google Flow Help](https://support.google.com/flow/answer/16353333?hl=en&co=GENIE.Platform%3DAndroid)
- Watermarks: invisible SynthID on all Veo, Omni and Nano Banana outputs; a visible watermark can be added and is controlled by a "Visible watermarking" setting, with Google applying a visible mark in some cases (detail truncated in results). [Google Flow Help](https://support.google.com/flow/answer/16353333?hl=en&co=GENIE.Platform%3DAndroid); [toolcolumn, 2026-12](https://www.toolcolumn.com/learn/is-google-flow-free)
- Conflicting claim: an older guide says the free tier always adds a visible watermark and only the top plan is watermark-free inside Flow, and that removing it with third-party tools may breach Google's terms. [whiskailabs, 2026-06](https://whiskailabs.net/google-flow-veo-watermark-guide-2026/)
- Ownership and commercial use: Google's terms say it does not claim ownership of generated content; Flow Help refers commercial-use questions to the Terms of Service; use is also governed by the Generative AI Prohibited Use Policy. [professionalstoolkit, 2026-11](https://professionalstoolkit.com/articles/is-google-flow-free); [toolcolumn](https://www.toolcolumn.com/learn/is-google-flow-free)
- One comparison notes Google's terms do not say explicitly whether commercial use is permitted. [AI Studyhack, 2026-09](https://note.com/ai_studyhack/n/n4b67ba2812eb?hl=en)
- Prohibited Use Policy points relevant here: no impersonation of an individual without explicit disclosure in order to deceive; no claiming generated content was made solely by a human in order to deceive. [genmagic, read 2026-12-08](https://genmagic.co/blog/ai-video-commercial-use)
- Minors: Veo's API runs image-to-video with people set to adults only, so a start image with a child is likely to be rejected however innocent; a developer reported Veo 3.1 blocking every anchor image containing a child for a family commercial (2026-03); community answers describe a hard block on photorealistic children in the Gemini app; uploading or editing images with minors is unavailable in the EEA, Switzerland and the UK. [vdobloom, 2026-10](https://vdobloom.com/blog/why-veo-3-refuses-prompts/); [Google Developer forum, 2026-03](https://discuss.google.dev/t/veo-3-1-image-to-video-blocks-wholesome-commercial-storyboard-child-safety-false-positive/340040); [Gemini community thread](https://support.google.com/gemini/thread/401733506/i-need-to-generate-videos-of-minors-in-flow-but-it-prohibits-me-to-do-so-how-can-i-do-this?hl=en); [polytested, 2026-11](https://polytested.com/blog/google-veo-3-where-to-use-and-prompts)
- Google's safety filters enforce the Cloud Acceptable Use Policy, the Generative AI Prohibited Use Policy and its AI Principles on inputs and outputs. [Google Cloud documentation, 2026-12](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/responsible-ai-and-usage-guidelines)
- Credits are returned within about an hour when a generation fails or hits a safety filter. [polytested](https://polytested.com/blog/google-veo-3-where-to-use-and-prompts)
- Higgsfield: the free plan has no recurring credits and its generations can carry a visible watermark; its pricing guide (2026-10-24) marks commercial use as not included on Free, while Terms of Use section 4.4 and a help article do not tie commercial use to a plan. [novoads, 2026-12-27](https://novoads.ai/en/blog/is-higgsfield-free); [stacktruth, 2026-12](https://stacktruth.app/tools/higgsfield); [embeddings.au, 2026-12](https://embeddings.au/ai-video-generator/higgsfield/)
- Dreamina (CapCut): free output carries a visible watermark; its Terms of Service (updated 2026-01-22) describe the service as generally for private, non-commercial use; the 120 daily credits figure is for US accounts. [aliteq, 2026-12-28](https://aliteq.com/best-free-ai-video-generator); [mitpo, 2026-12](https://www.mitpo.io/blog/best-free-ai-video-generators)

### Inferences
- The context brief records that Flow accepted start images containing the toddler (Vietnam, December 2026). That conflicts with reports of blocking elsewhere, so the behaviour is region-, model- or time-dependent and can change without notice. Plan content that still works if child generation is refused on a given day, and do not try to trick the filter.
- Posting free Flow output on a Page is not prohibited by anything found. The one policy line that bites is provenance: letting viewers believe the clips are camera footage of a real family sits uncomfortably with the "do not misrepresent provenance in order to deceive" rule, which is one more reason to label.
- Higgsfield clips made on a paid plan (the owner bought credits) are on the safer side of the commercial-use conflict; that conflict concerns the free plan.
- Dreamina free tier is a poor fit for a Page aiming at monetisation.

### Gaps
- Google's Terms of Service and Prohibited Use Policy were not read directly; the minors section of the policy (beyond sexual content, which is banned everywhere) was not found verbatim.
- Whether free-tier Flow users can switch the visible watermark off is contradicted across sources.
- Whether Flow's policy for Vietnam explicitly allows or merely fails to block start images with minors is unknown.
- Higgsfield's and Dreamina's terms were not read directly.

## 7. Audience trust: backlash and growth cases (2025-2026)

### Takeaway
The pattern in reporting is consistent: audiences punish discovering late that a "person" was AI and reward or tolerate characters that say so up front; platforms and journalists target emotionally manipulative AI child content. No documented case of a comedy AI-family page being mass-reported was found, and no Vietnamese case of this exact type.

### Cited Findings
- Instagram explained its 2026 account-label rule by saying users told it they dislike finding out later that someone they took for real was AI-generated. [Gulf News, 2026-09](https://gulfnews.com/technology/media/instagram-cracks-down-on-ai-influencers-pretending-to-be-real-people-1.500659801)
- Removal case: "Emily Hart", an unlabelled photoreal persona, was removed by Instagram in February 2026; Meta cited its disclosure rule to reporters. Growth case: Aitana Lopez, openly presented as AI, kept growing and booking brand work. [instantdm, 2026-08](https://instantdm.com/blog/do-you-have-to-disclose-ai-influencer)
- Labelled characters with large audiences in late 2026: Kai Wing (about 224,000 Instagram followers) and Melina Bao (about 92,000) carry the self-applied "AI-generated profile" label; an AI "Grandma Martha, 81" cooking persona has about 105,000. [verifiedher directory, 2026-12](https://verifiedher.com/ai-influencers)
- Fact-checkers found that AI clips of a father at a child's hospital bed drew prayers from viewers who missed that the scene was fictional, even when an AI-media label was present. [Lead Stories, 2026-09](https://hoax-alert.leadstories.com/2026/09/fact-check-prebunk-dont-let-fake-father-daughter-hospital-scenes-put-your-judgment-in-a-coma.html)
- AI Reels of crying children "arrested" until viewers like and follow were reported as a grim slop genre on Meta's apps. [Yahoo News, 2026-10](https://www.yahoo.com/news/us/articles/metas-ai-reels-show-crying-081100383.html)
- General backlash: angry comment pile-ons under viral AI videos are now common, especially where content was made to deceive. [BBC feature republished, 2026-02](https://reportingscience.com/2026/02/03/ai-slop-is-transforming-social-media-and-a-backlash-is-brewing/)
- Vietnam: a viral AI clip of a "robot feeding a baby" (16 million views on Instagram) set off a strongly negative reaction, with the Vietnamese press tracing it to a channel that posts only generative-AI fantasy videos. [aFamily, 2026-05](https://afamily.vn/clip-robot-ai-cho-em-be-bu-sua-hut-16-trieu-view-khien-nhieu-nguoi-tranh-cai-su-that-the-nao-23626051019123925.chn)
- Survey figures circulating (62% would follow a disclosed AI influencer; 71% would unfollow on discovering undisclosed AI) come from a tool vendor's blog with no method shown; treat as unverified. [aiinfluencer.tools, 2026-03](https://aiinfluencer.tools/blog/ai-influencer-ethics-disclosure/)

### Inferences
- The Page's current position (most viewers think the family is real, most captions silent) is the high-risk configuration: discovery will come from a commenter, and the reaction is worse the later it comes and the larger the following.
- Disclosure style that fits the evidence: early, light and consistent, framed around the characters and the humour ("nhà Út là nhân vật hư cấu, làm bằng AI, kịch bản người viết"), not an apology and not hidden in hashtags.
- Labels do not stop every viewer from believing; avoiding sympathy or peril plots is what keeps a labelled page from being read as manipulative.
- With under 500 followers the cost of disclosing now is small; at 10,000 followers the same disclosure would be a public reversal.

### Gaps
- No controlled data on follower retention after an AI family or baby page discloses.
- No Vietnamese-press case of an AI family or AI baby comedy fanpage facing backlash, removal or loss of reach was found in the searches run; 404 Media, Rest of World and TechCrunch pieces on AI baby pages specifically did not surface.
- Whether Vietnamese parent audiences react more negatively than global audiences is unknown.

## 8. Monetisation later (Content Monetization eligibility)

### Takeaway
Meta allows AI as a tool and pays for original AI video; what disqualifies is unoriginal or mass-templated content and policy strikes. Label and originality hygiene now keeps the Page eligible; note that Reels under 10 seconds do not count for payouts.

### Cited Findings
- Facebook Content Monetization replaced Ads on Reels and the Performance Bonus after 2025-08-31 and is invite-only. [clipspeed, checked 2026-11-23](https://www.clipspeed.ai/blog/facebook-reels-monetization-2026.html)
- Baseline requirements: a Page or professional-mode profile; age 18 or over; residence and linked financial accounts in an eligible country; at least 30 days of activity; original content and authentic engagement under the Partner Monetization Policies. [post2all, 2026-12](https://www.post2all.com/blog/facebook-content-monetization-requirements); [creatorpolicylog, checked 2026-12-13](https://creatorpolicylog.com/guides/how-to-get-monetized-on-facebook/)
- The Partner Monetization Policies permit creators to use any tool, AI included; only content the creator made, helped make or appears in can be monetised. [AIFilm, 2026-12](https://aifilm.shorttalesforyou.com/facebook-monetization-ai-videos/); [versely, 2026-12](https://www.versely.studio/blog/meta-content-monetization-program-for-ai-creators)
- Reels must be public, original and at least 10 seconds; views under 5 seconds and repeat views are not qualified views (Meta tips dated 2026-03-30). [usenaive, 2026-12](https://usenaive.ai/blogs/does-facebook-pay-for-ai-videos); [clipspeed](https://www.clipspeed.ai/blog/facebook-reels-monetization-2026.html)
- Reels previously posted on Facebook are not eligible. [post2all](https://www.post2all.com/blog/facebook-content-monetization-requirements)
- A limited-originality violation usually means 90 days without monetisation, and unpaid earnings may be withheld. [AIFilm](https://aifilm.shorttalesforyou.com/facebook-monetization-ai-videos/); [post2all](https://www.post2all.com/blog/facebook-original-content-rules)
- 2026-12-17 mass-produced content rule (see section 3). [creatorpolicylog](https://creatorpolicylog.com/platforms/meta/)
- Monetisation pages do not list the AI label as a reason to refuse payment; realistic AI needs the label to stay recommendable. [usenaive](https://usenaive.ai/blogs/does-facebook-pay-for-ai-videos); [versely](https://www.versely.studio/blog/meta-content-monetization-program-for-ai-creators)
- Static or near-static videos, very short loops, and posts marked as false information, clickbait or sensationalist are described as unsuitable or at risk for monetisation. [lumiflo, 2026-11](https://lumiflo.io/creators/facebook-content-monetization/)

### Inferences
- The 8-second Flow clips are fine for reach and follows but would not earn; for a monetised future keep the main catalogue at 10 seconds or more.
- Replays (30k of the top Reel's 76.7k plays) inflate plays but would not be paid.
- Choices that could disqualify later: accumulating unlabelled-AI restrictions, a limited-originality flag from re-cutting old Reels, templated daily series, engagement bait and anything flagged as false information.
- Generator terms matter at this stage: use tools whose terms allow commercial use for the plan actually used.

### Gaps
- Whether Vietnam is currently an eligible country for Content Monetization, and the follower or view thresholds for an invitation, were not confirmed.
- No Meta statement found on whether Page-level "AI-generated Page" status affects invitation to monetisation.

## 9. Practical checklist per Reel

### Takeaway
Per Reel: correct file, AI label on, honest caption with one plain disclosure line, no bait, child-safe scenes, then a one-minute check after publishing. Per Page (once): Page label, intro line, recommendation status check, comment auto-reply review.

### Cited Findings
- AI label toggle location and Page label via Edit Page: see section 1. [A Digital Boom](https://adigitalboom.com/news/facebook-instagram-unlabelled-ai-content-reach/)
- Bait and caption rules: see section 3. [synlighetsverket](https://synlighetsverket.se/en/insights/hur-fungerar-algoritmerna-i-sociala-medier); [lumiflo](https://lumiflo.io/creators/facebook-content-monetization/)
- A practical guide advises plain captions, no links, few capitals and up to five relevant hashtags. [creatorssuite, 2026-12](https://creatorssuite.ai/blog/facebook-reels-not-getting-views)
- Vietnamese notice may sit in the caption or description and must be clear and not hidden: see section 5. [noobclaw](https://noobclaw.com/vi/blog/quy-dinh-gan-nhan-ai-vi-2026/)

### Inferences
Before publishing:
1. File: original export from the generator or the project's own edit; no other platform's logo; provenance marks left as they are.
2. Content check (10 seconds): children fully clothed; nobody hits or hurts a child; no peril or distress hook; nothing staged as a real news-like event; Bông does only what a real dog does (owner's rule).
3. Caption: one or two lines describing the joke; disclosure line "Video tạo bằng AI, nhân vật hư cấu."; up to about five relevant hashtags including #VideoAI. No "xem đến cuối", "thả tim nếu", "tag", "chia sẻ ngay", "bình luận CÓ", no unrelated long text.
After publishing (owner, about one minute):
4. Open the Reel in the Facebook app or Meta Business Suite and switch on the AI label, because the Windsor action cannot set it. Confirm the post shows "AI content".
5. Once a week: open recommendation status; fix anything listed.
Once for the Page (needs owner approval): add "AI-generated Page"; add the intro line; label the 23 existing Reels; pin a short explainer.
Answering "is this AI?" (draft Vietnamese replies, my wording):
- "Dạ đúng rồi ạ, nhà Út là nhân vật hư cấu, hình ảnh tạo bằng AI, còn chuyện thì tụi mình tự viết. Cảm ơn bạn đã xem nha!"
- If someone is upset: "Cảm ơn bạn đã góp ý. Page luôn ghi rõ đây là video AI và nhân vật hư cấu, tụi mình chỉ mong mang lại tiếng cười cho cả nhà."
- Never reply that the family is real, and check that Facebook's automatic comment replies do not imply it.

### Gaps
- No source specifies wording Meta's classifiers treat as bait in Vietnamese; the phrases listed are translations of the English categories.
- Not confirmed whether the assistant can set the AI label through the owner's browser session without a new approval step; treat as an owner action until agreed.
- Facebook's automated comment-reply feature: no source found on how it answers "is this real?" questions.

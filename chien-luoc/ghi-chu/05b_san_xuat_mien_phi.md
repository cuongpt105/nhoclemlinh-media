# 05b. Free production of consistent-character AI video (late December 2026, Vietnam)

Researcher notes, written 2026-12-28. Method: 28 web searches, search-result text only (no page fetches were allowed tonight), so every figure below is as reported in a search snippet on the date shown and should be re-checked on the live page before it is relied on. "Verified by hand" means the owner/coordinator checked it in Google Flow on 2026-12-28 (see 00_boi_canh.md). All arithmetic is mine unless a source is given. Notes are in English for the report writer; the final deliverable is to be written in Vietnamese.

Three findings the writer should not miss:
1. Google Flow at 360p costs one third of 720p (1 credit/s vs 3 credits/s), so 50 credits buy 50 s of 360p Omni video per day against 16 s at 720p. Whether an upscaled 360p clip is good enough for a Reel is the single highest-leverage test.
2. Nano Banana images inside Flow cost zero credits, and Flow's frames-to-video accepts a first AND a last frame on the free tier. Keyframes are free; only the motion between them costs credits.
3. Since 2 December 2026 Meta stops recommending realistic AI content that has no AI label, and Facebook Pages that regularly feature an AI-generated person are expected to carry an "AI-generated Page" label. This page (photorealistic cast, launched 6 December) is squarely in scope.

---

## 1. Google Flow free tier as of December 2026

### Takeaway
One Google account gets 50 credits a day with no rollover. Omni Flash 1.2 is billed per second (1 credit/s at 360p, 3 credits/s at 720p, clips of 3 to 10 s on free); Veo 3.1 Lite is a flat 10 credits for a 4, 6 or 8 s clip at 720p. Free video can be refused at about 14:00-17:00 UTC, which is 21:00-24:00 in Vietnam. Images (Nano Banana) cost no credits. In Vietnam the visible sparkle watermark cannot be switched off below the AI Ultra plan.

### Cited findings
Credits and prices
- 50 credits/day for every account, unused credits do not roll over; free tier is Omni Flash 1.2 clips of 3 to 10 s; video may be unavailable for non-subscribers at about 2 PM to 5 PM UTC (page about 21 Dec 2026) | [Zemith](https://www.zemith.com/en/learn/google-flow-pricing)
- Google's credits page (read 15 Nov 2026): Omni Flash 1.2 up to 10 s costs 1 credit/s at 360p and 3 credits/s at 720p; seconds 11 to 15 cost 2 and 6 credits/s and are for subscribers only | [nhimg.org](https://nhimg.org/google-gemini-omni-and-flow-explained)
- 8 s Omni Flash 1.2 = 8 credits at 360p or 24 at 720p; one Veo 3.1 Lite output = 10 credits (5 on Ultra); retries and multiple outputs each cost more (about 1 Dec 2026) | [The GenAI Magazine](https://thegenaimagazine.com/google-flow-pricing-2026-credits-cost-per-video). This matches what was verified by hand on 28 Dec (12 credits for 4 s and 24 for 8 s at 720p; Veo 3.1 Lite 10 credits).
- Per-second ladder at 360p: 3 credits for 3 s rising by 1 per second to 10 credits for 10 s; at 720p 9 credits for 3 s rising by 3 per second to 30 for 10 s (hands-on note, about 9 Nov 2026) | [note.com bochibochi_ai](https://note.com/bochibochi_ai/n/n1357abee59d3?hl=en)
- Veo 3.1 Lite: 4, 6 or 8 s at 720p for all users, 10 credits per clip (5 on Ultra) (checked 15 Dec 2026, US) | [WaveSpeed](https://wavespeed.ai/blog/cost-and-billing/google-flow-pricing-2026/)
- Model line-up changed in December: Veo 3.1 Fast and Quality were retired on 5 Dec 2026 and the cheaper Omni Flash 1.1 disappeared about 8 Dec 2026, leaving Omni Flash 1.2 and Veo 3.1 Lite | [Zemith](https://www.zemith.com/en/learn/google-flow-pricing), [unstar.app](https://unstar.app/blog/google-flow-omni-flash-1-1-removed-30-credits-per-video-reviews-2026)
- Older tutorials warn that a single request could default to two outputs, each charged separately (Oct 2026) | [lazykiwi](http://lazykiwi.ai/blog/google-flow-veo-tutorial)
- Failed generations are not charged (Dec 2026) | [unstar.app](https://unstar.app/blog/google-flow-omni-flash-1-1-removed-30-credits-per-video-reviews-2026)

Reset
- The daily refresh is triggered by the account's first generation, not by midnight; Google's own example is first use on 12 August, next 50 on 13 August (Dec 2026) | [felloai](https://felloai.com/google-flow/)
- Reviewers describe it as a rolling clock: the next 50 arrive 24 h after the first spend of the cycle (Oct-Nov 2026) | [aialleyway](https://aialleyway.com/google-flow-free/), [aiflowmatrix](https://aiflowmatrix.com/google-flow-credits/)
- Google states the refresh in calendar dates and gives no universal time or time zone (checked 15 Dec 2026) | [WaveSpeed](https://wavespeed.ai/blog/cost-and-billing/google-flow-pricing-2026/), [aitecharchive](https://aitecharchive.com/articles/google-flow-50-free-credits-veo-3-1-guide-2026)

Peak-hour lockout
- Google's Flow documentation says non-subscribers may be unable to generate video at roughly 2 PM to 5 PM UTC; image generation and the Flow Agent keep working during the block (about 1 Dec 2026) | [aitecharchive](https://aitecharchive.com/articles/google-flow-50-free-credits-veo-3-1-guide-2026), [cirrela](https://cirrela.com/best/google-flow-free-credits)

What is free
- Free users get text to video, frames to video (web only), ingredients to video and video-to-video editing on Omni Flash 1.2, both aspect ratios, 3 to 10 s; no extend, no video upscale (about 17 Dec 2026) | [metacreations](https://metacreations.com/ai-video/google-flow-review/)
- Frames to video takes one image as the first frame, or two as first and last frame (about 8 Dec 2026) | [Forpus](https://forpusyazilim.com/en/blog/what-is-google-flow)
- Free plan list also names Scenebuilder, Characters, Avatars, Agent, 2K image upscaling and use of Tools (read 1 Dec 2026) | [trendarium](https://trendarium.com/google-flow/)
- Extension, clips of 11 to 15 s, and upscaling to 720p/1080p need Google AI Plus or higher (checked 15 Dec 2026) | [WaveSpeed](https://wavespeed.ai/blog/cost-and-billing/google-flow-pricing-2026/), [swapbiswas](https://swapbiswas.com/blog/google-flow/)
- Veo 3.1 Lite has no extend; ingredients mode on Veo is 8 s only | [Zemith](https://www.zemith.com/en/learn/google-flow-pricing), [RefVid](https://refvid.com/google-flow-ai-video)
- With a first and last frame, an Omni clip can be at most 10 s | [Blyth](https://blyth.ai/models/google-deepmind/gemini-omni-flash-1-2/image-to-video), [google-gemini/gemini-skills](https://github.com/google-gemini/gemini-skills/blob/main/skills/gemini-omni-flash-api/SKILL.md)

Images inside Flow
- Images do not use Flow credits; without a plan the image limits table allows up to 20 Nano Banana 3 images a day at 1K and up to 400 a day across Nano Banana 2.1 and Nano Banana 2 Lite (about 27 Dec 2026) | [saascrmreview](https://saascrmreview.com/google-flow-free/), [felloai](https://felloai.com/is-nano-banana-free/)

Watermark
- Every Flow output made with Veo, Omni or Nano Banana carries an invisible SynthID watermark (official help page) | [Google Flow Help](https://support.google.com/flow/answer/16353333)
- Google added a visible-watermark toggle on 14 Aug 2026, but in India, South Korea and Vietnam only AI Ultra subscribers get it; everyone else in those countries keeps the visible mark automatically | [Kompozy](https://kompozy.io/news/gemini-visible-watermark-controls), [Yahoo Tech / Tom's Guide](https://tech.yahoo.com/ai/gemini/articles/google-gemini-just-made-easy-153511597.html), [nereo](https://www.nereo.io/blog/google-flow-not-available-in-your-country)
- Files keep SynthID and C2PA Content Credentials metadata whether the visible mark is on or off | [Yahoo Tech / Tom's Guide](https://tech.yahoo.com/ai/gemini/articles/google-gemini-just-made-easy-153511597.html)
- A third-party tool page concedes that Google's terms for Flow and Gemini may restrict removing its marks | [flowaistudio](https://flowaistudio.org/flow-ai-watermark-remover)

Commercial use
- Google's help gives no yes/no on commercial use; it points to the Terms of Service, under which Google does not claim ownership of generated content (captured 27 Oct 2026) | [frankhoubre](https://frankhoubre.com/en/blog/google-flow-avis), [novoads](https://novoads.ai/en/blog/best-free-ai-video-generators)

Minors and people
- Flow is for users aged 18+ in supported countries | [WaveSpeed](https://wavespeed.ai/blog/cost-and-billing/google-flow-pricing-2026/)
- Google's availability page lists, as unsupported in every region, editing uploaded videos of identifiable minors and videos of prominent people (Dec 2026) | [swapbiswas](https://swapbiswas.com/blog/google-flow-prominent-people-error/), [nereo](https://www.nereo.io/blog/google-flow-not-available-in-your-country)
- Veo's developer documentation has a "Child" safety category that rejects requests depicting children unless the project is allow-listed | [Google Cloud docs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/responsible-ai-and-usage-guidelines)
- A troubleshooting guide (April 2026) reports Flow refusing start images that "may contain a minor", sometimes even images Flow itself generated | [apipass](https://apipass.dev/blogs/google-flow-errors-troubleshooting-guide). Contradicted for this project by the hand test on 28 Dec 2026, in which Flow accepted start frames containing the toddler.

### Inferences
- Peak lockout 14:00-17:00 UTC equals 21:00-24:00 Vietnam time (UTC+7), exactly the window the owner noticed. Generate between early morning and about 20:00 local.
- Because the refresh clock starts at the first generation, start each day's first generation at the same early hour (for example 07:00-09:00). If the first spend drifts later each day the window can slide into the evening lockout.
- Daily ceilings from 50 credits, zero retries: Omni 360p 50 s (five 10 s clips); Omni 720p 16 s (two 8 s clips, 48 credits); Veo 3.1 Lite 40 s (five 8 s clips, but it obeyed the script badly in the hand test).
- Useful mixes: (a) two 360p 8 s drafts (16) + one 720p 8 s final (24) + one Veo Lite clip (10) = 50; (b) one 16 s Reel at 720p from two chained 8 s Omni clips = 48 with no retry margin; (c) if upscaled 360p is acceptable, three 16 s Reels a day = 48 credits.
- Always set outputs to 1 per request and read the credit figure on the button before confirming.
- In Vietnam the sparkle watermark is a fixed feature of free output. Treat it as permanent: do not inpaint or mask it. A page that must label AI content anyway (section 10) loses nothing by keeping it.
- Toddler frames are accepted today but sit next to an active child-safety filter. Keep every prompt plainly domestic and fully clothed, and if a frame is refused, switch to an idea led by Ba, Mẹ or Bông instead of trying to get around the filter.

### Gaps
- I could not read the exact wording of Google's terms on removing the visible watermark, nor Flow's own text on images of minors; both come second-hand.
- Whether the Vietnam free tier differs in credits or models from the US figures (most pages checked the US) is unconfirmed, though the hand test matches the US price list.
- Whether Omni Flash 1.2 exposes a seed or "reuse prompt" control that would let a 360p draft be re-rendered identically at 720p: not found.
- Exact 9:16 pixel size of a 360p clip (assumed 360x640): not confirmed.

---

## 2. Is a 360p Omni Flash clip usable after free upscaling?

### Takeaway
8 credits for 8 s at 360p is confirmed, but Flow's own free 360p-to-720p upscale is for subscribers only, so a free user downloads the 360p original and must upscale locally. ffmpeg Lanczos is instant on a 2-core CPU; Real-ESRGAN ncnn has no real CPU path and no usable speed figure was found. Sources that tested upscaled 360p call it a drafting route, not a substitute for native 720p.

### Cited findings
- Upscaling to 720p or 1080p costs 0 credits for clips up to 10 s but only for subscribers (about 1 Dec 2026) | [aiflowmatrix](https://aiflowmatrix.com/google-flow-credits/), [metacreations](https://metacreations.com/ai-video/google-flow-review/)
- On a free account the download menu for a 360p clip offered a GIF and the 360p original, with "720p Upscaled" behind an upgrade prompt (about Oct 2026) | [aialleyway](https://aialleyway.com/gemini-omni/)
- A developer who published side-by-side demos says an upscaled 360p clip is not the same picture as a native 720p one and recommends native 720p for clips that matter (Aug 2026, Omni 1.1) | [useapi.net](https://useapi.net/blog/260826)
- Google's recommended workflow: draft at 360p or 720p, fix details by conversational edit, upscale only the keeper (Nov 2026) | [Incrypted](https://incrypted.com/en/gemini-omni-1-2-flash-overview-and-guide/)
- Real-ESRGAN's portable ncnn build runs through Vulkan; the manual video workflow is extract frames with ffmpeg, upscale the folder with the realesr-animevideov3 model at scale 2, then re-encode | [Real-ESRGAN docs](https://huggingface.co/spaces/guetLzy/Real-ESRGAN-Demo/blob/main/docs/anime_video_model.md?code=true)
- Without a GPU the ncnn tools fall back to llvmpipe software rendering instead of acceleration | [VSGAN-tensorrt-docker README](https://github.com/cyl0/VSGAN-tensorrt-docker)
- For scale, one user reported about an hour of GPU time to upscale roughly 20 s of SD video to 4K | [aireiter](https://aireiter.com/hi/blog/real-esrgan-guide-download-gui)

### Inferences
- Practical free path: `ffmpeg -i in.mp4 -vf "scale=720:1280:flags=lanczos,unsharp=5:5:0.5" -c:v libx264 -crf 18 -preset slow -c:a copy out.mp4`. This takes seconds for an 8 s clip on 2 cores. It adds no detail; faces and fur will look soft next to native 720p.
- Real-ESRGAN on a 2-core box without GPU would process 192 frames (8 s at 24 fps) through software Vulkan. Expect minutes per clip at best and possibly far longer; the general-purpose and anime models can also give skin a plastic look. Benchmark one clip before planning around it.
- Recommended use of 360p: (1) as the cheap obedience test for a prompt and start frame (8 credits), then spend 24 credits on the 720p take only when the 360p draft does the right thing; (2) run one A/B on the page: same idea, one native 720p and one Lanczos-upscaled 360p, and compare 3-second hold and average watch time. Facebook recompresses Reels and most viewing is on phones, so the softer clip may perform the same, but that is untested.
- A punch-in crop on a 360p source makes softness worse; avoid punch-ins on upscaled clips.

### Gaps
- No dated benchmark for Real-ESRGAN ncnn on CPU only; no source comparing upscaled 360p Omni 1.2 against native 720p for vertical social video.
- Whether Facebook treats 720x1280 produced from 360p differently in ranking: no source.

---

## 3. Other Google surfaces: Vids, Gemini app, YouTube, AI Studio

### Takeaway
Only Google Vids adds meaningful free video on top of Flow: about 60 s of Omni 1.2 Flash a month in clips of 3 to 15 s on a personal account. The Gemini app needs a paid plan, the API/AI Studio has no free video tier, and the YouTube Shorts/Create route is mobile-first with unpublished limits and no confirmed Omni availability in Vietnam.

### Cited findings
- Google Vids: since 5 Nov 2026 the model is Gemini Omni 1.2 Flash; personal accounts get 60 s of AI video a month in clips of 3 to 15 s, which Google's launch post phrased as up to three 15 s videos a month (about 7 Dec 2026) | [projedefteri](https://projedefteri.com/en/blog/is-google-vids-free/), [bonega](https://bonega.ai/en/blog/google-veo-3-1-free-4k-ai-video-generation-2026)
- Earlier in 2026 Vids allowed 10 free generations a month; that figure is superseded (Sep-Oct 2026 pages) | [whizi](https://whizi.io/resources/is-veo-3-free/)
- One December comparison lists Vids as 4 videos a month, "25 until Jan 31, 2027", citing a Google blog (single source, about 22 Dec 2026) | [morphed.app](https://morphed.app/blog/best-free-ai-video-generators)
- Vids can generate a clip from images and reportedly outputs 1080p | [morphed.app](https://morphed.app/blog/best-free-ai-video-generators), [vidpal](https://www.vidpal.ai/blog/can-gemini-make-videos-2026)
- Gemini app: video needs Google AI Plus, Pro or Ultra (from 4.99 USD/month, US price) (Dec 2026) | [felloai](https://felloai.com/best-free-ai-video-generators/), [magichour](https://magichour.ai/blog/can-gemini-make-videos)
- Gemini API / AI Studio: no free tier for Veo or Omni video (about 14 Dec 2026) | [freakyjolly](https://freakyjolly.com/is-veo-free/)
- YouTube Shorts and the YouTube Create app offer Omni Flash free to users 18+, clips up to 10 s, daily limits not disclosed | [findskill](https://findskill.ai/blog/gemini-omni-youtube-shorts-tutorial/), [genape](https://genape.ai/blog/gemini-omni-guide)
- Omni in YouTube Create was limited to phones in the US, Canada, Australia, New Zealand and India (Sep-Oct 2026); a December page says 13 countries without listing them | [shortsfast](https://shortsfast.com/blog/free-ai-youtube-shorts-generator-options-2026/), [morphed.app](https://morphed.app/blog/best-free-ai-video-generators)

### Inferences
- Vids is worth one test this week: its 15 s single take is almost a whole silent Reel in one generation, something Flow free cannot do (10 s cap). At 60 s a month that is four hero clips.
- Vids quota is counted in seconds or videos per month inside Vids, Flow in daily credits, so they appear to be separate pools on the same Google account. No source states this explicitly.
- YouTube Shorts/Create does not fit the laptop-Chrome workflow and may not offer Omni in Vietnam; skip unless the owner wants to try on his phone.

### Gaps
- Whether Vids AI video generation is enabled for personal accounts in Vietnam, whether it accepts a start frame containing the toddler, and whether its output carries a visible watermark in Vietnam: not found.
- Conflict on the Vids allowance (60 s vs three videos vs "25 until 31 Jan 2027"): check the counter in the Vids UI.

---

## 4. Other free tiers usable from Vietnam

### Takeaway
Nothing else matches Flow for this page. The second-best allowance (Dreamina/Seedance) blocks uploads that contain realistic human faces, which removes it for Út, Ba and Mẹ; most other free tiers are 540p, watermarked and non-commercial, or are one-time trials.

### Cited findings
Dreamina / Seedance / CapCut (ByteDance)
- Dreamina's free-credits page: US free accounts get 120 credits a day and other regions differ; paid plans add watermark-free downloads (page dated 22 Oct 2026, still quoted 18-24 Dec 2026) | [WaveSpeed](https://wavespeed.ai/blog/posts/best-free-ai-video-generators-2026/), [Aliteq](https://aliteq.com/how-to-use-seedance)
- No page states the free amount for Vietnam (Vietnamese-language check, about 2 Dec 2026) | [bigocoding](https://bigocoding.com/bai-viet/gia-va-tin-dung-seedance/). A Vietnamese Dreamina marketing page from mid-2026 mentions 225 free daily credits without naming a region | [Dreamina vi-vn](https://dreamina.capcut.com/vi-vn/ai-video/guide-for-everyday-creators-ai-video)
- Per-second prices at 720p on 23 Nov 2026: Seedance 2.5 = 37 credits, 2.0 = 17, 2.0 Fast = 8, 2.0 Mini = 5 | [bigocoding](https://bigocoding.com/bai-viet/gia-va-tin-dung-seedance/)
- Free downloads carry the Dreamina watermark (4 Nov 2026) | [AI Media Studio](https://www.ai-media-studio.com/dreamina-pricing)
- Seedance 2.0 went live in CapCut (app, desktop, web) starting with Vietnam among the first countries (23 Mar 2026), and Dreamina's official account said uploads containing realistic human faces are blocked for compliance reasons | [Dreamina AI on X](https://x.com/dreamina_ai/status/2037080616093835319)
- The block applies to any photorealistic face in a reference image or video, including convincing AI-generated faces; Dreamina shows a face-detected message (Sep 2026) | [seedrouter](https://seedrouter.ai/blog/seedance-real-person-error), [aicreatoru](https://aicreatoru.com/blog/seedance-open-explained-the-ai-video-model-built-for-real-faces-and-a-real-extend-button)
- BytePlus's official guide (updated about 22 Dec 2026) confirms Seedance 2.0, 2.5 and 2.6 do not accept direct uploads with real human faces and offers preset digital characters or authorised assets instead | [BytePlus docs](https://docs.byteplus.com/en/docs/modelark/seedance-portrait-asset-guide)

PixVerse
- Free Basic plan: 60 sign-up credits plus 30 a day that expire at the end of each UTC day; output up to 540p with watermark; terms limit free output to non-commercial use (24 Dec 2026) | [saascrmreview](https://saascrmreview.com/pixverse-review/)
- V6 is billed per second: 5/7/9/18 credits without audio and 7/9/12/23 with audio at 360p/540p/720p/1080p (early Nov 2026) | [toolcolumn](https://www.toolcolumn.com/tools/pixverse)
- A hands-on review found 30 credits buy one short, silent, watermarked clip a day (about 5 Dec 2026) | [aiprotivity](https://www.aiprotivity.com/pixverse-review/)

Kling, Hailuo, Vidu, Luma, Runway, Pika
- Kling: Basic plan lists no daily or monthly credits; its FAQ mentions monthly free credits claimable at login, valid 31 days, amount unpublished; watermark; no commercial use on free (Dec 2026) | [aitoolsbakery](https://aitoolsbakery.com/blog/ai-video-generator-pricing-compared/), [imagine.art](https://www.imagine.art/insights/best-free-ai-video-generators). The widely repeated "66 credits a day" comes from Kling's purchase rate, not a free grant | [WaveSpeed](https://wavespeed.ai/blog/posts/best-free-ai-video-generators-2026/)
- Hailuo: one-time welcome credits that expire after 3 days; watermark; commercial use on paid plans only (Dec 2026) | [morphed.app](https://morphed.app/blog/best-free-ai-video-generators)
- Vidu: sign-up and daily login credits of unpublished size; free rate 2 credits/s on Q4 at 540p; watermark; no commercial use (Dec 2026) | [morphed.app](https://morphed.app/blog/best-free-ai-video-generators). Other trackers report 80 credits a month plus a slow unlimited off-peak queue (Nov 2026) or 40 a month (Oct 2026) | [lumefield list](https://github.com/lumefield/free-video-generators), [vuela](https://vuela.ai/blog/best-free-ai-video-generators-2026)
- Luma: a small daily draft allowance up to 720p, watermark, personal use only, no audio on free (Nov-Dec 2026) | [thedaycurrent](https://thedaycurrent.com/ai/best-free-ai-image-to-video-tools), [liveavatar](https://www.liveavatar.com/blog/best-free-ai-video-generators-free-plans)
- Runway: 125 one-time credits; allows commercial use on every plan. Pika: no free credits (Dec 2026) | [morphed.app](https://morphed.app/blog/best-free-ai-video-generators), [whichoneisreal](https://whichoneisreal.com/compare/best-free-ai-video/)

Wan / Qwen (Alibaba), Hunyuan, Hugging Face
- Wan's own site has a free plan that runs one video at a time with daily check-in credits of unpublished amount; watermark removal and 1080p are paid (Dec 2026) | [morphed.app](https://morphed.app/blog/best-free-ai-video-generators)
- Qwen Chat: about one video a day (40 daily credits, 25 per video) (Sep 2026) | [thehype.news](https://thehype.news/best-free-ai-video-generator/)
- Wan 2.2 open weights (Apache 2.0) are unlimited locally but need a GPU (24 GB for the full model; smallest variant about 8 GB); HunyuanVideo 1.5 needs about 13.6 GB VRAM | [liveavatar](https://www.liveavatar.com/blog/best-free-ai-video-generators-free-plans), [theairankings](https://theairankings.com/best-free-ai-video-generator/)
- Hugging Face ZeroGPU Spaces: about 2 minutes of GPU a day, 5 with a free account, often 480p (Sep 2026) | [thehype.news](https://thehype.news/best-free-ai-video-generator/)

Meta AI, Grok, Sora
- Meta AI / Vibes: free video within a daily limit Meta does not publish; make or upload an image and tap Animate; not available everywhere; no published resolution or watermark rule (checked 22 Dec 2026) | [ismailblogger](https://ismailblogger.com/blog/meta-ai-video-generator/), [morphed.app](https://morphed.app/blog/best-free-ai-video-generators). Reported as clips of about 10 s with strict filters on real faces (Sep 2026) | [thehype.news](https://thehype.news/best-free-ai-video-generator/)
- Grok Imagine: xAI publishes no free number; reports conflict between a few clips a day and no free video at all (Nov 2026); one tracker says free generation ended in March 2026 | [picassoia](https://blog.picassoia.com/grok-imagine-video-limit-per-day-free-limits-length-and-alternatives), [theairankings](https://theairankings.com/best-free-ai-video-generator/)
- Sora: reported as discontinued by November 2026 | [theairankings](https://theairankings.com/best-free-ai-video-generator/)

General
- A November 2026 directory states that every hosted free tier watermarks output except Adobe Firefly and Krea, and that none allow commercial use on the free plan | [lumefield list](https://github.com/lumefield/free-video-generators)

### Inferences
- Dreamina/CapCut cannot animate frames that show Út, Anh Hai, Ba or Mẹ. It could still supply face-free inserts (Bông alone, a prop close-up, hands only) or a text-to-video cutaway, but those carry a Dreamina watermark, and mixing a second watermark and a different image style into an 8-16 s Reel is unlikely to be worth it.
- PixVerse, Kling, Vidu, Hailuo and Luma free output is non-commercial and watermarked; for a page whose goal is growth and eventual monetisation, treat them as off limits rather than grey.
- Meta AI Animate is the only other candidate worth a 10-minute test: it is free, native to Facebook and takes an uploaded still, but its face filters may reject the cast and its quota is unknown.

### Gaps
- Not covered by any result: Leonardo, Genspark, Higgsfield's renewable free allowance, CapCut's own free video credits in Vietnam, Hunyuan's hosted free tier, Sora app status in Vietnam.
- Dreamina's daily credit amount for a Vietnam account, and its terms on commercial use of free output (snippet was cut off).
- Whether Meta AI video generation is available in Vietnam, and whether Dreamina's face block also applies to image generation with Seedream.
- Rules on children for each third-party tool were not found beyond the face blocks above.

---

## 5. Free seconds per day and recommended stack (one honest account per service)

### Takeaway
Realistic daily capacity for this cast is Flow only: 16 s native 720p, or up to 50 s at 360p, plus about 2 s a day averaged from Google Vids. Everything else is either blocked for realistic faces, non-commercial, or a trial.

### Table (my arithmetic from the cited prices; assumes zero failed takes)
| Service (one account) | Free allowance, date | Seconds per day | Resolution | Visible watermark | Native audio | Image-to-video with this cast | Commercial use on free | Desktop browser |
|---|---|---|---|---|---|---|---|---|
| Google Flow, Omni Flash 1.2 at 720p | 50 credits/day, Dec 2026 | 16 (two 8 s) | 720p | Yes in Vietnam (sparkle) | Yes | Yes, verified by hand 28 Dec | Not stated; Google ToS, no ownership claim | Yes |
| Google Flow, Omni Flash 1.2 at 360p | same pool | 50 (five 10 s) | 360p | Yes in Vietnam | Yes | Yes | same | Yes |
| Google Flow, Veo 3.1 Lite | same pool | 40 (five 8 s) | 720p | Yes in Vietnam | Yes | Yes, but weak obedience in hand test | same | Yes |
| Google Vids, Omni 1.2 Flash | about 60 s/month, Dec 2026 | about 2 (use as 4 x 15 s) | reported 1080p | Unknown | Yes | Untested | Not found | Yes |
| Dreamina, Seedance 2.0 Mini | 120 credits/day US; Vietnam unpublished | 24 (US figure, 5 credits/s) | 720p | Yes | Yes | No: realistic faces blocked | Not confirmed | Yes |
| PixVerse V6 | 30 credits/day, Dec 2026 | about 3-4 with audio | 540p max | Yes | Yes, costs more | Untested | No | Yes |
| Qwen Chat (Wan) | about 1 clip/day, Sep 2026 | about 5 | not published | Not found | Not found | Untested | Not found | Yes |
| Wan site | daily check-in credits, amount unpublished | unknown | 1080p paid | Yes | Not found | Untested | Not stated | Yes |
| Vidu | daily login credits, amount unpublished | unknown | 540p | Yes | Yes (Q3/Q4) | Untested | No | Yes |
| Luma | small daily draft allowance | about 1 clip | up to 720p | Yes | No | Untested | No | Yes |
| Meta AI / Vibes | unpublished daily limit | unknown (clips about 10 s) | not published | Not published | Yes | Untested; strict face filters | Not stated | meta.ai web and app |
| Kling, Hailuo, Runway, Pika | promo, monthly or one-time only | 0 recurring | n/a | Yes (Runway not stated) | n/a | n/a | No (Runway yes) | Yes |
| Gemini app, AI Studio | paid only for video | 0 | n/a | n/a | n/a | n/a | n/a | n/a |

Sources for the rows are the cited findings in sections 1, 3 and 4.

### Cited findings on multiple accounts
- Google's Terms of Service set no limit on how many accounts a person may hold; what they prohibit is abusive or deceptive use | [spacedeck](https://spacedeck.app/learn/is-it-okay-to-have-multiple-gmail-accounts/)
- Gmail's Program Policies forbid creating or using multiple accounts to bypass account limitations | [multime](https://multime.app/blog/multiple-gmail-accounts)
- Google Workspace terms prohibit creating multiple accounts to circumvent service-specific usage limits or quotas | [Google Workspace ToS](https://workspace.google.com/terms/premier_terms-20241016/)
- In November 2026 Google's terms for its Antigravity AI tool were updated to restrict pooling or rotating accounts to bypass usage limits, and automated anti-abuse systems can disable an entire Google Account | [Google AI Developers Forum](https://discuss.ai.google.dev/t/official-clarification-does-manually-switching-between-2-paid-google-ai-pro-plans-count-as-pooling-under-the-new-tos/208456), [wpnews](https://wpnews.pro/news/google-antigravity-and-gemini-neon-what-gets-accounts-banned-and-how-to-stay)

### Inferences
- Recommended stack: (1) Google Flow as the only production engine; (2) Nano Banana inside Flow for free keyframes; (3) Google Vids for up to four 15 s hero takes a month if it works in Vietnam with the cast; (4) Meta AI Animate as an optional experiment; (5) ffmpeg plus CC0/Pixabay/Mixkit foley for finishing. Skip the rest.
- Rotating several Google accounts to multiply the 50 credits is the pattern Google's policies describe as limit circumvention in sibling products, and the penalty risk is the owner's whole personal Google account (Gmail, Drive, YouTube). Stay with one account.
- The cheapest way to more output is fewer wasted takes: free keyframes, 360p obedience drafts, one action per clip.

### Gaps
- No Flow-specific sentence on multiple accounts was found. Dreamina, PixVerse and Kling terms on multiple accounts were not found.

---

## 6. Image-to-video prompt craft (Omni Flash 1.2 first, Veo 3.1 Lite second)

### Takeaway
Google's own Omni guide says: describe the audio you want on a "Sound design:" line, and put exclusions in the prompt as short negatives such as "No dialogue". For a start frame, describe only the motion, as one cause-and-effect chain ending in a held final state, in a single continuous shot.

### Cited findings
- Official Omni guide: the model generates an audio track by default; describe the audio you want; the worked example ends with a "Sound design:" line listing two ambient sounds followed by "No dialogue"; unwanted elements are removed with simple negatives such as "No dialogue" and "No extra sound effects" | [Google AI Studio docs](https://aistudio.google.com/docs/omni)
- There is no separate negative-prompt field for Omni; exclusions go in the prompt text | [promptwizz](https://promptwizz.com/blog/how-to-write-video-prompts)
- A third recommended exclusion phrase is "no embellishments", used to stop an unrequested voice, music bed or flourish (about 24 Dec 2026) | [Picsart](https://picsart.com/blog/gemini-omni-prompts/)
- Omni 1.2 binds uploaded images to roles through natural language in input order ("Use this image as the starting frame"); the older bracket tags such as FIRST_FRAME are deprecated (Google's own skill file, about Nov 2026) | [google-gemini/gemini-skills](https://github.com/google-gemini/gemini-skills/blob/main/skills/gemini-omni-flash-api/SKILL.md)
- In image-to-video, prompt motion only and refer to the subject generically; re-describing the reference image is listed as a mistake (updated 1 Dec 2026) | [promptslove](https://promptslove.com/blog/gemini-omni-1-1-flash-review/)
- Shape the action as subject and place, initiating action, continuous response, final state; make motion legible as contact, cause, response, settling; avoid simultaneous actions that compete | [bestimageai prompting guide](https://github.com/bestimageai/awesome-gemini-omni-1-1-flash-prompts/blob/main/guides/prompting-guide.md)
- Common failure "the action is hard to follow": fix by reducing the brief to one visible event (Sep 2026) | [promptzone](https://www.promptzone.com/sofia_tahir/gemini-omni-11-flash-prompt-guide-12-video-examples-n22)
- Timing: timecode blocks such as [0-3s] are accepted, but the ranges are budgets, not frame-accurate cut points; ask for a single continuous shot with no scene cuts if you want one take | [morphic](https://morphic.com/resources/how-to/gemini-omni-flash-1-1-guide), [promptslove generator](https://promptslove.com/free-tools/google-omni-prompt-generator/)
- Face consistency held for about 3 consecutive conversational edits; by the 4th, background drift appeared (third-party test of 100+ renders) | [omniflashpro](https://omniflashpro.com/blogs/how-to-use-gemini-omni-flash)
- Veo 3.x: quotation marks tend to produce on-screen text and a colon produces speech; append a no-subtitles instruction; describe background sound and say "no background music" | [opten](https://opten.space/en/models/veo-3.1), [jesiwicks](https://jesiwicks.com/veo3/)
- Veo has no negative box in these tools, so the locks go in the last lines as plain statements (do not add a second person, no subtitles, no logo, no extra score) (Nov 2026) | [suno.bi](https://suno.bi/en/blog/veo-fast-prompt-guide)
- Veo image-to-video treats the upload as the first frame and the prompt should describe motion, not the picture | [opten](https://opten.space/en/models/veo-3.1)
- Google's Veo 3.1 guide: improved image-to-video prompt adherence, first-and-last-frame transitions with audio, and sound effects are prompted explicitly | [Google Cloud blog](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1?authuser=2)
- Veo 3.1 limitation: a first frame and ingredient reference images cannot be combined in the same generation | [aitoolsguidebook](https://aitoolsguidebook.com/en/articles/ai-video-cut-continuity-broken/)

### Inferences (to be tested on the page; none of this is sourced for toddlers or dogs specifically)
Template for an 8 s Omni clip from a start frame:
```
Use this image as the starting frame. In a single continuous shot, no scene cuts, the camera stays still.
[0-3s] The toddler reaches for the cookie jar on the low table and lifts the lid.
[3-6s] The small white poodle sitting beside him sniffs the air and puts one front paw on the table edge.
[6-8s] The toddler holds one cookie up, the dog freezes and stares at it. Hold this pose.
The same two people and one dog stay in frame for the whole clip. Nobody enters or leaves. The dog keeps four legs on or near the floor and behaves like a real dog.
Sound design: ceramic lid clink, paper crinkle, dog sniffing, one soft dog whine, quiet room tone.
No dialogue, no voices, no music, no captions, no on-screen text, no extra sound effects.
```
- Keep to one action chain with at most three beats in 8 s; give each character at most one job. Two simultaneous actions is where Veo Lite went wrong in the hand test (dad ate the cookies, dog vanished).
- To stop Bông vanishing or morphing: make sure the dog is fully visible and unoccluded in the start frame; mention the dog in every beat, even if only "the dog keeps watching"; give it one small, physically ordinary action; state the head-count rule; avoid the dog leaving and re-entering frame; avoid fast camera moves. If the dog is not needed, start from a frame without it rather than letting the model decide.
- For sounds the owner cares about (snoring, biting, squeaks), name each sound next to the beat that causes it and repeat them on the Sound design line. Since the assistant cannot hear, verify after download with ffmpeg (section 8).
- Avoid quotation marks anywhere in the prompt (risk of on-screen text) and avoid words like "says", "shouts", "laughs out loud" that invite speech; use "giggles" or "gasps" only if that non-verbal sound is wanted.
- Use Veo 3.1 Lite (10 credits) only for the simplest single-action shots or as the second half of a first-and-last-frame pair, where the end frame constrains what it can do.
- Prefer a fresh generation over more than two or three conversational edits on one clip.

### Gaps
- Official Kling and Seedance prompt guides were not searched because neither is usable free for this cast (sections 4, 5).
- No source measures Omni 1.2 versus Veo 3.1 Lite on prompt obedience, and none addresses animals disappearing; the dog rules above are my inference.
- Whether Omni's conversational edit in Flow costs credits per edit on free was reported as "same credits per second as new clips" in one source ([trendarium](https://trendarium.com/google-flow/)); not double-checked.

---

## 7. Chaining clips to 16 s

### Takeaway
On the free tier the method is manual: save the last frame of clip A in Flow, use it as the start frame of clip B, and join in Scenebuilder. Flow's Extend is for subscribers. First-and-last-frame control is free and gives an exact handoff frame.

### Cited findings
- Without a subscription: pause on the last usable frame, click Save frame, use it as the start frame of the next clip and join the clips in Scenebuilder (about 7 Dec 2026) | [dreamdrive](https://www.dreamdrive.ai/learn/google-labs/veo-longer-videos-flow-extend/)
- Google says a saved frame can be used as an ingredient, start frame or end frame for later generations | [scenemakers](https://scenemakers.club/guides/long-ai-videos)
- Longest single clip in Flow since 5 Dec 2026: 10 s free, 15 s on paid plans (Omni Flash 1.2) | [dreamdrive](https://www.dreamdrive.ai/learn/google-labs/veo-longer-videos-flow-extend/)
- Errors compound: a glitch at the end of one clip becomes the first frame of the next | [galleri5](https://aistudio.galleri5.com/learn/make-ai-video-longer-than-10-seconds)
- Quality holds better over a long chain when the first and last keyframes are generated images instead of frames extracted from video | [GenLovers](https://genlovers.com/guides/how-to-generate-longer-ai-videos)
- End each clip with the subject well placed in frame, because that frame is the next start | [GenLovers](https://genlovers.com/guides/how-to-generate-longer-ai-videos)
- Repeat the full continuity description in every prompt and change only the action | [screenweaver](https://www.screenweaver.ai/tools/scene-to-clip-splitter), [imgveo](https://imgveo.com/blog/how-to-make-longer-ai-videos)
- Setting an end frame as well gives the shot a fixed destination | [scenemakers](https://scenemakers.club/guides/long-ai-videos)
- Using the same image as first and last frame returns a seamless loop (Omni 1.1 guide) | [morphic](https://morphic.com/resources/how-to/gemini-omni-flash-1-1-guide)
- Most films are cut, not continuous; building the scene from separate shots with cuts is a listed alternative to seamless extension | [dreamdrive](https://www.dreamdrive.ai/learn/google-labs/veo-longer-videos-flow-extend/)

### Inferences
- Best free recipe for a 16 s Reel: make three keyframes K1, K2, K3 with Nano Banana (0 credits), then clip A = K1 to K2 and clip B = K2 to K3 with frames-to-video. Both clips meet on the identical frame K2, so the join is exact, and each clip has a fixed destination that limits improvisation. Cost: 48 credits at 720p, 16 at 360p, or 34 with Omni 720p for the half that carries the joke and Veo 3.1 Lite for the simpler half.
- Often better for comedy and cheaper in retries: do not hide the join at all. Cut on the action to a different angle (wide to close-up on Út's face or the dog), which is how a real edit works and also forgives small continuity drift. Generate the close-up start frame with Nano Banana from the same references.
- Audio across the join: ambience will differ between clips. Either add a 0.15-0.3 s audio crossfade at the join, or lay one continuous quiet room-tone bed under both clips and put a foley hit (thud, squeak) exactly on the cut to mask it.
- If only the last frame of a video is available, prefer Flow's Save frame over a screenshot; with ffmpeg use `ffmpeg -sseof -0.1 -i a.mp4 -frames:v 1 -q:v 1 last.png` and check it is not motion-blurred; step back a few frames if it is.

### Gaps
- No source confirms that Scenebuilder export is unchanged in quality or free of extra cost on the free tier; joining with ffmpeg is the safe default.
- Whether Veo 3.1 Lite accepts first and last frames on the free tier in December 2026: one source says frames-to-video is listed for the Veo 3.1 models ([Atlas Cloud](https://www.atlascloud.ai/blog/tips/veo-3-longer-than-8-seconds)); not tested.

---

## 8. Free post-production with ffmpeg and free foley

### Takeaway
Pixabay and Mixkit sound effects are free for commercial and social use without credit; on Freesound only CC0 files are attribution-free. The ffmpeg recipes below are standard usage from my own tool knowledge, not from a search, and have not been run on this box.

### Cited findings
- Pixabay: sound effects are free for commercial and non-commercial use without attribution and may be used on social media platforms; depicted content can still be subject to other rights | [Pixabay FAQ](https://pixabay.com/service/faq/)
- Mixkit: its sound-effects licence permits commercial projects without mandatory credit (checked 28 Oct 2026) | [Swarmify](https://swarmify.com/blog/free-sound-effects-websites/); some Mixkit items are under a restricted licence, so check each item | [UMW DKC](https://dkc.umw.edu/tools/free-media-resources/)
- Freesound: each sound has its own licence (CC0, CC BY or CC BY-NC); filter to CC0 to avoid attribution and commercial limits | [Cinevva](https://app.cinevva.com/guides/free-sound-effects-music), [Mubert](https://mubert.com/blog/free-sound-effects-video-libraries-licences)
- BBC Sound Effects is limited to personal, research or educational use: do not use | [Swarmify](https://swarmify.com/blog/free-sound-effects-websites/)

### Inferences: working recipes (unsourced, test before relying on them)
- Trim with re-encode (frame-accurate): `ffmpeg -ss 0.40 -to 7.60 -i in.mp4 -c:v libx264 -crf 18 -preset slow -c:a aac -b:a 160k out.mp4`
- Join two clips with an audio crossfade and a hard video cut: `ffmpeg -i a.mp4 -i b.mp4 -filter_complex "[0:v][1:v]concat=n=2:v=1:a=0[v];[0:a][1:a]acrossfade=d=0.2[a]" -map "[v]" -map "[a]" -c:v libx264 -crf 18 out.mp4` (acrossfade shortens audio by the fade length; trim the video tail to match, or use concat for both and mask with foley).
- Speed up a slow middle section 1.5x: split with `trim`/`atrim`, apply `setpts=PTS/1.5` and `atempo=1.5` to that segment, then `concat`. Speeding up the first second is a cheap way to reach the action sooner.
- Punch-in on the punchline: `-vf "crop=iw/1.2:ih/1.2:(iw-ow)/2:(ih-oh)*0.35,scale=720:1280:flags=lanczos"` on the final segment only. Note that any crop removes the bottom-right sparkle from those frames; since the terms on the mark are unverified, keep punch-ins brief or frame them so the mark's corner survives, and never crop the whole video for that purpose.
- Loudness: two-pass `loudnorm` to about -14 LUFS integrated with a -1.5 dBTP ceiling is a common target for social video: `-af loudnorm=I=-14:TP=-1.5:LRA=11`. No Meta-published target was found.
- Add a foley hit at 2.3 s: `ffmpeg -i clip.mp4 -i pop.wav -filter_complex "[1:a]adelay=2300|2300,volume=1.3[s];[0:a][s]amix=inputs=2:normalize=0[a]" -map 0:v -map "[a]" -c:v copy -c:a aac out.mp4`
- Seamless loop: cheapest is to generate the clip with the same image as first and last frame (section 7). Otherwise crossfade the last 0.4 s into the first 0.4 s with `xfade`, moving the fade to the middle of the output.
- Checking audio without ears: `-af silencedetect=noise=-40dB:d=0.4` to find dead air; `-af ebur128` or `volumedetect` for level; `-lavfi showspectrumpic=s=1280x480` to see where transients fall against the beats; a small local speech-to-text model (for example whisper.cpp tiny on CPU) to flag unwanted speech or sung music before the owner reviews. The last idea is mine and untested.
- Keep a small local foley kit (10-20 CC0/Pixabay files: snore, bite/crunch, squeak, pop, thud, whoosh, dog whine, cartoon boing) and a text file recording source URL and licence for each.

### Gaps
- No source for Facebook Reels loudness normalisation or recommended LUFS.
- I did not verify the current full text of the Pixabay or Mixkit licences (for example Pixabay's rule against redistributing a sound as a standalone file) beyond snippets.

---

## 9. New start frames with the same cast, for free

### Takeaway
The free, in-workflow answer is Nano Banana inside Flow: no credits, generous daily image caps, multi-reference character consistency, free 2K image upscale. Stills from existing videos work too but are lower quality than generated keyframes.

### Cited findings
- Flow free image caps: up to 20 Nano Banana 3 images/day at 1K and up to 400/day across Nano Banana 2.1 and 2 Lite; images use no credits (Dec 2026) | [saascrmreview](https://saascrmreview.com/google-flow-free/), [felloai](https://felloai.com/is-nano-banana-free/)
- 2K image upscaling is free in Flow (Dec 2026) | [saascrmreview](https://saascrmreview.com/google-flow-free/)
- Google's Gemini image docs describe the Nano Banana family as able to mix up to 14 reference images, with Nano Banana 2.1 at up to 10 object images and up to 5 character images | [Kenerate](https://kenerateai.com/blogs/qwen-image-edit-multiple-reference-images)
- Practical tips: start the prompt with an explicit call to the reference ("Same character as the reference image") and re-anchor to the original reference every 5 to 8 prompts to stop drift | [nenobanana guide](https://www.nenobanana.com/blogs/nano-banana-character-consistency-12-prompts-that-actually-work--2026-guide)
- Nano Banana images carry SynthID and C2PA credentials on every tier | [whiskailabs](https://whiskailabs.net/what-is-nano-banana-google-flow-ai/)
- Qwen-Image-Edit-2511 is open (Apache 2.0), available in Qwen Chat, works best with 1 to 3 input images, and can merge separate photos of people into one shot (Dec 2026) | [toyboxai](https://toyboxai.io/compare/nano-banana-alternatives/), [Kenerate](https://kenerateai.com/blogs/qwen-image-edit-multiple-reference-images)
- Seedream 5.0 accepts up to 10 reference images | [linocut](https://linocut.ai/blogs/multi-reference-ai-image-models/)
- Flow's Characters feature is on the free plan | [trendarium](https://trendarium.com/google-flow/)
- Risk: Flow has refused start images judged to contain a minor, including images it generated itself (April 2026 report) | [apipass](https://apipass.dev/blogs/google-flow-errors-troubleshooting-guide)

### Inferences
- Build a small reference sheet per character (front, three-quarter, full body, in the usual clothes) plus two or three clean plates of the apartment, taken from the sharpest frames of existing videos, and reuse those same files as references every time. Save Út, Ba, Mẹ, Bông as Characters in Flow if the feature accepts them.
- Using stills as inputs does not conflict with the owner's no-recycling rule (the first silent clip was made this way), since the output is new footage.
- Generate keyframes at the final 9:16 framing, check hands, eyes and the dog's legs at full size before spending any video credits, and reject any keyframe where a prop is not recognisable at a glance (owner rule 4).
- Toddler caveat: image tools may also refuse or alter images of a small child. Keep scenes everyday and fully clothed, never ask for body changes, and accept a refusal instead of rewording to slip past it. Have Ba-, Mẹ- and Bông-led ideas ready as fallbacks.
- Keep Seedream/Dreamina and Qwen as backups only; a second image model will shift the faces slightly, which viewers who believe the family is real may notice.

### Gaps
- Whether Flow's Characters feature and Nano Banana accept a photorealistic two-year-old consistently in December 2026 is only supported by the single hand test of video start frames.
- Whether Dreamina's realistic-face upload block also applies to Seedream image editing: not found.
- Gemini app free image limits and its behaviour on images of children: not researched.

---

## 10. AI labels on Facebook

### Takeaway
Do not rely on automatic detection. Since 2 December 2026 Meta makes realistic AI video without an AI label ineligible for recommendations, can extend that to the whole Page for repeat misses, and expects Pages that regularly feature an AI-generated person to carry an "AI-generated Page" label. Meta says the label itself does not reduce reach.

### Cited findings
- Meta adds "AI info" labels when it detects industry-standard indicators (C2PA and IPTC metadata, invisible watermarks) or when the uploader discloses (policy from April 2024, updated since) | [Junibloom](https://www.junibloom.com/blog/instagram-ai-labels-what-triggers-them)
- Google's files keep SynthID and C2PA Content Credentials metadata | [Yahoo Tech / Tom's Guide](https://tech.yahoo.com/ai/gemini/articles/google-gemini-just-made-easy-153511597.html)
- 2 Dec 2026: creators who do not select the AI label when posting realistic AI images, video or audio have their reach restricted; Meta's test is whether someone could reasonably mistake the content for a real photo, video or recording | [Engadget](https://www.engadget.com/2333080/meta-will-start-penalizing-accounts-that-dont-label-realistic-ai-content/)
- Unlabelled realistic AI is no longer recommended to non-followers; flagged posts get an "AI content" label; Meta notifies the creator and the decision can be appealed | [Influencer Marketing News](https://www.influencermarketingnews.co.uk/meta-ai-label-creator-reach/), [Memesita](https://www.memesita.com/meta-removes-unlabeled-realistic-ai-content-from-instagram-and-facebook-recommendations/)
- Adding the label makes the post eligible for recommendations again; Meta admits it cannot identify every AI item (3 Dec 2026) | [TechMyMoney](https://techmymoney.com/2026/12/03/meta-ai-content-labels-unlabeled-reach/)
- Repeated unlabelled posting can make the whole profile or Page ineligible; Facebook's "AI creator" label is replaced by "AI-generated Page" for Pages that regularly post content featuring an AI-generated person | [A Digital Boom](https://adigitalboom.com/news/facebook-instagram-unlabelled-ai-content-reach/)
- Meta says such Pages "can and should" add the label by editing the Page and that it will limit the reach of Pages that regularly feature an AI person without it (4 Dec 2026) | [Relevant Audience](https://www.relevantaudience.com/meta/facebook-instagram-unlabelled-ai-content-recommendations/)
- Meta says the label itself does not reduce reach | [rabihdib](https://rabihdib.com/digital-marketing/meta-ai-content-labels/)
- How to label a post: the drop-down next to "AI label off", then the Add AI label toggle | [A Digital Boom](https://adigitalboom.com/news/facebook-instagram-unlabelled-ai-content-reach/)
- An AI-film site's reading: a daily series with a recurring photorealistic cast fits "regularly features", so label the Page (about 16 Dec 2026) | [AIFilm](https://aifilm.shorttalesforyou.com/facebook-monetization-ai-videos/)

### Inferences
- This page fits Meta's test exactly (most viewers take the family for real). Every Reel should carry the AI label at post time, and the owner should decide whether to add the "AI-generated Page" label. That is a Page-level change, so under the owner's rule 11 it needs his approval; it is not something to do silently.
- Automatic labelling is unreliable for this workflow: re-encoding with ffmpeg and passing through GitHub and an API upload will usually strip C2PA metadata, and SynthID detection by Meta is not guaranteed. A missed auto-label is the bad case, because the post is then "undisclosed".
- Worth checking as a possible cause of weak reach: whether the 23 Reels posted since 6 December carry an AI label, and whether the Page has received any "reach limited" notice. The rule took effect four days before launch. The data in 00_boi_canh.md (many Reels stuck at 250 to 2,000 plays) is consistent with limited recommendation but equally with ordinary weak content, so this is a hypothesis to check in the Page's notifications and Page Quality/Account Status, not a conclusion.

### Gaps
- Whether the Windsor.ai connector or the underlying Reels publishing API can set the AI label at upload: not found. If it cannot, the owner or the assistant must switch the label on in the Facebook UI after each post, which changes the daily routine.
- Where exactly the "AI-generated Page" setting sits in the Page editor in Vietnam, and whether it is rolled out there yet: not found.
- Vietnamese law on labelling AI-generated content (and whether it is the reason Google forces the visible mark in Vietnam) was not researched.
- No direct evidence on whether Facebook detects SynthID in Flow video specifically.

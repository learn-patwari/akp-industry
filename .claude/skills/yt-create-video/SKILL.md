---
name: yt-create-video
description: Plan and produce a video for the YouTube Create mobile app (script, shot list, assets, edit steps, publish metadata). Use when the user wants a YouTube video / Short made in YT Create.
---

# YT Create video workflow

Token-saving rule: read `knowledge-graph.json` first; reuse stored channel/brand/template nodes instead of re-asking. After each run, append new facts (topic, hook that worked, assets) to the graph.

## Phases (run in order; output each as a short file in `videos/<slug>/`)
1. **Brief** (ask only for missing graph fields): channel, audience, topic, format (Short 9:16 <=60s / long 16:9), tone, CTA.
2. **Research & angle**: 3 title options, 1 hook (first 3s), 1 promise.
3. **Script** (`script.md`): Hook (0-3s) > Problem > 3-5 beats > CTA. ~150 words/min. One line per on-screen caption.
4. **Shot list** (`shots.csv`): shot#, duration, visual (stock/own footage/AI), voiceover line, caption, transition.
5. **Asset prep** (phone, before opening the app): record clips vertical, record voiceover separately (quiet room), collect music from YT Audio Library, thumbnail image (1280x720).
6. **Edit in YT Create** (checklist):
   - New project > import clips in shot order
   - Trim each clip to shot duration; drag to reorder
   - Add voiceover track; add music, duck to ~15-20%
   - Auto-captions > fix typos > style (large, high-contrast)
   - Transitions (cut/short fade only), filters minimal
   - Add text overlays for hook + CTA
   - Preview full video; check first 3s and audio levels
   - Export (1080p) > Upload/Share to YouTube
7. **Publish metadata** (`metadata.md`): title (<=60 chars, keyword first), description (2 lines + links + timestamps), 3-5 tags, hashtags (#Shorts for Shorts), thumbnail, end screen/cards, visibility, schedule time.
8. **Post-publish**: pin comment, reply first 10 comments, log views/CTR/retention at 24h and 7d into the graph.

## Affiliate mode (Amazon, Flipkart, Myntra)
Default niche: product showcase for commission. Extra steps:
- **Setup once**: Amazon Associates India, Flipkart Affiliate, Myntra (typically via an affiliate network such as Cuelinks/EarnKaro/vCommission; verify current program). Store tag/IDs in the graph, never secrets.
- **Product pick**: choose by price band, review count/rating, commission rate, seasonality (sales, festivals). Log in `products.csv`: platform, name, price, commission %, affiliate link, why.
- **Content formats**: top-5 under Rs X, unboxing/review, haul/try-on (Myntra), comparison, "before you buy" tips.
- **Script additions**: show product in use, 1 honest pro + 1 con, price shown, CTA "link in description/pinned comment".
- **Disclosure (required)**: say "affiliate links, I may earn a commission" in video + description; use YouTube's paid-promotion toggle if applicable. Follow each program's terms (e.g. Amazon has rules on link use and qualifying-sale deadlines; check current terms). Do not make false price or claim statements.
- **Metadata**: affiliate links in description (platform label per link) + pinned comment.
- **Track**: clicks/orders per video back into the graph.

## Story mode (love-story + product placement) - default for this channel
Each episode = mini story (hook > meet/conflict > gift/emotional moment > payoff) where every affiliate product is a story prop, never an ad break.
- Product map per scene: character, product (watch, gift, outfit, bag, perfume), emotion it carries, platform (Amazon/Flipkart/Myntra), link.
- Close-up "hero shot" of each prop (2-3s) with a small on-screen tag "Watch - link in description".
- Rules: max 3-4 products per episode; story first; disclosure line in description + pinned comment.
- Characters: AI-generated faces (see AI characters pipeline). Record each character's look in the graph for continuity.
- Series format: Ep1..N Shorts (30-45s), end on a cliffhanger, link to next episode.
Note: YT Create is a manual editor; it cannot run skills. Claude (this skill) writes script, shots, captions, metadata; you shoot and assemble in the app.

## AI characters pipeline (faces on screen)
YT Create cannot generate AI video; make clips elsewhere, import into the app.
1. **Character sheet** (graph `characters`): name, age, face, hair, skin, build, wardrobe, voice. Reuse the exact text in every prompt for consistency.
2. **Reference images**: generate one front + one 3/4 portrait per character with an image generator; reuse as the reference/seed for every scene.
3. **Scene clips**: per shot, an image-to-video generator animates the reference (3-5s clips). Prompt = character text + action + camera + lighting + "vertical 9:16". Save in `prompts.md`.
4. **Voice**: AI text-to-speech per character (or narrator) + background music from YT Audio Library.
5. **Products**: do NOT rely on AI to draw the watch/outfit/gift (it will not match the real item and misleads buyers). Overlay the real product photo/clip (from the listing or your own shot) in YT Create as a hero-shot insert or sticker.
6. **Assemble in YT Create**: clips in order, voice track, music ducked, captions, product-tag text, end card.
7. **Disclosure**: tick YouTube's "altered or synthetic content" setting at upload (realistic AI people), plus the affiliate disclosure. Check each AI tool's license allows commercial use.

## Language: Hindi
All voiceover, captions, titles, descriptions in Hindi (Devanagari); keep tags/hashtags bilingual (Hindi + English, e.g. #LoveStory #हिंदीकहानी). Keep sentences short, spoken style. Use a Hindi-capable TTS voice (one male, one female + narrator); set YT Create auto-captions to Hindi and proofread. Prompts for image/video generators stay in English.

## Free-only stack (budget Rs 0)
Free tiers change often and many restrict commercial use or add watermarks: check each tool's current terms before monetising.
- Editing: YT Create (free). Music/SFX: YouTube Audio Library.
- Affiliate: Amazon Associates, Flipkart Affiliate, Myntra network (all free to join).
- Character images: free tiers of Google Gemini/ImageFX, Bing Image Creator, Leonardo.
- RESEARCH (Dec 2026): most free AI video tiers watermark output and bar commercial use (Pika's status disputed). For a monetised channel use the **still-image route**: free AI portraits/scenes (check each tool's commercial terms) animated with pan/zoom in YT Create + Hindi voice + captions, OR upgrade one video tool for a month. See `research.md`.
- Image-to-video (personal-use only on free tiers): free daily credits on tools like Kling, Hailuo, Luma, Pika, Google Flow; expect 3-5s clips and queues, so generate 2 takes per shot. Prefer ones with no watermark.
- Hindi voice: Microsoft Edge "Read aloud" Hindi voices (Madhur male, Swara female) or other free TTS; record via screen/audio capture.
- Thumbnail: Canva free. Captions: YT Create auto-captions (Hindi).
- Products: use listing photos only as allowed by program terms, or film your own.
- Cost-saving: 1 episode/week at first; reuse character references and prompts from the graph.

## QC gate
Hook <=3s - captions on - audio clear - no copyrighted music - CTA present - metadata filled, characters consistent, AI disclosure ticked, disclosure present, links tested.

Templates: `templates/script.md`, `templates/metadata.md`.

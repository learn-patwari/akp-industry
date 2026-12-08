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
- Characters: live actors, or no-face (hands, silhouettes, text-message screens, AI/stock footage). Record each character's look in the graph for continuity.
- Series format: Ep1..N Shorts (30-45s), end on a cliffhanger, link to next episode.
Note: YT Create is a manual editor; it cannot run skills. Claude (this skill) writes script, shots, captions, metadata; you shoot and assemble in the app.

## QC gate
Hook <=3s - captions on - audio clear - no copyrighted music - CTA present - metadata filled, disclosure present, links tested.

Templates: `templates/script.md`, `templates/metadata.md`.

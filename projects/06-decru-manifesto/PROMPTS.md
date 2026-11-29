# 06 DECRU manifesto: prompts, tools & skills

The prompt is quoted verbatim. An arrow notes what it led to.

## The request

```text
Can we make on moer video with different format and text or something
```

Asked what to make, the answers were:
- **Format:** 16:9 landscape (for the website, YouTube and LinkedIn; the most different from the 9:16 reel)
- **Concept:** a type-led manifesto (big kinetic typography carries it, cut with real app moments; works on silent autoplay)
- **Length:** about 20 s
- **Music:** a new upbeat track, in a different key and groove from the reel's

Standing decisions carried over from 05: no ElevenLabs (so no voiceover), the wordmark and every on-screen mention in capital
DECRU, real app recordings and decru.co assets only, and the in-app logo cropped out of the home-feed recording.

→ An 11-bar film at 128 bpm (20.625 s). The copy:
`Your feed / is an ad.` · `Your taste / isn't.` · **DECRU** `Start finding.` · `Independent brands.` · `From Lagos to New York.` ·
`Snap a look.` · `Find the piece.` · `Save what you love.` · `Ranked by your taste. / Never by ad spend.` ·
**DECRU** `Fashion, found. Not fed.` decru.co

Every line uses only claims already in the DECRU brief and earlier films (sponsored feeds, independent brands, the app's own
city tiles, visual search, the mall, "never by ad spend", the tagline).

## How it was reviewed

Two contact-sheet passes (one frame per beat). The first had type too small and too high for a type-led film; the second
enlarged it to 124-230 px and centred the blocks, and broke the type-only beat onto two lines per statement. Then a phone-size
check (frames shrunk to 390 px wide: every line, including the 40 px labels, still reads), the safe-zone check (0 violations),
the silent test (0 JS errors), and a spectrogram and per-bar energy curve of the mix.

## Generation prompts

None: no ElevenLabs or other generation service. The score and effects are code (`audio/synth.py`, `audio/mix.py`, seeded numpy).

## Tools and skills used

- HTML + GSAP (vendored in film 04), one paused master timeline, `window.seek(t)`; Playwright headless Chromium; ffmpeg
- numpy, `wave`, ffmpeg `loudnorm`, `ebur128` and `showspectrumpic`
- Reused from 05: the helpers in `index.src.html`, `render.mjs`, `build.mjs`, `prep_assets.py`, `audio/mix.py`
- Skills: `product-launch-motion` (motion direction); the copy follows the `viral-video-writing` hook rules (topic in the first
  second, contrast, one idea per beat)
- Model: Claude Opus 5.5

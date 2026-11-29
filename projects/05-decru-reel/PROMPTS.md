# 05 DECRU reel: prompts, tools & skills

Status: **built and rendered, without a voiceover.** The prompt below was tested with the `viral-video-writing` skill before any
code was written. Two house decisions apply everywhere: the name is **spoken "Dee-kroo"** (only if a voice is ever added), and
the logo and every on-screen mention are **capital DECRU**.

## What changed from the brief

The brief below asks for an ElevenLabs voiceover and music. The ElevenLabs connector was not available in the session, and
the instruction was then: **"let's not use ElevenLabs, only generate the video."** So:
- **No voiceover.** `script.txt` became the pacing guide (about 3.6 words/s, every word snapped to the 120 bpm 16th-note
  grid); the message is carried by the on-screen type.
- **Sound is synthesized** (CLAUDE.md allows it): `audio/synth.py` writes the score; `audio/mix.py` adds the picture's own
  effects and masters to -14 LUFS. A later request, **"use an upbeat music for the video"**, replaced the first, calm score
  with an upbeat piano-house one (piano riff and stabs, octave bass, four-on-the-floor kick, claps, hats, a drop on DECRU).
- **The home feed recording's top 7.5% is cropped** so the app's own ornate logo does not appear next to the DECRU wordmark.
- The word-timing step ("Scribe") and the "Dee-kroo" pronunciation test were not run.

## The brief

````text
Make a 41-second vertical (9:16) motion graphics launch film for DECRU (decru.co, Instagram @decru.ai),
built to hold attention on Reels. Work in this repo: a new folder under projects/, following CLAUDE.md.
Also follow the product-launch-motion skill (springs, blur content swaps, a cursor making real clicks).

PRODUCT (real features only, never invent behavior)
DECRU is an AI fashion discovery app for independent brands. Discovery by taste, style and location;
visual search from a photo; saving brands into a personal fashion mall; nothing ranked by ad spend.
Tagline: "Fashion, found. Not fed." Check decru.co for the real copy, colors, Montserrat type and wordmark.
Never redraw the app. Use the supplied screen recordings and the brand images in
projects/04-decru-launch/assets/. If the visual-search recording is missing, use decru.co's vision-model
example (attributes: Jacket, Tailored, Structured, Wide leg, Neutral tone) and say so in the report.

NAME AND LOGO
The wordmark is always capital DECRU (Montserrat SemiBold, -0.055em tracking). Every on-screen mention is
DECRU, never "Decru" or "DeCru". The app recordings are not redrawn: crop the ornate in-app "DeCru" header out
where the framing allows; where it can't be cropped, leave it as recorded and flag it in the report.
The name is SPOKEN "Dee-kroo". Write it "Dee-kroo" in the text sent to ElevenLabs (script_tts.txt) so it sounds
identical every time, and run a short pronunciation test before the full take. Never read it as letters.

THE SCRIPT (exact; do not add or remove lines; script.txt is the on-screen copy, script_tts.txt is the spoken copy)
1. Show DECRU one photo of a jacket you love, and it finds you pieces like it.
2. Your feed can't do that, because it shows the same three products, each with a sponsored tag.
3. DECRU is a fashion app for independent brands, and nothing in it is ranked by ad spend.
4. First, it starts with your taste, your style and where you are.
5. So you see brands from India, Australia, the UK and Lagos, not just the ones that paid.
6. Second, you take a photo of any look, and DECRU searches for it.
7. It reads the jacket, the cut and the tone, and gives you pieces to look at.
8. Third, you save the brands you love, and they become your own fashion mall.
9. That's the jacket from the first second, now with brands you can save.
10. Fashion, found. Not fed.
11. Download DECRU, link in bio.

PICTURE PLAN (lines are timed to the real word timings; roughly)
0.0 to 4.5   HOOK. Frame 0 is already moving: the jacket photo, big type "ONE PHOTO." (8 words or fewer, works on
             mute). It flies into the visual-search viewfinder and the results appear. Payoff first. No logo,
             no title card.
4.5 to 9.4   PROBLEM. A generic ad feed: the same three products with "Sponsored" tags, accelerating, then
             frozen. First re-hook lands before 8 s.
9.4 to 14.2  The DECRU wordmark on a soft impact, then the real home feed recording; the camera pushes in.
14.2 to 22.4 Labels "Your taste." "Your style." "Your location." over the real feed and the storefront tiles
             (India, Australia, UK, Lagos).
22.4 to 30.7 VISUAL SEARCH, the strongest beat, in the middle: photo, capture, viewfinder, keypoints, attributes,
             real results screen. Pattern break from everything before it.
30.7 to 34.7 Saving brands into the real "Your Mall" recording; the storefront wall assembles.
34.7 to 38.4 CALLBACK: the opening jacket photo again, now beside saved brands.
38.4 to 41   DECRU wordmark, tagline, decru.co. End on the last word, with the last frame matching the first so it
             loops.
Something new on screen every 2 to 3 seconds. Nothing static for more than 1.5 s (slow push-in on stills).
Every move shows something. Banned: centered title on a gradient, everything fading in, glow on UI chrome,
particle bursts, floating glass cards, neon, frame borders, corner labels.

SOUND
ElevenLabs voiceover, one take of the whole script, warm and confident female voice, about 3.6 to 4.2
words a second, pauses trimmed to about 0.1 s, no breaths. Word-time it with Scribe and cut the picture to the
words. Score: ElevenLabs music, instrumental, minimal and warm, with the groove entering on the wordmark.
Sound effects synthesized in code on the cues. Master to -14 LUFS, true peak -1.5 dB. No dead air at the end.

TECHNICAL
HTML + GSAP, one paused master timeline, window.seek(t) paints frame t. No CSS transitions, setTimeout or
requestAnimationFrame in render mode; seeded noise only. 1080x1920, 60 fps, H.264 yuv420p CRF 16, with a light
copy in videos/. Text stays inside the center 80% safe zone (render.mjs --check).

PROCESS
1. Show me the facts sheet: every claim in the script and where it comes from (decru.co, a recording, or DECRU's
   own copy). Cut or flag anything unsourced.
2. Run the viral-video-writing checks on the script (python3 scripts/score.py, aim 90+ with zero hard fails).
3. Build, then render a contact sheet, one frame per beat. Score 1 to 10 on hook in the first 2 s, readability
   at phone size, motion quality, variety, brand accuracy and sound sync. Fix the three worst, repeat until
   every score is 8+.
4. Run the three viewer tests on the draft: mute (does it still make sense?), eyes-closed (does the audio
   alone hold?) and stranger (what is it about after the first 3 s?).
5. Only then do the full render. Report: facts sheet, what is real recording vs placeholder, image
   permissions still needed, and every prompt used, in PROMPTS.md.
````

## How the brief was tested

The first version of this prompt (a 45 s film with no script) was run through the `viral-video-writing` skill's
loop: facts sheet, five hooks, three drafts, `scripts/score.py`, rewrite.

Problems found in the first prompt:
1. No voiceover script, so nothing guaranteed a hook or a re-hook every 8 s.
2. No hook: it opened on a brand idea instead of a payoff in the first 3 s.
3. The strongest feature (visual search) sat at the end instead of the middle, where viewers leave.
4. No callback ending.
5. Two of the three first drafts invented claims ("the third time your feed showed you the same jacket", "the feed
   learns your style"). Both were cut.

Result: `script.txt` scores **100/100** (144 words, about 36 s of speech). `score.py` is a regex scan, so the facts were
also checked by hand.

**Pace note:** the skill wants about 3.6 spoken words a second. Film 04's natural read was about 2.3, which would turn
this script into roughly 60 s. The brief asks for a faster read with pauses trimmed; check the first take.

**Skills:** `viral-video-writing` (script and checks). `famous-reel-editor` was read and not used: it edits a raw
talking-head clip, and these films are rendered from code. `product-launch-motion` is the motion direction.

## Generation prompts

None. There is no ElevenLabs call in this film. The score and effects are code: `audio/synth.py` (seeded numpy, no samples)
and `audio/mix.py`.

If a voiceover is added later, the plan was: TTS `eleven_v4`, one take of `script_tts.txt` (the name written "Dee-kroo"),
a warm and confident female voice, a short pronunciation test first, Scribe word timings into `timeline.json`, every call
priced with `estimate_only` before generating.

## Tools and skills used

- HTML + GSAP (vendored in film 04), one paused master timeline, `window.seek(t)`; Playwright headless Chromium, ffmpeg
- numpy, `wave`, ffmpeg `loudnorm` and `ebur128` for the sound (scipy, librosa and soundfile were not installable in the session)
- Skills: `viral-video-writing` (script and checks), `product-launch-motion` (motion direction); `famous-reel-editor` was read and
  not used (it edits a raw talking-head clip)
- Brand sources: decru.co (via film 04's assets) and DECRU's two app screen recordings

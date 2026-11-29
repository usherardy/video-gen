# 05 DECRU reel

A 40-second vertical (9:16) launch reel for DECRU, written to hold attention: a hook in the first seconds, something new
every 2 to 3 seconds, the strongest feature (visual search) in the middle, and a callback ending. **No voiceover:** ElevenLabs
is not used, so the on-screen type carries the message and the sound is a score and effects synthesized in code.

**Watch:** [`videos/decru-reel-9x16.mp4`](videos/decru-reel-9x16.mp4) (light copy, 7 MB, 30 fps; the 60 fps CRF 16 master, 111 MB, is regenerated into `out/`).

| Time | Scene | On screen |
|---|---|---|
| 0 to 4 s | Hook | `ONE PHOTO.` The photo gets a viewfinder, the garment is read, the real results screen rises |
| 4 to 9 s | Problem | A feed of the same three products with "Sponsored" tags, accelerating; `The same three products.` |
| 9 to 13.5 s | Reveal | The **DECRU** wordmark on the score's impact; the real home feed; `Never ranked by ad spend.` |
| 13.5 to 21.5 s | Taste, style, location | `Your taste. Your style. Your location.`; India, Australia, UK, Lagos; the app's storefront tiles |
| 21.5 to 29 s | Visual search | Inspiration, Capture, Search, Discovery: viewfinder, keypoints, attributes, the real results screen |
| 29 to 33 s | Your mall | Saving brands into the real Your Mall recording; a storefront wall; `Your own fashion mall.` |
| 33 to 37 s | Callback | The opening jacket photo again, now beside brands marked Saved |
| 37 to 40.5 s | Signature | **DECRU**, `Fashion, found. Not fed.`, decru.co, Link in bio |

**House decisions:** the wordmark and every on-screen mention are capital DECRU (Montserrat SemiBold, -0.055em). The app
recordings are cropped only to remove the phone status bar and, on the home feed, the top 7.5% that holds the app's own
ornate logo and cart. The script is a pacing guide, not a voiceover. If a voice is added later, the name is spoken
"Dee-kroo" (`script_tts.txt`).

## Files

| File | What |
|---|---|
| [`PROMPTS.md`](PROMPTS.md) | the build prompt, how it was tested, and what changed (no voiceover) |
| `script.txt` / `script_tts.txt` | the script, one line per scene beat (capital DECRU); the same with "Dee-kroo" for a future voice |
| `index.src.html` → `build.mjs` → `index.html` | the film: one paused GSAP timeline, `window.seek(t)`, 9:16 only; shared brand assets are read from `../04-decru-launch/assets` |
| `timeline.json` | line and word times at about 3.6 words/s, snapped to the 16th-note grid of the 120 bpm score; scene cuts snap to the beat |
| `audio/synth.py` | the score: felt piano, soft percussion, a riser and impact on the DECRU reveal, a resolving chord; writes `audio/score.wav` and `beats.json` |
| `audio/mix.py` | score + the picture's own effects (`audio/cues.json`) to `out/mix.wav` and `audio/mix.mp3`, mastered to -14 LUFS |
| `prep_assets.py` | frame sequences of the two app recordings (film 04's files) |
| `render.mjs` | `--contact`, `--frames a,b`, `--check` (safe zone), `--silent-test`, `--cues`, and the full render |

## Rebuild

Run from this folder. `npm install` and the Python packages in the root README are not needed here: the audio uses numpy only.
```bash
python3 prep_assets.py
```
```bash
python3 audio/est_timeline.py
```
```bash
node render.mjs --cues
```
```bash
python3 audio/synth.py
```
```bash
python3 audio/mix.py
```
```bash
node render.mjs --contact
```
```bash
node render.mjs
```

## Review (CLAUDE.md loop)

Four contact-sheet passes, the safe-zone check (0 violations), a phone-size (390 px) readability check, and checks on the
rendered MP4 itself: 1080x1920, 60 fps, yuv420p, 40.5 s, AAC; -14.0 LUFS and -2.0 dBFS true peak (the 30 fps light copy
measures -14.3 LUFS, -1.7 dBFS); a 1-per-second storyboard; a frame-difference scan with smooth transitions at every cut
except one intended hard cut at 4 s, no flicker and no frozen frames. Final scores: hook 8, readability at phone size 8,
motion 8, variety 8, brand accuracy 8, sound sync 8. Sound sync is by construction (every effect sits at the exact time of its
picture event; scene cuts, the impact and the resolve are on the 120 bpm grid; measured kick onsets are within 30 ms of the
grid). **The sound has been measured, not
listened to.**

## To confirm with DECRU before this is published

- "nothing in it is ranked by ad spend" (from DECRU's own messaging in films 03 and 04)
- brands from India, Australia, the UK and Lagos (from the app recordings and storefront tiles)
- "Link in bio" assumes the reel is posted on Instagram
- permission to use the brand and model photographs

## Known gaps

- The visual-search scenes use decru.co's own vision-model example photo and results screen; DECRU's visual-search screen
  recording was never supplied.
- The last frame does not match the first, so the reel does not loop seamlessly.
- There is a short beat of empty paper at each scene cut (the old scene leaves, the new one wipes in); it sits on the beat.

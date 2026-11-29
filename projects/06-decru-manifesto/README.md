# 06 DECRU manifesto

A 20.6-second 16:9 film for DECRU, led by big kinetic type and cut with real app moments. No voiceover (ElevenLabs is not
used): it is built to work on silent autoplay, and the sound is an upbeat score and effects synthesized in code. It is the
landscape companion to the 9:16 reel ([05](../05-decru-reel)), with a different concept, different text and a different track.

**Watch:** [`videos/decru-manifesto-16x9.mp4`](videos/decru-manifesto-16x9.mp4) (light copy, 30 fps; the 60 fps CRF 16 master, 63 MB,
is regenerated into `out/`).

128 bpm, 11 bars of 1.875 s; every scene starts on a bar line.

| Bar | Time | On screen |
|---|---|---|
| 1-2 | 0-3.75 s | `Your feed` / `is an ad.` beside a racing feed of the same products, its "Sponsored" tags turning black |
| 3 | 3.75-5.6 s | `Your taste` / `isn't.` (the one accent word, burgundy) |
| 4 | 5.6-7.5 s | The drop: the capital **DECRU** wordmark; `Start finding.` |
| 5 | 7.5-9.4 s | `Independent brands.` beside the real home-feed recording |
| 6 | 9.4-11.25 s | `From Lagos to New York.` over the app's own storefront tiles |
| 7-8 | 11.25-15 s | `Snap a look.` (viewfinder, shutter, keypoints) → `Find the piece.` (the real results screen) |
| 9 | 15-16.9 s | `Save what you love.` beside the real Your Mall recording, a wall of saved brands |
| 10 | 16.9-18.75 s | `Ranked by your taste.` / `Never by ad spend.` on the break in the music |
| 11 | 18.75-20.6 s | **DECRU**, `Fashion, found. Not fed.`, decru.co |

**Look:** DECRU's own system, as in 04 and 05: paper `#F1EFE9`, ink `#1A1614`, Montserrat Light headlines (124 to 230 px),
the SemiBold wordmark at -0.055em, one accent colour (`#6B2028`, on "isn't." only). Type is left-aligned at the safe edge,
media sits to the right; nothing is a centred title. The home-feed recording is cropped as in 05, so the app's own ornate
logo never appears.

**Sound:** `audio/synth.py`, 128 bpm in A major (F#m, D, A, E), a different groove from the reel: swung 16th hats, piano
chords on a syncopated 3-3-2 rhythm, a walking-octave bass. A rising piano arpeggio with no kick for three bars, a snare
roll and riser into the drop on DECRU, a piano lead in bars 5, 6 and 9, kick and bass out for the break in bar 10, one big
A major stab on the signature. Effects (ticks, shutter, swipes, thuds) sit at the exact times of their picture events.
Mastered to -14 LUFS. Measured and drawn as a spectrogram; not listened to.

## Review

Two contact-sheet passes, a phone-size (390 px) check, `--check` (0 safe-zone violations), `--silent-test` (0 JS errors), then the
rendered MP4 itself: 1920x1080, 60 fps, yuv420p, 20.6 s, AAC, -14.0 LUFS, true peak -3.1 dBFS; a storyboard from the MP4; a
frame-difference scan with smooth changes at every bar line, no flicker and no frozen frames. Kick onsets measured within
12 ms of the grid. Scores: hook 8, readability at phone size 8, motion 8, variety 8, brand accuracy 8, sound sync 8.
The sound has been measured, not listened to.

## Files

| File | What |
|---|---|
| [`PROMPTS.md`](PROMPTS.md) | the request and the choices behind this film |
| `timeline.json` | 128 bpm, the 11 bar lines, and each line of copy with its bar and beat |
| `index.src.html` → `build.mjs` → `index.html` | the film: one paused GSAP timeline, `window.seek(t)`, 16:9; shared assets from `../04-decru-launch/assets` |
| `audio/synth.py` | the score; writes `audio/score.wav` and `beats.json` |
| `audio/mix.py` | score + effects (`audio/cues.json`) to `out/mix.wav` and `audio/mix.mp3`, -14 LUFS, true peak -1.5 dB |
| `prep_assets.py` | frame sequences of the two app recordings (film 04's files) |
| `render.mjs` | `--contact`, `--frames a,b`, `--check` (safe zone), `--silent-test`, `--cues`, and the full render |

## Rebuild

Run from this folder.
```bash
python3 prep_assets.py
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
node render.mjs --contact --every 0.46875
```
```bash
node render.mjs
```

## To confirm with DECRU before this is published

- "Never by ad spend" (from DECRU's own messaging in films 03 and 04)
- "From Lagos to New York" (from the app's own storefront tiles)
- permission to use the brand and model photographs

The visual-search beat uses decru.co's own example photo and results screen; DECRU's visual-search recording was never supplied.

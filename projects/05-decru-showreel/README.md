# 05 DECRU showreel

A 60-second, showreel-energy film for DECRU ("Fashion, found. Not fed."), cut on a 120 BPM grid from one voice take.
Every UI frame is DECRU's own app recording or decru.co's own mockups, cropped, never redrawn.

| Format | Size | File |
|---|---|---|
| 9:16 | 1080×1920 | [videos/decru-showreel-9x16.mp4](videos/decru-showreel-9x16.mp4) |
| 1:1 | 1080×1080 | [videos/decru-showreel-1x1.mp4](videos/decru-showreel-1x1.mp4) |
| 16:9 | 1920×1080 | [videos/decru-showreel-16x9.mp4](videos/decru-showreel-16x9.mp4) |

## The film

| Time | Voice | Picture |
|---|---|---|
| 0–3 s | Fashion was never meant to look the same on everyone. | Hook: EVERYONE / LOOKS / THE SAME / NOW. slams in word by word; the SAME block swallows the frame |
| 3–10 s | Yet somewhere between endless scrolling… | An ad feed speeds up, SPONSORED stamps, AGAIN ×3, DISCOVERING struck through → FOLLOWING. |
| 10–15 s | We believe fashion should be more personal… | Three editorial panels wipe in on "personal", "expressive", "you." |
| 15–19 s | Introducing DECRU. A new way… | The DECRU lockup (D-arrow mark + wordmark) slams in; the real feed assembles from six slices |
| 19–25 s | Discover fashion brands from around the world… | Real feed recording, cursor swipes; YOUR TASTE / YOUR STYLE / WHERE YOU ARE; Your Mall storefront tiles |
| 25–31 s | Found something you love? Simply capture it, search it… | Viewfinder locks on a look (CAPTURE), then decru.co's discover screen: cursor taps search, taps a result |
| 31–36 s | Save your favorite brands. Explore new ones. Build your own… | Cursor taps Follow; 28 counts up (brands in decru.co's live marquee); the real Your Mall recording scrolls |
| 36–40 s | No endless scrolling. No advertising… | The ad feed stops dead and the ads fall away; real brands remain |
| 40–43 s | We use technology for you, not against you. | TECHNOLOGY / FOR YOU. / NOT AGAINST (struck) / YOU. |
| 43–50 s | Intelligence… without putting it in a box… driven by your intent. | A wall of lookbook photos; a box draws round them and bursts open; YOUR INTENT. |
| 50–56 s | Because fashion isn't about… what makes you, you. | One look multiplies into everyone, then each frame becomes a different person; "you." |
| 56–60 s | DECRU. Fashion, found. Not fed. | Lockup, tagline, decru.co |

**Look:** the live decru.co system: Montserrat only (SemiBold wordmark at −0.055em, Light and ExtraBold for type), ink
`#1A1614`, off-white `#F1EFE9`, burgundy `#6B2028` as the single accent.
**Identity:** the current mark is the D-arrow (`assets/logo/live/icon9.png`, from decru.co) over "DECRU" in Montserrat
SemiBold. The old serif "DeCru" logo is retired; the feed recording is cropped below its header row because that row
still shows it.
**Sound:** voice: ElevenLabs Melissa (`56AXTUrP5111zTiNzpK0`), `eleven_v4`, one punchy take of the whole script, the name
written "Dee-cru" so it is spoken "dee-cru"; sped up 3% (pitch kept) and each sentence placed on the eighth-note grid.
Score: synthesized in `audio/synth.py` (120 BPM, piano, drums, sub, designed hits), with every SFX placed from the cue
list the picture exports. Mixed with `shared/vo_mix.py`: score ducked ~−11 dB under the voice, −14 LUFS, true peak −1.5 dB.

## Sources

- **App:** `assets/rec/feed.mp4`, `assets/rec/mall.mp4` (DECRU's screen recordings), the Your Mall tiles cut from them,
  and decru.co's `mock_discover.webp` (visual-search results). All from `../04-decru-launch`.
- **Site:** live captures of decru.co (`assets/site-live/`), its brand images (`assets/brands/`), homepage photos and
  product picks (`assets/site/`), Lookbook photos (`assets/lookbook/`). Full list: [`assets/ASSETS.md`](assets/ASSETS.md).
- **Rights:** brand and model photographs belong to their brands and photographers; confirm DECRU may use them in an ad.

## Rebuild

Run from this folder:
```bash
python3 prep_assets.py
```
```bash
python3 build_timeline.py
```
```bash
node render.mjs --fmt 9x16 --cues
```
```bash
python3 audio/synth.py
```
```bash
python3 ../../shared/vo_mix.py vo/config.json && cp audio/mix.wav out/mix.wav
```
```bash
node render.mjs --fmt 9x16 --contact
```
```bash
node render.mjs --fmt 9x16
```
Then `--fmt 1x1` and `--fmt 16x9`. Other flags: `--frames a,b,c` (stills), `--fps 30`.

| Path | What |
|---|---|
| `index.src.html` → `build.mjs` → `index.html` | the film (Canvas 2D); `window.seek(t)` paints frame t |
| `build_timeline.py` | Scribe word times → `timeline.json` (every word in film time) + `vo/config.json` (phrases on the grid) |
| `vo/` | the takes (`take_melissa_punchy.mp3` is the one used; `take.mp3` its copy, `take_fast.mp3` at 1.03×), `words.json` |
| `audio/synth.py` | the score → `audio/score_raw.wav`, `beats.json` |
| `audio/cues.json` | the film's SFX moments, exported by `render.mjs --cues` |
| `prep_assets.py` | recording frame sequences (git-ignored) |
| `contact-9x16.png` | the approved one-frame-per-beat contact sheet |

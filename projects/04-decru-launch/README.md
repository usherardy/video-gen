# 04 DECRU: Official Launch Film V3

A 69-second launch film for DECRU, the fashion discovery app ("Fashion, found. Not fed."). It's a fresh creative pass, not
an extension of [03](../03-decru). The voice came first; every scene cut and every line of type is timed to its words.

| Format | Size | Status |
|---|---|---|
| 16:9 | 1920×1080 | rough cut sent for review; final 60 fps render after the visual-search recording arrives |
| 9:16 | 1080×1920 | layout checked on contact sheets; final render with the 16:9 |

## The film

| # | Voice | Picture | Type |
|---|---|---|---|
| 01 | Fashion was never meant to look the same on everyone. | A black-and-white editorial, already moving, then full-height looks (streetwear, minimal, avant-garde, tailoring) match-cut cell by cell; the camera pulls back to a strip on paper | Individuality. |
| 02 | Yet somewhere between endless scrolling… | A feed of the same three products with "Sponsored" tags, accelerating while the camera pulls back, then frozen | Discovering. → Following. |
| 03 | We believe fashion should be more personal… | Three editorial compositions, one per phrase, each wiped in on its word | More personal. / More expressive. / More you. |
| 04 | Introducing DECRU. A new way to experience fashion. | The wordmark rises on the score's impact; one softly lit phone plays the real home feed; the camera pushes into the screen | DECRU |
| 05 | Discover fashion brands from around the world… | The feed recording swipes through brands from India, Australia and the UK; the app's own storefront tiles (Lagos, Ontario, New York, UK, California) drift past | Your taste. / Your style. / Your location. |
| 06 | Found something you love?… | decru.co's vision-model example: viewfinder, keypoints, the site's own attributes (Jacket · Tailored · Structured · Wide leg · Neutral tone), then the app's real results screen | Inspiration → Capture → Search → Discovery |
| 07 | Save your favorite brands… | decru.co's brand strip; saved brands are outlined, then gather into a storefront wall beside the real Your Mall recording | Your personal fashion mall. |
| 08 | No endless scrolling. No advertising… | The scene 02 feed stops dead; sponsored and repeated cards fall away; five distinct brands remain | Technology for you. / Not against you. |
| 09 | Intelligence that understands your taste… | Looks drift past each other; a box draws round them, then opens outward; they settle into one personal edit | Driven by your intent. |
| 10 | Because fashion isn't about… | One look repeated, three then six times; then each person returns, one by one | What makes you, you. |
| 11 | DECRU. Fashion, found. Not fed. | Wordmark, tagline, decru.co; a long hold; fade to black | DECRU · Fashion, found. Not fed. · decru.co |

**Look:** warm off-white (`#F1EFE9`), ink `#1A1614`, burgundy `#6B2028` used only for "you." twice. Type is the site's own:
Montserrat Light headlines, the SemiBold wordmark (−0.055em), tracked caps for labels.
**Sound:** the voice (ElevenLabs, Bernadette, read whole at a natural pace), an ElevenLabs score aligned so its groove enters
on "DECRU", and effects synthesized in code. Mastered to −14 LUFS, true peak −1.5 dB.

## Sources

- **App:** two screen recordings supplied by DECRU (`assets/rec/mall.mp4`, `feed.mp4`), cropped only to remove the phone status
  bar and a floating overlay button. The results screen in scene 06 is decru.co's own `mockups/discover.webp`.
- **Brands:** decru.co's 28 brand images (`assets/brands/`, named from the site's alt text), its homepage photos and product
  picks (`assets/site/`), and the Lookbook photos and `image1.jpg` from `usherardy/DeCru-web` (`assets/lookbook/`).
- Nothing in the app is redrawn. The feed in scenes 02 and 08 is a generic ad feed, built from product photos and grey bars.

**Pending:** the visual-search recording. Scene 06 uses decru.co's vision-model example until it arrives.
**Rights:** the brand and model photographs belong to their brands and photographers. Confirm DECRU may use them in an ad.

## Rebuild

Run from this folder. `prep_assets.py` needs the DeCru-web checkout (default `../../../decru-web`):
```bash
python3 prep_assets.py ../../../decru-web
```
```bash
python3 audio/vo_timeline.py A
```
```bash
node render.mjs --fmt 16x9 --cues
```
```bash
python3 audio/mix.py
```
```bash
node render.mjs --fmt 16x9 --contact
```
```bash
node render.mjs --fmt 16x9
```
```bash
node render.mjs --fmt 9x16
```
`vo_timeline.py B` switches to the second voice take; everything downstream follows it. Other checks: `--check` (all text inside
the 80% safe zone), `--silent-test` (plays with the audio blocked, no errors), `--frames 1.5,20,40` (full-size stills).
For a live preview with sound, run `node build.mjs`, then open `index.html` and press Play.

| Path | What |
|---|---|
| `index.src.html` → `build.mjs` → `index.html` | the film; `timeline.json` is inlined so it runs from `file://` |
| `timeline.json` | the voice's line and word times (picture and sound both read them), the take, the score alignment |
| `audio/raw/` | ElevenLabs takes: auditions, pronunciation tests, `voA`/`voB`, `music1` |
| `audio/vo_timeline.py` | word timings → `timeline.json` (checks the take against the script) |
| `audio/cues.json` | the film's sound-effect moments, exported by `render.mjs --cues` |
| `audio/mix.py` | voice + aligned, ducked score + synthesized effects → `out/mix.wav`, `audio/mix.mp3` |
| `vo/words_*.json` | Scribe word timings for both takes |
| `prep_assets.py` | recording frame sequences, the Your Mall tiles, resized Lookbook photos |

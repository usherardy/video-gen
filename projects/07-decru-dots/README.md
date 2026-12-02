# 07 DECRU dots

A 21.5-second 9:16 film for DECRU in the `launch-motion-graphics` "dot" style: off-white paper, ink-black dots and type, one
gradient accent, giant cropped words, abstract UI, eased camera moves with motion blur, and every shot handing a dot or circle
to the next. It is about the viewer's feed (sponsored, repetitive); DECRU is the punchline. No voiceover.

**Watch:** [`videos/decru-dots-9x16.mp4`](videos/decru-dots-9x16.mp4) (5 MB, 30 fps, adaptive motion blur)

| # | Time | Scene | On screen |
|---|---|---|---|
| 1 | 0-1.5 s | `wordStack` | Let's / talk / about / your |
| 2 | 1.5-3.5 s | `heroWord` | **Style** rising in a hot burgundy gradient, a whip-pan to its gradient full stop, which becomes an orb |
| 3 | 3.5-5 s | `photoOrbs` (plugin) | The orb stays centre ("Yours…"); orbs of real brand photos pop in: Streetwear… Minimal… Tailored… Avant-garde… |
| 4 | 5-7 s | `dotGrid` | `1,284 ads in your feed this week.` **[P]**; the grid implodes to one dot |
| 5 | 7-9 s | `bracketEcho` | [ Sponsored isn't style ] in burgundy brackets |
| 6 | 9-11 s | `wavePanels` | A marching dot wave over the panel "Your feed · sponsored / Ads": Same jacket ×4 |
| 7 | 11-13 s | `numberTicker` | Giant prices rolling faster; Sponsored… Retargeting… Trending now… Recommended for you… |
| 8 | 13-15 s | `heroToSentence` | A giant **Or…** shrinks into `Or… find your own.` |
| 9 | 15-17.5 s | `snapSearch` (plugin) | A dot opens into decru.co's jacket photo; viewfinder; shutter; keypoint dots; chips Jacket · Tailored · Neutral tone; the app's real results screen; an implosion |
| 10 | 17.5-19.5 s | `dotRing` | `0 → 1,200` **[P]** in burgundy, "independent brands" |
| 11 | 19.5-21.5 s | `decruLogo` (plugin) | **DECRU** (Montserrat SemiBold, -0.055em), Fashion, found. Not fed., DECRU.CO |

**Placeholders to replace before publishing:** **1,284** (ads in a feed per week) and **1,200** (brands on DECRU) are not real
figures. Edit them in `spec.json` (`dotGrid.text`, `dotRing.to`) and re-render.

**Look:** paper `#F3F1EC`, ink `#1A1614`; the one accent is a gradient from blush to terracotta to DECRU burgundy
(`#EBC2AE → #B5543C → #6B2028`), used for the full stop, the centre orb, the brackets, keypoints and the payoff number.
Type is Montserrat throughout (the brand's own), loaded into the engine as a variable font.

**Sound** (`audio/synth.py`, seeded numpy, no samples): 120 bpm in G major; every scene starts on the beat. A sparse piano motif
under the hook; a light kick, hats, off-beat piano and bass from the photo orbs on; busier hats, claps and a riser under the
price ticker; near-silence on "Or…"; the groove back, brighter, under the search and the payoff; a G major chord and a chime
on the wordmark. Effects sit at the exact times the scenes move: typing ticks, accelerating orb pops, a whoosh on the
whip-pan, dot patter and a suction on the implosion, a tick per bracket word, slot clicks on every ticker roll, a pop, shutter,
keypoint ticks, chip pops and a suction in the search, a whoosh as the ring flies in, a chime on the logo. Mastered to -14 LUFS.
Measured and drawn as a spectrogram; not listened to.

## Review

Two contact-sheet passes and phone-width (390 px) stills (first pass: readability 5/10; fixes are listed in `PROMPTS.md`), then
the rendered MP4 itself: 1080x1920, 30 fps, yuv420p, 21.5 s, AAC; -14.3 LUFS, true peak -3.8 dBFS; a storyboard from the MP4;
a frame-difference scan: the hand-offs are seamless (heroWord's dot → the centre orb, the grid's last dot → the brackets), no
flicker; the only still stretches are the 0.67 s breath on "Or… find your own." and the logo hold, both by design.
Scores: hook 8, readability at phone size 8, motion 8, variety 8, brand accuracy 8, sound sync 8 (every cut on the beat; every
effect at its scene's own motion time). The sound has been measured, not listened to.

## How it is built

The film is a JSON scene spec rendered by the `launch-motion-graphics` skill's engine (canvas, deterministic, Playwright +
ffmpeg, adaptive motion blur). Two DECRU scenes the catalogue doesn't have are plugin scenes in `plugins/decru-scenes.js`
(`photoOrbs`, `snapSearch`), plus `decruLogo` for the real wordmark. The engine preloads one image per scene, so each photo
scene reads one atlas: `assets/orbs_atlas.jpg` (six decru.co brand photos) and `assets/search_atlas.jpg` (decru.co's
vision-model example photo beside the app's results screen).

HyperFrames was not used: its CLI is fetched from npm (`npx hyperframes`), and the npm registry is not reachable from the
session that built this.

| File | What |
|---|---|
| `spec.json` | the film: 11 scenes, theme, Montserrat, the plugin |
| `plugins/decru-scenes.js` | `photoOrbs`, `snapSearch`, `decruLogo` |
| `assets/` | the two atlases and `Montserrat.woff2` |
| `audio/synth.py` | score, sound design and mastering: `audio/score.wav`, `out/mix.wav`, `audio/mix.mp3`, `beats.json` |
| `renders/`, `out/` | review sheets and stills, the mix and the full-quality master (both git-ignored; regenerated by the commands below) |

## Rebuild

`SKILL_DIR` is the `launch-motion-graphics` skill's folder. Run from this folder.
```bash
python3 audio/synth.py
```
```bash
node SKILL_DIR/scripts/render.cjs spec.json --sheet renders/sheet.png --sheet-fps 2.5 --sheet-cols 9 --sheet-width 240
```
```bash
node SKILL_DIR/scripts/render.cjs spec.json --out out/decru-dots-9x16.mp4 --audio out/mix.wav
```

## To confirm with DECRU before this is published

- the two **[P]** numbers above
- permission to use the brand and model photographs (the photo orbs and the search photo)

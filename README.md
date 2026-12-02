# video-gen

Code-driven motion graphics, made with Claude Code. Every film is an HTML page whose frames are a pure function of
time (`window.seek(t)`), rendered deterministically to MP4 with Playwright + ffmpeg, then scored and voiced on a
measured beat grid. The house rules for every project are in [`CLAUDE.md`](CLAUDE.md).

## Projects

| # | Project | Length | Formats | Watch | Prompts |
|---|---|---|---|---|---|
| 01 | [**Showreel**](projects/01-showreel): "I make pixels move", a motion-design résumé reel | 15 s | 16:9 | [showreel.mp4](projects/01-showreel/videos/showreel.mp4) | [prompts](projects/01-showreel/PROMPTS.md) |
| 02 | [**PromptItIn v1**](projects/02-promptitin/v1): "Vague prompts get vague answers" | 20 s | 9:16 · 1:1 · 16:9 | [9:16](projects/02-promptitin/v1/videos/promptitin-v1-9x16.mp4) · [1:1](projects/02-promptitin/v1/videos/promptitin-v1-1x1.mp4) · [16:9](projects/02-promptitin/v1/videos/promptitin-v1-16x9.mp4) | [prompts](projects/02-promptitin/PROMPTS.md#the-brief-v1-and-v2) |
| 02 | [**PromptItIn v2**](projects/02-promptitin/v2): "Your prompt is 40% there" | 20 s | 9:16 · 1:1 · 16:9 | [9:16](projects/02-promptitin/v2/videos/promptitin-v2-9x16.mp4) · [1:1](projects/02-promptitin/v2/videos/promptitin-v2-1x1.mp4) · [16:9](projects/02-promptitin/v2/videos/promptitin-v2-16x9.mp4) | [prompts](projects/02-promptitin/PROMPTS.md#v2-rebuilt-from-scratch) |
| 03 | [**DECRU launch film**](projects/03-decru): white, minimal, "Fashion, found. Not fed." | 30 s | 16:9 · 9:16 | [16:9](projects/03-decru/videos/decru-16x9.mp4) · [9:16](projects/03-decru/videos/decru-9x16.mp4) | [prompts](projects/03-decru/PROMPTS.md) |
| 04 | [**DECRU launch film V3**](projects/04-decru-launch): 11 scenes, real app recordings, cut to the voice | 69 s | 16:9 · 9:16 | in progress (rough cut) | [prompts](projects/04-decru-launch/PROMPTS.md) |
| 05 | [**DECRU reel**](projects/05-decru-reel): "ONE PHOTO.", a vertical reel with an upbeat synthesized score and no voiceover | 40 s | 9:16 | [9:16](projects/05-decru-reel/videos/decru-reel-9x16.mp4) | [prompts](projects/05-decru-reel/PROMPTS.md) |
| 06 | [**DECRU manifesto**](projects/06-decru-manifesto): "Your feed is an ad. Your taste isn't.", type-led, upbeat synthesized score | 20.6 s | 16:9 | [16:9](projects/06-decru-manifesto/videos/decru-manifesto-16x9.mp4) | [prompts](projects/06-decru-manifesto/PROMPTS.md) |
| 07 | [**DECRU dots**](projects/07-decru-dots): the launch-motion-graphics dot style, "Let's talk about your Style" | 21.5 s | 9:16 | [9:16](projects/07-decru-dots/videos/decru-dots-9x16.mp4) | [prompts](projects/07-decru-dots/PROMPTS.md) |

The `videos/` copies are light H.264 encodes, with voiceover, for watching and sharing. Full-quality CRF 16 masters
are regenerated into each project's `out/`, which is git-ignored.

## How each film was made

**01 Showreel.** Prompt: *"make a dynamic 15-second motion graphics video that shows what an incredible motion designer
you are, like it's your showreel for a résumé. go all out."*
Six shots, each a different technique (masked kinetic type, a dot grid through a text mask, a hand-projected 3D torus,
type physics, a live bezier editor, a self-counting ring) on a 120 bpm grid. The score is synthesized in Python;
the voiceover is ElevenLabs ("Victor").

**02 PromptItIn v1.** Prompt: a 20 s brief for promptitin.com: *"Use real screenshots… Never redraw the product UI from
imagination"*, a 5-beat story, 120 BPM music synthesized in code, and 9:16 / 1:1 / 16:9 from one timeline. Every UI frame
is cropped from the site's real screenshots; the UI assembles from tiles, three features get cursor clicks, then a
1,000-credit counter and the CTA. The voiceover is ElevenLabs ("Erik").

**02 PromptItIn v2.** Prompt: the same brief as v1, rebuilt from scratch with Claude Opus 5.5. New concept: "YOUR PROMPT IS 40% THERE"
match-cuts into the real score meter, the enhanced prompt streams in line by line, then real sidebar navigation, a
zoom-through on Continue, and an odometer. A new score with every UI event on the beat; ElevenLabs voiceover.

**03 DECRU.** Prompt: a full 30 s GSAP launch-film brief (shot list, motion rules, ElevenLabs music, SFX and VO, audio
wiring, single `index.html`). Checking decru.co showed it's a fashion-discovery app, so the film uses the real product.
A revision asked for *"clean… give a message… background white and minimal… the logo is incorrect."* The result: the
real Montserrat SemiBold wordmark, the site's halftone texture and hero lockup, and the message
"Too many ads. Too little taste." → MEET DECRU → "Ranked by your taste. Never by ad spend." → "Fashion, found. Not fed."

**04 DECRU V3.** Prompt: the "Official Product Launch Film V3" brief: an exact 150-word voiceover, an 11-scene storyboard,
"Apple × luxury fashion house", real app footage only. The voice came first (Bernadette, chosen from three auditions;
"Deh-kroo"), and every cut and line of type is timed to its words. The app scenes use DECRU's own screen recordings and
decru.co's brand images; the ElevenLabs score is aligned so its groove enters on "DECRU".

**05 DECRU reel.** Prompt: a 40 s vertical reel built from a script tested with the `viral-video-writing` skill (hook in the
first seconds, a re-hook every few seconds, the strongest feature in the middle, a callback ending). ElevenLabs was dropped,
so there is no voiceover: the on-screen type carries the message, and an upbeat score (piano riff and stabs, octave bass,
four-on-the-floor kick, a drop on the DECRU reveal) and effects are synthesized in code on a 120 bpm grid. Scene cuts and every effect are on the grid.

**06 DECRU manifesto.** Prompt: *"one more video with different format and text"*; the choices were 16:9, a type-led manifesto,
about 20 s and a new upbeat track. Big kinetic type ("Your feed is an ad. Your taste isn't.") cut with the real app recordings,
11 bars at 128 bpm with every scene on a bar line, and a swung piano-house score in A major synthesized in code. No voiceover.

**07 DECRU dots.** Prompt: the `launch-motion-graphics` skill, *"use these motion skills… give me prompt first that best suits
this fashion video"*. A JSON scene spec on the skill's canvas engine: ink dots on paper, one burgundy gradient accent, a dot
handed from shot to shot, two DECRU plugin scenes (photo orbs of real brand images, a visual-search sequence) and the real
wordmark. Placeholder numbers are marked [P]. A synthesized piano-and-percussion score with every effect on the scenes' motion.

Every prompt, verbatim, is in each project's `PROMPTS.md`. The studio setup prompts and four prompt patterns not yet
produced are in the root [`PROMPTS.md`](PROMPTS.md).

## Tools & skills

| Tool | Used for | Films |
|---|---|---|
| Claude Code (cloud session) | writing, rendering and reviewing everything | all |
| HTML Canvas 2D | the films' graphics, drawn as a pure function of t | 01, 02, 03 |
| GSAP 3.12.5 | the master timeline and DOM animation (cdnjs in 03, vendored in 04) | 03, 04 |
| Playwright + headless Chromium | frame-exact capture via `window.seek(t)`; site screenshots | all |
| ffmpeg / ffprobe | H.264 encode, two-pass loudnorm to -14 LUFS, `ebur128` checks, `silencedetect` | all |
| Python: numpy, scipy, soundfile | synthesized scores and the mixes | 01, 02, 03 |
| librosa | measuring each score's beat grid and the music drop | all |
| Pillow | screenshot crop checks; frosting app-screen photos and cropping brand photos so no faces show | 02, 03, 04 |
| ElevenLabs connector | voiceovers (TTS v4); music (v2.5); sound effects (v3); Scribe word timings | all; music 03, 04; SFX 03; Scribe 04 |
| [`shared/vo_mix.py`](shared/vo_mix.py) | places a voiceover on the beat grid, ducks the score, masters to -14 LUFS | 01, 02 |
| Brand sources | promptitin.com and decru.co (real assets, colors, fonts); `usherardy/DeCru-web` (read-only); DECRU's app screen recordings | 02, 03, 04 |
| Fonts | Anton + JetBrains Mono (01); Geist + Geist Mono + Gelasio (02); Montserrat (03, 04) | |

**Models:** Claude Sonnet 5.5 built the Showreel and PromptItIn v1. Claude Opus 5.5 built PromptItIn v2, every
voiceover, and DECRU films 03 and 04. Claude Sonnet 5.5 built the DECRU reel (05); Claude Opus 5.5 gave it its upbeat score and built the DECRU manifesto (06) and DECRU dots (07).
**Skills:** the `viral-video-writing` and `product-launch-motion` skills were used for 05, 06 and 07; the `launch-motion-graphics` skill's engine renders 07. The `remotion-motion-graphics` skill's craft rules (easing, staggered entrances, faster exits, push-ins on
stills) were applied in 04; Remotion itself was not used, since every film here is a plain-HTML `seek(t)` pipeline. No other
skills or plugins were used.

## Repo layout

```
video-gen/
├── README.md            this overview
├── PROMPTS.md           studio setup prompts, unproduced prompt patterns, tools & skills
├── CLAUDE.md            studio rules (render contract, look, sound, review loop, pipeline)
├── package.json         shared Node deps: Playwright + webfonts
├── shared/
│   └── vo_mix.py        voiceover placement + ducking + mastering
└── projects/
    ├── 01-showreel/
    ├── 02-promptitin/
    │   ├── assets/      real screenshots, logo and fonts from promptitin.com (shared by v1 and v2)
    │   ├── v1/
    │   └── v2/
    ├── 03-decru/
    └── 04-decru-launch/
```

Each film folder has the same shape:

| Path | What |
|---|---|
| `index.html` (+ `film.js`) | the film; `window.seek(t)` paints frame t (DECRU: `index.src.html` → `build.mjs` → `index.html`) |
| `timeline.json` | scene cuts and events, read by both picture and sound |
| `audio/` | the score: `synth.py` (01, 02) or `mix.py` with the ElevenLabs takes in `raw/` (03) |
| `vo/` | voiceover takes + `config.json` for `shared/vo_mix.py` (01, 02) |
| `render.mjs` | contact sheet, spot frames, or the full MP4 into `out/` |
| `videos/` | the finished, watchable MP4s (the only MP4s in git) |
| `README.md` | what the film is and how to rebuild it |
| `PROMPTS.md` | every prompt behind the film, the generation prompts, and the tools and skills used |

## Setup

```bash
npm install
```
```bash
pip install numpy scipy soundfile librosa pillow
```
ffmpeg and a Playwright Chromium are also required.

## Rebuild a film

Run from the film's folder (e.g. `projects/01-showreel`):
```bash
python3 audio/synth.py
```
```bash
python3 ../../shared/vo_mix.py vo/config.json
```
```bash
node render.mjs --contact
```
```bash
node render.mjs
```
PromptItIn takes `--fmt 9x16|1x1|16x9` and its mixer path is `../../../shared/vo_mix.py`. Both DECRU films have their own
steps: [03](projects/03-decru/README.md), [04](projects/04-decru-launch/README.md).

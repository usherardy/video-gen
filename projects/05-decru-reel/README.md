# 05 DECRU reel (picture drafted, voice and music pending)

A 41-second vertical (9:16) launch reel for DECRU, written to hold attention: a hook in the first seconds, a re-hook
at least every 8 s, the strongest feature in the middle, and a callback ending.

| File | What |
|---|---|
| [`PROMPTS.md`](PROMPTS.md) | the full build prompt, how it was tested, and the planned generation prompts |
| `script.txt` | the voiceover script, one spoken line per line (on-screen copy, capital DECRU) |
| `script_tts.txt` | the same script with the name written "Dee-kroo", for ElevenLabs |
| `index.src.html` → `build.mjs` → `index.html` | the film: one paused GSAP timeline, `window.seek(t)`, 9:16 only; shared brand assets are read from `../04-decru-launch/assets` |
| `timeline.json` | line and word times. **Currently estimated** (about 3.6 words/s) by `audio/est_timeline.py`; the real voice's Scribe timings replace it and the picture re-times itself |
| `prep_assets.py` | frame sequences of the two app recordings (from film 04's files) |
| `render.mjs` | `--contact`, `--frames a,b`, `--check` (safe zone), `--silent-test`, `--cues`, and the full render |

**House decisions:** the name is spoken "Dee-kroo"; the wordmark and every on-screen mention are capital DECRU.

**Check the script score** (the `viral-video-writing` skill's checker, from the folder that holds that skill):
```bash
python3 viral-video-writing/scripts/score.py projects/05-decru-reel/script.txt
```

**To confirm with DECRU before this is published:**
- "nothing in it is ranked by ad spend" (from DECRU's own messaging in films 03 and 04)
- brands from India, Australia, the UK and Lagos (from the app recordings and storefront tiles)
- "link in bio" assumes the reel is posted on Instagram
- permission to use the brand and model photographs

## Status

- **Done:** all 8 scenes of the picture, safe-zone check clean (0 violations), no JS errors, live playback works with audio blocked.
  Review so far (two contact-sheet passes): hook 7, readability 6, variety 7, brand accuracy 7; motion and sound sync are not scored yet.
- **Blocked:** the ElevenLabs connector was not connected to the session that built this, so there is no voiceover, score or
  mixed sound yet, and every cut is on estimated timings. Connect it at claude.ai/customize/connectors and start a new session.
- **Next:** pronunciation test of "Dee-kroo", one take of `script_tts.txt`, Scribe word timings into `timeline.json`, music,
  `audio/mix.py` (voice, ducked score, synthesized effects from `--cues`), then re-run the contact-sheet loop until every score is 8+
  and only then the full render into `out/` and a light copy in `videos/`.
- **Known gaps:** the visual-search recording is still missing (decru.co's example is used), the app recordings show the in-app
  "DeCru" header, and the last frame does not yet match the first, so it does not loop seamlessly.

Rebuild: `python3 prep_assets.py`, `node build.mjs`, then `node render.mjs --contact`.

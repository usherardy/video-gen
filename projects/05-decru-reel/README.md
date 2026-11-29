# 05 DECRU reel (brief only, not built yet)

A 41-second vertical (9:16) launch reel for DECRU, written to hold attention: a hook in the first seconds, a re-hook
at least every 8 s, the strongest feature in the middle, and a callback ending.

| File | What |
|---|---|
| [`PROMPTS.md`](PROMPTS.md) | the full build prompt, how it was tested, and the planned generation prompts |
| `script.txt` | the voiceover script, one spoken line per line (on-screen copy, capital DECRU) |
| `script_tts.txt` | the same script with the name written "Dee-kroo", for ElevenLabs |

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

**Still missing:** the visual-search screen recording (decru.co's example is the fallback), and the film itself.

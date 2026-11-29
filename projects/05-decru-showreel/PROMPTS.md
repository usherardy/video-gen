# 05 DECRU showreel: prompts, tools & skills

The main prompt is quoted verbatim. An arrow notes what it led to.

## The brief

```text
Make a dynamic  30-60s-second motion graphics video for [ decru] (decru.co), with the energy
of a motion designer's showreel. Go all out.

Assets
- Visit the site. Use real screenshots (Playwright), the real logo, real colors and fonts.
  Save everything to ./assets and list what you found before you animate.
- Never redraw the product UI from imagination. Crop and animate the real thing.

Story (one beat each, 2 to 4 seconds)
1. Hook: the problem in 5 words of huge kinetic type.
2. The product appears, the UI assembles itself piece by piece.
3. Three features, each as a UI moment with a cursor doing a real action.
4. One number that proves it works: [1000].
5. Logo lockup + [login to get better proimpts].

Sound
- Original music, 120 BPM, synthesized in code. UI clicks and whooshes on the beat.

Format: 1080x1920 (9:16) first, then 1:1 and 16:9 from the same timeline.
Before the full render, show me a contact sheet of one frame per beat. use the  use this Fashion was never meant to look the same on everyone.
[… the 150-word DECRU script, as in ../04-decru-launch/PROMPTS.md …]
DECRU.
Fashion, found. Not fed. use the resources that were already put in the file
```

→ A new film folder reusing 03/04's assets. Asked before starting: the script reads ~65 s, so it was kept word for word
and tightened to 60 s on the grid; "1000" and "login to get better prompts" came from the PromptItIn brief, so the number
is a real DECRU fact (28 brands, counted in decru.co's live marquee) and the CTA is the tagline + decru.co.

## Follow-ups that shaped it

- *"use the pronunciation dee-cru"* → the name written "Dee-cru" in the TTS text only (Scribe hears "D-crew").
- *"lets try a different audio tone"*, *"give me both but punchier"*, *"give me more options, we need a brand identity"*,
  *"lets use mellissa's tone"* → takes from Bernadette and Melissa, calm and punchy; Melissa punchy was chosen.
- *"do not use this logo, use another one, we have changed it"* (the serif "DeCru") → the live decru.co identity:
  the D-arrow mark + Montserrat SemiBold "DECRU"; the old logo cropped out of the app recording.

## ElevenLabs

| What | Model | Settings |
|---|---|---|
| Voice (used) | `eleven_v4` | Melissa `56AXTUrP5111zTiNzpK0`, tags `[punchy, assertive, rhythmic, fast-paced fashion-ad energy, crisp consonants, short decisive pauses]` |
| Other takes | `eleven_v4` | Bernadette `2otYROpSb1JJz46llGht` calm + punchy; Melissa calm (`vo/take_*.mp3`) |
| Word timings | `eleven_scribe_v1` | on the Melissa punchy take → `vo/words.json` |

## Tools

Playwright + headless Chromium (site capture, frame-exact render), Canvas 2D, ffmpeg (encode, loudnorm, ebur128),
Python numpy/scipy/soundfile/librosa (score, mix, beat measurement).

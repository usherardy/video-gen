# 07 DECRU dots: prompts, tools & skills

## The request

The `launch-motion-graphics` skill was invoked with:
```text
us these motion skills to create the video, adjust everythin,use hyper frames as well to create stuff, after that if we need we can createa scence, or give me prompt first that best suits this fasioun video motion graphics and ig you need any details
```

Asked for the details the style depends on, the answers were:
- **Numbers:** placeholders for now, clearly marked, replaced before publishing
- **Format:** 9:16, about 20 s
- **Fashion-photo scenes:** plugin scenes inside the dot engine (HyperFrames' CLI could not be installed: npm is unreachable)
- **Typeface:** Montserrat (DECRU's own)

## The prompt (written first, as asked)

```text
Make a 21-second 9:16 launch film for DECRU (decru.co), a fashion discovery app for independent brands, in the
launch-motion-graphics "dot" style: warm off-white canvas, ink-black dots and type, one gradient accent, giant cropped words,
abstract UI, fast eased camera moves with motion blur. Every shot hands a dot or circle to the next.
Arc: Hook → Subject → People → Scale → Thesis → Pain → Escalation → Turn → Product → Payoff → Reveal.
The film is about the viewer's feed (sponsored, repetitive), not the app's feature list; DECRU is the punchline.
Brand: Montserrat (SemiBold wordmark "DECRU", always capital), paper #F3F1EC, ink #1A1614, one accent gradient from
blush to terracotta to DECRU burgundy #6B2028. Real photos only: decru.co's brand images and its vision-model example;
the app's own results screen. Numbers marked [P] are placeholders to replace before publishing.
No voiceover (on-screen type carries it); a synthesized piano-and-percussion pulse with SFX matched to motion
(pops, ticks, whooshes, an implosion, a slot roll, near-silence on the turn, a chime on the logo), -14 LUFS.
Every scene starts on the 120 bpm beat. Contact sheet first; fix until every CLAUDE.md score is 8+; then render.
```

## What changed in review

- **Readability at 9:16** (first sheet: 5/10): bigger hook words, a shorter thesis ("Sponsored isn't style"), larger panel
  rows, ticker status, ring number and sentence; phone-width (390 px) stills checked.
- **The panel** overlapped itself in Montserrat (wider than the style's Inter): the title became "Ads" with the eyebrow
  "Your feed · sponsored", and the divider moved.
- **Search captions** overlapped at the swap (`revealWords` sets its own alpha): alpha now goes through its option.
- **The logo**: the built-in logo draws at weight 500; a `decruLogo` plugin draws the real SemiBold wordmark at -0.055em.
- **Frame 0** now opens with the first word already typing.

## Generation prompts

None: no ElevenLabs, HyperFrames or other generation service. Picture and sound are code.

## Tools and skills used

- `launch-motion-graphics` skill: the engine, 9 of its scene types, the renderer (contact sheets, stills, motion blur, mux)
- `product-launch-motion` (motion direction) and `viral-video-writing` (hook rules) skills
- Pillow (the two image atlases), numpy and `wave` (sound), ffmpeg (`loudnorm`, `ebur128`, `showspectrumpic`), Playwright
- Model: Claude Opus 5.5

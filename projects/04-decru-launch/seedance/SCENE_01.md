# Scene 01 · 0:00–0:15 · motion-graphics opening

One 15 s Seedance shot (the 2.0 maximum). The film cuts to the voice later, so I retime the clip; what matters is that the beats are in order.

## The beats

| Time | Beat | Hero motion | Type (film) |
|---|---|---|---|
| 0:00–0:04.5 | **Individuality** | Fabric whip + halftone dot wipe, a new look every ~0.9 s | "Individuality." slams in at 3.4 s |
| 0:04.5–0:12.5 | **Sameness** | Looks multiply into dot-built photos; the grid scrolls faster, then stops dead at 10.2 s | "Discovering." struck through at 11.2 s → "Following." at 11.7 s |
| 0:12.5–0:15 | **More personal** | The grid collapses row by row; a warm portrait rises | "More personal." wipes in at 14.5 s |

## Motion-graphics principles used

- **Easing and timing:** every move is "fast ease-out, soft settle" (expo/power3 out); only the camera pull-backs use in-out. Never linear.
- **Anticipation and follow-through:** a small pull-back before each fabric whip; overshoot and settle on every word and panel.
- **Staggering and overlap:** letters rise one after another, panels land a beat apart, the next move starts before the last one settles.
- **Hold and contrast:** a hard stop after the scroll, a held word after every hit. Stillness is what makes the next move feel fast.
- **One hero per beat:** the jacket whip (beat 1), the endless grid (2), the one portrait (3). Everything else stays quiet.
- **A single motion language:** the halftone dot grid is the connective tissue: it wipes the cuts, builds the photos, and drains away. It is always the same grid.
- **Rhythm:** beat 1 cuts about every 0.9 s; the scroll accelerates; then a long, calm hold before "More personal." Something new every 2–4 s.
- **Kinetic type:** mask reveals, stagger, overshoot, strikethrough, tracking from wide to tight. No fade-only entrances.
- **Secondary motion:** fabric, hair and light keep moving a little under every pose.
- **Restraint:** two accents only (black, a trace of burgundy), large negative space, no glow or glass or neon.

## Which version to generate

- **Version A, plate (recommended):** no type. Frames are first + last. I add every word in the film, crisp, on the exact voice timing. Seedance tends to misspell lettering.
- **Version B, with type:** the same shot, with the four phrases written into the prompt, first frame only (a last frame would have to be type-free). Try it once; if any word is misspelled or garbled, use A.
- If a 15 s take drifts (faces change, beats merge), use the numbered paragraphs of A as three separate clips, with the frames in the table at the end.

**Dreamina:** First and last frames mode (B: first frame only), Seedance 2.0 (Mini if that is all you have), 1080p if offered, **15 s**, audio off, aspect ratio set explicitly.

### 16:9 · A · plate (no type)  (1467 characters)

Frames: first `frames/S01_start_16x9.png`, last `frames/S01_end_16x9.png` → return `S01_16x9.mp4`

```text
A 15-second fashion motion-graphics film. Warm off-white paper, deep ink black, a trace of burgundy. Brand texture: a fine halftone dot grid, small black dots on a regular grid with soft oval falloff, orderly, never random particles. Motion: fast ease-out moves that settle softly, a small pull-back before each whip, slight overshoot then settle, staggered timing, a hard hold after every hit. Light black geometric sans-serif type. Generous negative space. No neon, no glow. 1) 0:00–0:04.5 Open moving on the black-and-white editorial photo. The black jacket whips across the frame like a curtain, carried by a halftone dot wipe (dots swell from pin-points to solid black, then shrink away) to reveal a model in a grey streetwear hoodie. Three more whips, about 0.9 s apart, reveal a cream minimal knit, a green mohair coat, then tailored linen. The camera pulls back and the looks settle as three tall panels on warm off-white paper. Keep the lower page empty. 2) 0:04.5–0:12.5 The looks shrink and multiply into rows of identical copies, each photo resolving into halftone dots (bigger where darker). The endless grid scrolls downward, accelerating with motion blur, then stops dead at 10.2 s under a pale veil. Keep the middle clear. 3) 0:12.5–0:15 The frozen grid collapses downward row by row in a clean wipe, leaving warm off-white paper with a faint patch of dots. A warm-lit portrait rises on the left with a slow push-in. End on this still, composed frame.
```

### 16:9 · B · with type  (1788 characters)

Frames: first `frames/S01_start_16x9.png` → return `S01_16x9_type.mp4`

```text
A 15-second fashion motion-graphics film. Warm off-white paper, deep ink black, a trace of burgundy. Brand texture: a fine halftone dot grid, small black dots on a regular grid with soft oval falloff, orderly, never random particles. Motion: fast ease-out moves that settle softly, a small pull-back before each whip, slight overshoot then settle, staggered timing, a hard hold after every hit. Light black geometric sans-serif type. Generous negative space. No neon, no glow. 1) 0:00–0:04.5 Open moving on the black-and-white editorial photo. The black jacket whips across the frame like a curtain, carried by a halftone dot wipe (dots swell from pin-points to solid black, then shrink away) to reveal a model in a grey streetwear hoodie. Three more whips, about 0.9 s apart, reveal a cream minimal knit, a green mohair coat, then tailored linen. The camera pulls back and the looks settle as three tall panels on warm off-white paper. At 3.4 s the word "Individuality." slams in large, letters rising from a mask with a short stagger, overshooting then settling. 2) 0:04.5–0:12.5 The looks shrink and multiply into rows of identical copies, each photo resolving into halftone dots (bigger where darker). The endless grid scrolls downward, accelerating with motion blur, then stops dead at 10.2 s under a pale veil. The word "Discovering." appears large; at 11.2 s a black strikethrough wipes across it and it dims; at 11.7 s "Following." rises beneath it in solid black. 3) 0:12.5–0:15 The frozen grid collapses downward row by row in a clean wipe, leaving warm off-white paper with a faint patch of dots. A warm-lit portrait rises on the left with a slow push-in. At 14.5 s "More personal." wipes in on the right, letters tracking from wide to tight. End on this still, composed frame.
```

### 9:16 · A · plate (no type)  (1482 characters)

Frames: first `frames/S01_start_9x16.png`, last `frames/S01_end_9x16.png` → return `S01_9x16.mp4`

```text
A 15-second fashion motion-graphics film. Warm off-white paper, deep ink black, a trace of burgundy. Brand texture: a fine halftone dot grid, small black dots on a regular grid with soft oval falloff, orderly, never random particles. Motion: fast ease-out moves that settle softly, a small pull-back before each whip, slight overshoot then settle, staggered timing, a hard hold after every hit. Light black geometric sans-serif type. Generous negative space. No neon, no glow. 1) 0:00–0:04.5 Open moving on the black-and-white editorial photo. The black jacket whips across the frame like a curtain, carried by a halftone dot wipe (dots swell from pin-points to solid black, then shrink away) to reveal a model in a grey streetwear hoodie. Three more whips, about 0.9 s apart, reveal a cream minimal knit, a green mohair coat, then tailored linen. The camera pulls back and the looks settle as a two-by-two grid of tall panels on warm off-white paper. Keep the lower page empty. 2) 0:04.5–0:12.5 The looks shrink and multiply into rows of identical copies, each photo resolving into halftone dots (bigger where darker). The endless grid scrolls downward, accelerating with motion blur, then stops dead at 10.2 s under a pale veil. Keep the middle clear. 3) 0:12.5–0:15 The frozen grid collapses downward row by row in a clean wipe, leaving warm off-white paper with a faint patch of dots. A warm-lit portrait rises on the left with a slow push-in. End on this still, composed frame.
```

### 9:16 · B · with type  (1803 characters)

Frames: first `frames/S01_start_9x16.png` → return `S01_9x16_type.mp4`

```text
A 15-second fashion motion-graphics film. Warm off-white paper, deep ink black, a trace of burgundy. Brand texture: a fine halftone dot grid, small black dots on a regular grid with soft oval falloff, orderly, never random particles. Motion: fast ease-out moves that settle softly, a small pull-back before each whip, slight overshoot then settle, staggered timing, a hard hold after every hit. Light black geometric sans-serif type. Generous negative space. No neon, no glow. 1) 0:00–0:04.5 Open moving on the black-and-white editorial photo. The black jacket whips across the frame like a curtain, carried by a halftone dot wipe (dots swell from pin-points to solid black, then shrink away) to reveal a model in a grey streetwear hoodie. Three more whips, about 0.9 s apart, reveal a cream minimal knit, a green mohair coat, then tailored linen. The camera pulls back and the looks settle as a two-by-two grid of tall panels on warm off-white paper. At 3.4 s the word "Individuality." slams in large, letters rising from a mask with a short stagger, overshooting then settling. 2) 0:04.5–0:12.5 The looks shrink and multiply into rows of identical copies, each photo resolving into halftone dots (bigger where darker). The endless grid scrolls downward, accelerating with motion blur, then stops dead at 10.2 s under a pale veil. The word "Discovering." appears large; at 11.2 s a black strikethrough wipes across it and it dims; at 11.7 s "Following." rises beneath it in solid black. 3) 0:12.5–0:15 The frozen grid collapses downward row by row in a clean wipe, leaving warm off-white paper with a faint patch of dots. A warm-lit portrait rises on the left with a slow push-in. At 14.5 s "More personal." wipes in on the right, letters tracking from wide to tight. End on this still, composed frame.
```

Negative prompt (put in the prompt as "Avoid: …" if there is no negative field):
```text
no distorted faces, no melting, no extra limbs or fingers, no extra heads, no random floating particles, no neon, no glow, no cartoon or illustration look, no watermark, no flicker, no camera shake, no crossfade
```

## If you split it into three clips (version A)

| Clip | Length | First frame | Last frame | Prompt |
|---|---|---|---|---|
| 1 | 5 s | `S01_start_*` | `O_strip_*` | paragraph 1 (with the header) |
| 2 | 8 s | `O_strip_*` | `T2_*_first` | paragraph 2 (with the header) |
| 3 | 4 s | `T2_*_first` | `S01_end_*` | paragraph 3 (with the header) |

Each clip then ends on the next one's first frame, so the three join without a seam.

## Optional: reference images

If Dreamina's **Omni reference** mode lets you add several images, `frames/refs/` has the five looks the paragraphs mention (streetwear hoodie, minimal knit, avant-garde green coat, tailored linen, warm portrait). They stop Seedance inventing its own people. Use them *in addition to* the first frame; I have not seen how Dreamina treats the two together, so test one clip.

## Joining the scenes

The next 15 s scene starts from this scene's last frame (`S01_end_*`), so the film joins up the same way. Every scene is then retimed to the voice, its type and sound are added in the film, and the dot grid is kept identical throughout.

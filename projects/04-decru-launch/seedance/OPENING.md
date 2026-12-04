# DECRU V3: the big opening (first 18 s)

Four chained shots instead of small transitions: each one ends on the next one's first frame, so they cut together without a seam.
Order in the film: **O1 → O2 → T2 → O3**. The first 15 s are O1, O2 and T2; O3 carries on to 18 s.

**In Dreamina:** mode **First and last frames**, model **Seedance 2.0** (Mini if that is all you have), **1080p if offered**, audio off. Set the **aspect ratio explicitly** (16:9 or 9:16) to match the frames, and the length below. Each shot needs a 16:9 and a 9:16 clip. No type is in any frame; all type is added in the film.

| Shot | Film seconds | Length | Frames | Return files |
|---|---|---|---|---|
| O1 | 0–4.5 | 5 s | first + last | O1_16x9.mp4, O1_9x16.mp4 |
| O2 | 4.5–12.45 | 8 s | first + last | O2_16x9.mp4, O2_9x16.mp4 |
| O3 | 13.8–17.75 | 5 s | first + last | O3_16x9.mp4, O3_9x16.mp4 |

T2 (already in the pack, `T2_*_first.png` → `T2_*_last.png`): the frozen grid falls away like sheets of paper to reveal the warm-lit portrait. It sits between O2 and O3.

## O1 · Individuality: the black jacket becomes a fabric curtain; a chain of looks, each cut hidden inside moving cloth

- **Film:** 0–4.5 s · **Length:** 5 s (I retime it to fit)
- **16:9:** first `frames/L1_16x9_first.png`, last `frames/O_strip_16x9.png` → return `O1_16x9.mp4`
- **9:16:** first `frames/L1_9x16_first.png`, last `frames/O_strip_9x16.png` → return `O1_9x16.mp4`

Prompt (16:9):
```text
A fast, fluid chain of fabric match cuts. The oversized black jacket whips across the whole frame like a curtain and pulls away to reveal a young man with dark curly hair in a pink printed shirt. A sweep of cloth hides the next cut and pulls away to reveal a woman in a huge green mohair coat on a black studio set. One more sweep of cloth reveals a person in a cream linen corset top and wide trousers. The camera pulls back as the three looks settle side by side as tall panels on a warm off-white page. Every cut is hidden inside moving fabric, never a dissolve. Energetic, precise, editorial fashion film. Keep every person and garment exactly as in the frames; no text.
```

Prompt (9:16):
```text
A fast, fluid chain of fabric match cuts. The oversized black jacket whips across the whole frame like a curtain and pulls away to reveal a young man with dark curly hair in a pink printed shirt. A sweep of cloth hides the next cut and pulls away to reveal a woman in a navy sheer dress, then a woman in a black-and-white zebra-print dress, then a person in a cream linen corset top and wide trousers. The camera pulls back as the four looks settle as a two-by-two grid of tall panels on a warm off-white page. Every cut is hidden inside moving fabric, never a dissolve. Energetic, precise, editorial fashion film. Keep every person and garment exactly as in the frames; no text.
```
Negative prompt (paste into the prompt as "Avoid: …" if there is no negative field):
```text
no distorted faces, no melting, no extra limbs or fingers, no extra heads, no text, no letters, no logos, no watermark, no flicker, no camera shake, no dissolve or crossfade, no cartoon or illustration look
```

## O2 · The problem: the looks multiply into an endless, accelerating grid, then freeze under a pale veil

- **Film:** 4.5–12.45 s · **Length:** 8 s (I retime it to fit)
- **16:9:** first `frames/O_strip_16x9.png`, last `frames/T2_16x9_first.png` → return `O2_16x9.mp4`
- **9:16:** first `frames/O_strip_9x16.png`, last `frames/T2_9x16_first.png` → return `O2_9x16.mp4`

Prompt (16:9):
```text
Starting from the looks on the page, the camera pulls back fast while each photograph splits into smaller and smaller identical copies, row after row, until the whole frame is an endless grid of pale, near-identical product cards scrolling downward faster and faster. The scroll reaches a blur, then everything freezes dead still as a pale off-white veil settles over the grid. Relentless, hypnotic, a little claustrophobic, then silence. No text. Keep every person and garment exactly as in the frames; no text.
```

Prompt (9:16):
```text
Starting from the looks on the page, the camera pulls back fast while each photograph splits into smaller and smaller identical copies, row after row, until the whole frame is an endless grid of pale, near-identical product cards scrolling downward faster and faster. The scroll reaches a blur, then everything freezes dead still as a pale off-white veil settles over the grid. Relentless, hypnotic, a little claustrophobic, then silence. No text. Keep every person and garment exactly as in the frames; no text.
```
Negative prompt (paste into the prompt as "Avoid: …" if there is no negative field):
```text
no distorted faces, no melting, no extra limbs or fingers, no extra heads, no text, no letters, no logos, no watermark, no flicker, no camera shake, no dissolve or crossfade, no cartoon or illustration look
```

## O3 · The philosophy: one continuous glide from a warm-lit portrait to a sunlit one (Optional: this one runs past the 15 s mark)

- **Film:** 13.8–17.75 s · **Length:** 5 s (I retime it to fit)
- **16:9:** first `frames/T2_16x9_last.png`, last `frames/T3_16x9_first.png` → return `O3_16x9.mp4`
- **9:16:** first `frames/T2_9x16_last.png`, last `frames/T3_9x16_first.png` → return `O3_9x16.mp4`

Prompt (16:9):
```text
One continuous, unhurried camera glide across a warm off-white page, from a woman in warm side light holding a sculptural bag to a smiling woman in a green top beside a woven basket of flowers. Soft light and fabric move gently in both portraits as the camera passes; the page between them is calm and empty. No cuts. Intimate, confident, editorial. Keep every person and garment exactly as in the frames; no text.
```

Prompt (9:16):
```text
One continuous, unhurried camera glide across a warm off-white page, from a woman in warm side light holding a sculptural bag to a smiling woman in a green top beside a woven basket of flowers. Soft light and fabric move gently in both portraits as the camera passes; the page between them is calm and empty. No cuts. Intimate, confident, editorial. Keep every person and garment exactly as in the frames; no text.
```
Negative prompt (paste into the prompt as "Avoid: …" if there is no negative field):
```text
no distorted faces, no melting, no extra limbs or fingers, no extra heads, no text, no letters, no logos, no watermark, no flicker, no camera shake, no dissolve or crossfade, no cartoon or illustration look
```

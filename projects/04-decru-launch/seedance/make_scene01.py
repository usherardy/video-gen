#!/usr/bin/env python3
"""Scene 01 (film 0:00-0:15) as a motion-graphics shot for Dreamina: dot-grid wipes, kinetic type, fabric match cuts.
Run from the film's folder: python3 seedance/make_scene01.py   (needs seedance/frames from make_pack.py + make_opening.py)
Writes seedance/frames/S01_*.png, seedance/frames/refs/*.png, seedance/SCENE_01.md, out/seedance-scene01.zip.
"""
import shutil, sys, zipfile
from pathlib import Path
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_pack import HERE, FR, PACK, film_frames

HEADER = ('A 15-second fashion motion-graphics film. Warm off-white paper, deep ink black, a trace of burgundy. Brand texture: a fine halftone dot grid, '
          'small black dots on a regular grid with soft oval falloff, orderly, never random particles. Motion: fast ease-out moves that settle softly, '
          'a small pull-back before each whip, slight overshoot then settle, staggered timing, a hard hold after every hit. Light black geometric '
          'sans-serif type. Generous negative space. No neon, no glow.')
END = {'16x9': 'as three tall panels', '9x16': 'as a two-by-two grid of tall panels'}


def beats(fmt, typed):
    t = lambda x: ' ' + x if typed else ''
    p1 = ('1) 0:00–0:04.5 Open moving on the black-and-white editorial photo. The black jacket whips across the frame like a curtain, carried by a '
          'halftone dot wipe (dots swell from pin-points to solid black, then shrink away) to reveal a model in a grey streetwear hoodie. Three more '
          'whips, about 0.9 s apart, reveal a cream minimal knit, a green mohair coat, then tailored linen. The camera pulls back and the looks '
          f'settle {END[fmt]} on warm off-white paper.' + ('' if typed else ' Keep the lower page empty.') +
          t('At 3.4 s the word "Individuality." slams in large, letters rising from a mask with a short stagger, overshooting then settling.'))
    p2 = ('2) 0:04.5–0:12.5 The looks shrink and multiply into rows of identical copies, each photo resolving into halftone dots (bigger where darker). '
          'The endless grid scrolls downward, accelerating with motion blur, then stops dead at 10.2 s under a pale veil.' +
          ('' if typed else ' Keep the middle clear.') +
          t('The word "Discovering." appears large; at 11.2 s a black strikethrough wipes across it and it dims; at 11.7 s "Following." rises beneath it in solid black.'))
    p3 = ('3) 0:12.5–0:15 The frozen grid collapses downward row by row in a clean wipe, leaving warm off-white paper with a faint patch of dots. '
          'A warm-lit portrait rises on the left with a slow push-in.' +
          t('At 14.5 s "More personal." wipes in on the right, letters tracking from wide to tight.') + ' End on this still, composed frame.')
    return [p1, p2, p3]


PRINCIPLES = [
    ('Easing and timing', 'every move is "fast ease-out, soft settle" (expo/power3 out); only the camera pull-backs use in-out. Never linear.'),
    ('Anticipation and follow-through', 'a small pull-back before each fabric whip; overshoot and settle on every word and panel.'),
    ('Staggering and overlap', 'letters rise one after another, panels land a beat apart, the next move starts before the last one settles.'),
    ('Hold and contrast', 'a hard stop after the scroll, a held word after every hit. Stillness is what makes the next move feel fast.'),
    ('One hero per beat', 'the jacket whip (beat 1), the endless grid (2), the one portrait (3). Everything else stays quiet.'),
    ('A single motion language', 'the halftone dot grid is the connective tissue: it wipes the cuts, builds the photos, and drains away. It is always the same grid.'),
    ('Rhythm', 'beat 1 cuts about every 0.9 s; the scroll accelerates; then a long, calm hold before "More personal." Something new every 2–4 s.'),
    ('Kinetic type', 'mask reveals, stagger, overshoot, strikethrough, tracking from wide to tight. No fade-only entrances.'),
    ('Secondary motion', 'fabric, hair and light keep moving a little under every pose.'),
    ('Restraint', 'two accents only (black, a trace of burgundy), large negative space, no glow or glass or neon.'),
]


def main():
    for fmt in ('16x9', '9x16'):
        shutil.copy(film_frames(fmt, [15.0])[0], FR / f'S01_end_{fmt}.png')
        shutil.copy(FR / f'L1_{fmt}_first.png', FR / f'S01_start_{fmt}.png')
    refs = FR / 'refs'; refs.mkdir(exist_ok=True)
    for name, src in (('ref_streetwear_hoodie', 'assets/brands/activeist.webp'), ('ref_minimal_knit', 'assets/site/home_leblanc.webp'),
                      ('ref_avantgarde_green_coat', 'assets/site/home_zankov.webp'), ('ref_tailored_linen', 'assets/brands/kwameadusei.webp'),
                      ('ref_warm_portrait', 'assets/lookbook/tintah.jpg')):
        Image.open(HERE / src).convert('RGB').save(refs / f'{name}.png')
    out = ['# Scene 01 · 0:00–0:15 · motion-graphics opening', '',
           'One 15 s Seedance shot (the 2.0 maximum). The film cuts to the voice later, so I retime the clip; what matters is that the beats are in order.', '',
           '## The beats', '', '| Time | Beat | Hero motion | Type (film) |', '|---|---|---|---|',
           '| 0:00–0:04.5 | **Individuality** | Fabric whip + halftone dot wipe, a new look every ~0.9 s | "Individuality." slams in at 3.4 s |',
           '| 0:04.5–0:12.5 | **Sameness** | Looks multiply into dot-built photos; the grid scrolls faster, then stops dead at 10.2 s | "Discovering." struck through at 11.2 s → "Following." at 11.7 s |',
           '| 0:12.5–0:15 | **More personal** | The grid collapses row by row; a warm portrait rises | "More personal." wipes in at 14.5 s |', '',
           '## Motion-graphics principles used', '']
    out += [f'- **{a}:** {b}' for a, b in PRINCIPLES]
    out += ['', '## Which version to generate', '',
            '- **Version A, plate (recommended):** no type. Frames are first + last. I add every word in the film, crisp, on the exact voice timing. Seedance tends to misspell lettering.',
            '- **Version B, with type:** the same shot, with the four phrases written into the prompt, first frame only (a last frame would have to be type-free). Try it once; if any word is misspelled or garbled, use A.',
            '- If a 15 s take drifts (faces change, beats merge), use the numbered paragraphs of A as three separate clips, with the frames in the table at the end.', '',
            '**Dreamina:** First and last frames mode (B: first frame only), Seedance 2.0 (Mini if that is all you have), 1080p if offered, **15 s**, audio off, aspect ratio set explicitly.', '']
    for fmt, ratio in (('16x9', '16:9'), ('9x16', '9:16')):
        for typed, title in ((False, 'A · plate (no type)'), (True, 'B · with type')):
            para = beats(fmt, typed)
            prompt = HEADER + ' ' + ' '.join(para)
            first = f'`frames/S01_start_{fmt}.png`'
            last = '' if typed else f', last `frames/S01_end_{fmt}.png`'
            out += [f'### {ratio} · {title}  ({len(prompt)} characters)', '', f'Frames: first {first}{last} → return `S01_{fmt}{"_type" if typed else ""}.mp4`', '', '```text', prompt, '```', '']
    out += ['Negative prompt (put in the prompt as "Avoid: …" if there is no negative field):', '```text',
            'no distorted faces, no melting, no extra limbs or fingers, no extra heads, no random floating particles, no neon, no glow, no cartoon or illustration look, no watermark, no flicker, no camera shake, no crossfade',
            '```', '',
            '## If you split it into three clips (version A)', '',
            '| Clip | Length | First frame | Last frame | Prompt |', '|---|---|---|---|---|',
            '| 1 | 5 s | `S01_start_*` | `O_strip_*` | paragraph 1 (with the header) |',
            '| 2 | 8 s | `O_strip_*` | `T2_*_first` | paragraph 2 (with the header) |',
            '| 3 | 4 s | `T2_*_first` | `S01_end_*` | paragraph 3 (with the header) |', '',
            'Each clip then ends on the next one\'s first frame, so the three join without a seam.', '',
            '## Optional: reference images', '',
            'If Dreamina\'s **Omni reference** mode lets you add several images, `frames/refs/` has the five looks the paragraphs mention '
            '(streetwear hoodie, minimal knit, avant-garde green coat, tailored linen, warm portrait). They stop Seedance inventing its own people. '
            'Use them *in addition to* the first frame; I have not seen how Dreamina treats the two together, so test one clip.',
            '', '## Joining the scenes', '',
            'The next 15 s scene starts from this scene\'s last frame (`S01_end_*`), so the film joins up the same way. '
            'Every scene is then retimed to the voice, its type and sound are added in the film, and the dot grid is kept identical throughout.']
    (PACK / 'SCENE_01.md').write_text('\n'.join(out) + '\n')
    z = HERE / 'out/seedance-scene01.zip'
    names = [f'S01_start_{f}.png' for f in ('16x9', '9x16')] + [f'S01_end_{f}.png' for f in ('16x9', '9x16')] + \
            [f'O_strip_{f}.png' for f in ('16x9', '9x16')] + [f'T2_{f}_first.png' for f in ('16x9', '9x16')]
    with zipfile.ZipFile(z, 'w', zipfile.ZIP_DEFLATED) as zf:
        zf.write(PACK / 'SCENE_01.md', 'decru-v3-scene01/SCENE_01.md')
        for n in names: zf.write(FR / n, 'decru-v3-scene01/frames/' + n)
        for p in sorted(refs.glob('*.png')): zf.write(p, 'decru-v3-scene01/frames/refs/' + p.name)
    lens = [len(HEADER + ' ' + ' '.join(beats(f, t))) for f in ('16x9', '9x16') for t in (False, True)]
    print('prompt lengths', lens, '->', z, f'{z.stat().st_size / 1e6:.1f} MB')


if __name__ == '__main__':
    main()

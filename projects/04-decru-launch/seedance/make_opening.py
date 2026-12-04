#!/usr/bin/env python3
"""The "go big" opening: the first 18 s (scenes 01-03) as four chained Seedance shots, each ending on the next one's first frame.
Run from the film's folder: python3 seedance/make_opening.py   (needs seedance/frames from make_pack.py)

O1 hero -> fabric chain -> looks on paper | O2 -> multiplies into an endless feed, freezes | T2 -> (existing) feed falls away | O3 -> glide between portraits
Writes seedance/frames/O*_*.png, seedance/OPENING.md and out/seedance-opening.zip.
"""
import json, shutil, sys, zipfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_pack import HERE, FR, PACK, film_frames
NEG = ('no distorted faces, no melting, no extra limbs or fingers, no extra heads, no text, no letters, no logos, no watermark, '
       'no flicker, no camera shake, no dissolve or crossfade, no cartoon or illustration look')   # these shots reveal people on purpose, so no "no new people"

OUT = HERE / 'out'
FMT = (('16x9', '16:9'), ('9x16', '9:16'))

SHOTS = [
    dict(id='O1', film=(0.0, 4.5), length=5, what='Individuality: the black jacket becomes a fabric curtain; a chain of looks, each cut hidden inside moving cloth',
         first=lambda f: f'L1_{f}_first.png', last=lambda f: f'O_strip_{f}.png',
         prompt={'16x9': 'A fast, fluid chain of fabric match cuts. The oversized black jacket whips across the whole frame like a curtain and pulls away to reveal a young man with dark curly hair in a pink printed shirt. A sweep of cloth hides the next cut and pulls away to reveal a woman in a huge green mohair coat on a black studio set. One more sweep of cloth reveals a person in a cream linen corset top and wide trousers. The camera pulls back as the three looks settle side by side as tall panels on a warm off-white page. Every cut is hidden inside moving fabric, never a dissolve. Energetic, precise, editorial fashion film.',
                 '9x16': 'A fast, fluid chain of fabric match cuts. The oversized black jacket whips across the whole frame like a curtain and pulls away to reveal a young man with dark curly hair in a pink printed shirt. A sweep of cloth hides the next cut and pulls away to reveal a woman in a navy sheer dress, then a woman in a black-and-white zebra-print dress, then a person in a cream linen corset top and wide trousers. The camera pulls back as the four looks settle as a two-by-two grid of tall panels on a warm off-white page. Every cut is hidden inside moving fabric, never a dissolve. Energetic, precise, editorial fashion film.'}),
    dict(id='O2', film=(4.5, 12.45), length=8, what='The problem: the looks multiply into an endless, accelerating grid, then freeze under a pale veil',
         first=lambda f: f'O_strip_{f}.png', last=lambda f: f'T2_{f}_first.png',
         prompt={k: 'Starting from the looks on the page, the camera pulls back fast while each photograph splits into smaller and smaller identical copies, row after row, until the whole frame is an endless grid of pale, near-identical product cards scrolling downward faster and faster. The scroll reaches a blur, then everything freezes dead still as a pale off-white veil settles over the grid. Relentless, hypnotic, a little claustrophobic, then silence. No text.' for k in ('16x9', '9x16')}),
    dict(id='O3', film=(13.8, 17.75), length=5, what='The philosophy: one continuous glide from a warm-lit portrait to a sunlit one (Optional: this one runs past the 15 s mark)',
         first=lambda f: f'T2_{f}_last.png', last=lambda f: f'T3_{f}_first.png',
         prompt={k: 'One continuous, unhurried camera glide across a warm off-white page, from a woman in warm side light holding a sculptural bag to a smiling woman in a green top beside a woven basket of flowers. Soft light and fabric move gently in both portraits as the camera passes; the page between them is calm and empty. No cuts. Intimate, confident, editorial.' for k in ('16x9', '9x16')}),
]
T2_NOTE = ('T2 (already in the pack, `T2_*_first.png` → `T2_*_last.png`): the frozen grid falls away like sheets of paper to reveal the warm-lit portrait. '
           'It sits between O2 and O3.')


def main():
    for fmt, _ in FMT:   # the page-strip frame that ends O1 and starts O2: the three/four looks at rest, type hidden
        shutil.copy(film_frames(fmt, [4.5])[0], FR / f'O_strip_{fmt}.png')
    shots = []
    for s in SHOTS:
        files = {}
        for fmt, ratio in FMT:
            a, b = s['first'](fmt), s['last'](fmt)
            files[ratio] = {'first': a, 'last': b, 'return': f"{s['id']}_{fmt}.mp4"}
            for n in (a, b): assert (FR / n).exists(), n
        shots.append({'id': s['id'], 'what': s['what'], 'film_window_s': list(s['film']), 'length_s': s['length'], 'files': files,
                      'prompt': {r: s['prompt'][f] + ' Keep every person and garment exactly as in the frames; no text.' for f, r in FMT}, 'negative': NEG})
    json.dump({'shots': shots}, open(PACK / 'opening.json', 'w'), indent=1, ensure_ascii=False)
    md = ['# DECRU V3: the big opening (first 18 s)', '',
          'Four chained shots instead of small transitions: each one ends on the next one\'s first frame, so they cut together without a seam.',
          'Order in the film: **O1 → O2 → T2 → O3**. The first 15 s are O1, O2 and T2; O3 carries on to 18 s.', '',
          '**In Dreamina:** mode **First and last frames**, model **Seedance 2.0** (Mini if that is all you have), **1080p if offered**, '
          'audio off. Set the **aspect ratio explicitly** (16:9 or 9:16) to match the frames, and the length below. '
          'Each shot needs a 16:9 and a 9:16 clip. No type is in any frame; all type is added in the film.', '',
          '| Shot | Film seconds | Length | Frames | Return files |', '|---|---|---|---|---|']
    for s in shots:
        md.append(f"| {s['id']} | {s['film_window_s'][0]:g}–{s['film_window_s'][1]:g} | {s['length_s']} s | first + last | " +
                  ', '.join(v['return'] for v in s['files'].values()) + ' |')
    md += ['', T2_NOTE, '']
    for s in shots:
        md += [f"## {s['id']} · {s['what']}", '', f"- **Film:** {s['film_window_s'][0]:g}–{s['film_window_s'][1]:g} s · **Length:** {s['length_s']} s (I retime it to fit)"]
        for r, f in s['files'].items():
            md.append(f"- **{r}:** first `frames/{f['first']}`, last `frames/{f['last']}` → return `{f['return']}`")
        for r in s['files']:
            md += ['', f'Prompt ({r}):', '```text', s['prompt'][r], '```']
        md += ['Negative prompt (paste into the prompt as "Avoid: …" if there is no negative field):', '```text', s['negative'], '```', '']
    (PACK / 'OPENING.md').write_text('\n'.join(md))
    names = sorted({f[k] for s in shots for f in s['files'].values() for k in ('first', 'last')} | {f'T2_{x}_{e}.png' for x, _ in FMT for e in ('first', 'last')})
    z = OUT / 'seedance-opening.zip'
    with zipfile.ZipFile(z, 'w', zipfile.ZIP_DEFLATED) as zf:
        zf.write(PACK / 'OPENING.md', 'decru-v3-opening/OPENING.md')
        zf.write(PACK / 'SHOTLIST.md', 'decru-v3-opening/SHOTLIST.md')
        for n in names: zf.write(FR / n, 'decru-v3-opening/frames/' + n)
    print(f'{len(shots)} shots, {len(names)} frames -> {z} ({z.stat().st_size / 1e6:.1f} MB)')


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Build the Seedance shot pack for the V3 film. Run from the film's folder: python3 seedance/make_pack.py

Writes seedance/frames/*.png (first/last frames, no type), seedance/shotlist.json (read by the film when the clips
come back), seedance/SHOTLIST.md (the sheet to work from in Dreamina) and out/seedance-pack.zip.
"""
import json, os, shutil, subprocess, zipfile
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent.parent
PACK = HERE / 'seedance'
FR = PACK / 'frames'
ENV = {**os.environ, 'NODE_PATH': subprocess.run(['npm', 'root'], cwd=HERE.parent.parent, capture_output=True, text=True).stdout.strip()}

LOCK = ('Maintain the exact appearance from the first frame: same person, same face, same body, same clothes, same colors '
        'and lighting. Subtle, natural, slow motion. Camera locked off unless stated.')
NEG = ('no face change, no identity change, no deformation, no warping, no morphing body, no extra limbs or fingers, '
       'no new people, no text, no letters, no logos, no watermark, no flicker, no camera shake, no zoom jump')
SIZE = {'16:9': (1920, 1080), '9:16': (1080, 1920), '3:4': (1080, 1440)}

# Living photos: Seedance image-to-video from the first frame only. focus = where the crop centres on the photo (x, y in 0..1).
LIVING = [
    dict(id='L1', pri='A', src='assets/lookbook/image1.jpg', name='image1 (black-and-white editorial, DeCru-web)', ratios=['16:9', '9:16'],
         focus=(.50, .12), focus916=(.47, .20), used='01 opening (0.00–0.75 s) and 10, the return of the opening image (58.9–60.6 s)',
         prompt='A soft breeze moves the oversized black jacket; its wide lapels lift and settle. She slowly lowers her hand from her '
                'face and settles her chin. The camera pushes in very slowly. Black-and-white editorial fashion photograph, white '
                'studio background, high contrast.'),
    dict(id='L2', pri='A', src='assets/lookbook/tintah.jpg', name='Tintah', ratios=['3:4'], focus=(.5, .35),
         used='03 "More personal." (13.8–15.1 s)',
         prompt='Warm late-afternoon light shifts softly across her face. She turns her head a few degrees toward the light and '
                'her eyes follow. The sheen on the leather bag shifts gently. Warm, cinematic editorial portrait.'),
    dict(id='L3', pri='A', src='assets/lookbook/treeandpoetry.jpg', name='Tree and Poetry', ratios=['3:4'], focus=(.5, .40),
         used='03 "More expressive." (15.4–16.5 s)',
         prompt='Her raised leg settles slowly against the wall as the green printed skirt swings and ripples. Her shoulders relax. '
                'Warm editorial fashion photograph, sunlit wall.'),
    dict(id='L4', pri='A', src='assets/lookbook/lea.jpg', name='Lea', ratios=['3:4'], focus=(.5, .30),
         used='03 "More you." (16.8–17.75 s)',
         prompt='She turns her head slightly and smiles. The flowers in her woven basket sway, and soft sunlight drifts across the '
                'scene. Warm, sunny editorial fashion photograph.'),
    dict(id='L5', pri='A', src='assets/site/home_leblanc.webp', name='Leblanc (decru.co)', ratios=['9:16'], focus=(.5, .5),
         used='10 the same look repeated ×3 then ×6 (56.0–59.0 s); 01 grid',
         prompt='She slowly shifts her weight from one foot to the other, hands resting in her trouser pockets; the wide cream '
                'trousers move with her. Minimal studio fashion photograph, soft grey background.'),
    dict(id='L6', pri='B', src='assets/site/home_fivefeet11.webp', name='Fivefeet11 (decru.co)', ratios=['9:16'], focus=(.5, .5),
         used='10 left panel (59.2–62.0 s); 01 grid',
         prompt='He takes a relaxed half step toward the camera; the burgundy shirt and the wide cream trousers move naturally. '
                'Minimal studio fashion photograph.'),
    dict(id='L7', pri='B', src='assets/site/home_issa.webp', name='Issa (decru.co)', ratios=['9:16'], focus=(.5, .5),
         used='10 right panel (59.5–62.0 s)',
         prompt='The sheer layers of the navy dress drift as she slowly turns her shoulders toward the camera. Minimal studio '
                'fashion photograph, white background.'),
    dict(id='L8', pri='B', src='assets/site/home_zankov.webp', name='Zankov (decru.co)', ratios=['9:16'], focus=(.5, .5),
         used='01 grid; 10 fourth panel (9:16 only)',
         prompt='The oversized green coat sways as she shifts her stance, and the sequined skirt catches the light. Dark studio, '
                'editorial fashion photograph.'),
]
# Transitions: Seedance first + last frame. The film's frames at ta and tb (both formats); the clip replaces the picture between.
TRANS = [
    dict(id='T2', pri='A', what='02 frozen feed → 03 "More personal." portrait',
         prompt='The pale grid of product cards falls away downward like loose sheets of paper, one after another, clearing to an '
                'off-white page where a warm-lit portrait photograph settles into place. One smooth, elegant, continuous movement. '
                'End exactly on the last frame.'),
    dict(id='T3', pri='A', what='03 "More you." portrait → clean page before the DECRU wordmark',
         prompt='The portrait photograph slowly recedes and sinks into the off-white page until only clean paper with a faint dot '
                'texture remains. Calm, elegant, one continuous movement. End exactly on the last frame.'),
    dict(id='T6', pri='A', what='10 two portraits → 11 clean page for the signature',
         prompt='The two portrait photographs slide gently out of frame to either side as soft light settles on a clean off-white '
                'page with a faint dot texture. Calm, elegant, one continuous movement. End exactly on the last frame.'),
    dict(id='T1', pri='B', what='01 black-and-white hero → three looks side by side',
         prompt='The black fabric of the oversized jacket sweeps across the whole frame like a curtain and pulls away, revealing '
                'three people standing side by side in three tall panels. One fluid, continuous camera move. End exactly on the '
                'last frame.'),
    dict(id='T4', pri='B', what='08 row of five brand photos → 09 drifting collage',
         prompt='The five photographs lift gently off their row and float apart, drifting into a loose, layered collage of fashion '
                'photographs at different sizes. Smooth, weightless movement. End exactly on the last frame.'),
    dict(id='T5', pri='B', what='09 personal edit → 10 three identical portraits',
         prompt='The photographs of the collage slide and grow, rearranging into three tall portraits standing side by side that '
                'fill the frame. One smooth, continuous movement. End exactly on the last frame.'),
]


def crop_to(im, ratio, focus):
    rw, rh = map(int, ratio.split(':'))
    W, H = im.size
    if W / H > rw / rh: w, h = round(H * rw / rh), H
    else: w, h = W, round(W * rh / rw)
    x = min(max(round(focus[0] * W - w / 2), 0), W - w); y = min(max(round(focus[1] * H - h / 2), 0), H - h)
    return im.crop((x, y, x + w, y + h)), (w, h)


def film_frames(fmt, times):
    subprocess.run(['node', 'render.mjs', '--fmt', fmt, '--clean', '--frames', ','.join(f'{t:.3f}' for t in times)],
                   cwd=HERE, check=True, env=ENV, capture_output=True)
    return [HERE / 'out/cs' / f'f{i:03d}.png' for i in range(len(times))]


def main():
    shutil.rmtree(FR, ignore_errors=True); FR.mkdir(parents=True)
    info = json.loads(subprocess.run(['node', 'render.mjs', '--fmt', '16x9', '--info'], cwd=HERE, capture_output=True, text=True,
                                     env=ENV, check=True).stdout.strip().splitlines()[-1])
    shots = []
    for L in LIVING:
        im = Image.open(HERE / L['src']).convert('RGB')
        files = {}
        for r in L['ratios']:
            c, native = crop_to(im, r, L['focus916'] if r == '9:16' and 'focus916' in L else L['focus'])
            tag = '' if len(L['ratios']) == 1 else '_' + r.replace(':', 'x')
            fn = f"{L['id']}{tag}_first.png"
            c.resize(SIZE[r], Image.LANCZOS).save(FR / fn)
            files[r] = {'first': fn, 'return': f"{L['id']}{tag}.mp4", 'source_px': list(native)}
        shots.append({'id': L['id'], 'kind': 'living', 'priority': L['pri'], 'photo': L['name'], 'used': L['used'], 'length_s': 5,
                      'ratios': L['ratios'], 'files': files, 'prompt': L['prompt'] + ' ' + LOCK, 'negative': NEG})
    for fmt, ratio in (('16x9', '16:9'), ('9x16', '9:16')):
        times = [t for T in TRANS for t in info['trans'][T['id']]]
        paths = film_frames(fmt, times)
        for k, T in enumerate(TRANS):
            for j, end in enumerate(('first', 'last')):
                shutil.copy(paths[2 * k + j], FR / f"{T['id']}_{fmt}_{end}.png")
    for T in TRANS:
        ta, tb = info['trans'][T['id']]
        shots.append({'id': T['id'], 'kind': 'transition', 'priority': T['pri'], 'what': T['what'], 'length_s': 4,
                      'film_window_s': [round(ta, 3), round(tb, 3)], 'ratios': ['16:9', '9:16'],
                      'files': {r: {'first': f"{T['id']}_{f}_first.png", 'last': f"{T['id']}_{f}_last.png", 'return': f"{T['id']}_{f}.mp4"}
                                for r, f in (('16:9', '16x9'), ('9:16', '9x16'))},
                      'prompt': T['prompt'] + ' Keep every person and garment exactly as in the frames; no text.', 'negative': NEG})
    order = {'A': 0, 'B': 1}
    shots.sort(key=lambda s: (order[s['priority']], s['kind'] != 'living', s['id']))
    json.dump({'film': '04 DECRU launch film V3', 'model': 'Seedance 2.0 (Dreamina)', 'settings': {'resolution': '1080p', 'audio': 'off'},
               'shots': shots}, open(PACK / 'shotlist.json', 'w'), indent=1, ensure_ascii=False)
    write_md(shots)
    z = HERE / 'out/seedance-pack.zip'
    with zipfile.ZipFile(z, 'w', zipfile.ZIP_DEFLATED) as zf:
        for p in [PACK / 'SHOTLIST.md', PACK / 'shotlist.json', *sorted(FR.glob('*.png'))]:
            zf.write(p, 'decru-v3-seedance/' + str(p.relative_to(PACK)))
    n_gen = sum(len(s['ratios']) for s in shots)
    print(f'{len(shots)} shots ({n_gen} clips to generate), {len(list(FR.glob("*.png")))} frames -> {z} ({z.stat().st_size / 1e6:.1f} MB)')


def write_md(shots):
    out = ["# DECRU V3: Seedance shot list", "",
           "Generate in **Dreamina → Seedance 2.0**. For every clip: **1080p**, **audio off**, the length below, the ratio below.",
           "Do the **A** shots first; **B** shots only if there's time.", "",
           "- **Living photos (L):** image-to-video. Upload the *first* frame only.",
           "- **Transitions (T):** first + last frame. Upload *both* frames (Dreamina's guide calls this \"Single-frame\" mode; it may show as first/last frame). Each needs a **16:9 and a 9:16** version.",
           "- Paste the prompt as written; put the negative prompt in the negative field (or append \"Avoid: …\" if there is none).",
           "- No text is in any frame on purpose: all type and the DECRU wordmark are added back in the film, crisp.",
           "- Send the clips back with the **return filename** shown. If a clip warps a face, hands or clothes, regenerate it (or skip it; the film falls back to the still).",
           "", "| ID | Pri | Kind | Ratio(s) | Length | Return file(s) |", "|---|---|---|---|---|---|"]
    for s in shots:
        out.append(f"| {s['id']} | {s['priority']} | {'living photo' if s['kind'] == 'living' else 'transition'} | {' + '.join(s['ratios'])} | "
                   f"{s['length_s']} s | {', '.join(v['return'] for v in s['files'].values())} |")
    for s in shots:
        out += ["", f"## {s['id']} · {'Living photo: ' + s['photo'] if s['kind'] == 'living' else 'Transition: ' + s['what']} ({s['priority']})", ""]
        if s['kind'] == 'living':
            out.append(f"- **In the film:** {s['used']}")
        else:
            ta, tb = s['film_window_s']
            out.append(f"- **In the film:** replaces {ta:.2f}–{tb:.2f} s ({tb - ta:.2f} s; the 4 s clip is speed-ramped to fit)")
        out.append(f"- **Length:** {s['length_s']} s · **Resolution:** 1080p · **Audio:** off")
        for r, f in s['files'].items():
            frames = f"first `frames/{f['first']}`" + (f", last `frames/{f['last']}`" if 'last' in f else '')
            note = f" (source photo {f['source_px'][0]}×{f['source_px'][1]} px, upscaled)" if 'source_px' in f and f['source_px'][1] < SIZE[r][1] else ''
            out.append(f"- **{r}:** {frames}{note} → return `{f['return']}`")
        out += ["", "Prompt:", "```text", s['prompt'], "```", "Negative prompt:", "```text", s['negative'], "```"]
    (PACK / 'SHOTLIST.md').write_text('\n'.join(out) + '\n')


if __name__ == '__main__':
    main()

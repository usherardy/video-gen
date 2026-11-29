#!/usr/bin/env python3
"""Prepare every picture asset for the V3 film. Run from this folder.

- assets/rec/{mall,feed}.mp4 (the app screen recordings) -> assets/rec/frames/<name>/0001.jpg ...
  Cropped only to remove the phone status bar and a floating overlay button; nothing in the app is redrawn.
- DeCru-web Lookbook photos (path in argv[1], default ../../../decru-web) -> assets/lookbook/*.jpg, resized.
Brand images (assets/brands) and site photos (assets/site) are downloaded as-is from decru.co (see README).
"""
import subprocess, sys, shutil
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
REC = HERE / 'assets/rec'

# name: (crop w:h:x:y, start s, end s). Times bracket the useful motion in each recording.
RECORDINGS = {
    'mall': ('384:696:0:56', 2.6, 7.4),    # Your Mall: still until 2.9 s, scrolls to 6.5 s, settles
    'feed': ('576:1164:0:84', 0.0, 4.35),  # Home feed: six swipes between 0.6 s and 3.8 s
}


def frames():
    for name, (crop, t0, t1) in RECORDINGS.items():
        out = REC / 'frames' / name
        shutil.rmtree(out, ignore_errors=True)
        out.mkdir(parents=True)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t0), '-to', str(t1), '-i', str(REC / f'{name}.mp4'),
                        '-vf', f'crop={crop}', '-q:v', '2', str(out / '%04d.jpg')], check=True)
        print(name, len(list(out.glob('*.jpg'))), 'frames')


# Your Mall storefront tiles (brand + city exactly as the app shows them): (frame number, top y) in the cropped frames
TILES = {'riran': (1, 70), 'monzlapur': (49, 209), 'kahani': (97, 242), 'esme': (145, 218),
         'zatchels': (187, 275), 'simihaze': (245, 302)}


def tiles():
    for name, (i, y) in TILES.items():
        Image.open(REC / 'frames/mall' / f'{i:04d}.jpg').crop((14, y, 370, y + 272)).save(REC / f'tile_{name}.jpg', quality=95)
    print('tiles', len(TILES))


def lookbook(src):
    src = Path(src)
    out = HERE / 'assets/lookbook'
    out.mkdir(parents=True, exist_ok=True)
    for f in sorted((src / 'src/assets/images').iterdir()):
        if f.suffix.lower() not in ('.png', '.jpg', '.jpeg', '.webp'):
            continue
        im = Image.open(f).convert('RGB')
        im.thumbnail((1400, 1800), Image.LANCZOS)
        im.save(out / f'{f.stem}.jpg', quality=90, optimize=True, progressive=True)
    hero = Image.open(src / 'public/images/image1.jpg').convert('RGB')
    hero.thumbnail((3200, 3200), Image.LANCZOS)
    hero.save(out / 'image1.jpg', quality=90, optimize=True, progressive=True)
    print('lookbook', len(list(out.glob('*.jpg'))), 'images')


if __name__ == '__main__':
    frames()
    tiles()
    lookbook(sys.argv[1] if len(sys.argv) > 1 else HERE / '../../../decru-web')

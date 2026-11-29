#!/usr/bin/env python3
"""Frame sequences of DECRU's two app screen recordings (shared with film 04). Run from this folder.
Cropped only to remove the phone status bar and a floating overlay button; nothing in the app is redrawn.
Output (git-ignored): assets/rec/frames/<name>/0001.jpg ..."""
import shutil, subprocess
from pathlib import Path
HERE = Path(__file__).resolve().parent
SRC = HERE.parent / '04-decru-launch/assets/rec'
OUT = HERE / 'assets/rec/frames'
RECORDINGS = {'mall': ('384:696:0:56', 2.6, 7.4), 'feed': ('576:1164:0:84', 0.0, 4.35)}   # crop, start s, end s (same as film 04)
for name, (crop, t0, t1) in RECORDINGS.items():
    out = OUT / name; shutil.rmtree(out, ignore_errors=True); out.mkdir(parents=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t0), '-to', str(t1), '-i', str(SRC / f'{name}.mp4'),
                    '-vf', f'crop={crop}', '-q:v', '2', str(out / '%04d.jpg')], check=True)
    print(name, len(list(out.glob('*.jpg'))), 'frames')

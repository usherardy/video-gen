#!/usr/bin/env python3
"""Prepare the app-recording frame sequences. Run from this folder: python3 prep_assets.py

assets/rec/{feed,mall}.mp4 (DECRU's own screen recordings) -> assets/rec/frames/<name>/0001.jpg ...
Cropped only: the phone status bar, and on the feed the app's header row (it still carries the OLD serif "DeCru"
logo, which DECRU has retired). Nothing in the app is redrawn.
"""
import subprocess, shutil
from pathlib import Path

REC = Path(__file__).resolve().parent / 'assets/rec'
RECORDINGS = {                      # name: (crop w:h:x:y in source pixels, start s, end s)
    'mall': ('384:696:0:56', 2.6, 7.4),
    'feed': ('576:1048:0:200', 0.0, 4.35),   # starts below the header row (old logo + cart)
}
for name, (crop, t0, t1) in RECORDINGS.items():
    out = REC / 'frames' / name
    shutil.rmtree(out, ignore_errors=True); out.mkdir(parents=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t0), '-to', str(t1), '-i', str(REC / f'{name}.mp4'),
                    '-vf', f'crop={crop}', '-q:v', '2', str(out / '%04d.jpg')], check=True)
    print(name, len(list(out.glob('*.jpg'))), 'frames')

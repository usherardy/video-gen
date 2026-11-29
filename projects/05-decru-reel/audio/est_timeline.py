#!/usr/bin/env python3
"""ESTIMATED line and word times from script.txt (about 3.6 spoken words a second), written to timeline.json.
Used until the ElevenLabs take exists; then audio/vo_timeline.py (Scribe word timings) overwrites timeline.json
with the same shape, and the picture re-times itself."""
import json, re
from pathlib import Path
HERE = Path(__file__).resolve().parent.parent
lines = [l.strip() for l in (HERE / 'script.txt').read_text().splitlines() if l.strip()]
WPS, GAP_COMMA, GAP_LINE = 3.6, .10, .14
toks = [[(w, len(re.sub(r'\W', '', w)) + 1.5, w.endswith(',')) for w in l.split()] for l in lines]
nw = sum(len(t) for t in toks); gaps = sum(sum(c for *_, c in t) for t in toks) * GAP_COMMA + len(lines) * GAP_LINE
k = (nw / WPS - gaps) / sum(wt for t in toks for _, wt, _ in t)
t = 0.0; out = []
for i, (l, tk) in enumerate(zip(lines, toks), 1):
    words, t0 = [], t
    for w, wt, comma in tk:
        d = wt * k; words.append({'w': re.sub(r"[^\w']", '', w).lower(), 't0': round(t, 3), 't1': round(t + d, 3)}); t += d + (GAP_COMMA if comma else 0)
    out.append({'id': f'l{i}', 'text': l, 't0': round(t0, 3), 't1': round(t, 3), 'words': words}); t += GAP_LINE
dur = round(out[-1]['t1'] + .5, 2)
(HERE / 'timeline.json').write_text(json.dumps({'duration': dur, 'fps': 60, 'estimated': True, 'lines': out}, indent=1))
print('timeline.json (ESTIMATED):', dur, 's,', nw, 'words'); [print(f"  {o['id']} {o['t0']:5.1f}-{o['t1']:5.1f}  {o['text'][:60]}") for o in out]

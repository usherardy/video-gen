#!/usr/bin/env python3
"""Place the voice take on the 120 BPM beat grid and write timeline.json + vo/config.json.

Run from this folder: python3 build_timeline.py
- Sentences are cut from the one ElevenLabs take (vo/take.mp3) using Scribe word times (vo/words.json).
- Each sentence starts on a beat: the first eighth-note position that leaves >= MIN_GAP after the previous sentence ends.
  That tightens the natural pauses so the film lands near 60 s without cutting a single word.
- timeline.json carries every word in FILM time, so picture and sound read the same clock.
"""
import json, math, re

BPM = 120
SPB = 60 / BPM
MIN_GAP = 0.10      # shortest pause between sentences (s)
LEAD = 0.25         # first sentence starts on the first eighth-note
SPEED = 1.03        # vo/take_fast.mp3 = the take at atempo 1.03 (pitch kept), word times scale with it
TAIL = 1.3          # hold after the last word
PAD = 0.04          # vo_mix.py pads each slice by 40 ms

words = json.load(open('vo/words.json'))['words']
words = [dict(w, start=w['start'] / SPEED, end=w['end'] / SPEED) for w in words if w['type'] == 'word']

# phrases = the script's sentences, grouped where the voice runs on; counts of words per phrase (150 words in all)
COUNTS = [10, 16, 11, 2, 6, 17, 4, 13, 13, 10, 8, 11, 7, 10, 7, 1, 4]
assert sum(COUNTS) == len(words) == 150, (sum(COUNTS), len(words))
sentences, k = [], 0
for c in COUNTS:
    sentences.append(words[k:k + c]); k += c

phrases, lines, out_words = [], [], []
prev_end = 0.0
for si, s in enumerate(sentences):
    s0 = s[0]['start'] - 0.06
    nxt = sentences[si + 1][0]['start'] if si + 1 < len(sentences) else None
    s1 = s[-1]['end'] + 0.08
    if nxt is not None: s1 = min(s1, nxt - 0.02)
    start = LEAD if si == 0 else prev_end + MIN_GAP
    beat = math.ceil(start / (SPB / 2) - 1e-9) / 2     # eighth-note grid
    t_place = beat * SPB
    dur = (s1 - s0) + 2 * PAD
    prev_end = t_place + dur
    text = ' '.join(w['text'] for w in s)
    phrases.append([round(s0, 3), round(s1, 3), beat, text])
    ws = []
    for w in s:
        ft = t_place + (w['start'] - s0) + PAD
        fe = t_place + (w['end'] - s0) + PAD
        ws.append({'t': round(ft, 3), 'e': round(fe, 3), 'w': w['text']})
    out_words.append(ws)
    lines.append({'i': si, 'beat': beat, 't0': round(ws[0]['t'], 3), 't1': round(ws[-1]['e'], 3), 'text': text})

duration = math.ceil((lines[-1]['t1'] + TAIL) / SPB) * SPB
tl = {'bpm': BPM, 'spb': SPB, 'fps': 60, 'duration': duration, 'lines': lines, 'words': out_words}
json.dump(tl, open('timeline.json', 'w'), indent=1)

cfg = {'take': 'vo/take_fast.mp3', 'music': 'audio/score_raw.wav', 'beats': 'beats.json', 'out': 'mix',
       'voice': 'Melissa (56AXTUrP5111zTiNzpK0), eleven_v4, punchy take; name spoken from "Dee-cru"', 'phrases': phrases}
json.dump(cfg, open('vo/config.json', 'w'), indent=1)

print(f'duration {duration:.2f} s = {duration / SPB:.0f} beats; voice ends {lines[-1]["t1"]:.2f} s')
for l in lines: print(f'  L{l["i"]:02d} beat {l["beat"]:5.1f}  {l["t0"]:5.2f}-{l["t1"]:5.2f}  {l["text"][:70]}')

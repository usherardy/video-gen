#!/usr/bin/env python3
"""Score + the picture's own sound effects -> out/mix.wav (picked up by render.mjs) and audio/mix.mp3 (live preview).
Run from this film's folder, after `node render.mjs --cues` and `python3 audio/synth.py`:
    python3 audio/mix.py
Effects are synthesized here (numpy, seeded) and placed at the exact times in audio/cues.json, so sound and picture are
locked. Mastered with ffmpeg two-pass loudnorm to -14 LUFS, true peak -1.5 dB."""
import json, re, subprocess, wave
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SR = 44100
rng = np.random.default_rng(11)
D = json.loads((ROOT / 'timeline.json').read_text())['duration']
cues = json.loads((HERE / 'cues.json').read_text())
(ROOT / 'out').mkdir(exist_ok=True)


def read_wav(p):
    with wave.open(str(p)) as w:
        return np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(float) / 32768


def env(n, a, tau):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-t / tau)


def tick():                                           # a clean UI tick: two short sine partials
    n = int(.05 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 2300 * t) * .7 + np.sin(2 * np.pi * 3700 * t) * .3) * env(n, .0008, .008)


def shutter():                                        # a soft two-stage camera shutter
    out = np.zeros(int(.2 * SR))
    for off, g in ((0, 1.0), (.055, .7)):
        n = int(.045 * SR); x = np.diff(rng.standard_normal(n), prepend=0) * env(n, .0005, .009)
        x += np.sin(2 * np.pi * 1150 * np.arange(n) / SR) * env(n, .0005, .006) * .6
        i = int(off * SR); out[i:i + n] += g * x
    return out * .6


def swish():                                          # a paper swipe: noise through a rising, then closing, low-pass
    n = int(.55 * SR); t = np.arange(n) / SR; x = rng.standard_normal(n); y = np.zeros(n); s = 0.0
    a = np.clip(.04 + .5 * np.sin(np.pi * np.minimum(1, t / .55)) ** 1.5, .02, .6)
    for i in range(n):
        s += a[i] * (x[i] - s); y[i] = s
    return y * np.sin(np.pi * np.minimum(1, t / .55)) ** 2 * 1.6


def thud():
    n = int(.45 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * np.cumsum(42 + 40 * np.exp(-t / .05)) / SR) * env(n, .002, .12)


FX = {'tick': tick, 'shutter': shutter, 'swish': swish, 'thud': thud}
n_total = int(D * SR)
sfx = np.zeros(n_total + SR)
placed = 0
for c in cues:
    if c['kind'] not in FX:
        continue                                      # 'impact' and 'resolve' belong to the score
    x = FX[c['kind']]() * c.get('gain', 1.0); i = int(round(c['t'] * SR)); n = min(len(x), len(sfx) - i)
    sfx[i:i + n] += x[:n]; placed += 1
score = read_wav(HERE / 'score.wav')[:n_total]
mix = score[:n_total] * .9 + sfx[:n_total] * .42
mix = np.pad(mix, (0, n_total - len(mix)))
mix *= np.minimum(1, (D - np.arange(n_total) / SR) / .25)                  # no click at the very end
pre = ROOT / 'out' / 'premix.wav'
with wave.open(str(pre), 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(mix / max(1e-9, np.abs(mix).max()) * .85, -1, 1) * 32767).astype('<i2').tobytes())

# two-pass loudnorm: measure, then apply with the measured values
tgt = 'I=-14:TP=-1.5:LRA=7'
r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(pre), '-af', f'loudnorm={tgt}:print_format=json', '-f', 'null', '-'], capture_output=True, text=True)
m = json.loads(re.search(r'\{[^{}]*"input_i"[^{}]*\}', r.stderr, re.S).group(0))
af = (f"loudnorm={tgt}:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
      f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
out = ROOT / 'out' / 'mix.wav'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(pre), '-af', af, '-ar', '48000', '-ac', '2', str(out)], check=True)
def measure(f):
    c = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(f), '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', c)[-1]), float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', c)[-1])
I, TP = measure(out)
if abs(I + 14) > .4:                                   # linear loudnorm can land short of the target; close the gap with a plain gain
    g = min(-14 - I, -1.5 - TP - .1); tmp = ROOT / 'out' / 'mix_g.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(out), '-af', f'volume={g:.2f}dB', str(tmp)], check=True); tmp.replace(out)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(out), '-c:a', 'libmp3lame', '-b:a', '192k', str(HERE / 'mix.mp3')], check=True)
I, TP = measure(out)
print(f'out/mix.wav + audio/mix.mp3 | {placed} effects placed | integrated {I:.1f} LUFS, true peak {TP:.1f} dBFS')

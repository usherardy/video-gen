#!/usr/bin/env python3
"""Synthesized score for the DECRU reel. numpy only, seeded, no samples. Run from this film's folder:
    node render.mjs --cues         (writes audio/cues.json: the picture's own sound moments)
    python3 audio/synth.py         (writes audio/score.wav and beats.json)

120 bpm in D major. A felt-piano motif over a soft ticking pulse; a riser into one designed impact exactly on the DECRU
reveal; a steady brushed-kick groove with piano arpeggios; percussion falls away; a rolled D major chord resolves on the
signature and rings out. Every hit is placed on the grid in timeline.json and then measured back from the audio."""
import json, wave
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SR = 44100
rng = np.random.default_rng(5)                       # seeded: the same score every run
TL = json.loads((ROOT / 'timeline.json').read_text())
D, BEAT = TL['duration'], TL['beat']
cues = json.loads((HERE / 'cues.json').read_text())
T_IMP = next(c['t'] for c in cues if c['kind'] == 'impact')
T_RES = next(c['t'] for c in cues if c['kind'] == 'resolve')
T_CALM = T_RES - 4.0                                  # percussion falls away four seconds before the signature
buf = np.zeros(int((D + 4) * SR))


def level(t):                                         # the arc: quiet hook, a loud reveal, a steady groove, a calm tail, a full resolve
    if t < T_IMP: return .5 + .12 * t / T_IMP
    if t < T_CALM: return .9 + .1 * min(1, (t - T_IMP) / 14)
    if t < T_RES: return .6
    return .95


def add(t, x, g=1.0):
    g *= level(t)
    i = int(round(t * SR))
    if i < 0:
        x, i = x[-i:], 0
    n = min(len(x), len(buf) - i)
    if n > 0:
        buf[i:i + n] += g * x[:n]


def midi(n):
    return 440.0 * 2 ** ((n - 69) / 12)


def piano(f, dur, vel=.6):
    """Felt piano: two slightly detuned strings, inharmonic partials that decay faster the higher they are, a soft hammer thud."""
    n = int(dur * SR); t = np.arange(n) / SR; out = np.zeros(n)
    for k in range(1, 9):
        fk = k * f * np.sqrt(1 + .0004 * k * k)
        if fk > 9000:
            break
        tau = (1.9 / (1 + .55 * k)) * (1 + .45 * (130 / f)) * (dur / 3.0) ** .35
        for cents, a in ((-.7, .5), (.7, .5)):
            out += a * (1 / k ** 1.25) * np.sin(2 * np.pi * fk * 2 ** (cents / 1200) * t + rng.uniform(0, 6.28)) * np.exp(-t / tau)
    out *= np.minimum(1, t / .004) * np.minimum(1, (dur - t) / .08)
    h = int(.012 * SR); hn = rng.standard_normal(h) * np.exp(-np.arange(h) / (.0025 * SR)); hn = np.convolve(hn, [.5, .5], 'same')
    out[:h] += .06 * hn * (f < 400) + .03 * hn
    return vel * out / 1.6


def kick(vel=.6):
    t = np.arange(int(.38 * SR)) / SR; f = 46 + 78 * np.exp(-t / .035)
    return vel * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .13) * np.minimum(1, t / .002)


def tick(vel=.3):                                    # soft hand-percussion tick: filtered noise, 30 ms
    n = int(.03 * SR); x = rng.standard_normal(n); x = np.diff(x, prepend=0)
    return vel * x * np.exp(-np.arange(n) / (.007 * SR)) * .5


def shaker(vel=.3):
    n = int(.07 * SR); x = np.diff(rng.standard_normal(n), 2, prepend=[0, 0])
    e = np.minimum(1, np.arange(n) / (.006 * SR)) * np.exp(-np.arange(n) / (.022 * SR))
    return vel * x * e * .35


def riser(dur):
    n = int(dur * SR); t = np.arange(n) / SR; r = (t / dur) ** 2.2
    chirp = np.sin(2 * np.pi * np.cumsum(180 + 2600 * (t / dur) ** 2) / SR) * .25
    noise = np.diff(rng.standard_normal(n), 2, prepend=[0, 0]) * .3
    return (chirp + noise) * r


def reverb(x, secs=1.4, mix=.2):
    m = int(secs * SR); ir = rng.standard_normal(m) * np.exp(-np.arange(m) / (.32 * SR)); ir[0] = 0
    ir = np.convolve(ir, [.6, .3, .1], 'same'); n = len(x) + m; N = 1 << (n - 1).bit_length()
    wet = np.fft.irfft(np.fft.rfft(x, N) * np.fft.rfft(ir, N), N)[:len(x)]
    return (1 - mix) * x + mix * wet * (np.abs(x).max() / (np.abs(wet).max() + 1e-9)) * .8


CH = [([62, 66, 69, 74], 38), ([59, 62, 66, 71], 35), ([55, 59, 62, 67], 31), ([57, 61, 64, 69], 33)]   # D, Bm, G, A


def chord_at(t):                                     # bars count back from the impact, so the impact is a downbeat
    return CH[int(np.floor((t - T_IMP) / (4 * BEAT))) % 4]


# ---- intro: a sparse motif, then a soft ticking pulse ----
t = 0.0
while t < T_IMP - 1e-6:
    notes, bass = chord_at(t)
    beat = int(round((t - T_IMP) / BEAT)) % 4
    add(t, piano(midi(notes[[0, 2, 1, 3][beat]] - 12 * (beat % 2 == 0)), 1.6, .38 + .04 * (beat == 0)))
    if beat == 0 and t > 1.9:
        add(t, piano(midi(bass), 3.0, .42))
    if t >= 4.0 and beat % 2 == 1:
        add(t, tick(.22))
    t += BEAT
add(T_IMP - 2.0, riser(2.0), .32)                    # the rise into the reveal

# ---- the impact on DECRU: a low felt chord, a deep thud, a soft rising-then-falling air ----
for n_, v in ((38, 1.3), (45, .8), (50, .65), (57, .5)):
    add(T_IMP, piano(midi(n_), 3.6, v))
add(T_IMP, kick(1.5))
add(T_IMP, np.diff(rng.standard_normal(int(.5 * SR)), 2, prepend=[0, 0]) * np.exp(-np.arange(int(.5 * SR)) / (.12 * SR)) * .3)

# ---- groove: brushed kick on 1 and 3, shaker eighths, piano arpeggio eighths, bass ----
t = T_IMP + BEAT
ramp = lambda tt: 1.0
while t < T_CALM - 1e-6:
    notes, bass = chord_at(t)
    k = int(round((t - T_IMP) / BEAT)) % 4
    if k in (0, 2):
        add(t, kick(.5 * ramp(t)))
    for e in (0, 1):                                  # two eighths per beat
        te = t + e * BEAT / 2
        if te >= T_CALM:
            break
        add(te, shaker((.3 if e else .2) * ramp(te)))
        step = int(round((te - T_IMP) / (BEAT / 2))) % 8
        add(te, piano(midi(notes[[0, 1, 2, 3, 2, 1, 2, 3][step]]), 1.1, (.5 if step == 0 else .36) * ramp(te)))
    if k == 0:
        add(t, piano(midi(bass), 2.4, .5))
    if k == 2:
        add(t + BEAT / 2, piano(midi(bass + 12), 1.0, .34))
    t += BEAT

# ---- calm: percussion gone, warm rolled chords ----
t = T_CALM
while t < T_RES - 1e-6:
    notes, bass = chord_at(t)
    k = int(round((t - T_IMP) / BEAT)) % 4
    if k == 0:
        add(t, piano(midi(bass), 3.0, .5))
    add(t, piano(midi(notes[k]), 1.8, .36))
    t += BEAT

# ---- resolve on the signature: a rolled D major chord that rings out ----
for i, n_ in enumerate((50, 57, 62, 66, 69, 74)):
    add(T_RES + i * .05, piano(midi(n_), 3.9, .6 - .02 * i))
add(T_RES, piano(midi(38), 3.9, .8))
add(T_RES, kick(.6))

x = reverb(buf)
x *= np.minimum(1, (len(x) / SR - np.arange(len(x)) / SR) / 1.2)       # fade the very end
x /= np.abs(x).max() / .9
with wave.open(str(HERE / 'score.wav'), 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype('<i2').tobytes())

# ---- measure the grid back from the audio (low-band onsets vs the kick grid) ----
N = 1 << (len(x) - 1).bit_length(); X = np.fft.rfft(x, N); X[int(150 / (SR / N)):] = 0
low = np.abs(np.fft.irfft(X, N)[:len(x)]); k_ = int(.004 * SR); env = np.convolve(low, np.ones(k_) / k_, 'same')
grid = [round(T_IMP + i * 2 * BEAT, 3) for i in range(int((T_CALM - T_IMP) / (2 * BEAT)))]      # kicks on beats 1 and 3
off = []
for g in grid:
    a, b = int((g - .03) * SR), int((g + .08) * SR); seg = env[a:b]
    off.append((np.argmax(seg >= .3 * seg.max()) / SR - .03) * 1000)      # onset: first time the low band reaches 30% of its peak
(ROOT / 'beats.json').write_text(json.dumps({'bpm': TL['bpm'], 'beat': BEAT, 'downbeat': T_IMP, 'beats': [round(i * BEAT, 3) for i in range(int(D / BEAT) + 1)],
    'kick_grid': grid, 'kick_peak_offset_ms': {'mean': round(float(np.mean(off)), 1), 'max_abs': round(float(np.max(np.abs(off))), 1)},
    'impact': T_IMP, 'resolve': T_RES}, indent=1))
print(f'audio/score.wav {len(x) / SR:.1f}s | impact {T_IMP}s, calm {T_CALM}s, resolve {T_RES}s | {len(grid)} kicks measured, '
      f'mean offset {np.mean(off):+.1f} ms, max {np.max(np.abs(off)):.1f} ms')

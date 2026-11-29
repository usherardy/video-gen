#!/usr/bin/env python3
"""Upbeat synthesized score for the DECRU reel. numpy only, seeded, no samples. Run from this film's folder:
    node render.mjs --cues         (writes audio/cues.json: the picture's own sound moments)
    python3 audio/synth.py         (writes audio/score.wav and beats.json)

120 bpm in D major, I-V-vi-IV (D, A, Bm, G). Piano-house energy built from piano-like tones and percussion only:
a bright piano riff from frame 0, off-beat piano chord stabs, an octave-bouncing bass pluck, four-on-the-floor kick, claps
on 2 and 4, 16th hats with off-beat open hats. A snare roll and riser build through the sponsored feed into a drop exactly
on the DECRU reveal (a 2-beat bar before it makes the reveal a downbeat). A lighter bar under the visual search, a crash
into the mall, the riff and bass without the kick under the callback, a second roll, and a final stab that rings out on the signature."""
import json, wave
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SR = 44100
rng = np.random.default_rng(7)                       # seeded: the same score every run
TL = json.loads((ROOT / 'timeline.json').read_text())
D, B = TL['duration'], TL['beat']                    # B = one beat (0.5 s)
cues = json.loads((HERE / 'cues.json').read_text())
T_IMP = next(c['t'] for c in cues if c['kind'] == 'impact')      # the DECRU reveal (the drop)
T_RES = next(c['t'] for c in cues if c['kind'] == 'resolve')     # the signature
T_SEARCH, T_MALL, T_CALL = 21.0, 29.0, 33.0                       # bar lines at the search, mall and callback scenes
buf = np.zeros(int((D + 4) * SR))

# bars: 4/4 from 0, one 2-beat bar right before the reveal, then 4/4 from the reveal
BARS = [0.0, 2.0, 4.0, 6.0, 8.0] + [T_IMP + 2.0 * k for k in range(int((D + 2 - T_IMP) / 2) + 1)]
PROG = [([62, 66, 69], 38), ([61, 64, 69], 33), ([62, 66, 71], 35), ([62, 67, 71], 31)]   # D, A, Bm, G (stab voicing, bass root)
RIFF = [[74, 0, 78, 76, 74, 0, 81, 0], [73, 0, 76, 73, 69, 0, 76, 0], [74, 0, 78, 76, 74, 0, 83, 81], [79, 0, 78, 0, 76, 0, 74, 0]]


def bar_of(t):
    i = max(k for k, b in enumerate(BARS) if b <= t + 1e-6)
    return i, BARS[i]


def chord_idx(t):
    i, _ = bar_of(t)
    if i <= 3:
        return i % 4                                  # intro: D A Bm G
    if i == 4:
        return 1                                      # the 2-beat bar: A, the dominant, pulling into the drop
    return (i - 5) % 4                                # from the reveal: D A Bm G again


def level(t):                                         # the arc
    if t < 4.0: return .78                            # hook: riff, claps, hats
    if t < T_IMP: return .86                          # problem: + kick and bass, building
    if T_SEARCH <= t < T_SEARCH + 4 * B: return .88   # one lighter bar under the search
    if T_CALL <= t < T_RES: return .8                 # callback: the riff alone with claps
    return 1.0


def add(t, x, g=1.0):
    g *= level(t); i = int(round(t * SR))
    if i < 0:
        x, i = x[-i:], 0
    n = min(len(x), len(buf) - i)
    if n > 0:
        buf[i:i + n] += g * x[:n]


def midi(n):
    return 440.0 * 2 ** ((n - 69) / 12)


def piano(f, dur, vel=.6, bright=1.0):
    """Felt-to-bright piano: two detuned strings, inharmonic partials that decay faster the higher they are, a hammer."""
    n = int(dur * SR); t = np.arange(n) / SR; out = np.zeros(n)
    for k in range(1, 10):
        fk = k * f * np.sqrt(1 + .0004 * k * k)
        if fk > 10000:
            break
        tau = (1.7 / (1 + .5 * k / bright)) * (1 + .4 * (130 / f))
        for cents in (-.8, .8):
            out += .5 * (1 / k ** (1.35 - .25 * bright)) * np.sin(2 * np.pi * fk * 2 ** (cents / 1200) * t + rng.uniform(0, 6.28)) * np.exp(-t / tau)
    out *= np.minimum(1, t / .003) * np.clip((dur - t) / .06, 0, 1)
    h = int(.01 * SR); out[:h] += .05 * rng.standard_normal(h) * np.exp(-np.arange(h) / (.002 * SR))
    return vel * out / 1.7


def kick(vel=.8):
    t = np.arange(int(.32 * SR)) / SR; f = 48 + 120 * np.exp(-t / .028)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .15) * np.minimum(1, t / .0015)
    c = int(.002 * SR); x[:c] += rng.standard_normal(c) * .25
    return vel * x


def noise_hp(n, order=2):
    return np.diff(rng.standard_normal(n + order), order) / (2 ** order) * 2


def clap(vel=.5):
    n = int(.22 * SR); out = np.zeros(n)
    for off in (0, .009, .018):                       # three hands, a few ms apart
        m = int(.007 * SR); i = int(off * SR); out[i:i + m] += noise_hp(m, 1) * np.exp(-np.arange(m) / (.002 * SR))
    tail = noise_hp(n, 1) * np.exp(-np.arange(n) / (.06 * SR)) * .55; tail[:int(.018 * SR)] = 0
    out += tail
    return vel * np.convolve(out, [.25, .5, .25], 'same')


def hat(vel=.25, open_=False):
    n = int((.16 if open_ else .035) * SR)
    return vel * noise_hp(n, 2) * np.exp(-np.arange(n) / ((.055 if open_ else .009) * SR)) * .5


def snare(vel=.5):
    n = int(.18 * SR); t = np.arange(n) / SR
    return vel * (noise_hp(n, 1) * np.exp(-t / .06) * .6 + np.sin(2 * np.pi * 185 * t) * np.exp(-t / .035) * .5)


def crash(vel=.4):
    n = int(1.6 * SR); return vel * noise_hp(n, 2) * np.exp(-np.arange(n) / (.5 * SR)) * .5


def bass(f, dur=.22, vel=.6):                         # a round plucked bass: a sub and a few harmonics, short
    n = int(dur * SR); t = np.arange(n) / SR; x = np.sin(2 * np.pi * f * t) * 1.0
    for k in (2, 3, 4):
        x += np.sin(2 * np.pi * k * f * t) * (.35 / k) * np.exp(-t / .06)
    return vel * x * np.minimum(1, t / .004) * np.exp(-t / .14) * np.clip((dur - t) / .02, 0, 1)


def riser(dur):
    n = int(dur * SR); t = np.arange(n) / SR; r = (t / dur) ** 2
    return (np.sin(2 * np.pi * np.cumsum(220 + 2400 * (t / dur) ** 2) / SR) * .18 + noise_hp(n, 2) * .35) * r


def roll(t0, t1, v0=.15, v1=.6):                      # snare roll: 8ths, then 16ths, then 32nds, getting louder
    t = t0
    while t < t1 - 1e-6:
        p = (t - t0) / (t1 - t0); add(t, snare(v0 + (v1 - v0) * p))
        t += B / 2 if p < .4 else B / 4 if p < .8 else B / 8


for t in np.arange(0, T_RES, B / 4):                  # every 16th note up to the signature
    t = float(round(t, 4)); ci = chord_idx(t); stab, root = PROG[ci]
    s16 = int(round(t / (B / 4))) % 4                 # position inside the beat: 0 on the beat, 2 the "and"
    bi, b0 = bar_of(t); beat = int(round((t - b0) / B))          # beat inside the bar
    on_beat, on_and = s16 == 0, s16 == 2
    full = T_IMP <= t < T_CALL and not (T_SEARCH <= t < T_SEARCH + 4 * B)
    build = 4.0 <= t < T_IMP
    callback = T_CALL <= t < T_RES

    # riff (eighth notes) in the hook, after the drop, into the mall, and alone under the callback
    riff_on = t < 4.0 or (T_IMP <= t < T_IMP + 8) or (T_MALL <= t < T_MALL + 4) or callback
    if riff_on and s16 % 2 == 0:
        e = int(round((t - b0) / (B / 2))) % 8; n_ = RIFF[ci][e]
        if n_: add(t, piano(midi(n_), .55, .42, bright=1.2))
    # off-beat piano chord stabs
    if on_and and t >= 2.0 and not (8.5 <= t < T_IMP):
        for n_ in stab:
            add(t, piano(midi(n_), .26, .2 if build or callback else .26, bright=1.05))
    # kick: half time in the hook, four on the floor from 4 s, out for the last beat before the drop, out under the callback
    if on_beat:
        if t < 4.0 and beat in (0, 2): add(t, kick(.55))
        elif build and t < 8.5: add(t, kick(.7))
        elif full: add(t, kick(.85))
        elif T_SEARCH <= t < T_SEARCH + 4 * B and beat in (0, 2): add(t, kick(.75))
    # claps on 2 and 4
    if on_beat and beat in (1, 3) and not (8.0 <= t < T_IMP):
        add(t, clap(.36 if t < T_IMP else .45))
    # hats: 16ths with accents, open hat on the "and"
    if t >= 1.0 and not (8.5 <= t < T_IMP):
        if on_and and (full or callback): add(t, hat(.22, open_=True))
        else: add(t, hat([.2, .08, .13, .08][s16] * (1.0 if (full or build) else .8)))
    # bass: root on the beat, octave on the "and" (from the build on)
    if (build and t < 8.5) or full or T_SEARCH <= t < T_SEARCH + 4 * B or callback:
        bv = .7 if callback else 1.0                  # the callback keeps the bass, softer, with the kick out
        if on_beat: add(t, bass(midi(root), .22, .62 * bv))
        elif on_and: add(t, bass(midi(root + 12), .18, .42 * bv))

# the build into the reveal, then the drop
roll(T_IMP - 2.0, T_IMP, .1, .55)
add(T_IMP - 2.0, riser(2.0), .5)
add(T_IMP, kick(1.0)); add(T_IMP, crash(.5))
for n_, v in ((38, .9), (50, .6), (57, .5), (62, .45), (66, .4)):
    add(T_IMP, piano(midi(n_), 2.4, v, bright=1.2))
# a fill into the search bar, a crash into the mall, a roll into the signature
roll(T_SEARCH - B, T_SEARCH, .2, .45); add(T_MALL, crash(.35))
roll(T_RES - 1.0, T_RES, .15, .5); add(T_RES - 1.0, riser(1.0), .35)
# the signature: one big stab that rings out
add(T_RES, kick(.95)); add(T_RES, crash(.45))
for i, n_ in enumerate((38, 50, 57, 62, 66, 69, 74)):
    add(T_RES + i * .012, piano(midi(n_), 3.3, .62 - .03 * i, bright=1.3))


def reverb(x, secs=1.1, mix=.12):
    m = int(secs * SR); ir = rng.standard_normal(m) * np.exp(-np.arange(m) / (.22 * SR)); ir[:int(.012 * SR)] = 0
    n = len(x) + m; N = 1 << (n - 1).bit_length()
    wet = np.fft.irfft(np.fft.rfft(x, N) * np.fft.rfft(ir, N), N)[:len(x)]
    return (1 - mix) * x + mix * wet * (np.abs(x).max() / (np.abs(wet).max() + 1e-9)) * .8


x = reverb(buf)
x = np.tanh(x / (np.abs(x).max() * .8)) * .9           # gentle glue: a light soft saturator, then a fixed ceiling
x *= np.minimum(1, (len(x) / SR - np.arange(len(x)) / SR) / 1.0)
with wave.open(str(HERE / 'score.wav'), 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype('<i2').tobytes())

# measure the grid back from the audio: low-band onsets vs the four-on-the-floor kick grid
N = 1 << (len(x) - 1).bit_length(); X = np.fft.rfft(x, N); X[int(150 / (SR / N)):] = 0
low = np.abs(np.fft.irfft(X, N)[:len(x)]); k_ = int(.004 * SR); env = np.convolve(low, np.ones(k_) / k_, 'same')
grid = [round(T_IMP + i * B, 3) for i in range(int((T_CALL - T_IMP) / B)) if not (T_SEARCH <= T_IMP + i * B < T_SEARCH + 4 * B)]
off = []
for g in grid:
    a, b = int((g - .03) * SR), int((g + .08) * SR); seg = env[a:b]
    off.append((np.argmax(seg >= .3 * seg.max()) / SR - .03) * 1000)
(ROOT / 'beats.json').write_text(json.dumps({'bpm': TL['bpm'], 'beat': B, 'bars': [round(b, 3) for b in BARS if b < D],
    'beats': [round(i * B, 3) for i in range(int(D / B) + 1)], 'kick_grid': grid,
    'kick_onset_offset_ms': {'mean': round(float(np.mean(off)), 1), 'max_abs': round(float(np.max(np.abs(off))), 1)},
    'drop': T_IMP, 'resolve': T_RES}, indent=1))
print(f'audio/score.wav {len(x) / SR:.1f}s | drop {T_IMP}s, resolve {T_RES}s | {len(grid)} kicks measured, '
      f'mean onset offset {np.mean(off):+.1f} ms, max {np.max(np.abs(off)):.1f} ms')

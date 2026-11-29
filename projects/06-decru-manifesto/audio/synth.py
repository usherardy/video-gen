#!/usr/bin/env python3
"""Upbeat synthesized score for the DECRU manifesto (16:9). numpy only, seeded, no samples. Run from this film's folder:
    node render.mjs --cues         (writes audio/cues.json: the picture's own sound moments)
    python3 audio/synth.py         (writes audio/score.wav and beats.json)

128 bpm in A major, F#m-D-A-E (vi-IV-I-V), one chord per bar; 11 bars, every scene starts on a bar line.
A different groove from the reel (05): swung 16th hats, piano chords on a syncopated 3-3-2 rhythm, a walking-octave bass.
Bars 1-3: a rising piano arpeggio with claps and hats but no kick, a snare roll and riser in bar 3.
Bar 4: the drop on the DECRU wordmark. Bars 4-9: full groove, a piano lead riff in bars 5-6 and 9.
Bar 10: the break under "Ranked by your taste. Never by ad spend." (kick and bass out, held chords), a roll into bar 11.
Bar 11: one big A major stab with a crash on the signature, ringing out."""
import json, wave
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SR = 44100
rng = np.random.default_rng(13)                      # seeded: the same score every run
TL = json.loads((ROOT / 'timeline.json').read_text())
D, B, BAR = TL['duration'], TL['beat'], TL['bar']
cues = json.loads((HERE / 'cues.json').read_text())
T_DROP = next(c['t'] for c in cues if c['kind'] == 'impact')     # bar 4: the DECRU wordmark
T_RES = next(c['t'] for c in cues if c['kind'] == 'resolve')     # bar 11: the signature
T_BREAK = T_RES - BAR                                            # bar 10
S16 = B / 4
SWING = .16 * S16                                    # every second 16th lands a little late: the swing
buf = np.zeros(int((D + 4) * SR))
PROG = [([66, 69, 73], 42), ([62, 66, 69], 38), ([64, 69, 73], 45), ([64, 68, 71], 40)]   # F#m, D, A, E (chord, bass root)
LEAD = [[78, 0, 81, 0, 0, 78, 76, 0], [74, 0, 76, 78, 0, 0, 76, 0], [76, 0, 81, 0, 0, 83, 81, 0], [80, 0, 78, 0, 76, 0, 0, 0]]


def bar_idx(t):
    return int(np.floor(t / BAR + 1e-6))


def chord(t):
    return PROG[bar_idx(t) % 4]


def add(t, x, g=1.0):
    i = int(round(t * SR))
    if i < 0:
        x, i = x[-i:], 0
    n = min(len(x), len(buf) - i)
    if n > 0:
        buf[i:i + n] += g * x[:n]


def midi(n):
    return 440.0 * 2 ** ((n - 69) / 12)


def piano(f, dur, vel=.6, bright=1.0):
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


def noise_hp(n, order=2):
    return np.diff(rng.standard_normal(n + order), order) / (2 ** order) * 2


def kick(vel=.8):
    t = np.arange(int(.3 * SR)) / SR; f = 50 + 130 * np.exp(-t / .025)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .14) * np.minimum(1, t / .0015)
    c = int(.002 * SR); x[:c] += rng.standard_normal(c) * .25
    return vel * x


def clap(vel=.5):
    n = int(.2 * SR); out = np.zeros(n)
    for off in (0, .008, .017):
        m = int(.007 * SR); i = int(off * SR); out[i:i + m] += noise_hp(m, 1) * np.exp(-np.arange(m) / (.002 * SR))
    tail = noise_hp(n, 1) * np.exp(-np.arange(n) / (.055 * SR)) * .55; tail[:int(.017 * SR)] = 0
    return vel * np.convolve(out + tail, [.25, .5, .25], 'same')


def hat(vel=.2, open_=False):
    n = int((.15 if open_ else .03) * SR)
    return vel * noise_hp(n, 2) * np.exp(-np.arange(n) / ((.05 if open_ else .008) * SR)) * .5


def snare(vel=.5):
    n = int(.17 * SR); t = np.arange(n) / SR
    return vel * (noise_hp(n, 1) * np.exp(-t / .055) * .6 + np.sin(2 * np.pi * 195 * t) * np.exp(-t / .03) * .5)


def crash(vel=.4):
    n = int(1.6 * SR); return vel * noise_hp(n, 2) * np.exp(-np.arange(n) / (.5 * SR)) * .5


def bass(f, dur=.2, vel=.6):
    n = int(dur * SR); t = np.arange(n) / SR; x = np.sin(2 * np.pi * f * t)
    for k in (2, 3):
        x += np.sin(2 * np.pi * k * f * t) * (.3 / k) * np.exp(-t / .05)
    return vel * x * np.minimum(1, t / .004) * np.exp(-t / .13) * np.clip((dur - t) / .02, 0, 1)


def riser(dur):
    n = int(dur * SR); t = np.arange(n) / SR; r = (t / dur) ** 2
    return (np.sin(2 * np.pi * np.cumsum(240 + 2600 * (t / dur) ** 2) / SR) * .16 + noise_hp(n, 2) * .35) * r


def roll(t0, t1, v0=.12, v1=.55):
    t = t0
    while t < t1 - 1e-6:
        p = (t - t0) / (t1 - t0); add(t, snare(v0 + (v1 - v0) * p))
        t += B / 2 if p < .35 else B / 4 if p < .75 else B / 8


STAB16 = {0, 3, 6, 10, 12}                            # 3-3-2 then a push: syncopated piano chords inside each bar (16th positions)
for i in range(int(round(T_RES / S16))):              # every 16th note up to the signature
    t = i * S16; sw = SWING if i % 2 else 0.0; tt = t + sw
    k = i % 16; beat, s16 = k // 4, k % 4; bi = bar_idx(t + 1e-9)
    notes, root = chord(t + 1e-9)
    intro, full, brk = t < T_DROP, T_DROP <= t < T_BREAK, T_BREAK <= t < T_RES
    lvl = .8 if intro else .9 if brk else 1.0
    # intro arpeggio: 16ths up and down the chord over two octaves
    if intro and not (t >= T_DROP - B):
        arp = [notes[0] - 12, notes[1] - 12, notes[2] - 12, notes[0], notes[1], notes[2], notes[0] + 12, notes[2]]
        add(tt, piano(midi(arp[k % 8]), .35, .26 + .08 * (bi / 3), bright=1.1), lvl)
    # syncopated chord stabs (from bar 2 in the intro, all through the groove)
    if (full or (intro and bi >= 1 and t < T_DROP - B)) and k in STAB16:
        for n_ in notes:
            add(tt, piano(midi(n_), .24, .24 if full else .17, bright=1.05), lvl)
    # lead riff (8ths) in bars 5-6 and 9
    if full and bi in (4, 5, 8) and s16 % 2 == 0:
        n_ = LEAD[bi % 4][(k // 2) % 8]
        if n_: add(tt, piano(midi(n_), .5, .4, bright=1.2), lvl)
    # held chords under the break
    if brk and k == 0:
        for n_ in notes + [notes[0] + 12]:
            add(t, piano(midi(n_), BAR * .95, .3, bright=1.0), lvl)
    # drums
    if full and s16 == 0: add(t, kick(.85), lvl)
    if s16 == 0 and beat in (1, 3) and not (T_DROP - BAR <= t < T_DROP and beat == 3) and t >= BAR: add(t, clap(.42 if full else .34), lvl)
    if t >= .5 * BAR and not (T_DROP - B <= t < T_DROP):
        if full and s16 == 2: add(tt, hat(.2, open_=True), lvl)
        else: add(tt, hat([.18, .07, .12, .07][s16] * (1 if full else .8)), lvl)
    # walking-octave bass: root on the beat, octave on the swung "e", fifth on the "a"
    if full:
        if s16 == 0: add(t, bass(midi(root), .2, .62))
        elif s16 == 1: add(tt, bass(midi(root + 12), .12, .3))
        elif s16 == 3 and beat in (1, 3): add(tt, bass(midi(root + 7), .12, .34))

# the build into the drop (bar 3), the drop (bar 4), the roll into the signature (end of bar 10), the signature
roll(T_DROP - BAR / 2, T_DROP, .1, .55); add(T_DROP - BAR, riser(BAR), .5)
add(T_DROP, kick(1.0)); add(T_DROP, crash(.5))
for n_, v in ((45, .85), (57, .6), (64, .5), (69, .45), (73, .4)):
    add(T_DROP, piano(midi(n_), 2.2, v, bright=1.2))
roll(T_RES - BAR / 2, T_RES, .12, .5); add(T_RES - BAR / 2, riser(BAR / 2), .35)
add(T_RES, kick(.95)); add(T_RES, crash(.45))
for i, n_ in enumerate((33, 45, 52, 57, 61, 64, 69, 73)):
    add(T_RES + i * .012, piano(midi(n_), 3.0, .6 - .025 * i, bright=1.25))


def reverb(x, secs=1.0, mix=.12):
    m = int(secs * SR); ir = rng.standard_normal(m) * np.exp(-np.arange(m) / (.2 * SR)); ir[:int(.012 * SR)] = 0
    n = len(x) + m; N = 1 << (n - 1).bit_length()
    wet = np.fft.irfft(np.fft.rfft(x, N) * np.fft.rfft(ir, N), N)[:len(x)]
    return (1 - mix) * x + mix * wet * (np.abs(x).max() / (np.abs(wet).max() + 1e-9)) * .8


x = reverb(buf)
x = np.tanh(x / (np.abs(x).max() * .8)) * .9
x *= np.minimum(1, (len(x) / SR - np.arange(len(x)) / SR) / 1.0)
with wave.open(str(HERE / 'score.wav'), 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype('<i2').tobytes())

# measure the grid back from the audio: low-band onsets vs the kick grid (bars 4-9)
N = 1 << (len(x) - 1).bit_length(); X = np.fft.rfft(x, N); X[int(150 / (SR / N)):] = 0
low = np.abs(np.fft.irfft(X, N)[:len(x)]); k_ = int(.004 * SR); env = np.convolve(low, np.ones(k_) / k_, 'same')
grid = [round(T_DROP + i * B, 4) for i in range(int(round((T_BREAK - T_DROP) / B)))]
off = []
for g in grid:
    a, b = int((g - .03) * SR), int((g + .08) * SR); seg = env[a:b]
    off.append((np.argmax(seg >= .3 * seg.max()) / SR - .03) * 1000)
(ROOT / 'beats.json').write_text(json.dumps({'bpm': TL['bpm'], 'beat': B, 'bars': TL['bars'], 'swing_16th_ms': round(SWING * 1000, 1),
    'kick_grid': grid, 'kick_onset_offset_ms': {'mean': round(float(np.mean(off)), 1), 'max_abs': round(float(np.max(np.abs(off))), 1)},
    'drop': T_DROP, 'break': T_BREAK, 'resolve': T_RES}, indent=1))
print(f'audio/score.wav {len(x) / SR:.1f}s | drop {T_DROP:.3f}s, break {T_BREAK:.3f}s, resolve {T_RES:.3f}s | {len(grid)} kicks measured, '
      f'mean onset offset {np.mean(off):+.1f} ms, max {np.max(np.abs(off)):.1f} ms')

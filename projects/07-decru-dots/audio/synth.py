#!/usr/bin/env python3
"""Score + sound design for the DECRU dot film, mastered. numpy only, seeded, no samples. Run from this film's folder:
    python3 audio/synth.py         (reads spec.json; writes audio/score.wav, out/mix.wav, audio/mix.mp3, beats.json)

Every scene starts on the 120 bpm grid (all durations are multiples of 0.5 s), so cuts land on the beat.
Music (G major, G-D-Em-C, piano-like tones and percussion only): a sparse piano motif under the hook; a light groove from the
photo orbs on; busier 16th hats and a riser under the price ticker; near-silence on "Or…"; the groove returns, brighter,
under the search and the payoff; a G major chord and a chime on the DECRU wordmark.
Sound design follows the skill's style guide, placed at the exact times the engine and the plugin scenes move:
typing ticks, accelerating orb pops, a whoosh on the whip-pan, dot patter and a suction on the grid implosion, ticks per
bracket word, a slot roll on every ticker tick, a pop, shutter, keypoint ticks, chip pops and a suction in the search,
a whoosh as the ring flies in, a chime on the logo."""
import json, re, subprocess, wave
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SR = 44100
rng = np.random.default_rng(21)
spec = json.loads((ROOT / 'spec.json').read_text())
scenes = spec['scenes']
starts, t = {}, 0.0
for s in scenes:
    starts.setdefault(s['type'], t); s['_t0'] = t; t += s['dur']
D = t
BPM, B = 120, .5
buf = np.zeros(int((D + 3) * SR)); fx = np.zeros_like(buf)


def add(dst, t, x, g=1.0):
    i = int(round(t * SR))
    if i < 0: x, i = x[-i:], 0
    n = min(len(x), len(dst) - i)
    if n > 0: dst[i:i + n] += g * x[:n]


def midi(n): return 440.0 * 2 ** ((n - 69) / 12)
def nhp(n, o=2): return np.diff(rng.standard_normal(n + o), o) / (2 ** o) * 2
def env(n, a, tau): tt = np.arange(n) / SR; return np.minimum(1, tt / a) * np.exp(-tt / tau)


def piano(f, dur, vel=.5, bright=1.0):
    n = int(dur * SR); tt = np.arange(n) / SR; out = np.zeros(n)
    for k in range(1, 10):
        fk = k * f * np.sqrt(1 + .0004 * k * k)
        if fk > 10000: break
        tau = (1.7 / (1 + .5 * k / bright)) * (1 + .4 * (130 / f))
        for c in (-.8, .8):
            out += .5 * (1 / k ** (1.35 - .25 * bright)) * np.sin(2 * np.pi * fk * 2 ** (c / 1200) * tt + rng.uniform(0, 6.28)) * np.exp(-tt / tau)
    out *= np.minimum(1, tt / .003) * np.clip((dur - tt) / .06, 0, 1)
    return vel * out / 1.7


def kick(v=.7):
    tt = np.arange(int(.3 * SR)) / SR; f = 50 + 120 * np.exp(-tt / .026)
    return v * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / .14) * np.minimum(1, tt / .0015)
def clap(v=.4):
    n = int(.2 * SR); o = np.zeros(n)
    for off in (0, .008, .017):
        m = int(.007 * SR); i = int(off * SR); o[i:i + m] += nhp(m, 1) * np.exp(-np.arange(m) / (.002 * SR))
    tl = nhp(n, 1) * np.exp(-np.arange(n) / (.055 * SR)) * .5; tl[:int(.017 * SR)] = 0
    return v * np.convolve(o + tl, [.25, .5, .25], 'same')
def hat(v=.15, open_=False):
    n = int((.14 if open_ else .03) * SR); return v * nhp(n) * np.exp(-np.arange(n) / ((.05 if open_ else .008) * SR)) * .5
def bass(f, dur=.22, v=.5):
    n = int(dur * SR); tt = np.arange(n) / SR; x = np.sin(2 * np.pi * f * tt) + .12 * np.sin(4 * np.pi * f * tt) * np.exp(-tt / .05)
    return v * x * np.minimum(1, tt / .004) * np.exp(-tt / .13) * np.clip((dur - tt) / .02, 0, 1)
def riser(dur):
    n = int(dur * SR); tt = np.arange(n) / SR; r = (tt / dur) ** 2
    return (np.sin(2 * np.pi * np.cumsum(260 + 2400 * (tt / dur) ** 2) / SR) * .14 + nhp(n) * .3) * r

# ---- sound-design voices
def tick(v=.4, f=2400):
    n = int(.045 * SR); tt = np.arange(n) / SR
    return v * (np.sin(2 * np.pi * f * tt) * .7 + np.sin(2 * np.pi * f * 1.6 * tt) * .3) * env(n, .0008, .007)
def popf(v=.5, f=520):                                  # a round dot pop: a quick downward sine blip
    n = int(.12 * SR); tt = np.arange(n) / SR; ff = f * (1 + .9 * np.exp(-tt / .012))
    return v * np.sin(2 * np.pi * np.cumsum(ff) / SR) * env(n, .001, .03)
def whoosh(v=.5, dur=.4):
    n = int(dur * SR); tt = np.arange(n) / SR; x = rng.standard_normal(n); y = np.zeros(n); s = 0.0
    a = .03 + .55 * np.sin(np.pi * tt / dur) ** 2
    for i in range(n): s += a[i] * (x[i] - s); y[i] = s
    return v * y * np.sin(np.pi * tt / dur) ** 1.5 * 1.4
def suction(v=.5, dur=.55):                             # the implosion: air pulled in, rising, then cut
    n = int(dur * SR); tt = np.arange(n) / SR; r = (tt / dur) ** 2.5
    x = nhp(n, 1) * r * .5 + np.sin(2 * np.pi * np.cumsum(140 + 900 * (tt / dur) ** 2) / SR) * r * .25
    x[-int(.01 * SR):] *= np.linspace(1, 0, int(.01 * SR)); return v * x
def shutter(v=.6):
    out = np.zeros(int(.2 * SR))
    for off, g in ((0, 1.0), (.055, .7)):
        n = int(.045 * SR); x = nhp(n, 1) * env(n, .0005, .009) + np.sin(2 * np.pi * 1150 * np.arange(n) / SR) * env(n, .0005, .006) * .6
        i = int(off * SR); out[i:i + n] += g * x
    return v * out * .6
def roll(v=.35):                                        # one slot-reel click
    n = int(.06 * SR); return v * nhp(n, 1) * env(n, .0005, .012) * .8
def chime(v=.5, f=1568):                                # a soft bell: inharmonic partials, long decay
    n = int(2.6 * SR); tt = np.arange(n) / SR; x = np.zeros(n)
    for m, a, tau in ((1, 1, 1.4), (2.76, .45, .7), (5.4, .2, .35), (.5, .35, 1.8)):
        x += a * np.sin(2 * np.pi * f * m * tt) * np.exp(-tt / tau)
    return v * x * np.minimum(1, tt / .002) * .4

# ---- music
PROG = [([67, 71, 74], 43), ([66, 69, 74], 38), ([64, 67, 71], 40), ([64, 67, 72], 36)]   # G, D, Em, C
T_TURN, T_PROD, T_LOGO = starts['heroToSentence'], starts['snapSearch'], starts['decruLogo']
T_TICK, T_ORBS = starts['numberTicker'], starts['photoOrbs']
MOTIF = [74, 0, 71, 0, 79, 0, 78, 0, 74, 0, 76, 0, 71, 0, 0, 0]
for i in range(int(round(T_LOGO / (B / 4)))):
    tt = i * B / 4; k = i % 16; beat, s16 = k // 4, k % 4
    bar = int(tt // (4 * B)); notes, root = PROG[bar % 4]
    hook, groove, esc = tt < T_ORBS, T_ORBS <= tt < T_TICK, T_TICK <= tt < T_TURN
    turn, prod = T_TURN <= tt < T_PROD, tt >= T_PROD
    if turn:
        if tt == T_TURN: add(buf, tt, piano(midi(43), 2.0, .35))           # one low note, then near-silence
        continue
    if hook and s16 % 2 == 0 and MOTIF[(i // 2) % 16]:
        add(buf, tt, piano(midi(MOTIF[(i // 2) % 16]), .7, .3, bright=1.1))
    if hook and s16 == 2: add(buf, tt, hat(.08))
    if groove or esc or prod:
        if s16 == 0: add(buf, tt, kick(.62 if not prod else .7))
        if s16 == 0 and beat in (1, 3) and (esc or prod): add(buf, tt, clap(.32))
        add(buf, tt, hat([.13, .05, .09, .05][s16] * (1.25 if esc else 1.0), open_=(s16 == 2 and prod)))
        if s16 == 2: [add(buf, tt, piano(midi(n_), .24, .18 if groove else .22, bright=1.05)) for n_ in notes]
        if s16 == 0: add(buf, tt, bass(midi(root), .22, .5))
        if s16 == 2 and beat in (1, 3): add(buf, tt, bass(midi(root + 12), .14, .28))
    if prod and s16 % 2 == 0 and MOTIF[(i // 2) % 16] and tt < T_PROD + 4 * B:   # the motif returns, an octave up, for one bar
        add(buf, tt, piano(midi(MOTIF[(i // 2) % 16] + 12), .5, .22, bright=1.15))
add(buf, T_TURN - 2.0, riser(2.0), .45)                # the ticker climbs into the turn
for i, n_ in enumerate((43, 55, 62, 67, 71, 74, 79)):  # the wordmark: a G major chord that rings out
    add(buf, T_LOGO + i * .012, piano(midi(n_), 2.6, .5 - .03 * i, bright=1.2))

# ---- sound design, at the scenes' own motion times
for s in scenes:
    t0, ty = s['_t0'], s['type']
    if ty == 'wordStack':
        n = len(s['words']); per = max(.2, (s['dur'] - s.get('delay', .02) - .1) / n)
        for i, w in enumerate(s['words']):
            st = s.get('delay', .02) + i * per
            for c in range(len(w)):
                tc = t0 + st + .04 + c / s.get('cps', 16)
                if tc >= 0: add(fx, tc, tick(.16, 2600 + 300 * (c % 2)))
    elif ty == 'heroWord':
        add(fx, t0 + s.get('panAt', 1.15) - .08, whoosh(.5, .38))
    elif ty == 'photoOrbs':
        tt_, iv = .14, .15
        for k in range(6): add(fx, t0 + tt_, popf(.42, 480 + 40 * k)); tt_ += iv; iv *= .86
    elif ty == 'dotGrid':
        r = np.random.default_rng(3)
        for k in range(26): add(fx, t0 + (k / 26) ** 1.3 * 1.0 + r.uniform(0, .03), popf(.07, 900 + r.uniform(-150, 250)))
        add(fx, t0 + s['dur'] - .6, suction(.5, .6))
    elif ty == 'bracketEcho':
        for i, _ in enumerate(s['text'].split()): add(fx, t0 + .3 + i * .22, tick(.3, 2200))
    elif ty == 'wavePanels':
        add(fx, t0, whoosh(.35, .34))
    elif ty == 'numberTicker':
        tt_, iv = s.get('tickStart', 1.15), s.get('tickEvery', .5)
        while tt_ < s['dur']:
            for k in range(3): add(fx, t0 + tt_ + k * .05, roll(.3))
            tt_ += max(s.get('minTick', .13), iv); iv *= s.get('accel', .78)
    elif ty == 'snapSearch':
        add(fx, t0, popf(.45, 520)); add(fx, t0 + .05, whoosh(.3, .45)); add(fx, t0 + .62, shutter(.75))
        for n_ in range(11): add(fx, t0 + .76 + n_ * .03, tick(.07, 3000))
        for i in range(3): add(fx, t0 + 1.05 + i * .09, popf(.25, 640 + 60 * i))
        add(fx, t0 + 1.45, whoosh(.35, .45)); add(fx, t0 + s['dur'] - .5, suction(.42, .5))
    elif ty == 'dotRing':
        add(fx, t0, whoosh(.4, .4))
        for k in range(7): add(fx, t0 + .45 + k * .13, tick(.1, 2000 + 120 * k))
    elif ty == 'decruLogo':
        add(fx, t0 + .02, chime(.55))

def reverb(x, secs=1.1, mix=.13):
    m = int(secs * SR); ir = rng.standard_normal(m) * np.exp(-np.arange(m) / (.22 * SR)); ir[:int(.012 * SR)] = 0
    n = len(x) + m; N = 1 << (n - 1).bit_length(); wet = np.fft.irfft(np.fft.rfft(x, N) * np.fft.rfft(ir, N), N)[:len(x)]
    return (1 - mix) * x + mix * wet * (np.abs(x).max() / (np.abs(wet).max() + 1e-9)) * .8

mix = reverb(buf) * .85 + reverb(fx, .7, .08) * .55
mix = np.tanh(mix / (np.abs(mix).max() * .8)) * .9
n_total = int(D * SR); mix = mix[:n_total] * np.minimum(1, (D - np.arange(n_total) / SR) / .6)
with wave.open(str(HERE / 'score.wav'), 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix, -1, 1) * 32767).astype('<i2').tobytes())

# ---- master: two-pass loudnorm to -14 LUFS, true peak -1.5 dB
(ROOT / 'out').mkdir(exist_ok=True)
tgt = 'I=-14:TP=-1.5:LRA=9'; src = str(HERE / 'score.wav'); out = ROOT / 'out' / 'mix.wav'
r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', src, '-af', f'loudnorm={tgt}:print_format=json', '-f', 'null', '-'], capture_output=True, text=True)
m = json.loads(re.search(r'\{[^{}]*"input_i"[^{}]*\}', r.stderr, re.S).group(0))
af = f"loudnorm={tgt}:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true"
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-af', af, '-ar', '48000', '-ac', '2', str(out)], check=True)
def measure(f):
    c = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(f), '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', c)[-1]), float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', c)[-1])
I, TP = measure(out)
if abs(I + 14) > .4:
    g = min(-14 - I, -1.5 - TP - .1); tmp = ROOT / 'out' / 'mix_g.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(out), '-af', f'volume={g:.2f}dB', str(tmp)], check=True); tmp.replace(out)
    I, TP = measure(out)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(out), '-c:a', 'libmp3lame', '-b:a', '192k', str(HERE / 'mix.mp3')], check=True)
(ROOT / 'beats.json').write_text(json.dumps({'bpm': BPM, 'beat': B, 'scene_starts': {s['type'] + f"#{i}": s['_t0'] for i, s in enumerate(scenes)},
    'all_cuts_on_beat': all(abs(s['_t0'] / B - round(s['_t0'] / B)) < 1e-9 for s in scenes)}, indent=1))
print(f'{D:.1f}s | cuts on the beat: {all(abs(s["_t0"] / B - round(s["_t0"] / B)) < 1e-9 for s in scenes)} | out/mix.wav {I:.1f} LUFS, true peak {TP:.1f} dBFS')

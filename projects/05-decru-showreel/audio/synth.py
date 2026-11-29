"""DECRU showreel score: 120 BPM. Staccato piano ostinato, drums and designed hits/UI sounds placed on the cue list the
picture exports (audio/cues.json via render.mjs --cues) plus timeline.json. Writes audio/score_raw.wav and beats.json."""
import json
import numpy as np, soundfile as sf, librosa
from scipy import signal

TL = json.load(open('timeline.json')); CUES = json.load(open('audio/cues.json'))
SR = 44100; BPM = TL['bpm']; SPB = 60 / BPM; DUR = TL['duration']; N = int(SR * DUR)
rng = np.random.default_rng(23)
def bus(): return np.zeros((2, N))
drums, music, fx = bus(), bus(), bus()
kick_env = np.zeros(N)
def add(b, x, t, gain=1.0, pan=0.0):
    i = int(round(t * SR))
    if i >= N or i < 0: return
    x = x[:N - i]
    b[0, i:i + len(x)] += x * gain * np.cos((pan + 1) * np.pi / 4)
    b[1, i:i + len(x)] += x * gain * np.sin((pan + 1) * np.pi / 4)
def tt(d): return np.arange(int(SR * d)) / SR
def sos(kind, f, x, order=4): return signal.sosfilt(signal.butter(order, f, kind, fs=SR, output='sos'), x)
noise = lambda n: rng.standard_normal(n)

def kick(g=1.0, tight=1.0):
    t = tt(0.45); f = 40 + 120 * np.exp(-t * 40 * tight)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 7 * tight) + noise(len(t)) * np.exp(-t * 520) * 0.3
    return np.tanh(s * 2.0) * g
def snare(g=1.0):
    t = tt(0.28)
    body = np.sin(2 * np.pi * 190 * t) * np.exp(-t * 28) * 0.6
    return (body + sos('bandpass', [1500, 6500], noise(len(t))) * np.exp(-t * 16)) * g
def shaker(g=1.0):
    t = tt(0.06); return sos('bandpass', [6000, 11000], noise(len(t))) * np.sin(np.pi * t / 0.06) ** 2 * g
def piano(freq, dur=1.4, g=1.0, stacc=False, det=1.0012):
    t = tt(dur); s = np.zeros_like(t)
    for k in range(1, 16):
        fk = freq * k * np.sqrt(1 + 0.00035 * k * k)
        if fk > 12000: break
        amp = 1 / k ** 1.1; dec = 2.0 + 1.2 * k + 0.0018 * freq
        s += amp * (np.sin(2 * np.pi * fk * t + k) + 0.55 * np.sin(2 * np.pi * fk * det * t)) * np.exp(-t * dec / 1.6)
    s += sos('lowpass', 1000, noise(len(t))) * np.exp(-t * 95) * 0.3
    s *= np.minimum(1, t / 0.0025)
    if stacc: s *= np.exp(-np.clip(t - 0.11, 0, None) * 40)  # damper: short, percussive
    return s * g * 0.33
def sub(freq, dur=0.45, g=1.0):
    t = tt(dur); s = np.sin(2 * np.pi * freq * t) + 0.25 * np.sin(4 * np.pi * freq * t)
    return np.tanh(s * 1.4) * np.exp(-t * 5) * np.minimum(1, t / 0.005) * g
def impact(g=1.0, dur=2.0):
    t = tt(dur); boom = np.sin(2 * np.pi * np.cumsum(32 + 95 * np.exp(-t * 6)) / SR) * np.exp(-t * 2.0)
    return np.tanh((boom * 1.4 + sos('highpass', 2000, noise(len(t))) * np.exp(-t * 3.5) * 0.3) * 1.2) * g
def whoosh(dur=0.5, g=1.0, up=True):
    t = tt(dur); n = noise(len(t)); out = np.zeros_like(n)
    bands = np.linspace(300, 7000, 8) if up else np.linspace(7000, 300, 8)
    for lo, seg in zip(bands, np.array_split(np.arange(len(t)), 8)): out[seg] = sos('bandpass', [lo, lo * 1.7], n)[seg]
    env = np.sin(np.pi * t / dur) ** 1.5 if not up else (t / dur) ** 2 * np.minimum(1, (dur - t) / 0.03)
    return out * env * g * 6
def riser(dur, g=1.0):
    t = tt(dur); x = t / dur
    return (np.sin(2 * np.pi * np.cumsum(220 + 2600 * x ** 2) / SR) * 0.22 + sos('highpass', 2500, noise(len(t))) * 0.6) * x ** 2.6 * g
def click(g=1.0):
    def one(f):
        t = tt(0.05); return np.sin(2 * np.pi * f * t) * np.exp(-t * 170) + sos('bandpass', [2500, 7500], noise(len(t))) * np.exp(-t * 280) * 0.8
    x = np.zeros(int(SR * 0.16)); a = one(2000); x[:len(a)] += a; b = one(1350) * 0.5; o = int(SR * 0.07); x[o:o + len(b)] += b
    return x * g
def key(g=1.0):
    t = tt(0.04); return (np.sin(2 * np.pi * (1000 + 500 * rng.random()) * t) * np.exp(-t * 210) * 0.5 + sos('bandpass', [1800, 6000], noise(len(t))) * np.exp(-t * 340)) * g
def pop(f=700, g=1.0):
    t = tt(0.1); return np.sin(2 * np.pi * np.cumsum(f * (1 + 0.9 * np.exp(-t * 55))) / SR) * np.exp(-t * 50) * g
def tick(f, g=1.0):
    t = tt(0.03); return np.sin(2 * np.pi * f * t) * np.exp(-t * 260) * g
def reverb(x, wet_t=1.8):
    t = tt(wet_t); ir = sos('lowpass', 6500, sos('highpass', 250, noise(len(t))) * np.exp(-t * 3.0))
    return np.stack([signal.fftconvolve(x[c], ir)[:N] for c in (0, 1)]) * 0.045

B = lambda b: b * SPB
m2f = lambda m: 440 * 2 ** ((m - 69) / 12)
def K(b, g=1.0): add(drums, kick(g), B(b)); kick_env[int(B(b) * SR)] = 1
T = lambda t: t / SPB                      # seconds -> beats
w = lambda l, i: TL['words'][l][i]['t']

# ---- groove sections (seconds): drums + staccato piano + sub. Breakdown where the film stops dead.
chords = [(38, [62, 65, 69]), (34, [62, 65, 70]), (41, [60, 65, 69]), (36, [60, 64, 67])]   # Dm, Bb, F, C
def groove(t0, t1, lvl=1.0, snare_on=True, hats=True):
    b0, b1 = round(T(t0) * 2) / 2, round(T(t1) * 2) / 2
    for b in np.arange(b0, b1, 1.0): K(b, 0.9 * lvl)
    if snare_on:
        for b in np.arange(b0 + 1, b1, 2.0): add(drums, snare(0.7 * lvl), B(b), pan=0.05)
    if hats:
        for h in np.arange(b0, b1, 0.25): add(drums, shaker((0.34 if (h * 4) % 2 else 0.2) * lvl), B(h), pan=0.3)
    for h in np.arange(b0, b1, 0.5):
        root, tri = chords[int(h // 4) % 4]
        add(music, sub(m2f(root), 0.4, (0.75 if (h % 1) == 0 else 0.45) * lvl), B(h))
        add(music, piano(m2f(tri[int(h * 2) % 3] + 12), 0.5, 0.42 * lvl, stacc=True), B(h), pan=0.25 if (h * 2) % 2 else -0.25)

# ---- hook: slams walk D - F - A - C# - D (cues 'hit' at t=0, .5, 1, 1.5, 2.25)
for i, (tm, m) in enumerate(zip([0, .5, 1, 1.5, 2.25], (38, 41, 45, 49, 50))):
    K(T(tm), 1.05)
    for mm in (m, m + 12): add(music, piano(m2f(mm), 1.3, 0.9, det=1.0012 if i != 3 else 1.018), tm)
add(fx, riser(0.5, 0.8), 2.1)
# ---- feed: drive from the cut (3.0), drop out on "stopped" and come back on "following"
groove(3.0, w(1, 11), 1.0)
groove(w(1, 14), 10.35, 1.0)
# ---- "more personal / expressive / you": warm piano, no drums
for tm, ch in zip([w(2, 0), w(2, 5), w(2, 7), w(2, 9)], [(50, 57, 62, 65), (53, 60, 65, 69), (50, 58, 62, 65), (48, 55, 60, 64)]):
    for k, m in enumerate(ch): add(music, piano(m2f(m), 2.6, 0.7), tm + k * 0.03, pan=(k - 1.5) / 4)
# ---- DECRU: impact chord, then sparse piano
for m in (38, 50, 57, 62, 65, 69): add(music, piano(m2f(m), 3.2, 0.85), w(3, 1), pan=(m % 5 - 2) / 5)
for k, m in enumerate((74, 77, 81, 86)): add(music, piano(m2f(m), 1.2, 0.5), w(4, 0) + k * 0.5, pan=0.2)
# ---- features: groove the whole way, lifting into the number, pulling out for the mall
groove(19.3, 30.8, 1.0)
groove(30.8, w(8, 4), 0.9)
groove(w(8, 4), w(8, 7), 0.45, snare_on=False, hats=False)
groove(w(8, 7), 35.8, 1.0)
# ---- no ads: everything stops dead at "scrolling", the gap rings
for m in (38, 50): add(music, piano(m2f(m), 2.4, 0.8), TL['words'][9][2]['e'])
# ---- technology for you, then the intelligence build
groove(42.7, 55.6, 1.0)
for k, tm in enumerate(np.arange(w(11, 3), w(11, 8), 0.5)): add(music, piano(m2f((62, 65, 69, 72, 74, 77, 81, 84, 86, 89)[k % 10]), 0.6, 0.45), tm, pan=0.2)
# ---- close: resolve to F major add9 on the wordmark
for m in (41, 53, 60, 65, 67, 69, 72): add(music, piano(m2f(m), 4.0, 0.85), w(15, 0), pan=(m % 7 - 3) / 6)
for tm, m in ((w(16, 0), 77), (w(16, 1), 76), (w(16, 2), 72), (w(16, 3), 74)): add(music, piano(m2f(m), 2.2, 0.45), tm, pan=0.2)

# ---- designed hits and UI sounds from the film's own cue list
r = np.random.default_rng(3)
for c in CUES:
    t, k, g = c['t'], c['k'], c['g']
    if k == 'hit':      add(fx, impact(0.5, 1.0), t, 0.7 * g); add(fx, sub(m2f(38 + int(r.integers(0, 3)) * 3), 0.3, 0.8 * g), t)
    elif k == 'impact': add(fx, impact(1.0, 1.9), t, g); K(T(t), 1.1)
    elif k == 'whoosh': add(fx, whoosh(0.5, 0.65 * g), t - 0.42)
    elif k == 'riser':  add(fx, riser(0.9, 0.7 * g), t - 0.4)
    elif k == 'click':  add(fx, click(0.95 * g), t, pan=0.15)
    elif k == 'tick':   add(fx, tick(700 + 120 * (int(t * 40) % 9), 0.5 * g), t, pan=-0.2)
    elif k == 'shutter':
        add(fx, click(1.0), t); add(fx, whoosh(0.12, 0.6, up=False), t + 0.02)

duck = np.ones(N)
for k_ in np.where(kick_env > 0)[0]:
    seg_ = np.arange(k_, min(N, k_ + int(0.26 * SR))); duck[seg_] = np.minimum(duck[seg_], 1 - 0.45 * np.exp(-(seg_ - k_) / SR * 10))
mix = drums * 0.85 + music * duck * 0.9 + fx * 0.8
mix += reverb(music * 0.9 + fx * 0.6)
mix = np.tanh(mix * 1.1)
mix[:, -int(0.6 * SR):] *= np.linspace(1, 0, int(0.6 * SR))
mix /= max(1e-9, np.abs(mix).max()) / 0.95
sf.write('audio/score_raw.wav', mix.T, SR)

mono = drums.sum(0)
oenv = librosa.onset.onset_strength(y=mono.astype(np.float32), sr=SR, hop_length=256)
tempo, frames = librosa.beat.beat_track(onset_envelope=oenv, sr=SR, hop_length=256, start_bpm=BPM, tightness=200, trim=False)
meas = librosa.frames_to_time(frames, sr=SR, hop_length=256); idx = np.round(meas / SPB).astype(int); ok = (idx >= 0) & (idx < 120)
slope, off = np.polyfit(idx[ok], meas[ok], 1)
print(f'measured: {float(np.atleast_1d(tempo)[0]):.2f} bpm, spb={slope:.5f}, offset={off * 1000:.1f} ms, n={ok.sum()}')
if abs(off) > 0.04 or abs(slope - SPB) > 0.004: off, slope = 0.0, SPB; print('fit rejected -> design grid')
json.dump({'spb': slope, 'offset': off, 'bpm': 60 / slope}, open('beats.json', 'w'))

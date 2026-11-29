#!/usr/bin/env python3
"""Mix the V3 soundtrack. Run from the film's folder: python3 audio/mix.py

- Voice: the chosen ElevenLabs take, whole and untouched, starting at vo.offset (timeline.json).
- Score: the ElevenLabs music take, shifted so its soft impact lands on "Introducing DECRU" (words.decru1),
  ducked under the voice (score sits ~9 dB under speech, rises in the gaps), faded to silence at the end.
- Sound effects: synthesized here (CLAUDE.md), placed at the cues the film itself records (audio/cues.json).
Writes out/mix.wav (master, -14 LUFS, true peak -1.5 dB) and audio/mix.mp3 (for the live preview).
"""
import json, subprocess, sys
from pathlib import Path
import numpy as np
import soundfile as sf

HERE = Path(__file__).resolve().parent.parent
SR = 48000
TL = json.load(open(HERE / 'timeline.json'))
M = TL.get('music', {})
DUR = TL['duration']


def load(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(path), '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()


def place(buf, clip, t, gain=1.0):
    i = int(round(t * SR))
    if i >= len(buf): return
    if i < 0: clip, i = clip[-i:], 0
    n = min(len(clip), len(buf) - i); buf[i:i + n] += clip[:n] * gain


def db(x): return 10 ** (x / 20)


def rms_db(x):
    return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)


# ---------- synthesized sound effects (seeded, deterministic) ----------
rng = np.random.default_rng(7)


def env(n, a, d):  # attack / exponential decay (seconds)
    t = np.arange(n) / SR
    return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / d)


def lowpass(x, f):
    from scipy.signal import butter, sosfilt
    return sosfilt(butter(2, f, 'low', fs=SR, output='sos'), x)


def bandpass(x, lo, hi):
    from scipy.signal import butter, sosfilt
    return sosfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos'), x)


def st(x, pan=0.0):
    return np.stack([x * (1 - max(pan, 0)), x * (1 + min(pan, 0))], 1).astype(np.float32)


def tick():       # a soft, woody UI tick: short sine blip + a breath of filtered noise
    n = int(.09 * SR); t = np.arange(n) / SR
    x = np.sin(2 * np.pi * 1850 * t) * env(n, .0008, .012) * .5 + bandpass(rng.standard_normal(n), 2500, 7000) * env(n, .0005, .006) * .25
    return st(x * .5)


def shutter():    # two close mechanical clicks
    n = int(.16 * SR); x = np.zeros(n)
    for o, g in ((0, 1), (.055, .7)):
        k = int(o * SR); m = int(.03 * SR)
        x[k:k + m] += bandpass(rng.standard_normal(m), 1200, 6000) * env(m, .0005, .006) * g
    return st(x * .9)


def swish():      # paper-like air movement: band-passed noise with a soft swell
    n = int(.55 * SR); t = np.arange(n) / SR
    shape = np.sin(np.pi * np.clip(t / .5, 0, 1)) ** 2
    x = bandpass(rng.standard_normal(n), 500, 3800) * shape * .22
    return st(x)


def rustle():     # many small paper ticks
    n = int(.8 * SR); x = np.zeros(n)
    for k in rng.integers(0, n - 2000, 26):
        m = 1500; x[k:k + m] += bandpass(rng.standard_normal(m), 1500, 7000) * env(m, .0005, .004) * rng.uniform(.2, .6)
    return st(x * .6)


def thud():       # a soft, warm felt impact: low sine drop + a touch of noise
    n = int(1.6 * SR); t = np.arange(n) / SR
    f = 62 + 40 * np.exp(-t / .05)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .004, .45) + lowpass(rng.standard_normal(n), 300) * env(n, .002, .06) * .35
    return st(x * .9)


SFX = {'tick': tick, 'shutter': shutter, 'swish': swish, 'rustle': rustle, 'thud': thud}


def music_impact(x, near):
    """Time of the score's soft impact: the biggest jump in low-band energy within +-4 s of where it was asked for."""
    import librosa
    mono = x.mean(1); hop = 512
    S = np.abs(librosa.stft(mono, n_fft=2048, hop_length=hop))
    freqs = librosa.fft_frequencies(sr=SR, n_fft=2048)
    low = S[freqs < 180].sum(0); full = S.sum(0)
    e = np.log1p(low) * .7 + np.log1p(full) * .3
    jump = np.maximum(0, e - np.convolve(e, np.ones(20) / 20, 'same'))
    ts = librosa.frames_to_time(np.arange(len(e)), sr=SR, hop_length=hop)
    win = (ts > near - 4) & (ts < near + 4)
    return float(ts[win][np.argmax(jump[win])])


def main():
    N = int(round(DUR * SR))
    vo = np.zeros((N, 2), np.float32); mus = np.zeros((N, 2), np.float32); fx = np.zeros((N, 2), np.float32)
    # voice: whole take, light compression for an intimate, present read
    v = load(HERE / TL['vo']['take'])
    from scipy.signal import butter, sosfilt
    v = sosfilt(butter(2, 80, 'high', fs=SR, output='sos'), v, axis=0).astype(np.float32)
    place(vo, v, TL['vo']['offset'])
    # score: aligned so its impact lands on the wordmark
    src = HERE / M.get('source', 'audio/raw/music1.mp3')
    m = load(src)
    hit_want = TL['words']['decru1'] - .02
    hit_at = M.get('impact') or music_impact(m, M.get('impact_near', 18.0))
    shift = hit_want - hit_at
    place(mus, m, shift)
    fade_out = np.ones(N); a, b = int((DUR - 2.6) * SR), N
    fade_out[a:b] = np.cos(np.linspace(0, np.pi / 2, b - a)) ** 2
    fade_in = np.ones(N); k = int(.35 * SR); fade_in[:k] = np.linspace(0, 1, k) ** 2   # no click at frame 0
    mus *= (fade_out * fade_in)[:, None]
    # ducking: score ~11 dB under the voice while she speaks, rising in the gaps (smoothed)
    hop = int(.02 * SR); fr = len(vo) // hop
    lev = np.array([np.sqrt(np.mean(vo[i * hop:(i + 1) * hop] ** 2)) for i in range(fr)])
    speaking = (20 * np.log10(lev + 1e-9) > -45).astype(float)
    from scipy.ndimage import maximum_filter1d, uniform_filter1d
    speaking = uniform_filter1d(maximum_filter1d(speaking, 25), 18)          # hold 0.5 s, ~0.36 s ramps
    duck = np.interp(np.arange(N), np.arange(fr) * hop + hop / 2, 1 - speaking * (1 - db(-5)))
    # set the score level against the voice: speech-time score RMS = voice RMS - 9 dB (after the -5 dB duck)
    vmask = np.repeat(speaking > .5, hop)[:N]
    if len(vmask) < N: vmask = np.pad(vmask, (0, N - len(vmask)))
    g = db(rms_db(vo[vmask]) - 9 - (rms_db(mus[vmask] * duck[vmask, None])))
    mus *= (duck * g)[:, None]
    # sound effects at the film's cues
    cues = json.load(open(HERE / 'audio/cues.json'))
    fxg = db(rms_db(vo[vmask]) + 3)   # sfx peaks just above the voice's average level: present, never loud
    for c in cues:
        clip = SFX[c['kind']](); place(fx, clip, c['t'], c['gain'] * fxg / (np.max(np.abs(clip)) + 1e-9))
    mix = vo + mus + fx
    gap = ~vmask & (np.arange(N) > TL['vo']['offset'] * SR) & (np.arange(N) < (DUR - 3) * SR)
    print(f'balance: voice {rms_db(vo[vmask]) - rms_db(mus[vmask]):+.1f} dB over the score while speaking; '
          f'score in the gaps {rms_db(mus[gap]) - rms_db(vo[vmask]):+.1f} dB vs voice; sfx peaks {20*np.log10(np.abs(fx).max()+1e-9) - 20*np.log10(np.abs(vo).max()+1e-9):+.1f} dB vs voice peak')
    out = HERE / 'out'; out.mkdir(exist_ok=True)
    sf.write(out / 'mix_raw.wav', mix, SR, subtype='FLOAT')
    # two-pass loudnorm to -14 LUFS, true peak -1.5
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', str(out / 'mix_raw.wav'), '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
    j = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
    af = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}"
          f":measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(out / 'mix_raw.wav'), '-af', af, '-ar', str(SR), '-c:a', 'pcm_s16le', str(out / 'mix.wav')], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(out / 'mix.wav'), '-c:a', 'libmp3lame', '-b:a', '192k', str(HERE / 'audio/mix.mp3')], check=True)
    chk = subprocess.run(['ffmpeg', '-hide_banner', '-i', str(out / 'mix.wav'), '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    summ = chk[chk.rindex('Summary'):].split()
    I = summ[summ.index('I:') + 1]; TP = summ[summ.index('Peak:') + 1]
    print(f'score impact {hit_at:.2f} s -> shifted {shift:+.2f} s to land at {hit_want:.2f} s | {len(cues)} sfx | '
          f'mix {DUR} s: {I} LUFS, true peak {TP} dBFS -> out/mix.wav, audio/mix.mp3')


if __name__ == '__main__':
    main()

"""Original procedural music bed + sound design, synthesized with numpy (no third-party
music, no licensing risk). This is a placeholder until a licensed library or composer
workflow is connected; it is deliberately simple."""
import numpy as np, wave

SR = 48000
NOTE = {"A2": 110.0, "F2": 87.31, "C3": 130.81, "G2": 98.0, "E3": 164.81, "A3": 220.0,
        "C4": 261.63, "E4": 329.63, "F3": 174.61, "G3": 196.0, "B3": 246.94, "D4": 293.66, "A4": 440.0}
CHORDS = [("A2", ["A3", "C4", "E4"]), ("F2", ["F3", "A3", "C4"]),
          ("C3", ["G3", "C4", "E4"]), ("G2", ["G3", "B3", "D4"])]

def _lp(x, a):  # one-pole low-pass
    y = np.empty_like(x); acc = 0.0
    aa = np.broadcast_to(np.asarray(a, dtype=float), x.shape)
    for i in range(len(x)):
        acc += aa[i] * (x[i] - acc); y[i] = acc
    return y

def _env(n, att, rel):
    e = np.ones(n); a = int(att * SR); r = int(rel * SR)
    if a: e[:a] = np.linspace(0, 1, a)
    if r: e[-r:] *= np.linspace(1, 0, r)
    return e

def _saw(f, n, detune=0.0):
    t = np.arange(n) / SR; out = np.zeros(n)
    for k in range(1, 9):
        out += np.sin(2 * np.pi * f * (1 + detune) * k * t) / k
    return out

def kick(n=int(0.35 * SR)):
    t = np.arange(n) / SR; f = 45 + 95 * np.exp(-t * 28)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9)

def hat(n=int(0.06 * SR), rng=np.random.default_rng(1)):
    x = rng.standard_normal(n); x = np.diff(x, prepend=0); return x * np.exp(-np.arange(n) / SR * 70) * 0.25

def whoosh(dur=0.5, rng=np.random.default_rng(2)):
    n = int(dur * SR); x = rng.standard_normal(n)
    x = _lp(x, 0.08) * 3; t = np.linspace(0, 1, n)
    return x * np.sin(np.pi * t) ** 2 * 0.5

def impact(rng=np.random.default_rng(3)):
    n = int(1.6 * SR); t = np.arange(n) / SR
    boom = np.sin(2 * np.pi * np.cumsum(38 + 60 * np.exp(-t * 12)) / SR) * np.exp(-t * 2.2)
    crack = rng.standard_normal(n) * np.exp(-t * 25) * 0.5
    return boom + _lp(crack, 0.3)

def riser(dur, rng=np.random.default_rng(4)):
    n = int(dur * SR); x = rng.standard_normal(n); t = np.linspace(0, 1, n)
    return _lp(x, 0.02 + 0.25 * t ** 2) * (t ** 2.2) * 0.9

def build_bed(duration, bpm=128, drop_at=None, end_hit_at=None, whooshes=(), out="bed.wav"):
    n = int(duration * SR); mix = np.zeros(n + SR * 2); side = np.zeros(n + SR * 2)
    beat = 60 / bpm; bar = beat * 4
    # pads + bass, one chord per bar
    t0 = 0.0; i = 0
    while t0 < duration:
        root, notes = CHORDS[i % 4]; m = int(bar * SR); s = int(t0 * SR)
        pl = _lp(sum(_saw(NOTE[x], m, -0.003) for x in notes) / 3, 0.06)
        pr = _lp(sum(_saw(NOTE[x], m, 0.003) for x in notes) / 3, 0.06)
        e = _env(m, 0.25, 0.3) * 0.22
        pad = (pl + pr) / 2 * e; side[s:s + m] += (pl - pr) / 2 * e * 0.8  # width only from the pad
        bass = np.sin(2 * np.pi * NOTE[root] / 2 * np.arange(m) / SR) * 0.30 * _env(m, 0.02, 0.1)
        if drop_at is None or t0 < drop_at: bass *= 0.35
        mix[s:s + m] += pad + bass; t0 += bar; i += 1
    # rhythm after the drop (light pulse before)
    t = 0.0
    while t < duration:
        s = int(t * SR); k = kick()
        g = 0.9 if (drop_at is not None and t >= drop_at) else 0.0
        if end_hit_at and t >= end_hit_at - 0.01: g = 0
        mix[s:s + len(k)] += k * g
        h = hat(); hs = int((t + beat / 2) * SR)
        mix[hs:hs + len(h)] += h * (0.9 if g else 0.35)
        t += beat
    if drop_at:
        r = riser(2.0); s = int((drop_at - 2.0) * SR); mix[s:s + len(r)] += r * 0.5
        im = impact(); s = int(drop_at * SR); mix[s:s + len(im)] += im * 0.8
    if end_hit_at:
        im = impact(); s = int(end_hit_at * SR); mix[s:s + len(im)] += im * 0.7
    for wt in whooshes:
        w = whoosh(); s = max(0, int((wt - 0.3) * SR)); mix[s:s + len(w)] += w * 0.6
    mix = mix[:n]; side = side[:n]
    fade = int(1.2 * SR); mix[-fade:] *= np.linspace(1, 0, fade); side[-fade:] *= np.linspace(1, 0, fade)
    st = np.stack([mix + side, mix - side], 1)  # mono-compatible: bass, drums, SFX stay centred
    st /= max(1e-9, np.abs(st).max()) / 0.8
    pcm = (np.clip(st, -1, 1) * 32767).astype(np.int16)
    with wave.open(out, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    return out

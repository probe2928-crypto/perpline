#!/usr/bin/env python3
"""Synthesised sound for Perpline "The optional box" (no outside audio).
python3 src/sound.py [target RMS dB] -> assets/audio/blank-mix.wav (48 kHz stereo, 15 s). Cues = picture + 1 frame."""
import numpy as np, pathlib, sys
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile
TARGET = float(sys.argv[1]) if len(sys.argv) > 1 else -17.0
SR = 48000; DUR = 15.0; N = int(SR * DUR); F = 1 / 30
rng = np.random.default_rng(20261229); out = np.zeros((N, 2))
def t_(d): return np.arange(int(d * SR)) / SR
def bp(x, lo, hi): return sosfilt(butter(2, [lo, hi], "band", fs=SR, output="sos"), x)
def lp(x, f): return sosfilt(butter(2, f, "low", fs=SR, output="sos"), x)
def hp(x, f): return sosfilt(butter(2, f, "high", fs=SR, output="sos"), x)
def env(n, a, d): t = np.arange(n) / SR; return np.minimum(1, t / max(a, 1e-4)) * np.exp(-np.maximum(0, t - a) / d)
def add(x, at, g=1.0, pan=0.0):
    i = int(at * SR); x = x[: max(0, N - i)]; l, r = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
    out[i:i + len(x), 0] += x * g * l * 1.414; out[i:i + len(x), 1] += x * g * r * 1.414
def pad(fr, a, b, g, fi=.4, fo=.6):
    t = t_(b - a); x = np.zeros_like(t)
    for f in fr:
        for d in (-.15, .15): ph = rng.uniform(0, 6.28); x += np.sin(2*np.pi*(f+d)*t+ph) + .2*np.sin(4*np.pi*(f+d)*t+ph)
    x = lp(x * (0.8 + 0.2*np.sin(2*np.pi*.2*t)), 2200); e = np.minimum(1, t/fi) * np.minimum(1, (t[-1]-t)/fo)
    add(x * e * g / len(fr), a)
pad([55, 110, 130.8, 164.8, 196], 0, 4.6, .13, .02, .5)
pad([65.4, 130.8, 164.8, 196, 246.9], 4.3, 8.5, .12, .3, .5)
pad([43.65, 87.3, 130.8, 174.6, 220, 261.6, 329.6], 8.2, 15, .16, .3, .9)
def tick(f=2200, d=.03): t = t_(d); n = rng.standard_normal(len(t)); return (bp(n, f*.6, f*1.6) + .6*np.sin(2*np.pi*f*t)) * env(len(t), .0008, d/5)
def whoosh(d, lo, hi):
    t = t_(d); n = rng.standard_normal(len(t)); y = np.zeros_like(t); fc = np.geomspace(lo, hi, len(t)); bands = np.geomspace(min(lo,hi), max(lo,hi), 7)
    for b0, b1 in zip(bands[:-1], bands[1:]): y += bp(n, b0, b1) * np.exp(-((np.log(fc) - np.log((b0*b1)**.5))**2)/.18)
    return y * np.sin(np.pi*np.clip(t/d, 0, 1))**1.6
def thud(f=70, d=.25): t = t_(d); return np.sin(2*np.pi*f*t*(1-0.3*t)) * env(len(t), .002, .07)
def pen(d): n = rng.standard_normal(int(d*SR)); return bp(n, 1500, 5000) * np.sin(np.pi*t_(d)/d)**2
def bell(fr, d=1.0): tt = t_(d); return sum(a*np.sin(2*np.pi*f*tt)*env(len(tt), .003, dd) for f, a, dd in fr)
# caret ticks while waiting, cursor glide
add(tick(3200, .02), 0.0, .02); add(tick(3200, .02), 0.53, .018)
add(whoosh(.8, 600, 1600), 0.05, .035, .3)
# click 0.9, lock 1.0 (low thud + metal), stamp 1.15
add(tick(1500, .04), 0.9 + F, .13)
add(thud(62, .3), 1.0 + F, .55); add(tick(4200, .05), 1.03 + F, .09, .2); add(tick(2600, .03), 1.09 + F, .06, .2)
add(lp(rng.standard_normal(int(.08*SR)), 700) * env(int(.08*SR), .002, .025), 1.15 + F, .22)
add(tick(2000, .03), 1.15 + F, .04)
# swap + check + chip
add(whoosh(.35, 3000, 500), 2.1, .1, -.4); add(whoosh(.35, 500, 3200), 2.13, .1, .4)
add(bell([(1046.5,.5,.5),(1568,.3,.35)], .9), 2.4 + F, .07)
add(whoosh(.4, 400, 2800), 2.43, .07)
add(lp(rng.standard_normal(int(.1*SR)), 600) * env(int(.1*SR), .002, .03), 2.75 + F, .2)
add(bell([(1318.5,.5,.4)], .7), 2.82 + F, .05, .2); add(bell([(1975.5,.4,.35)], .7), 2.94 + F, .045, .3)
add(tick(2100, .03), 2.4 + F, .04)
# to the page
add(whoosh(.35, 3500, 400), 4.15, .1); add(whoosh(.45, 300, 3800), 4.2, .11)
add(tick(1600, .05), 4.48 + F, .07)
for a in (4.75, 5.4, 6.0): add(pen(.3), a + F, .08)
add(lp(rng.standard_normal(int(.1*SR)), 600) * env(int(.1*SR), .002, .03), 6.75 + F, .2)
add(bell([(784,.5,.45),(1174.7,.3,.35)], 1.0), 6.78 + F, .045)
# push-through + end
add(whoosh(.4, 300, 4200), 8.05, .12)
tt = t_(2.0); add(lp(np.sin(2*np.pi*87.3*tt) + .6*np.sin(2*np.pi*174.6*tt) + .3*np.sin(2*np.pi*349.2*tt), 1200) * env(len(tt), .006, .7), 8.45 + F, .36)
add(lp(rng.standard_normal(int(.1*SR)), 600) * env(int(.1*SR), .002, .03), 8.8 + F, .2)
add(tick(1500, .04), 10.1 + F, .13); add(tick(2100, .03), 10.59 + F, .05); add(tick(1300, .05), 13.2 + F, .1)
ir_t = t_(.8); ir = rng.standard_normal((len(ir_t), 2)) * np.exp(-ir_t/.2)[:, None]; ir[:, 0] = hp(ir[:, 0], 250); ir[:, 1] = hp(ir[:, 1], 250)
wet = np.stack([fftconvolve(out[:, c], ir[:, c])[:N] for c in range(2)], 1); mix = out + wet * (0.18 / np.abs(ir).sum(0).max() * 40)
tail = np.ones(N); i0 = int((DUR - .6) * SR); tail[i0:] = np.linspace(1, 0, N - i0) ** 1.5; mix *= tail[:, None]
mix *= 10 ** (TARGET/20) / max(np.sqrt(np.mean(mix**2)), 1e-9); mix = np.tanh(mix*1.2)/1.2
pk = np.abs(mix).max(); mix *= min(1, 10**(-3.0/20)/pk)
p = pathlib.Path(__file__).resolve().parents[1] / "assets/audio/blank-mix.wav"; wavfile.write(p, SR, (mix * 32767).astype(np.int16)); print(p)

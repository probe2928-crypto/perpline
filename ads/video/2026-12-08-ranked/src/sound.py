#!/usr/bin/env python3
"""Synthesised sound for Perpline "Ranked by what you pay." (no outside audio).
python3 src/sound.py [target RMS dB] -> assets/audio/ranked-mix.wav (48 kHz stereo, 15 s). Cues = picture + 1 frame."""
import numpy as np, pathlib, sys
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile
TARGET = float(sys.argv[1]) if len(sys.argv) > 1 else -17.0
SR = 48000; DUR = 15.0; N = int(SR * DUR); F = 1 / 30
rng = np.random.default_rng(20261208); out = np.zeros((N, 2))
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
pad([55, 110, 130.8, 164.8, 196], 0, 1.6, .15, .03, .4)
pad([65.4, 130.8, 164.8, 196, 246.9, 329.6], 1.4, 10.5, .15, .2, .6)
pad([43.65, 87.3, 130.8, 174.6, 220, 261.6, 329.6], 10.2, 15, .17, .3, .9)
def tick(f=2200, d=.03): t = t_(d); n = rng.standard_normal(len(t)); return (bp(n, f*.6, f*1.6) + .6*np.sin(2*np.pi*f*t)) * env(len(t), .0008, d/5)
def whoosh(d, lo, hi):
    t = t_(d); n = rng.standard_normal(len(t)); y = np.zeros_like(t); fc = np.geomspace(lo, hi, len(t)); bands = np.geomspace(min(lo,hi), max(lo,hi), 7)
    for b0, b1 in zip(bands[:-1], bands[1:]): y += bp(n, b0, b1) * np.exp(-((np.log(fc) - np.log((b0*b1)**.5))**2)/.18)
    return y * np.sin(np.pi*np.clip(t/d, 0, 1))**1.6
# toggle click
t = t_(.5); click = bp(rng.standard_normal(len(t)), 1800, 7000) * env(len(t), .0005, .008)
add(click * .8 + lp(np.sin(2*np.pi*196*t), 800) * env(len(t), .002, .05) * .35, 0.2 + F, .5)
# bars shrink: falling tone
t = t_(.6); f = np.geomspace(880, 440, len(t)); add(np.sin(2*np.pi*np.cumsum(f)/SR) * np.sin(np.pi*t/.6)**2 * .5, 0.45 + F, .08)
add(whoosh(.55, 3000, 600), 0.45, .07)
add(tick(2400, .03), 0.85 + F, .08)
# re-sort: whoosh up + landing hit (strongest)
add(whoosh(.5, 400, 3200), 1.0, .1)
for k in range(6): add(tick(2300 + k*120, .025), 1.28 + k*0.03 + F, .05, (k-2.5)*.15)
tt = t_(1.4); hit = lp(np.sin(2*np.pi*65.4*tt)+.5*np.sin(2*np.pi*130.8*tt), 900) * env(len(tt), .004, .35) + bp(rng.standard_normal(len(tt)), 2000, 8000) * env(len(tt), .001, .03) * .6
add(hit, 1.45 + F, .55)
ding = sum(a*np.sin(2*np.pi*fr*tt)*env(len(tt), .003, d) for fr, a, d in [(1046.5,.5,.6),(1568,.3,.45),(2093,.15,.3)])
add(ding, 1.5 + F, .1, .1)
add(tick(1900, .04), 1.7 + F, .06); add(tick(1900, .04), 1.83 + F, .05)
# page sheet
add(whoosh(.5, 300, 4000), 3.45, .13); add(whoosh(.6, 3500, 300), 3.6, .1)
n = rng.standard_normal(int(.4*SR)); add(bp(n, 1500, 5000) * np.sin(np.pi*t_(.4)/.4)**2, 3.95 + F, .07)
# dollars
add(whoosh(.5, 3200, 300), 5.2, .1); add(tick(1700, .05), 5.4 + F, .12)
n = rng.standard_normal(int(.4*SR)); add(bp(n, 1200, 4500) * np.sin(np.pi*t_(.4)/.4)**2, 6.55 + F, .09)
add(tick(1500, .05), 6.6 + F, .14)
tt = t_(1.2); add(sum(a*np.sin(2*np.pi*fr*tt)*env(len(tt), .003, d) for fr, a, d in [(784,.5,.5),(1174.7,.3,.4)]), 6.65 + F, .07)
# end
add(whoosh(.5, 300, 3800), 10.05, .12)
tt = t_(1.8); add(lp(np.sin(2*np.pi*87.3*tt) + .6*np.sin(2*np.pi*174.6*tt) + .3*np.sin(2*np.pi*349.2*tt), 1200) * env(len(tt), .006, .6), 10.36 + F, .4)
n = rng.standard_normal(int(.6*SR)); add(bp(n, 2500, 7000) * np.sin(np.pi*t_(.6)/.6)**2, 11.8 + F, .05)
add(tick(1300, .05), 12.6 + F, .12)
ir_t = t_(.8); ir = rng.standard_normal((len(ir_t), 2)) * np.exp(-ir_t/.2)[:, None]; ir[:, 0] = hp(ir[:, 0], 250); ir[:, 1] = hp(ir[:, 1], 250)
wet = np.stack([fftconvolve(out[:, c], ir[:, c])[:N] for c in range(2)], 1); mix = out + wet * (0.18 / np.abs(ir).sum(0).max() * 40)
tail = np.ones(N); i0 = int((DUR - .6) * SR); tail[i0:] = np.linspace(1, 0, N - i0) ** 1.5; mix *= tail[:, None]
mix *= 10 ** (TARGET/20) / max(np.sqrt(np.mean(mix**2)), 1e-9); mix = np.tanh(mix*1.2)/1.2
pk = np.abs(mix).max(); mix *= min(1, 10**(-1.5/20)/pk)
p = pathlib.Path(__file__).resolve().parents[1] / "assets/audio/ranked-mix.wav"; wavfile.write(p, SR, (mix * 32767).astype(np.int16)); print(p)

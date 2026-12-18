#!/usr/bin/env python3
"""Synthesised sound for Perpline "Same Binance. Half your fees back." (no outside audio).
python3 src/sound.py [target RMS dB] -> assets/audio/stub-mix.wav (48 kHz stereo, 15 s). Cues = picture + 1 frame."""
import numpy as np, pathlib, sys
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile
TARGET = float(sys.argv[1]) if len(sys.argv) > 1 else -17.0
SR = 48000; DUR = 15.0; N = int(SR * DUR); F = 1 / 30
rng = np.random.default_rng(20261218); out = np.zeros((N, 2))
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
pad([55, 110, 138.6, 164.8, 220], 0, 4.3, .14, .02, .5)
pad([61.7, 123.5, 155.6, 185, 246.9], 3.9, 8.4, .13, .3, .5)
pad([43.65, 87.3, 130.8, 174.6, 220, 261.6, 329.6], 8.0, 15, .16, .3, .9)
def tick(f=2200, d=.03): t = t_(d); n = rng.standard_normal(len(t)); return (bp(n, f*.6, f*1.6) + .6*np.sin(2*np.pi*f*t)) * env(len(t), .0008, d/5)
def whoosh(d, lo, hi):
    t = t_(d); n = rng.standard_normal(len(t)); y = np.zeros_like(t); fc = np.geomspace(lo, hi, len(t)); bands = np.geomspace(min(lo,hi), max(lo,hi), 7)
    for b0, b1 in zip(bands[:-1], bands[1:]): y += bp(n, b0, b1) * np.exp(-((np.log(fc) - np.log((b0*b1)**.5))**2)/.18)
    return y * np.sin(np.pi*np.clip(t/d, 0, 1))**1.6
def tear(d, g):
    t = t_(d); n = rng.standard_normal(len(t)); crackle = (rng.random(len(t)) < 0.004) * rng.standard_normal(len(t)) * 6
    y = bp(n, 900, 6500) * (0.5 + 0.5*np.abs(np.sin(2*np.pi*23*t + rng.uniform(0, 6)))) + hp(crackle, 1500)
    return y * np.sin(np.pi*np.clip(t/d, 0, 1))**.7 * g
# 0.0-0.5 tearing (already mid-tear at frame 0)
add(tear(.5, .9), 0.0, .16)
add(tear(.18, .6), 0.02, .08, .4)
tt = t_(1.4)
ding = sum(a*np.sin(2*np.pi*fr*tt)*env(len(tt), .003, d) for fr, a, d in [(1046.5,.5,.6),(1568,.3,.45),(2093,.15,.3)])
add(lp(rng.standard_normal(int(.12*SR)), 500) * env(int(.12*SR), .002, .03), 0.5 + F, .25)
add(ding, 0.53 + F, .1, .1)
add(tick(2100, .03), 1.2 + F, .05); add(tick(2100, .03), 1.32 + F, .045)
n = rng.standard_normal(int(.35*SR)); add(bp(n, 1200, 4500) * np.sin(np.pi*t_(.35)/.35)**2, 2.45 + F, .1)
# exit + page sheet
add(whoosh(.45, 3500, 400), 3.9, .11); add(whoosh(.5, 300, 3800), 4.0, .12)
add(tick(1600, .05), 4.5 + F, .08)
n = rng.standard_normal(int(.4*SR)); add(bp(n, 1500, 5000) * np.sin(np.pi*t_(.4)/.4)**2, 4.65 + F, .09)
n = rng.standard_normal(int(.35*SR)); add(bp(n, 1500, 5000) * np.sin(np.pi*t_(.35)/.35)**2, 6.75 + F, .08)
tt = t_(1.0); add(sum(a*np.sin(2*np.pi*fr*tt)*env(len(tt), .003, d) for fr, a, d in [(784,.5,.45),(1174.7,.3,.35)]), 5.02 + F, .05)
# push-through + end
add(whoosh(.4, 300, 4200), 7.95, .12)
tt = t_(1.8); add(lp(np.sin(2*np.pi*87.3*tt) + .6*np.sin(2*np.pi*174.6*tt) + .3*np.sin(2*np.pi*349.2*tt), 1200) * env(len(tt), .006, .6), 8.3 + F, .38)
add(tear(.12, .5), 8.35, .05); add(lp(rng.standard_normal(int(.1*SR)), 600) * env(int(.1*SR), .002, .03), 8.85 + F, .2)
add(tick(1800, .04), 8.32 + F, .07); add(whoosh(.5, 500, 2600), 5.0, .08)
n = rng.standard_normal(int(.35*SR)); add(bp(n, 1500, 5000) * np.sin(np.pi*t_(.35)/.35)**2, 5.35 + F, .06)
n = rng.standard_normal(int(.45*SR)); add(bp(n, 2500, 7000) * np.sin(np.pi*t_(.45)/.45)**2, 9.65 + F, .05)
add(tick(1300, .05), 11.0 + F, .12); add(tick(1300, .05), 13.4 + F, .1)
ir_t = t_(.8); ir = rng.standard_normal((len(ir_t), 2)) * np.exp(-ir_t/.2)[:, None]; ir[:, 0] = hp(ir[:, 0], 250); ir[:, 1] = hp(ir[:, 1], 250)
wet = np.stack([fftconvolve(out[:, c], ir[:, c])[:N] for c in range(2)], 1); mix = out + wet * (0.18 / np.abs(ir).sum(0).max() * 40)
tail = np.ones(N); i0 = int((DUR - .6) * SR); tail[i0:] = np.linspace(1, 0, N - i0) ** 1.5; mix *= tail[:, None]
mix *= 10 ** (TARGET/20) / max(np.sqrt(np.mean(mix**2)), 1e-9); mix = np.tanh(mix*1.2)/1.2
pk = np.abs(mix).max(); mix *= min(1, 10**(-3.0/20)/pk)
p = pathlib.Path(__file__).resolve().parents[1] / "assets/audio/stub-mix.wav"; wavfile.write(p, SR, (mix * 32767).astype(np.int16)); print(p)

# Synthesised sound effects, made from scratch here (no third-party samples, no licence needed).
# Run from the video folder: python sfx/make_sfx.py  ->  sfx/sfx.wav (48 kHz, 16-bit)
import json, wave, numpy as np
SR = 48000; W = json.load(open('words.json')); wt = lambda i: W[i]['s']
dur = W[-1]['e'] + 2.0; out = np.zeros(int(SR * dur)); rng = np.random.default_rng(11)
def env(n, a, d): t = np.arange(n) / SR; return np.minimum(t / a, 1) * np.exp(-t / d)
def lp(x, k): return np.convolve(x, np.ones(k) / k, 'same')
def whoosh(l=0.7):
    n = int(SR * l); t = np.arange(n) / SR; x = rng.standard_normal(n)
    return (lp(x, 6) - lp(x, 60)) * np.sin(np.pi * t / l) ** 2 * .5
def pop():
    n = int(SR * .12); t = np.arange(n) / SR; f = 900 * np.exp(-t * 30) + 380
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .002, .03)
def ching():
    n = int(SR * 1.0); t = np.arange(n) / SR
    return sum(a * np.sin(2 * np.pi * f * t) for f, a in [(2093, 1), (2637, .7), (3136, .5), (4186, .3)]) * env(n, .002, .22) * .35
def thud():
    n = int(SR * .35); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 70 * t) + .3 * lp(rng.standard_normal(n), 20)) * env(n, .003, .08)
def tick():
    n = int(SR * .05); return lp(rng.standard_normal(n), 2) * env(n, .0005, .006) * .8
def click():
    n = int(SR * .08); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 1600 * t) * .5 + lp(rng.standard_normal(n), 3)) * env(n, .0005, .012) * .6
def scribble(l):
    n = int(SR * l); t = np.arange(n) / SR; x = lp(rng.standard_normal(n), 3) - lp(rng.standard_normal(n), 30)
    return x * (.5 + .5 * np.abs(np.sin(2 * np.pi * 7 * t))) * np.minimum(t / .05, 1) * np.minimum((l - t) / .05, 1) * .35
def drill(l):
    n = int(SR * l); t = np.arange(n) / SR; f = 820 + 30 * np.sin(2 * np.pi * 3 * t)
    x = sum(a * np.sin(2 * np.pi * np.cumsum(f * k) / SR) for k, a in [(1, 1), (2, .4), (3, .2)]) + .25 * (lp(rng.standard_normal(n), 2))
    return x * np.minimum(t / .15, 1) * np.minimum((l - t) / .2, 1) * .18
def riser(l):
    n = int(SR * l); t = np.arange(n) / SR; f = 220 * 2 ** (t / l * 1.5)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * (t / l) ** 1.5 * np.minimum((l - t) / .1, 1) * .25
def hum(l):
    n = int(SR * l); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 110 * t) + .5 * np.sin(2 * np.pi * 220 * t)) * np.minimum(t / .1, 1) * np.exp(-t / .5) * .3
def add(x, t, g):
    i = int(t * SR); x = x[: len(out) - i]; out[i:i + len(x)] += x * g
def printer(l):  # receipt printer buzz
    n = int(SR * l); t = np.arange(n) / SR; x = np.sign(np.sin(2 * np.pi * 95 * t)) * .3 + .4 * lp(rng.standard_normal(n), 4)
    return x * (.6 + .4 * np.sin(2 * np.pi * 14 * t)) * np.minimum(t / .03, 1) * np.minimum((l - t) / .05, 1) * .3
def shutter():  # metal shutter slam
    n = int(SR * .6); t = np.arange(n) / SR
    return (lp(rng.standard_normal(n), 3) * env(n, .001, .05) + np.sin(2 * np.pi * 180 * t) * env(n, .002, .15) * .6) * .8
# ---- cue list: entry-fee ----
for c in [7.3, 15.15, 20.15, 27.75, 32.55, 41.25, 50.7, 56.55]: add(whoosh(.8), c - .05, .9)
for k in range(12): add(tick(), k * (wt(25) - .2) / 11, .35)          # calendar flips
add(pop(), wt(25) + .05, .5)                                           # thought bubble
add(pop(), wt(27) - .2, .5); add(thud(), wt(28), .4)                   # register, drawer
add(pop(), wt(33) - .2, .5); add(pop(), wt(40) - .2, .5); add(whoosh(.5), wt(41) + .1, .35)  # phone, wallet + moth
add(thud(), wt(55), 1.0)                                               # gavel
add(whoosh(.5), wt(57) - .1, .6); add(printer(.8), wt(60) - .1, .8)    # gavel away, ticket prints
for i, c in enumerate([72, 77, 84]): add(printer(.45), wt(c) - .3, .7); add(ching() if i == 2 else click(), wt(c) + .05, .5)
add(pop(), wt(66) - .1, .45)                                           # eye icon
add(scribble(1.6), 27.95, .5)                                          # roots growing
add(riser(.8), wt(95) - .1, .8); add(whoosh(.6), wt(97) - .1, .7)      # shoots up, speed
for i in range(5): add(pop(), wt(104) - .1 + i * .07, .35)             # tickets raised
add(ching(), wt(107), .4); add(pop(), wt(113), .45)                    # same fee, equals
add(whoosh(.5), wt(118) - .1, .4); add(whoosh(.5), wt(123), .7)        # stamp in, flicked away
add(click(), wt(132), .6); add(thud(), wt(135), .35)                   # pays, gate opens
for i in range(5): add(ching(), wt(148) + i * .22, .25)                # payback coins
add(shutter(), wt(158) - .05, .9); add(click(), wt(163) + .1, .6); add(pop(), wt(165), .5)
add(pop(), wt(175), .45); add(thud(), wt(180) + .7, .6)                # QUIT? sign in, falls
add(whoosh(.4), wt(181) - .1, .5); [add(tick(), wt(183) + k * .2, .5) for k in range(3)]
add(thud(), wt(191) + .1, 1.0)                                         # PAID stamp
add(ching(), 67.0, .4)                                                 # counter back up
pk = np.max(np.abs(out)); out = out / pk * .9
with wave.open('sfx/sfx.wav', 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())
print('sfx ok', len(out) / SR)

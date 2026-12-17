# Synthesised sound effects, made from scratch here (no third-party samples, no licence needed).
# Run from the video folder: python3 sfx/make_sfx.py  ->  sfx/sfx.wav (48 kHz, 16-bit)
# Generators copied from CarsHp volvo-seatbelt; buzz() is new: the Brevenue bee's signature sound.
import json, wave, numpy as np
SR = 48000; W = json.load(open('words.json')); wt = lambda i: W[i]['s']
dur = 64.9; out = np.zeros(int(SR * dur)); rng = np.random.default_rng(7)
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
def thud(f=70):
    n = int(SR * .35); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) + .3 * lp(rng.standard_normal(n), 20)) * env(n, .003, .08)
def tick():
    n = int(SR * .05); return lp(rng.standard_normal(n), 2) * env(n, .0005, .006) * .8
def click():
    n = int(SR * .08); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 1600 * t) * .5 + lp(rng.standard_normal(n), 3)) * env(n, .0005, .012) * .6
def beep(f, l=.22):
    n = int(SR * l); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) + .25 * np.sin(4 * np.pi * f * t)) * np.minimum(t / .005, 1) * np.minimum((l - t) / .03, 1) * .35
def scribble(l):
    n = int(SR * l); t = np.arange(n) / SR; x = lp(rng.standard_normal(n), 3) - lp(rng.standard_normal(n), 30)
    return x * (.5 + .5 * np.abs(np.sin(2 * np.pi * 7 * t))) * np.minimum(t / .05, 1) * np.minimum((l - t) / .05, 1) * .35
def riser(l):
    n = int(SR * l); t = np.arange(n) / SR; f = 220 * 2 ** (t / l * 1.5)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * (t / l) ** 1.5 * np.minimum((l - t) / .1, 1) * .25
def hum(l):
    n = int(SR * l); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 110 * t) + .5 * np.sin(2 * np.pi * 220 * t)) * np.minimum(t / .1, 1) * np.exp(-t / .5) * .3
def rumble(l, f0=42, f1=42, fade=.4):
    # flat-six-ish engine note: low fundamental with uneven firing pulses
    n = int(SR * l); t = np.arange(n) / SR; f = f0 + (f1 - f0) * (t / l) ** 1.3
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) + .6 * np.sin(2 * ph) + .35 * np.sin(3 * ph + .5) + .25 * lp(rng.standard_normal(n), 40) * (1 + np.sin(3 * ph))
    return x * np.minimum(t / .15, 1) * np.minimum((l - t) / fade, 1) * .3
def screech(l):
    n = int(SR * l); t = np.arange(n) / SR; f = 1150 + 180 * np.sin(2 * np.pi * 5 * t) - 300 * t / l
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * (.6 + .4 * lp(rng.standard_normal(n), 200) * 6) + .4 * (lp(rng.standard_normal(n), 3) - lp(rng.standard_normal(n), 12))
    return np.clip(x, -1.5, 1.5) * np.minimum(t / .04, 1) * np.minimum((l - t) / .3, 1) * .16
def gravel(l):
    n = int(SR * l); t = np.arange(n) / SR; x = lp(rng.standard_normal(n), 4) * (rng.random(n) > .985) * 6 + lp(rng.standard_normal(n), 25)
    return x * np.exp(-t / (l * .5)) * .35
def beat():
    return np.concatenate([thud(55), np.zeros(int(SR * .0))])
def add(x, t, g):
    i = int(t * SR)
    if i < 0: x = x[-i:]; i = 0
    x = x[: len(out) - i]; out[i:i + len(x)] += x * g
def jet(l):  # a jet passing: filtered noise with a falling tone
    n = int(SR * l); t = np.arange(n) / SR; x = lp(rng.standard_normal(n), 3) - lp(rng.standard_normal(n), 40)
    f = 900 - 500 * t / l; tone = np.sin(2 * np.pi * np.cumsum(f) / SR) * .15
    return (x * .6 + tone) * np.sin(np.pi * t / l) ** 2 * .5
def crash():  # impact: low thud + crunch noise burst + scattered debris ticks
    n = int(SR * 1.2); t = np.arange(n) / SR; x = (lp(rng.standard_normal(n), 2) - lp(rng.standard_normal(n), 30)) * np.exp(-t / .12) * 1.2
    x += np.sin(2 * np.pi * 52 * t) * np.exp(-t / .2) * 1.2
    for k in range(10):
        i = int(SR * (.15 + rng.random() * .9)); tk = tick()[: n - i]; x[i:i + len(tk)] += tk * .6
    return x * .6
def pfft(l=.5):  # parachute opening / soft air
    n = int(SR * l); t = np.arange(n) / SR; return lp(rng.standard_normal(n), 12) * np.exp(-t / .12) * np.minimum(t / .01, 1) * .8


def buzz(l, f0=215):
    # the bee: a buzzy saw-like tone (wing beat), slight vibrato, amplitude flutter, a touch of noise
    n = int(SR * l); t = np.arange(n) / SR
    f = f0 * (1 + .025 * np.sin(2 * np.pi * 5.5 * t) + .012 * np.sin(2 * np.pi * 13 * t))
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = sum(np.sin(k * ph) / k ** 1.15 for k in range(1, 14))
    x = lp(x, 3) * (.75 + .25 * np.sin(2 * np.pi * 31 * t)) + .08 * lp(rng.standard_normal(n), 4)
    return x * .3

# bee keyframes, the same as BEEK in index.html: loudness follows how close the bee is to the middle of the frame
K0 = wt(166) + .45; DUR = 64.9
BEEK = [
  [[-.9, -300, 660], [0, 70, 640], [.4, 400, 610], [.8, 760, 600], [1.2, 1260, 570], [1.7, 1600, 540]],
  [[wt(162) - .9, -260, 900], [wt(162) - .35, -60, 880], [wt(162) + .25, 230, 760], [wt(162) + .7, 420, 800], [wt(166) - .05, 430, 790],
   [wt(166) + .35, 520, 650], [wt(166) + .7, 720, 600], [wt(166) + .95, 840, 740], [K0 + .7, 720, 880], [K0 + .95, 560, 760],
   [K0 + 1.15, 660, 600], [DUR - .05, 1250, 520], [DUR + .5, 1600, 480]]]
def crom(k, t):
    i = 0
    while i < len(k) - 2 and t > k[i + 1][0]: i += 1
    p1, p2 = k[i], k[i + 1]; p0 = k[i - 1] if i else p1; p3 = k[i + 2] if i + 2 < len(k) else p2
    u = min(max((t - p1[0]) / (p2[0] - p1[0]), 0), 1); u2, u3 = u * u, u * u * u
    return [.5 * (2 * p1[j] + (-p0[j] + p2[j]) * u + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * u2 + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * u3) for j in (1, 2)]
def bee_pass(k, g, dst=None):
    t0, t1 = max(k[0][0], 0), min(k[-1][0], dur - .01); n = int((t1 - t0) * SR)
    ts = t0 + np.arange(0, n, 480) / SR                       # position every 10 ms
    pos = np.array([crom(k, t) for t in ts]); d = np.hypot((pos[:, 0] - 540) / 540, (pos[:, 1] - 700) / 675)
    vx = np.gradient(pos[:, 0], ts)
    amp = np.interp(np.arange(n) / SR + t0, ts, 1 / (1 + 2.2 * d * d))
    shift = np.interp(np.arange(n) / SR + t0, ts, 1 + np.clip(-vx / 9000, -.06, .06) * 0)   # (doppler kept off: too wobbly)
    x = buzz(n / SR + .01)[:n] * amp * shift
    x *= np.minimum(np.arange(n) / (SR * .06), 1) * np.minimum((n - np.arange(n)) / (SR * .1), 1)
    i = int(t0 * SR); x = x[: len(dst) - i]; dst[i:i + len(x)] += x * g

# ---- cues (word indices from words.json; scene changes match TRT in index.html) ----
TRT = [wt(24) - .5, wt(37) - .55, wt(51) - .5, wt(70) - .5, wt(87) - .55, wt(103) - .5, wt(119) - .5, wt(138) - .5, wt(157) - .55]
for c in TRT: add(whoosh(1.0), c - .05, .55)
add(whoosh(1.6), K0 - .1, .5)
# the bee: start pass and end signature
# the bee goes to its own stem (sfx/bee.wav) so mix.sh can set its level separately (BEE_DB)
bee = np.zeros_like(out); bee_pass(BEEK[0], .75, bee); bee_pass(BEEK[1], 1.0, bee)
# A: coins raining, the ticket wins, empty wallet (moth), not yours, shrug
for k in range(14): add(tick(), .05 + k * .17 + rng.random() * .05, .35)
add(ching(), wt(3), .7); add(ching(), wt(5) + .05, .45)
add(pfft(.4), wt(11), .6); add(pop(), wt(13), .6)
add(scribble(.5), wt(17) - .3, .3)
for k in range(3): add(tick(), wt(17) + .1 + k * .15, .6)
add(pop(), wt(23) - .1, .5)
# B: same life, the house grows, the SUV arrives
add(pop(), wt(31), .5); add(rumble(1.4, 70, 110, .3), wt(35) - .2, .35); add(thud(80), wt(35) + .4, .45); add(rumble(1.8, 40, 46), wt(36) - .2, .4)
# C: map, magnifier, winner pin, neighbor rings
add(whoosh(.5), wt(37), .3); add(pop(), wt(39), .5); add(pop(), wt(42), .6); add(ching(), wt(44), .35)
for k in range(3): add(pop(), wt(47) + k * .12, .45)
# D: $1,000 stack, +2.4%, papers on the doorstep, years flip
for k in range(8): add(tick(), wt(53) + k * .1, .45)
add(ching(), wt(54) + .1, .5); add(pop(), wt(60), .5)
for k in range(10): add(tick(), wt(64) - .1 + k * .1, .35)
add(thud(90), wt(66) + .2, .5); add(click(), wt(67), .7); add(click(), wt(69), .7)
# E: inside the house, furniture struck out
add(whoosh(.5), wt(72), .3); add(scribble(.4), wt(80) + .1, .4); add(click(), wt(82), .6); add(scribble(.4), wt(83) + .1, .4)
# F: car, house grows, passerby, loan tags
add(rumble(2.0, 40, 48), wt(87) - .1, .4); add(rumble(1.2, 70, 110, .3), wt(88), .3); add(pop(), wt(93), .5)
for k in range(5): add(tick(), wt(90) + k * .34, .35)
add(pop(), wt(99), .6); add(pop(), wt(99) + .3, .5)
# G: thought bubble, coin crossed out, cars, tape measure
add(pop(), wt(103), .5); add(pop(), wt(104), .5); add(scribble(.4), wt(106), .4); add(thud(120), wt(106) + .4, .4)
add(rumble(1.2, 44, 46), wt(111), .3); add(scribble(.6), wt(114), .25)
for k in range(6): add(click(), wt(114) + k * .07, .3)
# H: keys up, bills stack, they topple on "broke", loan tag
for k in range(3): add(tick(), wt(119) + k * .1, .5)
for k in range(6): add(tick(), wt(124) + k * .12, .4)
add(pop(), wt(128), .5); add(crash(), wt(129) + .05, .45)
# I: question, eyes close on "nobody", spotlight dims
add(pop(), wt(144), .5); add(pop(), wt(146), .4)
for k in range(5): add(click(), wt(153) + k * .08, .45)
add(hum(1.5), wt(153) + .2, .25)
# J: seen / unseen, coins into the hidden jar
add(pop(), wt(160), .45); add(pop(), wt(162) + .1, .45)
for k in range(14): add(tick(), wt(162) + .05 + k * .11, .55)
add(ching(), wt(166), .45)
out /= np.abs(out).max() + 1e-9
with wave.open('sfx/sfx.wav', 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * .9 * 32767).astype(np.int16).tobytes())
bee /= np.abs(bee).max() + 1e-9
with wave.open('sfx/bee.wav', 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((bee * .9 * 32767).astype(np.int16).tobytes())
print('sfx', round(dur, 1), 's')

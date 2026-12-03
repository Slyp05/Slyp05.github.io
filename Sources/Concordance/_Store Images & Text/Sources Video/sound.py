"""Builds the store video's soundtrack: the gravity scale as notes, landing on the wrong value without Concordance and on
the right one with it.

Usage: python sound.py [out.wav]   (default: soundtrack.wav beside this file)

Everything is synthesized with numpy from a fixed seed, so the output is identical on every run. The score runs at 120 BPM
(a beat is 0.5 s, a bar 2 s) from 0 s, in G major, with a swung sixteenth feel. The instruments are acoustic in style: a
felt piano, a nylon guitar, an upright bass, a choir, and a small funk kit (kick, snare, hats, tambourine).

Notes play only while the character runs, one per zone edge, on the beat it crosses it: the note of the value that edge
sets (1 is G, home; -1 is the D below; 2 is B).

- Without Concordance each note is a felt piano note, damped by the next one, over a sparse E minor: upright bass,
  rimshots, one guitar strum a bar. At the first wrong value the harmony slips to A flat, so the wrong values rub
  against it, and the run ends on the soured D, left hanging.
- With Concordance the notes are the right values, legato, each doubled by one choir part that moves with the melody
  (never a stack of held voices): leaving the last zone lands home on G, and touching the flag rings a quick rising
  bell chime.

"With Concordance" starts the groove and keeps it at full strength under the window and the code cards: kick, backbeat
snare with ghost notes, swung sixteenth hats, tambourine, an upright bass and guitar strums, in four bar variations so it
does not loop. Under the Concordance run the guitar plays only its downbeats, so the melody stays clear. The end card
rings a bell per ring, then lands on a low G with a three part choir and a last bell.

The master stays clear without edge: the zones' piano and the guitar keep few harmonics, the drums keep their crack
and sizzle, the reverb is a send rather than the whole mix, and a light lookahead limiter (no saturation, no loudness
normalization) sets the true peak at -1 dBFS.
"""
import sys
import wave
import numpy as np

SR = 48000
LENGTH = 36.6
VIDEO_END = 36.0
BEAT = 0.5
BAR = 4 * BEAT
SIXTEENTH = BEAT / 4
SWING = 0.028                         # seconds the off sixteenths are pushed late

# Phrase starts, matching animatic.html: each run starts with its phrase and reaches its zone edges 1, 2, 3.5 and 4.5 s in.
PLAIN, CONCORD = 2.0, 22.0
EDGES = [2, 4, 7, 9]                  # in beats: enter flip, enter heavy, leave heavy, leave flip
WITHOUT, WITH = 0.0, 10.0                     # the two title cards
CONFLICT, ONE_LINE, FINAL = 12.0, 16.0, 30.0  # the window catching the conflict, the code cards, the end card

rng = np.random.default_rng(23)
N = int(LENGTH * SR)
dry = np.zeros((N, 2))
send = np.zeros((N, 2))               # feeds the reverb


def hz(note):
    """MIDI note number to frequency."""
    return 440.0 * 2 ** ((note - 69) / 12)


def t_axis(duration):
    return np.arange(int(duration * SR)) / SR


def place(start, sig, gain=1.0, pan=0.0, wet=0.0):
    """Adds a mono signal at a time in seconds, panned from -1 (left) to 1 (right), with `wet` of it sent to the reverb."""
    i = int(round(start * SR))
    if i >= N or i < 0:
        return
    left, right = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
    stereo = np.stack([sig * left, sig * right], axis=1) * np.sqrt(2) * gain
    end = min(N, i + len(sig))
    dry[i:end] += stereo[:end - i]
    if wet > 0:
        send[i:end] += stereo[:end - i] * wet


def at16(bar_start, sixteenth):
    """Time of a sixteenth inside a bar, the off sixteenths swung late."""
    return bar_start + sixteenth * SIXTEENTH + (SWING if sixteenth % 2 else 0.0)


def fft_filter(sig, low=None, high=None, order=4):
    """Zero-phase band limit by FFT with soft shoulders."""
    n = len(sig)
    spec = np.fft.rfft(sig, axis=0)
    f = np.fft.rfftfreq(n, 1 / SR)
    gain = np.ones_like(f)
    if high is not None:
        gain *= 1 / (1 + (f / high) ** order)
    if low is not None:
        gain *= 1 / (1 + (low / np.maximum(f, 1e-3)) ** order)
    if sig.ndim == 2:
        gain = gain[:, None]
    return np.fft.irfft(spec * gain, n, axis=0)


def noise(duration):
    return rng.standard_normal(int(duration * SR))


def gate(t, length, release):
    """1 until `length`, then a linear release to 0."""
    return np.clip((length + release - t) / release, 0, 1)


# Instruments.

def pluck(f, length, tau, tilt=2.0, top=5000, brightness=0.25, release=0.05, attack=0.006):
    """A plucked string by additive synthesis: exact pitch, a handful of harmonics rolling off steeply and fading faster
    than the fundamental, so it stays round. It rings with its natural decay `tau` until `length`, then is damped over
    `release`."""
    t = t_axis(length + release)
    sig = np.zeros_like(t)
    for k in range(1, int(min(top / f, 12)) + 1):
        sig += np.sin(2 * np.pi * f * k * t) / k ** tilt * np.exp(-t * (1 + brightness * (k - 1) ** 1.5) / tau)
    return sig * (1 - np.exp(-t / attack)) * gate(t, length, release)


def felt(note, length=2.6, release=0.08):
    """The zones' notes: a felt piano, mostly fundamental, with a soft hammer and a long, even ring."""
    f = hz(note)
    t = t_axis(length + release)
    sig = np.zeros_like(t)
    for k, amp, tau in ((1, 1.0, 2.4), (2, 0.3, 1.1), (3, 0.12, 0.6), (4, 0.05, 0.35), (5, 0.02, 0.2)):
        sig += amp * np.sin(2 * np.pi * f * k * t) * np.exp(-t / tau)
    hammer = fft_filter(noise(0.03), low=200, high=2000) * np.exp(-t_axis(0.03) / 0.008) * 0.08
    sig[:len(hammer)] += hammer
    return sig * (1 - np.exp(-t / 0.008)) * gate(t, length, release)


def guitar(note, length, release=0.04):
    """A nylon string, warm and short."""
    return pluck(hz(note), length, tau=0.9, tilt=1.4, top=7000, brightness=0.12, release=release)


def strum(notes, length, spread=0.012, release=0.05, up=False):
    """A guitar chord, its strings struck `spread` seconds apart, low to high (or high to low on an upstroke)."""
    order = list(reversed(notes)) if up else notes
    out = np.zeros(int((length + release + spread * len(notes)) * SR) + 1)
    for i, note in enumerate(order):
        sig = guitar(note, length - i * spread, release) * (0.85 if up else 1.0)
        j = int(i * spread * SR)
        out[j:j + len(sig)] += sig
    return out / np.sqrt(len(notes))


def upright(note, length, release=0.05):
    """An upright bass: a round fundamental with enough upper harmonics to read on small speakers, and a finger thump."""
    sig = pluck(hz(note), length, tau=0.9, tilt=1.15, top=3500, brightness=0.3, release=release, attack=0.003)
    t = t_axis(0.05)
    thump = np.sin(2 * np.pi * hz(note) * 2 * t) * np.exp(-t / 0.012) * 0.5
    sig[:len(thump)] += thump
    return sig


FORMANTS = [(390, 80, 1.0), (820, 110, 0.5), (2500, 160, 0.18), (3300, 200, 0.07)]   # a sung "oh": centre, width, gain


def choir(note, length, attack=0.14, release=0.45, voices=3):
    """A soft "oh" choir holding a note: a few voices with gentle vibrato, shaped by vowel formants."""
    t = t_axis(length + release)
    f0 = hz(note)
    out = np.zeros_like(t)
    for v in range(voices):
        cents = (v - (voices - 1) / 2) * 3.0
        vib = 1 + 0.0035 * np.sin(2 * np.pi * (5.0 + 0.4 * v) * t + 1.7 * v) * np.minimum(t / 0.4, 1)
        phase = 2 * np.pi * np.cumsum(f0 * 2 ** (cents / 1200) * vib) / SR
        for k in range(1, int(min(6000 / f0, 30)) + 1):
            fk = f0 * k
            shape = sum(g / (1 + ((fk - c) / w) ** 2) for c, w, g in FORMANTS) + 0.02
            out += np.sin(k * phase + v * k) * shape / k ** 0.6
    breath = fft_filter(noise(length + release), low=1800, high=6000) * 0.015
    out = out / voices + breath
    env = np.minimum(t / attack, 1) ** 2 * gate(t, length, release)
    return out * env


def bell(note, length=2.0):
    """The end card's ding: a clear bell with one short inharmonic shimmer."""
    t = t_axis(length)
    f = hz(note)
    return ((np.sin(2 * np.pi * f * t) + 0.4 * np.sin(2 * np.pi * 2.76 * f * t) * np.exp(-t / 0.3)) * np.exp(-t / 0.8)
            * np.minimum(t / 0.002, 1))


def kick():
    t = t_axis(0.32)
    body = np.sin(2 * np.pi * np.cumsum(50 + 110 * np.exp(-t / 0.025)) / SR) * np.exp(-t / 0.16)
    click = fft_filter(noise(0.32), low=2500, high=6500) * np.exp(-t / 0.004) * 0.25
    return body + click


def snare(ghost=False):
    t = t_axis(0.3)
    body = (np.sin(2 * np.pi * 190 * t) + 0.5 * np.sin(2 * np.pi * 330 * t)) * np.exp(-t / 0.045)
    wires = fft_filter(noise(0.3), low=1800, high=10000) * np.exp(-t / (0.06 if ghost else 0.13))
    return (0.6 * body + wires) * (0.18 if ghost else 1.0)


def rimshot():
    t = t_axis(0.08)
    return (np.sin(2 * np.pi * 1100 * t) * 0.5 + 0.7 * fft_filter(noise(0.08), low=2000, high=8000)) * np.exp(-t / 0.014)


def hat(open_=False):
    length = 0.35 if open_ else 0.06
    t = t_axis(length)
    return fft_filter(noise(length), low=7000, high=14000) * np.exp(-t / (0.11 if open_ else 0.013))


def tambourine():
    t = t_axis(0.18)
    jingles = np.zeros_like(t)
    for d in (0.0, 0.009, 0.019):
        i = int(d * SR)
        jingles[i:] += np.exp(-t[:len(t) - i] / 0.035)
    return fft_filter(noise(0.18), low=5000, high=13000) * jingles / 2


def shaker():
    t = t_axis(0.08)
    return fft_filter(noise(0.08), low=5500, high=12000) * np.minimum(t / 0.012, 1) * np.exp(-t / 0.022)


def splash():
    t = t_axis(1.6)
    return fft_filter(noise(1.6), low=4000, high=14000) * np.minimum(t / 0.002, 1) * np.exp(-t / 0.45)


def brush(duration):
    """A brush swept across the snare, rising into the beat that follows."""
    t = t_axis(duration)
    return fft_filter(noise(duration), low=2000, high=9000) * (t / duration) ** 2 * gate(t, duration - 0.02, 0.02)


# Chords: (bass root, guitar voicing).
G = (43, [55, 59, 62, 66, 69])        # Gmaj9
EM = (40, [52, 55, 59, 62, 66])       # Em9
C = (36, [48, 52, 55, 59, 62])        # Cmaj9
D = (38, [50, 54, 57, 60, 64])        # D9


KICKS = [(0, 3, 8, 10), (0, 8, 11), (0, 3, 8, 10, 14), (0, 6, 8)]
BASS_LINES = [
    ((0, 0, 0.32), (3, 12, 0.09), (6, 7, 0.14), (8, 0, 0.22), (11, 12, 0.09), (14, 7, 0.12)),
    ((0, 0, 0.45), (6, 7, 0.2), (8, 12, 0.15), (10, 7, 0.14), (12, 0, 0.3)),
    ((0, 0, 0.3), (3, 0, 0.1), (6, 12, 0.12), (8, 7, 0.25), (11, 7, 0.09), (14, 12, 0.12)),
    ((0, 0, 0.32), (6, 7, 0.14), (8, 0, 0.22), (10, 12, 0.1)),
]


def band(bar_start, chord, variant=0, gain=1.0, kick_on=True, upstrokes=True):
    """One bar of the groove: kick, backbeat snare, hats, tambourine, upright bass, guitar strums. The four variants change
    the kick, the bass line, the hats and the strums so the groove does not loop; variant 3 ends its bar on a snare
    fill."""
    root, voicing = chord

    def hit(s, sig, level, **kw):
        place(at16(bar_start, s), sig, level * gain, **kw)

    if kick_on:
        for s in KICKS[variant]:
            hit(s, kick(), 0.55)
    for s in (4, 12):
        hit(s, snare(), 0.3, pan=0.05, wet=0.15)
    if variant == 3:
        for i, s in enumerate((13, 14, 15)):
            hit(s, snare(), 0.08 + 0.05 * i, pan=0.05, wet=0.15)
    else:
        for s in ((7, 15) if variant % 2 == 0 else (9, 15)):
            hit(s, snare(ghost=True), 0.32, pan=0.05)
    for s in range(16):
        if s in ((6, 14) if variant == 2 else (14,)):
            hit(s, hat(open_=True), 0.05, pan=0.3)
        else:
            hit(s, hat(), 0.1 if s % 2 == 0 else 0.055, pan=0.3)
    for s in (4, 12):
        hit(s, tambourine(), 0.05, pan=-0.35, wet=0.1)
    for s, interval, length in BASS_LINES[variant]:
        hit(s, upright(root + interval, length, release=0.04), 0.42)
    # A strum on the downbeat; odd variants answer it with a lighter upstroke on the and of 2.
    hit(0, strum(voicing, BAR - 0.1, spread=0.018, release=0.2), 0.22, pan=0.3, wet=0.25)
    if upstrokes and variant % 2 == 1:
        hit(6, strum(voicing[1:], BAR * 0.6, spread=0.012, release=0.2, up=True), 0.13, pan=-0.3, wet=0.25)


def fill(start, beats=1):
    """A swung snare run into the next bar, getting louder."""
    hits = beats * 4
    for i in range(hits):
        place(start + i * SIXTEENTH + (SWING if i % 2 else 0), snare(), 0.1 + 0.2 * i / hits, pan=0.05, wet=0.1)


# The value's notes: gravity scale 1 is G4, home; -1 is D4; 2 is B4. Each zone edge plays the note of the value it sets.
NOTE = {1: 67, -1: 62, 2: 71}


# Without Concordance: the bass walks up B, D under the card while a brush rises, into the E minor of the run, so the
# run's first strum is the first chord heard.
place(WITHOUT, upright(35, 0.9, release=0.15), 0.45)
place(WITHOUT + 1.0, upright(38, 0.9, release=0.1), 0.4)
place(WITHOUT + 1.0, brush(1.0), 0.08, pan=0.1)

# The plain run: bass on 1 and the and of 2, a rimshot on 2 and 4, a shaker in eighths, one strum a bar, in E minor until
# the first wrong value. From there (leaving Heavy writes 1 where -1 belongs) the harmony slips to A flat, which the wrong
# values rub against: the G sounds odd over it, the hanging D sours (a tritone from A flat, a semitone from E flat).
AB = (44, [56, 60, 63])               # A flat
WRONG = PLAIN + EDGES[2] * BEAT
for bar in range(3):
    t0 = PLAIN + bar * BAR
    low = 44 if (t0 >= WRONG) else 40
    place(t0, upright(low, 0.7), 0.45)
    place(at16(t0, 6), upright(low - 5, 0.25), 0.35)
    place(at16(t0, 8), upright(low, 0.45), 0.38)
    for s in (4, 12):
        place(at16(t0, s), rimshot(), 0.08, pan=0.1, wet=0.15)
    for s in range(0, 16, 2):
        place(at16(t0, s), shaker(), 0.07 if s % 4 else 0.05, pan=-0.3)
    if t0 < WRONG:
        place(t0, strum(EM[1], min(BAR, WRONG - t0) - 0.05, spread=0.03, release=0.1), 0.18, pan=0.25, wet=0.3)
    place(t0, kick(), 0.3)
place(WRONG, upright(44, 0.45), 0.4)
place(WRONG, strum(AB[1], PLAIN + 3 * BAR - WRONG + 0.8, spread=0.03, release=0.6), 0.18, pan=0.25, wet=0.3)

# The run's notes: one piano note per zone edge, each damped by the next. The last one, the D of the wrong value, is left
# to ring out on its own after the band stops.
PLAIN_VALUES = [-1, 2, 1, -1]
for i, (edge, value) in enumerate(zip(EDGES, PLAIN_VALUES)):
    t = PLAIN + edge * BEAT
    last = (i + 1 == len(EDGES))
    length = 3.0 if last else (EDGES[i + 1] - edge) * BEAT - 0.04
    place(t, felt(NOTE[value], length, release=0.06), 0.55, pan=(-0.2 if value < 0 else 0.2), wet=0.3)
place(PLAIN + 3 * BAR, upright(44, 1.4, release=0.3), 0.3)

# "With Concordance": a brush and a snare run into the card, then the band and the choir land on G together.
place(WITH - 1.0, brush(0.5), 0.06, pan=0.1)
fill(WITH - BEAT)
place(WITH, splash(), 0.1, pan=-0.2, wet=0.2)
for note, pan in ((55, -0.3), (62, 0.3), (71, 0.0)):
    place(WITH, choir(note, 1.6, attack=0.05, release=0.5), 0.13, pan=pan, wet=0.4)
band(WITH, G, 0)

# The window catching the conflict, then the code cards.
band(CONFLICT, EM, 0)
band(CONFLICT + BAR, C, 2)
band(ONE_LINE, G, 1)
band(ONE_LINE + BAR, EM, 3)

# The build into the Concordance run: C then D, kick on every beat, a snare run, a piano sweep up the D chord.
BUILD = ONE_LINE + 2 * BAR
band(BUILD, C, 0, 0.85, kick_on=False)
for b in range(4):
    place(BUILD + b * BEAT, kick(), 0.5)
place(BUILD + 2 * BEAT, strum(D[1], BEAT * 2 - 0.1, spread=0.012), 0.16, pan=-0.3, wet=0.2)
for i, note in enumerate((62, 66, 69, 72, 74, 78, 81)):
    place(BUILD + 2 * BEAT + i * BEAT * 2 / 7, felt(note, 0.8, release=0.15), 0.12, pan=-0.4 + i * 0.12, wet=0.4)
fill(CONCORD - BEAT)

# The Concordance run: the band under it, a chord a bar (G, E minor, C, then G), running on into the end card; the
# guitar on the downbeats only. Each zone edge plays the right value's note, legato, the piano doubled by one choir part
# that moves with it (one voice at a time, never a stack); landing home on G adds the D under it.
for i, chord in enumerate((G, EM, C, G)):
    band(CONCORD + i * BAR, chord, i, upstrokes=False)
# Touching the flag: a quick rising bell chime up the G chord, the run resolved.
FLAG = CONCORD + 11 * BEAT
for i, note in enumerate((74, 79, 83, 86)):
    place(FLAG + i * SIXTEENTH / 2, bell(note, 1.8), 0.16 + 0.03 * i, pan=-0.3 + 0.2 * i, wet=0.4)
CONCORD_VALUES = [-1, 2, -1, 1]
for i, (edge, value) in enumerate(zip(EDGES, CONCORD_VALUES)):
    t = CONCORD + edge * BEAT
    last = (i + 1 == len(EDGES))
    length = 2.2 if last else (EDGES[i + 1] - edge) * BEAT
    pan = -0.15 if value < 0 else 0.15
    place(t, felt(NOTE[value], length, release=(0.6 if last else 0.12)), 0.6, pan=pan, wet=0.35)
    place(t, choir(NOTE[value], length - 0.05, attack=0.06, release=(0.9 if last else 0.25)), 0.24, pan=-pan, wet=0.45)
place(CONCORD + EDGES[-1] * BEAT, choir(NOTE[-1], 2.15, attack=0.1, release=0.9), 0.16, pan=0.3, wet=0.45)

# End card: a bell per ring (G, B, D), then a kick, a low G in the bass and the piano, a three part choir on G and a
# last high bell, ringing out.
place(FINAL, splash(), 0.08, pan=0.2, wet=0.2)
for i, note in enumerate((79, 83, 86)):
    place(FINAL + i * 0.25, bell(note, 2.5), 0.22, pan=(-0.4, 0.0, 0.4)[i], wet=0.4)
LAND = FINAL + 1.0
place(LAND, kick(), 0.55)
place(LAND, splash(), 0.11, pan=-0.2, wet=0.3)
place(LAND, upright(31, 3.5, release=1.0), 0.5)
place(LAND, felt(55, 3.5, release=1.0), 0.4, wet=0.4)
for note, pan in ((55, -0.3), (62, 0.3), (71, 0.0)):
    place(LAND, choir(note, 3.4, attack=0.25, release=1.4), 0.15, pan=pan, wet=0.5)
place(LAND, bell(91, 3.0), 0.15, pan=0.2, wet=0.5)


# Mix.

def reverb(sig, seconds=2.0):
    """A plate-like tail from decaying noise, 18 ms pre-delay, bright up to 10 kHz, nothing below 200 Hz."""
    n = int(seconds * SR)
    t = np.arange(n) / SR
    ir = rng.standard_normal((n, 2)) * np.exp(-t / (seconds / 6.9))[:, None]
    ir = fft_filter(ir, low=200, high=10000)
    ir /= np.sqrt((ir ** 2).sum(axis=0))
    ir = np.concatenate([np.zeros((int(0.018 * SR), 2)), ir])
    size = 1 << int(np.ceil(np.log2(len(sig) + len(ir))))
    return np.fft.irfft(np.fft.rfft(sig, size, axis=0) * np.fft.rfft(ir, size, axis=0), size, axis=0)[:len(sig)]


def true_peak(sig):
    """Peak of the signal oversampled 4 times, as a loudness meter reads it."""
    n = len(sig)
    spec = np.fft.rfft(sig, axis=0)
    up = np.fft.irfft(spec, 4 * n, axis=0) * 4
    return np.max(np.abs(up))


def limit(sig, ceiling, lookahead=0.004, release=0.12):
    """A transparent lookahead peak limiter: gain falls before a peak arrives and recovers slowly, so nothing clips."""
    la = int(lookahead * SR)
    peak = np.max(np.abs(sig), axis=1)
    need = np.minimum(1.0, ceiling / np.maximum(peak, 1e-9))
    padded = np.concatenate([need, np.ones(la)])
    ahead = np.lib.stride_tricks.sliding_window_view(padded, la + 1).min(axis=1)[:len(sig)]
    coef = np.exp(-1 / (release * SR))
    gain = np.empty_like(ahead)
    g = 1.0
    for i, a in enumerate(ahead):
        g = a if a < g else a + (g - a) * coef
        gain[i] = g
    kernel = np.ones(la) / la
    gain = np.minimum(np.convolve(gain, kernel, mode='same'), ahead)
    return sig * gain[:, None]


mix = dry + reverb(send, 2.0) * 0.6
# A gentle tilt: 4 dB less mud around 250 Hz, 3 dB more presence around 2 kHz, 1.5 dB more air above 8 kHz.
spec = np.fft.rfft(mix, axis=0)
f = np.fft.rfftfreq(len(mix), 1 / SR)
mud = 1 / (1 + ((f - 250) / 200) ** 2)
presence = 1 / (1 + ((f - 2000) / 1200) ** 2)
air = 1 / (1 + (8000 / np.maximum(f, 1)) ** 2)
spec *= (10 ** ((-4 * mud + 3 * presence + 1.5 * air) / 20))[:, None]
mix = np.fft.irfft(spec, len(mix), axis=0)
# The low end in mono, so the bass and the kick sit in the centre on every speaker.
low = fft_filter(mix, high=120)
mix = mix - low + low.mean(axis=1, keepdims=True)
fade = np.clip((VIDEO_END - np.arange(N) / SR) / 2.5, 0, 1)
mix *= fade[:, None]

CEILING = 10 ** (-1.0 / 20)           # -1 dBFS true peak
mix *= 10 ** (-15.5 / 20) / np.sqrt(np.mean(mix ** 2))
mix = limit(mix, CEILING * 0.94)
mix *= CEILING / true_peak(mix)

out = sys.argv[1] if len(sys.argv) > 1 else __file__.rsplit('\\', 1)[0].rsplit('/', 1)[0] + '/soundtrack.wav'
pcm = np.round(np.clip(mix, -1, 1) * 32767).astype(np.int16)
with wave.open(out, 'wb') as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(pcm.tobytes())
print('wrote', out, f'{LENGTH:.1f} s')

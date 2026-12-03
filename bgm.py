"""Original background music, made in code (no licensing issues).

python3 bgm.py out.wav seconds [seed]
A clean, modern beat: soft kick, claps, hats, warm chord pad, sub bass, light pluck melody.
The seed changes key, tempo, chords and groove so each reel sounds a little different.
"""
import sys, numpy as np, soundfile as sf

SR = 44100

def env(n, a=0.005, r=0.2):
    t = np.arange(n) / SR
    e = np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / r)
    return e

def kick(n):
    t = np.arange(n) / SR
    f = 50 + 90 * np.exp(-t * 30)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 7)

def noise_hit(n, decay, rng, hp=True):
    x = rng.standard_normal(n)
    if hp:
        x = np.diff(np.concatenate([[0], x]))
    return x * np.exp(-np.arange(n) / SR * decay)

def saw(f, n, detune=0.0):
    t = np.arange(n) / SR
    out = 0
    for d in (-detune, 0, detune):
        ph = (t * f * (1 + d)) % 1
        out = out + (2 * ph - 1)
    return out / 3

def lowpass(x, cut):
    a = np.exp(-2 * np.pi * cut / SR)
    y = np.empty_like(x); s = 0.0
    for i in range(len(x)):  # one pole, run twice for 12 dB
        s = (1 - a) * x[i] + a * s; y[i] = s
    z = np.empty_like(y); s = 0.0
    for i in range(len(y)):
        s = (1 - a) * y[i] + a * s; z[i] = s
    return z

def note(m):
    return 440 * 2 ** ((m - 69) / 12)

PROGS = [[0, 5, 3, 4], [0, 3, 5, 4], [5, 3, 0, 4], [0, 4, 5, 3]]  # scale degrees (minor)
MINOR = [0, 2, 3, 5, 7, 8, 10]

STYLES = {
    # name: (bpm choices, four on the floor, clap, hat density, pad cutoff, lead amount, drum level)
    "lofi":      ([82, 86, 90], False, 0.25, 0.5, 700, 0.22, 0.75),
    "house":     ([120, 122, 124], True, 0.30, 1.0, 1400, 0.15, 0.9),
    "pop":       ([100, 104, 110], False, 0.35, 0.8, 1000, 0.20, 0.9),
    "cinematic": ([70, 76], False, 0.0, 0.0, 1800, 0.12, 0.6),
    "trap":      ([140, 145], False, 0.40, 1.0, 900, 0.18, 0.95),
}

def make(seconds, seed=0, style=None):
    rng = np.random.default_rng(seed)
    names = list(STYLES)
    style = style or names[seed % len(names)]
    bpms, four, clap_amt, hat_d, cut, lead_amt, drum_lvl = STYLES[style]
    bpm = rng.choice(bpms)
    root = 45 + int(rng.integers(0, 7))  # A2..D#3
    prog = PROGS[seed % len(PROGS)]
    beat = 60 / bpm; bar = beat * 4
    n = int((seconds + 1) * SR)
    drums = np.zeros(n); pad = np.zeros(n); bass = np.zeros(n); lead = np.zeros(n); duck = np.ones(n)
    kn = int(0.45 * SR)
    k = kick(kn)
    b = 0
    while b * bar < seconds + 1:
        deg = prog[b % 4]
        chord_root = root + MINOR[deg % 7]
        st = int(b * bar * SR); ln = min(int(bar * SR), n - st)
        if ln <= 0:
            break
        # pad: minor/major triad from scale, lowpassed saws
        tones = [chord_root + 12, chord_root + 12 + (MINOR[(deg + 2) % 7] - MINOR[deg % 7]) % 12, chord_root + 12 + (MINOR[(deg + 4) % 7] - MINOR[deg % 7]) % 12]
        p = sum(saw(note(m), ln, 0.004) for m in tones) / 3
        p *= np.minimum(1, np.arange(ln) / (0.08 * SR)) * np.minimum(1, (ln - np.arange(ln)) / (0.08 * SR))
        pad[st:st + ln] += p
        # bass: root on 1 and the and of 3
        for off in (0, 2.5):
            bs = st + int(off * beat * SR); bl = min(int(beat * 1.3 * SR), n - bs)
            if bl > 0:
                t = np.arange(bl) / SR
                bass[bs:bs + bl] += np.sin(2 * np.pi * note(chord_root - 12) * t) * env(bl, 0.01, 0.5)
        # pluck melody: 8th notes from chord tones, sparse
        for s in range(8):
            if rng.random() < 0.45:
                ms = st + int(s * beat / 2 * SR); ml = min(int(0.3 * SR), n - ms)
                if ml > 0:
                    m = tones[int(rng.integers(0, 3))] + 12
                    t = np.arange(ml) / SR
                    lead[ms:ms + ml] += (np.sin(2 * np.pi * note(m) * t) + 0.3 * np.sin(4 * np.pi * note(m) * t)) * env(ml, 0.003, 0.09)
        # drums
        for q in range(4):
            qs = st + int(q * beat * SR)
            if qs >= n:
                break
            kick_here = four or q in (0, 2) or style == "trap" and q == 0
            if style == "trap" and q == 2 and rng.random() < 0.5:
                kick_here = False
            if style == "cinematic":
                kick_here = q == 0 and b % 2 == 1
            if kick_here:
                kl = min(kn, n - qs); drums[qs:qs + kl] += k[:kl]
            dl = min(int(beat * 0.9 * SR), n - qs)
            duck[qs:qs + dl] = np.minimum(duck[qs:qs + dl], 0.35 + 0.65 * np.minimum(1, np.arange(dl) / (beat * 0.6 * SR)))
            if clap_amt and (q in (1, 3) if style != "trap" else q == 2):
                cl = min(int(0.25 * SR), n - qs); drums[qs:qs + cl] += clap_amt * noise_hit(cl, 22, rng)
            if not hat_d:
                continue
            hats = (0.5,) if hat_d < 0.8 else ((0, 0.25, 0.5, 0.75) if style == "trap" else (0.5, 0.75) if rng.random() < 0.3 else (0.5,))
            for h in hats:
                hs = qs + int(h * beat * SR); hl = min(int(0.05 * SR), n - hs)
                if hl > 0:
                    drums[hs:hs + hl] += 0.12 * noise_hit(hl, 90, rng)
        b += 1
    pad = lowpass(pad, cut) * (duck if drum_lvl > 0.7 else 1)
    drums *= drum_lvl
    bass = bass * duck
    mix = 0.9 * drums + 0.5 * pad + 0.55 * bass + lead_amt * lead
    # intro: first bar without drums feels like a lift; fade in/out
    fade_in = np.minimum(1, np.arange(n) / (0.4 * SR)); fade_out = np.clip((seconds + 0.6 - np.arange(n) / SR) / 1.2, 0, 1)
    mix *= fade_in * fade_out
    mix = np.tanh(mix * 1.2) / np.tanh(1.2)
    mix /= max(1e-6, np.abs(mix).max()) / 0.9
    st = np.stack([mix, np.roll(mix, int(0.012 * SR)) * 0.96], axis=1)  # slight width
    return st[: int(seconds * SR)]

if __name__ == "__main__":
    out, secs = sys.argv[1], float(sys.argv[2]); seed = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    sf.write(out, make(secs, seed, sys.argv[4] if len(sys.argv) > 4 else None), SR)

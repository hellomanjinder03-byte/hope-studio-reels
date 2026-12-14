"""XAU Explained motion graphics reels (1080x1920, 30 fps): animated gold charts, timers, quiz formats.

Runs on the scheduled task's machine (not the 1 GB workbench):
    python3 explainer/goldreel.py spec.json out.mp4

Formats ("format" in the spec):
  buysell   "Buy or Sell? You have 5 seconds" on a gold chart, countdown, "comment BUY or SELL"
  counter   a big number that counts up (shock stat), with a short explanation underneath
  concept   a named pattern drawn on the chart step by step with labels (liquidity sweep, double top ...)
Each spec also has "lines": voice lines [{"t": start_seconds, "vo": "..."}] and optional "lang" ("en" or "hi").
"""
import json, math, os, random, subprocess, sys, importlib.util
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
W, H, FPS = 1080, 1920, 30
SAFE_TOP, SAFE_BOTTOM, SAFE_RIGHT = 270, 1480, 930
GOLD = (226, 178, 52)
GREEN = (34, 214, 120)
RED = (238, 64, 80)
WHITE = (245, 245, 247)
GREY = (120, 124, 136)
BG = (8, 9, 11)
FONT = os.path.join(HERE, "fonts")
HANDLES = {"en": "@xauexplained", "hi": "@xauexplainedhindi"}
VOICE = {"en": {"voice": "bm_george:0.5+bm_fable:0.5", "lang": "en-gb", "speed": 1.08},
         "hi": {"voice": "hm_omega", "lang": "hi", "speed": 1.05}}


def font(kind, size):
    f = ImageFont.truetype(os.path.join(FONT, "Anton.ttf" if kind == "anton" else "Inter.ttf"), size)
    if kind != "anton":
        try:
            f.set_variation_by_name({"black": "Black", "bold": "Bold", "semi": "SemiBold"}.get(kind, "Bold"))
        except Exception:
            pass
    return f


def ease_out_back(x):
    c1, c3 = 1.70158, 2.70158
    x = min(1.0, max(0.0, x))
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


def ease(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


# ------------------------------------------------------------------ candles
def gen_candles(n=46, seed=7, shape="sweep", start=100.0):
    """Realistic looking OHLC. shape: sweep (sell off into a long lower wick), uptrend, downtrend, range,
    double_top. Prices are relative (no real price levels are claimed)."""
    rnd = random.Random(seed)
    out, p = [], start
    for i in range(n):
        f = i / max(1, n - 1)
        if shape == "uptrend":
            drift = 0.35
        elif shape == "downtrend":
            drift = -0.35
        elif shape == "range":
            drift = 0.6 * math.sin(i / 4.0)
        elif shape == "double_top":
            drift = 0.55 if f < 0.3 else (-0.5 if f < 0.45 else (0.5 if f < 0.65 else -0.6))
        else:  # sweep: rally, then a sell off, then a sharp wick below the lows
            drift = 0.3 if f < 0.45 else -0.45
        o = p
        c = o + drift + rnd.gauss(0, 0.75)
        hi = max(o, c) + abs(rnd.gauss(0, 0.45))
        lo = min(o, c) - abs(rnd.gauss(0, 0.45))
        out.append([o, hi, lo, c]); p = c
    if shape == "sweep":  # last candle: long lower wick (stop hunt), closes back up
        o = out[-1][3]
        lo = min(x[2] for x in out[-12:]) - 2.2
        c = o + 0.9
        out.append([o, c + 0.3, lo, c])
    return out


class Chart:
    def __init__(self, candles, box):
        self.c = candles
        self.x0, self.y0, self.x1, self.y1 = box
        lo = min(x[2] for x in candles); hi = max(x[1] for x in candles)
        pad = (hi - lo) * 0.08
        self.lo, self.hi = lo - pad, hi + pad
        self.step = (self.x1 - self.x0) / len(candles)
        self.bw = max(6, int(self.step * 0.62))

    def y(self, p):
        return self.y1 - (p - self.lo) / (self.hi - self.lo) * (self.y1 - self.y0)

    def x(self, i):
        return self.x0 + self.step * (i + 0.5)

    def draw(self, d, k, grid=True):
        """k = number of candles visible (float; the last one grows)."""
        if grid:
            for g in range(5):
                yy = self.y0 + (self.y1 - self.y0) * g / 4
                d.line([(self.x0, yy), (self.x1, yy)], fill=(255, 255, 255, 14), width=2)
        n = int(k)
        part = k - n
        for i in range(min(len(self.c), n + 1)):
            o, hi, lo, c = self.c[i]
            frac = 1.0 if i < n else part
            if frac <= 0:
                break
            c2 = o + (c - o) * frac
            hi2 = max(o, c2) + (hi - max(o, c)) * frac
            lo2 = min(o, c2) - (min(o, c) - lo) * frac
            col = GREEN if c2 >= o else RED
            xc = self.x(i)
            d.line([(xc, self.y(hi2)), (xc, self.y(lo2))], fill=col + (255,), width=3)
            yt, yb = self.y(max(o, c2)), self.y(min(o, c2))
            if yb - yt < 3:
                yb = yt + 3
            d.rectangle([xc - self.bw / 2, yt, xc + self.bw / 2, yb], fill=col + (255,))

    def last_point(self):
        return self.x(len(self.c) - 1), self.y(self.c[-1][3])


# ------------------------------------------------------------------ text layers
def text_img(parts, f, maxw=None, shadow=True):
    """parts: [(text, rgb)] on one line. Returns an RGBA image."""
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    sp = tmp.textlength(" ", font=f)
    widths = [tmp.textlength(t, font=f) for t, _ in parts]
    w = int(sum(widths) + sp * (len(parts) - 1)) + 20
    asc, desc = f.getmetrics()
    h = asc + desc + 20
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x = 10
    for (t, col), tw in zip(parts, widths):
        if shadow:
            d.text((x + 3, 13), t, font=f, fill=(0, 0, 0, 170))
        d.text((x, 10), t, font=f, fill=col + (255,))
        x += tw + sp
    return im


def paste_center(base, im, cx, cy, scale=1.0, alpha=1.0):
    if scale <= 0.01 or alpha <= 0.01:
        return
    if abs(scale - 1) > 0.01:
        im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.BICUBIC)
    if alpha < 0.999:
        a = im.getchannel("A").point(lambda v: int(v * alpha))
        im = im.copy(); im.putalpha(a)
    base.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))


def ring_img(progress, number, label="SECONDS", r=104, col=RED):
    s = 2
    size = (r * 2 + 60) * s
    im = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = size / 2
    d.ellipse([c - r * s - 30 * s / 2, c - r * s - 30 * s / 2, c + r * s + 30 * s / 2, c + r * s + 30 * s / 2],
              fill=(0, 0, 0, 170))
    d.arc([c - r * s, c - r * s, c + r * s, c + r * s], 0, 360, fill=(255, 255, 255, 40), width=12 * s)
    d.arc([c - r * s, c - r * s, c + r * s, c + r * s], -90, -90 + 360 * progress, fill=col + (255,), width=12 * s)
    im = im.resize((size // s, size // s), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    fn, fl = font("anton", 118), font("bold", 22)
    t = str(number)
    tw = d.textlength(t, font=fn)
    d.text((im.width / 2 - tw / 2, im.height / 2 - 92), t, font=fn, fill=WHITE + (255,))
    lw = d.textlength(label, font=fl)
    d.text((im.width / 2 - lw / 2, im.height / 2 + 44), label, font=fl, fill=GREY + (255,))
    return im


def arrow_layer(x, y, up=True, length=120):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    col = GREEN if up else RED
    ang = -math.radians(38) if up else math.radians(38)
    x2, y2 = x + length * math.cos(ang), y + length * math.sin(ang)
    d.line([(x, y), (x2, y2)], fill=col + (255,), width=12)
    for da in (math.radians(150), -math.radians(150)):
        a2 = ang + da
        d.line([(x2, y2), (x2 + 42 * math.cos(a2), y2 + 42 * math.sin(a2))], fill=col + (255,), width=12)
    glow = im.filter(ImageFilter.GaussianBlur(14))
    out = Image.alpha_composite(glow, im)
    return out


def background():
    im = Image.new("RGB", (W, H), BG)
    g = Image.new("L", (W, H), 0)
    ImageDraw.Draw(g).ellipse([W * 0.05, H * 0.28, W * 0.95, H * 0.72], fill=255)
    g = g.filter(ImageFilter.GaussianBlur(160)).point(lambda v: int(v * 0.16))
    im = Image.composite(Image.new("RGB", (W, H), (60, 46, 12)), im, g)
    return im.convert("RGBA")


def caption_img(words, active, lang):
    f = font("bold", 50)
    parts = [(w, GOLD if i == active else WHITE) for i, w in enumerate(words)]
    return text_img(parts, f)


# ------------------------------------------------------------------ audio
def make_voice(lines, lang, tmp):
    import newsreel
    import soundfile as sf
    cfg = VOICE[lang]
    newsreel.VOICES["_gold"] = {"engine": "kokoro", **cfg}
    out = []
    for i, ln in enumerate(lines):
        p = f"{tmp}/gv_{i}.wav"
        dur = newsreel._say("_gold", newsreel._clean(ln["vo"]), p)
        out.append((ln["t"], p, dur, ln.get("cap") or ln["vo"]))
    return out


def word_track(voice):
    """[(start, end, words, active_index)] chunks of up to 4 words, one entry per spoken word."""
    track = []
    for t0, _, dur, text in voice:
        words = [w for w in text.replace("*", "").split() if w]
        weights = [len(w) + 2 for w in words]
        tot = sum(weights); t = t0 + 0.05
        chunks = [words[i:i + 4] for i in range(0, len(words), 4)]
        k = 0
        for ch in chunks:
            for j, w in enumerate(ch):
                d = dur * weights[k] / tot; k += 1
                track.append((t, t + d, ch, j)); t += d
    return track


def mix_audio(voice, ticks, total, tmp, seed=3):
    import soundfile as sf
    sr = 24000
    mix = np.zeros(int(total * sr) + sr)
    for t0, p, dur, _ in voice:
        a, r = sf.read(p, dtype="float32")
        if r != sr:
            a = np.interp(np.linspace(0, len(a), int(len(a) * sr / r), endpoint=False), np.arange(len(a)), a)
        s = int(t0 * sr); mix[s:s + len(a)] += a[: len(mix) - s]
    tick = np.sin(2 * np.pi * 1500 * np.arange(int(0.05 * sr)) / sr) * np.exp(-np.arange(int(0.05 * sr)) / (0.008 * sr))
    for t in ticks:
        s = int(t * sr); mix[s:s + len(tick)] += 0.35 * tick[: len(mix) - s]
    mix = mix[: int(total * sr)]
    vp = f"{tmp}/gold_voice.wav"; sf.write(vp, mix / max(1e-6, np.abs(mix).max()) * 0.95, sr)
    import newsreel
    sys.path.insert(0, newsreel.T)
    import bgm, importlib
    importlib.reload(bgm)
    mus = bgm.make(total + 1, seed)
    mp = f"{tmp}/gold_music.wav"; sf.write(mp, mus, bgm.SR)
    return vp, mp


# ------------------------------------------------------------------ formats
def render_buysell(spec, frame_cb):
    lang = spec.get("lang", "en")
    candles = gen_candles(spec.get("n", 44), spec.get("seed", 7), spec.get("shape", "sweep"))
    chart = Chart(candles, (70, 560, 800, 1190))
    title = text_img([("BUY", GREEN), ("or", WHITE), ("SELL?", RED)], font("anton", 150))
    chip = text_img([(f"{spec.get('pair', 'XAUUSD')}  ·  {spec.get('tf', '15M')}", GREY)], font("bold", 30), shadow=False)
    wm = text_img([(HANDLES[lang], (170, 172, 180))], font("bold", 28), shadow=False)
    cmt_word = "Comment karo" if lang == "hi" else "Comment"
    cta1 = text_img([(cmt_word, WHITE)], font("anton", 96))
    pill_b = pill("BUY", GREEN); pill_s = pill("SELL", RED)
    T_DRAW0, T_DRAW1 = 0.45, 4.3
    T_CD0 = T_DRAW1 + 0.1
    T_CTA = T_CD0 + 5.0
    total = spec.get("duration", T_CTA + 3.6)
    lx, ly = chart.last_point()
    arr_up = arrow_layer(lx + 18, ly, True); arr_dn = arrow_layer(lx + 18, ly, False)
    bg = background()

    def frame(t):
        im = bg.copy()
        paste_center(im, wm, W / 2, SAFE_TOP + 4)
        paste_center(im, chip, W / 2, SAFE_TOP + 52, alpha=ease((t - 0.2) / 0.4))
        paste_center(im, title, W / 2, 430, scale=0.6 + 0.4 * ease_out_back((t - 0.05) / 0.4), alpha=ease(t / 0.2))
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        k = len(candles) * ease((t - T_DRAW0) / (T_DRAW1 - T_DRAW0)) if t > T_DRAW0 else 0
        chart.draw(ImageDraw.Draw(layer), k)
        im.alpha_composite(layer)
        if t >= T_DRAW1:
            pulse = 0.65 + 0.35 * math.sin((t - T_DRAW1) * 6)
            a_in = ease((t - T_DRAW1) / 0.35)
            for arr in (arr_up, arr_dn):
                a = arr if a_in * pulse > 0.99 else _fade(arr, a_in * pulse)
                im.alpha_composite(a)
        if T_CD0 <= t < T_CTA:
            el = t - T_CD0
            num = 5 - int(el)
            prog = 1 - (el % 1.0)
            r = ring_img(prog, num, "SECOND" if lang == "en" and num == 1 else ("SECONDS" if lang == "en" else "SECONDS"))
            paste_center(im, r, W / 2, 1060, scale=0.85 + 0.15 * ease_out_back((el % 1.0) / 0.25))
        if t >= T_CTA:
            e = t - T_CTA
            paste_center(im, cta1, W / 2, 1010, scale=0.7 + 0.3 * ease_out_back(e / 0.35), alpha=ease(e / 0.2))
            paste_center(im, pill_b, W / 2 - 150, 1150, scale=ease_out_back((e - 0.15) / 0.35))
            paste_center(im, pill_s, W / 2 + 150, 1150, scale=ease_out_back((e - 0.3) / 0.35))
        return im

    ticks = [T_CD0 + i for i in range(5)]
    return frame, total, ticks


def pill(txt, col):
    f = font("anton", 78)
    d = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    tw = d.textlength(txt, font=f)
    im = Image.new("RGBA", (int(tw + 90), 130), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, im.width - 1, 129], radius=65, fill=col + (255,))
    d.text(((im.width - tw) / 2, 14), txt, font=f, fill=(10, 10, 12, 255))
    return im


def _fade(im, a):
    out = im.copy()
    out.putalpha(im.getchannel("A").point(lambda v: int(v * max(0, min(1, a)))))
    return out


FORMATS = {"buysell": render_buysell}


def render(spec, out, tmp="/tmp/goldreel"):
    os.makedirs(tmp, exist_ok=True)
    lang = spec.get("lang", "en")
    import newsreel
    newsreel.tts_setup(background=False)
    voice = make_voice(spec["lines"], lang, tmp)
    track = word_track(voice)
    frame, total, ticks = FORMATS[spec["format"]](spec, None)
    cap_cache = {}
    FF = newsreel.ffmpeg()
    vid = f"{tmp}/gold_video.mp4"
    p = subprocess.Popen([FF, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                          "-pix_fmt", "yuv420p", vid], stdin=subprocess.PIPE)
    for k in range(int(total * FPS)):
        t = k / FPS
        im = frame(t)
        cur = next(((ws, a) for s, e, ws, a in track if s <= t < e), None)
        if cur:
            key = (" ".join(cur[0]), cur[1])
            if key not in cap_cache:
                cap_cache[key] = caption_img(cur[0], cur[1], lang)
            paste_center(im, cap_cache[key], W / 2, 1385)
        p.stdin.write(im.convert("RGB").tobytes())
    p.stdin.close(); p.wait()
    vp, mp = mix_audio(voice, ticks, total, tmp)
    newsreel.sh([FF, "-y", "-loglevel", "error", "-i", vid, "-i", vp, "-i", mp, "-filter_complex",
                 f"[2:a]volume=0.12,afade=t=out:st={total - 1.0:.2f}:d=1.0[m];[1:a]volume=1.0[v];"
                 f"[v][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]",
                 "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{total:.2f}",
                 "-movflags", "+faststart", out], timeout=600)
    print("REEL", out, round(total, 1), "s")
    return out


if __name__ == "__main__":
    spec = json.load(open(sys.argv[1]))
    render(spec, os.path.abspath(sys.argv[2]))

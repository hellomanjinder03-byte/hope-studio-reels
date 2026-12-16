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


def file_voice(files, lines, tmp):
    """Use one audio file per line (mp3 or wav). Paths are relative to this folder."""
    import soundfile as sf
    import newsreel
    here = os.path.dirname(os.path.abspath(__file__))
    out = []
    for i, (f, ln) in enumerate(zip(files, lines)):
        src = f if os.path.isabs(f) else os.path.join(here, f)
        wav = f"{tmp}/fv_{i}.wav"
        newsreel.sh([newsreel.ffmpeg(), "-y", "-loglevel", "error", "-i", src, "-ar", "24000", "-ac", "1", wav])
        out.append((ln["t"], wav, sf.info(wav).duration, ln.get("cap") or ln["vo"]))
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


def mix_audio(voice, ticks, total, tmp, seed=3, name=None):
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
    # owner, 16 Dec 2026: ElevenLabs music, a different track per reel (library in media/music, picked by reel name;
    # the English and Hindi versions of one reel share a track). Falls back to the local generator if missing.
    mdir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "media", "music")
    lib = sorted(f for f in os.listdir(mdir) if f.endswith(".mp3")) if os.path.isdir(mdir) else []
    mp = f"{tmp}/gold_music.wav"
    if lib:
        import zlib, re as _re
        base = _re.sub(r"_(en|hi)$", "", (name or "reel"))
        trk = os.path.join(mdir, lib[zlib.crc32(base.encode()) % len(lib)])
        newsreel.sh([newsreel.ffmpeg(), "-y", "-loglevel", "error", "-stream_loop", "-1", "-i", trk, "-t", f"{total + 1:.2f}",
                     "-ar", "44100", "-ac", "2", mp], timeout=120)
        print("MUSIC", os.path.basename(trk))
        return vp, mp
    import bgm, importlib
    importlib.reload(bgm)
    mus = bgm.make(total + 1, seed)
    sf.write(mp, mus, bgm.SR)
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
    lines = spec.get("lines") or [{"t": 0, "vo": b["vo"], "cap": b.get("cap")} for b in spec["beats"]]
    if spec.get("voice_files"):  # prerecorded lines (e.g. Microsoft Hindi voice made in the workbench)
        voice = file_voice(spec["voice_files"], lines, tmp)
    else:
        voice = make_voice(lines, lang, tmp)
    if spec["format"] in ("lesson", "story", "explain"):
        if spec["format"] == "story":
            import story
            frame, total, ticks = story.render_story(spec, voice)
        elif spec["format"] == "explain":
            import explain
            frame, total, ticks = explain.render_explain(spec, voice)
        else:
            frame, total, ticks = render_lesson(spec, voice)
        # place each voice line at its beat start
        t, fixed = 0.25, []
        for b, (_, pth, dur, cap) in zip(spec["beats"], voice):
            fixed.append((t, pth, dur, cap)); t += dur + b.get("hold", 0.35)
        voice = fixed
    else:
        frame, total, ticks = FORMATS[spec["format"]](spec, None)
    track = word_track(voice)
    cap_cache = {}
    FF = newsreel.ffmpeg()
    vid = f"{tmp}/gold_video.mp4"
    p = subprocess.Popen([FF, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                          "-pix_fmt", "yuv420p", vid], stdin=subprocess.PIPE)
    for k in range(int(total * FPS)):
        t = k / FPS
        im = frame(t)
        cur = next(((ws, a) for s, e, ws, a in track if s <= t < e), None) if spec["format"] != "explain" else None
        if cur:
            key = (" ".join(cur[0]), cur[1])
            if key not in cap_cache:
                cap_cache[key] = caption_img(cur[0], cur[1], lang)
                if spec["format"] == "story":  # dark backing so captions read over the character
                    ci = cap_cache[key]
                    bk = Image.new("RGBA", (ci.width + 40, ci.height + 16), (0, 0, 0, 0))
                    ImageDraw.Draw(bk).rounded_rectangle([0, 0, bk.width - 1, bk.height - 1], radius=22, fill=(10, 10, 14, 200))
                    bk.alpha_composite(ci, (20, 8)); cap_cache[key] = bk
            paste_center(im, cap_cache[key], W / 2, 1385)
        p.stdin.write(im.convert("RGB").tobytes())
    p.stdin.close(); p.wait()
    vp, mp = mix_audio(voice, ticks, total, tmp, name=os.path.splitext(os.path.basename(out))[0])
    newsreel.sh([FF, "-y", "-loglevel", "error", "-i", vid, "-i", vp, "-i", mp, "-filter_complex",
                 f"[1:a]aresample=44100,volume=1.0,asplit=2[v][sc];"
                 f"[2:a]aresample=44100,volume=0.16,afade=t=in:d=0.4,afade=t=out:st={total - 1.0:.2f}:d=1.0[m0];"
                 f"[m0][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[m];"
                 f"[v][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]",
                 "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{total:.2f}",
                 "-movflags", "+faststart", out], timeout=600)
    print("REEL", out, round(total, 1), "s")
    import teaser; teaser.make_teaser(out, lang)
    return out

# ================================================================== LESSON format (value first)
# A spec is a list of beats. Each beat has a voice line ("vo", optional "cap" for on screen text) and chart
# actions that start with it. Timing comes from the voice: each beat lasts as long as its line (+ "hold").
#
# {"format": "lesson", "lang": "en", "preset": "sweep", "seed": 4,
#  "title": "Why gold hits your *stop loss* first",
#  "beats": [
#    {"vo": "...", "draw": 30, "level": {"at": "low", "label": "EQUAL LOWS", "note": "Stops sit here"}},
#    {"vo": "...", "draw": 31, "tag": {"at": "sweep", "text": "STOP LOSS HIT", "col": "red"}},
#    {"vo": "...", "draw": 42, "arrow": {"at": "last", "dir": "up"}},
#    {"vo": "...", "rules": {"title": "HOW TO SPOT IT", "items": ["...", "...", "..."]}},
#    {"vo": "...", "cta": {"save": true, "keyword": "SWEEP"}}]}

def path_candles(path, seed=4):
    """Any setup from key points. path: list of segments, each either
    {"n": 8, "to": 103.0, "name": "high1", "noise": 0.3}  -> n candles drifting to price "to"
    {"wick": "down", "to": 96.0, "close": 100.0, "name": "sweep"} -> one candle with a long wick to "to"
    meta[name] = candle index; name_p = closing price; name_hi / name_lo = highest high / lowest low of the segment;
    for wick candles name_x = wick extreme. Start price via {"start": 100} as the first item."""
    rnd = random.Random(seed)
    c, meta, p = [], {}, 100.0
    for seg in path:
        if "start" in seg:
            p = float(seg["start"]); continue
        if "gap" in seg:  # market closed: next candle opens at this price, nothing traded in between
            p = float(seg["gap"]); continue
        nm = seg.get("name")
        if "wick" in seg:
            o, cl, x = p, float(seg.get("close", p)), float(seg["to"])
            if seg["wick"] == "down":
                c.append([o, max(o, cl) + 0.15, x, cl])
            else:
                c.append([o, x, min(o, cl) - 0.15, cl])
            p = cl
            if nm:
                meta[nm] = len(c) - 1; meta[nm + "_p"] = cl; meta[nm + "_x"] = x
            continue
        n, to, nz = int(seg.get("n", 6)), float(seg["to"]), float(seg.get("noise", 0.3))
        a = len(c)
        for k in range(n):
            tgt = p + (to - p) / (n - k)
            cl = to if k == n - 1 else tgt + rnd.gauss(0, nz)
            hi = max(p, cl) + abs(rnd.gauss(0, nz * 0.8)); lo = min(p, cl) - abs(rnd.gauss(0, nz * 0.8))
            c.append([p, hi, lo, cl]); p = cl
        if nm:
            meta[nm] = len(c) - 1; meta[nm + "_p"] = to
            meta[nm + "_hi"] = max(x[1] for x in c[a:]); meta[nm + "_lo"] = min(x[2] for x in c[a:])
    meta["last"] = len(c) - 1
    return c, meta


def preset_candles(name, seed=4):
    """Candles plus named points (meta) for lessons. Prices are illustrative, not real levels."""
    rnd = random.Random(seed)
    c, meta = [], {}
    def bar(o, close, wick_up=0.35, wick_dn=0.35):
        hi = max(o, close) + abs(rnd.gauss(0, wick_up)); lo = min(o, close) - abs(rnd.gauss(0, wick_dn))
        c.append([o, hi, lo, close]); return close
    p = 100.0
    if name == "sweep":
        for i in range(6):
            p = bar(p, p - 0.45 + rnd.gauss(0, 0.3))
        L = p - 0.8
        for i in range(20):  # range with equal lows at L
            o = p
            if i % 5 == 4:
                close = L + 0.25 + abs(rnd.gauss(0, 0.15)); hi = max(o, close) + 0.2; lo = L - rnd.uniform(0, 0.08)
                c.append([o, hi, lo, close]); p = close
            else:
                tgt = L + 2.3 + rnd.gauss(0, 0.6)
                p = bar(o, o + (tgt - o) * 0.5 + rnd.gauss(0, 0.3), 0.3, 0.2)
                if c[-1][2] < L + 0.15:
                    c[-1][2] = L + 0.15 + rnd.uniform(0, 0.2)
        meta["low"] = L
        o = p; lo = L - 2.3; close = L + 0.9
        c.append([o, max(o, close) + 0.2, lo, close]); p = close
        meta["sweep"] = len(c) - 1; meta["sweep_low"] = lo
        for i in range(7):
            p = bar(p, p + 0.62 + rnd.gauss(0, 0.3), 0.4, 0.2)
        meta["last"] = len(c) - 1
    elif name == "fvg":
        for i in range(14):
            p = bar(p, p + rnd.gauss(0, 0.5))
        a = len(c)
        p = bar(p, p + 3.6, 0.2, 0.2)          # big impulse candle
        p = bar(p, p + 0.8, 0.3, 0.1)
        meta["gap_top"] = c[a + 1][2]; meta["gap_bottom"] = c[a - 1][1]; meta["impulse"] = a
        for i in range(8):
            p = bar(p, p - 0.45 + rnd.gauss(0, 0.25))
        meta["fill"] = len(c) - 1
        for i in range(8):
            p = bar(p, p + 0.7 + rnd.gauss(0, 0.3))
        meta["last"] = len(c) - 1
    else:
        c = gen_candles(40, seed, name); meta["last"] = len(c) - 1
    return c, meta


def rules_card(title, items, w=900, shown=None):
    ft, fi, fn = font("anton", 64), font("bold", 44), font("anton", 52)
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    lines = []
    for it in items:
        words, cur, wrapped = it.split(), [], []
        for wd in words:
            if cur and tmp.textlength(" ".join(cur + [wd]), font=fi) > w - 170:
                wrapped.append(" ".join(cur)); cur = [wd]
            else:
                cur.append(wd)
        wrapped.append(" ".join(cur)); lines.append(wrapped)
    h = 150 + sum(len(l) * 58 + 34 for l in lines) + 30
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=36, fill=(16, 16, 20, 255), outline=GOLD + (255,), width=3)
    d.text((50, 36), title, font=ft, fill=GOLD + (255,))
    y = 140
    for n, wrapped in enumerate(lines, 1):
        on = shown is None or n <= shown
        cur = shown is not None and n == shown
        a = 255 if on else 55
        d.ellipse([50, y + 2, 110, y + 62], fill=GOLD + (a,))
        nt = str(n); d.text((80 - d.textlength(nt, font=fn) / 2, y - 3), nt, font=fn, fill=(12, 12, 14, 255))
        for j, ln in enumerate(wrapped):
            d.text((140, y + 4 + j * 58), ln, font=fi, fill=(GOLD if cur else WHITE) + (a,))
        y += len(wrapped) * 58 + 34
    return im


def rules_card_all(it):
    if "rules_all" not in it:
        r = it["b"]["rules"]; it["rules_all"] = rules_card(r["title"], r["items"])
    return it["rules_all"]


def tag_img(text, col):
    f = font("anton", 46)
    tw = ImageDraw.Draw(Image.new("RGBA", (10, 10))).textlength(text, font=f)
    im = Image.new("RGBA", (int(tw + 60), 84), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, im.width - 1, 83], radius=20, fill=col + (255,))
    d.text((30, 8), text, font=f, fill=WHITE + (255,))
    return im


def title_img(title, maxw=900):
    f = font("anton", 104)
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    toks = []
    for part in __import__("re").split(r"(\*[^*]+\*)", title.upper()):
        if part:
            toks += [(w, part.startswith("*")) for w in part.strip("*").split()]
    lines, cur = [], []
    for t in toks:
        if cur and tmp.textlength(" ".join(w for w, _ in cur + [t]), font=f) > maxw:
            lines.append(cur); cur = [t]
        else:
            cur.append(t)
    lines.append(cur)
    imgs = [text_img([(w, GOLD if a else WHITE) for w, a in ln], f) for ln in lines]
    out = Image.new("RGBA", (max(i.width for i in imgs), sum(i.height - 18 for i in imgs) + 18), (0, 0, 0, 0))
    y = 0
    for i in imgs:
        out.alpha_composite(i, ((out.width - i.width) // 2, y)); y += i.height - 18
    return out


def render_lesson(spec, voice):
    lang = spec.get("lang", "en")
    if spec.get("path"):
        candles, meta = path_candles(spec["path"], spec.get("seed", 4))
    else:
        candles, meta = preset_candles(spec.get("preset", "sweep"), spec.get("seed", 4))
    def price(v):
        return meta[v] if isinstance(v, str) else float(v)
    chart = Chart(candles, (90, 720, 820, 1250))
    wm = text_img([(HANDLES[lang], (170, 172, 180))], font("bold", 28), shadow=False)
    title = title_img(spec["title"])
    bg = background()
    # beat timeline from voice lengths
    beats, t = [], 0.25
    for b, (_, _, dur, _) in zip(spec["beats"], voice):
        beats.append((t, t + dur + b.get("hold", 0.35), b)); t += dur + b.get("hold", 0.35)
    total = t + 0.6
    def pt(at):
        if at == "low":
            return None
        i = meta.get(at, at) if not isinstance(at, int) else at
        return i
    # pre render overlays
    pre = []
    prev_draw = 0
    for s, e, b in beats:
        item = {"s": s, "e": e, "b": b, "from": prev_draw}
        if "draw" in b:
            dv = b["draw"]
            if isinstance(dv, int):
                item["to"] = dv
            elif dv.endswith("_pre"):
                item["to"] = meta[dv[:-4]]
            else:
                item["to"] = meta.get(dv, len(candles) - 1) + 1
            prev_draw = item["to"]
        if "tag" in b:
            item["tag"] = tag_img(b["tag"]["text"], RED if b["tag"].get("col", "red") == "red" else GREEN)
        if "rules" in b:
            its = b["rules"]["items"]
            item["rules_cards"] = [rules_card(b["rules"]["title"], its, shown=k) for k in range(len(its) + 1)]
            item["rules"] = item["rules_cards"][-1]
        if "cta" in b:
            kw = b["cta"].get("keyword")
            item["cta1"] = text_img([("SAVE THIS", GOLD)], font("anton", 120))
            if kw and b["cta"].get("guide"):  # only once ManyChat DMs are live
                sub = f"Comment {kw} for the free guide" if lang == "en" else f"Comment karo {kw}, free guide DM mein"
            else:
                sub = "Send it to a trader who needs it" if lang == "en" else "Kisi trader dost ko bhejo"
            item["cta2"] = text_img([(sub, WHITE)], font("bold", 46)) if sub else None
        if "level" in b:
            lv = b["level"]
            item["lv_y"] = chart.y(meta[lv["at"]] if isinstance(lv["at"], str) else lv["at"])
            item["lv_label"] = text_img([(lv["label"], GOLD)], font("anton", 40), shadow=False)
            item["lv_note"] = text_img([(lv.get("note", ""), WHITE)], font("bold", 34)) if lv.get("note") else None
        if "zone" in b:
            z = b["zone"]
            item["zone"] = (chart.y(price(z["top"])), chart.y(price(z["bottom"])),
                            chart.x(meta.get(z.get("from"), 0)) - chart.step / 2, chart.x0 + (chart.x1 - chart.x0))
            item["zone_label"] = text_img([(z["label"], GOLD)], font("anton", 40), shadow=False)
        pre.append(item)

    def frame(t):
        im = bg.copy()
        paste_center(im, wm, W / 2, SAFE_TOP + 4)
        paste_center(im, title, W / 2, 420 + title.height / 2 - 60, scale=0.75 + 0.25 * ease_out_back((t - 0.05) / 0.4),
                     alpha=ease(t / 0.2))
        # candles visible
        k = 0
        for it in pre:
            if "to" in it and t >= it["s"]:
                dur = max(0.6, min(it["e"] - it["s"], 0.5 + 0.12 * (it["to"] - it["from"])))
                k = it["from"] + (it["to"] - it["from"]) * ease((t - it["s"]) / dur)
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        for it in pre:  # levels and zones stay once shown
            if t < it["s"]:
                continue
            a = ease((t - it["s"]) / 0.4)
            if "lv_y" in it:
                y = it["lv_y"]; x_end = chart.x0 + (chart.x1 - chart.x0) * a
                for x in range(int(chart.x0), int(x_end), 26):
                    d.line([(x, y), (min(x + 14, x_end), y)], fill=GOLD + (230,), width=4)
            if "zone" in it:
                y0, y1, x0, x1 = it["zone"]
                d.rectangle([x0, y0, x0 + (x1 - x0) * a, y1], fill=GOLD + (int(60 * a),), outline=GOLD + (int(200 * a),), width=2)
        chart.draw(d, k)
        im.alpha_composite(layer)
        for it in pre:
            if t < it["s"]:
                continue
            e = t - it["s"]
            if "lv_y" in it:
                right = it["b"]["level"].get("side") == "right"
                dy = -30 if it["b"]["level"].get("above") else 34
                lx = chart.x1 - it["lv_label"].width / 2 if right else chart.x0 + it["lv_label"].width / 2
                paste_center(im, it["lv_label"], lx, it["lv_y"] + dy, alpha=ease(e / 0.3))
                if it["lv_note"] is not None:
                    nx = chart.x1 - it["lv_label"].width - 30 - it["lv_note"].width / 2 if right else chart.x0 + it["lv_label"].width + 30 + it["lv_note"].width / 2
                    paste_center(im, it["lv_note"], nx, it["lv_y"] + dy, alpha=ease((e - 0.4) / 0.3))
            if "zone_label" in it:
                y0, y1, x0, x1 = it["zone"]
                paste_center(im, it["zone_label"], x0 + it["zone_label"].width / 2 + 6, y0 - 26, alpha=ease(e / 0.3))
            rules_on = any("rules" in x and t >= x["s"] for x in pre)
            if "tag" in it and not rules_on and (t < it["e"] or it["b"]["tag"].get("stay")):
                i = pt(it["b"]["tag"]["at"]); x = chart.x(i); y = chart.y(candles[i][2]) + 70 + it["b"]["tag"].get("dy", 0)
                paste_center(im, it["tag"], min(x, 900 - it["tag"].width / 2), y, scale=0.6 + 0.4 * ease_out_back(e / 0.35))
            if "arrow" in it["b"] and t < it["e"] + 99:
                i = pt(it["b"]["arrow"].get("at", "last")); x, y = chart.x(i), chart.y(candles[i][3])
                if "arr" not in it:
                    it["arr"] = arrow_layer(x + 20, y, it["b"]["arrow"].get("dir", "up") == "up", 110)
                arr = it["arr"]
                im.alpha_composite(_fade(arr, ease(e / 0.3)))
        for it in pre:
            cta_on = any("cta1" in x and t >= x["s"] for x in pre)
            if "rules" in it and t >= it["s"] and not cta_on:
                e = t - it["s"]
                dim = Image.new("RGBA", (W, H), (0, 0, 0, int(150 * ease(e / 0.3))))
                im.alpha_composite(dim)
                n_it = len(it["rules_cards"]) - 1
                D = max(0.5, it["e"] - it["s"] - 0.8)
                k = sum(1 for i in range(n_it) if e >= 0.35 + D * (0.1 + 0.85 * i / n_it))
                card = it["rules_cards"][k] if k < n_it or e < D + 0.35 else it["rules_cards"][n_it]
                if e >= D + 0.6:
                    card = it["rules_cards"][n_it] if False else rules_card_all(it)
                paste_center(im, card, W / 2, 1010 + (1 - ease_out_back(e / 0.45)) * 200, alpha=ease(e / 0.25))
            if "cta1" in it and t >= it["s"]:
                e = t - it["s"]
                im.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, int(215 * ease(e / 0.3)))))
                paste_center(im, it["cta1"], W / 2, 900, scale=0.7 + 0.3 * ease_out_back(e / 0.4), alpha=ease(e / 0.2))
                if it["cta2"] is not None:
                    paste_center(im, it["cta2"], W / 2, 1040, alpha=ease((e - 0.3) / 0.3))
        return im

    return frame, total, []


FORMATS["lesson"] = None  # handled in render()


if __name__ == "__main__":
    spec = json.load(open(sys.argv[1]))
    render(spec, os.path.abspath(sys.argv[2]))

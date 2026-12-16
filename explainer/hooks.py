"""Animated first screens for gold reels (owner, 15 Dec 2026: the old dark screen with a big glowing number looked
like every other AI reel). Three looks, picked by topic:
  paper     newspaper front page, for trader stories      (headline prints in, red stamp slams)
  terminal  trading terminal, for scams, charts, warnings  (lines type in, big word slams, optional P&L line)
  slab      solid gold slab, for money numbers, roadmaps   (huge number slams, stripes slide, last line flashes red)

A beat uses one with "hook": {...}. Every element appears on a spoken word ("at": a word from the voice line),
so the screen moves the moment the voice says it. Text is plain strings (Hinglish Roman for Hindi reels).

paper    {"style":"paper","mast":"THE TRADER TIMES","edition":"TOKYO EDITION","kicker":"BEDROOM TRADER TURNS",
          "big1":"$13,600","join":"INTO","big2":"$153 MILLION","stamp":"ONE RULE.", "at":{"big1":"13,600",...}}
terminal {"style":"terminal","tag":"LIVE · SCAM CHECK","group":"100% PROFIT KINGS","lines":[["100% ACCURATE","green"],...],
          "big":"SCAM","big_col":"red","sub":"...","chart":false,"at":{...}}
slab     {"style":"slab","pill":"MOST TRADERS SKIP THIS","big":"6 STEPS","line1":"...","line2":"...","at":{...}}
"""
import math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import goldreel as G

W, H = 1080, 1920
_F = G.FONT if hasattr(G, "FONT") else None
_cache = {}


def _font(kind, size):
    key = (kind, size)
    if key not in _cache:
        _cache[key] = G.font(kind, size)
    return _cache[key]


def ease(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3


def back(x):
    """ease out with a small overshoot, for slams"""
    x = max(0.0, min(1.0, x))
    c1, c3 = 1.9, 2.9
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


def _when(beat, h, name, default):
    k = (h.get("at") or {}).get(name)
    if k:
        kk = k.lower()
        for w, t in beat.get("_wt", []):
            if kk in w:
                return t
    return default


def _fit(d, text, kind, size, maxw):
    while size > 30:
        f = _font(kind, size)
        if d.textlength(text, font=f) <= maxw:
            return f
        size -= 4
    return _font(kind, size)


def _slam(im, text, kind, size, cx, cy, col, p, maxw=980, shadow=None):
    """Draw text scaled from 1.5x to 1x with overshoot, fading in. p in 0..1."""
    if p <= 0:
        return
    d0 = ImageDraw.Draw(im)
    f = _fit(d0, text, kind, size, maxw)
    bb = d0.textbbox((0, 0), text, font=f, anchor="lt")
    tw, th = bb[2] - bb[0] + 40, bb[3] - bb[1] + 40
    layer = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    if shadow:
        ld.text((20 + 6, 20 + 8), text, font=f, fill=shadow, anchor="lt")
    ld.text((20, 20), text, font=f, fill=col, anchor="lt")
    s = 1.5 - 0.5 * back(p)
    s = max(0.2, s)
    a = min(1.0, p * 3)
    lay = layer.resize((max(1, int(tw * s)), max(1, int(th * s))), Image.BICUBIC)
    if a < 1:
        al = lay.getchannel("A").point(lambda v: int(v * a))
        lay.putalpha(al)
    im.alpha_composite(lay, (int(cx - lay.width / 2), int(cy - lay.height / 2)))


def _shake(t0, lt, amp=14):
    """screen shake right after a slam lands"""
    dt = lt - t0
    if dt < 0 or dt > 0.25:
        return 0, 0
    k = (1 - dt / 0.25)
    return int(amp * k * math.sin(dt * 90)), int(amp * k * math.cos(dt * 70))


# ----------------------------------------------------------------- paper
def _paper_bg():
    if "paper_bg" not in _cache:
        random.seed(11)
        im = Image.new("RGB", (W, H), (241, 236, 226))
        px = im.load()
        for _ in range(140000):
            x, y = random.randrange(W), random.randrange(H)
            c = random.randint(212, 236)
            px[x, y] = (c, c - 4, c - 12)
        d = ImageDraw.Draw(im)
        for x in (70, W - 70):
            d.line([(x, 380), (x, 1500)], fill=(200, 194, 182), width=2)
        _cache["paper_bg"] = im.convert("RGBA")
    return _cache["paper_bg"].copy()


def paper(beat, h, lt, dur):
    im = _paper_bg()
    d = ImageDraw.Draw(im)
    ink, red = (22, 20, 20, 255), (200, 30, 40, 255)
    # masthead slides down
    p = ease(lt / 0.35)
    y0 = int(270 + 20 * (1 - p))
    d.rectangle([50, y0, W - 50, y0 + 10], fill=ink)
    mast = h.get("mast", "THE TRADER TIMES") + "  ·  " + h.get("edition", "")
    f = _font("bold", 30)
    d.text((540, y0 + 45), mast, font=f, fill=ink, anchor="mm")
    d.rectangle([50, y0 + 78, W - 50, y0 + 84], fill=ink)
    t_k = _when(beat, h, "kicker", 0.0)
    t_1 = _when(beat, h, "big1", 0.2)
    t_j = _when(beat, h, "join", 0.5)
    t_2 = _when(beat, h, "big2", 0.75)
    t_s = _when(beat, h, "stamp", t_2 + 1.2)
    # kicker types in letter by letter
    k = h.get("kicker", "")
    n = int(len(k) * ease((lt - t_k) / 0.25)) if lt >= t_k else 0
    if n:
        d.text((540, 470), k[:n], font=_fit(d, k, "anton", 86, 960), fill=ink, anchor="mm")
    _slam(im, h.get("big1", ""), "anton", 210, 540, 640, ink, (lt - t_1) / 0.35, shadow=(0, 0, 0, 40))
    if lt > t_j:
        _slam(im, h.get("join", ""), "anton", 66, 540, 800, ink, (lt - t_j) / 0.25)
    _slam(im, h.get("big2", ""), "anton", 170, 540, 940, red, (lt - t_2) / 0.35, shadow=(0, 0, 0, 40))
    # halftone "front page photo": our drawn bedroom trader scene, prints in from the top
    if lt > t_2:
        if "paper_photo" not in _cache:
            _cache["paper_photo"] = halftone(bedroom_scene())
        ph = _cache["paper_photo"]
        p = ease((lt - t_2) / 0.7)
        rows = int(ph.height * p)
        if rows > 0:
            im.alpha_composite(ph.crop((0, 0, ph.width, rows)), (90, 1040))
        dd = ImageDraw.Draw(im)
        dd.rectangle([90, 1040, 90 + ph.width, 1040 + ph.height], outline=(22, 20, 20, 255), width=3)
        if p >= 1:
            dd.text((90, 1040 + ph.height + 14), h.get("caption", "Illustration"), font=_font("semi", 24), fill=(90, 86, 80, 255))
    # stamp slams, rotated, with shake
    st = h.get("stamp")
    if st and lt > t_s:
        p = (lt - t_s) / 0.3
        f = _font("anton", 110)
        tw = int(ImageDraw.Draw(im).textlength(st, font=f)) + 100
        lay = Image.new("RGBA", (tw, 190), (0, 0, 0, 0))
        ldd = ImageDraw.Draw(lay)
        ldd.rounded_rectangle([6, 6, tw - 6, 184], 20, outline=red, width=11)
        ldd.text((tw / 2, 95), st, font=f, fill=red, anchor="mm")
        lay = lay.rotate(-8, expand=True, resample=Image.BICUBIC)
        s = max(0.3, 1.6 - 0.6 * back(p))
        lay = lay.resize((int(lay.width * s), int(lay.height * s)), Image.BICUBIC)
        if p < 0.33:
            lay.putalpha(lay.getchannel("A").point(lambda v: int(v * p * 3)))
        im.alpha_composite(lay, (int(330 - lay.width / 2), int(1215 - lay.height / 2)))
        dx, dy = _shake(t_s + 0.3, lt)
        if dx or dy:
            im = _offset(im, dx, dy, (241, 236, 226, 255))
    return im


def _offset(im, dx, dy, fill):
    out = Image.new("RGBA", im.size, fill)
    out.alpha_composite(im, (dx, dy)) if dx >= 0 and dy >= 0 else out.paste(im, (dx, dy))
    return out


# ----------------------------------------------------------------- terminal
def _term_bg():
    if "term_bg" not in _cache:
        im = Image.new("RGB", (W, H), (7, 11, 26))
        d = ImageDraw.Draw(im)
        for x in range(0, W, 60):
            d.line([(x, 0), (x, H)], fill=(15, 21, 44))
        for y in range(0, H, 60):
            d.line([(0, y), (W, y)], fill=(15, 21, 44))
        for y in range(0, H, 4):
            d.line([(0, y), (W, y)], fill=(9, 13, 30))
        _cache["term_bg"] = im.convert("RGBA")
    return _cache["term_bg"].copy()


TCOL = {"green": (184, 255, 44, 255), "red": (255, 64, 84, 255), "white": (240, 242, 250, 255),
        "grey": (120, 140, 190, 255), "gold": (255, 196, 40, 255), "blue": (90, 150, 255, 255)}


def terminal(beat, h, lt, dur):
    im = _term_bg()
    d = ImageDraw.Draw(im)
    # header bar with blinking live dot
    d.rectangle([60, 290, W - 60, 356], fill=(16, 24, 52))
    if int(lt * 2) % 2 == 0:
        d.ellipse([84, 311, 108, 335], fill=TCOL["red"])
    d.text((126, 323), h.get("tag", ""), font=_font("semi", 30), fill=TCOL["grey"], anchor="lm")
    lines = h.get("lines", [])
    if h.get("phone"):
        # phone mockup with a signal group chat: messages pop in on spoken words
        if "phone" not in _cache:
            _cache["phone"] = phone_frame()
        ph = _cache["phone"].copy()
        pd = ImageDraw.Draw(ph)
        pd.rectangle([16, 70, ph.width - 16, 170], fill=(28, 94, 84, 255))
        pd.ellipse([40, 92, 96, 148], fill=(245, 183, 0, 255))
        pd.text((68, 120), h.get("badge", "$$"), font=_font("black", 20), fill=(20, 20, 20, 255), anchor="mm")
        pd.text((116, 104), h.get("group", "100% PROFIT KINGS"), font=_font("bold", 30), fill=(255, 255, 255, 255), anchor="lm")
        pd.text((116, 140), h.get("members", "4,812 members"), font=_font("semi", 22), fill=(200, 230, 222, 255), anchor="lm")
        y = 200
        for i, (txt_, col) in enumerate(lines):
            t0 = _when(beat, h, f"line{i}", 0.0 + i * 0.6)
            if lt < t0:
                break
            p = 1.0 if i == 0 else back((lt - t0) / 0.3)
            f = _font("black", 38)
            tw = pd.textlength(txt_, font=f)
            bw, bh = tw + 60, 86
            bub = Image.new("RGBA", (int(bw), bh), (0, 0, 0, 0))
            bd = ImageDraw.Draw(bub)
            bd.rounded_rectangle([0, 0, bw - 1, bh - 1], 24, fill=(255, 255, 255, 255))
            tc = {"green": (20, 150, 70, 255), "red": (210, 40, 60, 255)}.get(col, (30, 30, 30, 255))
            bd.text((30, bh / 2), txt_, font=f, fill=tc, anchor="lm")
            sc = max(0.1, min(1.15, p))
            bub = bub.resize((max(1, int(bw * sc)), max(1, int(bh * sc))), Image.BICUBIC)
            ph.alpha_composite(bub, (40, int(y + (bh - bub.height) / 2)))
            y += 110
        im.alpha_composite(ph, (int(540 - ph.width / 2), 390))
    else:
        y = 420
        for i, (txt_, col) in enumerate(lines):
            t0 = _when(beat, h, f"line{i}", 0.2 + i * 0.6)
            if lt < t0:
                break
            n = int(len(txt_) * ease((lt - t0) / 0.35))
            a = ease((lt - t0) / 0.2)
            d.rounded_rectangle([80, y, W - 80, y + 96], 20, fill=(18, 26, 56, int(255 * a)), outline=(34, 46, 92, 255), width=2)
            d.text((112, y + 48), txt_[:n], font=_font("black", 50), fill=TCOL.get(col, TCOL["white"]), anchor="lm")
            y += 120
    # optional P&L line drawing up from the bottom
    if h.get("chart"):
        t0 = _when(beat, h, "chart", 0.3)
        if lt > t0:
            random.seed(5)
            pts, v = [], 0
            for i in range(64):
                v += random.uniform(-0.5, 1.0) + i * 0.03
                pts.append((80 + i * 14.7, 1560 - v * 6))
            m = max(2, int(len(pts) * ease((lt - t0) / 1.2)))
            d.line(pts[:m], fill=TCOL["green"], width=7)
            ex, ey = pts[m - 1]
            d.ellipse([ex - 12, ey - 12, ex + 12, ey + 12], fill=TCOL["green"])
    big = h.get("big")
    if big:
        t_b = _when(beat, h, "big", 1.6)
        p = (lt - t_b) / 0.3
        if p > 0:
            col = TCOL.get(h.get("big_col", "red"))
            # glow
            gl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            _slam(gl, big, "anton", 260, 540, 1180, col, p)
            g2 = gl.filter(ImageFilter.GaussianBlur(22))
            im.alpha_composite(g2)
            im.alpha_composite(gl)
            sub = h.get("sub")
            if sub and p > 1:
                ImageDraw.Draw(im).text((540, 1360), sub, font=_font("bold", 44), fill=TCOL["white"], anchor="mm")
            dx, dy = _shake(t_b + 0.3, lt)
            if dx or dy:
                im = _offset(im, dx, dy, (7, 11, 26, 255))
    return im


# ----------------------------------------------------------------- slab
GOLDC, GOLD2, BLACK, RED = (245, 183, 0, 255), (236, 172, 0, 255), (15, 15, 15, 255), (200, 20, 30, 255)


def slab(beat, h, lt, dur):
    im = Image.new("RGBA", (W, H), GOLDC)
    d = ImageDraw.Draw(im)
    off = (lt * 60) % 70
    for i in range(-H, W + 140, 70):
        x = i + off
        d.polygon([(x, 250), (x + 35, 250), (x + 35 + 600, H), (x + 600, H)], fill=GOLD2)
    t_p = _when(beat, h, "pill", 0.1)
    t_b = _when(beat, h, "big", 0.25)
    t_1 = _when(beat, h, "line1", t_b + 0.8)
    t_2 = _when(beat, h, "line2", t_1 + 0.8)
    pill = h.get("pill")
    if pill and lt > t_p:
        p = ease((lt - t_p) / 0.3)
        f = _fit(d, pill, "bold", 44, 760)
        tw = d.textlength(pill, font=f) + 90
        x0 = 540 - tw / 2
        d.rounded_rectangle([x0, 330 - 30 * (1 - p), x0 + tw, 420 - 30 * (1 - p)], 45, fill=BLACK)
        d.text((540, 375 - 30 * (1 - p)), pill, font=f, fill=GOLDC, anchor="mm")
    _slam(im, h.get("big", ""), "anton", 330, 540, 640, BLACK, (lt - t_b) / 0.32, shadow=(120, 80, 0, 90))
    if lt > t_1:
        p = ease((lt - t_1) / 0.3)
        f = _fit(d, h.get("line1", ""), "anton", 76, 940)
        d.text((540, 900 + 30 * (1 - p)), h.get("line1", ""), font=f, fill=BLACK, anchor="mm")
        d.rectangle([90 + 450 * (1 - p), 990, W - 90 - 450 * (1 - p), 998], fill=BLACK)
    if lt > t_2:
        col = RED if int((lt - t_2) * 4) % 2 == 0 or lt - t_2 > 1.0 else BLACK
        f = _fit(d, h.get("line2", ""), "anton", 76, 940)
        _slam(im, h.get("line2", ""), "anton", 76, 540, 1080, col, (lt - t_2) / 0.25)
    n = h.get("dots", 0)
    if n:
        # a winding path with n numbered stops that light up one by one
        d = ImageDraw.Draw(im)
        pts = []
        for i in range(n):
            x = 160 + i * (760 / (n - 1))
            y = 1330 + (70 if i % 2 else -40)
            pts.append((x, y))
        t0 = t_b + 0.4
        prog = ease((lt - t0) / 2.2) if lt > t0 else 0
        k = prog * (n - 1)
        for i in range(n - 1):
            f_ = max(0.0, min(1.0, k - i))
            if f_ > 0:
                (x1, y1), (x2, y2) = pts[i], pts[i + 1]
                d.line([(x1, y1), (x1 + (x2 - x1) * f_, y1 + (y2 - y1) * f_)], fill=BLACK, width=10)
        for i, (x, y) in enumerate(pts):
            on = k >= i - 0.01 and lt > t0
            r = 46
            d.ellipse([x - r, y - r, x + r, y + r], fill=BLACK if on else GOLD2, outline=BLACK, width=6)
            d.text((x, y), str(i + 1), font=_font("anton", 52), fill=GOLDC if on else BLACK, anchor="mm")
    dx, dy = _shake(t_b + 0.32, lt)
    if dx or dy:
        im = _offset(im, dx, dy, GOLDC)
    return im


STYLES = {"paper": paper, "terminal": terminal, "slab": slab}


def draw(beat, lt, dur):
    h = beat["hook"]
    im = STYLES[h["style"]](beat, h, lt, dur)
    # slow push in so the hook never sits still
    z = 1 + 0.05 * ease(lt / max(1.0, dur))
    if h["style"] == "platform":
        z = 1.0  # a real app screen does not zoom; and the price scale must stay fully on screen
    if z > 1.001:
        zw, zh = int(W * z), int(H * z)
        im = im.resize((zw, zh), Image.BILINEAR).crop(((zw - W) // 2, (zh - H) // 2, (zw - W) // 2 + W, (zh - H) // 2 + H))
    return im


# ----------------------------------------------------------------- illustrations (our own drawings, no real faces)
def bedroom_scene(w=900, h=420):
    """A young trader seen from behind at a desk with 3 chart monitors, city window. Drawn, not a photo."""
    im = Image.new("RGB", (w, h), (30, 30, 34))
    d = ImageDraw.Draw(im)
    for y in range(h):
        c = int(185 - 40 * y / h)
        d.line([(0, y), (w, y)], fill=(c, c, c + 4))
    # window with city lights
    d.rectangle([40, 30, 260, 230], fill=(70, 74, 92))
    random.seed(7)
    for _ in range(70):
        x, y = random.randint(48, 252), random.randint(110, 222)
        d.rectangle([x, y, x + 5, y + 7], fill=(235, 230, 200))
    for bx, bh in ((60, 120), (110, 90), (160, 140), (210, 100)):
        d.rectangle([bx, 230 - bh, bx + 40, 230], fill=(40, 42, 55))
    d.line([(150, 30), (150, 230)], fill=(20, 20, 24), width=6); d.line([(40, 130), (260, 130)], fill=(20, 20, 24), width=6)
    # desk
    d.rectangle([0, 330, w, h], fill=(95, 80, 70))
    # monitors
    for i, (x0, y0) in enumerate(((300, 70), (500, 50), (700, 80))):
        d.rectangle([x0, y0, x0 + 185, y0 + 125], fill=(10, 10, 12))
        d.rectangle([x0 + 8, y0 + 8, x0 + 177, y0 + 117], fill=(235, 235, 235))
        random.seed(20 + i)
        cx, v = x0 + 16, 0
        for k in range(14):
            o = v; v += random.uniform(-14, 18)
            top, bot = sorted((y0 + 80 - o * 0.5, y0 + 80 - v * 0.5))
            col = (40, 40, 40) if v > o else (150, 150, 150)
            d.rectangle([cx, max(y0 + 14, top), cx + 6, min(y0 + 110, bot + 3)], fill=col)
            cx += 11
        d.rectangle([x0 + 82, y0 + 125, x0 + 102, y0 + 160], fill=(12, 12, 14))
        d.rectangle([x0 + 55, 325, x0 + 130, 333], fill=(12, 12, 14))
    # person from behind: chair, shoulders, head
    d.rounded_rectangle([470, 250, 690, h + 40], 40, fill=(8, 8, 10))
    d.ellipse([520, 150, 640, 280], fill=(12, 12, 14))
    d.rounded_rectangle([455, 255, 705, 420], 70, fill=(14, 14, 16))
    return im


def halftone(img, cell=9, ink=(22, 20, 20), paper_rgb=(241, 236, 226)):
    g = img.convert("L")
    w, h = g.size
    out = Image.new("RGBA", (w, h), paper_rgb + (255,))
    d = ImageDraw.Draw(out)
    px = g.load()
    for y in range(0, h, cell):
        for x in range(0, w, cell):
            v = px[min(w - 1, x + cell // 2), min(h - 1, y + cell // 2)]
            r = (1 - v / 255) * cell * 0.62
            if r > 0.4:
                cx, cy = x + cell / 2, y + cell / 2
                d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=ink)
    return out


def phone_frame(w=640, h=900):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w, h], 70, fill=(30, 32, 40, 255))
    d.rounded_rectangle([16, 16, w - 16, h - 16], 58, fill=(236, 229, 221, 255))
    d.rounded_rectangle([w / 2 - 70, 30, w / 2 + 70, 58], 14, fill=(30, 32, 40, 255))
    return im


# ----------------------------------------------------------------- chartplay: the idea happening on a big chart
def chartplay(beat, h, lt, dur):
    """Full screen live chart that SHOWS the concept in the first seconds (owner, 15 Dec: "show it practically").
    h: {"style":"chartplay","title_before":["CEILING","red"],"title_after":["FLOOR","green"],"pre":"WATCH THIS",
        "level":103.0,"level_before":["CEILING","red"],"level_after":["FLOOR","green"],"flip_at":"brk",
        "pools":true, "pool_label":"STOPS", "hit_at":"sweep", "hit_label":"STOPS HIT", "end_at":"end", "run":0.75}
    The reel's own "path" candles are drawn (beat["_hc"] is set by explain.render_explain)."""
    hc = beat.get("_hc")
    im = _term_bg()
    if not hc:
        return im
    candles, meta = hc["candles"], hc["meta"]
    if h.get("pause_at"):
        ch = G.Chart(candles[:meta[h["pause_at"]] + 1], (60, 700, 1020, 1450))
    else:
        ch = G.Chart(candles, (60, 620, 1020, 1470))
    d = ImageDraw.Draw(im)
    n_end = meta.get(h.get("end_at", "end"), len(candles) - 1) + 1
    run = h.get("run", 0.75) * max(2.5, dur)
    k = n_end * min(1.0, lt / run) if lt > 0 else 0.0
    k = max(1.0, k)
    cd_left = None
    if h.get("pause_at"):
        # quiz mode: draw up to the pause candle, freeze, count down, then reveal the answer title
        n_end = meta[h["pause_at"]] + 1
        t_draw = h.get("draw_time", 2.4)
        k = max(1.0, n_end * min(1.0, lt / t_draw))
        cd = h.get("countdown", 5)
        t_cd0 = t_draw + 0.2
        cd_left = cd - (lt - t_cd0) if lt > t_cd0 else cd
    flip_i = meta.get(h.get("flip_at", ""), 10 ** 6)
    if h.get("flip_at") == "auto" and h.get("level") is not None:
        flip_i = next((i for i, cd in enumerate(candles) if cd[3] > h["level"] + 0.4), 10 ** 6) - 1
    hit_i = meta.get(h.get("hit_at", ""), 10 ** 6)
    flipped = k > flip_i + 1
    hit = k > hit_i + 0.6
    # light grid
    for g in range(5):
        yy = ch.y0 + (ch.y1 - ch.y0) * g / 4
        d.line([(ch.x0, yy), (ch.x1, yy)], fill=(22, 30, 60, 255), width=2)
    # level line (red ceiling / green floor / blue low)
    lv = h.get("level")
    if lv is not None:
        ly = ch.y(lv)
        lab, col = (h.get("level_after") if flipped and h.get("level_after") else h.get("level_before", ["LEVEL", "red"]))
        c = TCOL.get(col, TCOL["red"])
        d.line([(ch.x0, ly), (ch.x1, ly)], fill=c, width=8)
        f = _font("black", 40)
        tw = d.textlength(lab, font=f) + 44
        lx = ch.x1 - 10 - tw if h.get("label_side") == "right" else ch.x0 + 10
        d.rounded_rectangle([lx, ly - 78, lx + tw, ly - 22], 16, fill=c)
        d.text((lx + 22, ly - 50), lab, font=f, fill=(8, 10, 20, 255), anchor="lm")
        if flipped and lt < 99:
            # flash on the moment it flips
            pass
    # stop pools under the level that burst when hit
    if h.get("pools") and lv is not None:
        rg = random.Random(4)
        ly = ch.y(lv)
        if not hit:
            for j in range(16):
                x = ch.x0 + 60 + rg.random() * (ch.x1 - ch.x0 - 120)
                y = ly + 30 + rg.random() * 60
                d.ellipse([x - 14, y - 14, x + 14, y + 14], fill=(255, 64, 84, 230))
            if h.get("pool_label"):
                d.text((ch.x1 - 20, ly + 130), h["pool_label"], font=_font("black", 36), fill=TCOL["red"], anchor="rm")
        else:
            th = k - hit_i - 0.6
            for j in range(16):
                x = ch.x0 + 60 + rg.random() * (ch.x1 - ch.x0 - 120)
                y = ly + 30 + rg.random() * 60
                r = 11 + 40 * min(1, th / 0.8)
                a = int(220 * max(0, 1 - th / 0.8))
                if a > 0:
                    d.ellipse([x - r, y - r, x + r, y + r], outline=(255, 64, 84, a), width=4)
    ch.draw(d, k, grid=False)
    # tags on each touch ("REJECTED") once price has reached them
    for nm in h.get("touches", []):
        ti = meta.get(nm)
        if ti is not None and k > ti + 0.8:
            tx, ty = ch.x(ti), ch.y(candles[ti][1])
            _slam(im, h.get("touch_label", "REJECTED"), "black", 40, min(900, max(180, tx)), ty - 120, TCOL["red"], (k - ti - 0.8) / 0.8)
            d = ImageDraw.Draw(im)
    # glowing dot on the newest candle
    i_last = min(len(ch.c) - 1, max(0, int(math.ceil(k)) - 1))
    px, py = ch.x(i_last), ch.y(candles[i_last][3])
    if not h.get("pause_at"):
        d.ellipse([px - 12, py - 12, px + 12, py + 12], fill=(255, 255, 255, 255))
    # event pills
    if hit and h.get("hit_label"):
        hx, hy = ch.x(hit_i), ch.y(candles[hit_i][2])
        _slam(im, h["hit_label"], "black", 60, min(860, max(220, hx)), min(1450, hy + 80), TCOL["red"], (k - hit_i - 0.6) / 1.2)
    if flipped and h.get("flip_label"):
        fx = ch.x(flip_i)
        _slam(im, h["flip_label"], "black", 56, min(860, max(220, fx)), ch.y0 + 30, TCOL["green"], (k - flip_i - 1) / 1.2)
    # headline at the top switches when the event happens
    pre = h.get("pre")
    if pre:
        ImageDraw.Draw(im).text((540, 330), pre, font=_font("bold", 40), fill=TCOL["grey"], anchor="mm")
    if cd_left is not None:
        # countdown ring top right
        dd = ImageDraw.Draw(im)
        cx_, cy_, rr_ = 900, 640, 62
        dd.ellipse([cx_ - rr_, cy_ - rr_, cx_ + rr_, cy_ + rr_], outline=(40, 52, 96, 255), width=10)
        frac = max(0.0, min(1.0, cd_left / h.get("countdown", 5)))
        if frac > 0:
            dd.arc([cx_ - rr_, cy_ - rr_, cx_ + rr_, cy_ + rr_], -90, -90 + 360 * frac, fill=TCOL["gold"], width=10)
            dd.text((cx_, cy_), str(int(math.ceil(cd_left))), font=_font("anton", 70), fill=TCOL["white"], anchor="mm")
        else:
            dd.text((cx_, cy_), "0", font=_font("anton", 70), fill=TCOL["red"], anchor="mm")
        hm_i = meta[h["pause_at"]]
        if cd_left <= 0 and h.get("reveal_label"):
            _slam(im, h["reveal_label"], "black", 52, 540, ch.y1 + 70, TCOL["red"], (-cd_left) / 0.5)
            ImageDraw.Draw(im).ellipse([ch.x(hm_i) - 46, ch.y(candles[hm_i][1]) - 20, ch.x(hm_i) + 46, ch.y(candles[hm_i][2]) + 20], outline=TCOL["red"], width=6)
        flipped = cd_left <= 0
        flip_i = hm_i - 1 + (h.get("countdown", 5) - cd_left) * 0 if flipped else flip_i
    tb = h.get("title_before", ["", "white"]); ta = h.get("title_after") or tb
    ev = flipped or hit
    t, col = (ta if ev else tb)
    ev_i = flip_i + 1 if flipped else hit_i + 0.6
    p = (k - ev_i) / 1.0 if ev else min(1.0, lt / 0.3)
    if cd_left is not None and flipped:
        p = (-cd_left) / 0.5
    _slam(im, t, "anton", 150, 540, 450, TCOL.get(col, TCOL["white"]), max(0.01, p) if ev else 1.0)
    return im


STYLES["chartplay"] = chartplay


# ---------------------------------------------------------------------------------------------
# PLATFORM: a hook that looks like the trading app people already use (owner, 16 Dec: "use proper
# charts ... something they have seen before"). Dark platform screen, price scale on the right,
# time axis, OHLC readout, volume, last price tag, many candles. Quiz countdown built in.
# h: {"style":"platform","tv_path":[...path segments...],"pause_at":"hm","countdown":5,"draw_time":2.6,
#     "pre":"YOU HAVE 5 SECONDS","title_before":["BUY OR SELL?","white"],"title_after":["HANGING MAN","red"],
#     "reveal_label":"WARNING CANDLE","symbol":"XAUUSD","tf":"15","base":3900,"scale":20}
TV_BG = (19, 23, 34); TV_GRID = (42, 46, 57); TV_TXT = (178, 181, 190); TV_UP = (38, 166, 154); TV_DN = (239, 83, 80)


def platform(beat, h, lt, dur):
    im = Image.new("RGBA", (W, H), TV_BG + (255,))
    d = ImageDraw.Draw(im)
    candles, meta = G.path_candles(h["tv_path"], h.get("seed", 11))
    base, sc = h.get("base", 3900.0), h.get("scale", 20.0)
    P = lambda p: base + (p - 100.0) * sc
    pi = meta[h["pause_at"]]
    cs = candles[:pi + 1]
    n = len(cs)
    # timing: draw candles, then countdown, then reveal
    t_draw = h.get("draw_time", 2.6)
    k = max(1.0, n * min(1.0, lt / t_draw))
    cd = h.get("countdown", 5)
    cd_left = cd - (lt - t_draw - 0.2) if lt > t_draw + 0.2 else cd
    revealed = cd_left <= 0
    # layout
    X0, X1, Y0, Y1 = 24, 930, 720, 1330          # price plot
    VY0, VY1 = 1340, 1450                        # volume pane
    slots = n + 4
    sw = (X1 - X0) / slots
    lo_ = min(c[2] for c in cs); hi_ = max(c[1] for c in cs)
    pad = (hi_ - lo_) * 0.12; lo_ -= pad; hi_ += pad * 1.4
    y = lambda p: Y1 - (p - lo_) / (hi_ - lo_) * (Y1 - Y0)
    x = lambda i: X0 + sw * (i + 0.5)
    # header
    d.rectangle([0, 610, W, 700], fill=(23, 27, 38, 255))
    d.line([(0, 700), (W, 700)], fill=TV_GRID, width=2)
    sym = f'{h.get("symbol", "XAUUSD")} · {h.get("tf", "15")}'
    d.text((28, 632), sym, font=_font("black", 34), fill=(230, 232, 240, 255))
    i_cur = min(n - 1, int(math.ceil(k)) - 1)
    o, hh, ll, c = cs[i_cur]
    col = TV_UP if c >= o else TV_DN
    fx = 28 + d.textlength(sym, font=_font("black", 34)) + 26
    for lab, v in (("O", o), ("H", hh), ("L", ll), ("C", c)):
        d.text((fx, 638), lab, font=_font("bold", 24), fill=TV_TXT); fx += 20
        s = f"{P(v):,.2f}"
        d.text((fx, 638), s, font=_font("bold", 24), fill=col); fx += d.textlength(s, font=_font("bold", 24)) + 16
    d.text((28, 676), "Gold Spot / U.S. Dollar", font=_font("bold", 20), fill=(120, 123, 134, 255), anchor="lm")
    # grid + price scale
    step_p = 10.0 / sc  # 10 dollar steps
    g = math.ceil(lo_ / step_p) * step_p
    while g < hi_:
        yy = y(g)
        if Y0 + 10 < yy < Y1 - 10:
            d.line([(X0, yy), (X1, yy)], fill=TV_GRID, width=1)
            d.text((W - 14, yy), f"{P(g):,.2f}", font=_font("bold", 22), fill=TV_TXT, anchor="rm")
        g += step_p
    for i in range(4, slots, 8):
        d.line([(x(i), Y0), (x(i), VY1)], fill=TV_GRID, width=1)
        hrs = 8 + (i * 15) // 60; mins = (i * 15) % 60
        d.text((x(i), 1478), f"{hrs:02d}:{mins:02d}", font=_font("bold", 22), fill=TV_TXT, anchor="mm")
    d.line([(X1 + 8, Y0 - 20), (X1 + 8, VY1)], fill=TV_GRID, width=2)
    d.line([(0, 1458), (W, 1458)], fill=TV_GRID, width=2)
    # volume + candles
    rv = random.Random(7)
    vols = [abs(cc[3] - cc[0]) * 3 + (cc[1] - cc[2]) * 1.2 + rv.random() * 0.4 for cc in cs]
    vmax = max(vols)
    bw = max(4, sw * 0.68)
    full = int(k)
    for i in range(min(n, full + 1)):
        o, hh, ll, c = cs[i]
        if i == full:  # forming candle
            f = k - full
            if f <= 0.02:
                break
            c = o + (c - o) * f; hh = max(o, c) + (hh - max(cs[i][0], cs[i][3])) * f; ll = min(o, c) - (min(cs[i][0], cs[i][3]) - ll) * f
        cl = TV_UP if c >= o else TV_DN
        xc = x(i)
        d.line([(xc, y(hh)), (xc, y(ll))], fill=cl, width=2)
        t, b = y(max(o, c)), y(min(o, c))
        d.rectangle([xc - bw / 2, t, xc + bw / 2, max(b, t + 2)], fill=cl)
        vh = vols[i] / vmax * (VY1 - VY0) * (1 if i < full else k - full)
        d.rectangle([xc - bw / 2, VY1 - vh, xc + bw / 2, VY1], fill=cl + (90,))
    # last price line + tag
    o, hh, ll, c = cs[i_cur]
    if i_cur == full and k - full > 0.02:
        c = o + (c - o) * (k - full)
    cl = TV_UP if c >= o else TV_DN
    ly = y(c)
    for xx in range(X0, X1, 14):
        d.line([(xx, ly), (xx + 7, ly)], fill=cl, width=2)
    d.rectangle([X1 + 10, ly - 18, W, ly + 18], fill=cl)
    d.text((W - 10, ly), f"{P(c):,.2f}", font=_font("black", 22), fill=(255, 255, 255, 255), anchor="rm")
    # titles + countdown
    if h.get("pre"):
        d.text((540, 250), h["pre"], font=_font("bold", 40), fill=TCOL["grey"], anchor="mm")
    tb = h.get("title_before", ["BUY OR SELL?", "white"]); ta = h.get("title_after") or tb
    t_, c_ = ta if revealed else tb
    _slam(im, t_, "anton", 150, 540, 390, TCOL.get(c_, TCOL["white"]), max(0.01, (-cd_left) / 0.5) if revealed else 1.0)
    d = ImageDraw.Draw(im)
    cx_, cy_, rr_ = 540, 540, 46
    d.ellipse([cx_ - rr_, cy_ - rr_, cx_ + rr_, cy_ + rr_], outline=(52, 58, 76, 255), width=8)
    frac = max(0.0, min(1.0, cd_left / cd))
    if frac > 0:
        d.arc([cx_ - rr_, cy_ - rr_, cx_ + rr_, cy_ + rr_], -90, -90 + 360 * frac, fill=TCOL["gold"], width=8)
        d.text((cx_, cy_), str(int(math.ceil(cd_left))), font=_font("anton", 54), fill=TCOL["white"], anchor="mm")
    else:
        d.text((cx_, cy_), "0", font=_font("anton", 54), fill=TCOL["red"], anchor="mm")
    if revealed:
        o, hh, ll, c = cs[pi]
        xc = x(pi)
        d.rounded_rectangle([xc - 34, y(hh) - 22, xc + 34, y(ll) + 22], 30, outline=(255, 214, 0, 255), width=5)
        if h.get("reveal_label"):
            _slam(im, h["reveal_label"], "black", 56, 540, 1560, TCOL["red"], (-cd_left) / 0.5)
            d = ImageDraw.Draw(im)
            # label in the empty space up and left, arrow down to the middle of the wick
            p_ = min(1.0, (-cd_left) / 0.5)
            if p_ > 0.5:
                wy = (y(min(o, c)) + y(ll)) / 2
                lx, ly_ = xc - 300, Y0 + 30
                d.line([(lx + 10, ly_ + 26), (xc - 4, wy)], fill=(255, 214, 0, 255), width=5)
                tw = d.textlength("LONG WICK", font=_font("black", 34))
                d.rounded_rectangle([lx - tw - 10, ly_ - 4, lx + 14, ly_ + 50], 14, fill=(255, 214, 0, 255))
                d.text((lx + 2, ly_ + 23), "LONG WICK", font=_font("black", 34), fill=(19, 23, 34, 255), anchor="rm")
    return im


STYLES["platform"] = platform

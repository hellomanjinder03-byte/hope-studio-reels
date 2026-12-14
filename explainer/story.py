"""Story series engine: "Gold from Zero: 30 Days with Aman".

Original 2D cartoon character (Aman, 22, teal jacket) drawn with cairo, night room scenes in gold and dark,
narrated story episodes. Used by goldreel.render() for specs with "format": "story".

Spec: {"format": "story", "lang": "hi"|"en", "beats": [{"vo", "cap", "scene", ...scene params, "hold"}]}
Scenes: sky, room, jargon, board, together, climb, follow, chart  (see SCENES below).
"""
import math, random
import cairocffi as cairo
import numpy as np
from PIL import Image, ImageDraw

import goldreel as G

W, H, FPS = G.W, G.H, G.FPS
OUT = (22, 18, 30)
SKIN = (205, 146, 104)
SKIN_D = (180, 122, 86)
HAIR = (34, 26, 30)
JACKET = (26, 150, 138)
JACKET_D = (18, 112, 104)
TEE = (240, 238, 232)
JEANS = (44, 58, 100)
SHOE = (245, 245, 245)
GOLDC = (226, 178, 52)
GREENC = (34, 214, 120)
REDC = (238, 64, 80)


def c(rgb, a=1.0):
    return (rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, a)


def ease(x):
    return G.ease(x)


def eob(x):
    return G.ease_out_back(x)


# ================================================================== character
def _shape(ctx, fill, lw):
    ctx.set_source_rgba(*c(fill)); ctx.fill_preserve()
    ctx.set_source_rgba(*c(OUT)); ctx.set_line_width(lw); ctx.stroke()


def _limb(ctx, p0, p1, w, col, lw):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_source_rgba(*c(OUT)); ctx.set_line_width(w + 2 * lw)
    ctx.move_to(*p0); ctx.line_to(*p1); ctx.stroke()
    ctx.set_source_rgba(*c(col)); ctx.set_line_width(w)
    ctx.move_to(*p0); ctx.line_to(*p1); ctx.stroke()


POSES = {  # (right upper, right bend, left upper, left bend) in degrees, 0 = arm hanging down
    "idle": (12, 8, 12, 8),
    "wave": (150, 25, 12, 8),
    "scratch": (150, 55, 12, 8),
    "shrug": (95, 60, 95, 60),
    "point": (88, 0, 12, 8),
    "cheer": (160, 10, 160, 10),
    "phone": (25, 110, 12, 8),
    "think": (30, 130, 12, 8),
}


def aman(ctx, x, y, s=1.0, pose="idle", expr="happy", t=0.0, back=False, blink_seed=0.0, walk=0.0):
    """Draw Aman standing with feet centre at (x, y). s = scale (1.0 is about 520 px tall)."""
    u = s
    lw = 5 * u
    bob = math.sin(t * 2.2) * 4 * u
    ctx.save()
    # shadow
    ctx.save(); ctx.translate(x, y + 4 * u); ctx.scale(1, 0.22)
    ctx.arc(0, 0, 95 * u, 0, 2 * math.pi); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.fill(); ctx.restore()
    # legs (walk swings them)
    sw = math.sin(walk * 7) * 14 * u if walk else 0
    hip_y = y - 165 * u + bob * 0.3
    for side, off in ((-1, -sw), (1, sw)):
        hx, fx = x + side * 30 * u, x + side * 34 * u + off
        _limb(ctx, (hx, hip_y), (fx, y - 28 * u), 44 * u, JEANS, lw)
        ctx.save(); ctx.translate(fx + side * 10 * u, y - 14 * u); ctx.scale(1, 0.6)
        ctx.arc(0, 0, 30 * u, 0, 2 * math.pi); ctx.restore(); _shape(ctx, SHOE, lw)
    # torso (jacket)
    top = y - 330 * u + bob
    ctx.move_to(x - 78 * u, top + 18 * u)
    ctx.curve_to(x - 82 * u, top + 90 * u, x - 76 * u, hip_y - 10 * u, x - 70 * u, hip_y + 12 * u)
    ctx.line_to(x + 70 * u, hip_y + 12 * u)
    ctx.curve_to(x + 76 * u, hip_y - 10 * u, x + 82 * u, top + 90 * u, x + 78 * u, top + 18 * u)
    ctx.curve_to(x + 50 * u, top - 4 * u, x - 50 * u, top - 4 * u, x - 78 * u, top + 18 * u)
    ctx.close_path(); _shape(ctx, JACKET, lw)
    if not back:
        # white tee between open jacket
        ctx.move_to(x - 24 * u, top + 4 * u); ctx.line_to(x + 24 * u, top + 4 * u)
        ctx.line_to(x + 18 * u, hip_y + 10 * u); ctx.line_to(x - 18 * u, hip_y + 10 * u); ctx.close_path()
        _shape(ctx, TEE, lw * 0.8)
        # small gold logo on tee (a candle)
        ctx.rectangle(x - 4 * u, top + 60 * u, 8 * u, 24 * u); ctx.set_source_rgba(*c(GOLDC)); ctx.fill()
        ctx.move_to(x, top + 52 * u); ctx.line_to(x, top + 92 * u); ctx.set_line_width(2.5 * u); ctx.stroke()
        # jacket cuffs line at hem
    ctx.move_to(x - 70 * u, hip_y - 6 * u); ctx.line_to(x - 26 * u, hip_y - 6 * u)
    ctx.move_to(x + 26 * u, hip_y - 6 * u); ctx.line_to(x + 70 * u, hip_y - 6 * u)
    ctx.set_source_rgba(*c(JACKET_D)); ctx.set_line_width(6 * u); ctx.stroke()
    # arms
    ru, rb, lu, lb = POSES.get(pose, POSES["idle"])
    if pose == "wave":
        rb = 25 + 22 * math.sin(t * 9)
    if pose == "cheer":
        ru += 6 * math.sin(t * 8); lu += 6 * math.sin(t * 8 + 1)
    hands = {}
    for side, a1, a2 in ((1, ru, rb), (-1, lu, lb)):
        if back:
            side = -side
        sh = (x + side * 72 * u, top + 30 * u)
        d1 = math.radians(a1); d2 = math.radians(a1 + a2)
        el = (sh[0] + side * math.sin(d1) * 82 * u, sh[1] + math.cos(d1) * 82 * u)
        ha = (el[0] + side * math.sin(d2) * 74 * u, el[1] + math.cos(d2) * 74 * u)
        _limb(ctx, sh, el, 36 * u, JACKET, lw)
        _limb(ctx, el, ha, 32 * u, JACKET, lw)
        ctx.arc(ha[0], ha[1], 19 * u, 0, 2 * math.pi); _shape(ctx, SKIN, lw * 0.8)
        hands[side] = ha
    if pose == "phone" and not back:
        hx, hy = hands[1]
        ctx.save(); ctx.translate(hx - 8 * u, hy - 30 * u); ctx.rotate(-0.15)
        _rr(ctx, -20 * u, -36 * u, 40 * u, 72 * u, 7 * u); _shape(ctx, (28, 28, 36), lw * 0.7)
        _rr(ctx, -15 * u, -29 * u, 30 * u, 56 * u, 4 * u); ctx.set_source_rgba(*c((40, 90, 80))); ctx.fill()
        ctx.restore()
    # neck + head
    hy = top - 92 * u
    ctx.rectangle(x - 18 * u, top - 22 * u, 36 * u, 30 * u); _shape(ctx, SKIN_D, lw * 0.6)
    tilt = {"confused": -0.10, "worried": 0.05}.get(expr, 0.0) + math.sin(t * 1.3) * 0.02
    ctx.save(); ctx.translate(x, hy); ctx.rotate(tilt)
    _head(ctx, u, lw, expr, t, back, blink_seed)
    ctx.restore()
    ctx.restore()


def _rr(ctx, x, y, w, h, r):
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    ctx.close_path()


def _head(ctx, u, lw, expr, t, back, blink_seed):
    R = 96 * u
    # ears
    for sx in (-1, 1):
        ctx.arc(sx * 92 * u, 10 * u, 20 * u, 0, 2 * math.pi); _shape(ctx, SKIN, lw)
    ctx.arc(0, 0, R, 0, 2 * math.pi); _shape(ctx, SKIN if not back else HAIR, lw)
    if back:
        return
    # hair: side part with a swept fringe
    ctx.move_to(-R * 0.98, 6 * u)
    ctx.curve_to(-R * 1.05, -R * 0.9, -R * 0.2, -R * 1.22, R * 0.45, -R * 1.05)
    ctx.curve_to(R * 1.05, -R * 0.85, R * 1.02, -R * 0.2, R * 0.97, 0)
    ctx.curve_to(R * 0.8, -R * 0.45, R * 0.45, -R * 0.55, R * 0.12, -R * 0.5)
    ctx.curve_to(-R * 0.25, -R * 0.42, -R * 0.55, -R * 0.65, -R * 0.62, -R * 0.35)
    ctx.curve_to(-R * 0.75, -R * 0.2, -R * 0.85, -R * 0.05, -R * 0.98, 6 * u)
    ctx.close_path(); _shape(ctx, HAIR, lw)
    # hair highlight
    ctx.move_to(-R * 0.3, -R * 0.88); ctx.curve_to(0, -R * 0.98, R * 0.3, -R * 0.95, R * 0.5, -R * 0.82)
    ctx.set_source_rgba(1, 1, 1, 0.18); ctx.set_line_width(7 * u); ctx.stroke()
    # blush
    for sx in (-1, 1):
        ctx.save(); ctx.translate(sx * 58 * u, 34 * u); ctx.scale(1, 0.55)
        ctx.arc(0, 0, 17 * u, 0, 2 * math.pi); ctx.set_source_rgba(0.93, 0.45, 0.45, 0.45); ctx.fill(); ctx.restore()
    # eyes with blink
    ph = (t + blink_seed) % 3.4
    open_ = 0.12 if 3.25 < ph < 3.4 else 1.0
    big = 1.18 if expr in ("shocked", "worried") else 1.0
    look = {"confused": (4, -3), "worried": (0, -2)}.get(expr, (0, 0))
    for sx in (-1, 1):
        ex, ey = sx * 34 * u, 2 * u
        ctx.save(); ctx.translate(ex, ey); ctx.scale(1, open_)
        ctx.arc(0, 0, 21 * u * big, 0, 2 * math.pi); ctx.restore(); _shape(ctx, (255, 255, 255), lw * 0.7)
        if open_ > 0.5:
            ctx.arc(ex + look[0] * u, ey + look[1] * u + 2 * u, 11 * u * big, 0, 2 * math.pi)
            ctx.set_source_rgba(*c(OUT)); ctx.fill()
            ctx.arc(ex + look[0] * u + 4 * u, ey + look[1] * u - 3 * u, 3.6 * u, 0, 2 * math.pi)
            ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    # eyebrows: soft arcs (inner y, peak y, outer y) relative to the eye line
    bro = {"happy": (-36, -44, -36), "excited": (-44, -54, -44), "proud": (-38, -46, -38),
           "worried": (-50, -46, -34), "confused": (-34, -40, -34), "shocked": (-52, -60, -50),
           "neutral": (-34, -38, -34)}.get(expr, (-36, -44, -36))
    for sx in (-1, 1):
        inner, peak, outer = bro
        if expr == "confused" and sx == 1:
            inner, peak, outer = -48, -58, -46
        ctx.move_to(sx * 16 * u, inner * u)
        ctx.curve_to(sx * 26 * u, peak * u, sx * 42 * u, peak * u, sx * 52 * u, outer * u)
        ctx.set_source_rgba(*c(OUT)); ctx.set_line_width(7 * u); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    # mouth
    my = 52 * u
    ctx.set_source_rgba(*c(OUT)); ctx.set_line_width(5 * u)
    if expr in ("happy", "proud"):
        ctx.arc(0, my - 14 * u, 22 * u, 0.25 * math.pi, 0.75 * math.pi); ctx.stroke()
    elif expr in ("excited", "shocked"):
        ctx.save(); ctx.translate(0, my); ctx.scale(1, 0.85 if expr == "excited" else 1.1)
        if expr == "excited":
            ctx.move_to(-22 * u, -6 * u); ctx.curve_to(-18 * u, 24 * u, 18 * u, 24 * u, 22 * u, -6 * u); ctx.close_path()
        else:
            ctx.arc(0, 0, 13 * u, 0, 2 * math.pi)
        ctx.restore()
        ctx.set_source_rgba(0.35, 0.08, 0.12, 1); ctx.fill_preserve()
        ctx.set_source_rgba(*c(OUT)); ctx.stroke()
    elif expr == "worried":
        ctx.move_to(-18 * u, my + 4 * u)
        for k in range(4):
            ctx.curve_to((-14 + 9 * k) * u, my - 4 * u, (-9 + 9 * k) * u, my + 8 * u, (-9 + 9 * (k + 1)) * u, my + 4 * u)
        ctx.stroke()
        # sweat drop
        ctx.move_to(78 * u, -40 * u); ctx.curve_to(70 * u, -18 * u, 76 * u, -8 * u, 84 * u, -8 * u)
        ctx.curve_to(92 * u, -8 * u, 96 * u, -18 * u, 78 * u, -40 * u)
        ctx.set_source_rgba(0.6, 0.85, 1, 0.95); ctx.fill_preserve(); ctx.set_source_rgba(*c(OUT)); ctx.set_line_width(3 * u); ctx.stroke()
    elif expr == "confused":
        ctx.move_to(-16 * u, my + 2 * u); ctx.line_to(16 * u, my - 6 * u); ctx.stroke()
    else:
        ctx.move_to(-14 * u, my); ctx.line_to(14 * u, my); ctx.stroke()


# ================================================================== drawing helpers
class Frame:
    def __init__(self):
        self.surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
        self.ctx = cairo.Context(self.surf)
        self.ctx.set_antialias(cairo.ANTIALIAS_BEST)

    def pil(self):
        buf = self.surf.get_data()
        a = np.ndarray((H, W, 4), np.uint8, buf)
        return Image.fromarray(a[:, :, [2, 1, 0]].copy(), "RGB").convert("RGBA")


def grad(ctx, top, bot, y0=0, y1=H):
    g = cairo.LinearGradient(0, y0, 0, y1)
    g.add_color_stop_rgb(0, *[v / 255 for v in top]); g.add_color_stop_rgb(1, *[v / 255 for v in bot])
    ctx.set_source(g); ctx.rectangle(0, y0, W, y1 - y0); ctx.fill()


def glow(ctx, x, y, r, rgb, a=0.5):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, a)
    g.add_color_stop_rgba(1, rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, 0)
    ctx.set_source(g); ctx.arc(x, y, r, 0, 2 * math.pi); ctx.fill()


def skyline(ctx, base, seed=3, col=(14, 12, 24), lit=0.25):
    rnd = random.Random(seed)
    x = -20
    while x < W + 20:
        w = rnd.randint(50, 120); h = rnd.randint(120, 360)
        ctx.rectangle(x, base - h, w, h + 400); ctx.set_source_rgb(*[v / 255 for v in col]); ctx.fill()
        for wy in range(int(base - h + 16), int(base - 10), 26):
            for wx in range(x + 10, x + w - 10, 20):
                if rnd.random() < lit:
                    ctx.rectangle(wx, wy, 8, 12); ctx.set_source_rgba(1, 0.82, 0.4, 0.75); ctx.fill()
        x += w + rnd.randint(0, 8)


def candle(ctx, x, y, h, up, w=16, a=1.0):
    col = GREENC if up else REDC
    ctx.move_to(x, y - h / 2 - h * 0.35); ctx.line_to(x, y + h / 2 + h * 0.35)
    ctx.set_source_rgba(*c(col, a * 0.9)); ctx.set_line_width(2.5); ctx.stroke()
    ctx.rectangle(x - w / 2, y - h / 2, w, h); ctx.set_source_rgba(*c(col, a)); ctx.fill()


# digits as 5x7 dot matrices, used to form numbers out of candles
DIG = {"0": ["01110", "10001", "10011", "10101", "11001", "10001", "01110"],
       "1": ["00100", "01100", "00100", "00100", "00100", "00100", "01110"],
       "2": ["01110", "10001", "00001", "00110", "01000", "10000", "11111"],
       "3": ["11110", "00001", "00001", "01110", "00001", "00001", "11110"]}


def text(im, parts, size, cx, cy, kind="bold", alpha=1.0, track=0):
    f = G.font(kind, size)
    if track:
        d = ImageDraw.Draw(im)
        s = parts[0][0]; col = parts[0][1]
        ws = [d.textlength(ch, font=f) for ch in s]; tw = sum(ws) + track * (len(s) - 1)
        lay = Image.new("RGBA", (int(tw) + 40, size + 60), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        x = 20
        for ch, w in zip(s, ws):
            dl.text((x, 10), ch, font=f, fill=col + (255,)); x += w + track
        G.paste_center(im, lay, cx, cy, alpha=alpha)
        return
    G.paste_center(im, G.text_img(parts, f), cx, cy, alpha=alpha)


def pill_img(txt, fg, bg, size=40, pad=26):
    f = G.font("bold", size)
    tw = ImageDraw.Draw(Image.new("RGBA", (1, 1))).textlength(txt, font=f)
    im = Image.new("RGBA", (int(tw) + 2 * pad, size + 34), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, im.width - 1, im.height - 1], radius=im.height // 2, fill=bg + (255,), outline=GOLDC + (255,), width=3)
    d.text((pad, 12), txt, font=f, fill=fg + (255,))
    return im


TICK = ["XAU/USD  +0.84%", "DXY  -0.21%", "XAG/USD  +1.12%", "US10Y  -0.03"]


def ticker(im, t):
    d = ImageDraw.Draw(im)
    d.rectangle([0, H - 420, W, H - 372], fill=(10, 10, 14, 235))
    f = G.font("bold", 28)
    s = "     ".join(TICK * 3)
    x = 40 - (t * 90) % 900
    d.text((x, H - 412), s, font=f, fill=(210, 210, 215, 255))


# ================================================================== scenes
def room_bg(ctx, t, dim=0.0, labels=("LONDON", "NEW YORK", "DUBAI")):
    grad(ctx, (46, 36, 66), (24, 20, 36))
    # window
    wx, wy, ww, wh = 560, 330, 400, 420
    ctx.rectangle(wx, wy, ww, wh); ctx.set_source_rgb(0.05, 0.05, 0.12); ctx.fill()
    ctx.save(); ctx.rectangle(wx, wy, ww, wh); ctx.clip()
    grad(ctx, (20, 22, 50), (40, 30, 70), wy, wy + wh)
    ctx.arc(wx + 300, wy + 110, 46, 0, 2 * math.pi); ctx.set_source_rgb(0.98, 0.95, 0.85); ctx.fill()
    glow(ctx, wx + 300, wy + 110, 140, (255, 240, 200), 0.25)
    skyline(ctx, wy + wh, seed=5, col=(16, 14, 30), lit=0.3)
    ctx.restore()
    ctx.rectangle(wx, wy, ww, wh); ctx.set_source_rgb(*[v / 255 for v in OUT]); ctx.set_line_width(10); ctx.stroke()
    ctx.move_to(wx + ww / 2, wy); ctx.line_to(wx + ww / 2, wy + wh); ctx.set_line_width(7); ctx.stroke()
    # curtains
    for cx0, sgn in ((wx - 30, 1), (wx + ww + 30, -1)):
        ctx.move_to(cx0, wy - 30); ctx.line_to(cx0 + sgn * 70, wy - 30)
        ctx.curve_to(cx0 + sgn * 40, wy + 200, cx0 + sgn * 70, wy + 330, cx0 + sgn * 50, wy + wh + 40)
        ctx.line_to(cx0, wy + wh + 40); ctx.close_path()
        ctx.set_source_rgb(0.33, 0.16, 0.26); ctx.fill_preserve(); ctx.set_source_rgb(*[v / 255 for v in OUT]); ctx.set_line_width(5); ctx.stroke()
    # clocks
    for i, lab in enumerate(labels):
        cx0, cy0 = 120 + i * 150, 330
        ctx.arc(cx0, cy0, 44, 0, 2 * math.pi); ctx.set_source_rgb(0.94, 0.92, 0.86); ctx.fill_preserve()
        ctx.set_source_rgb(*[v / 255 for v in OUT]); ctx.set_line_width(5); ctx.stroke()
        for a, L, wdt in (((t * 0.4 + i * 1.7) % (2 * math.pi), 24, 5), ((t * 3 + i) % (2 * math.pi), 34, 3)):
            ctx.move_to(cx0, cy0); ctx.line_to(cx0 + L * math.sin(a), cy0 - L * math.cos(a))
            ctx.set_line_width(wdt); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    # floor + desk
    ctx.rectangle(0, 1180, W, H); ctx.set_source_rgb(0.12, 0.10, 0.16); ctx.fill()
    ctx.rectangle(560, 960, 480, 520); ctx.set_source_rgb(0.22, 0.16, 0.18); ctx.fill_preserve()
    ctx.set_source_rgb(*[v / 255 for v in OUT]); ctx.set_line_width(6); ctx.stroke()
    ctx.rectangle(540, 940, 520, 34); ctx.set_source_rgb(0.30, 0.22, 0.22); ctx.fill_preserve(); ctx.stroke()
    ctx.arc(800, 1150, 12, 0, 2 * math.pi); ctx.set_source_rgb(0.85, 0.65, 0.3); ctx.fill()
    # laptop with a live gold chart
    ctx.rectangle(640, 780, 300, 170); ctx.set_source_rgb(0.08, 0.08, 0.1); ctx.fill_preserve(); ctx.set_line_width(6)
    ctx.set_source_rgb(*[v / 255 for v in OUT]); ctx.stroke()
    rnd = random.Random(int(t * 2))
    p = 0
    for k in range(13):
        up = random.Random(k * 7 + int(t)).random() > 0.45
        h = 10 + random.Random(k * 3).random() * 22
        p += (-1 if up else 1) * h * 0.4
        candle(ctx, 660 + k * 21, 880 + p * 0.6, h, up, w=10)
    ctx.rectangle(600, 940, 380, 10); ctx.set_source_rgb(0.2, 0.2, 0.24); ctx.fill()
    # lamp glow + mug
    glow(ctx, 1000, 820, 260, (255, 200, 120), 0.22 * (1 - dim))
    ctx.rectangle(980, 880, 40, 60); ctx.set_source_rgb(0.95, 0.95, 0.92); ctx.fill_preserve(); ctx.set_line_width(4)
    ctx.set_source_rgb(*[v / 255 for v in OUT]); ctx.stroke()
    if dim:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0, 0, 0, dim); ctx.fill()


def sc_sky(F, lt, D, b, T):
    """Night sky. Candles drift then gather into a number (b["number"])."""
    ctx = F.ctx
    grad(ctx, (14, 14, 32), (46, 30, 64))
    ctx.arc(820, 360, 60, 0, 2 * math.pi); ctx.set_source_rgb(0.98, 0.95, 0.86); ctx.fill()
    glow(ctx, 820, 360, 220, (255, 240, 200), 0.25)
    num = str(b.get("number", "30"))
    pts = []
    for di, ch in enumerate(num):
        for r, row in enumerate(DIG[ch]):
            for cc, v in enumerate(row):
                if v == "1":
                    pts.append((250 + di * 330 + cc * 54, 470 + r * 70))
    rnd = random.Random(9)
    k = ease(min(1, max(0, (lt - 0.4) / 1.6)))
    for i, (tx, ty) in enumerate(pts):
        sx, sy = rnd.uniform(60, W - 60), rnd.uniform(300, 1100)
        x = sx + (tx - sx) * k + math.sin(T * 1.5 + i) * 6 * (1 - k)
        y = sy + (ty - sy) * k + math.cos(T * 1.2 + i) * 8 * (1 - k)
        candle(ctx, x, y, 40, (i * 7) % 3 != 0, w=22)
    if k > 0.95:
        glow(ctx, 540, 720, 420, GREENC, 0.10)
    skyline(ctx, 1330, seed=2, col=(12, 10, 22), lit=0.2)
    ctx.rectangle(0, 1330, W, H); ctx.set_source_rgb(0.05, 0.04, 0.08); ctx.fill()
    aman(ctx, 540, 1460, 0.62, back=True, t=T)
    im = F.pil(); ticker(im, T)
    return im


def clock_labels(im, labels=("LONDON", "NEW YORK", "DUBAI")):
    for i, lab in enumerate(labels):
        text(im, [(lab, (225, 222, 230))], 22, 120 + i * 150, 395, shadow=False) if False else \
            G.paste_center(im, G.text_img([(lab, (225, 222, 230))], G.font("bold", 22)), 120 + i * 150, 398)


def sc_room(F, lt, D, b, T):
    """Aman in his room. Optional big name title and a sub label."""
    ctx = F.ctx
    room_bg(ctx, T)
    ent = eob(min(1, lt / 0.6))
    x = 330 + (1 - ent) * -400
    aman(ctx, x, 1440, 1.0, b.get("pose", "wave"), b.get("expr", "happy"), T, blink_seed=1.3)
    im = F.pil(); clock_labels(im)
    if b.get("name"):
        a = ease(min(1, (lt - 0.2) / 0.5))
        text(im, [(b["name"], GOLDC)], 150, 540, 520 - 40 * (1 - a), kind="anton", alpha=a, track=34)
        if b.get("sub"):
            a2 = ease(min(1, (lt - 0.6) / 0.4))
            G.paste_center(im, pill_img(b["sub"], (20, 20, 24), GOLDC, 34), 540, 640, alpha=a2)
    ticker(im, T)
    return im


def sc_jargon(F, lt, D, b, T):
    """Jargon words swirl around a worried Aman; red chart lines in the back."""
    ctx = F.ctx
    room_bg(ctx, T, dim=0.55)
    rnd = random.Random(4)
    for k in range(3):
        ctx.move_to(0, 700 + k * 140)
        for x in range(0, W + 40, 40):
            ctx.line_to(x, 700 + k * 140 + math.sin(x / 90 + T * 2 + k) * 40)
        ctx.set_source_rgba(0.93, 0.25, 0.32, 0.35); ctx.set_line_width(4); ctx.stroke()
    aman(ctx, 540, 1440, 1.0, "scratch", "worried", T, blink_seed=0.4)
    im = F.pil(); clock_labels(im)
    words = b.get("words", ["STOP LOSS", "LIQUIDITY", "ORDER BLOCK", "RSI", "LOT SIZE", "LEVERAGE", "FVG", "MARGIN CALL", "PIPS", "SPREAD"])
    n = len(words)
    for i, w in enumerate(words):
        appear = 0.15 + i * (max(0.6, D - 1.0) / n)
        if lt < appear:
            continue
        a = ease(min(1, (lt - appear) / 0.25))
        ang = i * 2.399 + T * 0.35
        r = 300 + (i % 3) * 70
        x = 540 + math.cos(ang) * r * 0.95
        y = 840 + math.sin(ang) * r * 0.75
        G.paste_center(im, pill_img(w, (245, 245, 245), (18, 16, 24), 36), x, y, scale=0.7 + 0.3 * a, alpha=a)
    return im


def board_img(n_days, lit, title):
    cols = 6; rows = math.ceil(n_days / cols)
    cw = 96; wdt = cols * cw + 60; hgt = rows * 84 + 170
    im = Image.new("RGBA", (wdt, hgt), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, wdt - 1, hgt - 1], radius=22, fill=(240, 228, 196, 255), outline=OUT + (255,), width=6)
    d.rounded_rectangle([20, 18, wdt - 21, 120], radius=14, fill=(24, 20, 30, 255))
    f1 = G.font("anton", 56); f2 = G.font("bold", 26); fn = G.font("bold", 34)
    tw = d.textlength(title[0], font=f1); d.text(((wdt - tw) / 2, 18), title[0], font=f1, fill=GOLDC + (255,))
    tw = d.textlength(title[1], font=f2); d.text(((wdt - tw) / 2, 86), title[1], font=f2, fill=(230, 230, 230, 255))
    for k in range(n_days):
        r, cc = divmod(k, cols)
        x0, y0 = 30 + cc * cw, 140 + r * 84
        on = k < lit
        d.rounded_rectangle([x0, y0, x0 + cw - 14, y0 + 68], radius=12, fill=(GOLDC if on else (210, 196, 160)) + (255,),
                            outline=(120, 90, 30, 255), width=3)
        s = str(k + 1); tw = d.textlength(s, font=fn)
        d.text((x0 + (cw - 14 - tw) / 2, y0 + 12), s, font=fn, fill=(30, 24, 20, 255))
    return im


def sc_board(F, lt, D, b, T):
    """The 30 day challenge board pops in, then 3 promise pills."""
    ctx = F.ctx
    room_bg(ctx, T, dim=0.35)
    aman(ctx, 820, 1460, 0.8, "point" if lt < D * 0.6 else "cheer", "excited", T)
    im = F.pil(); clock_labels(im)
    n = b.get("days", 30)
    lit = int(min(n, max(0, (lt - 0.3) / 0.9 * n)))
    title = b.get("title", ["30 DAY", "GOLD TRADING CHALLENGE"])
    bi = board_img(n, lit, title)
    a = eob(min(1, lt / 0.5))
    G.paste_center(im, bi, 400, 760, scale=0.55 + 0.45 * a, alpha=min(1, lt / 0.3))
    for i, p in enumerate(b.get("pills", [])):
        st = D * 0.4 + i * 0.45
        if lt > st:
            a = eob(min(1, (lt - st) / 0.35))
            G.paste_center(im, pill_img(p, GOLDC, (20, 18, 26), 40), 400 + (1 - a) * -260, 1130 + i * 86, alpha=min(1.0, a))
    return im


def sc_together(F, lt, D, b, T):
    """Aman and YOU side by side, two progress bars at Day 0."""
    ctx = F.ctx
    grad(ctx, (38, 30, 60), (20, 16, 30))
    glow(ctx, 540, 900, 520, GOLDC, 0.12)
    ctx.rectangle(0, 1330, W, H); ctx.set_source_rgb(0.08, 0.07, 0.11); ctx.fill()
    aman(ctx, 360, 1400, 0.85, "wave", "happy", T)
    # YOU: a glowing phone with the viewer's silhouette
    a = ease(min(1, (lt - 0.4) / 0.5))
    ctx.save(); ctx.translate(740, 1060 + (1 - a) * 80)
    _rr(ctx, -120, -230, 240, 460, 34); ctx.set_source_rgba(0.08, 0.08, 0.1, a); ctx.fill_preserve()
    ctx.set_source_rgba(*c(GOLDC, a)); ctx.set_line_width(6); ctx.stroke()
    ctx.arc(0, -60, 58, 0, 2 * math.pi); ctx.set_source_rgba(*c(GOLDC, 0.85 * a)); ctx.fill()
    ctx.move_to(-95, 120); ctx.curve_to(-90, 20, 90, 20, 95, 120); ctx.close_path(); ctx.fill()
    ctx.restore()
    im = F.pil()
    lab = b.get("labels", ["AMAN", "YOU"])
    for i, (x, l) in enumerate(((360, lab[0]), (740, lab[1]))):
        G.paste_center(im, pill_img(l, (20, 18, 26), GOLDC, 40), x, 560, alpha=min(1, lt / 0.4))
        d = ImageDraw.Draw(im)
        fill = min(1, max(0, (lt - D * 0.55) / 0.8)) * 0.07
        d.rounded_rectangle([x - 150, 630, x + 150, 662], radius=16, fill=(40, 36, 52, 255), outline=GOLDC + (255,), width=3)
        d.rounded_rectangle([x - 148, 632, x - 148 + int(296 * max(0.02, fill)), 660], radius=14, fill=GREENC + (255,))
        text(im, [(b.get("day_label", "DAY 0 / 30"), (220, 220, 225))], 30, x, 700)
    return im


def sc_climb(F, lt, D, b, T):
    """Gold bar staircase. Aman climbs, the day counter runs to the goal."""
    ctx = F.ctx
    grad(ctx, (30, 22, 48), (60, 40, 70))
    glow(ctx, 540, 380, 380, GOLDC, 0.18)
    n = 14
    prog = ease(min(1, lt / max(1.0, D - 0.6)))
    cam = prog * 900
    ctx.save(); ctx.translate(0, cam)
    steps = []
    for i in range(n):
        x = 250 + (i % 2) * 120 + math.sin(i * 0.9) * 180
        y = 1560 - i * 150
        steps.append((x, y))
        ctx.save(); ctx.translate(x, y)
        ctx.move_to(-110, 0); ctx.line_to(110, 0); ctx.line_to(90, -46); ctx.line_to(-90, -46); ctx.close_path()
        g = cairo.LinearGradient(0, -46, 0, 0); g.add_color_stop_rgb(0, 1, 0.86, 0.42); g.add_color_stop_rgb(1, 0.78, 0.56, 0.16)
        ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*[v / 255 for v in OUT]); ctx.set_line_width(5); ctx.stroke()
        ctx.move_to(-60, -30); ctx.line_to(40, -30); ctx.set_source_rgba(1, 1, 1, 0.45); ctx.set_line_width(5); ctx.stroke()
        ctx.restore()
    pos = prog * (n - 2)
    i0 = int(pos); fr = pos - i0
    x = steps[i0][0] + (steps[i0 + 1][0] - steps[i0][0]) * fr
    y = steps[i0][1] + (steps[i0 + 1][1] - steps[i0][1]) * fr - 46 - math.sin(fr * math.pi) * 40
    aman(ctx, x, y, 0.55, "cheer" if prog > 0.97 else "idle", "excited", T, walk=T)
    ctx.restore()
    im = F.pil()
    goal = b.get("goal", 30)
    day = max(1, int(round(prog * goal)))
    text(im, [(b.get("day_word", "DAY"), (230, 230, 230))], 44, 540, 330)
    text(im, [(str(day), GOLDC)], 170, 540, 440, kind="anton")
    return im


def sc_follow(F, lt, D, b, T):
    """Spotlight on Aman, follow button flips to following, then a 'Day 1 tomorrow' card."""
    ctx = F.ctx
    grad(ctx, (40, 30, 64), (22, 18, 34))
    glow(ctx, 540, 1000, 430, (255, 230, 150), 0.30)
    ctx.arc(540, 1000, 300, 0, 2 * math.pi); ctx.set_source_rgba(0.98, 0.9, 0.62, 0.9); ctx.fill()
    ctx.save(); ctx.translate(540, 1330); ctx.scale(1, 0.18); ctx.arc(0, 0, 330, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(0.12, 0.1, 0.16); ctx.fill()
    aman(ctx, 540, 1320, 0.85, "wave", "excited", T)
    im = F.pil()
    flip = lt > D * 0.35
    lab = b.get("following" if flip else "follow", "✓ FOLLOWING" if flip else "+ FOLLOW")
    sc = eob(min(1, (lt - (D * 0.35 if flip else 0.1)) / 0.3))
    G.paste_center(im, pill_img(lab, (20, 18, 26), GOLDC, 46, 34), 540, 420, scale=max(0.3, sc))
    if lt > D * 0.6:
        a = eob(min(1, (lt - D * 0.6) / 0.4))
        card = Image.new("RGBA", (300, 230), (0, 0, 0, 0)); d = ImageDraw.Draw(card)
        d.rounded_rectangle([0, 0, 299, 229], radius=22, fill=(250, 250, 248, 255), outline=OUT + (255,), width=6)
        d.rounded_rectangle([0, 0, 299, 66], radius=22, fill=(214, 48, 64, 255))
        d.rectangle([0, 40, 299, 66], fill=(214, 48, 64, 255))
        f1 = G.font("bold", 34); f2 = G.font("anton", 92)
        top = b.get("card_top", "TOMORROW"); tw = d.textlength(top, font=f1); d.text(((300 - tw) / 2, 12), top, font=f1, fill=(255, 255, 255, 255))
        dl = "DAY " + str(b.get("day", 1)); tw = d.textlength(dl, font=f2); d.text(((300 - tw) / 2, 74), dl, font=f2, fill=(30, 26, 36, 255))
        G.paste_center(im, card, 540, 640, scale=a)
    return im


def _chart_bg(F, T):
    ctx = F.ctx
    grad(ctx, (22, 20, 32), (12, 12, 18))
    glow(ctx, 540, 860, 600, GOLDC, 0.07)
    _rr(ctx, 50, 470, 980, 760, 30); ctx.set_source_rgba(0.06, 0.06, 0.09, 1); ctx.fill_preserve()
    ctx.set_source_rgba(*c(GOLDC, 0.6)); ctx.set_line_width(3); ctx.stroke()


def sc_chart(F, lt, D, b, T):
    """Aman learns on a real chart. Uses the episode "path" candles. Beat keys: draw (meta name or index),
    level {at, label, note}, tag {at, text, col}, arrow {at, dir}, expr, pose. Earlier chart marks stay."""
    st = b["_chart"]
    ch, meta, candles = st["chart"], st["meta"], st["candles"]
    _chart_bg(F, T)
    aman(F.ctx, 905, 1450, 0.42, b.get("pose", "point"), b.get("expr", "confused"), T, blink_seed=0.7)
    im = F.pil()
    d = ImageDraw.Draw(im)
    def idx(v):
        return meta[v] if isinstance(v, str) else int(v)
    def price(v):
        return meta[v] if isinstance(v, str) else float(v)
    k0, k1 = b["_k0"], b["_k1"]
    k = k0 + (k1 - k0) * ease(min(1, lt / max(0.4, D * 0.7)))
    for g in range(5):
        yy = ch.y0 + (ch.y1 - ch.y0) * g / 4
        d.line([(ch.x0, yy), (ch.x1, yy)], fill=(38, 38, 48, 255), width=2)
    ch.draw(d, k, grid=False)
    for i, lv in enumerate(b["_levels"]):
        a = 1.0 if lv is not b.get("level") else ease(min(1, lt / 0.4))
        y = ch.y(price(lv["at"]))
        x = ch.x0
        while x < ch.x0 + (ch.x1 - ch.x0) * a:
            d.line([(x, y), (min(x + 22, ch.x1), y)], fill=GOLDC + (255,), width=4); x += 36
        dy = -34 if lv.get("above") else 34
        G.paste_center(im, pill_img(lv["label"], (20, 18, 26), GOLDC, 30, 18), ch.x0 + 140, y + dy, alpha=a)
        if lv.get("note"):
            G.paste_center(im, G.text_img([(lv["note"], (235, 235, 240))], G.font("bold", 30)), ch.x0 + 470, y + dy, alpha=a)
    if b.get("tag"):
        tg = b["tag"]; i = idx(tg["at"]); a = eob(min(1, max(0, (lt - D * 0.4) / 0.35)))
        col = {"red": REDC, "green": GREENC, "gold": GOLDC}.get(tg.get("col", "red"), REDC)
        G.paste_center(im, G.tag_img(tg["text"], col), min(max(ch.x(i), 220), 860), ch.y(candles[i][2]) + 70 + tg.get("dy", 0), scale=max(0.01, a), alpha=min(1, a * 2))
    if b.get("arrow") and lt > D * 0.5:
        ar = b["arrow"]; i = idx(ar["at"])
        im.alpha_composite(G.arrow_layer(min(ch.x(i) + 20, 800), ch.y(candles[i][3]), ar.get("dir", "up") == "up", 110))
    if b.get("headline"):
        G.paste_center(im, G.title_img(b["headline"]), 540, 380)
    return im


def sc_rules(F, lt, D, b, T):
    """Step by step rules card; each item lights up as the voice reaches it. Aman points at it."""
    _chart_bg(F, T)
    F.ctx.rectangle(0, 0, W, H); F.ctx.set_source_rgba(0, 0, 0, 0.35); F.ctx.fill()
    aman(F.ctx, 880, 1460, 0.5, "point" if lt < D - 0.6 else "cheer", "excited", T)
    im = F.pil()
    items = b["items"]; n = len(items)
    Dn = max(0.5, D - 0.8)
    k = sum(1 for i in range(n) if lt >= 0.35 + Dn * (0.1 + 0.85 * i / n))
    card = G.rules_card(b["title"], items, shown=k if lt < Dn + 0.5 else None)
    G.paste_center(im, card, 540, 860 + (1 - eob(min(1, lt / 0.45))) * 200, alpha=min(1, lt / 0.25))
    return im


SCENES = {"sky": sc_sky, "chart": sc_chart, "rules": sc_rules, "room": sc_room, "jargon": sc_jargon, "board": sc_board,
          "together": sc_together, "climb": sc_climb, "follow": sc_follow}


def render_story(spec, voice):
    """Returns (frame(t) -> PIL RGBA, total seconds, ticks) for goldreel.render()."""
    beats = spec["beats"]
    spans, t = [], 0.25
    for bt, (_, _, dur, _) in zip(beats, voice):
        d = dur + bt.get("hold", 0.3)
        spans.append((t if spans else 0.0, t + d, bt)); t += d
    total = t + 0.4
    if spec.get("path"):
        candles, meta = G.path_candles(spec["path"], spec.get("seed", 4))
        chart = G.Chart(candles, (90, 560, 1000, 1150))
        st = {"chart": chart, "meta": meta, "candles": candles}
        k, levels = 0.0, []
        for _, _, bt in spans:
            if bt["scene"] != "chart":
                continue
            bt["_chart"] = st; bt["_k0"] = k
            dr = bt.get("draw")
            if dr is not None:
                i = meta[dr] if isinstance(dr, str) and not dr.endswith("_pre") else (meta[dr[:-4]] if isinstance(dr, str) else int(dr))
                k = float(i if isinstance(dr, str) and dr.endswith("_pre") else i + 1)
            bt["_k1"] = k
            if bt.get("level"):
                levels = levels + [bt["level"]]
            bt["_levels"] = levels
    F = Frame()
    fade = 0.22

    def frame(tt):
        idx = next((i for i, (s, e, _) in enumerate(spans) if tt < e), len(spans) - 1)
        s, e, bt = spans[idx]
        lt = tt - s
        im = SCENES[bt["scene"]](F, lt, e - s, bt, tt)
        if idx > 0 and lt < fade:  # quick dip from black between scenes
            k = 1 - lt / fade
            im.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, int(200 * k))))
        handle = G.HANDLES.get(spec.get("lang", "en"), "")
        if handle:
            text(im, [(handle, (200, 200, 205))], 26, 540, 1612, kind="bold", alpha=0.55)
        return im

    ticks = [s for s, _, _ in spans[1:]]
    return frame, total, ticks

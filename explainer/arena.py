"""BULL vs BEAR ARENA: the Aman series rebuilt as a live market simulation (owner, 16 Dec 2026 23:42:
"rebuild day 3 and day 4 ... make the graphics good, I don't want it to look cheap", after studying why @wot.daily's
squeeze reel feels so detailed: SIMULATE, DON'T ILLUSTRATE).

Our own world: a dark gold trading arena. A big candlestick chart floats on a glass panel. Under it stand BULL (the
buyers, emerald) and BEAR (the sellers, crimson), our own mascot designs, with AMAN between them. Every candle is made
by one of them: when a green candle grows, Bull lifts and an energy beam runs from his hooves into the candle; when a
red candle grows, Bear slams down. Live counters, tags and stamps prove each step with numbers.

Episode file: arena_eps/<id>.py defines EP = {"beats": [callable, ...], "en": {...}, "hi": {...}}.
Each beat callable gets a Ctx and draws the chart and overlays; the engine draws the arena, characters and captions.
python3 arena.py <episode> <en|hi> out.mp4   |   python3 arena.py <episode> <lang> still out.jpg t1 t2 ...
"""
import importlib, math, os, random, subprocess, sys, tempfile, zlib
import numpy as np
import cairocffi as cairo

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import story as ST
import newsreel

W, H, FPS = 1080, 1920, 30
INK = (0.06, 0.06, 0.10)
GOLD = (0.98, 0.78, 0.30)
GOLD2 = (0.86, 0.60, 0.16)
UP = (0.16, 0.86, 0.56)
DN = (1.00, 0.30, 0.38)
WHITE = (0.97, 0.97, 1.0)
MUTED = (0.62, 0.66, 0.78)

# chart panel (inside the IG safe area: top 190, bottom 1400, right column x > 950 from y 940)
PX, PY, PW, PH = 58, 610, 964, 470


def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def ease(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def eout(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3


def eob(x):
    x = clamp(x)
    c1 = 1.9
    return 1 + (c1 + 1) * (x - 1) ** 3 + c1 * (x - 1) ** 2


def seg(f, a, b):
    return clamp((f - a) / max(1e-6, b - a))


def rr(c, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    c.close_path()


def font(c, size, kind="bold"):
    if kind == "anton":
        c.select_font_face("Anton", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    else:
        c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL,
                           cairo.FONT_WEIGHT_BOLD if kind == "bold" else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)


def text(c, s, x, y, size, col=WHITE, a=1.0, kind="bold", anchor="c", maxw=None):
    font(c, size, kind)
    if maxw:
        while c.text_extents(s)[4] > maxw and size > 12:
            size -= 2; font(c, size, kind)
    e = c.text_extents(s)
    dx = {"c": -e[4] / 2 - e[0], "l": -e[0], "r": -e[4] - e[0]}[anchor]
    c.move_to(x + dx, y); c.set_source_rgba(*col[:3], a); c.show_text(s); c.new_path()
    return e[4]


def pill(c, s, x, y, k, bg=GOLD, fg=INK, size=30, pad=18, glow=True):
    """a label that pops in (k 0..1) centred on x, baseline about y"""
    if k <= 0.01:
        return
    sc = eob(k)
    font(c, size, "bold"); tw = c.text_extents(s)[4]
    w, h = tw + pad * 2, size * 1.55
    c.save(); c.translate(x, y); c.scale(sc, sc)
    if glow:
        for g, a in ((14, 0.10), (7, 0.16)):
            rr(c, -w / 2 - g, -h / 2 - g, w + 2 * g, h + 2 * g, h / 2 + g); c.set_source_rgba(*bg[:3], a * min(1, k)); c.fill()
    rr(c, -w / 2, -h / 2, w, h, h / 2); c.set_source_rgba(*bg[:3], min(1, k)); c.fill()
    text(c, s, 0, size * 0.36, size, fg, min(1, k))
    c.restore()


# ------------------------------------------------------------------ arena background
def make_bg():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, 0.035, 0.045, 0.09); g.add_color_stop_rgb(0.55, 0.05, 0.06, 0.12)
    g.add_color_stop_rgb(1, 0.02, 0.025, 0.05)
    c.set_source(g); c.paint()
    # big soft gold glow behind the chart and a cool glow at the stage
    for cx, cy, r, col, a in ((540, 820, 760, GOLD, 0.10), (540, 1420, 620, (0.35, 0.45, 1.0), 0.07)):
        rg = cairo.RadialGradient(cx, cy, 0, cx, cy, r)
        rg.add_color_stop_rgba(0, *col, a); rg.add_color_stop_rgba(1, *col, 0)
        c.set_source(rg); c.paint()
    # light beams from the top
    for bx, ang, a in ((180, 0.20, 0.05), (540, 0.0, 0.06), (900, -0.20, 0.05)):
        c.save(); c.translate(bx, -40); c.rotate(ang)
        lg = cairo.LinearGradient(0, 0, 0, 1500)
        lg.add_color_stop_rgba(0, 1, 0.9, 0.7, a); lg.add_color_stop_rgba(1, 1, 0.9, 0.7, 0)
        c.move_to(-40, 0); c.line_to(40, 0); c.line_to(200, 1500); c.line_to(-200, 1500); c.close_path()
        c.set_source(lg); c.fill(); c.restore()
    # stage floor: a glossy plane with perspective lines
    fy = 1395
    fg = cairo.LinearGradient(0, fy, 0, H)
    fg.add_color_stop_rgba(0, 0.10, 0.11, 0.20, 1); fg.add_color_stop_rgba(1, 0.02, 0.02, 0.04, 1)
    c.rectangle(0, fy, W, H - fy); c.set_source(fg); c.fill()
    c.set_line_width(2)
    for i in range(-8, 9):
        c.move_to(540 + i * 70, fy); c.line_to(540 + i * 260, H)
    c.set_source_rgba(1, 0.85, 0.5, 0.05); c.stroke()
    lg = cairo.LinearGradient(0, 0, W, 0)
    for k, a in ((0, 0), (0.5, 0.75), (1, 0)):
        lg.add_color_stop_rgba(k, *GOLD, a)
    c.rectangle(0, fy - 2, W, 3); c.set_source(lg); c.fill()
    # vignette
    vg = cairo.RadialGradient(540, 900, 500, 540, 900, 1250)
    vg.add_color_stop_rgba(0, 0, 0, 0, 0); vg.add_color_stop_rgba(1, 0, 0, 0, 0.55)
    c.set_source(vg); c.paint()
    s.flush()
    return s


DUST = [(random.Random(i).uniform(0, W), random.Random(i + 99).uniform(0, H), random.Random(i + 7).uniform(1.2, 3.4),
         random.Random(i + 3).uniform(0.15, 0.6)) for i in range(70)]


def dust(c, T):
    for x, y, r, sp in DUST:
        yy = (y - T * 40 * sp) % H
        xx = x + math.sin(T * sp + y) * 18
        a = 0.10 + 0.18 * (0.5 + 0.5 * math.sin(T * 1.7 * sp + x))
        c.arc(xx, yy, r, 0, 2 * math.pi); c.set_source_rgba(*GOLD, a); c.fill()


def panel(c, x, y, w, h, a=1.0, title=None):
    for g, al in ((18, 0.05), (8, 0.08)):
        rr(c, x - g, y - g, w + 2 * g, h + 2 * g, 30 + g); c.set_source_rgba(*GOLD, al * a); c.fill()
    rr(c, x, y, w, h, 30)
    pg = cairo.LinearGradient(0, y, 0, y + h)
    pg.add_color_stop_rgba(0, 0.09, 0.10, 0.17, 0.94 * a); pg.add_color_stop_rgba(1, 0.05, 0.055, 0.10, 0.94 * a)
    c.set_source(pg); c.fill_preserve()
    c.set_source_rgba(*GOLD, 0.45 * a); c.set_line_width(2.5); c.stroke()
    # inner top sheen
    rr(c, x + 3, y + 3, w - 6, 60, 27)
    sg = cairo.LinearGradient(0, y, 0, y + 60)
    sg.add_color_stop_rgba(0, 1, 1, 1, 0.06 * a); sg.add_color_stop_rgba(1, 1, 1, 1, 0)
    c.set_source(sg); c.fill()


# ------------------------------------------------------------------ chart
def legs_to_candles(pivots, per_leg=3, seed=1, noise=0.18):
    """pivot prices -> list of [o, h, l, c]; candles move from pivot to pivot with small pullbacks"""
    rnd = random.Random(seed); out = []; p = pivots[0]
    for a, b in zip(pivots, pivots[1:]):
        n = per_leg if isinstance(per_leg, int) else per_leg.pop(0)
        for i in range(n):
            tgt = a + (b - a) * (i + 1) / n
            if i < n - 1:
                tgt += (b - a) / n * rnd.uniform(-noise, noise)
            o, cl = p, tgt
            rng = abs(b - a) / n
            hi = max(o, cl) + rng * rnd.uniform(0.08, 0.30)
            lo = min(o, cl) - rng * rnd.uniform(0.08, 0.30)
            if i == n - 1:  # the pivot candle carries the swing extreme
                if b > a:
                    hi = cl + rng * 0.15
                else:
                    lo = cl - rng * 0.15
            out.append([o, hi, lo, cl]); p = cl
    return out


class Chart:
    def __init__(self, candles, pmin, pmax, slots=None, rect=(PX + 120, PY + 40, PW - 170, PH - 80), axis=None):
        self.cs = candles; self.pmin, self.pmax = pmin, pmax
        self.slots = slots or len(candles) + 1
        self.x0, self.y0, self.w, self.h = rect
        self.axis = axis

    def y(self, p):
        return self.y0 + (self.pmax - p) / (self.pmax - self.pmin) * self.h

    def x(self, i):
        return self.x0 + (i + 0.5) * self.w / self.slots

    def cw(self):
        return self.w / self.slots * 0.62

    def draw(self, c, prog, a=1.0, dim_before=None, times=None):
        """prog: candles shown (float: 7.4 = 7 full + the 8th growing 40%). Returns (dir, x, y) of the growing one."""
        # grid and price axis
        c.set_line_width(1.5)
        if self.axis:
            for p in self.axis:
                yy = self.y(p)
                c.move_to(PX + 110, yy); c.line_to(PX + PW - 30, yy)
                c.set_source_rgba(1, 1, 1, 0.06 * a); c.stroke()
                text(c, f"${p:,.0f}", PX + 98, yy + 9, 24, MUTED, 0.9 * a, "reg", "r")
        grow = None
        n_full = int(prog); frac = prog - n_full
        for i, (o, hi, lo, cl) in enumerate(self.cs):
            if i > n_full or (i == n_full and frac <= 0.001):
                break
            k = 1.0 if i < n_full else eout(frac)
            cur = o + (cl - o) * k
            up = cl >= o
            col = UP if up else DN
            hk = max(o, cur) + (hi - max(o, cl)) * k
            lk = min(o, cur) - (min(o, cl) - lo) * k
            xx = self.x(i); w = self.cw()
            al = a * (0.35 if (dim_before is not None and i < dim_before) else 1.0)
            # glow
            yt, yb = self.y(max(o, cur)), self.y(min(o, cur))
            for g, ga in ((10, 0.10), (5, 0.18)):
                rr(c, xx - w / 2 - g, yt - g, w + 2 * g, max(3, yb - yt) + 2 * g, 6 + g)
                c.set_source_rgba(*col, ga * al); c.fill()
            c.move_to(xx, self.y(hk)); c.line_to(xx, self.y(lk)); c.set_source_rgba(*col, al); c.set_line_width(4); c.stroke()
            rr(c, xx - w / 2, yt, w, max(4, yb - yt), 5)
            bg = cairo.LinearGradient(xx - w / 2, 0, xx + w / 2, 0)
            bg.add_color_stop_rgba(0, *[min(1, v * 1.15 + 0.05) for v in col], al); bg.add_color_stop_rgba(1, *[v * 0.8 for v in col], al)
            c.set_source(bg); c.fill()
            if i == n_full and frac < 0.999:
                grow = ("up" if up else "dn", xx, yt if up else yb)
        return grow

    def hi_pt(self, i):
        return self.x(i), self.y(self.cs[i][1])

    def lo_pt(self, i):
        return self.x(i), self.y(self.cs[i][2])


def dashed_path(c, pts, k, col, a=1.0, lw=4):
    """zig zag line through pts, drawn progressively (k 0..1)"""
    if k <= 0 or len(pts) < 2:
        return
    segs = [math.dist(p, q) for p, q in zip(pts, pts[1:])]; tot = sum(segs) * k
    c.set_dash([14, 10]); c.set_line_width(lw)
    c.move_to(*pts[0])
    for (p, q), d in zip(zip(pts, pts[1:]), segs):
        if tot <= 0:
            break
        t = min(1, tot / d); c.line_to(p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t); tot -= d
    c.set_source_rgba(*col, a); c.stroke(); c.set_dash([])


def level(c, chart, p, col, k, label=None, lk=0.0, crack=0.0, side_icon=None, T=0.0, a=1.0):
    """a glowing horizontal level line drawn left to right (k), with a label (lk) and cracks (0..1)"""
    if k <= 0:
        return
    y = chart.y(p); x0 = PX + 110; x1 = x0 + (PX + PW - 30 - x0) * ease(k)
    for g, ga in ((16, 0.06), (8, 0.12), (3, 0.30)):
        c.move_to(x0, y); c.line_to(x1, y); c.set_line_width(2 * g); c.set_source_rgba(*col, ga * a); c.stroke()
    c.move_to(x0, y); c.line_to(x1, y); c.set_line_width(5); c.set_source_rgba(*col, a); c.stroke()
    if crack > 0:
        rnd = random.Random(int(p))
        n = int(1 + crack * 9)
        for j in range(n):
            cx = x0 + 120 + rnd.uniform(0, x1 - x0 - 200)
            c.move_to(cx, y)
            for q in range(3):
                c.rel_line_to(rnd.uniform(-22, 22), rnd.choice((-1, 1)) * rnd.uniform(10, 26))
            c.set_line_width(3); c.set_source_rgba(1, 1, 1, 0.7 * a); c.stroke()
    if label and lk > 0:
        pill(c, label, PX + 300, y - 34 if p > chart.pmin + (chart.pmax - chart.pmin) * 0.5 else y + 40, lk,
             bg=col, fg=INK, size=26)


def stamp(c, s, x, y, k, col=DN, size=84, rot=-0.08):
    if k <= 0:
        return
    sc = 1.6 - 0.6 * eout(k); al = min(1, k * 2)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc)
    font(c, size, "anton"); tw = c.text_extents(s)[4]
    w, h = tw + 60, size * 1.35
    rr(c, -w / 2, -h / 2, w, h, 16); c.set_source_rgba(0.06, 0.06, 0.1, 0.85 * al); c.fill_preserve()
    c.set_line_width(8); c.set_source_rgba(*col, al); c.stroke()
    text(c, s, 0, size * 0.36, size, col, al, "anton")
    c.restore()


def beam(c, x0, y0, x1, y1, col, k, T):
    """energy streak from a character to the candle being made"""
    if k <= 0:
        return
    for g, a in ((22, 0.06), (11, 0.12), (4, 0.5)):
        c.move_to(x0, y0)
        c.curve_to(x0, y0 - 140, x1, y1 + 160, x1, y1)
        c.set_line_width(g); c.set_source_rgba(*col, a * k); c.stroke()
    # sparks running along the beam
    for j in range(5):
        t = (T * 1.8 + j / 5) % 1
        u = 1 - t
        bx = u ** 3 * x0 + 3 * u * u * t * x0 + 3 * u * t * t * x1 + t ** 3 * x1
        by = u ** 3 * y0 + 3 * u * u * t * (y0 - 140) + 3 * u * t * t * (y1 + 160) + t ** 3 * y1
        c.arc(bx, by, 6, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.8 * k); c.fill()


def counter_box(c, x, y, w, title, value, col, k, sub=None):
    """scoreboard tile with a big number"""
    if k <= 0:
        return
    al = min(1, k)
    c.save(); c.translate(x + w / 2, y + 70); s = 0.85 + 0.15 * eob(k); c.scale(s, s); c.translate(-(x + w / 2), -(y + 70))
    rr(c, x, y, w, 140, 22); c.set_source_rgba(0.07, 0.08, 0.14, 0.92 * al); c.fill_preserve()
    c.set_source_rgba(*col, 0.8 * al); c.set_line_width(3); c.stroke()
    text(c, title, x + w / 2, y + 40, 24, MUTED, al, "bold", maxw=w - 30)
    text(c, value, x + w / 2, y + 112, 62, col, al, "anton")
    c.restore()


def bubble(c, s, x, y, k, col=WHITE, fg=INK, size=30, tail=True):
    if k <= 0:
        return
    sc = eob(k)
    font(c, size, "bold"); tw = c.text_extents(s)[4]
    w, h = tw + 44, size * 1.9
    c.save(); c.translate(x, y); c.scale(sc, sc)
    rr(c, -w / 2, -h / 2, w, h, 20); c.set_source_rgba(*col, 1)
    if tail:
        c.move_to(-14, h / 2 - 2); c.line_to(0, h / 2 + 20); c.line_to(14, h / 2 - 2)
    c.fill()
    text(c, s, 0, size * 0.36, size, fg, 1)
    c.restore()


# ------------------------------------------------------------------ characters
BULL = {"base": (0.10, 0.62, 0.42), "dark": (0.04, 0.36, 0.25), "light": (0.36, 0.86, 0.62),
        "muzzle": (0.96, 0.80, 0.70), "hand": (0.22, 0.20, 0.24)}
BEAR = {"base": (0.80, 0.19, 0.27), "dark": (0.46, 0.07, 0.13), "light": (0.98, 0.44, 0.47),
        "muzzle": (0.99, 0.86, 0.74), "hand": (0.30, 0.10, 0.14)}


def _fill_grad(c, pal, y0, y1, a=1.0):
    g = cairo.LinearGradient(0, y0, 0, y1)
    g.add_color_stop_rgba(0, *pal["light"], a); g.add_color_stop_rgba(0.45, *pal["base"], a); g.add_color_stop_rgba(1, *pal["dark"], a)
    c.set_source(g); c.fill_preserve()
    c.set_source_rgba(*INK, a); c.stroke()


def _limb(c, p0, p1, w, col, lw):
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(*p0); c.line_to(*p1); c.set_line_width(w + 2 * lw); c.set_source_rgb(*INK); c.stroke()
    c.move_to(*p0); c.line_to(*p1); c.set_line_width(w); c.set_source_rgb(*col); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_BUTT)


POSES = {  # (left arm angle, right arm angle, lean)  angle 0 = down, pi/2 = out, pi = up
    "idle": (0.35, 0.35, 0.0), "lift": (2.75, 2.75, 0.0), "cheer": (2.5, 2.5, 0.0), "slam": (2.6, 2.6, 0.0),
    "tired": (0.12, 0.12, 0.12), "hold": (2.35, 2.35, 0.0), "shock": (1.25, 1.25, 0.0), "point": (0.35, 2.1, 0.0),
    "fold": (1.9, 1.9, 0.0), "wave": (0.35, 2.7, 0.0),
}


def beast(c, x, y, s, T, kind, pose="idle", expr="happy", ph=0.0, a=1.0, face=1):
    """Bull or Bear standing with feet centre at (x, y); s = 1.0 is about 470 px tall. ph = action phase 0..1."""
    P = BULL if kind == "bull" else BEAR
    lw = 6 * s
    al, ar, lean = POSES.get(pose, POSES["idle"])
    bob = math.sin(T * 2.6 + (0 if kind == "bull" else 1.3)) * 5 * s
    sq = 1.0
    if pose == "lift":
        bob += -10 * s * math.sin(ph * math.pi); al = ar = 2.75 - 0.22 * math.sin(T * 9)
    if pose == "slam":
        q = (ph * 1.6) % 1
        al = ar = 2.9 - 2.0 * eout(seg(q, 0.35, 0.6)) + 2.0 * seg(q, 0.6, 1.0)
        sq = 1 - 0.05 * math.sin(seg(q, 0.35, 0.7) * math.pi)
    if pose == "cheer":
        al = ar = 2.55 + 0.25 * math.sin(T * 8); bob -= abs(math.sin(T * 5)) * 14 * s
    if pose == "wave":
        ar = 2.7 + 0.35 * math.sin(T * 7)
    if pose == "tired":
        bob = math.sin(T * 1.4) * 3 * s + 8 * s
    c.save(); c.translate(x, y)
    # shadow + floor reflection glow
    c.save(); c.scale(1, 0.18); c.arc(0, 0, 150 * s, 0, 2 * math.pi); c.restore()
    rg = cairo.RadialGradient(0, 0, 0, 0, 0, 150 * s); rg.add_color_stop_rgba(0, 0, 0, 0, 0.55 * a); rg.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.save(); c.scale(1, 0.18); c.arc(0, 0, 150 * s, 0, 2 * math.pi); c.set_source(rg); c.fill(); c.restore()
    c.rotate(lean * face)
    c.scale(1, sq)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    # legs
    hip = -150 * s + bob * 0.3
    for sd in (-1, 1):
        _limb(c, (sd * 52 * s, hip), (sd * 60 * s, -34 * s), 58 * s, P["dark"], lw)
        c.save(); c.translate(sd * 64 * s, -22 * s); c.scale(1, 0.55); c.arc(0, 0, 40 * s, 0, 2 * math.pi); c.restore()
        c.set_source_rgb(*P["hand"]); c.fill_preserve(); c.set_line_width(lw); c.set_source_rgb(*INK); c.stroke()
    top = -340 * s + bob
    sh_y = top + 70 * s

    def arm(sd, ang):
        sx, sy = sd * 112 * s, sh_y
        L = 128 * s
        ex, ey = sx + sd * math.sin(ang) * L, sy + math.cos(ang) * L
        _limb(c, (sx, sy), (ex, ey), 50 * s, P["base"], lw)
        c.arc(ex, ey, 31 * s, 0, 2 * math.pi); c.set_source_rgb(*P["hand"]); c.fill_preserve()
        c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
        if kind == "bear":  # claws
            for j in (-1, 0, 1):
                ang2 = math.atan2(ey - sy, ex - sx) + j * 0.45
                c.move_to(ex + math.cos(ang2) * 26 * s, ey + math.sin(ang2) * 26 * s)
                c.line_to(ex + math.cos(ang2) * 42 * s, ey + math.sin(ang2) * 42 * s)
                c.set_line_width(5 * s); c.set_source_rgb(0.98, 0.95, 0.9); c.stroke()
        return ex, ey
    # body
    c.move_to(-120 * s, top + 60 * s)
    c.curve_to(-150 * s, top + 160 * s, -130 * s, hip + 10 * s, -70 * s, hip + 26 * s)
    c.line_to(70 * s, hip + 26 * s)
    c.curve_to(130 * s, hip + 10 * s, 150 * s, top + 160 * s, 120 * s, top + 60 * s)
    c.curve_to(80 * s, top + 10 * s, -80 * s, top + 10 * s, -120 * s, top + 60 * s)
    c.close_path(); c.set_line_width(lw); _fill_grad(c, P, top, hip + 30 * s, a)
    # belly
    c.save(); c.translate(0, (top + hip) / 2 + 30 * s); c.scale(1, 1.15); c.arc(0, 0, 70 * s, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(*P["light"], 0.45); c.fill()
    # rim light
    c.arc(-20 * s, top + 140 * s, 115 * s, math.pi * 1.1, math.pi * 1.45); c.set_line_width(6 * s)
    c.set_source_rgba(1, 1, 1, 0.35); c.stroke()
    hands = (arm(-1, al), arm(1, ar))
    # head
    hy = top - 30 * s
    if kind == "bull":
        for sd in (-1, 1):   # horns
            c.move_to(sd * 70 * s, hy - 40 * s)
            c.curve_to(sd * 150 * s, hy - 40 * s, sd * 175 * s, hy - 110 * s, sd * 150 * s, hy - 165 * s)
            c.curve_to(sd * 140 * s, hy - 115 * s, sd * 120 * s, hy - 80 * s, sd * 72 * s, hy - 78 * s)
            c.close_path()
            hg = cairo.LinearGradient(0, hy - 165 * s, 0, hy - 40 * s)
            hg.add_color_stop_rgb(0, 1.0, 0.95, 0.80); hg.add_color_stop_rgb(1, *GOLD2)
            c.set_source(hg); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
        for sd in (-1, 1):   # ears
            c.save(); c.translate(sd * 112 * s, hy - 10 * s); c.rotate(sd * 0.5); c.scale(1.7, 0.85)
            c.arc(0, 0, 24 * s, 0, 2 * math.pi); c.restore(); c.set_line_width(lw); _fill_grad(c, P, hy - 30 * s, hy + 10 * s, a)
        rr(c, -100 * s, hy - 95 * s, 200 * s, 175 * s, 80 * s); c.set_line_width(lw); _fill_grad(c, P, hy - 95 * s, hy + 80 * s, a)
        # tuft
        for j in (-1, 0, 1):
            c.move_to(j * 26 * s - 18 * s, hy - 88 * s); c.line_to(j * 26 * s, hy - 120 * s); c.line_to(j * 26 * s + 18 * s, hy - 88 * s)
        c.set_source_rgb(*P["dark"]); c.fill()
        mz_y, mz_w, mz_h = hy + 50 * s, 84 * s, 50 * s
    else:
        for sd in (-1, 1):   # round ears
            c.arc(sd * 82 * s, hy - 78 * s, 36 * s, 0, 2 * math.pi); c.set_line_width(lw); _fill_grad(c, P, hy - 115 * s, hy - 40 * s, a)
            c.arc(sd * 82 * s, hy - 76 * s, 18 * s, 0, 2 * math.pi); c.set_source_rgb(*P["muzzle"]); c.fill()
        c.arc(0, hy, 112 * s, 0, 2 * math.pi); c.set_line_width(lw); _fill_grad(c, P, hy - 112 * s, hy + 112 * s, a)
        mz_y, mz_w, mz_h = hy + 50 * s, 64 * s, 46 * s
    # muzzle
    c.save(); c.translate(0, mz_y); c.scale(mz_w / mz_h, 1); c.arc(0, 0, mz_h, 0, 2 * math.pi); c.restore()
    c.set_source_rgb(*P["muzzle"]); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(lw); c.stroke()
    if kind == "bull":
        for sd in (-1, 1):
            c.save(); c.translate(sd * 26 * s, mz_y - 10 * s); c.scale(0.7, 1); c.arc(0, 0, 10 * s, 0, 2 * math.pi); c.restore()
            c.set_source_rgb(*INK); c.fill()
        
    else:
        c.move_to(-22 * s, mz_y - 22 * s); c.curve_to(-22 * s, mz_y + 4 * s, 22 * s, mz_y + 4 * s, 22 * s, mz_y - 22 * s); c.close_path()
        c.set_source_rgb(*INK); c.fill()
    # eyes
    ey = hy - 18 * s
    blink = (T * 0.9 + (0.3 if kind == "bear" else 0)) % 3.2 < 0.12
    for sd in (-1, 1):
        ex = sd * 44 * s
        if blink:
            c.move_to(ex - 16 * s, ey); c.line_to(ex + 16 * s, ey); c.set_line_width(6 * s); c.set_source_rgb(*INK); c.stroke()
            continue
        er = 24 * s if expr != "shock" else 28 * s
        c.arc(ex, ey, er, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4 * s); c.stroke()
        px = 5 * s * face
        c.arc(ex + px, ey + 3 * s, 12 * s if expr != "shock" else 8 * s, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
        c.arc(ex + px + 4 * s, ey - 2 * s, 4 * s, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill()
    # brows
    tilt = {"angry": 0.45, "determined": 0.30, "happy": -0.10, "excited": -0.25, "worried": -0.40, "shock": -0.3,
            "tired": -0.35, "smug": 0.15}.get(expr, 0)
    for sd in (-1, 1):
        bx = sd * 44 * s
        c.move_to(bx - sd * 24 * s, ey - 38 * s + tilt * -18 * s * 0)
        c.line_to(bx + sd * 22 * s, ey - 38 * s - tilt * 22 * s * -1 + (tilt * 0))
        c.save(); c.restore()
        c.new_path()
        c.move_to(bx - 24 * s, ey - 40 * s - sd * tilt * 16 * s)
        c.line_to(bx + 24 * s, ey - 40 * s + sd * tilt * 16 * s)
        c.set_line_width(9 * s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*INK); c.stroke(); c.set_line_cap(cairo.LINE_CAP_BUTT)
    # mouth (drawn below the muzzle nose)
    my = mz_y + (24 if kind == "bear" else 18) * s
    c.set_line_width(6 * s); c.set_source_rgb(*INK)
    if expr in ("happy", "excited", "smug"):
        c.arc(0, my - 6 * s, 22 * s, 0.15 * math.pi, 0.85 * math.pi); c.stroke()
        if expr == "excited":
            c.arc(0, my - 2 * s, 18 * s, 0, math.pi); c.set_source_rgb(0.55, 0.1, 0.15); c.fill()
    elif expr in ("shock",):
        c.save(); c.translate(0, my + 6 * s); c.scale(0.8, 1); c.arc(0, 0, 14 * s, 0, 2 * math.pi); c.restore(); c.fill()
    elif expr == "determined":
        c.move_to(-18 * s, my + 6 * s); c.curve_to(-6 * s, my + 2 * s, 6 * s, my + 2 * s, 18 * s, my + 6 * s); c.stroke()
    elif expr == "angry":
        c.move_to(-22 * s, my + 4 * s); c.line_to(22 * s, my + 4 * s); c.stroke()
        for j in range(-2, 3):
            c.move_to(j * 9 * s, my - 2 * s); c.line_to(j * 9 * s, my + 10 * s)
        c.set_line_width(2 * s); c.stroke()
    else:  # worried, tired
        c.arc(0, my + 16 * s, 18 * s, 1.2 * math.pi, 1.8 * math.pi); c.stroke()
    if expr == "tired":
        c.move_to(118 * s, hy - 60 * s); c.curve_to(108 * s, hy - 30 * s, 132 * s, hy - 30 * s, 122 * s, hy - 60 * s)
        c.set_source_rgb(0.55, 0.8, 1); c.fill()
    c.restore()
    # hand positions in world space (approx, without lean)
    return [(x + hx, y + hy_ * sq) for hx, hy_ in hands]


def aman(c, x, y, s, T, pose="idle", expr="happy"):
    c.save()
    ST.aman(c, x, y, s, pose=pose, expr=expr, t=T)
    u = s
    top = y - 330 * u + math.sin(T * 2.2) * 4 * u
    rr(c, x - 58 * u, top + 30 * u, 116 * u, 86 * u, 10 * u); c.set_source_rgba(0.96, 0.95, 0.92, 1); c.fill()
    text(c, "AMAN", x, top + 88 * u, 40 * u, (0.78, 0.55, 0.08))
    c.restore()


def nameplate(c, s, x, y, col, a=1.0):
    font(c, 22, "bold"); tw = c.text_extents(s)[4]
    rr(c, x - tw / 2 - 16, y - 20, tw + 32, 34, 17); c.set_source_rgba(*col, 0.22 * a); c.fill_preserve()
    c.set_source_rgba(*col, 0.9 * a); c.set_line_width(2); c.stroke()
    text(c, s, x, y + 5, 22, col, a)


# ------------------------------------------------------------------ engine
def word_times(line, dur):
    ws = line.split(); wt = [len(w) + 2.5 for w in ws]; tot = sum(wt)
    t, out = 0.0, []
    for w, k in zip(ws, wt):
        out.append((t, w)); t += dur * 0.97 * k / tot
    return out


def voice_files(ep, lang):
    fs, ds = [], []
    i = 0
    while True:
        p = os.path.join(HERE, "media", "gold_voice", f"{ep}_{lang}_{i}.mp3")
        if not os.path.exists(p):
            break
        out = subprocess.run([newsreel.ffmpeg(), "-i", p], capture_output=True, text=True).stderr
        hms = out.split("Duration: ")[1].split(",")[0].split(":")
        fs.append(p); ds.append(float(hms[0]) * 3600 + float(hms[1]) * 60 + float(hms[2])); i += 1
    return fs, ds


class Ctx:
    pass


BULL_X, BEAR_X, AMAN_X, FEET = 200, 828, 514, 1392
BULL_S, BEAR_S = 0.74, 0.72


def render(ep_id, lang, out, still=None):
    EP = importlib.import_module(f"arena_eps.{ep_id}").EP
    L = EP[lang]; beats = EP["beats"]
    fs, ds = voice_files(EP.get("voice", ep_id), lang)
    assert len(ds) == len(beats), (len(ds), len(beats))
    gap = 0.55
    starts, tt = [], 0.2
    for d in ds:
        starts.append(tt); tt += d + gap
    total = tt + 0.6
    caps = L["cap"]
    words = [word_times(l, d) for l, d in zip(caps, ds)]
    BG = make_bg()
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)

    def draw_at(T):
        b = max(0, sum(1 for s in starts if s <= T) - 1)
        tl = T - starts[b]; D = ds[b] + gap
        f = clamp(tl / D)

        def ws(word, default=0.3, nth=0):
            if word:
                word = L.get("w", {}).get(word, word)
                seen = 0
                for t0, w in words[b]:
                    if w.lower().strip(".,?!…").startswith(word.lower()):
                        if seen == nth:
                            return t0 / D
                        seen += 1
            return default
        x = Ctx(); x.c, x.T, x.f, x.tl, x.D, x.b, x.ws, x.L, x.lang = c, T, f, tl, D, b, ws, L, lang
        x.bull = ["idle", "determined"]; x.bear = ["idle", "smug"]; x.aman = ["idle", "happy"]
        x.grow = None; x.after = []; x.plates = 1.0; x.chars = 1.0; x.forced = False
        # camera: a slow push in every beat plus a gentle drift (never static)
        z = 1.0 + 0.035 * ease(f) + 0.008 * math.sin(T * 0.6)
        c.save()
        c.translate(540, 980); c.scale(z, z); c.translate(-540 + 6 * math.sin(T * 0.4), -980)
        c.set_source_surface(BG, 0, 0); c.paint()
        dust(c, T)
        beats[b](x)   # chart, levels, tags, counters
        # characters
        ph = (T * 0.9) % 1
        if x.grow:
            d, gx, gy = x.grow
            if d == "up" and x.forced:
                x.bear = ["shock", "shock"]
            elif d == "up":
                x.bull = ["lift", "determined"]
            else:
                x.bear = ["slam", "angry"]
        hb = beast(c, BULL_X, FEET, BULL_S, T, "bull", x.bull[0], x.bull[1], ph, face=1)
        he = beast(c, BEAR_X, FEET, BEAR_S, T, "bear", x.bear[0], x.bear[1], ph, face=-1)
        aman(c, AMAN_X, FEET + 4, 0.56, T, x.aman[0], x.aman[1])
        if x.grow:
            d, gx, gy = x.grow
            if d == "up" and x.forced:   # sellers forced to buy: the beam comes from Bear, in green
                hx, hy = BEAR_X, FEET - 330
                beam(c, hx, hy, gx, gy, UP, 1.0, T)
            elif d == "up":
                hx, hy = (hb[0][0] + hb[1][0]) / 2, min(hb[0][1], hb[1][1]) - 20
                beam(c, hx, hy, gx, gy, UP, 1.0, T)
            else:
                hx, hy = (he[0][0] + he[1][0]) / 2, min(he[0][1], he[1][1]) - 20
                beam(c, hx, hy, gx, gy, DN, 1.0, T)
        if x.plates > 0:
            nameplate(c, L.get("buyers", "BUYERS"), BULL_X, FEET + 52, UP, x.plates)
            nameplate(c, L.get("sellers", "SELLERS"), BEAR_X, FEET + 52, DN, x.plates)
        for fn in x.after:
            fn()
        c.restore()
        # hook headline (payoff on frame 1), beats 0 and the start of 1
        if b <= 1 and L.get("hook"):
            ha = 1.0 if b == 0 else 1 - ease(seg(f, 0.0, 0.12))
            if ha > 0:
                for k2, (ln, col) in enumerate(zip(L["hook"], (WHITE, GOLD))):
                    font(c, 88, "anton"); sz = 88
                    while c.text_extents(ln)[4] > 930:
                        sz -= 4; font(c, sz, "anton")
                    w = c.text_extents(ln)[4]
                    rr(c, 540 - w / 2 - 24, 222 + k2 * 112, w + 48, 102, 18); c.set_source_rgba(0.03, 0.03, 0.06, 0.9 * ha); c.fill_preserve()
                    c.set_source_rgba(*GOLD, 0.6 * ha); c.set_line_width(2.5); c.stroke()
                    text(c, ln, 540, 305 + k2 * 112, sz, col, ha, "anton")
        # caption: up to 5 words, current word in gold
        cur = 0
        for i, (t0, w) in enumerate(words[b]):
            if tl >= t0:
                cur = i
        if tl < ds[b] + 0.15:
            s0 = (cur // 5) * 5; chunk = words[b][s0:s0 + 5]
            font(c, 44, "bold"); full = " ".join(w for _, w in chunk); tw = c.text_extents(full)[4]
            y = 528
            rr(c, 540 - tw / 2 - 28, y - 50, tw + 56, 72, 22); c.set_source_rgba(0.03, 0.03, 0.06, 0.82); c.fill_preserve()
            c.set_source_rgba(1, 1, 1, 0.12); c.set_line_width(2); c.stroke()
            xx = 540 - tw / 2
            for i, (t0, w) in enumerate(chunk):
                ww = c.text_extents(w + " ")[4]
                c.move_to(xx, y); c.set_source_rgba(*(GOLD if s0 + i == cur else WHITE), 1); c.show_text(w); c.new_path()
                xx += ww
        text(c, L.get("handle", ""), 540, 1880, 22, MUTED, 0.0)
        surf.flush()
        return np.ndarray((H, W, 4), np.uint8, buffer=surf.get_data())

    if still is not None:
        return [draw_at(T).copy() for T in still]
    tmp = tempfile.mkdtemp(); vid = f"{tmp}/v.mp4"; FF = newsreel.ffmpeg()
    pr = subprocess.Popen([FF, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
                           "-pix_fmt", "yuv420p", vid], stdin=subprocess.PIPE)
    for fi in range(int(total * FPS)):
        pr.stdin.write(draw_at(fi / FPS).tobytes())
    pr.stdin.close(); pr.wait()
    import soundfile as sf
    sr = 44100; mix = np.zeros(int(total * sr) + sr)
    for s0, fp in zip(starts, fs):
        w = f"{tmp}/a.wav"
        subprocess.run([FF, "-y", "-loglevel", "error", "-i", fp, "-ar", str(sr), "-ac", "1", w])
        a, _ = sf.read(w, dtype="float32"); i0 = int(s0 * sr); mix[i0:i0 + len(a)] += a[: len(mix) - i0]
    vp = f"{tmp}/voice.wav"; sf.write(vp, mix[: int(total * sr)] / max(1e-6, np.abs(mix).max()) * 0.95, sr)
    mdir = os.path.join(HERE, "media", "music"); tracks = sorted(x for x in os.listdir(mdir) if x.endswith(".mp3"))
    trk = os.path.join(mdir, EP.get("music") or tracks[zlib.crc32((ep_id + lang).encode()) % len(tracks)])
    subprocess.run([FF, "-y", "-loglevel", "error", "-i", vid, "-i", vp, "-stream_loop", "-1", "-i", trk, "-filter_complex",
                    f"[1:a]aresample=44100,asplit=2[v][sc];[2:a]aresample=44100,volume=0.14,afade=t=out:st={total - 1:.2f}:d=1[m0];"
                    f"[m0][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[m];"
                    f"[v][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{total:.2f}",
                    "-movflags", "+faststart", out], check=True)
    print("REEL", out, round(total, 1), "s, music", os.path.basename(trk))


if __name__ == "__main__":
    ep, lang = sys.argv[1], sys.argv[2]
    if sys.argv[3] == "still":
        import cv2
        Ts = [float(v) for v in sys.argv[5:]]
        ims = render(ep, lang, None, still=Ts)
        cv2.imwrite(sys.argv[4], np.hstack([cv2.resize(i[..., :3], (432, 768)) for i in ims]))
    else:
        render(ep, lang, sys.argv[3])

"""Stick figure crowd stories (owner, 16 Dec 2026: remake the @wot.daily style, our own design).
Cairo drawing. Sellers = red jackets, buyers = green jackets, the hero "price" has a gold coin head (XAU brand).
Used by crowdreel.py. All sizes in a 1080x1920 frame."""
import math
import cairocffi as cairo

W, H = 1080, 1920
INK = (0.05, 0.05, 0.07)
RED = (0.86, 0.27, 0.30)
GREEN = (0.30, 0.80, 0.45)
GOLD = (0.96, 0.76, 0.22)
GOLD_D = (0.72, 0.52, 0.10)
WHITE = (1, 1, 1)
STEEL = (0.62, 0.66, 0.72)


def lerp(a, b, t):
    return a + (b - a) * t


def ease(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def eob(t):  # ease out back
    t = max(0.0, min(1.0, t))
    c = 1.7
    return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2


# ------------------------------------------------------------------ poses
# absolute screen angles in degrees (0 = right, 90 = down, -90 = up), for a figure facing RIGHT.
# keys: torso, head (tilt), uaL foL uaR foR (arms), thL shL thR shR (legs)
POSES = {
    "stand":  dict(torso=-90, head=0, uaL=105, foL=95, uaR=75, foR=85, thL=98, shL=92, thR=82, shR=88),
    "cheer":  dict(torso=-92, head=-8, uaL=-125, foL=-115, uaR=-55, foR=-65, thL=100, shL=90, thR=80, shR=90),
    "holdup": dict(torso=-90, head=-10, uaL=-110, foL=-90, uaR=-70, foR=-90, thL=105, shL=85, thR=75, shR=95),
    "push":   dict(torso=-65, head=10, uaL=-15, foL=-5, uaR=-25, foR=-10, thL=125, shL=105, thR=70, shR=95),
    "pushdn": dict(torso=-100, head=25, uaL=60, foL=80, uaR=80, foR=95, thL=100, shL=90, thR=80, shR=90),
    "climb":  dict(torso=-82, head=-10, uaL=-80, foL=-95, uaR=-30, foR=-60, thL=20, shL=100, thR=100, shR=95),
    "sad":    dict(torso=-96, head=35, uaL=95, foL=92, uaR=88, foR=90, thL=95, shL=90, thR=85, shR=90),
    "fall":   dict(torso=-145, head=-30, uaL=-160, foL=-140, uaR=-20, foR=-50, thL=40, shL=20, thR=150, shR=170),
    "point":  dict(torso=-88, head=-5, uaL=100, foL=95, uaR=-20, foR=-25, thL=100, shL=90, thR=80, shR=90),
    "run1":   dict(torso=-75, head=0, uaL=40, foL=-20, uaR=150, foR=110, thL=40, shL=110, thR=130, shR=150),
    "run2":   dict(torso=-75, head=0, uaL=150, foL=110, uaR=40, foR=-20, thL=130, shL=150, thR=40, shR=110),
    "panic":  dict(torso=-90, head=-15, uaL=-150, foL=40, uaR=-30, foR=140, thL=100, shL=90, thR=80, shR=90),
    "jump":   dict(torso=-90, head=-15, uaL=-110, foL=-100, uaR=-70, foR=-80, thL=60, shL=120, thR=120, shR=60),
    "crouch": dict(torso=-70, head=10, uaL=60, foL=20, uaR=30, foR=0, thL=10, shL=120, thR=-10, shR=110),
    "walk1":  dict(torso=-88, head=0, uaL=60, foL=80, uaR=120, foR=100, thL=60, shL=95, thR=115, shR=110),
    "walk2":  dict(torso=-88, head=0, uaL=120, foL=100, uaR=60, foR=80, thL=115, shL=110, thR=60, shR=95),
    "ticket": dict(torso=-90, head=-5, uaL=105, foL=95, uaR=-40, foR=-75, thL=98, shL=92, thR=82, shR=88),
    "shrug":  dict(torso=-90, head=15, uaL=160, foL=-120, uaR=20, foR=-60, thL=98, shL=92, thR=82, shR=88),
}


def blend(p1, p2, t):
    a, b = POSES[p1] if isinstance(p1, str) else p1, POSES[p2] if isinstance(p2, str) else p2
    return {k: lerp(a[k], b[k], t) for k in a}


def walk_pose(phase):
    return blend("walk1", "walk2", 0.5 + 0.5 * math.sin(phase))


def run_pose(phase):
    return blend("run1", "run2", 0.5 + 0.5 * math.sin(phase))


class Fig:
    def __init__(self, x, y, s=1.0, jacket=RED, face=1, hero=False, mood="calm", alpha=1.0, rot=0.0, ticket=False, hat=False):
        self.x, self.y, self.s, self.jacket, self.face = x, y, s, jacket, face
        self.hat = hat
        self.hero, self.mood, self.alpha, self.rot, self.ticket = hero, mood, alpha, rot, ticket


def _pt(x, y, ang, ln, face):
    a = math.radians(ang if face > 0 else 180 - ang)
    return x + math.cos(a) * ln, y + math.sin(a) * ln


def _line(c, pts, w, col, alpha=1.0):
    if _RIM:
        col, alpha, w = (0.85, 0.9, 1.0), alpha * 0.55, w + 7
    c.set_source_rgba(*col, alpha)
    c.set_line_width(w)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    c.stroke()


def draw_fig(c, f, pose, glow=0.0):
    """f.x, f.y = point between the feet (ground). Drawn twice: a soft white rim, then the figure."""
    global _RIM
    c.save()
    if f.rot:
        cy = f.y - 160 * f.s
        c.translate(f.x, cy); c.rotate(math.radians(f.rot)); c.translate(-f.x, -cy)
    _RIM = True
    _draw_fig(c, f, pose, 0.0)
    _RIM = False
    _draw_fig(c, f, pose, glow)
    c.restore()


_RIM = False


def _draw_fig(c, f, pose, glow=0.0):
    s, fc, A = f.s * 1.0, f.face, f.alpha
    if A <= 0.01:
        return
    TH, SH, TOR, UA, FO, HR = 44 * s, 44 * s, 68 * s, 34 * s, 32 * s, 36 * s
    lw = 12 * s
    # solve from the feet: average leg vector up to the hip
    lf = _pt(0, 0, pose["thL"], TH, fc); lf = _pt(*lf, pose["shL"], SH, fc)
    rf = _pt(0, 0, pose["thR"], TH, fc); rf = _pt(*rf, pose["shR"], SH, fc)
    hx, hy = f.x - (lf[0] + rf[0]) / 2, f.y - max(lf[1], rf[1])
    hip = (hx, hy)
    neck = _pt(hx, hy, pose["torso"], TOR, fc)
    sh = _pt(hx, hy, pose["torso"], TOR * 0.86, fc)
    if glow > 0 and not _RIM:
        c.set_source_rgba(1, 1, 1, 0.25 * glow * A)
        c.arc(*_pt(*neck, pose["torso"], HR * 0.9, fc), HR * 2.6, 0, 2 * math.pi); c.fill()
    # legs
    for th, shn in (("thL", "shL"), ("thR", "shR")):
        k = _pt(hx, hy, pose[th], TH, fc); ft = _pt(*k, pose[shn], SH, fc)
        _line(c, [hip, k, ft], lw, INK, A)
        _line(c, [ft, (ft[0] + 10 * s * fc, ft[1])], lw * 1.1, INK, A)
    # back arm
    e = _pt(*sh, pose["uaL"], UA, fc); hnd = _pt(*e, pose["foL"], FO, fc)
    _line(c, [sh, e], lw * 1.9, f.jacket if not f.hero else INK, A)
    _line(c, [e, hnd], lw, INK, A)
    # torso (jacket)
    jw = 38 * s
    c.save()
    c.translate(*hip)
    ang = math.radians(pose["torso"] if fc > 0 else 180 - pose["torso"])
    c.rotate(ang)
    if f.hero and _RIM:
        c.set_source_rgba(0.85, 0.9, 1.0, 0.55 * A)
        c.rectangle(-7 * s, -lw / 2 - 3.5, TOR + 6 * s, lw + 7); c.fill()
    elif f.hero:
        c.set_source_rgba(*INK, A)
        c.rectangle(-4 * s, -lw / 2, TOR + 2 * s, lw); c.fill()
        c.set_source_rgba(*GOLD, A)  # gold scarf
        c.rectangle(TOR * 0.72, -jw * 0.35, TOR * 0.14, jw * 0.7); c.fill()
    elif _RIM:
        c.set_source_rgba(0.85, 0.9, 1.0, 0.55 * A)
        _rr(c, -9 * s, -jw / 2 - 3.5, TOR * 0.98 + 6, jw + 7, 12 * s); c.fill()
    else:
        c.set_source_rgba(*f.jacket, A)
        _rr(c, -6 * s, -jw / 2, TOR * 0.98, jw, 10 * s); c.fill()
        c.set_source_rgba(1, 1, 1, 0.85 * A)  # shirt V
        c.move_to(TOR * 0.92, -jw * 0.18); c.line_to(TOR * 0.55, 0); c.line_to(TOR * 0.92, jw * 0.18); c.fill()
    c.restore()
    # front arm
    e = _pt(*sh, pose["uaR"], UA, fc); hnd = _pt(*e, pose["foR"], FO, fc)
    _line(c, [sh, e], lw * 1.9, f.jacket if not f.hero else INK, A)
    _line(c, [e, hnd], lw, INK, A)
    if f.ticket and not _RIM:  # a red sell order slip in the hand
        c.save(); c.translate(*hnd); c.rotate(math.radians(-12 * fc))
        c.set_source_rgba(1, 1, 1, A); _rr(c, -14 * s, -40 * s, 30 * s, 36 * s, 4 * s); c.fill()
        c.set_source_rgba(*RED, A); c.rectangle(-14 * s, -40 * s, 30 * s, 10 * s); c.fill()
        c.set_source_rgba(0.6, 0.6, 0.65, A)
        for k in range(2):
            c.rectangle(-9 * s, (-24 + k * 8) * s, 20 * s, 3 * s); c.fill()
        c.restore()
    # head
    hc = _pt(*neck, pose["torso"] + pose["head"] * fc, HR * 0.95, fc)
    if f.hero:
        if _RIM:
            return
        c.set_source_rgba(*GOLD_D, A); c.arc(*hc, HR * 1.12, 0, 2 * math.pi); c.fill()
        c.set_source_rgba(*GOLD, A); c.arc(*hc, HR * 1.0, 0, 2 * math.pi); c.fill()
        c.set_source_rgba(*GOLD_D, A); c.set_line_width(2.5 * s); c.arc(*hc, HR * 0.78, 0, 2 * math.pi); c.stroke()
    else:
        if _RIM:
            c.set_source_rgba(0.85, 0.9, 1.0, 0.55 * A); c.arc(*hc, HR + 3.5, 0, 2 * math.pi); c.fill(); return
        c.set_source_rgba(*INK, A); c.arc(*hc, HR, 0, 2 * math.pi); c.fill()
    if getattr(f, "hat", False):  # whale top hat
        c.set_source_rgba(*INK, A)
        c.rectangle(hc[0] - HR * 1.25, hc[1] - HR * 0.95, HR * 2.5, HR * 0.28); c.fill()
        c.rectangle(hc[0] - HR * 0.8, hc[1] - HR * 2.2, HR * 1.6, HR * 1.3); c.fill()
        c.set_source_rgba(*RED, A); c.rectangle(hc[0] - HR * 0.8, hc[1] - HR * 1.15, HR * 1.6, HR * 0.22); c.fill()
    # eyes
    ex = hc[0] + 9 * s * fc
    for dx in (-8 * s, 8 * s):
        c.set_source_rgba(1, 1, 1, A)
        c.save(); c.translate(ex + dx, hc[1] - 2 * s); c.scale(1, 1.25)
        c.arc(0, 0, 6.5 * s, 0, 2 * math.pi); c.restore(); c.fill()
        c.set_source_rgba(*INK, A)
        c.arc(ex + dx + 2.2 * s * fc, hc[1] - 1 * s, 3.2 * s, 0, 2 * math.pi); c.fill()
    if f.mood in ("angry", "worried"):
        c.set_source_rgba(*INK if f.hero else WHITE, A) if f.hero else c.set_source_rgba(*INK, A)
        c.set_line_width(3.2 * s)
        sgn = 1 if f.mood == "angry" else -1
        for dx in (-8 * s, 8 * s):
            inner = 1 if dx * fc > 0 else -1
            c.move_to(ex + dx - 7 * s, hc[1] - 12 * s - sgn * inner * 3 * s)
            c.line_to(ex + dx + 7 * s, hc[1] - 12 * s + sgn * inner * 3 * s)
            c.stroke()


def _rr(c, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    c.close_path()


# ------------------------------------------------------------------ props
def background(c, mood=1.0):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, 0.07 * mood, 0.09 * mood, 0.16 * mood)
    g.add_color_stop_rgb(1, 0.13 * mood, 0.15 * mood, 0.23 * mood)
    c.set_source(g); c.paint()
    import random as _r
    rg = _r.Random(3)
    for _ in range(70):
        c.set_source_rgba(1, 1, 1, 0.15 + 0.35 * rg.random())
        c.arc(rg.random() * W, rg.random() * 1100, 1 + 1.6 * rg.random(), 0, 2 * math.pi); c.fill()
    # soft far hills
    c.set_source_rgba(1, 1, 1, 0.035)
    c.move_to(0, 1300)
    for i in range(0, W + 60, 60):
        c.line_to(i, 1240 + 40 * math.sin(i / 140.0))
    c.line_to(W, H); c.line_to(0, H); c.close_path(); c.fill()


def ledge(c, x0, x1, y, depth=900, col=(0.08, 0.09, 0.13), edge=(0.85, 0.88, 0.95)):
    """A rock shelf whose top is at y, between x0 and x1, with a rough right edge."""
    c.set_source_rgb(*col)
    c.move_to(x0, y)
    c.line_to(x1, y)
    yy = y
    k = 0
    while yy < y + depth:
        k += 1
        yy += 26
        c.line_to(x1 + (9 if k % 2 else -7) + (5 if k % 3 == 0 else 0), yy)
    c.line_to(x0, y + depth)
    c.close_path(); c.fill_preserve()
    c.set_source_rgba(*edge, 0.55); c.set_line_width(3); c.stroke()


def beam(c, x0, x1, y, col=STEEL, alpha=1.0, crack=0.0, glow=0.0):
    if glow > 0:
        c.set_source_rgba(*col, 0.25 * glow * alpha); c.rectangle(x0 - 10, y - 26, x1 - x0 + 20, 52); c.fill()
    c.set_source_rgba(*col, alpha)
    _rr(c, x0, y - 11, x1 - x0, 22, 6); c.fill()
    c.set_source_rgba(1, 1, 1, 0.35 * alpha); c.rectangle(x0 + 6, y - 9, x1 - x0 - 12, 5); c.fill()
    c.set_source_rgba(*INK, 0.55 * alpha)
    for bx in range(int(x0) + 26, int(x1) - 10, 70):
        c.arc(bx, y + 1, 4, 0, 2 * math.pi); c.fill()
    if crack > 0:
        mx = (x0 + x1) / 2
        c.set_source_rgba(*INK, alpha); c.set_line_width(5)
        c.move_to(mx - 4, y - 12); c.line_to(mx + 6, y - 2); c.line_to(mx - 6, y + 4); c.line_to(mx + 4, y + 12)
        c.stroke()


def label(c, text, x, y, col=WHITE, size=34, alpha=1.0, anchor="l", font="DejaVu Sans Mono", bold=True, bg=None):
    if alpha <= 0.01:
        return
    c.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)
    ext = c.text_extents(text)
    tx = x - (ext[4] if anchor == "r" else ext[4] / 2 if anchor == "c" else 0)
    if bg:
        c.set_source_rgba(*bg, 0.92 * alpha)
        _rr(c, tx - 16, y - size * 0.95, ext[4] + 32, size * 1.35, 12); c.fill()
        c.set_source_rgba(*col, alpha); c.set_line_width(2.5)
        _rr(c, tx - 16, y - size * 0.95, ext[4] + 32, size * 1.35, 12); c.stroke()
    c.set_source_rgba(*col, alpha)
    c.move_to(tx, y); c.show_text(text)
    return ext[4]


class Strip:
    """Candle chart strip on the right; level line drawn at the same y as the story's beam."""
    def __init__(self, candles, x0=760, x1=1050, y0=420, y1=1500, lo=None, hi=None):
        self.c, self.x0, self.x1, self.y0, self.y1 = candles, x0, x1, y0, y1
        self.lo = lo if lo is not None else min(k[2] for k in candles)
        self.hi = hi if hi is not None else max(k[1] for k in candles)

    def y(self, p):
        return self.y1 - (p - self.lo) / (self.hi - self.lo) * (self.y1 - self.y0)

    def draw(self, c, k, alpha=1.0):
        c.set_source_rgba(0.04, 0.05, 0.08, alpha); c.rectangle(self.x0 - 14, 0, W - self.x0 + 14, H); c.fill()
        c.set_source_rgba(1, 1, 1, 0.08 * alpha); c.set_line_width(2)
        c.move_to(self.x0 - 14, 0); c.line_to(self.x0 - 14, H); c.stroke()
        n = len(self.c)
        win = getattr(self, "win", n)
        sw = (self.x1 - self.x0) / max(win, 1)
        full = int(k)
        first = max(0, full + 1 - win)
        for i in range(first, min(n, full + 1)):
            o, hh, ll, cl = self.c[i]
            if i == full:
                f = k - full
                if f < 0.03:
                    break
                cl = o + (cl - o) * f
                hh = max(o, cl) + (hh - max(self.c[i][0], self.c[i][3])) * f
                ll = min(o, cl) - (min(self.c[i][0], self.c[i][3]) - ll) * f
            col = GREEN if cl >= o else RED
            x = self.x0 + sw * (i - first + 0.5)
            c.set_source_rgba(*col, alpha); c.set_line_width(4)
            c.move_to(x, self.y(hh)); c.line_to(x, self.y(ll)); c.stroke()
            t, b = self.y(max(o, cl)), self.y(min(o, cl))
            c.rectangle(x - sw * 0.34, t, sw * 0.68, max(4, b - t)); c.fill()

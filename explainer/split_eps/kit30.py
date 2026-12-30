"""Small shared kit for the 30 Dec builds: a stage card, a line chart that draws itself, a money counter, a mood
meter, a plan card row, a tile grid. Built on split.py / kit.py / hikit.py helpers."""
import math
from split import text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.khabar_hi import guy, chart_line   # noqa: F401  (re used stick figure and line chart)

CARD = (0.06, 0.07, 0.10)
BLUE = (0.35, 0.62, 1.0)


def stage(c, R, a=0.9, col=GOLD):
    rr(c, R[0] - 20, R[1] - 20, R[2] - R[0] + 40, R[3] - R[1] + 40, 24)
    c.set_source_rgba(*CARD, a); c.fill_preserve(); c.set_source_rgba(*col, .35); c.set_line_width(2.5); c.stroke()


def counter(c, s, x, y, size, col, k=1.0):
    if k <= 0: return
    sc = .85 + .15 * eob(min(1, k)); c.save(); c.translate(x, y); c.scale(sc, sc)
    text(c, s, 0, 0, size, col, min(1, k), "anton"); c.restore()


def meter(c, x, y, v, k, labels=("FEAR", "GREED"), T=0):
    """half dial: v 0 = left label (red), 1 = right label (green)"""
    if k <= 0: return
    c.save(); c.translate(x, y); s = eob(k); c.scale(s, s)
    n = 30
    for i in range(n):
        a0 = math.pi + math.pi * i / n; a1 = math.pi + math.pi * (i + 1) / n
        u = i / (n - 1); col = tuple(DN[j] + (UP[j] - DN[j]) * u for j in range(3))
        c.arc(0, 0, 150, a0, a1 + .01); c.arc_negative(0, 0, 110, a1 + .01, a0); c.close_path()
        c.set_source_rgba(*col, .9); c.fill()
    ang = math.pi + math.pi * clamp(v) + .03 * math.sin(T * 9)
    c.set_source_rgba(*WHITE, 1); c.set_line_width(9); c.set_line_cap(1)
    c.move_to(0, 0); c.line_to(130 * math.cos(ang), 130 * math.sin(ang)); c.stroke()
    c.arc(0, 0, 16, 0, 2 * math.pi); c.fill()
    text(c, labels[0], -130, 44, 28, DN, 1, "anton"); text(c, labels[1], 130, 44, 28, UP, 1, "anton")
    c.restore()


def plan_row(c, i, s, k, done, y0, x0=150, w=780, step=112, col=GOLD):
    if k <= 0: return
    y = y0 + i * step; dx = 60 * (1 - eout(k))
    rr(c, x0 + dx, y - 44, w, 92, 18); c.set_source_rgba(.95, .92, .84, .97 * k); c.fill()
    c.arc(x0 + 54 + dx, y + 2, 28, 0, 2 * math.pi); c.set_source_rgba(*(UP if done > 0 else col), k); c.fill()
    if done > 0:
        c.set_source_rgba(*INK, 1); c.set_line_width(7)
        c.move_to(x0 + 40 + dx, y + 2); c.line_to(x0 + 51 + dx, y + 2 + 13 * eout(done)); c.line_to(x0 + 70 + dx, y + 2 - 13 * eout(done)); c.stroke()
    else:
        text(c, str(i + 1), x0 + 54 + dx, y + 16, 38, INK, k, "anton")
    text(c, s, x0 + 100 + dx, y + 14, 36, INK, k, "anton", "l", maxw=w - 130)


def tile(c, x, y, w, h, col, s, k, sub=None):
    if k <= 0: return
    sc = eob(k); c.save(); c.translate(x + w / 2, y + h / 2); c.scale(sc, sc)
    rr(c, -w / 2, -h / 2, w, h, 14); c.set_source_rgba(*col, .9); c.fill()
    text(c, s, 0, (8 if not sub else -2) + h * .12, int(h * .42), INK, 1, "anton")
    if sub: text(c, sub, 0, h * .38, int(h * .2), INK, .8, "bold")
    c.restore()


def ema(vals, n):
    a = 2 / (n + 1); out = []; e = vals[0]
    for v in vals:
        e = e + a * (v - e); out.append(e)
    return out


def poly(c, R, pts, k, col, w=5, a=1.0, scale=(0, 1)):
    """draw a list of values (one per candle slot) as a line across R up to fraction k"""
    x0, y0, x1, y1 = R; n = len(pts); lo, hi = scale
    m = k * n
    if m < 1: return
    cw = (x1 - x0) / n
    c.set_source_rgba(*col, a); c.set_line_width(w); c.set_line_join(1); c.set_line_cap(1)
    for i in range(int(min(n, math.ceil(m)))):
        X = x0 + (i + .5) * cw; Yy = y1 - (pts[i] - lo) / (hi - lo) * (y1 - y0)
        if i == 0: c.move_to(X, Yy)
        else: c.line_to(X, Yy)
    c.stroke()

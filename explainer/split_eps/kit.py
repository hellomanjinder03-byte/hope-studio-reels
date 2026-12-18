"""Shared drawing kit for split.py remakes (big hero candles, zones, number badges, save box)."""
import math
from split import candles, text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK


def Y(rect, v):
    x0, y0, x1, y1 = rect; return y1 - v * (y1 - y0)


def hero(c, rect, cx, o, h, l, cl, k=1.0, w=120, a=1.0, glow=0.0):
    """one big candle at x=cx; values 0..1 of the panel; k grows it from the open"""
    if k <= 0: return
    col = UP if cl >= o else DN
    cl2 = o + (cl - o) * eout(k); hk = eout(clamp(k * 1.3 - 0.3))
    top, bot = max(o, cl2), min(o, cl2)
    hi = top + (h - top) * hk; lo = bot - (bot - l) * hk
    if glow > 0:
        import cairocffi as cairo
        gy = Y(rect, (h + l) / 2); g = cairo.RadialGradient(cx, gy, 0, cx, gy, w * 2.2)
        g.add_color_stop_rgba(0, *col, 0.35 * glow); g.add_color_stop_rgba(1, *col, 0); c.set_source(g); c.paint()
    c.set_source_rgba(*col, a); c.set_line_width(max(6, w * 0.09)); c.set_line_cap(1)
    c.move_to(cx, Y(rect, hi)); c.line_to(cx, Y(rect, lo)); c.stroke()
    yt, yb = Y(rect, top), Y(rect, bot)
    rr(c, cx - w / 2, yt, w, max(6, yb - yt), 8); c.set_source_rgba(*col, a); c.fill()


def badge(c, n, x, y, k):
    if k <= 0: return
    s = eob(k); c.save(); c.translate(x, y); c.scale(s, s)
    c.arc(0, 0, 54, 0, 2 * math.pi); c.set_source_rgba(*GOLD, 1); c.fill()
    text(c, str(n), 0, 26, 74, INK, 1, "anton"); c.restore()


def zone(c, rect, v0, v1, col, k, label=None, x0f=0.0, pulse=0.0, T=0):
    if k <= 0: return
    x0, y0, x1, y1 = rect; xa = x0 + (x1 - x0) * x0f
    ya, yb = Y(rect, v1), Y(rect, v0)
    w = (x1 - xa) * eout(k)
    al = 0.22 + 0.10 * pulse * (0.5 + 0.5 * math.sin(T * 6))
    c.rectangle(xa, ya, w, yb - ya); c.set_source_rgba(*col, al); c.fill()
    c.rectangle(xa, ya, w, yb - ya); c.set_source_rgba(*col, 0.9 * k); c.set_line_width(3); c.stroke()
    if label: text(c, label, xa + 14, ya + 32, 24, col, k, "bold", "l")


def note(c, s, x, y, tx, ty, k, col=WHITE):
    """label with a line pointing at (tx, ty)"""
    if k <= 0: return
    c.set_source_rgba(*col, 0.9 * k); c.set_line_width(3)
    c.move_to(x, y); c.line_to(x + (tx - x) * eout(k), y + (ty - y) * eout(k)); c.stroke()
    c.arc(tx, ty, 7 * eout(k), 0, 2 * math.pi); c.fill()
    pill(c, s, x, y, k, (0.10, 0.12, 0.18), col, 26, 14, False)


def save_box(c, k, y=820, s="SAVE + SHARE"):
    if k <= 0: return
    sc = eob(k); c.save(); c.translate(540, y); c.scale(sc, sc)
    rr(c, -260, -70, 520, 140, 26); c.set_source_rgba(.02, .02, .05, .95); c.fill_preserve(); c.set_source_rgba(*GOLD, .9); c.set_line_width(4); c.stroke()
    text(c, s, 0, 32, 90, GOLD, 1, "anton"); c.restore()

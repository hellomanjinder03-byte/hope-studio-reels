"""Rounded bottom + Fibonacci golden zone (remake of the structure of @masterofbulls9 DfGWhhJBrBy, 5,345 shares /
33,458 likes, 1.05M views, a wordless 33 s chart replay): the bowl forms -> the first breakout over the rim fails ->
Fibonacci from the bowl low to the rim -> wait for the pullback into the 0.5 to 0.618 zone -> entry, stop, target at
the rim -> where it fails -> save + share. Our own words, voice and chart (gold on black, split.py alive)."""
import math
from split import series, candles, text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import hero, badge, zone, note, save_box, Y

CAP = {"en": [
 "This bowl traps breakout buyers first, then gives a cleaner entry.",
 "Price falls, slows, then curves back up. That round shape is a rounded bottom.",
 "The flat top is the rim. The first push above it often fails, and early buyers hit their stop, their automatic exit.",
 "So draw a Fibonacci, a ruler for pullbacks, from the bowl's low up to the rim.",
 "The golden zone sits between the fifty and sixty one point eight percent lines. Wait for a dip there.",
 "Entry inside the zone, stop just below it, first target back at the rim.",
 "Where it fails: a close below the zone means the bowl broke. Step aside.",
 "Save this, and share it with a friend who chases breakouts."]}

RIM, LOW = .80, .20
Z0, Z1 = .43, .50            # 0.618 and 0.5 retracement of LOW -> RIM
PURPLE = (0.62, 0.42, 0.95)
N = 56
U_BOWL, U_FAIL, U_DIP = .55, .64, .76


def _path():
    pts = [(.55 * i / 10, LOW + (RIM - LOW) * (2 * i / 10 - 1) ** 2) for i in range(11)]
    return pts + [(.585, .88), (.62, .76), (.64, .72), (.70, .55), (.76, .46), (.86, .66), (1.0, .82)]


DATA = series(_path(), N, 404, .012)


def chart(x, u, a=1.0):
    """draw the example chart up to fraction u of its width"""
    r = x.gold_r; n = int(N * clamp(u)); fr = N * clamp(u) - n
    if n + (fr > 0) <= 0: return
    data = DATA[: n + 1]
    rect = (r[0], r[1], r[0] + (r[2] - r[0]) * len(data) / N, r[3])
    candles(x.c, rect, data, (n + fr) / len(data), a)


def xu(x, u):
    r = x.gold_r; return r[0] + (r[2] - r[0]) * u


def hline(x, v, k, col, label, dash=True, x0f=0.0, x1f=1.0, side="r", dy=-14):
    if k <= 0: return
    c = x.c; r = x.gold_r; y = Y(r, v); xa = xu(x, x0f); xb = xu(x, x1f)
    c.set_source_rgba(*col, .95 * k); c.set_line_width(4)
    if dash: c.set_dash([14, 9])
    c.move_to(xa, y); c.line_to(xa + (xb - xa) * eout(k), y); c.stroke(); c.set_dash([])
    if label:
        text(c, label, xb - 8 if side == "r" else xa + 8, y + dy, 26, col, k, "bold", "r" if side == "r" else "l")


def bowl_curve(x, k):
    if k <= 0: return
    c = x.c; c.set_source_rgba(*PURPLE, .9); c.set_line_width(6)
    steps = int(60 * eout(k))
    for i in range(steps + 1):
        u = .55 * i / 60; v = LOW - .04 + (RIM - LOW + .04) * (2 * i / 60 - 1) ** 2
        (c.move_to if i == 0 else c.line_to)(xu(x, u), Y(x.gold_r, v))
    c.stroke()


def zone_box(x, k, pulse=1.0):
    zone(x.c, x.gold_r, Z0, Z1, GOLD, k, None, .5, pulse, x.T)


def b0(x):
    c = x.c
    chart(x, clamp(.45 + x.f * 1.4) * U_DIP)
    bowl_curve(x, x.k(.05, .3))
    hline(x, RIM, x.k(.02, .2), WHITE, None, x1f=.62)
    kt = x.k(x.ws("traps"), .1)
    if kt > 0:
        cx, cy = xu(x, .585), Y(x.gold_r, .93); s = eob(kt)
        c.set_source_rgba(*DN, 1); c.set_line_width(10)
        c.move_to(cx - 30 * s, cy - 30 * s); c.line_to(cx + 30 * s, cy + 30 * s); c.move_to(cx + 30 * s, cy - 30 * s); c.line_to(cx - 30 * s, cy + 30 * s); c.stroke()
        pill(c, "TRAP", cx - 150, cy + 10, kt, DN, WHITE, 30, 14)
    ke = x.k(x.ws("cleaner"), .15)
    zone_box(x, ke)
    pill(c, "CLEANER ENTRY", xu(x, .72), Y(x.gold_r, .32), ke, GOLD, INK, 30, 14)


def b1(x):
    c = x.c; kr = x.k(x.ws("round"), .2)
    chart(x, clamp(.4 + x.f * 1.1) * U_BOWL)
    bowl_curve(x, kr)
    for w, lab, v, u in (("falls", "FALLS", .62, .1), ("slows", "SLOWS", .24, .27), ("curves", "CURVES UP", .56, .48)):
        pill(c, lab, xu(x, u), Y(x.gold_r, v), x.k(x.ws(w), .08) * (1 - .6 * kr), (0.10, 0.12, 0.18), WHITE, 26, 12)
    pill(c, "ROUNDED BOTTOM", 540, 575, kr, PURPLE, WHITE, 38, 18)


def b2(x):
    c = x.c; r = x.gold_r
    kp = x.k(x.ws("push") - .03, .35)
    chart(x, U_BOWL + (U_FAIL - U_BOWL) * kp)
    bowl_curve(x, 1)
    hline(x, RIM, x.k(x.ws("rim") - .02, .15), WHITE, "RIM", x1f=.72)
    kf = x.k(x.ws("fails"), .1)
    pill(c, "BREAKOUT FAILS", 540, 575, kf, DN, WHITE, 36, 18)
    ks = x.k(x.ws("stop"), .25)
    for i in range(5):
        a = x.k(x.ws("early"), .1) * (1 - clamp(ks * 1.5 - i * .1))
        if a <= 0: continue
        c.arc(xu(x, .57 + .025 * i), Y(r, .70 - .02 * (i % 2)), 10 + 8 * clamp(ks * 3 - i * .2), 0, 6.3); c.set_source_rgba(*DN, a); c.fill()
    pill(c, "STOP = AUTOMATIC EXIT", 540, Y(r, .08), x.k(x.ws("automatic"), .1), (0.10, 0.12, 0.18), WHITE, 28, 14)


def fib(x, k_line, ks):
    c = x.c; r = x.gold_r; xa = xu(x, .30)
    if k_line > 0:   # the ruler: a dashed diagonal from the low up to the rim
        x0, y0 = xu(x, .275), Y(r, LOW); x1, y1 = xu(x, .55), Y(r, RIM)
        c.set_source_rgba(*WHITE, .9); c.set_line_width(4); c.set_dash([12, 8])
        c.move_to(x0, y0); c.line_to(x0 + (x1 - x0) * eout(k_line), y0 + (y1 - y0) * eout(k_line)); c.stroke(); c.set_dash([])
    for i, (v, lab, col) in enumerate(((RIM, "0", WHITE), (Z1, "0.5", GOLD), (Z0, "0.618", GOLD), (LOW, "1", WHITE))):
        hline(x, v, clamp(ks * 4 - i), col, lab, dash=True, x0f=.30, x1f=.99, dy=-10)


def b3(x):
    c = x.c
    chart(x, U_FAIL); bowl_curve(x, 1); hline(x, RIM, 1, WHITE, None, x1f=.3)
    fib(x, x.k(x.ws("draw"), .3), x.k(x.ws("draw") + .1, .3))
    pill(c, "FIBONACCI = PULLBACK RULER", 540, 575, x.k(x.ws("ruler") - .04, .1), GOLD, INK, 32, 16)


def b4(x):
    c = x.c; kd = x.k(x.ws("dip") - .05, .3)
    chart(x, U_FAIL + (U_DIP - U_FAIL) * kd); bowl_curve(x, 1)
    fib(x, 1, 1)
    kz = x.k(x.ws("golden"), .15); zone_box(x, kz)
    pill(c, "GOLDEN ZONE  0.5 TO 0.618", 540, 575, kz, GOLD, INK, 32, 16)
    if kd > .8:
        cx, cy = xu(x, U_DIP - .01), Y(x.gold_r, .44)
        c.arc(cx, cy, 34 + 6 * math.sin(x.T * 8), 0, 6.3); c.set_source_rgba(*GOLD, 1); c.set_line_width(5); c.stroke()


def b5(x):
    c = x.c; kr = x.k(x.ws("target"), .45)
    chart(x, U_DIP + (1 - U_DIP) * kr * .55); bowl_curve(x, 1)
    zone_box(x, 1, .5)
    hline(x, Z1, x.k(x.ws("Entry"), .12), GOLD, "ENTRY", dash=False, x0f=.5)
    hline(x, Z0 - .05, x.k(x.ws("stop"), .12), DN, "STOP", dash=False, x0f=.5, dy=34)
    hline(x, RIM, x.k(x.ws("target"), .12), UP, "TARGET: THE RIM", dash=False, x0f=.5)
    pill(c, "WAIT FOR THE ZONE", 540, 575, x.k(.02), GOLD, INK, 36, 18)


def b6(x):
    c = x.c; r = x.gold_r
    pill(c, "WHERE IT FAILS", 540, 575, x.k(.02), (0.2, 0.21, 0.25), WHITE, 36, 18)
    chart(x, U_DIP); bowl_curve(x, 1); zone_box(x, 1, 0)
    hline(x, Z0 - .05, 1, DN, "STOP", dash=False, x0f=.5, dy=34)
    kc = x.k(x.ws("close") - .04, .3)
    hero(c, r, xu(x, .82), .45, .47, .25, .28, kc, 60, glow=kc)
    pill(c, "CLOSE BELOW = BOWL BROKE", 540, Y(r, .08), x.k(x.ws("broke") - .05, .12), DN, WHITE, 30, 14)


def b7(x):
    c = x.c; chart(x, U_DIP, .18); save_box(c, clamp(.6 + x.f * 4), 760)
    for i, s in enumerate(("SPOT THE BOWL", "SKIP THE FIRST BREAKOUT", "ENTER IN THE GOLDEN ZONE")):
        k = x.k(.04 + i * .08, .1)
        if k <= 0: continue
        rr(c, 170, 900 + i * 100 - 40, 740, 72, 16); c.set_source_rgba(.08, .09, .13, .95 * k); c.fill()
        badge(c, i + 1, 220, 896 + i * 100, k)
        text(c, s, 290, 912 + i * 100, 32, WHITE, k, "bold", "l")


def safe(fn):
    def w(x):
        r = x.gold_r; x.gold_r = (r[0], r[1], min(r[2], 930), r[3]); fn(x)
    return w


EP = {"voice": {"en": "roundbottom_en"}, "cap": CAP,
      "hook": {"en": ["THIS BOWL TRAPS BUYERS", "THEN GIVES THE ENTRY"]},
      "foot": {"en": "Example chart, not live data. Education only, not financial advice."},
      "layout": ["gold"] * 8, "beats": [safe(b) for b in (b0, b1, b2, b3, b4, b5, b6, b7)], "alive": True}

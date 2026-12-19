"""ATR stop, motion rebuild (owner 19 Dec). $2 stop inside $4 noise; 1.5 x ATR = $6; same $12 risk with a smaller lot."""
import math, random
from split import series, candles, text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import save_box, Y

CAP = {"en": [
 "His stop was two dollars away. One normal wiggle hit it, then gold went his way, without him.",
 "Every candle wiggles a few dollars, for no special reason. Traders call that noise.",
 "ATR, the average true range, measures it. It's the average size of recent candles. Here, about four dollars.",
 "A two dollar stop inside a four dollar wiggle gets hit by noise. Put it outside: one and a half times the ATR. Six dollars.",
 "Same risk. A two dollar stop at point zero six lot risks twelve dollars. A six dollar stop at point zero two lot, still twelve.",
 "ATR changes all day, so check it before every trade. Save this, and share it with a trader friend."]}

# scale: .02 per $1 ; entry at .5
E = 0.5
def lv(d): return E + d * 0.02
WIG = series([(0, .5), (.15, .44), (.3, .52), (.45, .46), (.6, .54), (1, .78)], 22, 91, .03)


def stop(x, d, k, col=DN, lab=None):
    c = x.c; r = x.gold_r
    if k <= 0: return
    y = Y(r, lv(-d)); c.set_dash([12, 8]); c.set_source_rgba(*col, k); c.set_line_width(4)
    c.move_to(r[0], y); c.line_to(r[0] + (r[2] - r[0]) * eout(k), y); c.stroke(); c.set_dash([])
    text(c, lab or f"STOP -${d}", r[2] - 110, y + 36, 28, col, k, "anton")


def entry(x, k=1):
    c = x.c; r = x.gold_r; y = Y(r, E)
    c.set_source_rgba(*GOLD, .8 * k); c.set_line_width(3); c.move_to(r[0], y); c.line_to(r[2], y); c.stroke()
    text(c, "ENTRY", r[0] + 70, y - 14, 24, GOLD, k, "bold")


def b0(x):
    c = x.c; r = x.gold_r
    entry(x); stop(x, 2, clamp(0.5 + x.k(0, .1)))
    candles(c, r, WIG, clamp(0.25 + x.f * 1.05))
    kh = x.k(x.ws("hit"), .08)
    if kh > 0:
        xx = r[0] + (r[2] - r[0]) * .17; yy = Y(r, lv(-2)); c.arc(xx, yy, 30 + 30 * kh, 0, 6.3); c.set_source_rgba(*DN, (1 - kh) * .8 + .2); c.set_line_width(5); c.stroke()
        pill(c, "STOPPED OUT", xx + 60, yy + 80, kh, DN, WHITE, 28, 14)
    kw = x.k(x.ws("without"), .1)
    pill(c, "WITHOUT HIM", r[2] - 200, Y(r, .8) - 30, kw, UP, INK, 28, 14)


def b1(x):
    c = x.c; r = x.gold_r
    pill(c, "NOISE", 540, 575, x.k(.02), GOLD, INK, 44, 22)
    p = series([(0, .5), (1, .52)], 22, 92, .035)
    candles(c, r, p, clamp(0.3 + x.f))
    kn = x.k(x.ws("noise"), .15)
    if kn > 0:
        c.rectangle(r[0], Y(r, .58), r[2] - r[0], Y(r, .42) - Y(r, .58)); c.set_source_rgba(*GOLD, .12 * kn); c.fill()
    for i in range(3):   # little shake arrows
        k = x.k(.1 + i * .12, .1)
        if k > 0: text(c, "~", 260 + i * 280, 1180 + 10 * math.sin(x.T * 8 + i), 80, MUTED, k, "anton")


def b2(x):
    c = x.c; r = x.gold_r
    pill(c, "ATR = AVERAGE CANDLE SIZE", 540, 575, x.k(.02), GOLD, INK, 34, 18)
    p = series([(0, .45), (1, .6)], 10, 93, .03)
    x0, y0, x1, y1 = r
    candles(c, (x0, y0, x0 + (x1 - x0) * .6, y1), p, clamp(0.6 + x.f))
    # measuring brackets on the last candles
    for i in range(3):
        k = x.k(x.ws("average") + i * .05, .1)
        if k <= 0: continue
        xx = x0 + (x1 - x0) * (.62 + i * .12); yt = Y(r, .62); yb = Y(r, .54)
        c.set_source_rgba(*GOLD, k); c.set_line_width(4)
        c.move_to(xx - 16, yt); c.line_to(xx + 16, yt); c.move_to(xx, yt); c.line_to(xx, yb); c.move_to(xx - 16, yb); c.line_to(xx + 16, yb); c.stroke()
    k4 = x.k(x.ws("four"), .1)
    if k4 > 0:
        s = eob(k4); c.save(); c.translate(780, 1120); c.scale(s, s); text(c, "ATR ~ $4", 0, 0, 80, GOLD, 1, "anton"); c.restore()


def b3(x):
    c = x.c; r = x.gold_r
    entry(x)
    c.rectangle(r[0], Y(r, lv(4)), r[2] - r[0], Y(r, lv(-4)) - Y(r, lv(4))); c.set_source_rgba(1, 1, 1, .06); c.fill()
    text(c, "NORMAL WIGGLE $4", 540, Y(r, lv(4)) - 14, 26, MUTED, clamp(0.4 + x.k(0, .1)), "bold")
    ko = x.k(x.ws("outside"), .1)
    stop(x, 2, 1 - ko * .7)
    stop(x, 6, x.k(x.ws("six") - .05, .15), UP, "STOP -$6")
    p = series([(0, .5), (.3, .44), (.5, .54), (.7, .47), (1, .62)], 22, 94, .028)
    candles(c, r, p, clamp(0.3 + x.f))
    pill(c, "1.5 x ATR = $6", 540, 575, x.k(x.ws("half"), .1), UP, INK, 36, 18)


def b4(x):
    c = x.c
    pill(c, "SAME $12 RISK", 540, 575, x.k(.02), GOLD, INK, 40, 20)
    for i, (stp, lot, pd) in enumerate((("$2 STOP", "0.06 LOT", "$6 PER $1"), ("$6 STOP", "0.02 LOT", "$2 PER $1"))):
        k = clamp(0.3 + x.k(i * .35, .2)); xx = 290 + i * 500
        rr(c, xx - 220, 680, 440, 480, 24); c.set_source_rgba(.08, .09, .13, .95 * k); c.fill()
        text(c, stp, xx, 770, 56, DN if i == 0 else UP, k, "anton"); text(c, lot, xx, 850, 44, WHITE, k, "anton")
        text(c, pd, xx, 910, 28, MUTED, k, "bold")
        kr = x.k(i * .35 + .15, .12)
        text(c, "= $12", xx, 1060, 90, GOLD, kr, "anton")


def b5(x):
    c = x.c; r = x.gold_r; ks = x.k(x.ws("save") - .02); a = 1 - .7 * ks
    p = series([(0, .5), (.5, .55), (1, .5)], 26, 95, .02 + .03 * (.5 + .5 * math.sin(x.T)))
    candles(c, r, p, clamp(0.4 + x.f), a)
    v = 4 + 2.5 * math.sin(x.T * 1.7)
    text(c, f"ATR ${v:.1f}", 540, 760, 80, GOLD, a * clamp(0.4 + x.k(0, .1)), "anton")
    pill(c, "CHECK BEFORE EVERY TRADE", 540, 575, x.k(.02) * a, GOLD, INK, 34, 18)
    save_box(c, ks, 1000)


EP = {"voice": {"en": "atrstop2_en"}, "cap": CAP, "hook": {"en": ["STOPPED OUT BY A WIGGLE", "THEN GOLD WENT HIS WAY"]},
      "foot": {"en": "Example prices, not live data. Education only, not financial advice."},
      "layout": ["gold"] * 6, "beats": [b0, b1, b2, b3, b4, b5], "music": "m02_lofi_focus.mp3", "alive": True}

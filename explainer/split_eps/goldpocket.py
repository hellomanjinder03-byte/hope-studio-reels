"""Which FVG to trade: BOS + Fibonacci golden pocket (remake of @tradinggaintg DgpRQKlRP8w, 26,840 likes, owner asked 17 Dec)."""
import math
from split import series, candles, text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import zone, save_box, Y, hero

CAP = {"en": [
 "Seeing fair value gaps everywhere? Here's how to pick the one worth trading.",
 "A fair value gap is the empty space between candle one's high and candle three's low.",
 "Step one, find a break of structure. Price clearly breaks the last high.",
 "Step two, draw the Fibonacci tool from that swing low to the swing high.",
 "Step three, find the golden pocket, between point six one eight and point six five. A gap inside it is your entry zone.",
 "Stop just below the gap. Target, the swing high. Risk one percent, max.",
 "No break of structure, no trade. Save this, and share it with a trader friend."]}

LO, HI, PH = 0.22, 0.86, 0.62            # swing low, swing high, previous high
P618 = HI - 0.618 * (HI - LO); P65 = HI - 0.65 * (HI - LO)   # golden pocket
UPLEG = series([(0, .5), (.25, PH), (.5, LO), (1, HI)], 26, 111, .012)
BACK = series([(0, HI), (1, (P618 + P65) / 2)], 7, 112, .01)
RUN = series([(0, (P618 + P65) / 2), (1, HI + .02)], 8, 113, .01)
GAP = (P65 - .015, P618 + .015)


def b0(x):
    c = x.c; r = x.gold_r
    p = series([(0, .3), (.2, .7), (.4, .35), (.6, .75), (.8, .4), (1, .7)], 34, 114, .02)
    candles(c, r, p, clamp(0.4 + x.f))
    for i in range(6):
        k = x.k(i * .08, .06)
        if k > 0:
            xx = r[0] + (r[2] - r[0]) * (.1 + i * .15); yy = Y(r, [.5, .6, .45, .62, .55, .58][i])
            c.rectangle(xx, yy - 20, 120, 40); c.set_source_rgba(*GOLD, .3 * k * (0.6 + .4 * math.sin(x.T * 5 + i))); c.fill()
    pill(c, "WHICH ONE?", 540, 575, x.k(x.ws("pick"), .1), DN, WHITE, 40, 20)


def b1(x):
    c = x.c; r = x.gold_r; x0, _, x1, _ = r
    pill(c, "FAIR VALUE GAP", 540, 575, x.k(.02), GOLD, INK, 40, 20)
    for (o, h, l, cl), f, t in (((0.26, 0.36, 0.22, 0.33), .25, 0), ((0.33, 0.70, 0.31, 0.64), .45, .08), ((0.52, 0.80, 0.50, 0.76), .65, .16)):
        hero(c, r, x0 + (x1 - x0) * f, o, h, l, cl, clamp(0.3 + x.k(t, .15)), 120)
    zone(c, r, 0.36, 0.50, GOLD, x.k(x.ws("empty"), .15), "FVG", 0.18, 1, x.T)


def leg(x, up=1.0, back=0.0, run=0.0, a=1.0):
    c = x.c; r = x.gold_r; x0, y0, x1, y1 = r
    candles(c, (x0, y0, x0 + (x1 - x0) * .62, y1), UPLEG, up, a)
    if back > 0: candles(c, (x0 + (x1 - x0) * .62, y0, x0 + (x1 - x0) * .8, y1), BACK, back, a)
    if run > 0: candles(c, (x0 + (x1 - x0) * .8, y0, x1, y1), RUN, run, a)


def b2(x):
    c = x.c; r = x.gold_r
    pill(c, "STEP 1: BREAK OF STRUCTURE", 540, 575, x.k(.02), GOLD, INK, 34, 16)
    leg(x, clamp(0.3 + x.f))
    kp = x.k(.05, .1)
    c.set_dash([12, 8]); c.set_source_rgba(1, 1, 1, .6 * kp); c.set_line_width(3); c.move_to(r[0], Y(r, PH)); c.line_to(r[2], Y(r, PH)); c.stroke(); c.set_dash([])
    text(c, "LAST HIGH", r[0] + 110, Y(r, PH) - 14, 26, WHITE, kp, "bold")
    kb = x.k(x.ws("breaks"), .1)
    pill(c, "BOS", r[0] + (r[2] - r[0]) * .5, Y(r, PH) - 50, kb, UP, INK, 32, 16)


def fib(x, k, hl=0.0):
    c = x.c; r = x.gold_r
    for lv, lab in ((0, "0"), (.5, "0.5"), (.618, "0.618"), (.65, "0.65"), (1, "1")):
        v = HI - lv * (HI - LO); kk = clamp(k * 5 - lv * 4)
        if kk <= 0: continue
        gp = lv in (.618, .65)
        c.set_source_rgba(*(GOLD if gp else MUTED), kk); c.set_line_width(3 if gp else 2)
        c.move_to(r[0], Y(r, v)); c.line_to(r[0] + (r[2] - r[0]) * eout(kk), Y(r, v)); c.stroke()
        text(c, lab, r[2] - 50, Y(r, v) - 8, 22, GOLD if gp else MUTED, kk, "bold")
    if hl > 0:
        c.rectangle(r[0], Y(r, P618), r[2] - r[0], Y(r, P65) - Y(r, P618)); c.set_source_rgba(*GOLD, (.22 + .1 * math.sin(x.T * 6)) * hl); c.fill()


def b3(x):
    c = x.c; r = x.gold_r
    pill(c, "STEP 2: FIBONACCI", 540, 575, x.k(.02), GOLD, INK, 36, 18)
    leg(x, 1)
    kf = x.k(x.ws("draw"), .4); fib(x, kf)
    if kf > 0:
        xa = r[0] + (r[2] - r[0]) * .31; xb = r[0] + (r[2] - r[0]) * .6
        c.set_source_rgba(*WHITE, .8); c.set_line_width(3); c.move_to(xa, Y(r, LO)); c.line_to(xa + (xb - xa) * eout(kf), Y(r, LO) + (Y(r, HI) - Y(r, LO)) * eout(kf)); c.stroke()
    text(c, "SWING LOW", r[0] + (r[2] - r[0]) * .31, Y(r, LO) + 40, 26, UP, x.k(x.ws("low"), .1), "bold")
    text(c, "SWING HIGH", r[0] + (r[2] - r[0]) * .6, Y(r, HI) - 24, 26, UP, x.k(x.ws("high"), .1), "bold")


def b4(x):
    c = x.c; r = x.gold_r
    pill(c, "STEP 3: GOLDEN POCKET", 540, 575, x.k(.02), GOLD, INK, 36, 18)
    leg(x, 1, clamp(x.f * 1.3)); fib(x, 1, x.k(x.ws("pocket"), .15))
    kg = x.k(x.ws("gap") - .02, .15)
    zone(c, r, GAP[0], GAP[1], UP, kg, None, .3, 1, x.T)
    pill(c, "ENTRY ZONE", 540, 1240, x.k(x.ws("entry"), .1), UP, INK, 34, 16)


def b5(x):
    c = x.c; r = x.gold_r
    leg(x, 1, 1, clamp(x.f * 1.4)); fib(x, 1, .5)
    zone(c, r, GAP[0], GAP[1], UP, 1, None, .3, 0, x.T)
    ks = x.k(x.ws("stop"), .1); kt = x.k(x.ws("target"), .1)
    if ks > 0:
        y = Y(r, GAP[0] - .03); c.set_source_rgba(*DN, ks); c.set_line_width(4); c.move_to(r[0] + (r[2] - r[0]) * .6, y); c.line_to(r[2], y); c.stroke()
        text(c, "STOP", r[2] - 60, y + 32, 28, DN, ks, "anton")
    if kt > 0:
        y = Y(r, HI); c.set_source_rgba(*UP, kt); c.set_line_width(4); c.move_to(r[0] + (r[2] - r[0]) * .6, y); c.line_to(r[2], y); c.stroke()
        text(c, "TARGET", r[2] - 80, y - 14, 28, UP, kt, "anton")
    pill(c, "RISK 1% MAX", 540, 575, x.k(x.ws("risk"), .1), GOLD, INK, 36, 18)


def b6(x):
    c = x.c; ks = x.k(x.ws("save") - .02); a = 1 - .7 * ks
    leg(x, 1, 1, 1, a)
    pill(c, "NO BOS = NO TRADE", 540, 575, x.k(.02) * a, DN, WHITE, 40, 20)
    save_box(c, ks, 960)


EP = {"voice": {"en": "goldpocket_en"}, "cap": CAP, "hook": {"en": ["WHICH FAIR VALUE GAP", "IS WORTH TRADING?"]},
      "foot": {"en": "Example chart, not live data. Education only, not financial advice."},
      "layout": ["gold"] * 7, "beats": [b0, b1, b2, b3, b4, b5, b6], "music": "m02_lofi_focus.mp3", "alive": True}

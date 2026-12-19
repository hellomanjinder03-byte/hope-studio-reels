"""Box theory: yesterday's high/low box (remake of @thetraderboy_back Dd-sPPXzikN, 5,119 shares / 12,546 likes, 250K views)."""
import math
from split import series, candles, text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import zone, save_box, Y, hero

CAP = {"en": [
 "This one box can make your gold trading much simpler.",
 "On the daily chart, draw a box from yesterday's high to yesterday's low, with a line through the middle.",
 "Now go to the fifteen minute chart. Price at the top of the box? Look for sells, and target the bottom.",
 "Price at the bottom? Look for buys, and target the top. Price in the middle? Do nothing.",
 "At the bottom, watch for a fast drop, then a small green candle with a long wick below. Sellers got trapped.",
 "Enter when price breaks above that candle. Stop just below it. Target, the top of the box.",
 "Save this, and share it with a trader friend."]}

TOP, BOT = 0.78, 0.26; MID = (TOP + BOT) / 2


def box(x, k, a=1.0, mid=True):
    c = x.c; r = x.gold_r
    if k <= 0: return
    w = (r[2] - r[0]) * eout(k)
    c.rectangle(r[0], Y(r, TOP), w, Y(r, BOT) - Y(r, TOP)); c.set_source_rgba(*GOLD, .07 * a); c.fill()
    c.set_source_rgba(*GOLD, .9 * a); c.set_line_width(4)
    for v in (TOP, BOT): c.move_to(r[0], Y(r, v)); c.line_to(r[0] + w, Y(r, v)); c.stroke()
    if mid:
        c.set_dash([10, 8]); c.move_to(r[0], Y(r, MID)); c.line_to(r[0] + w, Y(r, MID)); c.stroke(); c.set_dash([])
    text(c, "YESTERDAY HIGH", r[0] + 130, Y(r, TOP) - 14, 24, GOLD, k * a, "bold"); text(c, "YESTERDAY LOW", r[0] + 125, Y(r, BOT) + 36, 24, GOLD, k * a, "bold")


def b0(x):
    c = x.c; r = x.gold_r
    p = series([(0, .5), (.2, .74), (.45, .3), (.7, .7), (1, .35)], 30, 121, .012)
    box(x, clamp(0.4 + x.k(0, .2))); candles(c, r, p, clamp(0.4 + x.f))
    k = x.k(x.ws("simpler"), .1)
    pill(c, "ONE BOX", 540, 575, clamp(0.4 + x.k(0, .1)), GOLD, INK, 44, 22)


def b1(x):
    c = x.c; r = x.gold_r; x0, _, x1, _ = r
    pill(c, "DAILY CHART", 540, 575, x.k(.02), GOLD, INK, 40, 20)
    for i, (o, h, l, cl) in enumerate(((.4, .5, .32, .46), (.46, .6, .42, .55), (.55, .78, .26, .7))):
        hero(c, r, x0 + 80 + i * 110, o, h, l, cl, clamp(0.4 + x.k(i * .08, .12)), 70, glow=1.0 if i == 2 else 0)
    box(x, x.k(x.ws("box"), .3), mid=x.k(x.ws("middle"), .1) > 0)


def arrow(c, x0, y0, y1, k, col):
    if k <= 0: return
    y = y0 + (y1 - y0) * eout(k); c.set_source_rgba(*col, 1); c.set_line_width(8); c.move_to(x0, y0); c.line_to(x0, y); c.stroke()
    d = 1 if y1 > y0 else -1; c.move_to(x0 - 24, y - 24 * d); c.line_to(x0, y); c.line_to(x0 + 24, y - 24 * d); c.stroke()


def b2(x):
    c = x.c; r = x.gold_r
    pill(c, "15 MINUTE CHART", 540, 575, x.k(.02), GOLD, INK, 38, 18)
    box(x, 1)
    p = series([(0, .5), (1, .76)], 18, 122, .012); candles(c, (r[0], r[1], r[0] + (r[2] - r[0]) * .6, r[3]), p, clamp(0.3 + x.f))
    ks = x.k(x.ws("sells"), .1)
    pill(c, "LOOK FOR SELLS", 780, Y(r, TOP) + 60, ks, DN, WHITE, 30, 14)
    arrow(c, 780, Y(r, TOP) + 110, Y(r, BOT) - 20, x.k(x.ws("target"), .3), DN)


def b3(x):
    c = x.c; r = x.gold_r
    box(x, 1)
    p = series([(0, .5), (1, .28)], 18, 123, .012); candles(c, (r[0], r[1], r[0] + (r[2] - r[0]) * .5, r[3]), p, clamp(0.3 + x.f))
    kb = x.k(x.ws("buys"), .1)
    pill(c, "LOOK FOR BUYS", 780, Y(r, BOT) - 60, kb, UP, INK, 30, 14)
    arrow(c, 780, Y(r, BOT) - 110, Y(r, TOP) + 20, x.k(x.ws("top"), .3), UP)
    km = x.k(x.ws("middle"), .1)
    if km > 0:
        c.rectangle(r[0], Y(r, MID + .06), r[2] - r[0], Y(r, MID - .06) - Y(r, MID + .06)); c.set_source_rgba(.5, .5, .55, .25 * km); c.fill()
        pill(c, "MIDDLE = DO NOTHING", 540, 575, km, (0.2, 0.21, 0.25), WHITE, 34, 16)


def b4(x):
    c = x.c; r = x.gold_r; x0, _, x1, _ = r
    box(x, 1)
    p = series([(0, .42), (.6, .33), (1, .3)], 10, 124, .01)
    candles(c, (x0, r[1], x0 + (x1 - x0) * .55, r[3]), p, clamp(0.4 + x.f))
    kd = x.k(x.ws("drop"), .15)
    hero(c, r, x0 + (x1 - x0) * .64, .3, .31, .18, .19, kd, 70)
    kg = x.k(x.ws("green"), .2)
    hero(c, r, x0 + (x1 - x0) * .74, .2, .25, .08, .24, kg, 70, glow=kg)
    pill(c, "LONG WICK BELOW", x0 + (x1 - x0) * .74, Y(r, .08) + 50, x.k(x.ws("wick"), .1), (0.10, 0.12, 0.18), WHITE, 26, 12, False)
    pill(c, "SELLERS TRAPPED", 540, 575, x.k(x.ws("trapped"), .1), DN, WHITE, 38, 18)


def b5(x):
    c = x.c; r = x.gold_r; x0, _, x1, _ = r
    box(x, 1)
    p = series([(0, .42), (.6, .33), (1, .3)], 10, 124, .01); candles(c, (x0, r[1], x0 + (x1 - x0) * .55, r[3]), p, 1)
    hero(c, r, x0 + (x1 - x0) * .64, .3, .31, .18, .19, 1, 70); hero(c, r, x0 + (x1 - x0) * .74, .2, .25, .08, .24, 1, 70)
    ke = x.k(x.ws("enter"), .1); kst = x.k(x.ws("stop"), .1)
    if ke > 0:
        y = Y(r, .25); c.set_source_rgba(*GOLD, ke); c.set_line_width(4); c.move_to(x0 + (x1 - x0) * .7, y); c.line_to(x1, y); c.stroke(); text(c, "ENTRY", x1 - 70, y - 12, 26, GOLD, ke, "anton")
    if kst > 0:
        y = Y(r, .06); c.set_source_rgba(*DN, kst); c.set_line_width(4); c.move_to(x0 + (x1 - x0) * .7, y); c.line_to(x1, y); c.stroke(); text(c, "STOP", x1 - 60, y + 32, 26, DN, kst, "anton")
    kt = x.k(x.ws("target"), .3)
    if kt > 0:
        candles(c, (x0 + (x1 - x0) * .8, r[1], x1, r[3]), series([(0, .25), (1, .78)], 7, 125, .01), kt)
        pill(c, "TARGET: TOP OF THE BOX", 540, 575, kt, UP, INK, 34, 16)


def b6(x):
    c = x.c; ks = x.k(.05); box(x, 1, 1 - .6 * ks); save_box(c, ks, 900)


EP = {"voice": {"en": "box_en"}, "cap": CAP, "hook": {"en": ["THIS ONE BOX", "MAKES GOLD SIMPLER"]},
      "foot": {"en": "Example chart, not live data. Education only, not financial advice."},
      "layout": ["gold"] * 7, "beats": [b0, b1, b2, b3, b4, b5, b6], "music": "m02_lofi_focus.mp3", "alive": True}

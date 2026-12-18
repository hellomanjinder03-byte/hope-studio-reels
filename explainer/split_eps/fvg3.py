"""3 bullish FVGs are not the same trade (remake of @trading.playbook.official Dfhfl2XAiBm, 20,013 shares / 52,802 likes,
1.1M views). Same structure: hook (three gaps, three stories), define FVG, gap 1 (close inside candle 2's top wick ->
pullback to the middle, then up), gap 2 (close far above -> breakaway, no pullback), gap 3 (close inside candle 2's body ->
fills and reverses, inverse FVG), the rule, save + share."""
import math
from split import series, candles, text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import hero, badge, zone, note, save_box, Y

CAP = {"en": [
 "Not every fair value gap is the same trade. Here are three.",
 "A fair value gap is the empty space a fast move leaves, between candle one's high and candle three's low.",
 "Gap one. Candle three closes inside candle two's top wick. Price usually pulls back to the middle of the gap, then goes up.",
 "Gap two. Candle three closes far above that wick. Buyers are strong, so price often runs with no pullback. A breakaway gap.",
 "Gap three. Candle three closes back inside candle two's body. Sellers win. Price often fills the gap and turns down. An inverse gap.",
 "So always check how candle three closed. Save this, and share it with a trader friend."]}

# three candle set: candle 1 high = .36, candle 3 low = .50  -> gap .36 .. .50
C1 = (0.26, 0.36, 0.22, 0.33)
C2 = (0.33, 0.70, 0.31, 0.64)


def three(x, c3, k1, k2, k3, w=120, xs=(0.22, 0.40, 0.58)):
    r = x.gold_r; x0, _, x1, _ = r
    for (o, h, l, cl), k, f in ((C1, k1, xs[0]), (C2, k2, xs[1]), (c3, k3, xs[2])):
        hero(x.c, r, x0 + (x1 - x0) * f, o, h, l, cl, k, w)


def gapbox(x, k, col=GOLD, lo=0.36, hi=0.50, x0f=0.16, mid=False, label="FVG"):
    zone(x.c, x.gold_r, lo, hi, col, k, label, x0f, 1, x.T)
    if mid and k > 0:
        r = x.gold_r; ym = Y(r, (lo + hi) / 2); xa = r[0] + (r[2] - r[0]) * x0f
        x.c.set_dash([12, 8]); x.c.set_source_rgba(*WHITE, .8 * k); x.c.set_line_width(3); x.c.move_to(xa, ym); x.c.line_to(r[2], ym); x.c.stroke(); x.c.set_dash([])
        text(x.c, "50%", r[2] - 50, ym - 10, 24, WHITE, k, "bold")


def after(x, path, k, seed, x0f=0.66):
    r = x.gold_r; x0, y0, x1, y1 = r
    candles(x.c, (x0 + (x1 - x0) * x0f, y0, x1, y1), series(path, 9, seed, .012), clamp(k))


def b0(x):
    c = x.c
    for i in range(3):
        k = 1.0 if i == 0 else x.k(0.05 + i * 0.18, .12)
        if k <= 0: continue
        cx = 220 + i * 320; s = eob(k)
        c.save(); c.translate(cx, 930); c.scale(s, s)
        rr(c, -130, -220, 260, 440, 22); c.set_source_rgba(.08, .09, .13, .95); c.fill_preserve(); c.set_source_rgba(*GOLD, .6); c.set_line_width(2); c.stroke()
        text(c, f"GAP {i + 1}", 0, -170, 34, GOLD, 1, "anton")
        rect = (-110, -130, 110, 200)
        for (o, h, l, cl), f in ((C1, -0.6), (C2, 0), ((0.62, 0.66, 0.52, 0.66) if i == 0 else (0.74, 0.92, 0.70, 0.90) if i == 1 else (0.62, 0.66, 0.52, 0.55), 0.6)):
            hero(c, rect, f * 70, o, h, l, cl, 1, 40)
        c.rectangle(-110, Y(rect, .5), 220, Y(rect, .36) - Y(rect, .5)); c.set_source_rgba(*GOLD, .25); c.fill()
        c.restore()
    pill(c, "3 DIFFERENT STORIES", 540, 1230, x.k(.8, .1), GOLD, INK, 32, 16)


def b1(x):
    c = x.c
    three(x, (0.52, 0.80, 0.50, 0.76), x.k(0, .12), x.k(.1, .15), x.k(.22, .15))
    pill(c, "FAIR VALUE GAP", 540, 575, x.k(.02), GOLD, INK, 40, 20)
    kg = x.k(x.ws("empty"), .15); gapbox(x, kg)
    r = x.gold_r; x0, _, x1, _ = r
    note(c, "CANDLE 1 HIGH", x0 + (x1 - x0) * 0.75, Y(r, 0.30), x0 + (x1 - x0) * 0.22, Y(r, 0.36), x.k(x.ws("one's"), .12))
    note(c, "CANDLE 3 LOW", x0 + (x1 - x0) * 0.80, Y(r, 0.60), x0 + (x1 - x0) * 0.58, Y(r, 0.50), x.k(x.ws("three's"), .12))


def b2(x):
    c = x.c; badge(c, 1, 110, 650, x.k(0, .1))
    three(x, (0.66, 0.76, 0.50, 0.68), 1, 1, x.k(.08, .2))
    gapbox(x, x.k(.05, .1), mid=x.k(x.ws("middle"), .1) > 0)
    r = x.gold_r; x0, _, x1, _ = r
    note(c, "CLOSES IN THE WICK", 540, 650, x0 + (x1 - x0) * 0.58, Y(r, 0.68), x.k(x.ws("closes"), .12))
    kp = x.k(x.ws("pulls"), .5)
    after(x, [(0, .66), (.35, .44), (1, .9)], kp, 31)
    pill(c, "PULLBACK, THEN UP", 540, 575, x.k(x.ws("pulls"), .1), UP, INK, 34, 18)


def b3(x):
    c = x.c; badge(c, 2, 110, 650, x.k(0, .1))
    three(x, (0.74, 0.94, 0.70, 0.92), 1, 1, x.k(.08, .2))
    gapbox(x, x.k(.05, .1))
    r = x.gold_r; x0, _, x1, _ = r
    note(c, "FAR ABOVE THE WICK", 540, 650, x0 + (x1 - x0) * 0.58, Y(r, 0.90), x.k(x.ws("far"), .12))
    after(x, [(0, .9), (.5, .95), (1, .99)], x.k(x.ws("runs"), .45), 32)
    pill(c, "BREAKAWAY GAP", 540, 575, x.k(x.ws("breakaway"), .1), UP, INK, 34, 18)


def b4(x):
    c = x.c; badge(c, 3, 110, 650, x.k(0, .1))
    three(x, (0.68, 0.70, 0.52, 0.56), 1, 1, x.k(.08, .2))
    kr = x.k(x.ws("fills"), .1)
    gapbox(x, x.k(.05, .1), DN if kr > 0 else GOLD, label="IFVG" if x.k(x.ws("inverse"), .05) > 0 else "FVG")
    r = x.gold_r; x0, _, x1, _ = r
    note(c, "CLOSES IN THE BODY", 540, 650, x0 + (x1 - x0) * 0.58, Y(r, 0.56), x.k(x.ws("closes"), .12))
    after(x, [(0, .56), (.4, .34), (1, .12)], x.k(x.ws("fills"), .45), 33)
    pill(c, "FILLS, THEN DOWN", 540, 575, x.k(x.ws("fills"), .1), DN, WHITE, 34, 18)


def b5(x):
    c = x.c; ks = x.k(x.ws("save") - .02)
    a = 1 - 0.6 * ks
    three(x, (0.66, 0.76, 0.50, 0.68), 1, 1, 1)
    r = x.gold_r; x0, _, x1, _ = r
    cx3 = x0 + (x1 - x0) * 0.58
    ka = x.k(x.ws("check"), .12)
    if ka > 0:
        c.arc(cx3, Y(r, 0.68), 110 + 8 * math.sin(x.T * 6), 0, 2 * math.pi); c.set_source_rgba(*GOLD, ka * a); c.set_line_width(6); c.stroke()
    pill(c, "CHECK HOW CANDLE 3 CLOSED", 540, 575, x.k(.03) * (1 - ks), GOLD, INK, 34, 18)
    save_box(c, ks)


EP = {
    "voice": {"en": "fvg3_en"},
    "cap": CAP,
    "hook": {"en": ["3 FAIR VALUE GAPS", "3 DIFFERENT TRADES"]},
    "foot": {"en": "Example candles, not live data. Education only, not financial advice."},
    "layout": ["gold"] * 6,
    "beats": [b0, b1, b2, b3, b4, b5],
    "music": "m02_lofi_focus.mp3",
    "alive": True,
}

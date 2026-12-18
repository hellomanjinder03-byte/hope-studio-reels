"""5 candles you must read (remake of @tradinggaintg DgaA4qcx4Bb, 27,437 shares / 67,531 likes, 1.18M views).
Same structure: hook (you only see colours), hammer, shooting star, doji, bullish engulfing, bearish engulfing,
warning (one candle alone means nothing, only at a key level), save + share."""
import math
from split import series, candles, text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import hero, badge, zone, note, save_box, Y

CAP = {"en": [
 "Can't read these five candles? Then you're not reading the chart, just colours.",
 "One, the hammer. After a fall, a long wick below. Sellers pushed down, buyers pulled it back up.",
 "Two, the shooting star. The hammer flipped, at the top, with a long wick above. Buyers got rejected.",
 "Three, the doji. Open and close at almost the same price. Nobody is in control.",
 "Four, bullish engulfing. A big green candle covers the whole red one before it. Buyers took control.",
 "Five, bearish engulfing. The opposite. Sellers took control.",
 "But one candle means nothing alone. It matters at a key level. Save this, and share it with a trader friend."]}

MIX = series([(0, .3), (.2, .6), (.4, .35), (.6, .7), (.8, .4), (1, .65)], 34, 21, .03)
FALL = series([(0, .85), (1, .38)], 9, 22, .012)
RISE = series([(0, .2), (1, .66)], 9, 23, .012)
FLAT = series([(0, .5), (.5, .55), (1, .5)], 9, 24, .012)
DOWN2 = series([(0, .7), (1, .45)], 8, 25, .012)
UP2 = series([(0, .3), (1, .58)], 8, 26, .012)


def ctx(x, data, k):
    """small context candles on the left 55% of the panel"""
    x0, y0, x1, y1 = x.gold_r
    candles(x.c, (x0 + (x1 - x0) * 0.14, y0, x0 + (x1 - x0) * 0.58, y1), data, clamp(k), 0.6)


def name(x, s, t=0.0):
    pill(x.c, s, 540, 575, x.k(t), GOLD, INK, 40, 20)


def b0(x):
    c = x.c; candles(c, x.gold_r, MIX, clamp(0.4 + x.f * 1.2))
    # five numbered dots popping along the bottom, one every few frames
    for i in range(5):
        k = x.k(0.02 + i * 0.1, .08)
        if k > 0:
            c.save(); c.translate(240 + i * 150, 1190); s = eob(k); c.scale(s, s)
            c.arc(0, 0, 36, 0, 2 * math.pi); c.set_source_rgba(*GOLD, 1); c.fill(); text(c, str(i + 1), 0, 16, 44, INK, 1, "anton"); c.restore()


def b1(x):
    c = x.c; r = x.gold_r; badge(c, 1, 110, 650, x.k(0, .1))
    ctx(x, FALL, x.f / 0.35); name(x, "HAMMER", .02)
    hx = r[0] + (r[2] - r[0]) * 0.75
    k = x.k(x.ws("after") , .25)
    hero(c, r, hx, 0.40, 0.47, 0.10, 0.46, k, 170, glow=x.k(x.ws("buyers"), .1))
    note(c, "LONG WICK BELOW", hx - 250, Y(r, 0.14), hx - 8, Y(r, 0.17), x.k(x.ws("wick"), .1))
    ks = x.k(x.ws("sellers"), .1); kb = x.k(x.ws("buyers"), .1)
    if ks > 0: pill(c, "SELLERS PUSHED DOWN", 540, 660, ks * (1 - kb), DN, WHITE, 28, 14)
    if kb > 0: pill(c, "BUYERS PULLED IT BACK", 540, 660, kb, UP, INK, 28, 14)


def b2(x):
    c = x.c; r = x.gold_r; badge(c, 2, 110, 650, x.k(0, .1))
    ctx(x, RISE, x.f / 0.35); name(x, "SHOOTING STAR", .02)
    hx = r[0] + (r[2] - r[0]) * 0.75
    hero(c, r, hx, 0.62, 0.95, 0.58, 0.56, x.k(x.ws("flipped"), .25), 170, glow=x.k(x.ws("rejected"), .1))
    note(c, "LONG WICK ABOVE", hx - 260, Y(r, 0.80), hx - 8, Y(r, 0.84), x.k(x.ws("wick"), .1))
    pill(c, "BUYERS REJECTED", 540, 660, x.k(x.ws("rejected"), .1), DN, WHITE, 28, 14)


def b3(x):
    c = x.c; r = x.gold_r; badge(c, 3, 110, 650, x.k(0, .1))
    ctx(x, FLAT, x.f / 0.35); name(x, "DOJI", .02)
    hx = r[0] + (r[2] - r[0]) * 0.75; kk = x.k(x.ws("open"), .2)
    hero(c, r, hx, 0.505, 0.75, 0.25, 0.495, kk, 130)
    ko = x.k(x.ws("open"), .1)
    note(c, "OPEN = CLOSE", hx - 250, Y(r, 0.60), hx - 70, Y(r, 0.50), ko)
    # tug of war: a balance needle wobbling around the middle
    kn = x.k(x.ws("nobody"), .1)
    if kn > 0:
        ang = 0.35 * math.sin(x.T * 5)
        c.save(); c.translate(540, 1180); c.rotate(ang)
        c.set_source_rgba(*WHITE, kn); c.rectangle(-170, -4, 340, 8); c.fill()
        c.arc(-170, 0, 22, 0, 2 * math.pi); c.set_source_rgba(*UP, kn); c.fill(); c.arc(170, 0, 22, 0, 2 * math.pi); c.set_source_rgba(*DN, kn); c.fill(); c.restore()
        text(c, "NOBODY IN CONTROL", 540, 1250, 26, WHITE, kn, "bold")


def b4(x):
    c = x.c; r = x.gold_r; badge(c, 4, 110, 650, x.k(0, .1))
    ctx(x, DOWN2, x.f / 0.3); name(x, "BULLISH ENGULFING", .02)
    hx = r[0] + (r[2] - r[0]) * 0.70
    hero(c, r, hx - 80, 0.52, 0.55, 0.40, 0.44, x.k(.12, .15), 90)
    hero(c, r, hx + 70, 0.42, 0.70, 0.38, 0.66, x.k(x.ws("big"), .3), 170, glow=x.k(x.ws("buyers"), .1))
    kc = x.k(x.ws("covers"), .15)
    if kc > 0:
        c.set_dash([10, 8]); c.set_source_rgba(*UP, kc); c.set_line_width(3)
        c.rectangle(hx - 135, Y(r, 0.66), 290, Y(r, 0.42) - Y(r, 0.66)); c.stroke(); c.set_dash([])
    pill(c, "BUYERS TOOK CONTROL", 540, 660, x.k(x.ws("buyers"), .1), UP, INK, 28, 14)


def b5(x):
    c = x.c; r = x.gold_r; badge(c, 5, 110, 650, x.k(0, .1))
    ctx(x, UP2, x.f / 0.3); name(x, "BEARISH ENGULFING", .02)
    hx = r[0] + (r[2] - r[0]) * 0.70
    hero(c, r, hx - 80, 0.48, 0.60, 0.45, 0.56, x.k(.1, .15), 90)
    hero(c, r, hx + 70, 0.58, 0.62, 0.30, 0.34, x.k(x.ws("opposite"), .3), 170, glow=x.k(x.ws("sellers"), .1))
    kc = x.k(x.ws("opposite") + .1, .15)
    if kc > 0:
        c.set_dash([10, 8]); c.set_source_rgba(*DN, kc); c.set_line_width(3)
        c.rectangle(hx - 135, Y(r, 0.58), 290, Y(r, 0.34) - Y(r, 0.58)); c.stroke(); c.set_dash([])
    pill(c, "SELLERS TOOK CONTROL", 540, 660, x.k(x.ws("sellers"), .1), DN, WHITE, 28, 14)


def b6(x):
    c = x.c; r = x.gold_r
    ks = x.k(x.ws("save") - .02)
    a = 1 - 0.65 * ks
    # a hammer printed exactly on a support level
    kl = x.k(x.ws("key"), .15)
    zone(c, r, 0.18, 0.26, UP, kl, "KEY LEVEL" if ks <= 0 else None, 0.0, 1, x.T)
    data = series([(0, .8), (1, .3)], 12, 27, .012)
    x0, y0, x1, y1 = r
    candles(c, (x0, y0, x0 + (x1 - x0) * 0.7, y1), data, clamp(0.5 + x.f / 0.3), a)
    hero(c, r, x0 + (x1 - x0) * 0.80, 0.27, 0.33, 0.12, 0.32, x.k(.2, .2), 100, a, glow=kl * (1 - ks))
    k1 = x.k(.03) if kl <= 0 else 0
    if k1 > 0: pill(c, "ONE CANDLE ALONE = NOTHING", 540, 575, k1, DN, WHITE, 34, 18)
    if kl > 0: pill(c, "ONLY AT A KEY LEVEL", 540, 575, kl, GOLD, INK, 34, 18)
    save_box(c, ks)


EP = {
    "voice": {"en": "candles5_en"},
    "cap": CAP,
    "hook": {"en": ["5 CANDLES YOU MUST READ", "OR YOU'RE JUST SEEING COLOURS"]},
    "foot": {"en": "Example candles, not live data. Education only, not financial advice."},
    "layout": ["gold"] * 7,
    "beats": [b0, b1, b2, b3, b4, b5, b6],
    "music": "m02_lofi_focus.mp3",
    "alive": True,
}

"""Buy or sell? Three candles quiz. Format: @the.rumers Buy or Sell quizzes (50,239 and 48,225 shares; their up or down
quiz 151,365). Topic: the three candles from the most shared candlestick reels of our 22 Dec scan
(priyanshu.trdr DSuXOQfD3BK 1.33M shares: hammer, shooting star; themaskedmarkets 295K). Each pattern ends in a
decision (sell, buy, wait), never just a name. Our own buy_or_sell_01 quiz had the page's longest watch time (22.9 s).
Keyword CANDLE, guide guides/candle.py.
"""
import math
from split import series, candles, text, pill, rr, clamp, eout, eob, GOLD, UP, DN, WHITE, INK
from split_eps.kit import Y, hero

CAP = {"en": [
 "Buy or sell? Gold just ran up and printed this candle.",
 "Sell. That long wick on top means buyers pushed up and got slammed back down. It's called a shooting star.",
 "Now this one. Gold has been falling, then this candle.",
 "Buy. The long wick below means sellers pushed down and buyers took it all back. That's a hammer.",
 "And this one? Tiny body, wicks on both sides.",
 "Neither. That's a doji. Nobody is in control. Wait for the next candle to pick a side.",
 "Comment CANDLE and I'll send you the free cheat sheet. Share this with a friend who trades gold."]}

GREY = (0.2, 0.21, 0.25)
# (path, seed, hero o, h, l, cl)
STAR = ([(0, .28), (.5, .48), (1, .66)], 301, (.68, .93, .665, .665))
HAMMER = ([(0, .74), (.5, .52), (1, .34)], 302, (.33, .345, .08, .34))
DOJI = ([(0, .46), (.3, .56), (.6, .44), (1, .5)], 303, (.5, .66, .34, .505))


def tag(c, k, cx, cy, T):
    if k <= 0: return
    s = eob(k) * (1 + 0.045 * math.sin(T * 7))
    c.save(); c.translate(cx, cy); c.scale(s, s)
    rr(c, -170, -44, 340, 88, 44); c.set_source_rgba(.02, .02, .05, .92); c.fill_preserve(); c.set_source_rgba(*GOLD, 1); c.set_line_width(4); c.stroke()
    text(c, "BUY OR SELL?", 0, 17, 46, GOLD, 1, "anton"); c.restore()


def arrow(c, x0, y0, y1, k, col, w=10):
    if k <= 0: return
    y = y0 + (y1 - y0) * eout(k); c.set_source_rgba(*col, 1); c.set_line_width(w); c.set_line_cap(1); c.move_to(x0, y0); c.line_to(x0, y); c.stroke()
    d = 1 if y1 > y0 else -1; c.move_to(x0 - 30, y - 30 * d); c.line_to(x0, y); c.line_to(x0 + 30, y - 30 * d); c.stroke()


def wick_mark(c, r, cx, v0, v1, k, label):
    """bracket beside the wick from v0 to v1 with a label"""
    if k <= 0: return
    bx = cx + 62; ya, yb = Y(r, v0), Y(r, v1)
    yb2 = ya + (yb - ya) * eout(k)
    c.set_source_rgba(*WHITE, .95); c.set_line_width(4)
    c.move_to(bx - 14, ya); c.line_to(bx, ya); c.line_to(bx, yb2); c.line_to(bx - 14, yb2); c.stroke()
    pill(c, label, bx + 120, (ya + yb) / 2 + 10, k, (0.10, 0.12, 0.18), WHITE, 26, 12, False)


def scene(x, spec, show, ans_k, ans, name_k, name, wick, wick_k=0):
    """the lead in candles, the hero candle, then the answer playing out"""
    c = x.c; r = x.gold_r; x0, _, x1, _ = r
    path, seed, (o, h, l, cl) = spec
    split = x0 + (x1 - x0) * .55
    p = series(path, 16, seed, .012)
    candles(c, (x0, r[1], split, r[3]), p, clamp(show * 1.6))
    hx = split + 70
    hk = clamp(show * 1.6 - .6)
    hero(c, r, hx, o, h, l, cl, hk, 84, glow=hk * (1 - .5 * clamp(ans_k)))
    if hk >= 1 and ans_k <= 0:
        tag(c, clamp(show * 3 - 2.2), 540, 575, x.T)
    if ans_k > 0:
        lab = {"down": ("SELL", DN, WHITE), "up": ("BUY", UP, INK), "flat": ("WAIT", GREY, WHITE)}[ans]
        pill(c, lab[0], 540, 575, ans_k, lab[1], lab[2], 58, 26)
        last = cl
        tgt = {"down": .2, "up": .8, "flat": last}[ans]
        q = series([(0, last), (1, tgt)] if ans != "flat" else [(0, last), (.3, last + .05), (.6, last - .05), (1, last + .02)], 8, seed + 9, .01)
        candles(c, (hx + 60, r[1], x1 - 10, r[3]), q, clamp(ans_k * 1.1))
        if ans == "down": arrow(c, x1 - 50, Y(r, .62), Y(r, .24), ans_k, DN)
        if ans == "up": arrow(c, x1 - 50, Y(r, .38), Y(r, .76), ans_k, UP)
    wick_mark(c, r, hx, *wick, wick_k, "LONG WICK" if ans != "flat" else "BOTH SIDES")
    if name_k > 0:
        text(c, name, 540, 330, 76, GOLD, name_k, "anton")


def b0(x):
    scene(x, STAR, clamp(.35 + x.f * 1.4), 0, "down", 0, "", (.93, .69))


def b1(x):
    scene(x, STAR, 1, x.k(.0, .12), "down", x.k(x.ws("shooting"), .12), "SHOOTING STAR", (.93, .69), x.k(x.ws("wick"), .12))


def b2(x):
    scene(x, HAMMER, clamp(.2 + x.f * 1.3), 0, "up", 0, "", (.08, .32))


def b3(x):
    scene(x, HAMMER, 1, x.k(.0, .12), "up", x.k(x.ws("hammer"), .12), "HAMMER", (.08, .32), x.k(x.ws("wick"), .12))


def b4(x):
    scene(x, DOJI, clamp(.2 + x.f * 1.3), 0, "flat", 0, "", (.66, .34), x.k(x.ws("wicks"), .12))


def b5(x):
    scene(x, DOJI, 1, x.k(.0, .12), "flat", x.k(x.ws("doji"), .12), "DOJI", (.66, .34), 1)
    kn = x.k(x.ws("next"), .12)
    if kn > 0:
        r = x.gold_r; text(x.c, "WAIT FOR THE NEXT CANDLE", 540, 400, 36, WHITE, kn, "bold")


def b6(x):
    c = x.c; ks = x.k(.04)
    r = x.gold_r; x0, _, x1, _ = r; w = (x1 - x0) / 3
    for i, (spec, col) in enumerate(((STAR, DN), (HAMMER, UP), (DOJI, GREY))):
        _, _, (o, h, l, cl) = spec
        hero(c, r, x0 + w * (i + .5), o, h, l, cl, 1, 70, a=1 - .55 * ks)
    if ks <= 0: return
    s = eob(ks); c.save(); c.translate(540, 900); c.scale(s, s)
    rr(c, -350, -80, 700, 160, 28); c.set_source_rgba(.02, .02, .05, .95); c.fill_preserve(); c.set_source_rgba(*GOLD, .9); c.set_line_width(4); c.stroke()
    text(c, "COMMENT CANDLE + SHARE", 0, 30, 66, GOLD, 1, "anton"); c.restore()


EP = {"voice": {"en": "candlequiz_en"}, "cap": CAP, "hook": {"en": ["BUY OR SELL?", "MOST TRADERS GET THIS WRONG"]},
      "foot": {"en": "Example chart, not live data. Education only, not financial advice."},
      "layout": ["gold"] * 7, "beats": [b0, b1, b2, b3, b4, b5, b6], "music": "m02_lofi_focus.mp3", "alive": True}

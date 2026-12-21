"""Up or down? The box answers it. Remake of @the.rumers DWDUW26DYbZ "Is this trade going up or down?"
(151,365 shares / 603,323 likes, 10.9M views, the most shared trading quiz reel in our 21 Dec search of 726 reels;
the.rumers' other two Buy or Sell quizzes 50,239 and 48,225 shares). Same structure as the original: three charts as a
quiz (down, up, neither), then the box (previous day high, low, middle line), the three zones, and the long wick entry.
Our own buy_or_sell_01 quiz had the longest watch time on the page (22.9 s). Keyword BOX, guide guides/box.py.
"""
from split import series, candles, text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import Y, hero

CAP = {"en": [
 "Is gold going up or down from here?",
 "If you said down, good. What about this one?",
 "If you said up, nice. And this one? Neither. You wait.",
 "Every day, draw a box from yesterday's high to yesterday's low, with a line through the middle.",
 "Price at the top? Only sells. At the bottom? Only buys. In the middle, do nothing. That's where the fake signals are.",
 "At the edge, wait for a candle with a long wick. Price poked out and got pushed back. Enter after it, stop past the wick.",
 "Comment BOX and I'll send you the free cheat sheet. Share this with a friend who trades gold."]}

TOP, BOT = 0.80, 0.24; MID = (TOP + BOT) / 2
GREY = (0.55, 0.57, 0.62)


def box(x, k, a=1.0, mid=True, labels=True):
    c = x.c; r = x.gold_r
    if k <= 0: return
    w = (r[2] - r[0]) * eout(k)
    c.rectangle(r[0], Y(r, TOP), w, Y(r, BOT) - Y(r, TOP)); c.set_source_rgba(*GOLD, .07 * a); c.fill()
    c.set_source_rgba(*GOLD, .9 * a); c.set_line_width(4)
    for v in (TOP, BOT): c.move_to(r[0], Y(r, v)); c.line_to(r[0] + w, Y(r, v)); c.stroke()
    if mid:
        c.set_dash([10, 8]); c.move_to(r[0], Y(r, MID)); c.line_to(r[0] + w, Y(r, MID)); c.stroke(); c.set_dash([])
    if labels:
        text(c, "YESTERDAY HIGH", r[0] + 130, Y(r, TOP) - 14, 24, GOLD, k * a, "bold"); text(c, "YESTERDAY LOW", r[0] + 125, Y(r, BOT) + 36, 24, GOLD, k * a, "bold")


def arrow(c, x0, y0, y1, k, col, w=10):
    if k <= 0: return
    y = y0 + (y1 - y0) * eout(k); c.set_source_rgba(*col, 1); c.set_line_width(w); c.set_line_cap(1); c.move_to(x0, y0); c.line_to(x0, y); c.stroke()
    d = 1 if y1 > y0 else -1; c.move_to(x0 - 30, y - 30 * d); c.line_to(x0, y); c.line_to(x0 + 30, y - 30 * d); c.stroke()


def qmark(c, k, cx, cy, T):
    """pulsing UP OR DOWN? tag beside the last candle"""
    if k <= 0: return
    s = eob(k) * (1 + 0.04 * __import__("math").sin(T * 7))
    c.save(); c.translate(cx, cy); c.scale(s, s)
    rr(c, -150, -42, 300, 84, 42); c.set_source_rgba(.02, .02, .05, .92); c.fill_preserve(); c.set_source_rgba(*GOLD, 1); c.set_line_width(4); c.stroke()
    text(c, "UP OR DOWN?", 0, 16, 44, GOLD, 1, "anton"); c.restore()


def quiz(x, path, seed, reveal, after, ans_k, ans):
    """one quiz chart: candles walk to an edge of the box, then the answer plays out"""
    c = x.c; r = x.gold_r; x0, _, x1, _ = r
    box(x, 1, labels=False)
    p = series(path, 22, seed, .012)
    pts = candles(c, (x0, r[1], x0 + (x1 - x0) * .66, r[3]), p, reveal)
    if pts and ans_k <= 0:
        qmark(c, clamp(reveal * 2 - 1), x0 + (x1 - x0) * .66 + 20, pts[-1][1] + (-90 if path[-1][1] < .5 else 90), x.T)
    if ans_k > 0:
        last = p[-1][3]
        tgt = {"down": BOT + .02, "up": TOP - .02, "flat": last}[ans]
        q = series([(0, last), (1, tgt)] if ans != "flat" else [(0, last), (.5, last + .05), (1, last - .03)], 9, seed + 7, .01)
        candles(c, (x0 + (x1 - x0) * .66, r[1], x1 - 20, r[3]), q, clamp(ans_k * 1.2))
        if ans == "down": arrow(c, x1 - 70, Y(r, last) - 10, Y(r, BOT) - 30, ans_k, DN)
        if ans == "up": arrow(c, x1 - 70, Y(r, last) + 10, Y(r, TOP) + 30, ans_k, UP)
        lab = {"down": ("DOWN", DN, WHITE), "up": ("UP", UP, INK), "flat": ("NEITHER", (0.2, 0.21, 0.25), WHITE)}[ans]
        pill(c, lab[0], 540, 575, ans_k, lab[1], lab[2], 46, 22)


def b0(x):
    # chart 1: a rally straight into the top of the box
    quiz(x, [(0, .36), (.4, .55), (.7, .5), (1, .79)], 201, clamp(0.45 + x.f * 1.2), 0, 0, "down")


def b1(x):
    split = x.ws("What")
    if x.f < split:
        quiz(x, [(0, .36), (.4, .55), (.7, .5), (1, .79)], 201, 1, 0, clamp(x.f / max(.05, split - .03)), "down")
    else:
        quiz(x, [(0, .66), (.4, .45), (.7, .5), (1, .25)], 202, clamp((x.f - split) / (1 - split) * 1.3), 0, 0, "up")


def b2(x):
    split = x.ws("And")
    if x.f < split:
        quiz(x, [(0, .66), (.4, .45), (.7, .5), (1, .25)], 202, 1, 0, clamp(x.f / max(.05, split - .03)), "up")
    else:
        kn = x.k(x.ws("Neither"), .15)
        quiz(x, [(0, .3), (.35, .7), (.7, .45), (1, .52)], 203, clamp((x.f - split) / max(.01, x.ws("Neither") - split)), 0, kn, "flat")
        if kn > 0:
            c = x.c; r = x.gold_r
            c.rectangle(r[0], Y(r, MID + .07), r[2] - r[0], Y(r, MID - .07) - Y(r, MID + .07)); c.set_source_rgba(*GREY, .22 * kn); c.fill()
            pill(c, "YOU WAIT", 540, Y(r, BOT) + 110, x.k(x.ws("wait"), .1), GOLD, INK, 40, 20)


def b3(x):
    c = x.c; r = x.gold_r; x0, _, x1, _ = r
    pill(c, "DAILY CHART", 540, 575, x.k(.02), GOLD, INK, 40, 20)
    for i, (o, h, l, cl) in enumerate(((.4, .5, .32, .46), (.46, .6, .42, .55), (.55, TOP, BOT, .7))):
        hero(c, r, x0 + 90 + i * 120, o, h, l, cl, clamp(0.4 + x.k(i * .06, .1)), 72, glow=1.0 if i == 2 else 0)
    box(x, x.k(x.ws("box"), .3), mid=x.k(x.ws("middle"), .1) > 0)


def b4(x):
    c = x.c; r = x.gold_r; x0, _, x1, _ = r
    box(x, 1)
    ks, kb, km = x.k(x.ws("sells"), .1), x.k(x.ws("buys"), .1), x.k(x.ws("middle"), .1)
    zone_h = .09
    for v0, v1, col, k in ((TOP - zone_h, TOP, DN, ks), (BOT, BOT + zone_h, UP, kb)):
        if k > 0:
            c.rectangle(x0, Y(r, v1), (x1 - x0) * eout(k), Y(r, v0) - Y(r, v1)); c.set_source_rgba(*col, .28); c.fill()
    pill(c, "TOP = ONLY SELLS", 540, Y(r, TOP) + 60, ks, DN, WHITE, 32, 16)
    pill(c, "BOTTOM = ONLY BUYS", 540, Y(r, BOT) - 60, kb, UP, INK, 32, 16)
    if km > 0:
        c.rectangle(x0, Y(r, MID + .07), x1 - x0, Y(r, MID - .07) - Y(r, MID + .07)); c.set_source_rgba(*GREY, .30 * km); c.fill()
        pill(c, "MIDDLE = DO NOTHING", 540, Y(r, MID) + 14, km, (0.2, 0.21, 0.25), WHITE, 32, 16)
    kf = x.k(x.ws("fake"), .15)
    if kf > 0:
        p = series([(0, MID), (.25, MID + .06), (.5, MID - .05), (.75, MID + .05), (1, MID - .04)], 14, 210, .008)
        candles(c, (x0 + 60, r[1], x1 - 60, r[3]), p, kf, a=.85)
        pill(c, "FAKE SIGNALS LIVE HERE", 540, 575, kf, (0.2, 0.21, 0.25), WHITE, 34, 16)


def b5(x):
    c = x.c; r = x.gold_r; x0, _, x1, _ = r
    box(x, 1)
    p = series([(0, .52), (.6, .36), (1, .3)], 10, 124, .01)
    candles(c, (x0, r[1], x0 + (x1 - x0) * .55, r[3]), p, clamp(0.4 + x.f * 2))
    kw = x.k(x.ws("wick"), .2); cx = x0 + (x1 - x0) * .66
    hero(c, r, cx, .25, .32, .07, .31, kw, 80, glow=kw)
    if kw > 0:
        c.set_source_rgba(*WHITE, .9 * kw); c.set_line_width(3)
        c.move_to(cx + 20, Y(r, .14)); c.line_to(cx + 130, Y(r, .14)); c.stroke()
        pill(c, "LONG WICK", cx + 220, Y(r, .14) + 10, kw, (0.10, 0.12, 0.18), WHITE, 26, 12, False)
    kp = x.k(x.ws("pushed"), .15)
    arrow(c, cx - 110, Y(r, .12) + 10, Y(r, BOT) - 40, kp, UP, 8)
    ke = x.k(x.ws("Enter"), .1); kst = x.k(x.ws("stop"), .1)
    if ke > 0:
        y = Y(r, .31); c.set_source_rgba(*GOLD, ke); c.set_line_width(4); c.move_to(cx + 40, y); c.line_to(x1, y); c.stroke(); text(c, "ENTRY", x1 - 70, y - 12, 26, GOLD, ke, "anton")
        candles(c, (cx + 50, r[1], x1, r[3]), series([(0, .3), (1, TOP - .02)], 7, 125, .01), clamp(ke * 1.4))
    if kst > 0:
        y = Y(r, .09); c.set_source_rgba(*DN, kst); c.set_line_width(4); c.move_to(cx - 40, y); c.line_to(x1, y); c.stroke(); text(c, "STOP", x1 - 60, y + 32, 26, DN, kst, "anton")


def b6(x):
    c = x.c; ks = x.k(.04); box(x, 1, 1 - .6 * ks)
    if ks <= 0: return
    s = eob(ks); c.save(); c.translate(540, 900); c.scale(s, s)
    rr(c, -330, -80, 660, 160, 28); c.set_source_rgba(.02, .02, .05, .95); c.fill_preserve(); c.set_source_rgba(*GOLD, .9); c.set_line_width(4); c.stroke()
    text(c, "COMMENT BOX + SHARE", 0, 30, 72, GOLD, 1, "anton"); c.restore()


EP = {"voice": {"en": "boxquiz_en"}, "cap": CAP, "hook": {"en": ["UP OR DOWN?", "ONE BOX ANSWERS IT"]},
      "foot": {"en": "Example chart, not live data. Education only, not financial advice."},
      "layout": ["gold"] * 7, "beats": [b0, b1, b2, b3, b4, b5, b6], "music": "m02_lofi_focus.mp3", "alive": True}

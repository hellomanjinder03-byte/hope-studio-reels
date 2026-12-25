"""Buy or sell? 4 rounds with a countdown (remake of @forextradingclub.en DK_n4bAC1Ph, 27,605 shares / 215,315 likes,
3.15M views). Same structure as the original: TRADING QUIZ header, each round a chart with BUY / SELL tags and a
countdown, then the reveal with the one reason: 1 support zone bounce, 2 lower high, 3 falling resistance line,
4 deep pullback into the Fibonacci zone. Ours: gold candles, a live score strip so people comment their score, every
reason said in plain words, plus a where it fails beat. English, Brian calm. Patterns explained, never a market call."""
import math
from split import series, candles, text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import Y, save_box

CAP = {"en": [
 "Four gold charts. Buy or sell? Keep your score.",
 "Round one. Price falls into a support zone, a floor where buyers stepped in before. Buy.",
 "Round two. A lower high: price failed to beat its last peak. Sellers are winning. Sell.",
 "Round three. Price rallies into a falling resistance line, a ceiling, and gets rejected. Sell.",
 "Round four. An uptrend pulls back sixty two to seventy percent, the Fibonacci zone. Buy.",
 "Where it fails: no pattern is magic. Wait for a candle to confirm, and always use a stop loss.",
 "Comment your score out of four, and send this to a friend to compare."]}

R = (70, 680, 690, 1220)     # question chart on the left two thirds, the answer plays out to the right
RX = (690, 680, 930, 1220)
SC = (0.0, 1.0)

ROUNDS = [
    # path, seed, answer, continuation target
    ([(0, .18), (.2, .7), (.35, .41), (.55, .8), (.75, .62), (1, .41)], 401, "BUY", .72),
    ([(0, .3), (.3, .8), (.55, .45), (.8, .68), (1, .5)], 402, "SELL", .2),
    ([(0, .85), (.2, .45), (.38, .7), (.58, .35), (.75, .55), (.85, .4), (1, .52)], 403, "SELL", .2),
    ([(0, .2), (.15, .28), (.5, .86), (.7, .6), (1, .43)], 404, "BUY", .9),
]
DATA = [series(p, 20, s, .014) for p, s, _, _ in ROUNDS]


def header(c, T, score_n, k=1.0):
    text(c, "TRADING", 452, 470, 46, WHITE, k, "anton"); text(c, "QUIZ", 618, 470, 46, GOLD, k, "anton")
    for i in range(4):   # the 4 round dots: filled once revealed
        on = i < score_n; x = 420 + i * 80
        c.arc(x, 530, 20, 0, 2 * math.pi); c.set_source_rgba(*(GOLD if on else (0.25, 0.26, 0.3)), k); c.fill()
        text(c, str(i + 1), x, 541, 26, INK if on else WHITE, k, "anton")


def timer(c, n, k, T):
    if k <= 0: return
    s = eob(k) * (1 + .05 * math.sin(T * 12)); c.save(); c.translate(870, 620); c.scale(s, s)
    rr(c, -110, -40, 220, 80, 14); c.set_source_rgba(.02, .02, .05, .95); c.fill_preserve(); c.set_source_rgba(*WHITE, .9); c.set_line_width(3); c.stroke()
    text(c, f"00:0{n}", 0, 18, 52, GOLD if n > 1 else DN, 1, "anton"); c.restore()


def tags(c, y, k, ans=None, ka=0):
    """BUY and SELL tags beside the last candle; the right one lights up on the answer"""
    if k <= 0: return
    for i, (s, col) in enumerate((("BUY", UP), ("SELL", DN))):
        on = ans == s and ka > 0; off = ans is not None and ans != s and ka > 0
        if ans is not None and ka > 0:
            xx, yy = 720 + i * 170, 620
        else:
            xx, yy = 820, y - 50 + i * 100
        sc = eob(k) * (1.15 if on else 1)
        c.save(); c.translate(xx, yy); c.scale(sc, sc)
        rr(c, -80, -36, 160, 72, 16); c.set_source_rgba(*(col if on else (0.1, 0.11, 0.15)), (0.35 if off else 0.95)); c.fill_preserve()
        c.set_source_rgba(*col, 0.35 if off else 1); c.set_line_width(4); c.stroke()
        text(c, s, 0, 16, 44, INK if on else col, 0.35 if off else 1, "anton"); c.restore()


def round_(x, i, rev, kq, ka, kz):
    c = x.c; d = DATA[i]; path, seed, ans, tgt = ROUNDS[i]
    pts = candles(c, R, d, rev, 1, SC)
    last = d[-1][3]
    if kz > 0: zone_draw(x, i, kz)
    if ka > 0:   # the answer plays out on the right
        q = series([(0, last), (1, tgt)], 7, seed + 9, .012)
        candles(c, RX, q, clamp(ka * 1.3), 1, SC)
    tags(c, Y(R, last) if ka <= 0 else 820, kq if ka <= 0 else 1, ans, ka)
    if ka > 0:
        sc = 1 + .8 * (1 - eout(clamp(ka * 2)))
        c.save(); c.translate(540, 1180); c.scale(sc, sc)
        pill(c, f"ROUND {i + 1}: {ans}", 0, 0, clamp(ka * 2), UP if ans == "BUY" else DN, INK if ans == "BUY" else WHITE, 40, 20)
        c.restore()


def zone_draw(x, i, k):
    c = x.c; n = 20; cw = (R[2] - R[0]) / n
    if i == 0:   # support zone: a floor from the early chop
        ya, yb = Y(R, .45), Y(R, .36); w = (R[2] - R[0] + 230) * eout(k)
        c.rectangle(R[0], ya, w, yb - ya); c.set_source_rgba(1, 1, 1, .16 * k); c.fill()
        c.set_source_rgba(1, 1, 1, .8 * k); c.set_line_width(3); c.rectangle(R[0], ya, w, yb - ya); c.stroke()
        text(c, "SUPPORT ZONE = FLOOR", R[0] + 20, yb + 40, 28, WHITE, k, "bold", "l")
    elif i == 1:   # circle the lower high
        cx = R[0] + 16.5 * cw; cy = Y(R, .71)
        c.set_source_rgba(*GOLD, 1); c.set_line_width(6); c.set_dash([10, 8])
        c.arc(cx, cy, 52, -math.pi / 2, -math.pi / 2 + 2 * math.pi * eout(k)); c.stroke(); c.set_dash([])
        c.set_source_rgba(*MUTED, .8 * k); c.set_line_width(3); c.move_to(R[0] + 6 * cw, Y(R, .82)); c.line_to(cx + 60, Y(R, .82)); c.stroke()
        text(c, "LAST PEAK", R[0] + 6 * cw, Y(R, .82) - 14, 24, MUTED, k, "bold", "l")
        text(c, "LOWER HIGH", cx, cy - 74, 30, GOLD, k, "anton")
    elif i == 2:   # falling resistance line over the highs
        x0, y0, x1, y1 = R[0], Y(R, .9), R[2] + 40, Y(R, .52)
        c.set_source_rgba(*WHITE, .9); c.set_line_width(4); c.set_dash([12, 10])
        c.move_to(x0, y0); c.line_to(x0 + (x1 - x0) * eout(k), y0 + (y1 - y0) * eout(k)); c.stroke(); c.set_dash([])
        c.save(); c.translate(R[0] + 300, Y(R, .82) - 26); c.rotate(math.atan2(y1 - y0, x1 - x0))
        text(c, "RESISTANCE = CEILING", 0, 0, 28, WHITE, k, "bold"); c.restore()
    else:   # the Fibonacci zone between 62 and 70 percent of the up move
        lo, hi = .22, .88; za, zb = hi - .70 * (hi - lo), hi - .62 * (hi - lo)
        for v, s in ((hi, "0%"), (lo, "100%")):
            c.set_source_rgba(1, 1, 1, .5 * k); c.set_line_width(2); c.move_to(R[0], Y(R, v)); c.line_to(R[0] + (RX[2] - R[0]) * eout(k), Y(R, v)); c.stroke()
            text(c, s, RX[2] - 40, Y(R, v) - 10, 22, MUTED, k, "bold")
        ya, yb = Y(R, zb), Y(R, za); w = (RX[2] - R[0]) * eout(k)
        c.rectangle(R[0], ya, w, yb - ya); c.set_source_rgba(*UP, .18 * k); c.fill()
        c.set_source_rgba(*UP, .9 * k); c.set_line_width(3); c.rectangle(R[0], ya, w, yb - ya); c.stroke()
        text(c, "FIB ZONE 62 to 70%", R[0] + 20, yb + 36, 28, UP, k, "bold", "l")


def ask(x, i, qend):
    """question phase: candles walk in, BUY / SELL tags, a 3 second style countdown"""
    rev = clamp(.3 + x.f / qend * .9)
    t = clamp(x.f / qend); n = max(1, 3 - int(t * 3))
    timer(x.c, n, clamp(x.f * 8) * (1 if x.f < qend else 0), x.T)
    return rev


def b0(x):
    c = x.c; header(c, x.T, 0)
    rev = clamp(.35 + x.f * 1.1)
    round_(x, 0, rev, clamp(x.f * 3 - .5), 0, 0)
    n = max(1, 3 - int(clamp(x.f * 1.2) * 3)); timer(c, n, clamp(.5 + x.f * 4), x.T)
    pill(c, "SCORE ? / 4", 540, 1180, x.k(x.ws("score"), .1), GOLD, INK, 36, 18)


def b1(x):
    c = x.c; kz = x.k(x.ws("support"), .25); ka = x.k(x.ws("support") + .15, .15)
    header(c, x.T, 1 if ka > 0 else 0)
    round_(x, 0, 1, 1, ka, kz)


def rnd(x, i, zword, aword, nth=0):
    c = x.c; qend = max(.2, x.ws(zword) - .02)
    kz = x.k(x.ws(zword), .25); ka = x.k(x.ws(zword) + .15, .15)
    header(c, x.T, i + (1 if ka > 0 else 0))
    if x.f < qend:
        rev = ask(x, i, qend); round_(x, i, rev, clamp(x.f / qend * 3 - .3), 0, 0)
    else:
        round_(x, i, 1, 1, ka, kz)


def b2(x): rnd(x, 1, "lower", "sell", 1)
def b3(x): rnd(x, 2, "falling", "sell")
def b4(x): rnd(x, 3, "sixty", "buy")


def b5(x):
    c = x.c; header(c, x.T, 4)
    text(c, "WHERE IT FAILS", 540, 700, 90, DN, clamp(.5 + x.k(0, .1)), "anton")
    d = series([(0, .3), (.5, .55), (.7, .4), (1, .62)], 14, 409, .016)
    rr2 = (140, 760, 940, 1140)
    candles(c, rr2, d, clamp(.3 + x.f * 1.6), 1, SC)
    ka = x.k(x.ws("confirm"), .15)
    if ka > 0:
        pill(c, "WAIT FOR A CONFIRM CANDLE", 540, 830, ka, GOLD, INK, 30, 14)
    ks = x.k(x.ws("stop"), .15)
    if ks > 0:
        ys = 1100; c.set_source_rgba(*DN, 1); c.set_line_width(6); c.move_to(140, ys); c.line_to(140 + 800 * eout(ks), ys); c.stroke()
        pill(c, "STOP LOSS = AUTOMATIC EXIT", 540, ys + 60, ks, DN, WHITE, 28, 14)


def b6(x):
    c = x.c; header(c, x.T, 4); ka = clamp(.4 + x.k(0, .15))
    for i, (s, why) in enumerate((("BUY", "SUPPORT ZONE"), ("SELL", "LOWER HIGH"), ("SELL", "RESISTANCE LINE"), ("BUY", "FIB ZONE"))):
        k = clamp(ka * 1.6 - i * .15); y = 640 + i * 92
        if k <= 0: continue
        dx = 80 * (1 - eout(k)); col = UP if s == "BUY" else DN
        rr(c, 150 + dx, y - 38, 780, 76, 18); c.set_source_rgba(.08, .09, .13, .96 * k); c.fill()
        text(c, str(i + 1), 205 + dx, y + 16, 44, GOLD, k, "anton")
        text(c, s, 330 + dx, y + 16, 44, col, k, "anton")
        text(c, why, 640 + dx, y + 16, 36, WHITE, k, "anton", maxw=440)
    pill(c, "COMMENT YOUR SCORE", 540, 1030, x.k(x.ws("Comment"), .1), GOLD, INK, 36, 16)
    save_box(c, x.k(x.ws("send"), .1), 1170, "SAVE + SHARE")


EP = {"voice": {"en": "quiz4_en"}, "cap": CAP, "hook": {"en": ["BUY OR SELL?", "4 ROUNDS, KEEP SCORE"]},
      "foot": {"en": "Example charts, not live data. Education only, not financial advice."},
      "layout": ["gold"] * 7, "beats": [b0, b1, b2, b3, b4, b5, b6], "music": "m03_upbeat_tech.mp3", "alive": True,
      "icons": False}

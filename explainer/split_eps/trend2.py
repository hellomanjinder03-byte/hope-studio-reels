"""Trendline, 2 ways to trade it (remake of @thetraderkaushik DO3c9gxEQnQ, 34,838 shares / 105,434 likes, 1.39M views).
Same structure: hook (master the trendline), the 2 kinds (falling market joins the highs, rising market joins the
lows), 2 touches to draw and the 3rd to trust, way 1 the bounce (reversal at the 3rd touch, stop past the line),
way 2 the break (close through, retest from the other side), then our honest where it fails beat (fake poke, wait
for the close), save + share. Stands alone (no part 2)."""
import math
from split import series, candles, text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import hero, badge, zone, note, save_box, Y

CAP = {"en": [
 "One line on a gold chart, and two ways to trade it.",
 "A trendline joins the swing points. In a falling market, join the highs. In a rising market, join the lows.",
 "Two touches let you draw it. A third touch is when you can trust it.",
 "Way one, the bounce. A third touch, then a strong candle away from the line. Your stop loss, the automatic exit, goes just past the line.",
 "Way two, the break. A candle closes through the line, then price comes back to it from the other side, and holds.",
 "Where it fails: obvious lines attract stop losses, so expect a fake poke first. Wait for the close.",
 "Save this, and send it to the friend who draws lines everywhere."]}

R = (80, 660, 940, 1250)
NB = 30
BEAR = series([(0, .80), (.05, .84), (.2, .56), (.38, .67), (.55, .42), (.71, .50), (.86, .26), (1, .18)], NB, 71, .014)
BULL = series([(0, .22), (.05, .19), (.2, .45), (.35, .37), (.5, .63), (.62, .55), (.72, .74), (.8, .48), (.88, .64), (1, .3)], NB, 72, .014)
L_BEAR = ((0.05, .87), (0.71, .53))
L_BULL = ((0.05, .17), (0.62, .53))
BLUE = (0.35, 0.6, 1.0)


def ux(rect, u, n=NB):
    x0, y0, x1, y1 = rect; cw = (x1 - x0) / n
    return x0 + (u * (n - 1) + 0.5) * cw


def lv(line, u):
    (u0, v0), (u1, v1) = line
    return v0 + (v1 - v0) * (u - u0) / (u1 - u0)


def tline(c, rect, line, k, col, u_end=1.0, w=6):
    if k <= 0: return
    u0 = line[0][0] - 0.03; u1 = u0 + (u_end - u0) * eout(k)
    c.set_source_rgba(*col, 0.95); c.set_line_width(w); c.set_line_cap(1)
    c.move_to(ux(rect, u0), Y(rect, lv(line, u0))); c.line_to(ux(rect, u1), Y(rect, lv(line, u1))); c.stroke()


def touch(c, rect, line, u, k, col, lab=None):
    if k <= 0: return
    x, y = ux(rect, u), Y(rect, lv(line, u)); s = eob(k)
    c.set_source_rgba(*col, 1); c.set_line_width(5); c.arc(x, y, 30 * s, 0, 2 * math.pi); c.stroke()
    if lab: pill(c, lab, x, y - 62 if lv(line, u) > 0.3 else y + 62, k, col, INK, 26, 12)


def b0(x):
    c = x.c
    candles(c, R, BEAR, clamp(0.5 + x.f * 1.2))
    tline(c, R, L_BEAR, x.k(x.ws("line"), .25), GOLD, 0.95)
    pill(c, "WAY 1: BOUNCE", 320, 590, x.k(x.ws("two"), .1), UP, INK, 30, 14)
    pill(c, "WAY 2: BREAK", 760, 590, x.k(x.ws("trade"), .1), DN, WHITE, 30, 14)


def b1(x):
    c = x.c
    ra = (80, 700, 520, 1220); rb = (540, 700, 940, 1220); n = 16
    pill(c, "WHAT IS A TRENDLINE?", 540, 590, clamp(.5 + x.k(0, .1)), GOLD, INK, 34, 18)
    da = series([(0, .82), (.15, .86), (.35, .55), (.55, .68), (.75, .4), (.88, .5), (1, .3)], n, 73, .012)
    db = series([(0, .2), (.15, .16), (.35, .48), (.55, .36), (.75, .62), (.88, .52), (1, .72)], n, 74, .012)
    kb = x.k(x.ws("rising") - .08, .15)
    candles(c, ra, da, clamp(.6 + x.f * 2)); candles(c, rb, db, clamp(.6 + x.f * 2), 1 if kb > 0 else 0.4)
    la = ((0.15, .89), (0.88, .53)); lb = ((0.15, .13), (0.88, .49))
    kh = x.k(x.ws("highs") - .04, .15); kl = x.k(x.ws("lows") - .04, .12)
    for rect, line, k, col, lab, ylab in ((ra, la, kh, DN, "JOIN THE HIGHS", 1190), (rb, lb, kl, UP, "JOIN THE LOWS", 1190)):
        if k <= 0: continue
        u0 = 0.08; u1 = u0 + (0.98 - u0) * eout(k)
        c.set_source_rgba(*col, 1); c.set_line_width(7)
        c.move_to(ux(rect, u0, n), Y(rect, lv(line, u0))); c.line_to(ux(rect, u1, n), Y(rect, lv(line, u1))); c.stroke()
        for u in (0.15, 0.55, 0.88):
            if lv(line, u) and k > 0.5:
                c.arc(ux(rect, u, n), Y(rect, lv(line, u)), 12, 0, 2 * math.pi); c.fill()
        pill(c, lab, (rect[0] + rect[2]) / 2, ylab, k, col, INK if col == UP else WHITE, 26, 12)
    text(c, "FALLING", 300, 680, 32, DN, 1, "anton"); text(c, "RISING", 740, 680, 32, UP, max(.4, kb), "anton")
    k1 = x.k(x.ws("swing"), .1)
    if k1 > 0 and kh <= 0:
        pill(c, "SWING POINT = WHERE PRICE TURNS", 540, 1190, k1, GOLD, INK, 28, 14)


def b2(x):
    c = x.c
    candles(c, R, BEAR, clamp(0.25 + x.f * 1.3))
    tline(c, R, L_BEAR, x.k(x.ws("draw"), .2), GOLD, 0.8)
    touch(c, R, L_BEAR, 0.05, x.k(x.ws("Two") - .02, .1), WHITE, "1")
    touch(c, R, L_BEAR, 0.38, x.k(x.ws("touches"), .1), WHITE, "2")
    touch(c, R, L_BEAR, 0.71, x.k(x.ws("third"), .1), UP, "3")
    pill(c, "2 TOUCHES = DRAW IT", 540, 590, x.k(x.ws("draw"), .1) * (1 - x.k(x.ws("third"), .08)), WHITE, INK, 32, 16)
    pill(c, "3RD TOUCH = TRUST IT", 540, 590, x.k(x.ws("third"), .1), UP, INK, 32, 16)


def b3(x):
    c = x.c
    badge(c, 1, 140, 590, x.k(0, .1)); pill(c, "THE BOUNCE", 560, 590, x.k(0.02, .1), UP, INK, 34, 16)
    kc = x.k(x.ws("strong"), .3)
    rev = 0.76 + 0.24 * kc if x.f > 0.05 else 0.6
    candles(c, R, BEAR, clamp(max(0.55, rev if kc > 0 else 0.55 + x.f * 1.2)))
    tline(c, R, L_BEAR, 1, GOLD, 0.98)
    touch(c, R, L_BEAR, 0.71, x.k(x.ws("third") - .02, .1), UP)
    pill(c, "3RD TOUCH", 540, 1205, x.k(x.ws("third") - .02, .1) * (1 - x.k(x.ws("stop"), .08)), UP, INK, 28, 14)
    if kc > 0:
        note(c, "STRONG CANDLE AWAY", 760, Y(R, 0.66), ux(R, 0.8), Y(R, 0.38), x.k(x.ws("strong") + .05, .1), DN)
    ks = x.k(x.ws("stop"), .12)
    if ks > 0:
        y = Y(R, lv(L_BEAR, 0.76) + 0.05)
        c.set_source_rgba(*DN, ks); c.set_line_width(4); c.set_dash([12, 8])
        c.move_to(ux(R, 0.62), y); c.line_to(ux(R, 0.62) + 280 * eout(ks), y); c.stroke(); c.set_dash([])
        pill(c, "STOP LOSS", ux(R, 0.62) - 90, y, ks, DN, WHITE, 24, 10)
        pill(c, "STOP LOSS = AUTOMATIC EXIT", 540, 1205, x.k(x.ws("automatic"), .1), DN, WHITE, 28, 14)


def b4(x):
    c = x.c; r = R
    badge(c, 2, 140, 590, x.k(0, .1)); pill(c, "THE BREAK", 560, 590, x.k(0.02, .1), DN, WHITE, 34, 16)
    kcl = x.k(x.ws("closes") - .03, .25); kb = x.k(x.ws("back"), .25); kh = x.k(x.ws("holds"), .2)
    rev = 0.72 + 0.1 * kcl + 0.07 * kb + 0.11 * kh
    candles(c, r, BULL, clamp(max(rev, 0.55 + x.f)) if kcl > 0 else clamp(0.55 + x.f * 1.0))
    tline(c, r, L_BULL, 1, GOLD, 0.98)
    if kcl > 0: note(c, "CLOSE THROUGH THE LINE", 350, Y(r, 0.30), ux(r, 0.8), Y(r, 0.5), x.k(x.ws("closes"), .1), DN)
    touch(c, r, L_BULL, 0.88, x.k(x.ws("other"), .1), GOLD)
    pill(c, "RETEST FROM BELOW", 600, 680, x.k(x.ws("other"), .1), GOLD, INK, 28, 14)
    pill(c, "HOLDS = THE LINE FLIPPED", 540, 1205, x.k(x.ws("holds"), .1), GOLD, INK, 28, 14)


def b5(x):
    c = x.c; r = R
    pill(c, "WHERE IT FAILS", 540, 590, x.k(0, .1), DN, WHITE, 34, 16)
    data = BEAR[:21]
    x0, y0, x1, y1 = r; rr_ = (x0, y0, x0 + (x1 - x0) * 21 / NB, y1)
    candles(c, rr_, data, clamp(0.6 + x.f * 1.0))
    tline(c, r, L_BEAR, 1, GOLD, 0.95)
    # stop losses pooled just above the line, popping on the poke
    kp = x.k(x.ws("fake"), .25); px = ux(r, 0.76)
    for i in range(7):
        sx = ux(r, 0.62) + i * 36; sy = Y(r, lv(L_BEAR, 0.7) + 0.08) - (i % 2) * 22
        pop = clamp(kp * 3 - i * .25)
        if pop < 1:
            c.arc(sx, sy, 13 * (1 + pop), 0, 2 * math.pi); c.set_source_rgba(*DN, 0.85 * (1 - pop)); c.fill()
    text(c, "STOP LOSSES", ux(r, 0.62) + 100, Y(r, lv(L_BEAR, 0.7) + 0.16), 24, DN, x.k(x.ws("attract"), .1) * (1 - kp), "bold")
    hero(c, r, px, 0.47, 0.64, 0.42, 0.44, kp, 70, glow=kp)
    if kp > 0: note(c, "FAKE POKE, CLOSED BACK BELOW", 560, Y(r, 0.86), px, Y(r, 0.63), x.k(x.ws("fake") + .08, .1), WHITE)
    pill(c, "WAIT FOR THE CLOSE", 540, 1205, x.k(x.ws("Wait"), .1), GOLD, INK, 34, 16)


def b6(x):
    c = x.c
    rows = [("2 TOUCHES DRAW, 3RD TRUSTS", WHITE), ("BOUNCE: STOP PAST THE LINE", UP),
            ("BREAK: CLOSE, THEN RETEST", DN), ("NO CLOSE, NO TRADE", GOLD)]
    for i, (s, col) in enumerate(rows):
        k = clamp(.6 + x.f * 4 - i * .3)
        if k <= 0: continue
        y = 660 + i * 110; dx = 60 * (1 - eout(k))
        rr(c, 110 + dx, y - 45, 860, 90, 18); c.set_source_rgba(.08, .09, .13, .96 * k); c.fill_preserve(); c.set_source_rgba(*col, k); c.set_line_width(3); c.stroke()
        text(c, s, 540 + dx, y + 16, 46, col, k, "anton", maxw=800)
    save_box(c, x.k(x.ws("Save") - .02, .12), 1150)


EP = {
    "voice": {"en": "trend2_en"},
    "cap": CAP,
    "hook": {"en": ["1 LINE ON A GOLD CHART", "2 WAYS TO TRADE IT"]},
    "foot": {"en": "Example chart, not live data. Education only, not financial advice."},
    "layout": ["gold"] * 7,
    "beats": [b0, b1, b2, b3, b4, b5, b6],
    "music": "m05_ambient_piano.mp3",
    "gap": 0.35,
    "alive": True,
}

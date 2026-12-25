"""Big, small, big: a setup a 5 year old can follow (remake of @silviotrades DUytVrFkzPz, 60,321 shares / 173K likes,
2.33M views). Same order as the original: weekly chart picks the side, daily chart look down and left for a big candle
with a small wick, left of it a small candle with a big wick, left of that another big candle (a little bottom), box the
small candle wick to wick, entry on the top line, stop under the bottom line with breathing room, wait for the tap.
Our version: toy sized hero candles that land like blocks, one big word per beat like the original, plus the honest line
(not every box holds). English, Brian calm."""
import math
from split import series, candles, text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import Y, hero, note, save_box, badge

CAP = {"en": [
 "A gold setup so simple, a five year old could follow it.",
 "Weekly chart first. Price going up? Only look to buy. Going down? Only sell.",
 "Daily chart. Look down and left for a big candle with a tiny wick, the thin tail.",
 "Left of it, a small candle with a big wick, then another big one. Big, small, big.",
 "Box the small candle, wick to wick. Your entry goes on the top line.",
 "Stop loss, your automatic exit, just under the bottom line, with breathing room.",
 "Then wait for price to tap the box. Not every box holds, that's why the stop exists.",
 "Save this, and share it with the friend who makes trading complicated."]}

R = (70, 700, 930, 1240)
# the three blocks (values 0..1 of R): big red push down, small candle with a big wick, big green push up
C1 = (290, .66, .69, .30, .33)      # x, open, high, low, close
C2 = (500, .34, .47, .14, .37)
C3 = (710, .37, .74, .35, .71)
BTOP, BBOT = C2[2], C2[3]           # the box: wick tip to wick tip
STOP = BBOT - .06


def word(c, s, k, col=GOLD, y=640):
    """one big word per beat, like the original's yellow captions"""
    if k <= 0: return
    sc = eob(k); c.save(); c.translate(540, y); c.scale(sc, sc)
    text(c, s, 0, 0, 96, col, 1, "anton"); c.restore()


def blocks(c, T, k1, k2, k3, bob=True):
    for (cx, o, h, l, cl), k in ((C1, k1), (C2, k2), (C3, k3)):
        if k <= 0: continue
        drop = 260 * (1 - eout(clamp(k * 1.6)))       # each block falls in from above and lands
        c.save(); c.translate(0, -drop)
        hero(c, R, cx, o, h, l, cl, clamp(k * 1.3), 130, glow=.6 if bob else 0)
        c.restore()


def box(c, k, a=1.0, x0=None):
    if k <= 0: return
    xa = (C2[0] - 90) if x0 is None else x0; w = (R[2] - xa) * eout(k)
    ya, yb = Y(R, BTOP), Y(R, BBOT)
    c.rectangle(xa, ya, w, yb - ya); c.set_source_rgba(*GOLD, .14 * a); c.fill()
    c.set_source_rgba(*GOLD, .95 * a); c.set_line_width(4)
    for yy in (ya, yb): c.move_to(xa, yy); c.line_to(xa + w, yy); c.stroke()
    c.move_to(xa, ya); c.line_to(xa, yb); c.stroke()


def b0(x):
    c = x.c; f = x.f
    blocks(c, x.T, clamp(.55 + f * 2), clamp(.3 + f * 2), clamp(f * 2))
    for i, (s, cx, col) in enumerate((("BIG", C1[0], DN), ("small", C2[0], WHITE), ("BIG", C3[0], UP))):
        k = clamp(.4 + f * 2.2 - i * .3)
        if k > 0: text(c, s, cx, 1225 + 0 * i, 46, col, k, "anton")
    pill(c, "3 CANDLES, 1 BOX", 540, 650, clamp(.6 + x.k(0, .1)), GOLD, INK, 36, 18)


def b1(x):
    c = x.c; sw = x.ws("Going", 1)
    up = x.f < sw
    path = [(0, .2), (.3, .4), (.45, .33), (.75, .62), (.85, .56), (1, .86)] if up else [(0, .85), (.3, .62), (.45, .68), (.75, .4), (.85, .45), (1, .15)]
    d = series(path, 18, 61 if up else 62, .02)
    t0 = 0 if up else sw
    candles(c, R, d, clamp(.25 + (x.f - t0) / max(.2, (sw if up else 1 - sw)) * 1.1), 1, (0.05, 1.0))
    word(c, "WEEKLY", clamp(.5 + x.k(0, .1)))
    col = UP if up else DN
    pill(c, "UP = ONLY BUYS" if up else "DOWN = ONLY SELLS", 540, 770, x.k(x.ws("Only") if up else sw + .05, .1), col, INK if up else WHITE, 40, 20)
    # direction arrow sweeps across the chart
    k = clamp((x.f - t0) * 2.2)
    if k > 0:
        c.set_source_rgba(*col, .85); c.set_line_width(9); c.set_line_cap(1)
        ya, yb = (Y(R, .2), Y(R, .86)) if up else (Y(R, .85), Y(R, .15))
        xe = R[0] + 40 + (R[2] - R[0] - 80) * eout(k); ye = ya + (yb - ya) * eout(k)
        c.move_to(R[0] + 40, ya); c.line_to(xe, ye); c.stroke()


def b2(x):
    c = x.c
    word(c, "DAILY", clamp(.5 + x.k(0, .1)))
    ka = x.k(x.ws("down"), .25)
    if ka > 0:   # look down and left: an arrow sweeps from the right edge to the candle
        c.set_source_rgba(*WHITE, .8); c.set_line_width(6); c.set_dash([14, 10])
        x0, y0 = 910, 760; x1 = x0 + (C3[0] + 90 - x0) * eout(ka); y1 = y0 + (Y(R, .6) - y0) * eout(ka)
        c.move_to(x0, y0); c.line_to(x1, y1); c.stroke(); c.set_dash([])
    kb = clamp(.35 + x.k(x.ws("big"), .3))
    blocks(c, x.T, 0, 0, kb)
    note(c, "BIG BODY", 300, 860, C3[0] - 60, Y(R, .55), x.k(x.ws("candle"), .12), UP)
    note(c, "TINY WICK = THIN TAIL", 700, 1215, C3[0], Y(R, .73), x.k(x.ws("tiny"), .12), GOLD)


def b3(x):
    c = x.c
    k2 = x.k(x.ws("small"), .25); k1 = x.k(x.ws("another"), .25)
    blocks(c, x.T, k1, k2, 1)
    note(c, "BIG WICK", 300, 1195, C2[0], Y(R, .2), x.k(x.ws("wick"), .12), GOLD)
    ks = x.k(x.ws("big", 2), .08)
    for i, (s, cx, col) in enumerate((("BIG", C1[0], DN), ("small", C2[0], WHITE), ("BIG", C3[0], UP))):
        kk = clamp(ks * 3 - i * .8)
        if kk > 0: text(c, s, cx, 650, 54, col, kk, "anton")
    pill(c, "A LITTLE BOTTOM", 540, 1235, x.k(x.ws("big", 3), .1), GOLD, INK, 32, 16)


def b4(x):
    c = x.c; blocks(c, x.T, 1, 1, 1, False)
    box(c, x.k(x.ws("Box"), .25))
    ke = x.k(x.ws("entry"), .12)
    if ke > 0:
        c.set_source_rgba(*UP, 1); c.set_line_width(6); c.move_to(C2[0] - 90, Y(R, BTOP)); c.line_to(R[0] + (R[2] - R[0]) * eout(ke), Y(R, BTOP)); c.stroke()
        pill(c, "ENTRY", 860, Y(R, BTOP) - 34, ke, UP, INK, 28, 12)
    pill(c, "WICK TO WICK", 540, 650, x.k(x.ws("wick"), .1), GOLD, INK, 34, 16)


def b5(x):
    c = x.c; blocks(c, x.T, 1, 1, 1, False); box(c, 1)
    c.set_source_rgba(*UP, 1); c.set_line_width(6); c.move_to(C2[0] - 90, Y(R, BTOP)); c.line_to(R[2], Y(R, BTOP)); c.stroke()
    ks = x.k(x.ws("Stop"), .25)
    if ks > 0:
        ys = Y(R, STOP)
        c.set_source_rgba(*DN, 1); c.set_line_width(6); c.move_to(C2[0] - 90, ys); c.line_to(C2[0] - 90 + (R[2] - C2[0] + 90) * eout(ks), ys); c.stroke()
        pill(c, "STOP LOSS = AUTO EXIT", 250, ys + 12, ks, DN, WHITE, 24, 12)
    kb = x.k(x.ws("breathing"), .15)
    if kb > 0:   # the breathing room bracket pulses
        y0, y1 = Y(R, BBOT), Y(R, STOP); xb = 925
        c.set_source_rgba(*GOLD, kb); c.set_line_width(4)
        c.move_to(xb, y0); c.line_to(xb - 18, y0); c.line_to(xb - 18, y1); c.line_to(xb, y1); c.stroke()
        pill(c, "BREATHING ROOM", 780, y1 + 46, kb * (0.85 + 0.15 * math.sin(x.T * 6)), (0.12, 0.13, 0.18), GOLD, 24, 12, False)


# beat 6: the whole move in small candles, then price comes back, taps the box and bounces
D6 = ([(.66, .69, .60, .62), (.62, .64, .44, .46), (.46, .48, .30, .32), (.33, .47, .14, .36), (.36, .56, .35, .54), (.54, .72, .52, .70),
       (.70, .80, .68, .78), (.78, .84, .70, .73), (.73, .75, .60, .62), (.62, .64, .52, .54), (.54, .56, .44, .47), (.47, .58, .43, .57),
       (.57, .70, .55, .68), (.68, .82, .66, .80), (.80, .88, .77, .86)])


def b6(x):
    c = x.c; n = len(D6)
    rev = clamp(.25 + x.f * 1.25)
    cw = (R[2] - R[0]) / n
    xa = R[0] + 3 * cw
    box(c, 1, x0=xa)
    candles(c, R, D6, rev, 1, (0.0, 1.0))
    kt = clamp((rev * n - 11) * 1.5)
    if kt > 0:   # the tap: a ring on the touch
        cx = R[0] + 11.5 * cw; cy = Y(R, BTOP)
        c.set_source_rgba(*GOLD, 1 - kt * .5); c.set_line_width(6); c.arc(cx, cy, 30 + 40 * kt, 0, 2 * math.pi); c.stroke()
        pill(c, "TAP", cx, cy + 110, kt, GOLD, INK, 34, 16)
    ys = Y(R, STOP); c.set_source_rgba(*DN, .9); c.set_line_width(4); c.move_to(xa, ys); c.line_to(R[2], ys); c.stroke()
    pill(c, "NOT EVERY BOX HOLDS", 540, 650, x.k(x.ws("Not"), .1), DN, WHITE, 36, 18)


def b7(x):
    c = x.c; ka = clamp(.4 + x.k(0, .15))
    rows = [("1", "WEEKLY = PICK A SIDE"), ("2", "BIG, SMALL, BIG"), ("3", "BOX THE SMALL ONE"), ("4", "ENTRY TOP, STOP BELOW")]
    for i, (n, s) in enumerate(rows):
        k = clamp(ka * 1.6 - i * .15); y = 640 + i * 100
        if k <= 0: continue
        dx = 80 * (1 - eout(k))
        rr(c, 150 + dx, y - 42, 780, 84, 18); c.set_source_rgba(.08, .09, .13, .96 * k); c.fill()
        badge(c, n, 210 + dx, y, k * .62)
        text(c, s, 280 + dx, y + 16, 44, WHITE, k, "anton", "l", maxw=620)
    save_box(c, x.k(x.ws("Save"), .1), 1140, "SAVE + SHARE")


EP = {"voice": {"en": "basebox_en"}, "cap": CAP, "hook": {"en": ["A SETUP SO SIMPLE", "A 5 YEAR OLD GETS IT"]},
      "foot": {"en": "Example chart, not live data. Education only, not financial advice."},
      "layout": ["gold"] * 8, "beats": [b0, b1, b2, b3, b4, b5, b6, b7], "music": "m02_lofi_focus.mp3", "alive": True,
      "icons": False}

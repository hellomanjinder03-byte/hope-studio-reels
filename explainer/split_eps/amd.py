"""AMD: accumulation, manipulation, distribution (remake of @thetraderkaushik DON_AdKEcoP, 24,655 shares / 39,162 likes,
1.25M views). Same structure: pain hook (the thing that stopped the losses), A = accumulation in Asia, M = manipulation
in London (a poke above the Asia range to grab liquidity), D = distribution in New York, the shift rule (if Asia already
moved, London accumulates and New York manipulates and distributes). We drop their 'consistently profitable' promise
for an honest where it fails beat. Our look: one gold day on a live chart in 3 coloured session bands with Dubai times."""
import math
from split import series, candles, text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import hero, badge, zone, note, save_box, Y

CAP = {"en": [
 "Gold's day often runs in three acts. Learn them, and London's fake moves stop fooling you.",
 "A, accumulation. In the Asian session, price moves sideways in a tight box while orders build up.",
 "M, manipulation. London opens, price stabs above the box, hits the stop losses, the automatic exits, sitting there, then turns.",
 "D, distribution. New York brings the real move, often the opposite way to the stab.",
 "If Asia already made the big move, shift it one step. London builds the box, New York stabs, then runs.",
 "Where it fails: it's a common pattern, not an everyday rule. Wait for price to close back inside the box.",
 "Save this, and send it to the friend who gets stopped out at the London open."]}

R = (70, 700, 950, 1250)
N = 36
PINK = (0.95, 0.42, 0.62); BLUE = (0.38, 0.6, 1.0); GRN = (0.2, 0.82, 0.5)
SESS = [(0.0, 0.36, PINK, "ASIA", "04:00"), (0.36, 0.58, BLUE, "LONDON", "12:00"), (0.58, 1.0, GRN, "NEW YORK", "17:00")]
DAY = series([(0, .50), (.08, .55), (.16, .47), (.24, .55), (.32, .48), (.36, .52), (.42, .70), (.47, .56), (.55, .46),
              (.7, .36), (.85, .24), (1, .16)], N, 81, .013)
BOX = (0.44, 0.585, 0.0, 0.36)   # v0, v1, u0, u1
SHIFT = series([(0, .80), (.3, .5), (.36, .48), (.42, .52), (.5, .46), (.56, .51), (.6, .40), (.66, .52), (.8, .66), (1, .82)], N, 82, .013)
SBOX = (0.43, 0.55, 0.36, 0.58)


def ux(u, rect=R):
    return rect[0] + (rect[2] - rect[0]) * u


def bands(c, k, hl=None, rect=R, sess=SESS, T=0):
    if k <= 0: return
    for i, (u0, u1, col, name, tm) in enumerate(sess):
        a = 0.16 if hl is None or hl == i else 0.05
        if hl == i: a += 0.06 * (0.5 + 0.5 * math.sin(T * 5))
        c.rectangle(ux(u0, rect), rect[1] - 60, ux(u1, rect) - ux(u0, rect), rect[3] - rect[1] + 60)
        c.set_source_rgba(*col, a * k); c.fill()
        al = k if hl is None or hl == i else 0.45 * k
        text(c, name, (ux(u0, rect) + ux(u1, rect)) / 2, rect[1] - 24, 30, col, al, "anton")
        if tm: text(c, tm, (ux(u0, rect) + ux(u1, rect)) / 2, rect[1] + 14, 22, WHITE, al * 0.8, "bold")


def box(c, k, b=BOX, rect=R, col=PINK, lab="ASIA BOX"):
    if k <= 0: return
    v0, v1, u0, u1 = b; x0, x1 = ux(u0, rect), ux(u0, rect) + (ux(u1, rect) - ux(u0, rect)) * eout(k)
    c.set_source_rgba(*col, 0.22 * k); c.rectangle(x0, Y(rect, v1), x1 - x0, Y(rect, v0) - Y(rect, v1)); c.fill()
    c.set_source_rgba(*col, k); c.set_line_width(4); c.rectangle(x0, Y(rect, v1), x1 - x0, Y(rect, v0) - Y(rect, v1)); c.stroke()
    if lab: text(c, lab, x0 + 10, Y(rect, v0) + 30, 22, col, k, "bold", "l")


def stops(c, k, pop, u0, u1, v, rect=R):
    if k <= 0: return
    for i in range(7):
        sx = ux(u0, rect) + (ux(u1, rect) - ux(u0, rect)) * i / 6; sy = Y(rect, v) - 18 - (i % 2) * 18
        p = clamp(pop * 3 - i * .3)
        if p >= 1: continue
        c.arc(sx, sy, 11 * (1 + p), 0, 2 * math.pi); c.set_source_rgba(*DN, 0.9 * k * (1 - p)); c.fill()


def letter(c, s, k, col):
    if k <= 0: return
    c.save(); c.translate(150, 590); sc = eob(k); c.scale(sc, sc)
    c.arc(0, 0, 54, 0, 2 * math.pi); c.set_source_rgba(*col, 1); c.fill()
    text(c, s, 0, 26, 74, INK, 1, "anton"); c.restore()


def b0(x):
    c = x.c
    bands(c, 1, None, T=x.T)
    candles(c, R, DAY, clamp(0.35 + x.f * 1.3))
    box(c, x.k(0.15, .2), lab=None)
    kf = x.k(x.ws("fake"), .1)
    note(c, "FAKE MOVE", 640, 1150, ux(0.42), Y(R, 0.70), kf, DN)
    pill(c, "3 ACTS, EVERY DAY", 540, 590, x.k(x.ws("three"), .1), GOLD, INK, 34, 16)


def b1(x):
    c = x.c; letter(c, "A", clamp(.5 + x.k(0, .1)), PINK)
    pill(c, "ACCUMULATION", 560, 590, clamp(.5 + x.k(0.02, .1)), PINK, INK, 36, 16)
    bands(c, 1, 0, T=x.T)
    candles(c, R, DAY, clamp(0.08 + x.f * 0.35))
    box(c, x.k(x.ws("box") - .05, .2))
    ko = x.k(x.ws("orders"), .15)
    if ko > 0:   # orders piling up inside the box as small blocks
        for i in range(12):
            kk = clamp(ko * 2 - i * .1)
            if kk <= 0: continue
            bx = ux(0.04) + (i % 6) * 52; by = Y(R, 0.30) - (i // 6) * 34 - 30 * (1 - eout(kk))
            rr(c, bx, by, 44, 26, 6); c.set_source_rgba(*(UP if i % 2 else DN), kk); c.fill()
        text(c, "ORDERS BUILD UP", ux(0.18), Y(R, 0.30) + 50, 24, WHITE, ko, "bold")


def b2(x):
    c = x.c; letter(c, "M", clamp(.5 + x.k(0, .1)), BLUE)
    pill(c, "MANIPULATION", 560, 590, clamp(.5 + x.k(0.02, .1)), BLUE, INK, 36, 16)
    bands(c, 1, 1, T=x.T)
    ks = x.k(x.ws("stabs"), .2); kt = x.k(x.ws("turns"), .2)
    candles(c, R, DAY, clamp(0.3 + 0.06 * x.f))
    box(c, 1)
    hero(c, R, ux(0.40), 0.52, 0.75, 0.50, 0.60, ks, 80, glow=ks)
    if kt > 0: hero(c, R, ux(0.46), 0.59, 0.61, 0.42, 0.44, kt, 80)
    stops(c, clamp(.5 + x.f * 3), x.k(x.ws("hits"), .3), 0.06, 0.32, 0.585)
    note(c, "STAB ABOVE THE BOX", 700, Y(R, 0.25), ux(0.40), Y(R, 0.66), ks * (1 - kt), WHITE)
    pill(c, "STOP LOSS = AUTOMATIC EXIT", 540, 1205, x.k(x.ws("automatic"), .1), DN, WHITE, 28, 14)
    if kt > 0:
        note(c, "STAB, THEN TURN", 760, Y(R, 0.88), ux(0.40), Y(R, 0.73), kt, BLUE)


def b3(x):
    c = x.c; letter(c, "D", clamp(.5 + x.k(0, .1)), GRN)
    pill(c, "DISTRIBUTION", 560, 590, clamp(.5 + x.k(0.02, .1)), GRN, INK, 36, 16)
    bands(c, 1, 2, T=x.T)
    candles(c, R, DAY, clamp(0.56 + x.f * 0.7))
    box(c, 1)
    kr = x.k(x.ws("real"), .12)
    if kr > 0:
        e = eout(kr); c.set_source_rgba(*GRN, kr); c.set_line_width(8)
        x0, y0, x1, y1 = ux(0.6), Y(R, 0.48), ux(0.95), Y(R, 0.14)
        c.move_to(x0, y0); c.line_to(x0 + (x1 - x0) * e, y0 + (y1 - y0) * e); c.stroke()
        pill(c, "THE REAL MOVE", ux(0.8), Y(R, 0.62), kr, GRN, INK, 30, 14)
    pill(c, "OFTEN OPPOSITE TO THE STAB", 540, 1205, x.k(x.ws("opposite"), .1), WHITE, INK, 28, 14)


SESS2 = [(0.0, 0.36, PINK, "ASIA", "BIG MOVE"), (0.36, 0.58, BLUE, "LONDON", "BOX"), (0.58, 1.0, GRN, "NEW YORK", "STAB, RUN")]


def b4(x):
    c = x.c
    pill(c, "THE SHIFT RULE", 540, 590, clamp(.5 + x.k(0, .1)), GOLD, INK, 36, 16)
    bands(c, 1, None, sess=SESS2, T=x.T)
    kb = x.k(x.ws("builds"), .2); kst = x.k(x.ws("stabs"), .15); kru = x.k(x.ws("runs"), .2)
    rev = 0.36 + 0.22 * kb + 0.1 * kst + 0.32 * kru
    candles(c, R, SHIFT, clamp(max(rev, 0.15 + x.f * 1.2) if kb > 0 else 0.15 + x.f * 1.2))
    note(c, "ASIA ALREADY MOVED", 560, Y(R, 0.9), ux(0.15), Y(R, 0.66), x.k(x.ws("Asia"), .1), PINK)
    box(c, kb, SBOX, col=BLUE, lab="LONDON BOX")


def b5(x):
    c = x.c
    pill(c, "WHERE IT FAILS", 540, 590, clamp(.5 + x.k(0, .1)), DN, WHITE, 34, 16)
    bands(c, 1, 1, T=x.T)
    sub = (R[0], R[1], ux(16 / N), R[3])
    candles(c, sub, DAY[:16], clamp(0.7 + x.f * 1.0))
    box(c, 1)
    pill(c, "COMMON, NOT EVERY DAY", 540, 1205, x.k(x.ws("common"), .1) * (1 - x.k(x.ws("Wait"), .08)), WHITE, INK, 28, 14)
    kc = x.k(x.ws("close") , .2)
    hero(c, R, ux(0.47), 0.6, 0.66, 0.52, 0.54, kc, 70, glow=kc)
    note(c, "CLOSED BACK INSIDE", 780, Y(R, 0.88), ux(0.47) + 30, Y(R, 0.56), x.k(x.ws("inside"), .1), GOLD)
    pill(c, "WAIT FOR THE CLOSE BACK IN", 540, 1205, x.k(x.ws("Wait"), .1), GOLD, INK, 30, 14)


def b6(x):
    c = x.c
    cards = [("A", "ASIA", "BOX", PINK), ("M", "LONDON", "STAB", BLUE), ("D", "NEW YORK", "RUN", GRN)]
    for i, (l, s, v, col) in enumerate(cards):
        k = clamp(.6 + x.f * 4 - i * .3)
        if k <= 0: continue
        cx = 220 + i * 320
        c.save(); c.translate(cx, 780); sc = eob(k); c.scale(sc, sc)
        rr(c, -140, -150, 280, 300, 24); c.set_source_rgba(.08, .09, .13, .96); c.fill_preserve(); c.set_source_rgba(*col, 1); c.set_line_width(4); c.stroke()
        text(c, l, 0, -30, 120, col, 1, "anton"); text(c, s, 0, 50, 32, WHITE, 1, "anton"); text(c, v, 0, 110, 40, col, 1, "anton")
        c.restore()
    save_box(c, x.k(x.ws("Save") - .02, .12), 1110)


EP = {
    "voice": {"en": "amd_en"},
    "cap": CAP,
    "hook": {"en": ["GOLD'S DAY IN 3 ACTS", "STOP FALLING FOR LONDON'S FAKE MOVE"]},
    "foot": {"en": "Dubai time, winter, roughly. Example chart. Education only, not financial advice."},
    "layout": ["gold"] * 7,
    "beats": [b0, b1, b2, b3, b4, b5, b6],
    "music": "m01_tense_cinematic.mp3",
    "gap": 0.25,
    "tempo": {"en": 1.03},
    "alive": True,
}

"""The support that trapped the sellers (remake of @piyushk.fx DgAOCAFz8WC, 11,161 shares / 52,775 likes, 1.23M views,
Hindi original, 59.7 s, a teacher marking a chart with 'who is entering here?' questions). Same structure: a support
line where buyers buy, support breaks and sellers pile in, price shoots back up = change of character, so who really
bought down there (big players), the sellers' stop losses sit together above = a liquidity pool, price runs into it.
Ours: told as the story of who got trapped, with little red seller figures on our gold chart, each holding a string
to its stop flag above, the flags glow into one pool and pop into buy orders; ends on a 3 rules card (LEARNINGS 27 Dec:
xau stories end on a save card). Example chart, not live data. Brian calm."""
import math
from split import series, candles, text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import zone, save_box, Y

CAP = {"en": [
 "When support broke, sellers piled in. Then price ripped up, and every one of them got trapped.",
 "Here's support: a floor where buyers keep stepping in. Price bounces off it twice.",
 "Then it breaks. Sellers rush in, and each one puts a stop loss, an automatic exit, just above.",
 "But price snaps straight back up. That sudden flip is called a change of character.",
 "So who bought down there? Big players, filling their orders from all those panicked sellers.",
 "Now their stop losses all sit in one spot: a liquidity pool. When price hits it, each stop becomes a buy order.",
 "Three rules. Don't sell the first break. Mark where the stops sit. And if price closes back below support, stay out.",
 "Save this, and send it to the friend who always sells the breakdown."]}

R = (80, 620, 910, 1250)
LO_, HI_ = 0.15, 0.95
N = 34
PATH = [(0, .72), (.12, .46), (.22, .63), (.34, .46), (.44, .60), (.52, .44), (.60, .30), (.66, .33), (.74, .56),
        (.80, .60), (.88, .74), (1, .86)]
DATA = series(PATH, N, 1227, .014)
S = .45            # support
POOL = .68         # where the sellers' stops sit
I_B1, I_B2, I_BRK, I_LOW, I_FLIP, I_POOL = 4, 11, 18, 21, 25, 30


def yv(v): return Y(R, (v - LO_) / (HI_ - LO_))
def cx(i): return R[0] + (i + .5) * (R[2] - R[0]) / N


def chart(c, upto, a=1.0):
    candles(c, R, DATA, clamp(upto / N), a, (LO_, HI_))


def support(c, k, a=1.0, broken=0.0):
    if k <= 0: return
    y = yv(S); x1 = R[0] + (R[2] - R[0]) * eout(k)
    c.set_source_rgba(*(UP if broken < .5 else MUTED), .9 * a); c.set_line_width(5)
    if broken > .5: c.set_dash([14, 10])
    c.move_to(R[0], y); c.line_to(x1, y); c.stroke(); c.set_dash([])
    text(c, "SUPPORT", R[0] + 10, y + 38, 26, UP if broken < .5 else MUTED, k * a, "bold", "l")


def person(c, x, y, col, s=1.0, a=1.0, sweat=0.0, T=0, arms=0.0):
    """a small trader figure standing on y; arms 0 down, 1 up (cheering or panic)"""
    if a <= 0: return
    jit = 3 * math.sin(T * 30) * sweat
    c.save(); c.translate(x + jit, y); c.scale(s, s)
    c.set_source_rgba(*col, a); c.set_line_width(6); c.set_line_cap(1)
    c.arc(0, -78, 13, 0, 2 * math.pi); c.fill()
    c.move_to(0, -64); c.line_to(0, -28); c.stroke()
    c.move_to(0, -28); c.line_to(-12, 0); c.move_to(0, -28); c.line_to(12, 0); c.stroke()
    ay = -40 - 40 * arms
    c.move_to(0, -56); c.line_to(-18, ay); c.move_to(0, -56); c.line_to(18, ay); c.stroke()
    if sweat > 0:
        c.set_source_rgba(.5, .8, 1, a * sweat); c.arc(16, -92 + 6 * ((T * 3) % 1), 4, 0, 2 * math.pi); c.fill()
    c.restore()


SELL_X = [cx(i) for i in (13.5, 16, 18.5, 21, 23.5)]
FLOOR = 1235


def sellers(c, k, T, flags=1.0, popped=0.0, sweat=0.0, a=1.0):
    """red seller figures under the break, each with a string up to its stop flag at the pool"""
    for j, x in enumerate(SELL_X):
        kk = clamp(k * 5 - j)
        if kk <= 0: continue
        yb = FLOOR + 40 * (1 - eout(kk))
        person(c, x, yb, DN, 1.05, a * kk, sweat, T + j, arms=.3 * sweat)
        kf = clamp(flags * 5 - j) * kk
        pj = clamp(popped * 5 - j)
        fy = yv(POOL) + 10 * math.sin(T * 2 + j)
        if kf > 0 and pj < 1:
            c.set_source_rgba(*WHITE, .35 * kf * a); c.set_line_width(2); c.set_dash([4, 6])
            c.move_to(x + 16, yb - 70); c.line_to(x + 16, fy); c.stroke(); c.set_dash([])
            c.set_source_rgba(*DN, kf * a * (1 - pj)); c.move_to(x + 16, fy - 24); c.line_to(x + 52, fy - 14); c.line_to(x + 16, fy - 4); c.close_path(); c.fill()
            if j == 0: text(c, "STOP LOSSES", x + 6, fy - 40, 24, DN, kf * a * (1 - clamp(popped * 5)), "bold", "r")
        if 0 < pj:   # popped: burst and a little BUY tag floating up
            r = 30 * eout(pj)
            c.set_source_rgba(*GOLD, (1 - pj) * a); c.set_line_width(4); c.arc(x + 30, fy - 14, r, 0, 2 * math.pi); c.stroke()
            pill(c, "BUY", x + 30, fy - 40 - 60 * eout(pj), clamp(pj * 3) * (1 - clamp(pj * 2 - 1.4)), UP, INK, 22, 10, False)


def buyers(c, k, T, a=1.0):
    for j, i in enumerate((I_B1, I_B2)):
        kk = clamp(k * 2 - j)
        if kk <= 0: continue
        person(c, cx(i) + 30, yv(S) - 4 + 30 * (1 - eout(kk)), UP, .8, kk * a, T=T, arms=.5 + .5 * math.sin(T * 6 + j))


def b0(x):   # payoff first: the whole trap at once, sellers sweating, flags popping
    c = x.c
    support(c, 1, .6, 1); chart(c, N * clamp(.55 + x.f * .8))
    sellers(c, 1, x.T, 1, clamp((x.f - .45) * 2), sweat=1)
    pill(c, "TRAPPED", 540, 700, x.k(x.ws("trapped"), .1), DN, WHITE, 40, 18)


def b1(x):
    c = x.c; up = 7 + (I_B2 + 3 - 7) * ease(clamp(x.f * 1.2))
    support(c, x.k(x.ws("support"), .3)); chart(c, up)
    buyers(c, x.k(x.ws("buyers"), .2), x.T)
    for j, kk in enumerate((x.k(x.ws("bounces"), .1), x.k(x.ws("twice"), .1))):
        pill(c, f"BOUNCE {j + 1}", cx((I_B1, I_B2)[j]), yv(S) + 90, kk, UP, INK, 24, 12)


def b2(x):
    c = x.c; up = I_B2 + 3 + (I_LOW + 1 - I_B2 - 3) * ease(clamp(x.f * 1.6))
    br = x.k(x.ws("breaks"), .1)
    support(c, 1, 1, br); chart(c, up); buyers(c, 1 - br, x.T)
    sellers(c, x.k(x.ws("Sellers"), .5), x.T, flags=x.k(x.ws("stop"), .4))
    pill(c, "BREAKDOWN", cx(I_BRK), yv(S) + 70, br, DN, WHITE, 26, 12)
    pill(c, "STOP LOSS = AUTOMATIC EXIT", 540, 720, x.k(x.ws("automatic"), .1), (0.12, 0.13, 0.18), WHITE, 28, 14, False)


def b3(x):
    c = x.c; up = I_LOW + 1 + (I_FLIP + 2 - I_LOW - 1) * ease(clamp(x.f * 1.5))
    support(c, 1, 1, 1); chart(c, up)
    sellers(c, 1, x.T, sweat=x.k(x.ws("snaps"), .3))
    kc = x.k(x.ws("change"), .1)
    pill(c, "CHANGE OF CHARACTER", 540, 720, kc, GOLD, INK, 32, 16)
    if kc > 0:   # the flip arrow from the low back over support
        c.set_source_rgba(*GOLD, kc); c.set_line_width(6); c.set_line_cap(1)
        x0, y0 = cx(I_LOW), yv(.28); x1, y1 = cx(I_FLIP), yv(.58)
        c.move_to(x0, y0); c.curve_to(x0 + 40, y0, x1 - 60, y1 + 80, x0 + (x1 - x0) * eout(kc), y0 + (y1 - y0) * eout(kc)); c.stroke()


def b4(x):
    c = x.c; chart(c, I_FLIP + 2); support(c, 1, .7, 1)
    kz = x.k(x.ws("Big"), .3)
    zone(c, R, (.26 - LO_) / (HI_ - LO_), (.36 - LO_) / (HI_ - LO_), UP, kz, None, x0f=(I_BRK - 1) / N, pulse=1, T=x.T)
    sellers(c, 1, x.T, sweat=1)
    pill(c, "WHO BOUGHT DOWN HERE?", 540, 720, clamp(.3 + x.k(0, .1)), WHITE, INK, 28, 14)
    if kz > 0:   # a big green figure taking the other side
        person(c, 760, yv(.30), UP, 1.6 * eob(kz), kz, T=x.T, arms=.4 + .2 * math.sin(x.T * 4))
        pill(c, "BIG PLAYERS", 760, yv(.30) - 175, kz, UP, INK, 28, 14)


def b5(x):
    c = x.c; kp = x.k(x.ws("liquidity"), .2); kh = x.k(x.ws("hits"), .25)
    up = I_FLIP + 2 + (N - I_FLIP - 2) * ease(kh)
    support(c, 1, .5, 1)
    if kp > 0:   # the pool glows across the stop flags
        import cairocffi as cairo
        yp = yv(POOL) - 14; g = cairo.LinearGradient(0, yp - 50, 0, yp + 50)
        g.add_color_stop_rgba(0, *GOLD, 0); g.add_color_stop_rgba(.5, *GOLD, .28 * kp * (1 - .6 * kh)); g.add_color_stop_rgba(1, *GOLD, 0)
        c.set_source(g); c.rectangle(R[0], yp - 50, R[2] - R[0], 100); c.fill()
        text(c, "LIQUIDITY POOL", R[0] + 10, yp - 60, 28, GOLD, kp, "anton", "l")
    chart(c, up)
    sellers(c, 1, x.T, popped=clamp((x.f - x.ws("hits")) * 2.2), sweat=1)
    pill(c, "EACH STOP = A BUY ORDER", 540, 640, x.k(x.ws("buy"), .1), UP, INK, 28, 14)


RULES = [("1", "DON'T SELL THE FIRST BREAK", WHITE), ("2", "MARK WHERE THE STOPS SIT", GOLD),
         ("3", "CLOSE BACK BELOW? STAY OUT", DN)]


def rules(c, ks):
    for i, (n, s, col) in enumerate(RULES):
        kk = clamp(ks[i]); y = 760 + i * 130
        if kk <= 0: continue
        dx = 80 * (1 - eout(kk))
        rr(c, 110 + dx, y - 52, 800, 104, 20); c.set_source_rgba(.07, .08, .12, .97 * kk); c.fill_preserve()
        c.set_source_rgba(*col, .7 * kk); c.set_line_width(3); c.stroke()
        text(c, n, 170 + dx, y + 20, 56, GOLD, kk, "anton")
        text(c, s, 230 + dx, y + 16, 42, col, kk, "anton", "l", maxw=650)


def b6(x):
    c = x.c; chart(c, N, .25); sellers(c, 1, x.T, flags=0, a=.25, sweat=1)
    pill(c, "3 RULES SO YOU'RE NOT THE ONE TRAPPED", 540, 640, clamp(.4 + x.k(0, .1)), GOLD, INK, 28, 14)
    rules(c, (x.k(x.ws("Don't"), .12), x.k(x.ws("Mark"), .12), x.k(x.ws("closes"), .12)))


def b7(x):
    c = x.c; chart(c, N, .2)
    pill(c, "3 RULES SO YOU'RE NOT THE ONE TRAPPED", 540, 640, 1, GOLD, INK, 28, 14)
    rules(c, (1, 1, 1)); save_box(c, x.k(x.ws("Save"), .1), 1185)


EP = {"voice": {"en": "trapped_en"}, "cap": CAP, "hook": {"en": ["SUPPORT BROKE, SELLERS PILED IN", "THEN EVERY ONE GOT TRAPPED"]},
      "foot": {"en": "Example chart, not live data. Education only, not financial advice."},
      "tempo": {"en": 1.08}, "gap": 0.22, "icons": False, "music": "m01_tense_cinematic.mp3",
      "layout": ["gold"] * 8, "beats": [b0, b1, b2, b3, b4, b5, b6, b7], "alive": True,
      "glow": {"en": ((0.9, 0.3, 0.3), (0.2, 0.8, 0.5))}}

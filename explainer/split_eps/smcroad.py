"""Smart money concepts in the right order, a 5 stage roadmap (remake of @chartswithharsh DW84JI6k3LG, 10,273 shares /
18.3K likes, 378K views, Hindi original, 37 s, voice over chart slides). Same structure: 'people take years because
they learn it in the wrong order', then stage 1 market structure (BoS, CHoCH), 2 liquidity, 3 order block, 4 fair value
gap, 5 entry and exit plan. The Hindi page posted it on 26 Dec as a 5 floor building (smc5_hi); the English page gets
its own look: a road along the top with 5 numbered stops that start shuffled and snap into order, a gold coin travels
stop to stop, and a live chart panel acts out each stage. The '5 weeks' promise of the original is dropped.
Example chart, not live data. Brian calm."""
import math
from split import text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import hero, badge, Y

CAP = {"en": [
 "Smart money concepts teach how big players move price. Most people learn them in the wrong order. Here's the right one.",
 "Stage one, structure. Break of structure: price breaks the last high, and the trend continues. Change of character: it breaks the other way.",
 "Stage two, liquidity. Stop losses pile up above highs and below lows, and big players use them to fill their orders.",
 "Stage three, the order block: the last candle before a big move, where those big orders sat.",
 "Stage four, the fair value gap: a fast move leaves an empty gap, and price often comes back to fill it.",
 "Stage five, the plan: entry, stop loss and target, decided before you click.",
 "Learn them in this order. Save this roadmap, and send it to the friend who's learning smart money."]}

NAMES = ["STRUCTURE", "LIQUIDITY", "ORDER BLOCK", "FAIR VALUE GAP", "THE PLAN"]
COLS = [WHITE, (0.35, 0.62, 1.0), UP, GOLD, DN]
SX = [150, 335, 520, 705, 890]
SHUF = [3, 0, 4, 1, 2]       # wrong order shown first
RY = 600                     # road y
P = (110, 740, 880, 1250)    # stage panel


def road(c, k, T, order=1.0, cur=-1, coin=None, done=-1):
    if k <= 0: return
    c.set_source_rgba(.16, .17, .22, k); c.set_line_width(26); c.set_line_cap(1)
    c.move_to(SX[0] - 40, RY); c.line_to(SX[0] - 40 + (SX[4] - SX[0] + 80) * eout(k), RY); c.stroke()
    c.set_source_rgba(*GOLD, .5 * k); c.set_line_width(3); c.set_dash([16, 14]); c.set_dash([16, 14], -T * 40)
    c.move_to(SX[0] - 40, RY); c.line_to(SX[4] + 40, RY); c.stroke(); c.set_dash([])
    for i in range(5):
        ki = clamp(k * 3 - i * .3)
        if ki <= 0: continue
        xw = SX[SHUF.index(i)]; xr = SX[i]; x = xw + (xr - xw) * ease(order)
        y = RY - 60 * math.sin(math.pi * clamp(order)) * (1 if i % 2 else -1) * (order < 1)
        on = i == cur
        s = .62 * (1.15 if on else 1) * (1 + (.05 * math.sin(T * 6) if on else 0))
        c.save(); c.translate(x, y); c.scale(s, s)
        c.arc(0, 0, 54, 0, 2 * math.pi); c.set_source_rgba(*(GOLD if (on or i <= done) else (.3, .31, .38)), ki); c.fill()
        text(c, str(i + 1), 0, 26, 74, INK, ki, "anton"); c.restore()
        if on or order < 1:
            text(c, NAMES[i], x, y + 72, 22, COLS[i] if on else MUTED, ki, "bold")
    if coin is not None:   # the traveller
        cx = SX[0] + (SX[4] - SX[0]) * coin / 4; bob = 6 * math.sin(T * 8)
        c.arc(cx, RY - 64 + bob, 20, 0, 2 * math.pi); c.set_source_rgba(1, .84, .35, 1); c.fill()
        c.arc(cx, RY - 64 + bob, 13, 0, 2 * math.pi); c.set_source_rgba(.85, .6, .12, 1); c.set_line_width(3); c.stroke()


def panel(c, k, i, T):
    if k <= 0: return
    rr(c, P[0] - 20, P[1] - 30, P[2] - P[0] + 40, P[3] - P[1] + 50, 26); c.set_source_rgba(.05, .06, .09, .9 * k); c.fill_preserve()
    c.set_source_rgba(*COLS[i], .55 * k); c.set_line_width(3); c.stroke()
    text(c, f"STAGE {i + 1}: {NAMES[i]}", P[0] + 10, P[1] + 20, 34, COLS[i], k, "anton", "l")


def px(u): return P[0] + 20 + u * (P[2] - P[0] - 40)
def py(v): return P[3] - 30 - v * (P[3] - P[1] - 110)


def zig(c, pts, k, col=WHITE, w=6):
    if k <= 0: return
    n = len(pts) - 1; u = k * n
    c.set_source_rgba(*col, 1); c.set_line_width(w); c.set_line_cap(1); c.set_line_join(1)
    c.move_to(px(pts[0][0]), py(pts[0][1]))
    for j in range(1, n + 1):
        f = clamp(u - (j - 1))
        if f <= 0: break
        a, b = pts[j - 1], pts[j]
        c.line_to(px(a[0] + (b[0] - a[0]) * f), py(a[1] + (b[1] - a[1]) * f))
    c.stroke()


def hline(c, v, u0, u1, col, k, label=None, dash=True, side="r"):
    if k <= 0: return
    c.set_source_rgba(*col, .9 * k); c.set_line_width(4)
    if dash: c.set_dash([12, 10])
    c.move_to(px(u0), py(v)); c.line_to(px(u0 + (u1 - u0) * eout(k)), py(v)); c.stroke(); c.set_dash([])
    if label: text(c, label, px(u1) + (-8 if side == "r" else 8), py(v) - 14, 28, col, k, "anton", "r" if side == "r" else "l")


def ex_structure(x):
    c = x.c; kb = x.k(x.ws("Break"), .25); kc = x.k(x.ws("Change"), .25)
    up = [(0, .15), (.15, .45), (.27, .3), (.45, .62), (.56, .45), (.72, .8)]
    zig(c, up, clamp(.25 + kb * .75))
    hline(c, .62, .45, .8, UP, kb, "BOS", side="r")
    if kb > .9:
        text(c, "LAST HIGH BROKEN", px(.4), py(.66) - 30, 24, UP, kb, "bold")
    if kc > 0:   # the turn: price breaks the last higher low
        zig(c, [(.72, .8), (.82, .58), (.86, .64), (.98, .3)], kc, DN)
        hline(c, .45, .56, .98, DN, kc, "CHOCH", side="r")
        pill(c, "TREND MAY BE TURNING", 510, P[3] - 10, x.k(x.ws("other"), .1), DN, WHITE, 26, 12)


def ex_liquidity(x):
    c = x.c; k = clamp(.3 + x.f * 1.4)
    pts = [(0, .4), (.15, .7), (.27, .5), (.4, .71), (.52, .48), (.64, .7), (.76, .25), (.88, .5), (1, .26)]
    zig(c, pts, k)
    ka = x.k(x.ws("above"), .3); kb = x.k(x.ws("below"), .3); ku = x.k(x.ws("fill"), .3)
    for j in range(7):   # glowing stop dots pooled above the equal highs and below the lows
        for (yy, kk, col) in ((.82, ka, DN), (.14, kb, UP)):
            if kk <= 0: continue
            r = (7 + 2 * math.sin(x.T * 5 + j)) * eob(clamp(kk * 2 - j * .12))
            if ku > 0 and col == DN: r *= (1 - ku)
            c.arc(px(.12 + j * .09), py(yy), max(0, r), 0, 2 * math.pi); c.set_source_rgba(*col, .9); c.fill()
    pill(c, "STOPS ABOVE HIGHS", 300, py(.92), ka, DN, WHITE, 24, 12)
    pill(c, "STOPS BELOW LOWS", 300, py(.02), kb, UP, INK, 24, 12)
    if ku > 0:
        pill(c, "BIG ORDERS FILL HERE", 680, py(.92), ku, GOLD, INK, 24, 12)


def ex_ob(x):
    c = x.c; R = (P[0] + 20, P[1] + 70, P[2] - 20, P[3] - 30)
    small = [(.45, .62, .32, .38), (.38, .5, .3, .46), (.46, .52, .28, .32)]
    for j, (o, h, l, cl) in enumerate(small):
        hero(c, R, 170 + j * 105, o, h, l, cl, clamp(.3 + x.f * 3 - j * .3), 74)
    kb = x.k(x.ws("big"), .25)
    for j, (o, h, l, cl) in enumerate([(.32, .6, .3, .58), (.58, .85, .56, .83), (.83, .97, .8, .95)]):
        hero(c, R, 485 + j * 105, o, h, l, cl, clamp(kb * 3 - j * .6), 74)
    ko = x.k(x.ws("last"), .25)
    if ko > 0:   # box around the last red candle, stretched to the right
        y0, y1 = Y(R, .52), Y(R, .28)
        c.rectangle(370, y0, 80 + 430 * eout(ko), y1 - y0); c.set_source_rgba(*UP, .16); c.fill()
        c.rectangle(370, y0, 80 + 430 * eout(ko), y1 - y0); c.set_source_rgba(*UP, .9); c.set_line_width(3); c.stroke()
        pill(c, "ORDER BLOCK", 410, Y(R, .16), ko, UP, INK, 26, 12)
    pill(c, "BIG ORDERS SAT HERE", 680, Y(R, .16), x.k(x.ws("sat"), .1), (0.12, 0.13, 0.18), WHITE, 24, 12, False)


def ex_fvg(x):
    c = x.c; R = (P[0] + 20, P[1] + 70, P[2] - 20, P[3] - 30)
    trio = [(.2, .34, .16, .3), (.3, .74, .28, .7), (.7, .86, .54, .82)]
    for j, (o, h, l, cl) in enumerate(trio):
        hero(c, R, 230 + j * 160, o, h, l, cl, clamp(.3 + x.f * 3 - j * .35), 100)
    kg = x.k(x.ws("gap"), .25)
    if kg > 0:   # the gap between candle 1's high and candle 3's low
        y0, y1 = Y(R, .54), Y(R, .34)
        c.rectangle(180, y0, 520 * eout(kg), y1 - y0); c.set_source_rgba(*GOLD, .22 + .08 * math.sin(x.T * 5)); c.fill()
        c.set_source_rgba(*GOLD, .9); c.set_line_width(3); c.set_dash([10, 8])
        for yy in (y0, y1): c.move_to(180, yy); c.line_to(180 + 520 * eout(kg), yy); c.stroke()
        c.set_dash([]); pill(c, "GAP", 760, (y0 + y1) / 2 + 10, kg, GOLD, INK, 28, 12)
    kf = x.k(x.ws("back"), .4)
    if kf > 0:   # price drifts back down into the gap
        zig(c, [(.78, .76), (.86, .62), (.92, .5)], kf, WHITE, 5)
        pill(c, "COMES BACK TO FILL", 560, Y(R, .1), kf, WHITE, INK, 24, 12)


def ex_plan(x):
    c = x.c
    zig(c, [(0, .3), (.2, .55), (.35, .42), (.55, .48)], clamp(.3 + x.f * 2))
    hline(c, .48, .55, 1, WHITE, x.k(x.ws("entry"), .2), "ENTRY", dash=False)
    hline(c, .3, .55, 1, DN, x.k(x.ws("stop"), .2), "STOP LOSS", dash=False)
    hline(c, .84, .55, 1, UP, x.k(x.ws("target"), .2), "TARGET", dash=False)
    kd = x.k(x.ws("decided"), .1)
    if kd > 0:   # a check mark stamped before the click
        pill(c, "WRITTEN BEFORE YOU CLICK", 420, py(.95), kd, GOLD, INK, 26, 12)


EX = [ex_structure, ex_liquidity, ex_ob, ex_fvg, ex_plan]


def stage(x, i):
    c = x.c; kc = ease(clamp(x.f * 3))
    road(c, 1, x.T, 1, i, coin=(i - 1) + kc if i else kc * 0, done=i - 1)
    panel(c, clamp(.4 + x.k(0, .1)), i, x.T); EX[i](x)


def b0(x):
    c = x.c; ko = x.k(x.ws("right"), .3)
    road(c, clamp(.5 + x.f * 2), x.T, ko, coin=None)
    kw = x.k(x.ws("wrong"), .1)
    if kw > 0 and ko < .5:
        pill(c, "WRONG ORDER", 540, 830, kw * (1 - ko * 2), DN, WHITE, 40, 18)
    pill(c, "THE RIGHT ORDER", 540, 830, ko, GOLD, INK, 40, 18)
    pill(c, "HOW BIG PLAYERS MOVE PRICE", 540, 950, clamp(.5 + x.k(0, .1)) * (1 - x.k(x.ws("wrong"), .1)), (0.12, 0.13, 0.18), WHITE, 28, 14, False)


def b1(x): stage(x, 0)
def b2(x): stage(x, 1)
def b3(x): stage(x, 2)
def b4(x): stage(x, 3)
def b5(x): stage(x, 4)


def b6(x):
    c = x.c; road(c, 1, x.T, 1, 4, coin=4, done=4)
    for i, n in enumerate(NAMES):
        kk = clamp(.4 + x.f * 4 - i * .4); y = 725 + i * 84
        if kk <= 0: continue
        dx = 50 * (1 - eout(kk))
        rr(c, 150 + dx, y - 38, 720, 76, 18); c.set_source_rgba(.07, .08, .12, .96 * kk); c.fill_preserve()
        c.set_source_rgba(*COLS[i], .7 * kk); c.set_line_width(3); c.stroke()
        text(c, str(i + 1), 200 + dx, y + 16, 46, GOLD, kk, "anton")
        text(c, n, 250 + dx, y + 14, 40, COLS[i], kk, "anton", "l")
    from split_eps.kit import save_box
    save_box(c, x.k(x.ws("Save"), .1), 1190)


EP = {"voice": {"en": "smcroad_en"}, "cap": CAP, "hook": {"en": ["SMART MONEY IN 5 STAGES", "MOST LEARN THEM IN THE WRONG ORDER"]},
      "foot": {"en": "Example chart, not live data. Education only, not financial advice."},
      "tempo": {"en": 1.12}, "gap": 0.22, "icons": False, "music": "m02_lofi_focus.mp3",
      "layout": ["gold"] * 7, "beats": [b0, b1, b2, b3, b4, b5, b6], "alive": True,
      "glow": {"en": ((0.9, 0.65, 0.15), (0.35, 0.62, 1.0))}}

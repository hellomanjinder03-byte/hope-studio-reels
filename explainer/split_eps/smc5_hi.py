"""XAU HINDI: SMC ke 5 stage (remake of @chartswithharsh DW84JI6k3LG, 10,273 shares / 18.3K likes, 378K views).
Same structure: 'SMC seekhne mein saal lag jaate hain, par in 5 stages mein...', then stage 1 market structure (BoS,
CHoCH), stage 2 liquidity, stage 3 order block, stage 4 fair value gap, stage 5 entry and exit plan, then the roadmap
call to action. Ours (scout row): a 5 floor building, Bunty climbs one floor per stage, each floor lights up and a
small gold chart example plays next to it; we drop the '5 hafte' promise and define SMC (Smart Money Concept) and
every term in the voice. Different from the English roadmap reel (19 Dec, a general trading roadmap): this is only
SMC. Bunty voice (lesson)."""
import math
from split import series, candles, text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import save_box, Y
from split_eps.hikit import SAFF, TEAL, CARD, header, save_end
from ms import person

CAP = {"hi": [
 "SMC seekhne mein log saal laga dete hain. Par sahi order mein seekho, to raasta chhota ho jaata hai.",
 "SMC yaani Smart Money Concept: chart pe dhoondhna ki bade players kahan khareedte aur bechte hain.",
 "Stage 1: market structure. BoS yaani agla high toota, CHoCH yaani trend palta.",
 "Stage 2: liquidity. Highs ke upar aur lows ke neeche stop loss jama hote hain, bade players wahi dhoondhte hain.",
 "Stage 3: order block. Bade move se pehle ki aakhri candle, jahan bade order pade the.",
 "Stage 4: fair value gap. Tez move mein chhuta khaali hissa, jise price aksar bharne aata hai.",
 "Stage 5: entry aur exit plan. Entry, stop loss, target pehle se tay.",
 "Pehli manzil pakki, phir upar. Ye roadmap save karo, aur SMC seekhne wale dost ko bhejo."]}

BX0, BX1 = 110, 570            # building
FL = [1230 - i * 118 for i in range(6)]      # floor lines, ground = FL[0]
NAMES = ["STRUCTURE", "LIQUIDITY", "ORDER BLOCK", "FVG", "ENTRY + EXIT"]
COLS = [TEAL, (0.35, 0.62, 1.0), SAFF, (0.75, 0.5, 1.0), UP]
P = (640, 690, 905, 1050)      # example panel
BLUE = (0.35, 0.62, 1.0)


def building(c, lit, T, cur=-1, a=1.0):
    for i in range(5):
        y0, y1 = FL[i + 1], FL[i]; k = clamp(lit - i)
        rr(c, BX0, y0 + 4, BX1 - BX0, y1 - y0 - 8, 12)
        c.set_source_rgba(*((.07, .08, .12) if k <= 0 else tuple(v * .25 for v in COLS[i])), .95 * a); c.fill_preserve()
        c.set_source_rgba(*(COLS[i] if k > 0 else (.3, .3, .36)), (.5 + .5 * k) * a); c.set_line_width(4 if i == cur else 2); c.stroke()
        for w in range(2):   # windows that light up
            wx = BX0 + 270 + w * 52; on = k > 0 and (math.sin(T * 2 + w * 1.3 + i) > -.6)
            rr(c, wx, y0 + 30, 36, 54, 6); c.set_source_rgba(*(COLS[i] if on else (.15, .16, .2)), (.8 if on else .9) * a); c.fill()
        text(c, str(i + 1), BX0 + 40, y1 - 38, 54, COLS[i] if k > 0 else MUTED, a, "anton")
        text(c, NAMES[i], BX0 + 76, y1 - 44, 34, WHITE if k > 0 else MUTED, a, "anton", "l", maxw=180)
    c.set_source_rgba(1, 1, 1, .3 * a); c.set_line_width(3); c.move_to(80, FL[0]); c.line_to(940, FL[0]); c.stroke()


def bunty(c, floor, T, walk=1.0, a=1.0, flag=0.0):
    """Bunty stands on the floor line (floor 0 = ground, 5 = roof)"""
    y = FL[min(5, int(floor))] - (FL[min(5, int(floor))] - FL[min(5, int(floor) + 1)]) * (floor % 1) if floor < 5 else FL[5]
    st = math.sin(T * 9) * walk
    P_ = {"legL": (0.35 * st, 0.1), "legR": (-0.35 * st, 0.1), "armL": (-0.4 - 0.3 * st, 0.3), "armR": (2.6 if flag else 0.4 + 0.3 * st, 0.2)}
    x = BX1 - 50
    person(c, x, y - 46, 0.56, P_, SAFF, None, 1, a)
    if flag > 0:
        c.set_source_rgba(*WHITE, a); c.set_line_width(4); c.move_to(x + 20, y - 100); c.line_to(x + 20, y - 170); c.stroke()
        c.move_to(x + 20, y - 170); c.line_to(x + 20 + 60 * eout(flag), y - 155); c.line_to(x + 20, y - 140); c.close_path(); c.set_source_rgba(*GOLD, a); c.fill()


def climb(x, frm, to):
    k = ease(clamp(x.f / .3)); return frm + (to - frm) * k


def panel(c, k, title, col):
    if k <= 0: return
    rr(c, P[0] - 20, P[1] - 70, P[2] - P[0] + 40, P[3] - P[1] + 90, 18); c.set_source_rgba(*CARD, .96 * k); c.fill_preserve()
    c.set_source_rgba(*col, .8 * k); c.set_line_width(3); c.stroke()
    text(c, title, (P[0] + P[2]) / 2, P[1] - 26, 34, col, k, "anton", maxw=300)


def zig(c, pts, k, col, w=5):
    n = len(pts) - 1; u = k * n
    c.set_source_rgba(*col, 1); c.set_line_width(w); c.set_line_cap(1); c.set_line_join(1)
    c.move_to(*pts[0])
    for i in range(1, len(pts)):
        f = clamp(u - (i - 1))
        if f <= 0: break
        c.line_to(pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * f, pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * f)
    c.stroke()


def px(u): return P[0] + u * (P[2] - P[0])
def py(v): return P[3] - v * (P[3] - P[1])


def ex_structure(x, k):
    c = x.c; pts = [(px(0), py(.15)), (px(.18), py(.5)), (px(.3), py(.3)), (px(.48), py(.7)), (px(.6), py(.5)), (px(.74), py(.85)), (px(.86), py(.4)), (px(1), py(.2))]
    zig(c, pts, k, WHITE)
    kb = x.k(x.ws("BoS"), .1); kc = x.k(x.ws("CHoCH"), .1)
    if kb > 0:
        c.set_dash([8, 6]); c.set_source_rgba(*TEAL, kb); c.set_line_width(3); c.move_to(px(.18), py(.5)); c.line_to(px(.6), py(.5)); c.stroke(); c.set_dash([])
        pill(c, "BoS", px(.36), py(.5) - 26, kb, TEAL, INK, 24, 10, False)
    if kc > 0:
        c.set_dash([8, 6]); c.set_source_rgba(*DN, kc); c.set_line_width(3); c.move_to(px(.6), py(.5)); c.line_to(px(1), py(.5)); c.stroke(); c.set_dash([])
        pill(c, "CHoCH", px(.9), py(.5) - 26, kc, DN, WHITE, 24, 10, False)


def ex_liquidity(x, k):
    c = x.c; pts = [(px(0), py(.4)), (px(.15), py(.75)), (px(.3), py(.45)), (px(.45), py(.76)), (px(.6), py(.3)), (px(.75), py(.62)), (px(.9), py(.29)), (px(1), py(.5))]
    zig(c, pts, k, WHITE)
    for i, (v, col) in enumerate(((.82, DN), (.22, DN))):
        kk = x.k(x.ws("upar" if i == 0 else "neeche"), .2)
        for j in range(6):
            kj = clamp(kk * 2 - j * .12)
            if kj > 0:
                c.arc(px(.12 + j * .14), py(v) + 4 * math.sin(x.T * 6 + j), 8 * eob(kj), 0, 2 * math.pi); c.set_source_rgba(*col, kj); c.fill()
    pill(c, "STOP LOSS JAMA", (P[0] + P[2]) / 2, py(.95), x.k(x.ws("stop"), .1), DN, WHITE, 24, 10)


def ex_ob(x, k):
    c = x.c
    data = series([(0, .6), (.5, .4), (.62, .32)], 6, 41, .02) + [(.36, .38, .22, .25)] + series([(0, .3), (.4, .75), (1, .95)], 5, 42, .02)
    candles(c, P, data, clamp(k * 1.2), 1)
    kb = x.k(x.ws("aakhri"), .2)
    if kb > 0:
        cw = (P[2] - P[0]) / len(data); xx = P[0] + 6 * cw
        rr(c, xx - 4, py(.38) - 4, (P[2] - xx) * eout(kb), py(.22) - py(.38) + 8, 6); c.set_source_rgba(*SAFF, .3); c.fill()
        c.set_source_rgba(*SAFF, 1); c.set_line_width(3); rr(c, xx - 4, py(.38) - 4, cw + 8, py(.22) - py(.38) + 8, 6); c.stroke()
        pill(c, "ORDER BLOCK", xx + 30, py(.12), kb, SAFF, INK, 24, 10, False)


def ex_fvg(x, k):
    c = x.c; data = [(.2, .3, .15, .28), (.28, .78, .26, .74), (.72, .9, .5, .86)]
    cw = (P[2] - P[0]) / 5
    candles(c, (P[0] + cw, P[1], P[2] - cw, P[3]), data, clamp(k * 1.3), 1)
    kg = x.k(x.ws("khaali"), .2)
    if kg > 0:
        g0, g1 = py(.3), py(.5)
        c.rectangle(P[0] + cw, g1, (P[2] - P[0] - cw) * eout(kg), g0 - g1); c.set_source_rgba(.75, .5, 1.0, .3 + .1 * math.sin(x.T * 5)); c.fill()
        pill(c, "FVG", P[2] - 50, (g0 + g1) / 2 + 6, kg, (.75, .5, 1.0), INK, 26, 10, False)
    kf = x.k(x.ws("bharne"), .3)
    if kf > 0:   # price comes back down into the gap
        zig(c, [(px(.82), py(.86)), (px(.92), py(.55)), (px(1), py(.7))], kf, GOLD, 4)


def ex_plan(x, k):
    c = x.c
    zig(c, [(px(0), py(.6)), (px(.15), py(.45)), (px(.3), py(.55)), (px(.45), py(.38)), (px(.6), py(.5)), (px(.78), py(.7)), (px(1), py(.82))], clamp(.3 + k), WHITE, 4)
    for nm, v0, v1, col, w in (("STOP LOSS", .2, .35, DN, "stop"), ("TARGET", .35, .85, UP, "target")):
        kk = x.k(x.ws(w), .2)
        if kk <= 0: continue
        c.rectangle(P[0] + 20, py(v1), (P[2] - P[0] - 40) * eout(kk), py(v0) - py(v1)); c.set_source_rgba(*col, .3); c.fill()
        text(c, nm, P[0] + 34, py(v1) + 34, 24, col, kk, "bold", "l")
    ke = x.k(x.ws("Entry", 1), .15)
    if ke > 0:
        c.set_source_rgba(*WHITE, ke); c.set_line_width(4); c.move_to(P[0] + 20, py(.35)); c.line_to(P[2] - 20, py(.35)); c.stroke()
        pill(c, "ENTRY", P[2] - 80, py(.35) + 4, ke, WHITE, INK, 22, 10, False)
    pill(c, "PEHLE SE TAY", (P[0] + P[2]) / 2, py(.95), x.k(x.ws("pehle"), .1), GOLD, INK, 24, 10)


EXS = [ex_structure, ex_liquidity, ex_ob, ex_fvg, ex_plan]


def stage(x, i):
    c = x.c; building(c, i + clamp(x.f / .3), x.T, i)
    bunty(c, climb(x, max(0, i - 1), i), x.T, 1 if x.f < .3 else .15)
    kp = clamp(.3 + x.k(.05, .1)); panel(c, kp, f"STAGE {i + 1}", COLS[i])
    EXS[i](x, clamp(x.f * 1.6))
    header(c, NAMES[i], clamp(.4 + x.k(0, .1)), x.T, COLS[i], 560)


def b0(x):
    c = x.c; building(c, clamp(.4 + x.f * 1.3) * 5, x.T)
    bunty(c, 0, x.T, .6)
    kk = x.k(x.ws("sahi"), .1)
    header(c, "SMC: 5 STAGE, SAHI ORDER", clamp(.6 + x.k(0, .1)), x.T, SAFF, 560)
    if kk > 0:   # a dotted path up the floors
        c.set_dash([6, 10]); c.set_source_rgba(*GOLD, kk); c.set_line_width(4)
        c.move_to(BX1 + 40, FL[0]); c.line_to(BX1 + 40, FL[0] - (FL[0] - FL[5]) * eout(kk)); c.stroke(); c.set_dash([])
        text(c, "SAAL NAHI,", 760, 820, 46, MUTED, kk, "anton"); text(c, "SAHI ORDER", 760, 880, 54, GOLD, kk, "anton")


def b1(x):
    c = x.c; building(c, 0, x.T, -1, .5); bunty(c, 0, x.T, .3, .5)
    panel(c, clamp(.4 + x.k(0, .1)), "SMART MONEY", GOLD)
    data = series([(0, .3), (.3, .45), (.5, .25), (1, .85)], 14, 51, .02)
    candles(c, P, data, clamp(.3 + x.f * 1.2), 1)
    kb = x.k(x.ws("khareedte"), .15); ks = x.k(x.ws("bechte"), .15)
    for kk, v, s, col in ((kb, .2, "BADE BUYERS", UP), (ks, .9, "BADE SELLERS", DN)):
        if kk > 0:
            r = 30 + 6 * math.sin(x.T * 5); c.arc(px(.5), py(v), r * eob(kk), 0, 2 * math.pi); c.set_source_rgba(*col, .35); c.fill()
            pill(c, s, px(.5), py(v) + 8, kk, col, INK if col == UP else WHITE, 22, 10, False)
    pill(c, "SMC = SMART MONEY CONCEPT", 540, 560, x.k(x.ws("Smart"), .1), GOLD, INK, 32, 16)


def b2(x): stage(x, 0)
def b3(x): stage(x, 1)
def b4(x): stage(x, 2)
def b5(x): stage(x, 3)
def b6(x): stage(x, 4)


def b7(x):
    c = x.c; ks = x.k(x.ws("save"), .15)
    building(c, 5, x.T, -1, 1 - .6 * ks); bunty(c, climb(x, 4, 5), x.T, 1 if x.f < .3 else 0, 1 - .6 * ks, x.k(.3, .2))
    pill(c, "PEHLI MANZIL PAKKI, PHIR UPAR", 540, 430, clamp(.4 + x.k(0, .1)), SAFF, INK, 30, 14)
    save_box(c, ks, 900, "SAVE + SHARE")
    pill(c, "SMC SEEKHNE WALE DOST KO BHEJO", 540, 1060, x.k(x.ws("bhejo"), .1), TEAL, INK, 30, 14)


EP = {"voice": {"hi": "smc5_hi"}, "cap": CAP, "icons": False, "tempo": {"hi": 1.12}, "gap": 0.22,
      "hook": {"hi": ["SMC KE 5 STAGE", "IS ORDER MEIN SEEKHO"]},
      "foot": {"hi": "Example chart, live data nahi. Sirf education ke liye, financial advice nahi."},
      "glow": {"hi": ((1.0, 0.56, 0.16), (0.16, 0.78, 0.74))}, "music": "m03_upbeat_tech.mp3",
      "layout": ["gold"] * 8, "beats": [b0, b1, b2, b3, b4, b5, b6, b7], "alive": True}

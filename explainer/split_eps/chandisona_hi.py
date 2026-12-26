"""XAU HINDI: silver saath na de to gold mein saavdhaan (remake of @learnernoorgutam DfhV80wOlZr, 11,701 shares / 43,479
likes, 622K views). Same structure: hook, 'pehle silver gira, phir gold', silver is down while gold keeps making highs,
so gold may follow silver, the entry only after a liquidity grab. The original sells it as a sure secret ('koi maai ka
laal nahi dikha sakta') with a Telegram trade: we rebuild it HONESTLY as a divergence lesson: gold and silver usually
move together (two friends tied by a rope), when gold makes a new high and silver does not, the rope tightens: a
WARNING, not a sell signal; sometimes silver catches up. What to do: no hurry for new buys, wait for confirmation
(a candle closing below support), risk 1%. Example charts, no live prices. Bunty voice (lesson)."""
import math
from split import series, candles, text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import save_box, Y
from split_eps.hikit import SAFF, TEAL, CARD, header, save_end, bar_gold

CAP = {"hi": [
 "Gold naya high bana raha hai, par silver saath nahi de raha. Ye ek chhupi warning ho sakti hai.",
 "Gold aur silver aksar saath chalte hain, jaise rassi se bandhe do dost. Ek upar, to doosra bhi upar.",
 "Par kabhi gold naya high banata hai, aur silver pichhla high bhi nahi tod paata. Ise divergence kehte hain.",
 "Rassi tight ho rahi hai. Ya silver upar aayega, ya gold ko neeche kheench lega.",
 "Par ye pakka sell signal nahi. Kai baar silver hi upar pakad leta hai.",
 "To kya karo? Naye buy mein jaldi mat karo. Confirmation ka wait karo, jaise support toot kar candle ka close.",
 "Jo kahe ye trick hamesha chalti hai, usse bacho. Har trade pe risk sirf 1 percent.",
 "Ye save karo, aur us dost ko bhejo jo sirf gold ka chart dekhta hai."]}

SILVER = (0.80, 0.84, 0.92)
RG = (110, 640, 820, 900)     # gold panel
RS = (110, 990, 820, 1250)    # silver panel
N = 24
PATH_G = [(0, .12), (.3, .55), (.45, .35), (.7, .72), (.8, .55), (1, .92)]
PATH_S = [(0, .12), (.3, .58), (.45, .36), (.7, .76), (.8, .52), (1, .64)]
G = series(PATH_G, N, 31, .02)
S_DIV = series(PATH_S, N, 32, .02)
S_SAME = series(PATH_G, N, 33, .02)
S_CATCH = S_DIV[:20] + series([(0, .58), (1, .96)], 4, 34, .02)
G_CATCH = G[:20] + series([(0, .86), (1, .98)], 4, 35, .015)
G_BRK = G[:21] + [(.86, .87, .70, .72), (.72, .74, .56, .58), (.58, .62, .50, .52)]
SUP = .74            # the support under the last swing (example)


def cx(r, i): return r[0] + (i + .5) * (r[2] - r[0]) / N


def panel(c, r, data, rev, name, col, a=1.0):
    rr(c, r[0] - 20, r[1] - 50, r[2] - r[0] + 40, r[3] - r[1] + 70, 20); c.set_source_rgba(.05, .06, .09, .7 * a); c.fill()
    candles(c, r, data, rev, a)
    text(c, name, r[0] + 4, r[1] - 14, 34, col, a, "anton", "l")


def head(c, r, data, rev):
    n = max(1, min(len(data), math.ceil(rev * len(data)))); i = n - 1
    return cx(r, i), Y(r, data[i][3])


def rope(c, p, q, tight, T):
    """rope between the two price heads; sags when loose, shakes red when tight"""
    sag = 120 * (1 - tight); sh = 6 * tight * math.sin(T * 30)
    col = (SAFF[0] * (1 - tight) + DN[0] * tight, SAFF[1] * (1 - tight) + DN[1] * tight, SAFF[2] * (1 - tight) + DN[2] * tight)
    mx = (p[0] + q[0]) / 2 + 100 + sh; my = (p[1] + q[1]) / 2 + sag * .3
    c.set_source_rgba(*col, .95); c.set_line_width(6 + 3 * tight); c.set_line_cap(1)
    c.move_to(*p); c.curve_to(mx, p[1] + sag * .2, mx, q[1] - sag * .2, *q); c.stroke()
    for pt, cl in ((p, GOLD), (q, SILVER)):
        c.arc(pt[0], pt[1], 14, 0, 2 * math.pi); c.set_source_rgba(*cl, 1); c.fill()


def highs(c, r, data, i0, i1, col, k, up, label):
    if k <= 0: return
    a, b = (cx(r, i0), Y(r, data[i0][1])), (cx(r, i1), Y(r, data[i1][1]))
    bx = a[0] + (b[0] - a[0]) * eout(k); by = a[1] + (b[1] - a[1]) * eout(k)
    c.set_source_rgba(*col, 1); c.set_line_width(5); c.move_to(*a); c.line_to(bx, by); c.stroke()
    for pt in (a, (bx, by)):
        c.arc(pt[0], pt[1], 9, 0, 2 * math.pi); c.fill()
    pill(c, label, 540, r[1] + 30, k, col, INK if col != DN else WHITE, 26, 12)


def both(x, g, s, rev, tight=0.0, a=1.0, rope_on=True):
    c = x.c
    panel(c, RG, g, rev, "GOLD", GOLD, a); panel(c, RS, s, rev, "SILVER", SILVER, a)
    if rope_on: rope(c, head(c, RG, g, rev), head(c, RS, s, rev), tight, x.T)


def b0(x):
    rev = clamp(.9 + x.f * .4); both(x, G, S_DIV, rev, clamp((rev - .8) * 5), rope_on=True)
    k = clamp((rev - .9) * 10)
    highs(x.c, RG, G, 16, 23, UP, k, True, "GOLD: NAYA HIGH")
    highs(x.c, RS, S_DIV, 16, 23, DN, k, False, "SILVER: NAHI")


def b1(x):
    rev = clamp(.25 + x.f * .55); both(x, G, S_SAME, rev, 0)
    pill(x.c, "AKSAR SAATH CHALTE HAIN", 540, 580, x.k(x.ws("saath"), .1), SAFF, INK, 30, 14)


def b2(x):
    rev = clamp(.6 + x.f * .55); both(x, G, S_DIV, rev, clamp((rev - .85) * 4))
    highs(x.c, RG, G, 16, 23, UP, x.k(x.ws("naya"), .2) * clamp((rev - .9) * 12), True, "GOLD: NAYA HIGH")
    highs(x.c, RS, S_DIV, 16, 23, DN, x.k(x.ws("silver"), .2) * clamp((rev - .9) * 12), False, "SILVER: HIGH NAHI TOOTA")
    pill(x.c, "DIVERGENCE = ALAG RASTE", 540, 580, x.k(x.ws("divergence"), .1), DN, WHITE, 30, 14)


def b3(x):
    c = x.c; both(x, G, S_DIV, 1, clamp(.7 + .3 * math.sin(x.T * 3)))
    k1 = x.k(x.ws("silver"), .15); k2 = x.k(x.ws("gold"), .15)
    if k1 > 0:
        p = head(c, RS, S_DIV, 1); c.set_source_rgba(*UP, k1); c.set_line_width(7)
        c.move_to(p[0] - 60, p[1]); c.line_to(p[0] - 60, p[1] - 110 * eout(k1)); c.stroke()
        pill(c, "YA SILVER UPAR", 360, 950, k1, UP, INK, 28, 12)
    if k2 > 0:
        p = head(c, RG, G, 1); c.set_source_rgba(*DN, k2); c.set_line_width(7)
        c.move_to(p[0] - 60, p[1]); c.line_to(p[0] - 60, p[1] + 110 * eout(k2)); c.stroke()
        pill(c, "YA GOLD NEECHE", 720, 950, k2, DN, WHITE, 28, 12)
    pill(c, "RASSI TIGHT", 540, 580, clamp(.4 + x.k(0, .1)), DN, WHITE, 30, 14)


def b4(x):
    c = x.c; kc = x.k(x.ws("Kai"), .35)
    g = G_CATCH if kc > 0 else G; s = S_CATCH if kc > 0 else S_DIV
    both(x, g, s, clamp(20 / 24 + kc * 4 / 24), (1 - kc) * .8)
    ks = x.k(0, .1)
    if ks > 0:
        sc = 1 + 1.2 * (1 - eout(ks)); c.save(); c.translate(540, 940); c.rotate(-.06); c.scale(sc, sc)
        rr(c, -330, -50, 660, 92, 14); c.set_source_rgba(.02, .02, .05, .9 * ks); c.fill_preserve(); c.set_source_rgba(*WHITE, ks); c.set_line_width(5); c.stroke()
        text(c, "PAKKA SELL SIGNAL NAHI", 0, 16, 52, WHITE, ks, "anton"); c.restore()
    pill(c, "SILVER NE PAKAD LIYA", 540, 580, kc, UP, INK, 28, 12)


def b5(x):
    c = x.c; kb = x.k(x.ws("Confirmation"), .4)
    g = G_BRK; rev = clamp(21 / 24 + kb * 3 / 24)
    panel(c, RG, g, rev, "GOLD", GOLD)
    y = Y(RG, SUP); c.set_source_rgba(*TEAL, .9); c.set_line_width(4); c.set_dash([12, 8]); c.move_to(RG[0], y); c.line_to(RG[2], y); c.stroke(); c.set_dash([])
    text(c, "SUPPORT", RG[0] + 10, y + 32, 24, TEAL, 1, "bold", "l")
    kc = x.k(x.ws("close"), .1)
    if kc > 0:
        p = (cx(RG, 22), Y(RG, g[22][3])); c.arc(p[0], p[1], 26 + 4 * math.sin(x.T * 8), 0, 2 * math.pi); c.set_source_rgba(*GOLD, kc); c.set_line_width(5); c.stroke()
    pill(c, "NAYE BUY MEIN JALDI NAHI", 540, 1010, x.k(x.ws("jaldi"), .1), SAFF, INK, 34, 16)
    pill(c, "CONFIRMATION: SUPPORT KE NEECHE CLOSE", 540, 1110, x.k(x.ws("support"), .1), TEAL, INK, 28, 14)


def b6(x):
    c = x.c; both(x, G, S_DIV, 1, .5, .25, False)
    k = clamp(.5 + x.k(0, .1))
    sc = eob(k); c.save(); c.translate(540, 820); c.scale(sc, sc)
    rr(c, -360, -60, 720, 120, 20); c.set_source_rgba(*CARD, .97); c.fill()
    text(c, "YE TRICK HAMESHA CHALTI HAI?", 0, 16, 46, WHITE, 1, "anton", maxw=640)
    kx = x.k(x.ws("bacho"), .15)
    if kx > 0:
        c.set_source_rgba(*DN, 1); c.set_line_width(10); c.move_to(-330, 0); c.line_to(-330 + 660 * eout(kx), 0); c.stroke()
    c.restore()
    pill(c, "RISK SIRF 1% PER TRADE", 540, 1010, x.k(x.ws("risk"), .1), GOLD, INK, 38, 18)


def b7(x):
    c = x.c; ka = clamp(.4 + x.k(0, .15))
    rows = [("1", "GOLD HIGH, SILVER NAHI", GOLD), ("2", "WARNING HAI, SIGNAL NAHI", WHITE), ("3", "CONFIRMATION KA WAIT", TEAL), ("4", "RISK 1% PER TRADE", SAFF)]
    for i, (n, s_, col) in enumerate(rows):
        k = clamp(ka * 1.6 - i * .15); y = 660 + i * 100
        if k <= 0: continue
        dx = 80 * (1 - eout(k))
        rr(c, 150 + dx, y - 42, 760, 84, 18); c.set_source_rgba(*CARD, .96 * k); c.fill()
        text(c, n, 210 + dx, y + 17, 48, SAFF, k, "anton")
        text(c, s_, 270 + dx, y + 16, 42, col, k, "anton", "l", maxw=600)
    save_end(c, x.k(x.ws("save"), .1), 1130)


EP = {"voice": {"hi": "chandisona_hi"}, "cap": CAP, "icons": False, "tempo": {"hi": 1.1}, "gap": 0.22,
      "hook": {"hi": ["SILVER SAATH NA DE", "TO GOLD MEIN SAAVDHAAN"]},
      "foot": {"hi": "Example chart, live data nahi. Sirf education ke liye, financial advice nahi."},
      "glow": {"hi": ((1.0, 0.78, 0.25), (0.8, 0.84, 0.92))}, "music": "m01_tense_cinematic.mp3",
      "layout": ["gold"] * 8, "beats": [b0, b1, b2, b3, b4, b5, b6, b7], "alive": True}

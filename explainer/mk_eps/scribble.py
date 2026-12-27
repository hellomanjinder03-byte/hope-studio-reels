"""STORY: why is a printed note money but your scribble isn't? (STORIES row, scout 28 Dec; reference jocular_ocular DYOAe9lxtaJ,
our own characters, wording and staging, the barista does not melt). Facts checked 28 Dec 2026:
- Federal Reserve FAQ 'How much does it cost to produce currency and coin?': 2025 currency budget, $100 note about 11.3 cents each.
- US notes carry the line 'This note is legal tender for all debts, public and private' (31 U.S.C. 5103).
- Germany 1923 hyperinflation: people carried banknotes in wheelbarrows and baskets (standard history, no numbers used).
Our own characters, no real people, no logos."""
import math, random
from mk import *
from mk_eps.cheatkid import stamp

LINES = ["A man pays for his coffee with a scribble on notebook paper. And the barista can't explain why it isn't money.",
         "Sir, that's just paper. ... So is your dollar.",
         "A hundred dollar bill costs about eleven cents to print. So why does it buy a hundred dollars of stuff?",
         "One. The law says it pays any debt. Two. The government takes it for taxes.",
         "Three. It's very hard to copy. Four, the big one. Trust. You take it because the next person will.",
         "When trust breaks, paper is just paper. In Germany in 1923, people pushed cash in wheelbarrows.",
         "Money is a promise everyone agrees to keep. Would you take the scribble? Comment YES or NO."]

COAT = hexc("#4A3A30")
CUST = {"top": COAT, "hoodie": False, "lapels": True, "shirt": hexc("#C9C2B0"), "hair": "short", "hair_col": hexc("#2A2026")}
BAR = {"top": hexc("#3E5E34"), "hoodie": False, "shirt": PAPER, "hair": "messy", "hair_col": hexc("#5A3A22")}
TOPS = [HOOD, hexc("#6B4E2E"), hexc("#5E7FA8"), hexc("#7A3A44"), hexc("#4A4A58")]


def cam(c, lt, d, z0=1.0, z1=1.07, cx=540, cy=900):
    k = ease(lt / max(d, 0.1)); z = lerp(z0, z1, k); c.translate(cx, cy); c.scale(z, z); c.translate(-cx, -cy)


def blink(g, o=0): return 1.0 if (g + o) % 2.6 < 0.1 else 0


def customer(c, x, y, s, P, g, a=1.0):
    """our man in a long coat and a wide hat"""
    c.save(); c.translate(x, y); c.scale(s, s)          # coat tails under the torso
    c.move_to(-66, -200); c.line_to(-80, -70); c.line_to(80, -70); c.line_to(66, -200); c.close_path()
    c.set_source_rgba(*lerp3(COAT, BASE, 0.2), a); c.fill()
    c.set_source_rgba(*BASE, 0.4 * a); c.set_line_width(3); c.move_to(0, -200); c.line_to(0, -70); c.stroke()
    c.restore()
    person(c, x, y, s, dict(CUST, **P), a)
    hx = x + P.get("look", 0) * 6 * s; hy = y - 492 * s
    c.save(); c.translate(hx, hy - 34 * s); c.scale(s, s); c.rotate(-0.05)
    c.save(); c.scale(1, 0.2); c.arc(0, 0, 92, 0, 6.2832); c.set_source_rgba(*hexc("#1E1A1C"), a); c.fill(); c.restore()
    rrect(c, -50, -58, 100, 58, 20); c.set_source_rgba(*hexc("#24202A"), a); c.fill()
    c.set_source_rgba(*GOLD, 0.8 * a); c.rectangle(-50, -16, 100, 9); c.fill()
    c.restore()


def barista(c, x, y, s, P, g, a=1.0):
    person(c, x, y, s, dict(BAR, **P), a)
    c.save(); c.translate(x, y); c.scale(s, s)          # apron
    rrect(c, -46, -372, 92, 200, 14); c.set_source_rgba(*hexc("#2A2420"), a); c.fill()
    c.set_source_rgba(*GOLD, 0.6 * a); c.set_line_width(3); c.move_to(-46, -300); c.line_to(46, -300); c.stroke()
    c.restore()


def page(c, x, y, s, rot, a=1.0):
    """torn notebook page with a scribble that looks like a bill"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.move_to(-120, -80)
    for k in range(13): c.line_to(-120 + k * 20, -80 - (6 if k % 2 else 0))
    c.line_to(120, 80); c.line_to(-120, 80); c.close_path(); c.set_source_rgba(*hexc("#E9E4D2"), a); c.fill()
    c.set_source_rgba(*hexc("#8FA6D8"), 0.6 * a); c.set_line_width(2)
    for k in range(6): c.move_to(-120, -54 + k * 26); c.line_to(120, -54 + k * 26); c.stroke()
    c.set_source_rgba(*RED, 0.5 * a); c.move_to(-92, -80); c.line_to(-92, 80); c.stroke()
    c.set_source_rgba(*hexc("#2B3A66"), a); c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND)
    rrect(c, -70, -42, 160, 86, 10); c.stroke()
    c.move_to(18, -20); c.curve_to(-14, -28, -14, 2, 12, 2); c.curve_to(40, 6, 34, 34, 0, 24); c.stroke()
    c.move_to(12, -36); c.line_to(10, 40); c.stroke()
    c.move_to(-58, -28); c.curve_to(-50, -36, -44, -20, -36, -28); c.stroke()
    c.move_to(50, 28); c.curve_to(58, 20, 64, 36, 74, 26); c.stroke()
    c.restore()


def bigbill(c, x, y, s, rot=0.0, a=1.0, grey=0.0, val="100"):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    base = lerp3(hexc("#7FA86A"), hexc("#7C7C78"), grey); ink = lerp3(hexc("#3E5E34"), hexc("#4A4A48"), grey)
    rrect(c, -200, -90, 400, 180, 12); c.set_source_rgba(*base, a); c.fill_preserve(); c.set_source_rgba(*ink, a); c.set_line_width(5); c.stroke()
    rrect(c, -180, -72, 360, 144, 8); c.set_source_rgba(*ink, 0.6 * a); c.set_line_width(3); c.stroke()
    c.save(); c.scale(0.8, 1); c.arc(0, 0, 58, 0, 6.2832); c.restore(); c.set_source_rgba(*lerp3(ink, base, 0.5), a); c.fill()
    text(c, val, -140, -30, 40, lerp3(hexc("#E9F2DC"), PAPER, grey), a)
    text(c, val, 140, 62, 40, lerp3(hexc("#E9F2DC"), PAPER, grey), a)
    text(c, "$", 0, 22, 64, lerp3(hexc("#E9F2DC"), PAPER, grey), a)
    c.restore()


def cafe(c, g, dim=1.0):
    vgrad(c, 0, 0, W, H, hexc("#1E1A22"), BASE)
    window(c, 560, 360, 420, 420, g, 0.7 * dim)
    # menu board
    rrect(c, 30, 505, 200, 190, 16); c.set_source_rgba(*hexc("#1A1E1A"), dim); c.fill_preserve(); c.set_source_rgba(*BRONZE, dim); c.set_line_width(8); c.stroke()
    text(c, "MENU", 130, 552, 32, GOLD, dim)
    for k, (n, p) in enumerate([("COFFEE", "$4"), ("TEA", "$3"), ("CAKE", "$5")]):
        text(c, n, 50, 598 + k * 34, 21, PAPER, 0.8 * dim, BODY, True, align="l"); text(c, p, 210, 598 + k * 34, 21, GOLD, 0.8 * dim, BODY, True, align="r")
    for lx in (330, 760):   # pendant lamps
        c.set_source_rgba(*BRONZE, dim); c.set_line_width(3); c.move_to(lx, 190); c.line_to(lx, 300); c.stroke()
        c.move_to(lx - 40, 330); c.line_to(lx + 40, 330); c.line_to(lx + 20, 296); c.line_to(lx - 20, 296); c.close_path(); c.set_source_rgba(*GOLD, dim); c.fill()
        glow(c, lx, 340, 200 + 6 * math.sin(g * 3 + lx), GOLD, 0.25 * dim)
    floor(c, 1250, hexc("#17141A"))


def counter(c, x0=380, x1=1080, top=1010, a=1.0):
    rrect(c, x0, top, x1 - x0, 34, 8); c.set_source_rgba(*hexc("#6A4E34"), a); c.fill()
    vgrad(c, x0 + 16, top + 34, x1 - x0 - 16, 1250 - top - 34, hexc("#3E2E22"), hexc("#21180F"))
    c.set_source_rgba(*GOLD, 0.3 * a); c.rectangle(x0, top, x1 - x0, 3); c.fill()


def register(c, x, y, lt, bad, a=1.0):
    rrect(c, x - 80, y - 110, 160, 110, 12); c.set_source_rgba(*hexc("#2A2C34"), a); c.fill()
    rrect(c, x - 64, y - 96, 128, 50, 8); c.set_source_rgba(*(lerp3(hexc("#0E1A10"), WINE, bad)), a); c.fill()
    if bad > 0.5 and math.sin(lt * 14) > -0.3: text(c, "???", x, y - 56, 34, RED, a)
    elif bad <= 0.5: text(c, "$4.00", x, y - 56, 30, LIME, a, BODY, True)


def cup(c, x, y, s, a=1.0, g=0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-34, -80); c.line_to(34, -80); c.line_to(26, 0); c.line_to(-26, 0); c.close_path(); c.set_source_rgba(*PAPER, a); c.fill()
    c.set_source_rgba(*BRONZE, a); c.rectangle(-31, -56, 62, 22); c.fill()
    rrect(c, -38, -92, 76, 14, 5); c.set_source_rgba(*hexc("#3A2A22"), a); c.fill()
    for k in (-10, 10):
        c.set_source_rgba(*PAPER, 0.3 * a); c.set_line_width(4); c.move_to(k, -100)
        c.curve_to(k + 10 * math.sin(g * 3), -120, k - 10, -134, k + 6 * math.sin(g * 4), -150); c.stroke()
    c.restore()


def qmark(c, x, y, lt, t0, s=1.0):
    if lt < t0: return
    k = back(seg(lt, t0, t0 + 0.3)); a = clamp(seg(lt, t0, t0 + 0.2))
    c.save(); c.translate(x, y + 6 * math.sin(lt * 5 + x)); c.scale(max(k, 0.02) * s, max(k, 0.02) * s)
    glow(c, 0, -30, 80, GOLD, 0.3 * a); text(c, "?", 0, 0, 110, GOLD, a); c.restore()


def bubble(c, x, y, w, s, lt, t0, col=PAPER, tail=-1, ink=BASE, size=44):
    if lt < t0: return
    k = back(seg(lt, t0, t0 + 0.35)); a = clamp(seg(lt, t0, t0 + 0.2))
    c.save(); c.translate(x, y); c.scale(max(k, 0.02), max(k, 0.02))
    rrect(c, -w / 2, -60, w, 120, 40); c.set_source_rgba(*col, a); c.fill()
    c.move_to(tail * 40, 55); c.line_to(tail * 90, 110); c.line_to(tail * 90 - tail * -30, 55); c.close_path(); c.fill()
    text(c, s, 0, 18, size, ink, a)
    c.restore()


def tick(c, x, y, ok, k, a=1.0):
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(max(back(k), 0.02), max(back(k), 0.02))
    c.arc(0, 0, 32, 0, 6.2832); c.set_source_rgba(*(LIME if ok else RED), a); c.fill()
    c.set_source_rgba(*BASE, a); c.set_line_width(8); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if ok: c.move_to(-14, 0); c.line_to(-3, 12); c.line_to(15, -12); c.stroke()
    else: c.move_to(-12, -12); c.line_to(12, 12); c.move_to(12, -12); c.line_to(-12, 12); c.stroke()
    c.restore()


ROWS = ["THE LAW: PAYS ANY DEBT", "TAXES ARE PAID IN IT", "HARD TO COPY", "TRUST"]


def table(c, lt, shown, y0=470, hi=-1, a=1.0):
    """why it works: DOLLAR vs SCRIBBLE, rows land at times shown[i] (lt seconds)"""
    k = eout(seg(lt, 0, 0.3)) * a
    text(c, "DOLLAR", 760, y0 - 22, 24, LIME, k, BODY, True, track=1)
    text(c, "SCRIBBLE", 920, y0 - 22, 24, RED, k, BODY, True, track=1)
    for i, t0 in enumerate(shown):
        if t0 is None or lt < t0: continue
        kk = eout(seg(lt, t0, t0 + 0.35)); y = y0 + i * 118
        on = (i == hi)
        rrect(c, 70 + 40 * (1 - kk), y, 940, 96, 22)
        c.set_source_rgba(*(NAVY if on else NIGHT), 0.95 * kk * a); c.fill_preserve(); c.set_source_rgba(*(GOLD if on else PAPER), (0.8 if on else 0.2) * kk * a); c.set_line_width(3); c.stroke()
        text(c, str(i + 1), 120, y + 68, 58, GOLD, kk * a)
        text(c, ROWS[i], 170, y + 62, 34 if i < 3 else 44, PAPER if i < 3 else GOLD, kk * a, BODY if i < 3 else HEAD, i < 3, align="l")
        tick(c, 760, y + 48, True, seg(lt, t0 + 0.3, t0 + 0.6), a)
        tick(c, 920, y + 48, False, seg(lt, t0 + 0.5, t0 + 0.8), a)


# ---------------- scenes ----------------
def s0(c, lt, d, g):
    # HOOK: the page slaps down on the counter (punch), register flashes ???, the cup slides back, question marks pop around the barista
    tS = 0.35
    z = punch(lt, (tS, 1.0, 3.3), 0.07); sx, sy = shake(lt, tS, tS + 0.35, 12)
    c.save(); apply_punch(c, z, 540, 1000, sx, sy)
    c.save(); cam(c, lt, d, 1.0, 1.08, 540, 1050)
    cafe(c, g)
    lean = 0.08 * ease(seg(lt, 1.6, 2.2)) + 0.03 * math.sin(g * 2) * (lt > 2.2)
    barista(c, 790, 1180, 1.0, {"arm_r": -1.2 + 0.3 * math.sin(g * 3) * (lt > 3), "fore_r": -1.6, "arm_l": 0.9, "fore_l": 1.4, "look": -0.5,
                                "smile": -0.6, "blink": blink(g), "lean": -lean}, g)
    counter(c)
    register(c, 880, 1010, lt, clamp(seg(lt, 0.9, 1.0)))
    cx_ = lerp(560, 690, ease(seg(lt, 1.3, 1.8)))
    cup(c, cx_, 1010, 0.9, 1, g)
    # queue tapping feet behind him
    for j in range(3):
        bob = 8 * abs(math.sin(g * 4 + j)) * (lt > 2)
        person(c, 60 + j * 120 - 60, 1290 - bob, 0.55, {"top": TOPS[j + 1], "hoodie": j % 2 == 0, "hair": ["slick", "messy", "short"][j],
                                                         "arm_r": 0.3, "fore_r": 1.4, "look": 0.6, "blink": blink(g, j), "smile": -0.3}, 0.7)
    slap = ease(seg(lt, 0.05, tS))
    customer(c, 300, 1300, 1.12, {"arm_r": lerp(0.4, -1.4, slap), "fore_r": lerp(0.0, -0.3, slap), "look": 0.6, "smile": 0.6, "blink": blink(g, 1)}, g)
    py = lerp(860, 1000, slap)
    page(c, 520, py, 0.55, lerp(-0.4, -0.08, slap))
    c.restore()
    qmark(c, 670, 610, lt, 3.0); qmark(c, 930, 600, lt, 3.4, 0.8); qmark(c, 800, 590, lt, 3.8, 1.0)
    c.restore()
    headline(c, "HE PAID WITH", "A SCRIBBLE", GOLD, lt)
    if lt > 1.0:
        k = eout(seg(lt, 1.0, 1.3)); tag(c, "PAYMENT: 1 NOTEBOOK PAGE", 540, 470, PAPER, k)
    flash(c, lt, tS, PAPER, 0.25); flash(c, lt, 0.95, RED, 0.15)


def s1(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.05, 1.12, 540, 1000)
    cafe(c, g, 0.6)
    barista(c, 760, 1180, 1.0, {"arm_r": -0.4, "fore_r": -2.0, "arm_l": 0.6, "fore_l": 0.4, "look": -0.6, "smile": -0.4, "blink": blink(g)}, g)
    counter(c)
    lift = ease(seg(lt, 1.6, 1.9))
    customer(c, 300, 1300, 1.12, {"arm_r": lerp(0.3, -2.1, lift), "fore_r": lerp(0.0, -0.4, lift), "look": 0.6, "smile": 0.7, "blink": blink(g, 1)}, g)
    page(c, 560, 1000, 0.55, -0.08)
    if lift > 0:
        bill(c, 330 + 40 * lift, 660 - 20 * math.sin(g * 3), 0.1 * math.sin(g * 4), 1.3, lift)
    c.restore()
    bubble(c, 640, 380, 600, "SIR, THAT'S JUST PAPER.", lt, 0.05, PAPER, 1)
    bubble(c, 420, 540, 540, "SO IS YOUR DOLLAR.", lt, 1.6, GOLD, -1)


def s2(c, lt, d, g):
    # the $100 bill rolls out of a press; COST 11 CENTS vs BUYS $100 of stuff
    vgrad(c, 0, 0, W, H, hexc("#141420"), BASE)
    window(c, 90, 330, 900, 880, g, 0.3); c.set_source_rgba(*BASE, 0.62); c.paint()
    spotlight(c, 540, 0, 1250, 180, 760, g, 0.12, PAPER)
    c.save(); cam(c, lt, d, 1.0, 1.06, 540, 800)
    # press rollers
    for k, ry in enumerate((520, 640)):
        rrect(c, 230, ry - 50, 620, 100, 50); c.set_source_rgba(*hexc("#4A4E5A"), 1); c.fill()
        for q in range(8):
            xx = 250 + ((q * 80 + lt * 300 * (1 if k else -1)) % 600)
            c.set_source_rgba(*PAPER, 0.15); c.rectangle(xx, ry - 46, 6, 92); c.fill()
    out = eout(seg(lt, 0.1, 1.0))
    bigbill(c, 540, lerp(580, 850, out), 1.1, 0.03 * math.sin(g * 2), clamp(out * 3))
    c.restore()
    if lt > 1.0:
        k = back(seg(lt, 1.0, 1.4)); a = clamp(seg(lt, 1.0, 1.25))
        c.save(); c.translate(320, 1090); c.scale(max(k, 0.02) * 0.8, max(k, 0.02) * 0.8)
        card(c, -220, -95, 440, 190, "11 CENTS", "COST TO PRINT", SAGE, a, 90, PAPER); c.restore()
    if lt > 2.9:
        k = back(seg(lt, 2.9, 3.3)); a = clamp(seg(lt, 2.9, 3.15))
        c.save(); c.translate(760, 1090); c.scale(max(k, 0.02) * 0.8, max(k, 0.02) * 0.8)
        card(c, -220, -95, 440, 190, "$100", "WHAT IT BUYS", GOLD, a, 100); c.restore()
    if lt > 3.6:
        qmark(c, 540, 440, lt, 3.6, 1.2)
    tag(c, "FAR MORE THAN IT COSTS" if lt > 4.3 else "WHY?", 540, 260, GOLD if lt > 4.3 else PAPER, eout(seg(lt, 0.2, 0.5)) if lt < 4.3 else eout(seg(lt, 4.3, 4.6)))


def s3(c, lt, d, g):
    vgrad(c, 0, 0, W, H, hexc("#141420"), BASE)
    window(c, 90, 330, 900, 880, g, 0.25); c.set_source_rgba(*BASE, 0.66); c.paint()
    headline(c, None, "WHY IT WORKS", GOLD, lt, y=190)
    hi = 0 if lt < 2.6 else 1
    table(c, lt, [0.2, 2.6, None, None], hi=hi)
    # a gavel slams for the law, a coin stream flows into a tax building for taxes
    if lt < 2.6:
        sw = clamp(seg(lt, 0.5, 0.75)); ang = lerp(-0.9, 0.15, eout(sw)) + 0.05 * math.sin(g * 4)
        c.save(); c.translate(540, 1150); rrect(c, -150, 20, 300, 40, 10); c.set_source_rgb(*hexc("#5A4330")); c.fill()
        c.translate(120, -40); c.rotate(ang)
        c.set_source_rgb(*hexc("#7A5838")); c.rectangle(-150, -10, 160, 20); c.fill()
        rrect(c, -200, -40, 90, 80, 14); c.set_source_rgb(*hexc("#8A6440")); c.fill(); c.restore()
        if lt > 0.75: rings(c, 450, 1170, lt, 0.75, 1.3, GOLD)
        stamp(c, "LEGAL TENDER", 540, 1000, lt, 0.8, GOLD, -0.08, 66)
    else:
        u = lt - 2.6
        c.save(); c.translate(540, 1200)
        c.move_to(-170, -180); c.line_to(0, -250); c.line_to(170, -180); c.close_path(); c.set_source_rgba(*PAPER, 0.9); c.fill()
        for q in range(5): c.rectangle(-140 + q * 64, -170, 26, 150); c.fill()
        c.rectangle(-180, -20, 360, 24); c.fill()
        c.restore()
        text(c, "TAX OFFICE", 540, 1260 - 300, 26, BASE, 1, BODY, True, track=2)
        for i in range(10):
            p_ = ((u * 0.9 + i * 0.1) % 1)
            x = lerp(120 if i % 2 else 960, 540, p_); y = 1000 + 50 * math.sin(p_ * math.pi) - 120 * p_
            coin(c, x, y + 60, u * 6 + i, 0.9, clamp((1 - p_) * 4) * clamp(u * 3))


def s4(c, lt, d, g):
    vgrad(c, 0, 0, W, H, hexc("#141420"), BASE)
    window(c, 90, 330, 900, 880, g, 0.25); c.set_source_rgba(*BASE, 0.66); c.paint()
    headline(c, None, "WHY IT WORKS", GOLD, 9, y=190)
    tT = 2.9
    hi = 2 if lt < tT else 3
    table(c, lt + 9, [0, 0, 9.1, 9 + tT], y0=390, hi=hi)
    if lt < tT:
        # the scribble copies itself again and again; the real note has a glowing security strip
        bigbill(c, 300, 1060, 0.7, -0.05, 1)
        sweep = (lt * 0.8) % 1
        c.save(); c.translate(300, 1060); c.rotate(-0.05); c.rectangle(-140, -63, 280, 126); c.clip()
        c.set_source_rgba(*GOLD, 0.7); c.rectangle(-140 + 280 * sweep, -63, 10, 126); c.fill(); c.restore()
        text(c, "SECURITY STRIP", 300, 1170, 26, GOLD, 1, BODY, True, track=2)
        n = int(lerp(1, 9, ease(seg(lt, 0.8, 2.6))))
        for i in range(n):
            page(c, 760 + (i % 3) * 60 - 60 + 6 * math.sin(g * 3 + i), 980 + (i // 3) * 60 + 4 * math.cos(g * 2 + i), 0.45, -0.2 + 0.15 * i)
        text(c, "COPIED x{}".format(n), 760, 1210, 34, RED, 1, BODY, True)
    else:
        u = lt - tT
        # trust: one note hops from hand to hand along a line of people
        k = eout(seg(u, 0, 0.4))
        xs = [150, 400, 650, 900]
        for j, x in enumerate(xs):
            person(c, x, 1240, 0.5, {"top": TOPS[j], "hoodie": j % 2 == 0, "hair": ["messy", "slick", "short", "messy"][j], "arm_r": -1.2, "fore_r": -0.6,
                                     "arm_l": 1.2, "fore_l": 0.6, "smile": 0.7, "blink": blink(g, j), "look": 0.5}, k)
        hop = (u * 0.9) % 3
        i0 = int(hop); f = hop - i0
        bx = lerp(xs[i0] + 60, xs[i0 + 1] - 60, ease(f)); by = 1050 - 110 * math.sin(math.pi * ease(f))
        bill(c, bx, by, 0.2 * math.sin(g * 5), 0.9, k)
        if u > 1.2:
            kk = back(seg(u, 1.2, 1.6)); a = clamp(seg(u, 1.2, 1.4))
            c.save(); c.translate(540, 870); c.scale(max(kk, 0.02), max(kk, 0.02))
            text(c, "THE NEXT PERSON WILL TAKE IT", 0, 30, 34, PAPER, a, BODY, True); c.restore()


def s5(c, lt, d, g):
    # trust breaks: the note cracks and goes grey; GERMANY 1923, a wheelbarrow of cash rolls across
    vgrad(c, 0, 0, W, H, hexc("#151318"), BASE)
    window(c, 90, 330, 900, 700, g, 0.2); c.set_source_rgba(*BASE, 0.6); c.paint()
    grey = ease(seg(lt, 0.6, 1.6))
    tB = 2.6
    a1 = 1 - ease(seg(lt, tB - 0.2, tB + 0.2))
    if a1 > 0:
        bigbill(c, 540, 760, 1.5, -0.04, a1, grey)
        cr = eout(seg(lt, 0.2, 0.8))
        if cr > 0:
            pts = [(330, 640), (420, 700), (470, 680), (540, 770), (600, 740), (680, 820), (760, 800)]
            n = max(2, int(len(pts) * cr))
            c.set_source_rgba(*RED, a1); c.set_line_width(7); c.move_to(*pts[0])
            for p in pts[1:n]: c.line_to(*p)
            c.stroke()
        if lt > 1.0:
            k = back(seg(lt, 1.0, 1.4)); tag(c, "JUST PAPER", 540, 980, RED, clamp(seg(lt, 1.0, 1.2)) * a1)
    else:
        u = lt - tB
        k = eout(seg(u, 0, 0.4))
        tag(c, "GERMANY · 1923", 540, 300, GOLD, k)
        floor(c, 1210, hexc("#18161C"))
        x = lerp(1250, -250, u / (d - tB + 1.2))
        wob = 5 * math.sin(g * 12)
        c.save(); c.translate(x, 1166)
        # wheelbarrow + bundles
        c.set_source_rgba(*hexc("#5A4330"), 1); c.set_line_width(10); c.move_to(110, -60); c.line_to(262, -170); c.stroke()
        c.move_to(-180, -100); c.line_to(180, -100); c.line_to(140, -10); c.line_to(-150, -10); c.close_path(); c.set_source_rgba(*hexc("#6A6E78"), 1); c.fill()
        c.save(); c.translate(-100, 0); c.rotate(-g * 6); c.arc(0, 0, 44, 0, 6.2832); c.set_source_rgba(*BASE, 1); c.fill()
        c.set_source_rgba(*SAGE, 1); c.set_line_width(5)
        for q in range(4): c.move_to(0, 0); c.line_to(40 * math.cos(q * 1.57), 40 * math.sin(q * 1.57)); c.stroke()
        c.restore()
        r = random.Random(3)
        for q in range(26):
            bx = r.uniform(-160, 150); by = -110 - (q // 6) * 34 - r.uniform(0, 14)
            c.save(); c.translate(bx, by + wob * 0.3); c.rotate(r.uniform(-0.3, 0.3))
            rrect(c, -40, -16, 80, 32, 4); c.set_source_rgba(*lerp3(hexc("#9A9A90"), hexc("#7FA86A"), 0.25), 1); c.fill()
            c.set_source_rgba(*PAPER, 0.8); c.rectangle(-6, -16, 12, 32); c.fill(); c.restore()
        c.restore()
        person(c, x + 340, 1215, 0.75, {"top": hexc("#4A4A58"), "hoodie": False, "hair": "short", "arm_r": -1.0 + 0.05 * math.sin(g * 10), "fore_r": -0.3,
                                        "arm_l": -1.0, "fore_l": -0.3, "look": -0.8, "lean": -0.15, "smile": -0.6, "blink": blink(g)})
        if u > 1.0:
            kk = eout(seg(u, 1.0, 1.4)); text(c, "CASH IN WHEELBARROWS", 540, 520, 72, PAPER, kk)
            text(c, "BECAUSE IT BOUGHT ALMOST NOTHING", 540, 580, 30, SAGE, kk, BODY, True, track=2)


def s6(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.08, 1.0, 540, 1000)
    cafe(c, g, 0.7)
    barista(c, 790, 1180, 1.0, {"arm_r": -0.3, "fore_r": 0.3, "arm_l": 0.3, "fore_l": -0.3, "look": -0.5, "smile": 0.5, "blink": blink(g)}, g)
    counter(c)
    gl = 0.3 + 0.2 * math.sin(g * 3)
    glow(c, 560, 990, 200, GOLD, gl)
    page(c, 560, 1000, 0.55, -0.08)
    customer(c, 300, 1300, 1.12, {"arm_r": 0.3, "fore_r": 0.2, "look": 0.6, "smile": 0.8, "blink": blink(g, 1)}, g)
    c.restore()
    headline(c, "MONEY IS A PROMISE", "WE ALL KEEP", GOLD, lt)
    bob = 10 * math.sin(g * 4)
    from mk_eps.millioneach import pill
    pill(c, "YES", lt, 2.7, 520 + bob, LIME, 260, 360, BASE, 64)
    pill(c, "NO", lt, 3.0, 520 - bob, RED, 260, 720, PAPER, 64)
    pill(c, "COMMENT + SHARE", lt, 3.9, 1110, GOLD, 640)


def sfx(starts, durs):
    out = [(s - 0.22, "whoosh", -24) for s in starts[1:]]
    out += [(starts[0] + 0.35, "stomp", -18), (starts[0] + 0.95, "register", -24), (starts[3] + 0.75, "stomp", -22),
            (starts[3] + 0.8, "chest", -26), (starts[5] + 0.2, "crack", -20), (starts[4] + 2.9, "coin", -24)]
    return out


EP = {"voice": "scribble", "lines": LINES, "tempo": 1.05, "lead": 0.25, "gap": 0.2, "tail": 1.2,
      "scenes": [s0, s1, s2, s3, s4, s5, s6], "music": "m01_tense_cinematic.mp3", "music_vol": 0.15, "sfx": sfx,
      "keys": ("scribble", "money", "paper", "dollar", "cents", "law", "debt", "taxes", "copy", "trust", "breaks", "1923", "promise", "yes", "no")}

"""WHAT IF you only ever paid the minimum on your credit card. Our own maths, worked month by month (22 Dec 2026):
$5,000 owed at 22% a year (1.8333% a month). Minimum = that month's interest + 1% of the balance, never below $25 (a common US formula).
First minimum: 91.67 interest + 50.00 = $141.67. Paid off after 230 months = 19 years 2 months. Total paid $13,100, interest $8,100.
Fixed $200 a month instead: 34 months (under 3 years), total paid $6,750, interest $1,750.
22% sits inside the US card averages checked 22 Dec 2026: Bankrate 19.77% (2 Dec 2026), LendingTree 24.00% for new offers (Dec 2026).
Voice: Liam (minpay_*.mp3 raw, minpay2_* = the same takes with long pauses trimmed). No real people, no logos."""
import math, random
from mk import *
from mk_eps.trillion import cam, room

LINES = ["What if you only ever paid the minimum on your credit card?",
         "Say you owe 5,000 dollars, at 22 percent a year. That's normal for a card.",
         "The minimum payment is about 142 dollars. Easy, right?",
         "Here's the trap. Most of that is interest. Your debt barely moves.",
         "And as you owe less, the minimum shrinks too. So it drags on... and on.",
         "Paying only the minimum takes over 19 years. You pay back about 13,100 dollars. 8,100 of it is interest.",
         "Pay a fixed 200 a month instead, and you're free in under 3 years, with about 1,750 in interest.",
         "Same debt. Very different life. Send this to a friend with a credit card."]

R = 0.22 / 12


def schedule(fixed=None):
    b, out = 5000.0, [(5000.0, 0.0, 0.0)]          # (balance, payment, interest paid so far)
    ip = 0.0
    while b > 0.005:
        i = b * R; p = fixed if fixed else max(25, i + 0.01 * b); p = min(p, b + i)
        b = b + i - p; ip += i; out.append((max(b, 0), p, ip))
    return out


MIN = schedule()          # 231 points, 230 months
FIX = schedule(200)       # 35 points, 34 months
VIOLET = hexc("#3A3F6E")


def ccard(c, x, y, s=1.0, a=1.0, rot=0.0, col=None, label="5,000"):
    """our own plain credit card (no brand): chip, number dots, balance"""
    col = col or hexc("#2B3A66")
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    glow(c, 0, 0, 260, GOLD, 0.12 * a)
    rrect(c, -170, -105, 340, 210, 22)
    g = cairo.LinearGradient(-170, -105, 170, 105); g.add_color_stop_rgba(0, *lerp3(col, PAPER, 0.15), a); g.add_color_stop_rgba(1, *lerp3(col, BASE, 0.4), a)
    c.set_source(g); c.fill_preserve(); c.set_source_rgba(*PAPER, 0.35 * a); c.set_line_width(2); c.stroke()
    rrect(c, -130, -50, 56, 42, 8); c.set_source_rgba(*GOLD, a); c.fill()
    c.set_source_rgba(*BRONZE, a); c.set_line_width(2)
    for k in (-36, -22): c.move_to(-130, k); c.line_to(-74, k); c.stroke()
    for gi in range(4):
        for k in range(4):
            c.arc(-120 + gi * 66 + k * 13, 30, 4, 0, 6.2832); c.set_source_rgba(*PAPER, 0.8 * a); c.fill()
    text(c, "CREDIT", 120, -60, 26, PAPER, 0.8 * a, BODY, True, align="r", track=2)
    if label: text(c, "OWED  $" + label, 120, 82, 24, GOLD, a, BODY, True, align="r", track=1.5)
    c.restore()


def backdrop(c, g, dim=0.35, tint="#141420"):
    vgrad(c, 0, 0, W, H, hexc(tint), BASE)
    window(c, 90, 330, 900, 900, g, dim); c.set_source_rgba(*BASE, 0.6); c.paint()
    spotlight(c, 540, 0, 1240, 160, 680, g, 0.12)


def pop(c, lt, t0, x, y, draw, dur=0.4):
    if lt < t0: return
    k = back(seg(lt, t0, t0 + dur)); a = clamp(seg(lt, t0, t0 + dur * 0.6))
    c.save(); c.translate(x, y); c.scale(max(k, 0.02), max(k, 0.02)); draw(c, a); c.restore()


def btn(c, x, y, w, label, col, a=1.0, press=0.0, ink=None):
    s = 1 - 0.08 * press
    c.save(); c.translate(x, y); c.scale(s, s)
    glow(c, 0, 0, w * 0.8, col, (0.15 + 0.25 * press) * a)
    rrect(c, -w / 2, -48, w, 96, 48); c.set_source_rgba(*col, a); c.fill()
    text(c, label, 0, 16, 44, ink or BASE, a)
    c.restore()


# ---------------- scenes ----------------
def s0(c, lt, d, g):
    # HOOK: card spins in and slams (0.45), MIN PAY taps every 0.4 s with a coin flying off, years flip fast in red at the end
    tS = 0.45; taps = [0.8 + 0.4 * k for k in range(5)]
    z = punch(lt, [tS] + taps[::2], 0.06); sx, sy = shake(lt, tS, tS + 0.35, 12)
    c.save(); apply_punch(c, z, 540, 900, sx, sy)
    backdrop(c, g, 0.4, "#1C1219")
    k = eout(seg(lt, 0, tS)); spin = (1 - k) * 7
    ccard(c, 540, lerp(1000, 720, k), lerp(0.95, 1.35, k), 1, -0.06 - 0.5 * (1 - k) + 0.02 * math.sin(g * 2))
    c.restore()
    headline(c, "WHAT IF YOU ONLY", "PAID THE MINIMUM?", RED, lt + 0.6)
    press = max([math.sin(math.pi * seg(lt, t, t + 0.18)) for t in taps] + [0])
    if lt > 0.6:
        ka = eout(seg(lt, 0.6, 0.85))
        btn(c, 540, 1110 + 40 * (1 - ka), 520, "PAY MINIMUM", GOLD, ka, press)
        for i, t in enumerate(taps):
            u = lt - t
            if 0 < u < 1.0: coin(c, 540 + (i - 2) * 90 + 200 * u * (1 if i % 2 else -1), 1040 - 600 * u + 700 * u * u, u * 12, 1.0, clamp(1 - u))
            rings(c, 540, 1110, lt, t, t + 0.4, GOLD)
    if lt > d - 1.0:
        u = seg(lt, d - 1.0, d - 0.1); yr = int(lerp(1, 19, u))
        def dr(c, a): card(c, -170, -70, 340, 140, f"YEAR {yr}", "STILL PAYING", RED, a, 70)
        pop(c, lt, d - 1.0, 540, 960, dr, 0.25)
    flash(c, lt, tS, RED, 0.2)


def s1(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.06, 540, 1000)
    room(c, g, 0.7)
    spotlight(c, 300, 0, 1290, 140, 480, g, 0.18)
    person(c, 300, 1290, 1.2, {"phone": False, "arm_r": -1.2 + 0.1 * math.sin(g * 3), "fore_r": 0.9, "arm_l": 0.2, "fore_l": -0.3,
                               "look": 0.5, "smile": lerp(0.4, -0.3, seg(lt, 1.8, 2.4)), "blink": 1.0 if (g % 2.4) < 0.1 else 0})
    ccard(c, 420, 760, 0.5, 1, -0.25 + 0.05 * math.sin(g * 2.5), label=None)
    c.restore()
    def owed(c, a): card(c, -200, -95, 400, 190, "$5,000", "YOU OWE", RED, a, 104)
    pop(c, lt, 0.5, 745, 520, owed)
    def rate(c, a): card(c, -200, -95, 400, 190, "22%", "A YEAR", GOLD, a, 104)
    pop(c, lt, 1.8, 745, 780, rate)
    if lt > 2.9:
        k = eout(seg(lt, 2.9, 3.3)); tag(c, "US CARD AVERAGES: ABOUT 20% TO 24%", 540, 1070 + 14 * (1 - k), SAGE, k)


def statement(lt, paid_t):
    def scr(c, x0, y0, w0, h0, a):
        sc = w0 / 470; c.save(); c.translate(x0, y0); c.scale(sc, sc); w = 470
        vgrad(c, 0, 0, w, h0 / sc, hexc("#10121C"), hexc("#090A10"))
        text(c, "CARD STATEMENT", w / 2, 110, 26, SAGE, a, BODY, True, track=3)
        text(c, "Balance", 40, 200, 30, SAGE, a, BODY, True, align="l")
        text(c, "$5,000.00", 40, 270, 64, PAPER, a, align="l")
        c.set_source_rgba(*PAPER, 0.08 * a); c.rectangle(30, 310, w - 60, 2); c.fill()
        k = eout(seg(lt, 0.4, 0.8))
        text(c, "Minimum due", 40, 380, 30, SAGE, a * k, BODY, True, align="l")
        v = 141.67
        text(c, "${:,.2f}".format(v), 40, 470, 96, GOLD, a * k, align="l")
        k2 = eout(seg(lt, 1.3, 1.7))
        rrect(c, 30, 520, w - 60, 70, 16); c.set_source_rgba(*PAPER, 0.06 * a * k2); c.fill()
        text(c, "Interest + 1% of balance", w / 2, 565, 24, PAPER, 0.8 * a * k2, BODY, True)
        pr = math.sin(math.pi * seg(lt, paid_t, paid_t + 0.25))
        done = lt > paid_t + 0.2
        c.save(); c.translate(w / 2, 690); c.scale(1 - 0.08 * pr, 1 - 0.08 * pr)
        rrect(c, -180, -50, 360, 100, 50); c.set_source_rgba(*(LIME if done else GOLD), a * k2); c.fill()
        text(c, "PAID" if done else "PAY $141.67", 0, 16, 44, BASE, a * k2)
        c.restore()
        if done: rings(c, w / 2, 690, lt, paid_t, paid_t + 0.6, LIME)
        c.restore()
    return scr


def s2(c, lt, d, g):
    backdrop(c, g, 0.35)
    k = eout(seg(lt, 0, 0.4))
    phone(c, 540, 760 + 60 * (1 - k), 470, k, statement(lt, 2.2), 0.02 * math.sin(g * 1.5))


def s3(c, lt, d, g):
    backdrop(c, g, 0.3, "#1C1219")
    headline(c, None, "THE TRAP", RED, lt, y=200)
    # one $141.67 bar splits into interest (red, flies to the bank) and debt paid (lime)
    sp = ease(seg(lt, 0.7, 1.4))
    x0, y0, wbar, hbar = 120, 560, 840, 130
    wi = wbar * 91.67 / 141.67
    rrect(c, x0, y0, wi - 6 * sp, hbar, 20); c.set_source_rgba(*lerp3(GOLD, RED, sp), 1); c.fill()
    rrect(c, x0 + wi + 6 * sp + 30 * sp, y0, wbar - wi - 6 * sp, hbar, 20); c.set_source_rgba(*lerp3(GOLD, LIME, sp), 1); c.fill()
    if sp < 0.25: text(c, "$141.67", 540, y0 + 92, 72, BASE, 1 - sp * 4)
    text(c, "$91.67", x0 + wi / 2, y0 + 92, 72, BASE, seg(sp, 0.5, 1))
    text(c, "$50", x0 + wi + 30 + (wbar - wi) / 2, y0 + 92, 72, BASE, seg(sp, 0.5, 1))
    text(c, "INTEREST", x0 + wi / 2, y0 + 180, 34, RED, sp, BODY, True, track=3)
    text(c, "YOUR DEBT", x0 + wi + 30 + (wbar - wi) / 2, y0 + 180, 34, LIME, sp, BODY, True, track=3)
    # interest coins fly off to the bank box on the right, one every 0.3 s
    if lt > 1.5:
        for i in range(8):
            u = (lt - 1.5 - i * 0.3)
            if 0 < u < 0.9: coin(c, lerp(x0 + wi / 2, 820, eout(u / 0.9)), lerp(y0, 300, eout(u / 0.9)) - 120 * math.sin(math.pi * u / 0.9), u * 10, 0.9, clamp((0.9 - u) / 0.3))
    # balance barely moves
    bal = lerp(5000, 4950, ease(seg(lt, 1.6, 2.6)))
    k = eout(seg(lt, 1.6, 2.0))
    def dr(c, a): card(c, -260, -95, 520, 190, "${:,.0f}".format(bal), "STILL OWED", RED, a, 104)
    pop(c, lt, 1.6, 540, 1040, dr)


def s4(c, lt, d, g):
    backdrop(c, g, 0.3)
    x0, x1, yt, yb = 120, 960, 520, 1120
    def P(m, b): return x0 + (x1 - x0) * m / 230, yb - (yb - yt) * b / 5000
    c.set_source_rgba(*PAPER, 0.08); c.set_line_width(2)
    for b in (1000, 2000, 3000, 4000, 5000):
        _, y = P(0, b); c.move_to(x0, y); c.line_to(x1, y); c.stroke()
    upto = int(230 * ease(seg(lt, 0.3, d - 0.2)))
    c.set_source_rgba(*RED, 1); c.set_line_width(8); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for m in range(upto + 1):
        x, y = P(m, MIN[m][0]); (c.move_to if m == 0 else c.line_to)(x, y)
    c.stroke()
    x, y = P(upto, MIN[upto][0]); glow(c, x, y, 50, RED, 0.6); c.arc(x, y, 12, 0, 6.2832); c.set_source_rgba(*RED, 1); c.fill()
    text(c, "BALANCE", x0, yt - 30, 28, SAGE, 1, BODY, True, align="l", track=2)
    yrs = upto / 12
    text(c, f"YEAR {int(yrs) + 1}", x1, yb + 60, 34, PAPER, 1, BODY, True, align="r", track=2)
    pmt = MIN[max(1, upto)][1]
    text(c, "${:,.2f}".format(pmt), 540, 330, 120, GOLD)
    text(c, "MINIMUM THIS MONTH", 540, 390, 30, SAGE, 1, BODY, True, track=3)


def s5(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.06, 540, 1000)
    room(c, g, 0.45)
    c.restore()
    c.set_source_rgba(*BASE, 0.45); c.paint()
    yr = int(lerp(1, 19, ease(seg(lt, 0.2, 2.0))))
    k = eout(seg(lt, 0.0, 0.3))
    clock(c, 540, 470, 120, 3 * 3600 + lt * 20000, k)
    text(c, (f"{yr} YEARS" if yr > 1 else "1 YEAR") if yr < 19 else "19+ YEARS", 540, 730, 120, RED if yr >= 19 else PAPER, k)
    text(c, "OF MINIMUM PAYMENTS", 540, 790, 32, SAGE, k, BODY, True, track=3)
    def paid(c, a):
        v = 13100 * ease(seg(lt, 2.6, 3.4))
        card(c, -205, -95, 410, 190, "${:,.0f}".format(v), "PAID BACK", GOLD, a, 90)
    pop(c, lt, 2.6, 300, 1010, paid)
    def intr(c, a):
        v = 8100 * ease(seg(lt, 4.6, 5.4))
        card(c, -205, -95, 410, 190, "${:,.0f}".format(v), "JUST INTEREST", RED, a, 90)
    pop(c, lt, 4.6, 780, 1010, intr)
    flash(c, lt, 4.6, RED, 0.18)


def s6(c, lt, d, g):
    backdrop(c, g, 0.3)
    p = ease(seg(lt, 0.6, d - 1.2))
    for x, lab, sch, col, months in ((290, "MINIMUM ONLY", MIN, RED, 230), (790, "$200 A MONTH", FIX, LIME, 34)):
        m = min(int(230 * p), months); ip = sch[m][2]
        h = 560 * ip / 8100
        base = 1150
        glow(c, x, base - h / 2, 220, col, 0.12)
        for kk in range(int(h / 22)):
            rrect(c, x - 110 + (kk % 2) * 5, base - kk * 22 - 20, 220, 20, 10); c.set_source_rgba(*lerp3(col, BASE, (kk % 3) / 6), 1); c.fill()
        text(c, lab, x, 340, 40, PAPER, 1, track=1)
        yrs = m / 12
        text(c, (f"{yrs:.1f} YEARS" if m < months else ("19+ YEARS" if months > 100 else "2.8 YEARS")), x, 400, 32, col, 1, BODY, True, track=2)
        text(c, "${:,.0f}".format(ip), x, base - h - 30, 66, col, 1)
        text(c, "INTEREST", x, base + 50, 28, SAGE, 1, BODY, True, track=3)
        if months == 34 and m >= 34:
            k = back(seg(lt, 0.6 + (d - 1.8) * 34 / 230, 0.9 + (d - 1.8) * 34 / 230))
            c.save(); c.translate(x, 640); c.rotate(-0.12); c.scale(max(k, 0.02), max(k, 0.02))
            rrect(c, -150, -55, 300, 110, 18); c.set_source_rgba(*LIME, 0.2); c.fill_preserve(); c.set_source_rgba(*LIME, 1); c.set_line_width(5); c.stroke()
            text(c, "FREE", 0, 30, 84, LIME); c.restore()


def s7(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.06, 1.0, 540, 1000)
    room(c, g)
    spotlight(c, 540, 0, 1290, 160, 560, g, 0.22)
    up = ease(seg(lt, 0.3, 0.7))
    person(c, 540, 1290 - 40 * math.sin(math.pi * seg(lt, 0.4, 0.8)), 1.3, {"arm_r": lerp(-0.15, 2.4, up) + 0.15 * math.sin(g * 8) * up, "fore_r": lerp(0.2, 0.6, up),
                                 "arm_l": lerp(0.15, -2.4, up) - 0.15 * math.sin(g * 8) * up, "fore_l": lerp(-0.2, -0.6, up), "smile": 0.9,
                                 "blink": 1.0 if (g % 2.7) < 0.12 else 0})
    # the card snaps in two and the halves fall away
    u = seg(lt, 0.3, 1.6)
    if u < 1:
        for sd in (-1, 1):
            c.save(); c.rectangle(540 + (0 if sd > 0 else -400), 0, 400, H); c.clip()
            c.translate(sd * 260 * u, 900 * u * u); c.rotate(sd * 1.2 * u)
            ccard(c, 540, 700, 0.9, clamp(1.3 - u), 0, label=None); c.restore()
    rain(c, lt, 0.5, 18, 5, "coin", speed=420)
    c.restore()
    headline(c, "SAME DEBT", "DIFFERENT LIFE", GOLD, lt)
    if lt > 1.6:
        k = back(seg(lt, 1.6, 2.1)); a = clamp(seg(lt, 1.6, 1.9))
        c.save(); c.translate(540, 1110); c.scale(max(k, 0.02), max(k, 0.02)); glow(c, 0, 0, 360, GOLD, 0.15 * a)
        rrect(c, -280, -64, 560, 128, 64); c.set_source_rgba(*GOLD, a); c.fill(); text(c, "SAVE + SHARE", 0, 22, 60, BASE, a); c.restore()


def sfx(starts, durs):
    out = [(s - 0.22, "whoosh", -24) for s in starts[1:]]
    out.append((starts[5] + 4.6 / 1.0, "register", -32))
    out.append((starts[7] + 0.35, "crack", -30))
    return out


EP = {"voice": "minpay2", "lines": LINES, "tempo": 1.05, "lead": 0.25, "gap": 0.2, "tail": 1.2,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m01_tense_cinematic.mp3", "music_vol": 0.16, "sfx": sfx,
      "keys": ("minimum", "trap", "interest", "shrinks", "years", "free", "debt", "life")}

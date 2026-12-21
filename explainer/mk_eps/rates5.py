"""NEWS 22 Dec 2026: America's 10 year rate is back above 5%, and traders bet on another Fed hike in January.
Facts, two sources published 21 Dec 2026 for each:
- 10 year Treasury yield 5.01% on Mon 21 Dec: AP / Stan Choe closing bell (wptf.com, 21 Dec 17:21) "rose to 5.01% from 4.98%";
  Cryptonomist (21 Dec 19:00 UTC) 5.011%; Investrade market review 21 Dec: about 5.01 to 5.02%.
- About 83% odds of a quarter point Fed hike in January: Cryptonomist (CME FedWatch "nearly 83%"); Investrade ("83% chance of a January Fed rate hike").
- Fed rate now 4.00% to 4.25% after a hike on 9 Dec 2026, its second of 2026 (September and December): Cryptonomist 21 Dec
  ("second increase since Labor Day", range 4.00 to 4.25%); US Bank (9 Dec 2026) and CNBC (9 Dec 2026) same range.
- Inflation almost 4%: PCE 3.8% a year in October (US Bank, 9 Dec); November PCE expected 3.7% (Cryptonomist 21 Dec). Fed goal 2%.
Our own maths (example, not a quote): $300,000, 30 years, monthly: 6% = $1,798.65, 7% = $1,995.91, difference $197.26 x 360 = $71,012.
No real people, no logos."""
import math
from mk import *
from mk_eps.trillion import cam, room
from mk_eps.bankrun import bank, house, car
from mk_eps.btchalf import calendar
from mk_eps.cashrot import ic_cart, ic_house, ic_fuel
from mk_eps.minpay import ccard, backdrop, pop
from mk_eps.hundred import jar

LINES = ["Borrowing money just got more expensive. America's ten year rate is back above 5 percent.",
         "That's what the US government pays to borrow for ten years. On Monday, it hit 5.01 percent.",
         "Traders see an 83 percent chance the Fed raises rates again in January. Its rate is already 4 to 4.25 percent.",
         "Why? Prices are rising almost 4 percent a year. Nearly double the Fed's 2 percent goal.",
         "A 300,000 dollar home loan at 6 percent costs about 1,800 a month. At 7 percent, about 2,000.",
         "That's 200 dollars more every month, for 30 years. Over 70,000 dollars.",
         "Credit cards and car loans cost more too. But savers can earn more.",
         "Would you borrow at 7 percent? Comment yes or no, and send this to a friend buying a home."]


def pmt(r, P=300000, n=360):
    i = r / 12; return P * i / (1 - (1 + i) ** -n)


def arrow(c, x, y, s, col, a=1.0, up=True):
    c.save(); c.translate(x, y); c.scale(s, s if up else -s)
    c.move_to(0, -40); c.line_to(32, 0); c.line_to(12, 0); c.line_to(12, 40); c.line_to(-12, 40); c.line_to(-12, 0); c.line_to(-32, 0); c.close_path()
    c.set_source_rgba(*col, a); c.fill(); c.restore()


def ratecard(c, v, a=1.0, sub="10 YEAR US RATE"):
    card(c, -260, -110, 520, 220, f"{v:.2f}%", sub, RED, a, 130)
    arrow(c, 215, -60, 0.8, RED, a)


# ---------------- scenes ----------------
def s0(c, lt, d, g):
    # HOOK: rate rolls past 5.00 and slams (1.0), red tags slap onto a house, a car and a card every 0.4 s, rising line behind
    tS = 1.0; tags = [1.9, 2.3, 2.7]
    z = punch(lt, [tS] + tags, 0.05); sx, sy = shake(lt, tS, tS + 0.35, 12)
    c.save(); apply_punch(c, z, 540, 900, sx, sy)
    backdrop(c, g, 0.4, "#1C1219")
    # rising red line behind the card
    c.set_source_rgba(*RED, 0.35); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND)
    n = int(60 * clamp(0.35 + lt / 2.5))
    for i in range(n + 1):
        u = i / 60; x = 80 + 920 * u; y = 1000 - 360 * u - 40 * math.sin(u * 17) * (1 - u)
        (c.move_to if i == 0 else c.line_to)(x, y)
    c.stroke()
    v = lerp(4.98, 5.01, ease(seg(lt, 0.0, tS)))
    c.save(); c.translate(540, 690); s_ = 1 + 0.06 * math.sin(math.pi * seg(lt, tS, tS + 0.3)); c.scale(s_, s_)
    ratecard(c, v, 1.0); c.restore()
    rings(c, 540, 690, lt, tS, tS + 0.8, RED)
    for i, (t0, fn, x) in enumerate(zip(tags, (house, car, None), (230, 540, 850))):
        def dr(c, a, fn=fn, i=i):
            rrect(c, -130, -100, 260, 200, 24); c.set_source_rgba(*NIGHT, 0.95 * a); c.fill_preserve(); c.set_source_rgba(*RED, 0.7 * a); c.set_line_width(3); c.stroke()
            if fn: fn(c, 0, 40, 0.9 if fn is house else 0.95, a)
            else: ccard(c, 0, 0, 0.55, a, -0.1, label=None)
            arrow(c, 95, -65, 0.55, RED, a)
            text(c, ("HOME LOANS", "CAR LOANS", "CARDS")[i], 0, 85, 24, PAPER, a, BODY, True, track=2)
        pop(c, lt, t0, x, 1060, dr, 0.3)
    c.restore()
    headline(c, "BORROWING JUST GOT", "MORE EXPENSIVE", RED, lt + 0.6)
    flash(c, lt, tS, RED, 0.22)


def iou(c, x, y, a=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot)
    rrect(c, -110, -70, 220, 140, 10); c.set_source_rgba(*PAPER, a); c.fill()
    c.set_source_rgba(*BRONZE, a); c.set_line_width(3); rrect(c, -100, -60, 200, 120, 8); c.stroke()
    text(c, "IOU", 0, -2, 54, BASE, a)
    text(c, "10 YEARS", 0, 44, 22, BRONZE, a, BODY, True, track=2)
    c.restore()


def s1(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.05, 540, 1000)
    vgrad(c, 0, 0, W, H, hexc("#141420"), BASE)
    window(c, 90, 330, 900, 700, g, 0.4); c.set_source_rgba(*BASE, 0.45); c.paint()
    floor(c, 1180)
    bank(c, 300, 1180, 400, 470, g, 1.0, 0.0, "US GOVERNMENT")
    person(c, 820, 1180, 0.95, {"top": hexc("#5E7FA8"), "hoodie": False, "shirt": hexc("#DCE3EC"), "hair": "short", "glasses": True,
                                "arm_r": -0.9, "fore_r": 1.2, "look": -0.6, "blink": 1.0 if (g % 2.5) < 0.1 else 0})
    # IOU slides out to the lender, a cash bundle slides back, on a loop every 1.6 s
    u = (lt % 1.6) / 1.6
    iou(c, lerp(420, 700, ease(seg(u, 0.0, 0.5))), 880 - 60 * math.sin(math.pi * seg(u, 0.0, 0.5)), clamp(seg(u, 0, 0.1)) * clamp((1 - u) / 0.15), 0.1 * math.sin(lt * 3))
    bill(c, lerp(700, 420, ease(seg(u, 0.5, 0.95))), 960 + 50 * math.sin(math.pi * seg(u, 0.5, 0.95)), 0.2 * math.sin(lt * 4), 1.0, clamp(seg(u, 0.45, 0.55)) * clamp((1 - u) / 0.08))
    c.restore()
    if lt > 0.3:
        k = eout(seg(lt, 0.3, 0.7)); tag(c, "IT BORROWS FOR 10 YEARS AND PAYS INTEREST", 540, 290 + 14 * (1 - k), PAPER, k)
    t5 = d * 0.6
    if lt > t5 - 0.4:
        k = eout(seg(lt, t5 - 0.4, t5)); tag(c, "MONDAY  ·  21 DEC 2026", 540, 400, SAGE, k)
    def dr(c, a): ratecard(c, lerp(4.98, 5.01, ease(seg(lt, t5, t5 + 0.6))), a)
    pop(c, lt, t5, 540, 560, dr)


def gauge(c, x, y, r, p, a=1.0):
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_source_rgba(*PAPER, 0.12 * a); c.set_line_width(46); c.new_sub_path(); c.arc(x, y, r, math.pi, 2 * math.pi); c.stroke()
    if p > 0:
        c.set_source_rgba(*RED, a); c.new_sub_path(); c.arc(x, y, r, math.pi, math.pi + math.pi * p); c.stroke()
    for i in range(11):
        an = math.pi + math.pi * i / 10
        c.set_source_rgba(*PAPER, 0.4 * a); c.set_line_width(3)
        c.move_to(x + math.cos(an) * (r - 40), y + math.sin(an) * (r - 40)); c.line_to(x + math.cos(an) * (r - 58), y + math.sin(an) * (r - 58)); c.stroke()
    an = math.pi + math.pi * p
    c.set_source_rgba(*PAPER, a); c.set_line_width(10); c.move_to(x, y); c.line_to(x + math.cos(an) * (r - 70), y + math.sin(an) * (r - 70)); c.stroke()
    c.arc(x, y, 20, 0, 6.2832); c.set_source_rgba(*RED, a); c.fill()


def s2(c, lt, d, g):
    backdrop(c, g, 0.3)
    p = 0.83 * eout(seg(lt, 0.2, 1.8))
    k = eout(seg(lt, 0, 0.3))
    tag(c, "CHANCE OF A FED RATE HIKE IN JANUARY", 540, 290, PAPER, k)
    gauge(c, 540, 760, 280, p, k)
    text(c, f"{int(round(p * 100))}%", 540, 915, 130, RED, k)
    def cal(c, a): calendar(c, 0, 0, "JAN", 2027, a, RED)
    if lt < d * 0.55:
        def cal2(c, a):
            rrect(c, -120, -140, 240, 260, 22); c.set_source_rgba(*PAPER, a); c.fill()
            c.save(); rrect(c, -120, -140, 240, 260, 22); c.clip(); c.set_source_rgba(*RED, a); c.rectangle(-120, -140, 240, 70); c.fill(); c.restore()
            text(c, "JAN", 0, -88, 46, PAPER, a); text(c, "2027", 0, 60, 84, BASE, a)
        pop(c, lt, 1.0, 830, 1000, cal2, 0.35)
    tF = d * 0.55
    def fed(c, a): card(c, -300, -105, 600, 210, "4% TO 4.25%", "FED RATE  ·  2 HIKES IN 2026", GOLD, a, 96)
    pop(c, lt, tF, 540, 1080, fed)
    if lt > tF + 0.8:
        kk = eout(seg(lt, tF + 0.8, tF + 1.2)); tag(c, "THE FED = AMERICA'S CENTRAL BANK", 540, 410, SAGE, kk)


def s3(c, lt, d, g):
    backdrop(c, g, 0.3, "#1C1219")
    headline(c, None, "WHY?", RED, lt, y=200)
    # price tags flick up on groceries, rent and fuel, one every 0.45 s
    for i, (ic, nm) in enumerate(((ic_cart, "FOOD"), (ic_house, "RENT"), (ic_fuel, "FUEL"))):
        x = 230 + i * 310; t0 = 0.3 + i * 0.45
        def dr(c, a, ic=ic, nm=nm, t0=t0):
            rrect(c, -130, -105, 260, 210, 22); c.set_source_rgba(*NIGHT, 0.95 * a); c.fill_preserve(); c.set_source_rgba(*RED, 0.6 * a); c.set_line_width(3); c.stroke()
            ic(c, 0, -20, a); text(c, nm, 0, 70, 28, PAPER, a, BODY, True, track=2)
            arrow(c, 95, -70, 0.5 + 0.06 * math.sin(lt * 8 + t0 * 5), RED, a)
        pop(c, lt, t0, x, 520, dr, 0.35)
    # two bars: inflation almost 4% vs the 2% goal
    x0, yb = 160, 1150
    for j, (lab, v, col, t0) in enumerate((("PRICES RISING", 3.8, RED, 1.6), ("FED GOAL", 2.0, LIME, d * 0.5))):
        h = 330 * v / 4 * ease(seg(lt, t0, t0 + 0.7)); x = 370 + j * 340
        if lt < t0: continue
        glow(c, x, yb - h / 2, 200, col, 0.12)
        rrect(c, x - 95, yb - h, 190, h, 18); c.set_source_rgba(*col, 1); c.fill()
        text(c, ("ALMOST 4%" if j == 0 else "2%"), x, yb - h - 24, 64, col, clamp(seg(lt, t0 + 0.3, t0 + 0.6)))
        text(c, lab, x, yb + 50, 28, SAGE, 1, BODY, True, track=2)
    if lt > d * 0.5 + 0.8:
        k = back(seg(lt, d * 0.5 + 0.8, d * 0.5 + 1.2))
        c.save(); c.translate(720, 830); c.rotate(-0.06); c.scale(max(k, 0.02), max(k, 0.02))
        text(c, "NEARLY 2X", 0, 0, 60, GOLD, clamp(k)); c.restore()


def s4(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.05, 540, 1000)
    room(c, g, 0.45)
    c.restore()
    c.set_source_rgba(*BASE, 0.5); c.paint()
    house(c, 540, 660, 2.3 + 0.03 * math.sin(g * 2))
    k = eout(seg(lt, 0, 0.4)); tag(c, "$300,000 HOME LOAN  ·  30 YEARS", 540, 290, PAPER, k)
    t7 = d * 0.6
    r = lerp(0.06, 0.07, ease(seg(lt, t7, t7 + 0.6)))
    # slider 6% -> 7%
    sx0, sx1, sy = 200, 880, 760
    c.set_source_rgba(*PAPER, 0.15); c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(sx0, sy); c.line_to(sx1, sy); c.stroke()
    kx = lerp(sx0, sx1, (r - 0.055) / 0.02)
    c.set_source_rgba(*(GOLD if r < 0.065 else RED), 1); c.move_to(sx0, sy); c.line_to(kx, sy); c.stroke()
    c.arc(kx, sy, 26, 0, 6.2832); c.fill()
    text(c, f"{r * 100:.1f}%", kx, sy - 50, 48, GOLD if r < 0.065 else RED)
    text(c, "RATE", sx0, sy + 60, 26, SAGE, 1, BODY, True, align="l", track=2)
    v = pmt(r)
    col = GOLD if r < 0.065 else RED
    def dr(c, a): card(c, -280, -110, 560, 220, "${:,.0f}".format(v), "EVERY MONTH", col, a, 120)
    pop(c, lt, 0.4, 540, 1010, dr)
    flash(c, lt, t7 + 0.6, RED, 0.15)


def s5(c, lt, d, g):
    backdrop(c, g, 0.3, "#1C1219")
    n = int(360 * ease(seg(lt, 0.2, d - 0.6)))
    x0, y0, cw, ch = 150, 470, 24, 19
    for m in range(360):
        r_, q = m // 30, m % 30
        on = m < n
        c.set_source_rgba(*(RED if on else PAPER), 0.95 if on else 0.08)
        rrect(c, x0 + q * cw, y0 + r_ * ch * 1.6, cw - 5, ch, 4); c.fill()
    text(c, "+$197 A MONTH", 540, 330, 80, RED)
    text(c, f"MONTH {max(1, n)} OF 360", 540, 400, 30, SAGE, 1, BODY, True, track=3)
    def dr(c, a): card(c, -280, -100, 560, 200, "${:,.0f}".format(71012 * n / 360), "EXTRA, OVER 30 YEARS", RED, a, 110)
    pop(c, lt, 0.4, 540, 1100, dr)


def s6(c, lt, d, g):
    backdrop(c, g, 0.3)
    items = [(0.0, 240, "CARDS", RED, True), (0.6, 540, "CAR LOANS", RED, True), (d * 0.55, 840, "SAVINGS", LIME, True)]
    for t0, x, lab, col, up in items:
        def dr(c, a, lab=lab, col=col):
            rrect(c, -135, -170, 270, 340, 26); c.set_source_rgba(*NIGHT, 0.95 * a); c.fill_preserve(); c.set_source_rgba(*col, 0.8 * a); c.set_line_width(3); c.stroke()
            if lab == "CARDS": ccard(c, 0, -30, 0.6, a, -0.1 + 0.05 * math.sin(lt * 3), label=None)
            elif lab == "CAR LOANS": car(c, 0 + 6 * math.sin(lt * 5), 10, 1.2, a)
            else: jar(c, 0, 40, 120, 150, 0.3 + 0.4 * seg(lt, d * 0.55, d), a, LIME)
            arrow(c, 0, -130 - 8 * math.sin(lt * 6), 0.6, col, a)
            text(c, lab, 0, 120, 28, PAPER, a, BODY, True, track=2)
            text(c, "COST MORE" if col == RED else "EARN MORE", 0, 156, 24, col, a, BODY, True, track=2)
        pop(c, lt, t0, x, 760, dr, 0.35)
    if lt > d * 0.55: rain(c, lt, d * 0.55, 10, 7, "coin", x0=740, x1=940, y_end=1000, speed=380)


def s7(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.06, 1.0, 540, 1000)
    room(c, g)
    spotlight(c, 540, 0, 1290, 160, 560, g, 0.2)
    th = math.sin(g * 1.8)
    person(c, 540, 1290, 1.3, {"arm_r": -0.6 + 0.05 * th, "fore_r": 2.2, "arm_l": 0.15, "fore_l": -0.2, "look": 0.3 + 0.2 * th, "smile": 0.1,
                                "blink": 1.0 if (g % 2.7) < 0.12 else 0})
    c.restore()
    headline(c, "WOULD YOU BORROW", "AT 7%?", GOLD, lt)
    if lt > 1.4:
        k = back(seg(lt, 1.4, 1.9)); a = clamp(seg(lt, 1.4, 1.7))
        c.save(); c.translate(540, 1110); c.scale(max(k, 0.02), max(k, 0.02)); glow(c, 0, 0, 360, GOLD, 0.15 * a)
        rrect(c, -330, -64, 660, 128, 64); c.set_source_rgba(*GOLD, a); c.fill(); text(c, "COMMENT YES OR NO", 0, 22, 56, BASE, a); c.restore()


def sfx(starts, durs):
    out = [(s - 0.22, "whoosh", -24) for s in starts[1:]]
    out.append((starts[4] + durs[4] * 0.6 + 0.6, "register", -32))
    return out


EP = {"voice": "rates5c", "lines": LINES, "tempo": 1.1, "lead": 0.25, "gap": 0.15, "tail": 1.1,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m06_news_pulse.mp3", "music_vol": 0.16, "sfx": sfx,
      "keys": ("expensive", "rate", "fed", "january", "prices", "double", "loan", "more", "borrow")}

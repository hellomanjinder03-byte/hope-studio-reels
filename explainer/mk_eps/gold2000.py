"""WHAT IF you put $1,000 into gold in 2000 and forgot about it.
Facts checked 20 Dec 2026 (Dubai): gold Jan 2000 average $285/oz (LBMA via metalcharts.org); 1000 / 285 = 3.51 oz.
Peak Sep 2011 about $1,895 (LBMA PM record) -> 3.51 x 1,895 = $6,649. Dec 2015 low about $1,049 -> 3.51 x 1,050 = $3,684 (down 45%).
Today: Kitco spot $3,656.90 (19 Dec 2026), COMEX Dec settle $3,659.10 (Eastern Herald, FinanceFeeds, 19 Dec 2026) -> "about $3,650".
3.51 x 3,657 = $12,832 -> "about $12,800", 12.8 times. Gold fell this year: over $4,800 in April 2026 (Fortune), $4,335 a year ago.
Chart midpoints are approximate shapes; only the four labelled prices are claims."""
import math, random
from mk import *
from mk_eps.trillion import cam, room

LINES = ["What if you put 1,000 dollars into gold in the year 2000... and just forgot about it?",
         "Back then, gold cost about 285 dollars an ounce. Your thousand buys three and a half ounces.",
         "For years, nobody cared. Then gold took off. By 2011, it hit about 1,900 dollars.",
         "Your little pile is now worth about 6,600 dollars. More than six times your money.",
         "Then it crashed. By the end of 2015, gold was down to about 1,050. Almost half, gone.",
         "Your pile drops to about 3,700 dollars. Most people sold right here. You held.",
         "Today, gold is about 3,650 dollars an ounce, even after falling this year. Your 1,000 dollars is now about 12,800.",
         "Almost thirteen times your money, just for waiting. Would you have held through the crash? Tell me below."]

OZ = 1000 / 285
PTS = [(2000.0, 285), (2001.1, 262), (2002.5, 320), (2004, 400), (2005.9, 500), (2006.4, 700), (2006.8, 580), (2008.2, 980), (2008.8, 730),
       (2009.9, 1200), (2010.5, 1180), (2011.0, 1400), (2011.67, 1895), (2012.0, 1600), (2012.8, 1780), (2013.5, 1220), (2014.2, 1380),
       (2014.9, 1180), (2015.3, 1220), (2015.95, 1050), (2016.5, 1360), (2017.0, 1150), (2018.2, 1350), (2018.7, 1180), (2019.7, 1520),
       (2020.6, 2060), (2021.2, 1700), (2022.2, 1950), (2022.8, 1630), (2023.4, 2000), (2024.0, 2050), (2024.8, 2750), (2025.3, 3300),
       (2025.8, 4200), (2025.97, 4335), (2026.29, 4800), (2026.6, 4100), (2026.97, 3657)]


def price(yr):
    for (y0, p0), (y1, p1) in zip(PTS, PTS[1:]):
        if yr <= y1: return lerp(p0, p1, clamp((yr - y0) / (y1 - y0)))
    return PTS[-1][1]


def gbar(c, x, y, s=1.0, a=1.0, rot=0.0):
    """gold bar, side on trapezoid with a bevel and a shine"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.save(); c.scale(1, 0.2); glow(c, 0, 120, 160, (0, 0, 0), 0.5 * a); c.restore()
    c.move_to(-120, 20); c.line_to(120, 20); c.line_to(90, -50); c.line_to(-90, -50); c.close_path(); c.set_source_rgba(*BRONZE, a); c.fill()
    c.move_to(-90, -50); c.line_to(90, -50); c.line_to(78, -62); c.line_to(-78, -62); c.close_path(); c.set_source_rgba(*hexc("#F1D48C"), a); c.fill()
    g = cairo.LinearGradient(-120, 0, 120, 0); g.add_color_stop_rgba(0, *BRONZE, a); g.add_color_stop_rgba(0.45, *GOLD, a); g.add_color_stop_rgba(1, *BRONZE, a)
    c.move_to(-108, 12); c.line_to(108, 12); c.line_to(84, -44); c.line_to(-84, -44); c.close_path(); c.set_source(g); c.fill()
    text(c, "1 KG", 0, -4, 30, hexc("#6E5530"), a, BODY, True)
    c.restore()


def ozcoin(c, x, y, s, a=1.0, half=False, spin=0.0):
    c.save(); c.translate(x, y); c.scale(s * max(0.2, abs(math.cos(spin))), s)
    if half: c.rectangle(-40, -40, 40, 80); c.clip()
    c.arc(0, 4, 34, 0, 6.2832); c.set_source_rgba(*BRONZE, a); c.fill()
    c.arc(0, 0, 34, 0, 6.2832); c.set_source_rgba(*GOLD, a); c.fill()
    c.arc(0, 0, 25, 0, 6.2832); c.set_source_rgba(*BRONZE, 0.6 * a); c.set_line_width(3); c.stroke()
    text(c, "1 OZ", 0, 8, 18, hexc("#6E5530"), a, BODY, True)
    c.restore()


def pile(c, x, y, s, a=1.0, n=3.5, glowa=0.0):
    """three and a half one ounce coins, stacked side on"""
    if glowa: glow(c, x, y - 60 * s, 260 * s, GOLD, glowa * a)
    full = int(n)
    for i in range(full): ozcoin(c, x + (i % 2) * 10 * s - 5 * s, y - i * 22 * s, s * 1.0, a)
    if n - full > 0.01: ozcoin(c, x + 70 * s, y, s, a, half=True)


def chart(c, upto, a=1.0, x0=110, x1=970, yb=1160, yt=620, pmax=5000, focus=None, labels=()):
    """gold price line 2000 -> upto; rising pieces GOLD, falling pieces RED"""
    def P(yr, p): return x0 + (x1 - x0) * (yr - 2000) / 27.0, yb - (yb - yt) * p / pmax
    c.set_source_rgba(*PAPER, 0.08 * a); c.set_line_width(2)
    for k in range(6):
        yy = yb - (yb - yt) * k / 5; c.move_to(x0, yy); c.line_to(x1, yy); c.stroke()
    for yr in (2000, 2010, 2020):
        text(c, str(yr), P(yr, 0)[0], yb + 46, 26, SAGE, a, BODY, True)
    c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    yr = 2000.0; step = 0.12; prev = P(yr, price(yr))
    while yr < upto - 1e-6:
        ny = min(upto, yr + step); cur = P(ny, price(ny))
        col = GOLD if price(ny) >= price(yr) else RED
        c.set_source_rgba(*col, a); c.move_to(*prev); c.line_to(*cur); c.stroke(); prev = cur; yr = ny
    hx, hy = P(upto, price(upto))
    glow(c, hx, hy, 46, GOLD, 0.7 * a); c.arc(hx, hy, 11, 0, 6.2832); c.set_source_rgba(*PAPER, a); c.fill()
    for (ly, txt, col, dy) in labels:
        if upto >= ly:
            px, py = P(ly, price(ly)); k = clamp((upto - ly) * 3)
            c.arc(px, py, 9, 0, 6.2832); c.set_source_rgba(*col, a * k); c.fill()
            text(c, txt, min(860, max(200, px)), py + dy, 44, col, a * k)
    return hx, hy


def backdrop(c, g, dim=0.35, tint="#141420"):
    vgrad(c, 0, 0, W, H, hexc(tint), BASE)
    window(c, 90, 330, 900, 900, g, dim); c.set_source_rgba(*BASE, 0.62); c.paint()


def year_tag(c, yr, col=PAPER, y=250):
    tag(c, f"YEAR {int(yr)}", 540, y, col)


# ---------------- scenes ----------------
def s0(c, lt, d, g):
    # HOOK: ten $100 bills slap down with a live counter -> they flash into a gold bar that thuds down -> calendar flies 2000 to 2026
    drops = [0.15 + i * 0.13 for i in range(10)]; tB = 1.6; tC = 2.3
    z = punch(lt, [drops[0], drops[5], tB + 0.25, d - 0.5], 0.05); sx, sy = shake(lt, tB + 0.25, tB + 0.6, 12)
    c.save(); apply_punch(c, z, 540, 1000, sx, sy)
    c.save(); cam(c, lt, d, 1.0, 1.08, 540, 1050)
    room(c, g)
    spotlight(c, 640, 0, 1290, 160, 560, g, 0.22 + 0.1 * clamp(seg(lt, tB, tB + 0.3)))
    walk = ease(seg(lt, tC + 0.4, d))
    person(c, 330 - 160 * walk, 1290, 1.2, {"arm_r": -0.6 + 0.5 * walk, "fore_r": 1.2 - 0.8 * walk, "arm_l": 0.2 + 0.3 * math.sin(lt * 6) * walk, "look": 0.6 - 1.2 * walk,
                                         "smile": 0.5 + 0.3 * ease(seg(lt, tB, tB + 0.3)), "blink": 1.0 if (g % 2.5) < 0.1 else 0})
    # table
    rrect(c, 500, 1110, 380, 24, 6); c.set_source_rgb(*hexc("#5A4330")); c.fill()
    c.set_source_rgb(*hexc("#3E2E22")); c.rectangle(670, 1134, 40, 156); c.fill()
    n = sum(1 for t in drops if lt > t)
    if lt < tB:
        for i in range(n):
            u = seg(lt, drops[i], drops[i] + 0.1); bill(c, 690 + (i % 3 - 1) * 14, 1086 - i * 6 - 300 * (1 - u), 0.3 * math.sin(i * 2.1), 1.1)
    else:
        u = seg(lt, tB, tB + 0.25); gbar(c, 690, 1090 - 420 * (1 - u * u), 1.1, 1, 0.15 * (1 - u))
        burst(c, lt, tB + 0.25, 690, 1060, 10, 5, "coin", spread=500, up=700, dur=1.0)
    c.restore(); c.restore()
    headline(c, "WHAT IF YOU PUT", "$1,000 IN GOLD", GOLD, lt)
    if lt > 0.15:
        a = eout(seg(lt, 0.15, 0.3))
        if lt < tC: tag(c, f"${n * 100:,}" + ("  ·  YEAR 2000" if n == 10 else ""), 540, 480, GOLD if n == 10 else PAPER, a)
    if lt > tC:   # calendar page flipping through the years
        yr = 2000 + int(26 * ease(seg(lt, tC + 0.15, d - 0.3)))
        k = back(seg(lt, tC, tC + 0.3))
        c.save(); c.translate(540, 560); c.scale(max(0.02, k) * 0.9, max(0.02, k) * 0.9)
        rrect(c, -150, -110, 300, 230, 18); c.set_source_rgba(*PAPER, 1); c.fill()
        rrect(c, -150, -110, 300, 60, 18); c.set_source_rgba(*RED, 1); c.fill(); c.rectangle(-150, -70, 300, 20); c.fill()
        text(c, "JANUARY", 0, -68, 30, PAPER, 1, BODY, True, track=3)
        text(c, str(yr), 0, 80, 110, BASE, 1)
        fl = (lt * 7) % 1   # page tearing off
        c.save(); c.translate(150 * fl, -50 - 200 * fl); c.rotate(0.8 * fl)
        rrect(c, -150, 0, 300, 170, 14); c.set_source_rgba(*PAPER, 0.85 * (1 - fl)); c.fill(); c.restore()
        c.restore()
    flash(c, lt, tB + 0.25, GOLD, 0.3)


def s1(c, lt, d, g):
    backdrop(c, g)
    year_tag(c, 2000)
    k = back(seg(lt, 0.1, 0.55)); a = clamp(seg(lt, 0.1, 0.35))
    c.save(); c.translate(540, 560); c.scale(max(k, 0.02), max(k, 0.02)); card(c, -250, -100, 500, 200, "$285", "PER OUNCE  ·  JAN 2000", GOLD, a, 110); c.restore()
    # coins drop one by one onto the scale pan
    ts = [d * 0.45 + i * 0.35 for i in range(4)]
    tray_y = 1120
    c.set_source_rgba(*BRONZE, 1); c.rectangle(300, tray_y + 10, 480, 16); c.fill(); c.rectangle(530, tray_y + 26, 20, 90); c.fill()
    rrect(c, 420, tray_y + 110, 240, 24, 8); c.fill()
    glow(c, 540, tray_y - 40, 300, GOLD, 0.12 + 0.1 * clamp(seg(lt, ts[-1], ts[-1] + 0.3)))
    shown = 0
    for i, t in enumerate(ts):
        if lt < t: continue
        u = seg(lt, t, t + 0.22); half = i == 3
        x = 420 + i * 80; y = tray_y - 30 - 500 * (1 - u * u)
        ozcoin(c, x, y, 1.5, 1, half, spin=(1 - u) * 6)
        if u >= 1: shown = i + 1
    oz = [0, 1, 2, 3, 3.5][shown]
    if lt > ts[0]:
        text(c, f"{oz:g} OZ" if oz else "", 540, 900, 120, PAPER, clamp(seg(lt, ts[0], ts[0] + 0.3)))
    if shown == 4:
        k2 = eout(seg(lt, ts[-1] + 0.2, ts[-1] + 0.5)); text(c, "FOR YOUR $1,000", 540, 960, 34, SAGE, k2, BODY, True, track=3)


def s2(c, lt, d, g):
    backdrop(c, g, 0.3, "#16141A")
    yawn = seg(lt, 0, d * 0.4)
    upto = 2000 + 11.67 * ease(seg(lt, 0.2, d - 0.6))
    year_tag(c, upto, GOLD if upto > 2011 else PAPER)
    text(c, "GOLD  $ PER OUNCE", 110, 560, 28, SAGE, 1, BODY, True, align="l", track=2)
    hx, hy = chart(c, upto, 1, labels=[(2000.0, "$285", PAPER, -30)])
    if upto > 2004.5: text(c, f"${price(upto):,.0f}", min(hx, 850), hy - 40, 54, GOLD, clamp(upto - 2004.5))
    a = eout(seg(lt, 0.3, 0.6)) * (1 - ease(seg(lt, d * 0.45, d * 0.55)))
    if a > 0:
        tag(c, "NOBODY CARED", 540, 880 + 6 * math.sin(lt * 4), SAGE, a)
        for i in range(3): text(c, "z", 680 + i * 26, 820 - i * 26 - 20 * ((lt * 1.5 + i * 0.3) % 1), 30 + i * 8, SAGE, a * 0.8)


def s3(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.06, 540, 1000)
    room(c, g)
    spotlight(c, 700, 0, 1290, 160, 520, g, 0.24)
    jump = math.sin(math.pi * seg(lt, d * 0.55, d * 0.55 + 0.4)) * 50
    person(c, 330, 1290 - jump, 1.15, {"arm_r": lerp(-0.3, 2.4, ease(seg(lt, d * 0.55, d * 0.6))), "fore_r": 0.6, "arm_l": lerp(0.2, -2.4, ease(seg(lt, d * 0.55, d * 0.6))),
                                       "fore_l": -0.6, "smile": 0.4 + 0.6 * ease(seg(lt, 0.5, 1.5)), "look": 0.5, "blink": 1.0 if (g % 2.6) < 0.1 else 0})
    rrect(c, 560, 1110, 300, 24, 6); c.set_source_rgb(*hexc("#5A4330")); c.fill()
    c.set_source_rgb(*hexc("#3E2E22")); c.rectangle(690, 1134, 40, 156); c.fill()
    pile(c, 700, 1080, 1.6, 1, 3.5, 0.2 + 0.15 * math.sin(lt * 5))
    c.restore()
    tag(c, "YEAR 2011  ·  GOLD $1,895", 540, 250, GOLD)
    val = lerp(1000, OZ * 1895, ease(seg(lt, 0.2, d * 0.5)))
    text(c, "YOUR GOLD", 540, 470, 34, SAGE, 1, BODY, True, track=3)
    text(c, "${:,.0f}".format(round(val, -2) if lt > d * 0.5 else val), 540, 620, 150, GOLD, 1)
    if lt > d * 0.55:
        k = back(seg(lt, d * 0.55, d * 0.55 + 0.35)); a = clamp(seg(lt, d * 0.55, d * 0.55 + 0.2))
        c.save(); c.translate(700, 800); c.rotate(-0.08); c.scale(max(k, 0.02), max(k, 0.02))
        rrect(c, -170, -60, 340, 120, 20); c.set_source_rgba(*LIME, 0.2 * a); c.fill_preserve(); c.set_source_rgba(*LIME, a); c.set_line_width(5); c.stroke()
        text(c, "6× MONEY", 0, 26, 76, LIME, a); c.restore()
    rain(c, lt, d * 0.6, 14, 8, "coin", y_end=1300, speed=600)
    flash(c, lt, d * 0.55, GOLD, 0.2)


def s4(c, lt, d, g):
    backdrop(c, g, 0.3, "#1C1219")
    upto = 2011.67 + (2015.95 - 2011.67) * ease(seg(lt, 0.2, d * 0.75))
    sx, sy = shake(lt, 0.2, 1.0, 9)
    c.save(); c.translate(sx, sy)
    year_tag(c, upto, RED)
    text(c, "GOLD  $ PER OUNCE", 110, 560, 28, SAGE, 1, BODY, True, align="l", track=2)
    hx, hy = chart(c, upto, 1, labels=[(2011.67, "$1,895", GOLD, -36)])
    if upto > 2012.4: text(c, f"${price(upto):,.0f}", min(hx, 850), hy + 70, 54, RED, clamp(upto - 2012.4))
    c.restore()
    if lt > d * 0.78:
        k = back(seg(lt, d * 0.78, d * 0.78 + 0.35)); a = clamp(seg(lt, d * 0.78, d * 0.78 + 0.2))
        c.save(); c.translate(540, 470); c.rotate(0.05); c.scale(max(k, 0.02), max(k, 0.02))
        glow(c, 0, 0, 300, RED, 0.2 * a)
        rrect(c, -180, -70, 360, 140, 22); c.set_source_rgba(*WINE, 0.4 * a); c.fill_preserve(); c.set_source_rgba(*RED, a); c.set_line_width(5); c.stroke()
        text(c, "−45%", 0, 34, 100, RED, a); c.restore()
    flash(c, lt, 0.25, RED, 0.25)


def s5(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.06, 540, 1050)
    room(c, g, 0.5)
    c.restore()
    c.set_source_rgba(*BASE, 0.35); c.paint()
    tag(c, "YEAR 2015  ·  GOLD $1,050", 540, 250, RED)
    val = lerp(OZ * 1895, OZ * 1050, ease(seg(lt, 0.1, 1.4)))
    text(c, "YOUR GOLD", 540, 400, 34, SAGE, 1, BODY, True, track=3)
    text(c, "${:,.0f}".format(round(val, -2) if lt > 1.4 else val), 540, 540, 140, RED, 1)
    # sellers walk off to the left with SOLD tags, one by one
    for i in range(5):
        t0 = 1.2 + i * 0.35; u = ease(seg(lt, t0, t0 + 1.8))
        x = 260 + i * 70 - 600 * u; a = 1 - clamp((u - 0.8) / 0.2)
        if a <= 0: continue
        person(c, x, 1290, 0.5, {"top": hexc("#3A3F4E"), "look": -1, "arm_r": 0.3 * math.sin(lt * 8 + i), "arm_l": -0.3 * math.sin(lt * 8 + i), "smile": -0.4}, a * 0.85)
        if lt > t0: tag(c, "SOLD", x, 990, RED, a * clamp(seg(lt, t0, t0 + 0.2)))
    # you: holding the pile, padlock lands on "you held"
    tH = d - 1.2
    person(c, 760, 1290, 0.95, {"arm_r": -0.9, "fore_r": 1.6, "arm_l": 0.9, "fore_l": -1.6, "look": -0.3, "smile": 0.2 + 0.5 * ease(seg(lt, tH, tH + 0.3)),
                                "blink": 1.0 if (g % 2.4) < 0.1 else 0})
    pile(c, 760, 1000, 0.9, 1, 3.5, 0.25)
    if lt > tH:
        u = seg(lt, tH, tH + 0.25); yy = 900 - 500 * (1 - u * u)
        c.set_source_rgba(*PAPER, 1); c.set_line_width(10); c.new_sub_path(); c.arc(760, yy - 26, 26, math.pi, 0); c.stroke()
        rrect(c, 722, yy - 26, 76, 64, 10); c.set_source_rgb(*GOLD); c.fill()
        c.arc(760, yy + 4, 7, 0, 6.2832); c.set_source_rgb(*BASE); c.fill()
        k = eout(seg(lt, tH + 0.2, tH + 0.5)); text(c, "YOU HELD", 760, 700, 60, GOLD, k)
    flash(c, lt, tH + 0.25, GOLD, 0.15)


def s6(c, lt, d, g):
    backdrop(c, g, 0.3, "#101A16")
    tP = d * 0.55
    if lt < tP + 0.3:
        a = 1 - clamp(seg(lt, tP, tP + 0.3))
        upto = 2015.95 + (2026.97 - 2015.95) * ease(seg(lt, 0.0, tP - 0.4))
        tag(c, "TODAY  ·  DEC 2026" if upto > 2026.9 else f"YEAR {int(upto)}", 540, 250, GOLD, a)
        c.save(); c.push_group()
        text(c, "GOLD  $ PER OUNCE", 110, 560, 28, SAGE, 1, BODY, True, align="l", track=2)
        hx, hy = chart(c, upto, 1, labels=[(2015.95, "$1,050", RED, 70)])
        if upto > 2016.8: text(c, f"${price(upto):,.0f}", min(hx, 830), hy - 40, 54, GOLD, clamp(upto - 2016.8))
        c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()
    if lt > tP:
        k = eout(seg(lt, tP, tP + 0.4))
        val = lerp(OZ * 1050, 12800, ease(seg(lt, tP + 0.2, d - 0.5)))
        def scr(c, x, y, w, h, a):
            vgrad(c, x, y, w, h, hexc("#10121C"), hexc("#090A10"))
            text(c, "MY GOLD  ·  3.5 OZ", x + w / 2, y + 140, 26, SAGE, a, BODY, True, track=3)
            text(c, "${:,.0f}".format(12800 if lt > d - 0.5 else val), x + w / 2, y + 290, 84, GOLD, a)
            text(c, "BOUGHT FOR $1,000", x + w / 2, y + 350, 24, PAPER, 0.7 * a, BODY, True, track=2)
            for i in range(26):   # little bar sparkline
                yr = 2000 + i
                hh = 220 * price(yr + 0.5) / 5000; xx = x + 40 + i * (w - 80) / 26
                rrect(c, xx, y + 650 - hh, (w - 80) / 26 - 4, hh, 3)
                c.set_source_rgba(*(GOLD if i < int(26 * clamp(seg(lt, tP, d - 0.3))) else PAPER), (0.9 if i < int(26 * clamp(seg(lt, tP, d - 0.3))) else 0.12) * a); c.fill()
            rrect(c, x + 40, y + 700, w - 80, 70, 18); c.set_source_rgba(*LIME, 0.18 * a); c.fill()
            text(c, "+1,180%", x + w / 2, y + 748, 36, LIME, a, BODY, True)
        phone(c, 540, 780 + 80 * (1 - k), 400, k, scr, 0.04 * math.sin(lt * 3))
        rain(c, lt, d - 0.8, 18, 6, "bill", y_end=1300)


def s7(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.06, 1.0, 540, 1000)
    room(c, g)
    spotlight(c, 540, 0, 1290, 160, 560, g, 0.22)
    nod = 0.2 * math.sin(lt * 4)
    person(c, 400, 1290, 1.0, {"arm_r": -0.9, "fore_r": 1.6 + 0.2 * math.sin(lt * 3), "arm_l": 0.3, "look": 0.4 + nod * 0.3, "smile": 0.8, "blink": 1.0 if (g % 2.7) < 0.12 else 0})
    pile(c, 700, 1080, 1.3, 1, 3.5, 0.25 + 0.1 * math.sin(lt * 4))
    c.restore()
    headline(c, "WOULD YOU", "HAVE HELD?", GOLD, lt)
    k = back(seg(lt, 0.2, 0.6)); a = clamp(seg(lt, 0.2, 0.4))
    c.save(); c.translate(540, 600); c.scale(max(k, 0.02) * 0.85, max(k, 0.02) * 0.85)
    card(c, -260, -95, 520, 190, "$1,000 → $12,800", "12.8 TIMES  ·  2000 TO 2026", GOLD, a, 68); c.restore()
    if lt > d * 0.45:
        k = back(seg(lt, d * 0.45, d * 0.45 + 0.4)); a = clamp(seg(lt, d * 0.45, d * 0.45 + 0.25))
        c.save(); c.translate(540, 1150); c.scale(max(k, 0.02), max(k, 0.02))
        glow(c, 0, 0, 360, GOLD, 0.15 * a)
        rrect(c, -300, -64, 600, 128, 64); c.set_source_rgba(*GOLD, a); c.fill()
        text(c, "COMMENT + SHARE", 0, 22, 60, BASE, a)
        c.restore()


def sfx(starts, durs):
    s0 = starts[0]
    out = [(s - 0.22, "whoosh", -24) for s in starts[1:]]
    out += [(starts[1] + durs[1] * 0.45 + i * 0.35 + 0.2, "coin", -26) for i in range(4)]
    out += [(starts[4] + 0.2, "crash", -20), (starts[5] + durs[5] - 1.0, "chest", -22), (starts[6] + durs[6] - 0.8, "register", -22)]
    return out


EP = {"voice": "gold2000", "lines": LINES, "tempo": 1.08, "lead": 0.2, "gap": 0.16, "tail": 1.0,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m06_news_pulse.mp3", "music_vol": 0.16, "sfx": sfx,
      "keys": ("gold", "forgot", "ounce", "ounces", "nobody", "pile", "crashed", "gone", "held", "today", "waiting", "crash")}

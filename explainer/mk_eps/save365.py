"""WHAT IF you saved $1 on 1 January, $2 on 2 January ... $365 on 31 December (the 365 day saving challenge), made for New Year 2027.
Math (2027 has 365 days): 1 + 2 + ... + 365 = 365 x 366 / 2 = $66,795. January = 1..31 = $496. 1 June = day 152 (31+28+31+30+31 = 151),
so every day from June costs $152 or more. December = days 335..365 = 31 x (335 + 365) / 2 = $10,850. In cents: $667.95."""
import math, random
from mk import *
from mk_eps.trillion import cam, room
from mk_eps.hundred import jar

LINES = ["What if you saved one dollar on January first... two dollars on the second... and kept going all year?",
         "January is easy. Just 496 dollars.",
         "From June, every single day costs over 150 dollars.",
         "Then December hits. 10,850 dollars in one month. That's where most people quit.",
         "But make it to day 365... and you've saved 66,795 dollars.",
         "The trick? Print a grid from 1 to 365. Each day, cross off any number. Small ones on tight days, big ones on payday.",
         "Too much? Play it in cents. You still end the year with almost 668 dollars.",
         "Dollars or cents? Comment below, and send this to the friend doing it with you."]

MONTHS = [("JANUARY", 31), ("FEBRUARY", 28), ("MARCH", 31), ("APRIL", 30), ("MAY", 31), ("JUNE", 30), ("JULY", 31), ("AUGUST", 31),
          ("SEPTEMBER", 30), ("OCTOBER", 31), ("NOVEMBER", 30), ("DECEMBER", 31)]


def tri(n): return n * (n + 1) // 2


def date_of(day):
    d = day
    for m, L in MONTHS:
        if d <= L: return m, d
        d -= L
    return "DECEMBER", 31


def blink(g, o=0): return 1.0 if (g + o) % 2.6 < 0.1 else 0


def calpage(c, x, y, s, month, day, a=1.0, rot=0.0, amt=None):
    """desk calendar page: red top band with the month, big day number, the amount saved that day under it"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.save(); c.translate(6, 10); rrect(c, -110, -130, 220, 260, 18); c.set_source_rgba(0, 0, 0, 0.35 * a); c.fill(); c.restore()
    rrect(c, -110, -130, 220, 260, 18); c.set_source_rgba(*PAPER, a); c.fill()
    c.save(); rrect(c, -110, -130, 220, 260, 18); c.clip(); c.set_source_rgba(*RED, a); c.rectangle(-110, -130, 220, 62); c.fill(); c.restore()
    for sx in (-50, 50): c.arc(sx, -130, 9, 0, 6.2832); c.set_source_rgba(*BRONZE, a); c.fill()
    text(c, month, 0, -86, 28, PAPER, a, BODY, True, track=2)
    text(c, str(day), 0, 48, 120, BASE, a)
    if amt is not None: text(c, amt, 0, 106, 32, BRONZE, a, BODY, True)
    c.restore()


def counter_card(c, v, y, col, a=1.0, sub="SAVED SO FAR", size=118, w=620, h=190):
    card(c, 540 - w / 2, y - h / 2, w, h, "${:,.0f}".format(v), sub, col, a, size)


def firework(c, x, y, lt, t0, col, n=14, r=150, dur=1.1):
    u = (lt - t0) / dur
    if not (0 <= u <= 1): return
    k = eout(u)
    for i in range(n):
        ang = i / n * 6.2832
        for j in range(3):
            kk = max(0, k - j * 0.08)
            px, py = x + math.cos(ang) * r * kk, y + math.sin(ang) * r * kk + 60 * u * u
            c.arc(px, py, 5 - j * 1.3, 0, 6.2832); c.set_source_rgba(*col, (1 - u) * (1 - j * 0.3)); c.fill()
    glow(c, x, y, r * 0.8, col, 0.25 * (1 - u))


# ---------------- scenes ----------------
def s0(c, lt, d, g):
    # HOOK: calendar pages rip off every 0.42 s with a coin into the jar each time, then the year races to day 365 and $66,795 slams in
    slow = [0.3 + i * 0.42 for i in range(5)]                      # days 1..5 on the words "one dollar... two dollars"
    t_race = slow[-1] + 0.45; t_end = d - 0.9
    if lt < t_race: day = sum(1 for t in slow if lt >= t)
    else: day = int(lerp(5, 365, ease(seg(lt, t_race, t_end))) )
    day = max(1, day)
    hits = slow + [t_end]
    z = punch(lt, hits, 0.045); sx, sy = shake(lt, t_end, t_end + 0.4, 12)
    c.save(); apply_punch(c, z, 540, 950, sx, sy)
    c.save(); cam(c, lt, d, 1.0, 1.08, 540, 1000)
    room(c, g)
    spotlight(c, 540, 0, 1290, 160, 620, g, 0.2 + 0.1 * clamp(seg(lt, t_end, t_end + 0.2)))
    rrect(c, 120, 1060, 840, 26, 8); c.set_source_rgb(*hexc("#5A4330")); c.fill()         # desk
    vgrad(c, 140, 1086, 800, 204, hexc("#3E2E22"), hexc("#21180F"))
    cheer = ease(seg(lt, t_end, t_end + 0.3))
    person(c, 250, 1290, 1.05, {"arm_r": lerp(-0.6, 2.4, cheer), "fore_r": lerp(1.6, 0.6, cheer), "arm_l": lerp(0.15, -2.4, cheer), "fore_l": lerp(-0.2, -0.6, cheer),
                                "look": 0.6 * (1 - cheer), "smile": 0.3 + 0.7 * cheer, "blink": blink(g)})
    # jar on the desk, filling with the running total
    tot = tri(day)
    jar(c, 790, 1060, 230, 330, 0.05 + 0.95 * tot / 66795)
    # calendar page on the desk + the page that rips off and flies away
    m, dd = date_of(day)
    calpage(c, 540, 930, 0.9, m, dd, 1.0, 0.0, f"+${day}")
    for t in slow:
        u = (lt - t + 0.42) / 0.5
        if 0 <= u <= 1 and t > slow[0]:
            pm, pd = date_of(sum(1 for q in slow if q < t))
            calpage(c, 540 + 420 * u, 930 - 380 * u + 500 * u * u, 0.9, pm, pd, 1 - u, 1.6 * u)
        cu = (lt - t) / 0.3
        if 0 <= cu <= 1: coin(c, 790, 640 + 380 * cu * cu, lt * 14, 1.3)
        if 0.3 <= lt - t <= 0.7: rings(c, 790, 900, lt, t + 0.3, t + 0.7, GOLD)
    if t_race < lt < t_end:   # pages blur past while the year races
        for k in range(3):
            u = ((lt * 3.2 + k / 3) % 1)
            calpage(c, 540 + 460 * u, 930 - 300 * u, 0.9, *date_of(max(1, day - k)), a=(1 - u) * 0.8, rot=1.4 * u)
    c.restore()
    burst(c, lt, t_end, 790, 760, 18, 6, "coin", spread=700, up=1200)
    c.restore()
    headline(c, "WHAT IF YOU SAVED", "$1 MORE EVERY DAY?", GOLD, lt)
    a = eout(seg(lt, 0.3, 0.5))
    tag(c, f"DAY {day}  ·  ${tot:,} SAVED", 540, 490, GOLD if day == 365 else PAPER, a)
    if lt > t_end:
        k = back(seg(lt, t_end, t_end + 0.35)); aa = clamp(seg(lt, t_end, t_end + 0.2))
        c.save(); c.translate(540, 640); c.scale(max(k, 0.02) * 0.85, max(k, 0.02) * 0.85)
        card(c, -260, -85, 520, 170, "$66,795?", "BY DAY 365", GOLD, aa, 104); c.restore()
    flash(c, lt, t_end, GOLD, 0.3)


def month_grid(c, x0, y0, n, start_amt, shown, cell=118, cols=7, hot=GOLD, a=1.0, lt=0.0):
    """a month as a grid of cells, each with that day's dollar amount; 'shown' cells are filled (ticked)"""
    for i in range(n):
        cx, cy = x0 + (i % cols) * cell, y0 + (i // cols) * (cell * 0.82)
        on = i < shown
        k = clamp(shown - i) if on else 0
        rrect(c, cx, cy, cell - 12, cell * 0.82 - 12, 12)
        c.set_source_rgba(*(hot if on else NIGHT), (0.85 * k + 0.0) * a if on else 0.9 * a); c.fill_preserve()
        c.set_source_rgba(*PAPER, 0.14 * a); c.set_line_width(2); c.stroke()
        text(c, f"${start_amt + i}", cx + (cell - 12) / 2, cy + (cell * 0.82 - 12) / 2 + 13, 34 if start_amt + i < 100 else 30, BASE if on else SAGE, a, BODY, True)


def s1(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.05, 540, 900); room(c, g, 0.45); c.restore()
    c.set_source_rgba(*BASE, 0.55); c.paint()
    headline(c, None, "JANUARY", LIME, lt, y=210)
    shown = 31 * ease(seg(lt, 0.2, d - 0.5))
    month_grid(c, 135, 470, 31, 1, shown, hot=LIME, a=eout(seg(lt, 0, 0.3)))
    v = tri(int(shown)) if shown >= 1 else 0
    if int(shown) >= 31: v = 496
    counter_card(c, v, 1090, LIME, 1.0, "SAVED IN JANUARY")
    if lt > d - 0.9:
        k = back(seg(lt, d - 0.9, d - 0.55)); c.save(); c.translate(820, 975); c.rotate(-0.12); c.scale(max(k, 0.02), max(k, 0.02))
        rrect(c, -95, -38, 190, 76, 14); c.set_source_rgba(*LIME, 1); c.fill(); text(c, "EASY", 0, 22, 56, BASE); c.restore()


def s2(c, lt, d, g):
    # the whole year as 365 bars that grow left to right, June onwards lit gold over a $150 line
    vgrad(c, 0, 0, W, H, hexc("#141420"), BASE)
    window(c, 90, 330, 900, 900, g, 0.3); c.set_source_rgba(*BASE, 0.62); c.paint()
    spotlight(c, 540, 0, 1240, 160, 700, g, 0.1)
    x0, x1, base, top = 110, 930, 1150, 560
    upto = int(lerp(1, 365, ease(seg(lt, 0.1, d * 0.75))))
    bw = (x1 - x0) / 365
    for i in range(1, upto + 1):
        h_ = (base - top) * i / 365; x = x0 + (i - 1) * bw
        col = GOLD if i >= 152 else SAGE
        c.set_source_rgba(*col, 0.9 if i >= 152 else 0.5); c.rectangle(x, base - h_, bw * 0.75, h_); c.fill()
    c.set_source_rgba(*PAPER, 0.3); c.set_line_width(2); c.move_to(x0 - 10, base); c.line_to(x1 + 10, base); c.stroke()
    # $150 line
    y150 = base - (base - top) * 150 / 365
    c.set_source_rgba(*RED, 0.85); c.set_line_width(3); c.set_dash([14, 10]); c.move_to(x0, y150); c.line_to(x1, y150); c.stroke(); c.set_dash([])
    text(c, "$150 A DAY", x0 + 6, y150 - 14, 30, RED, 1, BODY, True, align="l")
    for i, (m, _) in enumerate(MONTHS):
        if i % 2 == 0:
            sd = sum(L for _, L in MONTHS[:i]); text(c, m[:3], x0 + (sd + 15) * bw, base + 44, 26, SAGE, 1, BODY, True)
    # marker on 1 June
    if upto >= 152:
        k = back(seg(lt, d * 0.75 * (151 / 364) + 0.1, d * 0.75 * (151 / 364) + 0.5))
        xm = x0 + 151 * bw; ym = base - (base - top) * 152 / 365
        c.arc(xm, ym, 12 * max(k, 0.02), 0, 6.2832); c.set_source_rgba(*GOLD, 1); c.fill()
        rings(c, xm, ym, lt, d * 0.75 * (151 / 364) + 0.1, d, GOLD)
    tag(c, f"DAY {upto}  ·  ${upto} THAT DAY", 540, 470, GOLD if upto >= 152 else PAPER)
    if lt > d * 0.6:
        k = back(seg(lt, d * 0.6, d * 0.6 + 0.4)); aa = clamp(seg(lt, d * 0.6, d * 0.6 + 0.25))
        c.save(); c.translate(380, 360); c.scale(max(k, 0.02) * 0.75, max(k, 0.02) * 0.75); card(c, -240, -80, 480, 160, "$152+", "EVERY DAY FROM 1 JUNE", GOLD, aa, 92); c.restore()


def s3(c, lt, d, g):
    sh = shake(lt, 0.15, 0.55, 10)
    c.save(); apply_punch(c, punch(lt, (0.15, d * 0.62), 0.05), 540, 900, *sh)
    c.save(); cam(c, lt, d, 1.0, 1.05, 540, 900); room(c, g, 0.4); c.restore()
    c.set_source_rgba(*BASE, 0.5); c.paint()
    k0 = back(seg(lt, 0.0, 0.35))
    c.save(); c.translate(540, 260 + 40 * (1 - k0)); c.scale(max(k0, 0.02), max(k0, 0.02))
    rrect(c, -260, -60, 520, 100, 18); c.set_source_rgba(*RED, 1); c.fill(); text(c, "DECEMBER", 0, 22, 76, PAPER); c.restore()
    shown = 31 * ease(seg(lt, 0.3, d * 0.6))
    month_grid(c, 135, 400, 31, 335, shown, hot=RED)
    v = 10850 if int(shown) >= 31 else (sum(range(335, 335 + int(shown))))
    counter_card(c, v, 1070, RED, 1.0, "SAVED IN DECEMBER ALONE")
    c.restore()
    if lt > d * 0.62:
        k = back(seg(lt, d * 0.62, d * 0.62 + 0.35)); aa = clamp(seg(lt, d * 0.62, d * 0.62 + 0.2))
        c.save(); c.translate(540, 760); c.rotate(-0.14); c.scale(max(k, 0.02) * (2.2 - 1.2 * k if k < 1 else 1), max(k, 0.02) * (2.2 - 1.2 * k if k < 1 else 1))
        rrect(c, -330, -70, 660, 140, 16); c.set_source_rgba(*WINE, 0.85 * aa); c.fill_preserve(); c.set_source_rgba(*RED, aa); c.set_line_width(8); c.stroke()
        text(c, "MOST PEOPLE QUIT HERE", 0, 24, 64, PAPER, aa); c.restore()
    flash(c, lt, d * 0.62, RED, 0.2)


def s4(c, lt, d, g):
    tz = d * 0.55
    c.save(); apply_punch(c, punch(lt, (tz,), 0.07), 540, 900, *shake(lt, tz, tz + 0.4, 10))
    c.save(); cam(c, lt, d, 1.0, 1.08, 540, 1000)
    room(c, g)
    spotlight(c, 540, 0, 1290, 160, 620, g, 0.22)
    for i, (fx, fy, col) in enumerate([(300, 520, GOLD), (760, 470, LIME), (560, 620, RED), (380, 430, PAPER), (820, 600, GOLD)]):
        firework(c, fx, fy, lt, tz + 0.1 + i * 0.35, col)
    cheer = ease(seg(lt, tz, tz + 0.3))
    jump = math.sin(math.pi * seg(lt, tz, tz + 0.45)) * 60
    person(c, 280, 1290 - jump, 1.15, {"arm_r": lerp(-0.2, 2.4, cheer) + 0.15 * math.sin(g * 9) * cheer, "fore_r": lerp(0.3, 0.6, cheer),
                                        "arm_l": lerp(0.15, -2.4, cheer) - 0.15 * math.sin(g * 9) * cheer, "fore_l": lerp(-0.2, -0.6, cheer),
                                        "look": 0.5 * (1 - cheer), "smile": 0.4 + 0.6 * cheer, "blink": blink(g)})
    fill = lerp(0.6, 1.0, ease(seg(lt, 0.2, tz)))
    jar(c, 760, 1290, 300, 470, fill)
    for i in range(5):
        u = ((g * 1.4 + i / 5) % 1); coin(c, 760 + (i - 2) * 40, lerp(700, 860, u), g * 9 + i, 1.0, 1 - u)
    c.restore()
    rain(c, lt, tz, 22, 9, "coin")
    c.restore()
    day = int(lerp(330, 365, ease(seg(lt, 0.2, tz))))
    text(c, f"DAY {day}", 540, 300, 92, PAPER, eout(seg(lt, 0, 0.3)))
    v = 66795 if day >= 365 else tri(day)
    k = punch(lt, (tz,), 0.12)
    c.save(); c.translate(540, 520); c.scale(k, k); c.translate(-540, -520)
    counter_card(c, v, 520, GOLD, 1.0, "SAVED IN ONE YEAR", 128, 660, 200); c.restore()
    flash(c, lt, tz, GOLD, 0.3)


def s5(c, lt, d, g):
    # the trick: a 1..365 grid, crossed off in any order; a small number on a tight day, a big one on payday
    vgrad(c, 0, 0, W, H, hexc("#141420"), BASE)
    window(c, 90, 330, 900, 900, g, 0.3); c.set_source_rgba(*BASE, 0.6); c.paint()
    spotlight(c, 540, 0, 1240, 200, 900, g, 0.1)
    headline(c, None, "THE TRICK", GOLD, lt, y=200)
    cols, rows = 19, 20; cw, chh = 44, 35; x0, y0 = 540 - cols * cw / 2, 405
    tA, tB, tC = 0.2, d * 0.36, d * 0.62
    appear = 365 * ease(seg(lt, tA, tB - 0.3))
    order = list(range(1, 366)); random.Random(11).shuffle(order)
    order = [n for n in order if n not in (3, 340)]
    ncross = int(lerp(0, 120, ease(seg(lt, tB, d - 0.2))))
    crossed = set(order[:ncross])
    if lt > tC + 0.6: crossed.add(3)
    if lt > d * 0.82: crossed.add(340)
    for n in range(1, 366):
        i = n - 1; cx, cy = x0 + (i % cols) * cw, y0 + (i // cols) * chh
        if n > appear: continue
        on = n in crossed
        rrect(c, cx + 2, cy + 2, cw - 4, chh - 4, 5); c.set_source_rgba(*(NAVY if not on else lerp3(NIGHT, BASE, 0.3)), 0.95); c.fill()
        text(c, str(n), cx + cw / 2, cy + chh / 2 + 7, 18, PAPER if not on else SAGE, 0.9 if not on else 0.5, BODY, True)
        if on:
            c.set_source_rgba(*GOLD, 0.9); c.set_line_width(3); c.move_to(cx + 8, cy + 8); c.line_to(cx + cw - 8, cy + chh - 8); c.stroke()
    def callout(n, t0, label, col, side):
        if lt < t0: return
        i = n - 1; cx, cy = x0 + (i % cols) * cw + cw / 2, y0 + (i // cols) * chh + chh / 2
        k = back(seg(lt, t0, t0 + 0.4)); a = clamp(seg(lt, t0, t0 + 0.25))
        c.new_sub_path(); c.arc(cx, cy, 30 + 6 * math.sin(lt * 8), 0, 6.2832); c.set_source_rgba(*col, a); c.set_line_width(5); c.stroke()
        bx, by = (300, 1168) if side < 0 else (780, 1168)
        c.set_source_rgba(*col, 0.6 * a); c.set_line_width(3); c.move_to(cx, cy + 30); c.line_to(bx, by - 70); c.stroke()
        c.save(); c.translate(bx, by); c.scale(max(k, 0.02), max(k, 0.02))
        rrect(c, -165, -62, 330, 124, 20); c.set_source_rgba(*NIGHT, 0.95 * a); c.fill_preserve(); c.set_source_rgba(*col, a); c.set_line_width(3); c.stroke()
        text(c, f"${n}", 0, 14, 64, col, a); text(c, label, 0, 48, 22, SAGE, a, BODY, True, track=2); c.restore()
    callout(3, tC, "TIGHT DAY", PAPER, -1)
    callout(340, d * 0.82, "PAYDAY", GOLD, 1)
    tag(c, f"{len(crossed)} DONE  ·  SAME $66,795 TOTAL" if lt > tB else "1 TO 365", 540, 372, GOLD if lt > tB else PAPER)
    # pen moving over the grid while crossing
    if tB < lt:
        n = order[max(0, ncross - 1)]; i = n - 1
        px, py = x0 + (i % cols) * cw + cw - 4, y0 + (i // cols) * chh + chh - 4
        c.save(); c.translate(px, py); c.rotate(0.6)
        rrect(c, -8, -90, 16, 90, 6); c.set_source_rgba(*GOLD, 1); c.fill(); c.move_to(-8, 0); c.line_to(8, 0); c.line_to(0, 16); c.close_path(); c.set_source_rgba(*PAPER, 1); c.fill()
        c.restore()


def s6(c, lt, d, g):
    # two jars: DOLLARS ($66,795) vs CENTS ($667.95), the cents jar fills as the counter rolls
    c.save(); cam(c, lt, d, 1.0, 1.05, 540, 1000)
    room(c, g, 0.5); c.restore()
    c.set_source_rgba(*BASE, 0.35); c.paint()
    spotlight(c, 300, 0, 1200, 120, 420, g, 0.12, PAPER); spotlight(c, 780, 0, 1200, 120, 420, g, 0.18)
    headline(c, "TOO MUCH?", "PLAY IT IN CENTS", GOLD, lt, y=230)
    jar(c, 300, 1150, 250, 400, 1.0, 0.55 * eout(seg(lt, 0, 0.4)), label="IN DOLLARS")
    text(c, "$66,795", 300, 690, 64, PAPER, 0.55 * eout(seg(lt, 0, 0.4)))
    fill = ease(seg(lt, 0.4, d - 1.0))
    jar(c, 780, 1150, 250, 400, 0.04 + 0.4 * fill, 1.0, label="IN CENTS")
    for i in range(4):
        u = ((g * 1.6 + i / 4) % 1); coin(c, 780 + (i - 1.5) * 34, lerp(760, 1100 - 400 * 0.4 * fill, u), g * 8 + i, 0.7, 1 - u * 0.4)
    v = 667.95 * fill
    text(c, "${:,.2f}".format(v), 780, 690, 64, GOLD, eout(seg(lt, 0.3, 0.6)))
    if lt > d - 1.2:
        k = back(seg(lt, d - 1.2, d - 0.85)); c.save(); c.translate(540, 560); c.scale(max(k, 0.02), max(k, 0.02))
        tag(c, "1 CENT, 2 CENTS ... $3.65 ON 31 DEC", 0, 0, PAPER); c.restore()


def s7(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.06, 1.0, 540, 1000)
    room(c, g)
    for i, (fx, fy, col) in enumerate([(240, 620, GOLD), (840, 560, LIME), (520, 500, RED), (300, 700, PAPER)]):
        firework(c, fx, fy, lt % 2.4, 0.2 + i * 0.5, col, r=120)
    spotlight(c, 540, 0, 1290, 160, 560, g, 0.2)
    person(c, 540, 1290, 1.4, {"phone": True, "arm_r": -0.35, "fore_r": 1.9 + 0.08 * math.sin(g * 5), "arm_l": 0.12, "fore_l": -0.1,
                                "look": 0.2 * math.sin(g * 1.5), "blink": blink(g), "smile": 0.8})
    c.restore()
    headline(c, "DOLLARS", "OR CENTS?", GOLD, lt)
    if lt > 1.4:
        k = back(seg(lt, 1.4, 1.9)); a = clamp(seg(lt, 1.4, 1.7))
        c.save(); c.translate(540, 1110); c.scale(max(k, 0.02), max(k, 0.02))
        glow(c, 0, 0, 360, GOLD, 0.15 * a)
        rrect(c, -300, -64, 600, 128, 64); c.set_source_rgba(*GOLD, a); c.fill()
        text(c, "COMMENT + SHARE", 0, 22, 60, BASE, a)
        c.restore()


def sfx(starts, durs):
    out = [(s - 0.22, "whoosh", -24) for s in starts[1:]]
    s0, d0 = starts[0], durs[0]
    for i in range(5): out.append((s0 + 0.3 + i * 0.42 + 0.3, "coin", -26))
    out.append((s0 + d0 - 0.9, "coins_pour", -22))
    out.append((starts[3] + durs[3] * 0.62, "stomp", -20))
    out.append((starts[4] + durs[4] * 0.55, "register", -20))
    return out


EP = {"voice": "save3652", "lines": LINES, "tempo": 1.05, "lead": 0.25, "gap": 0.2, "tail": 1.2,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m06_news_pulse.mp3", "music_vol": 0.16, "sfx": sfx,
      "keys": ("dollar", "january", "june", "december", "quit", "trick", "grid", "payday", "cents", "comment")}

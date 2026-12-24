"""WHAT IF someone gave you $1,000 for Christmas ten years ago (Christmas 2016). Facts checked 25 Dec 2026 (Dubai):
THEN  S&P 500 close 23 Dec 2016 = 2,263.79. Gold spot 23 Dec 2016 = $1,134.80 (APMEX daily report). Bitcoin Christmas Eve 2016 about $899
      (Yahoo Finance / Benzinga Christmas Eve price list). US CPI-U Dec 2016 = 241.432.
NOW   S&P 500 close 24 Dec 2026 = 7,430.93 (Yahoo Finance live blog 24 Dec). Gold spot $3,647.41 (USA TODAY via Yahoo, 24 Dec).
      Bitcoin $48,178.59 (Fortune, 24 Dec 06:30 ET; later $48,980, Yahoo). ATH $126,198.07 on 6 Oct 2025 (Fortune). CPI-U Nov 2026 = 336.040 (BLS).
MATHS cash buys 1000 x 241.432 / 336.040 = $718 -> "about $720" (prices up 39%).
      gold 1000 x 3647.41 / 1134.80 = $3,214 -> "about $3,200". stocks 1000 x 7430.93 / 2263.79 = $3,283 -> "about $3,300" (price only, before dividends).
      bitcoin 1000 / 899 = 1.1123 BTC x 48,178 = $53,590 (x 48,980 = $54,480) -> "about $54,000". Peak 1.1123 x 126,198 = $140,370 -> "$140K".
      Now vs peak: 48,178 / 126,198 = 0.382 -> down 62% ("lost over half"). Earlier crashes: Dec 2017 ~$19,800 to Dec 2018 ~$3,200 (-84%),
      Nov 2021 ~$69,000 to Nov 2022 ~$15,500 (-77%) -> "more than 75 percent, twice". Our own characters, no real people."""
import math, random
from mk import *

LINES = ["What if someone gave you 1,000 dollars for Christmas... ten years ago?",
         "Four friends get the same gift. One keeps the cash. One buys gold. One buys stocks. One buys bitcoin.",
         "Today, the cash still says 1,000. But it only buys what 720 dollars bought back then.",
         "Gold grew to about 3,200 dollars. The stock market, about 3,300.",
         "And bitcoin? About 54 thousand dollars.",
         "But it crashed more than 75 percent, twice. Last year your gift hit 140 thousand... then lost over half.",
         "Holding through that is brutal. And nobody knows what comes next.",
         "Which friend would you be? Comment cash, gold, stocks or bitcoin."]

F_CASH = {"top": hexc("#3B4A6B"), "hair": "messy"}
F_GOLD = {"top": hexc("#6B4E2E"), "hoodie": False, "shirt": PAPER, "hair": "short", "hair_col": hexc("#3A2A20"), "glasses": True}
F_STOCK = {"top": hexc("#2E4A3A"), "hoodie": False, "shirt": hexc("#DCE3EC"), "hair": "slick"}
F_BTC = {"top": hexc("#5A2E3A"), "hair": "messy", "hair_col": hexc("#4A3020")}
FRIENDS = [("CASH", F_CASH, SAGE), ("GOLD", F_GOLD, GOLD), ("STOCKS", F_STOCK, LIME), ("BITCOIN", F_BTC, hexc("#E8A33D"))]
FX = [150, 390, 630, 860]


def cam(c, lt, d, z0=1.0, z1=1.07, cx=540, cy=900):
    k = ease(lt / max(d, 0.1)); z = lerp(z0, z1, k); c.translate(cx, cy); c.scale(z, z); c.translate(-cx, -cy)


def room(c, g, dim=1.0):
    vgrad(c, 0, 0, W, H, lerp3(NIGHT, NAVY, 0.25), BASE)
    window(c, 120, 330, 840, 760, g, dim)
    floor(c, 1290)
    c.set_source_rgba(*BRONZE, 0.25 * dim); c.rectangle(0, 1270, W, 6); c.fill()


def tree(c, x, y, s, g, a=1.0):
    """small christmas tree with twinkling lights"""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(*hexc("#4A3424"), a); c.rectangle(-14, -40, 28, 40); c.fill()
    for i, (w_, y0) in enumerate([(150, -40), (120, -120), (88, -190)]):
        c.move_to(-w_, y0); c.line_to(w_, y0); c.line_to(0, y0 - 130); c.close_path()
        c.set_source_rgba(*lerp3(hexc("#1F4A36"), hexc("#2F6A4A"), i / 2), a); c.fill()
    r = random.Random(3)
    for k in range(22):
        yy = -50 - r.random() * 260; half = 140 * (1 + yy / 330); xx = r.uniform(-half, half) * 0.8
        on = 0.5 + 0.5 * math.sin(g * 4 + k * 1.7)
        col = (GOLD, RED, PAPER)[k % 3]
        glow(c, xx, yy, 14, col, 0.5 * on * a); c.arc(xx, yy, 4, 0, 6.2832); c.set_source_rgba(*col, (0.5 + 0.5 * on) * a); c.fill()
    c.move_to(0, -345);
    for k in range(10):
        ang = -math.pi / 2 + k * math.pi / 5; rr = 22 if k % 2 == 0 else 9
        c.line_to(math.cos(ang) * rr, -330 + math.sin(ang) * rr)
    c.close_path(); c.set_source_rgba(*GOLD, a); c.fill()
    c.restore()


def giftbox(c, x, y, s, lid=0.0, a=1.0, col=RED):
    """gift box, feet at (x, y); lid 0 closed .. 1 flown off"""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.save(); c.scale(1, 0.18); glow(c, 0, 0, 110, (0, 0, 0), 0.5 * a); c.restore()
    rrect(c, -80, -130, 160, 130, 8); c.set_source_rgba(*col, a); c.fill()
    c.set_source_rgba(*lerp3(col, BASE, 0.35), a); c.rectangle(30, -130, 50, 130); c.fill()
    c.set_source_rgba(*GOLD, a); c.rectangle(-12, -130, 24, 130); c.fill()
    la = a * (1 - seg(lid, 0.55, 1.0)); a_box = a; a = la
    lx, ly, lr = 0, -150 - 260 * math.sin(math.pi * 0.5 * lid) + 120 * lid * lid, 1.6 * lid
    c.save(); c.translate(lx - 330 * lid, ly); c.rotate(-lr)
    rrect(c, -92, -20, 184, 40, 8); c.set_source_rgba(*lerp3(col, PAPER, 0.1), a); c.fill()
    c.set_source_rgba(*GOLD, a); c.rectangle(-12, -20, 24, 40); c.fill()
    for sx in (-1, 1):
        c.save(); c.translate(sx * 24, -26); c.scale(sx, 1)
        c.move_to(-14, 6); c.curve_to(10, -40, 50, -20, 18, 6); c.close_path(); c.set_source_rgba(*GOLD, a); c.fill(); c.restore()
    c.restore(); a = a_box; c.restore()


def calpage(c, x, y, year, flip=0.0, a=1.0, sub="DEC 25"):
    """desk calendar page; flip 0..1 tears the page upward"""
    c.save(); c.translate(x, y)
    rrect(c, -130, -150, 260, 300, 18); c.set_source_rgba(*PAPER, a); c.fill()
    rrect(c, -130, -150, 260, 80, 18); c.set_source_rgba(*RED, a); c.fill(); c.set_source_rgba(*RED, a); c.rectangle(-130, -100, 260, 30); c.fill()
    text(c, sub, 0, -95, 40, PAPER, a, BODY, True, track=3)
    text(c, str(year), 0, 70, 120, BASE, a)
    for sx in (-70, 70): c.arc(sx, -150, 10, 0, 6.2832); c.set_source_rgba(*BRONZE, a); c.fill()
    c.restore()


def btc(c, x, y, r, a=1.0, spin=0.0):
    c.save(); c.translate(x, y); c.scale(max(0.15, abs(math.cos(spin))), 1)
    glow(c, 0, 0, r * 1.8, hexc("#E8A33D"), 0.25 * a)
    c.arc(0, 0, r, 0, 6.2832); c.set_source_rgba(*hexc("#B87A22"), a); c.fill()
    c.arc(0, -r * 0.05, r * 0.92, 0, 6.2832); c.set_source_rgba(*hexc("#E8A33D"), a); c.fill()
    c.set_source_rgba(*PAPER, a); c.set_line_width(r * 0.08)
    for sx in (-0.12, 0.08):
        c.move_to(r * sx, -r * 0.62); c.line_to(r * sx, r * 0.58); c.stroke()
    text(c, "B", r * 0.02, r * 0.36, r * 1.05, PAPER, a)
    c.restore()


def goldbar(c, x, y, s, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-60, 20); c.line_to(60, 20); c.line_to(44, -20); c.line_to(-44, -20); c.close_path(); c.set_source_rgba(*GOLD, a); c.fill()
    c.move_to(-44, -20); c.line_to(44, -20); c.line_to(36, -28); c.line_to(-36, -28); c.close_path(); c.set_source_rgba(*hexc("#F0D493"), a); c.fill()
    c.restore()


def minichart(c, x, y, s, a=1.0, k=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -60, -44, 120, 88, 12); c.set_source_rgba(*NIGHT, a); c.fill_preserve(); c.set_source_rgba(*LIME, a); c.set_line_width(3); c.stroke()
    pts = [(-46, 26), (-26, 12), (-10, 18), (8, -2), (24, 4), (44, -26)]
    n = max(2, int(len(pts) * k + 0.999))
    c.move_to(*pts[0])
    for p in pts[1:n]: c.line_to(*p)
    c.set_source_rgba(*LIME, a); c.set_line_width(5); c.stroke()
    c.restore()


def prop(c, i, x, y, s, a=1.0, g=0):
    if i == 0:
        for k in range(3): bill(c, x, y - k * 10, 0.05 * k, s * 0.8, a)
    elif i == 1: goldbar(c, x, y, s, a)
    elif i == 2: minichart(c, x, y, s, a)
    else: btc(c, x, y, 36 * s, a, g * 2)


# ---------------- scenes ----------------
def s0(c, lt, d, g):
    # HOOK: buzz on the gift -> lid flies (punch) -> cash bursts out -> $1,000 rolls -> calendar flips back ten years -> flash
    tL = 0.45; tC = 1.6
    z = punch(lt, (tL, tL + 0.45, tC + 1.4), 0.07); sx, sy = shake(lt, tL, tL + 0.4, 12)
    c.save(); apply_punch(c, z, 540, 900, sx, sy)
    c.save(); cam(c, lt, d, 1.0, 1.08, 540, 1000)
    room(c, g)
    tree(c, 860, 1290, 1.0, g)
    spotlight(c, 470, 0, 1290, 150, 520, g, 0.22)
    wob = 0.06 * math.sin(lt * 40) * (1 - seg(lt, 0, tL))
    c.save(); c.translate(470, 1290); c.rotate(wob); c.translate(-470, -1290)
    giftbox(c, 470, 1290, 1.5, eout(seg(lt, tL, tL + 0.5)))
    c.restore()
    rings(c, 470, 1050, lt, 0.0, tL)
    c.restore()
    burst(c, lt, tL + 0.05, 470, 1080, 20, 5, "bill", spread=800, up=1500)
    c.restore()
    headline(c, "WHAT IF YOU GOT", "$1,000", GOLD, lt)
    # balance counter under the headline
    if lt > tL + 0.2:
        v = 1000 * eout(seg(lt, tL + 0.2, tL + 1.0)); k = eout(seg(lt, tL + 0.2, tL + 0.5))
        tag(c, "A CHRISTMAS GIFT  ·  ${:,.0f}".format(v), 540, 520 + 20 * (1 - k), GOLD, k)
    # calendar flips 2026 -> 2016 on "ten years ago"
    if lt > tC:
        k = back(seg(lt, tC, tC + 0.35)); a = clamp(seg(lt, tC, tC + 0.2))
        yr = 2026 - min(10, int(max(0, lt - tC - 0.3) / 0.13))
        c.save(); c.translate(250, 860); c.rotate(-0.08 + 0.02 * math.sin(lt * 3)); c.scale(max(k, 0.02) * 0.85, max(k, 0.02) * 0.85)
        calpage(c, 0, 0, yr, 0, a); c.restore()
        if yr == 2016:
            kk = back(seg(lt, tC + 1.6, tC + 1.95)); tag(c, "TEN YEARS AGO", 250, 1045, RED, clamp(kk))
    flash(c, lt, tL, GOLD, 0.3); flash(c, lt, tC + 1.6, PAPER, 0.18)


def friends(c, lt, g, show, dim=1.0, scale=0.78, poses=None):
    for i, (nm, P, col) in enumerate(FRIENDS):
        if show[i] <= 0: continue
        k = show[i]; x = FX[i]; bob = 4 * math.sin(g * 2 + i)
        pp = dict(P, arm_r=-0.9, fore_r=1.9, arm_l=0.15, fore_l=-0.2, look=0.3 * math.sin(g * 0.9 + i), blink=1.0 if ((g + i * 0.7) % 2.6) < 0.1 else 0, smile=0.5)
        if poses: pp.update(poses[i])
        person(c, x, 1290 + 40 * (1 - k), scale, pp, a=k * dim)


def s1(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.04, 540, 1000)
    room(c, g, 0.5)
    tree(c, 960, 1290, 0.55, g, 0.6)
    c.restore()
    headline(c, "FOUR FRIENDS", "SAME GIFT", GOLD, lt, y=280)
    # each friend's gift drops in, then on their word the gift turns into their choice
    drops = [0.15, 0.4, 0.65, 0.9]
    picks = [d * 0.28, d * 0.45, d * 0.62, d * 0.80]
    show = [eout(seg(lt, t0, t0 + 0.35)) for t0 in drops]
    friends(c, lt, g, show)
    for i, (nm, P, col) in enumerate(FRIENDS):
        x = FX[i]
        k = clamp(seg(lt, drops[i], drops[i] + 0.4))
        if k <= 0: continue
        pk = seg(lt, picks[i], picks[i] + 0.35)
        hy = 1290 - 0.78 * 330
        if pk < 1:
            yy = lerp(500, 1290, eout(k)) if k < 1 else 1290
            giftbox(c, x + 70, yy, 0.42, eout(pk), 1 - pk * 0.7, (RED, NAVY, hexc("#2F6A4A"), WINE)[i])
        if pk > 0:
            pp = back(pk)
            prop(c, i, x + 64, hy - 10, max(0.05, pp) * 1.0, clamp(pk * 2), g)
            ka = eout(pk)
            tag(c, nm, x, 830 + 20 * (1 - ka), col, ka)
            if i == 3: rings(c, x + 64, hy - 10, lt, picks[i], picks[i] + 0.8, col)
    flash(c, lt, picks[3], hexc("#E8A33D"), 0.12)


def cart(c, x, y, n_items, lt, a=1.0):
    """shopping basket with items that disappear"""
    c.save(); c.translate(x, y)
    items = [(-110, -70, RED), (-50, -90, GOLD), (10, -70, LIME), (70, -95, PAPER), (-80, -140, hexc("#E8A33D")), (-10, -150, SAGE), (50, -145, RED)]
    for j, (ix, iy, col) in enumerate(items):
        if j >= n_items + 1: continue
        fade = clamp(n_items - j + 1) if j == n_items else 1.0
        if j >= n_items: fade = clamp((n_items + 1 - j) - 0.999 + 1) * 0  # gone
        if j < n_items:
            rrect(c, ix, iy, 52, 64, 8); c.set_source_rgba(*col, 0.9 * a); c.fill()
            c.set_source_rgba(*BASE, 0.3 * a); c.rectangle(ix + 8, iy + 18, 36, 10); c.fill()
    c.move_to(-160, -40); c.line_to(160, -40); c.line_to(130, 80); c.line_to(-130, 80); c.close_path()
    c.set_source_rgba(*NIGHT, 0.95 * a); c.fill_preserve(); c.set_source_rgba(*PAPER, 0.7 * a); c.set_line_width(5); c.stroke()
    for k in range(5): c.move_to(-120 + k * 60, -40); c.line_to(-100 + k * 50, 80); c.stroke()
    c.restore()


def s2(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.05, 540, 900)
    room(c, g, 0.35)
    c.restore()
    c.set_source_rgba(*BASE, 0.45); c.paint()
    # year ticker 2016 -> 2026
    yr = 2016 + min(10, int(lerp(0, 10.99, ease(seg(lt, 0.2, 1.6)))))
    tag(c, f"CASH  ·  {yr}", 540, 260, SAGE)
    # the bill stack: always says $1,000
    k = back(seg(lt, 0.1, 0.5)); a = clamp(seg(lt, 0.1, 0.35))
    c.save(); c.translate(300, 560); c.scale(max(k, 0.02), max(k, 0.02))
    for j in range(6): bill(c, 0, 40 - j * 12, 0.04 * math.sin(j + g), 1.6, a)
    c.restore()
    text(c, "$1,000", 300, 720, 96, PAPER, a)
    text(c, "STILL SAYS", 300, 770, 28, SAGE, a, BODY, True, track=3)
    # what it buys: basket loses items, buys counter falls to $720
    u = ease(seg(lt, 1.8, d - 0.6))
    buys = 1000 - (1000 - 718) * u
    n = 7 - int(round(2 * u + 0.0001))
    cart(c, 780, 690, n, lt, a)
    for j in range(2):
        t0 = 1.8 + (j + 0.5) * (d - 2.4) / 2
        if lt > t0:
            uu = seg(lt, t0, t0 + 0.8); c.save(); c.translate(780 + (40 - j * 80), 560 - 300 * eout(uu))
            rrect(c, -26, -32, 52, 64, 8); c.set_source_rgba(*(hexc("#E8A33D") if j else SAGE), (1 - uu) * 0.9); c.fill(); c.restore()
    col = RED if u > 0.05 else PAPER
    text(c, "${:,.0f}".format(round(buys / 10) * 10 if u < 1 else 720), 780, 880, 96, col, a)
    text(c, "WHAT IT BUYS", 780, 930, 28, SAGE, a, BODY, True, track=3)
    if lt > 1.8:
        kk = back(seg(lt, 1.8, 2.25)); aa = clamp(seg(lt, 1.8, 2.05))
        c.save(); c.translate(540, 1100); c.scale(max(kk, 0.02), max(kk, 0.02))
        card(c, -300, -90, 600, 180, "+39%", "PRICES SINCE 2016", RED, aa, 96); c.restore()


def bars(c, lt, vals, cols, labels, x0, base_y, top_v, hmax, a=1.0, fmt=None, bw=170, gapx=230):
    for i, (v, col, lb) in enumerate(zip(vals, cols, labels)):
        x = x0 + i * gapx; h = hmax * v / top_v
        glow(c, x, base_y - h, 120, col, 0.12 * a)
        rrect(c, x - bw / 2, base_y - h, bw, max(h, 6), 14); c.set_source_rgba(*col, 0.92 * a); c.fill()
        rrect(c, x - bw / 2 + 10, base_y - h + 10, 14, max(0, h - 20), 7); c.set_source_rgba(*PAPER, 0.15 * a); c.fill()
        text(c, (fmt or (lambda q: "${:,.0f}".format(q)))(v), x, base_y - h - 26, 58, col, a)
        text(c, lb, x, base_y + 52, 34, SAGE, a, BODY, True, track=2)


def s3(c, lt, d, g):
    vgrad(c, 0, 0, W, H, hexc("#141420"), BASE)
    window(c, 90, 330, 900, 900, g, 0.3); c.set_source_rgba(*BASE, 0.62); c.paint()
    spotlight(c, 540, 0, 1300, 200, 900, g, 0.08, PAPER)
    yr = 2016 + min(10, int(lerp(0, 10.99, ease(seg(lt, 0.2, d - 1.0)))))
    tag(c, f"FROM 2016 TO {yr}", 540, 260, PAPER)
    ug = ease(seg(lt, 0.3, d * 0.45)); us = ease(seg(lt, d * 0.5, d - 0.5))
    gv = 1000 + (3214 - 1000) * ug; sv = 1000 + (3283 - 1000) * us
    gv = 3200 if ug >= 1 else round(gv / 10) * 10; sv = 3300 if us >= 1 else round(sv / 10) * 10
    bars(c, lt, [1000, gv, sv], [SAGE, GOLD, LIME], ["CASH", "GOLD", "STOCKS"], 310, 1160, 3400, 620, 1.0)
    if lt > d - 1.3:
        k = back(seg(lt, d - 1.3, d - 0.9)); a = clamp(seg(lt, d - 1.3, d - 1.1))
        c.save(); c.translate(655, 380); c.rotate(-0.08); c.scale(max(k, 0.02), max(k, 0.02))
        rrect(c, -230, -56, 460, 112, 20); c.set_source_rgba(*BASE, 0.9 * a); c.fill_preserve(); c.set_source_rgba(*GOLD, a); c.set_line_width(5); c.stroke()
        text(c, "MORE THAN 3X", 0, 26, 74, GOLD, a); c.restore()


def s4(c, lt, d, g):
    # bitcoin bar rockets off the chart, camera tilts up, counter rolls to $54,000, coins rain
    tP = 0.9
    z = punch(lt, (tP, tP + 1.0), 0.08); sx, sy = shake(lt, tP, tP + 0.5, 14)
    c.save(); apply_punch(c, z, 540, 900, sx, sy)
    vgrad(c, 0, 0, W, H, hexc("#141420"), BASE)
    window(c, 90, 330, 900, 900, g, 0.3); c.set_source_rgba(*BASE, 0.62); c.paint()
    u = ease(seg(lt, 0.3, d - 0.8))
    val = 1000 + (54000 - 1000) * u
    # small bars squeezed at the bottom
    for i, (lb, col, v) in enumerate([("CASH", SAGE, 1000), ("GOLD", GOLD, 3200), ("STOCKS", LIME, 3300)]):
        x = 170 + i * 150; h = 12 + 60 * v / 3300 * (1 - 0.7 * u)
        rrect(c, x - 55, 1160 - h, 110, h, 10); c.set_source_rgba(*col, 0.85); c.fill()
        text(c, lb, x, 1205, 24, SAGE, 1, BODY, True, track=1)
    bx = 820; h = 80 + 500 * u
    glow(c, bx, 1160 - h, 260, hexc("#E8A33D"), 0.25)
    rrect(c, bx - 85, 1160 - h, 170, h, 16); c.set_source_rgba(*hexc("#E8A33D"), 0.95); c.fill()
    btc(c, bx, 1160 - h - 70, 56, 1.0, g * 3)
    text(c, "BITCOIN", bx, 1205, 30, hexc("#E8A33D"), 1, BODY, True, track=2)
    c.restore()
    rain(c, lt, tP + 0.1, 22, 9, "coin")
    k = eout(seg(lt, 0.2, 0.5))
    shown = 54000 if u >= 1 else round(val / 100) * 100
    text(c, "${:,.0f}".format(shown), 380, 720, 140, hexc("#E8A33D") if u < 1 else GOLD, k)
    text(c, "YOUR $1,000 IN BITCOIN", 380, 780, 30, SAGE, k, BODY, True, track=3)
    headline(c, "AND", "BITCOIN?", hexc("#E8A33D"), lt, y=280)
    flash(c, lt, d - 0.8, GOLD, 0.25)


# gift value path (log scale): Christmas 2016 $1,000 -> Dec 2017 top -> Dec 2018 low (-84%) -> Nov 2021 top -> Nov 2022 low (-77%)
# -> Oct 2025 top $140K -> Dec 2026 $54K.  1.1123 BTC x each price.
PATH = [(2016.98, 1000), (2017.96, 22000), (2018.96, 3560), (2021.86, 76700), (2022.88, 17200), (2025.76, 140370), (2026.98, 53600)]


def s5(c, lt, d, g):
    vgrad(c, 0, 0, W, H, hexc("#11131F"), BASE)
    city(c, 0, 900, W, 400, g, 0.25); c.set_source_rgba(*BASE, 0.55); c.paint()
    X0, X1, Y0, Y1 = 110, 930, 1180, 560
    def px(t): return X0 + (t - 2016.9) / (2027.1 - 2016.9) * (X1 - X0)
    def py(v): return Y0 - (math.log10(v) - 3) / (math.log10(200000) - 3) * (Y0 - Y1)
    # grid + years
    for yv, lb in [(1000, "$1K"), (10000, "$10K"), (100000, "$100K")]:
        c.set_source_rgba(*PAPER, 0.08); c.set_line_width(2); c.move_to(X0, py(yv)); c.line_to(X1, py(yv)); c.stroke()
        text(c, lb, X0 - 10, py(yv) + 10, 26, SAGE, 0.8, BODY, True, align="l")
    for yr in (2017, 2020, 2023, 2026):
        text(c, str(yr), px(yr + 0.5), Y0 + 50, 28, SAGE, 0.8, BODY, True)
    # line draws over the scene with a coaster cart riding it
    u = ease(seg(lt, 0.2, d - 1.2)) * (len(PATH) - 1)
    pts = []
    for j in range(len(PATH) - 1):
        (ta, va), (tb, vb) = PATH[j], PATH[j + 1]
        for s_ in range(12):
            f = s_ / 12; q = j + f
            if q > u: break
            pts.append((px(lerp(ta, tb, f)), py(10 ** lerp(math.log10(va), math.log10(vb), ease(f))), j))
    if u >= len(PATH) - 1: pts.append((px(PATH[-1][0]), py(PATH[-1][1]), len(PATH) - 2))
    else:
        j = int(u); f = u - j; (ta, va), (tb, vb) = PATH[j], PATH[j + 1]
        pts.append((px(lerp(ta, tb, f)), py(10 ** lerp(math.log10(va), math.log10(vb), ease(f))), j))
    for a_, b_ in zip(pts, pts[1:]):
        col = LIME if b_[1] < a_[1] else RED
        c.set_source_rgba(*col, 1); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(a_[0], a_[1]); c.line_to(b_[0], b_[1]); c.stroke()
    if pts:
        hx, hy = pts[-1][0], pts[-1][1]
        if len(pts) > 1:
            ang = math.atan2(pts[-1][1] - pts[-2][1], pts[-1][0] - pts[-2][0] + 1e-6)
        else: ang = 0
        c.save(); c.translate(hx, hy); c.rotate(ang)
        rrect(c, -34, -40, 68, 34, 8); c.set_source_rgba(*GOLD, 1); c.fill()
        c.arc(0, -56, 16, 0, 6.2832); c.set_source_rgba(*SKIN, 1); c.fill()
        for sx in (-20, 20): c.arc(sx, -4, 8, 0, 6.2832); c.set_source_rgba(*PAPER, 1); c.fill()
        c.restore()
    # crash labels as the cart passes them
    marks = [(2, "-84%", RED), (4, "-77%", RED), (5, "$140K", GOLD), (6, "$54K", hexc("#E8A33D"))]
    for j, s_, col in marks:
        if u >= j - 0.05:
            k = back(seg(u, j - 0.05, j + 0.35))
            t_, v_ = PATH[j]; yy = py(v_) + (70 if col == RED else -40)
            xx = min(px(t_), 900)
            c.save(); c.translate(xx, yy); c.scale(max(k, 0.02), max(k, 0.02))
            text(c, s_.replace("-", "−"), 0, 0, 60, col, clamp(k)); c.restore()
    headline(c, "THE RIDE TO", "GET THERE", RED, lt, y=280)
    tag(c, "WHAT YOUR GIFT WAS WORTH", 540, 470, SAGE)
    sx, sy = shake(lt, d * 0.25, d * 0.35, 6)


def s6(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.08, 540, 1050)
    room(c, g, 0.45)
    spotlight(c, 420, 0, 1290, 150, 520, g, 0.16, PAPER)
    sw = 3 * math.sin(lt * 30) if lt < 1.6 else 0
    person(c, 420 + sw, 1290, 1.25, dict(F_BTC, phone=True, arm_r=-0.35, fore_r=1.9, arm_l=0.12 + 0.1 * math.sin(g * 5), fore_l=-0.1,
                                          look=0.3, smile=-0.6, blink=1.0 if (g % 1.4) < 0.1 else 0))
    # sweat drops
    for k in range(3):
        u = ((lt * 0.9 + k / 3) % 1)
        c.arc(470 + k * 12, 1290 - 1.25 * 500 + u * 90, 6, 0, 6.2832); c.set_source_rgba(*hexc("#9FB6E8"), 0.8 * (1 - u)); c.fill()
    c.restore()
    headline(c, "HOLDING ON", "IS BRUTAL", RED, lt, y=280)
    # phone with a shaky chart and a dotted future with a question mark
    def scr(c, x, y, w, h, a):
        vgrad(c, x, y, w, h, hexc("#10121C"), hexc("#090A10"))
        text(c, "BTC", x + w / 2, y + 90, 30, SAGE, a, BODY, True, track=3)
        pts = [(0, 0.3), (0.12, 0.7), (0.22, 0.2), (0.38, 0.85), (0.5, 0.35), (0.62, 0.95), (0.72, 0.5)]
        c.move_to(x + 30 + pts[0][0] * (w - 60), y + h * 0.75 - pts[0][1] * h * 0.4)
        for p, q in pts[1:]: c.line_to(x + 30 + p * (w - 60), y + h * 0.75 - q * h * 0.4 + 6 * math.sin(lt * 9 + p * 20))
        c.set_source_rgba(*RED, a); c.set_line_width(6); c.stroke()
        c.set_dash([10, 12]); c.move_to(x + 30 + 0.72 * (w - 60), y + h * 0.75 - 0.5 * h * 0.4)
        c.line_to(x + w - 30, y + h * 0.75 - (0.5 + 0.35 * math.sin(lt * 2.2)) * h * 0.4); c.set_source_rgba(*PAPER, 0.5 * a); c.set_line_width(4); c.stroke(); c.set_dash([])
        kq = back(seg(lt, d * 0.5, d * 0.5 + 0.4))
        text(c, "?", x + w * 0.82, y + h * 0.42, 140 * max(kq, 0.02), GOLD, a * clamp(kq))
    k = eout(seg(lt, 0, 0.4))
    phone(c, 780, 860 + 60 * (1 - k), 300, k, scr, 0.05 + 0.02 * math.sin(lt * 4))
    if lt > d * 0.5:
        kk = eout(seg(lt, d * 0.5, d * 0.5 + 0.4)); tag(c, "NOBODY KNOWS WHAT COMES NEXT", 540, 480, PAPER, kk)


def s7(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.05, 1.0, 540, 1000)
    room(c, g, 0.55)
    tree(c, 960, 1290, 0.55, g, 0.7)
    friends(c, lt, g, [1, 1, 1, 1], 1.0, 0.72, [dict(smile=-0.3), dict(smile=0.6), dict(smile=0.6),
                                                  dict(smile=0.9, arm_r=2.4, fore_r=0.6, arm_l=-2.4, fore_l=-0.6)])
    c.restore()
    headline(c, "WHICH FRIEND", "WOULD YOU BE?", GOLD, lt, y=260)
    res = [("$720", RED, "BUYS"), ("$3,200", GOLD, "GOLD"), ("$3,300", LIME, "STOCKS"), ("$54,000", hexc("#E8A33D"), "BITCOIN")]
    for i, (v, col, lb) in enumerate(res):
        k = back(seg(lt, 0.2 + i * 0.3, 0.6 + i * 0.3)); a = clamp(seg(lt, 0.2 + i * 0.3, 0.45 + i * 0.3))
        c.save(); c.translate(FX[i], 760); c.scale(max(k, 0.02), max(k, 0.02))
        rrect(c, -108, -60, 216, 120, 20); c.set_source_rgba(*NIGHT, 0.92 * a); c.fill_preserve(); c.set_source_rgba(*col, a); c.set_line_width(3); c.stroke()
        text(c, v, 0, 14, 50 if len(v) < 7 else 44, col, a)
        text(c, lb, 0, 46, 20, SAGE, a, BODY, True, track=2)
        c.restore()
    if lt > 2.0:
        k = back(seg(lt, 2.0, 2.5)); a = clamp(seg(lt, 2.0, 2.3))
        c.save(); c.translate(540, 560); c.scale(max(k, 0.02), max(k, 0.02))
        glow(c, 0, 0, 360, GOLD, 0.15 * a)
        rrect(c, -330, -58, 660, 116, 58); c.set_source_rgba(*GOLD, a); c.fill()
        text(c, "COMMENT YOUR PICK", 0, 22, 58, BASE, a)
        c.restore()


def sfx(starts, durs):
    out = [(s - 0.22, "whoosh", -24) for s in starts[1:]]
    out += [(starts[4] + 0.9, "register", -22), (starts[5] + durs[5] * 0.32, "crash", -26)]
    return out


EP = {"voice": "xmas1000", "lines": LINES, "tempo": 1.05, "lead": 0.25, "gap": 0.2, "tail": 1.2,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m06_news_pulse.mp3", "music_vol": 0.16, "sfx": sfx,
      "keys": ("christmas", "cash", "gold", "stocks", "bitcoin", "720", "crashed", "brutal", "friend")}

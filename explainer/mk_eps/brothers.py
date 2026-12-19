"""FOUR BROTHERS, SAME $1,000 (owner sent richcardboard DfwtwhuJY-3, 18 Dec). Our own characters and wording, a parable, not advice.
Math ($5 of milk per cow per day, rent $200 a cow a year, upfront sale at 80%):
Son 1: 1 cow x 5 x 365 = $1,825.  Son 2: 5 cows x 5 x 365 = $9,125.
Son 3: 5 cows upfront 5 x 1,825 x 0.8 = $7,300 -> 36 more cows ($7,200) -> 41 x 1,460 = $59,860.
Son 4: $4,000 -> 20 cows -> upfront 20 x 1,460 = $29,200 -> 146 more; borrows $50,000 -> 250 more; 416 x 1,460 = $607,360 a year in milk sales."""
import math, random
from mk import *

LINES = ["Four brothers, 1,000 dollars each. A year later, one sells over 600 thousand dollars of milk.",
         "Son one buys a cow. Five dollars of milk a day. 1,825 dollars a year.",
         "Son two rents five cows, at 200 dollars each. 9,125 dollars a year.",
         "Son three rents five too, then sells a whole year of their milk upfront, at 20 percent off.",
         "That cash rents 36 more cows. 41 cows. About 60 thousand dollars a year.",
         "Son four pools the family's 4,000. 20 cows, milk sold upfront, 146 more cows.",
         "Then he borrows 50 thousand on those deals. 416 cows. 607 thousand dollars a year.",
         "But borrowing multiplies losses too. So which son are you? Comment 1, 2, 3 or 4."]

DAD = {"top": hexc("#4A3B2E"), "hoodie": False, "lapels": True, "shirt": hexc("#DCD3C0"), "hair": "short", "hair_col": hexc("#9A9A9A"), "glasses": True}
SONS = [{"top": hexc("#3D5A8A")},
        {"top": hexc("#56704A"), "hair": "slick", "hair_col": hexc("#3A2A20")},
        {"top": hexc("#7A4E5E"), "hoodie": False, "shirt": hexc("#DCE3EC")},
        {"top": hexc("#8A6B3A"), "hoodie": False, "lapels": True, "shirt": hexc("#2A2A30"), "hair": "slick", "chain": True}]
PINK = hexc("#E3A7A0")


def cam(c, lt, d, z0=1.0, z1=1.06, cx=540, cy=1000):
    k = ease(lt / max(d, 0.1)); z = lerp(z0, z1, k); c.translate(cx, cy); c.scale(z, z); c.translate(-cx, -cy)


def field(c, g, dim=1.0):
    """night pasture: sky, moon, far city, rolling hills, fence, grass"""
    vgrad(c, 0, 0, W, 1000, hexc("#0B1226"), NAVY)
    glow(c, 820, 470, 200, PAPER, 0.18 * dim); c.arc(820, 470, 44, 0, 6.2832); c.set_source_rgba(*PAPER, 0.9 * dim); c.fill()
    city(c, 0, 760, W, 230, g, 0.45 * dim)
    for i, (yb, col) in enumerate(((960, "#18241F"), (1000, "#1B2A22"))):
        c.move_to(0, yb)
        for k in range(13): c.line_to(k * 90, yb - 40 * math.sin(k * 0.7 + i * 2))
        c.line_to(W, H); c.line_to(0, H); c.close_path(); c.set_source_rgba(*hexc(col), 1); c.fill()
    vgrad(c, 0, 1040, W, H - 1040, hexc("#1B2A22"), BASE)
    c.set_source_rgba(*BRONZE, 0.55 * dim)
    for k in range(13):
        x = k * 90 + 20; c.rectangle(x, 1000, 10, 70); c.fill()
    c.rectangle(0, 1015, W, 6); c.fill(); c.rectangle(0, 1045, W, 6); c.fill()
    for k in range(60):   # grass tufts that sway
        x = (k * 97) % W; y = 1120 + (k * 53) % 200
        c.set_source_rgba(*SAGE, 0.18); c.set_line_width(3)
        c.move_to(x, y); c.line_to(x + 6 * math.sin(g * 1.7 + k), y - 18); c.stroke()


def cow(c, x, y, s=1.0, a=1.0, t=0.0, face=1, col=PAPER):
    """side on cow, feet at (x, y)"""
    c.save(); c.translate(x, y); c.scale(s * face, s)
    c.save(); c.scale(1, 0.15); glow(c, 0, 0, 110, (0, 0, 0), 0.5 * a); c.restore()
    for i, lx in enumerate((-55, -30, 35, 58)):
        sw = 6 * math.sin(t * 6 + i * 1.6) if t < 0 else 0
        c.set_source_rgba(*lerp3(col, BASE, 0.25), a); c.rectangle(lx - 8 + sw, -70, 16, 66); c.fill()
        c.set_source_rgba(*BASE, a); c.rectangle(lx - 9 + sw, -8, 18, 8); c.fill()
    rrect(c, -82, -142, 164, 84, 36); c.set_source_rgba(*col, a); c.fill()
    for ex, ey, rx, ry in ((-42, -112, 24, 17), (12, -90, 19, 13), (44, -122, 14, 10)):
        c.save(); c.translate(ex, ey); c.scale(rx, ry); c.arc(0, 0, 1, 0, 6.2832); c.restore(); c.set_source_rgba(*NIGHT, 0.9 * a); c.fill()
    c.arc(5, -58, 13, 0, math.pi); c.set_source_rgba(*PINK, a); c.fill()
    c.set_source_rgba(*col, a); c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(-80, -128); c.curve_to(-96, -110, -92 + 8 * math.sin(t * 3), -86, -96 + 10 * math.sin(t * 3), -70); c.stroke()
    c.save(); c.translate(84, -138); c.rotate(0.12 * math.sin(t * 1.4))
    rrect(c, -14, -30, 52, 58, 20); c.set_source_rgba(*col, a); c.fill()
    rrect(c, 16, 2, 36, 28, 12); c.set_source_rgba(*PINK, a); c.fill()
    c.arc(30, 14, 3, 0, 6.2832); c.arc(42, 14, 3, 0, 6.2832); c.set_source_rgba(*hexc("#7A4A3A"), a); c.fill()
    c.arc(16, -10, 4.5, 0, 6.2832); c.set_source_rgba(*BASE, a); c.fill()
    c.save(); c.translate(-14, -26); c.rotate(-0.5); c.scale(18, 8); c.arc(0, 0, 1, 0, 6.2832); c.restore(); c.set_source_rgba(*lerp3(col, BASE, 0.2), a); c.fill()
    c.set_source_rgba(*SAGE, a); c.set_line_width(5); c.move_to(4, -28); c.line_to(0, -42); c.stroke()
    c.restore(); c.restore()


def minicow(c, x, y, s, a=1.0, col=PAPER):
    """tiny cow icon centred at (x, y), s = cell size"""
    k = s / 40
    rrect(c, x - 15 * k, y - 8 * k, 30 * k, 16 * k, 7 * k); c.set_source_rgba(*col, a); c.fill()
    rrect(c, x + 11 * k, y - 14 * k, 11 * k, 12 * k, 4 * k); c.fill()
    c.set_source_rgba(*col, a); c.rectangle(x - 12 * k, y + 6 * k, 4 * k, 8 * k); c.rectangle(x + 8 * k, y + 6 * k, 4 * k, 8 * k); c.fill()
    c.arc(x - 5 * k, y - 2 * k, 4 * k, 0, 6.2832); c.set_source_rgba(*NIGHT, 0.85 * a); c.fill()


_R = random.Random(11)
SLOTS = [(i % 26, i // 26) for i in range(416)]
ORDER = list(range(416)); _R.shuffle(ORDER)


def herd(c, n, t_new=None, lt=0, a=1.0, x0=80, y0=560, cw=34, ch=40, col=PAPER, red=0.0, keep_first=None, big=False, seq=False):
    """grid of up to 416 tiny cows; cows fill in a shuffled order so they appear all over the field.
    big=True: up to 45 bigger cows in a centred block of 9 columns, filling row by row"""
    n = int(n)
    if big:
        for j in range(n):
            q, r_ = j % 9, j // 9
            x = 540 + (q - 4) * 96; y = 680 + r_ * 92
            minicow(c, x, y + 3 * math.sin(lt * 3 + j), 84, a, col)
        return
    for j in range(n):
        q = j if seq else ORDER[j]; cx_, cy_ = SLOTS[q]
        x = x0 + cx_ * cw + cw / 2; y = y0 + cy_ * ch + ch / 2
        cc = col
        if red > 0 and (q * 7) % 5 < 2: cc = lerp3(col, RED, red)
        minicow(c, x, y + 2 * math.sin(lt * 3 + q), cw, a, cc)


def pop(c, lt, t0, x, y, draw, dur=0.35):
    k = back(seg(lt, t0, t0 + dur)); a = clamp(seg(lt, t0, t0 + dur * 0.6))
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(max(k, 0.02), max(k, 0.02)); draw(c, a); c.restore()


def result(c, lt, t0, big, sub, col=GOLD, y=560, size=100, w=560):
    pop(c, lt, t0, 540, y, lambda c, a: card(c, -w / 2, -95, w, 190, big, sub, col, a, size))


def bucket(c, x, y, fill, a=1.0):
    c.move_to(x - 40, y - 70); c.line_to(x + 40, y - 70); c.line_to(x + 32, y); c.line_to(x - 32, y); c.close_path(); c.set_source_rgba(*SAGE, a); c.fill()
    h = 60 * fill; c.rectangle(x - 34 + 6 * (1 - fill), y - 6 - h, 68 - 12 * (1 - fill), h); c.set_source_rgba(*PAPER, a); c.fill()
    c.set_source_rgba(*BASE, 0.5 * a); c.set_line_width(4); c.new_sub_path(); c.arc(x, y - 70, 40, math.pi, 0); c.stroke()


# ---------------- scenes ----------------
def s0(c, lt, d, g):
    # HOOK: dad throws four $1,000 bundles (a new hit every 0.3 s) -> flash -> cows flood the field, counters roll to 416 and $607,360
    tY = 2.5
    throws = [0.25, 0.55, 0.85, 1.15]
    z = punch(lt, [t + 0.3 for t in throws] + [tY, d - 1.0], 0.05); sx, sy = shake(lt, d - 1.0, d - 0.6, 12)
    c.save(); apply_punch(c, z, 540, 1000, sx, sy)
    c.save(); cam(c, lt, d, 1.0, 1.08)
    field(c, g)
    if lt < tY:
        spotlight(c, 540, 0, 1290, 200, 900, g, 0.12)
        person(c, 170, 1290, 0.95, dict(DAD, arm_r=-0.4 - 1.6 * math.sin(math.pi * clamp((lt % 0.3) / 0.3)) * (lt < 1.3), fore_r=0.4, look=0.6, smile=0.6,
                                         blink=1.0 if (g % 2.5) < 0.1 else 0))
        xs = [390, 560, 730, 900]
        for i, x in enumerate(xs):
            got = lt > throws[i] + 0.3
            person(c, x, 1290, 0.66, dict(SONS[i], arm_r=(-2.0 if got else -0.2) + 0.2 * math.sin(lt * 7 + i), fore_r=0.4, look=-0.5, smile=0.3 + 0.6 * got,
                                           blink=1.0 if ((g + i) % 2.3) < 0.1 else 0))
            if lt > throws[i]:
                u = seg(lt, throws[i], throws[i] + 0.3)
                bx = lerp(230, x + 30, u); by = lerp(900, 840, u) - 200 * math.sin(math.pi * u)
                if u < 1: bill(c, bx, by, u * 9, 0.9)
                else: bill(c, x + 40, 840 + 6 * math.sin(lt * 5 + i), 0.3, 0.8)
    else:
        n = 1 + 415 * ease(seg(lt, tY + 0.1, d - 1.0)) ** 1.6
        herd(c, n, lt=lt, y0=600)
    c.restore(); c.restore()
    if lt < tY:
        headline(c, "FOUR SONS", "$1,000 EACH", GOLD, lt)
        for i, x in enumerate([390, 560, 730, 900]):
            if lt > throws[i] + 0.3: tag(c, "$1,000", x, 1000 - 400 + 20, GOLD, clamp(seg(lt, throws[i] + 0.3, throws[i] + 0.45)))
    else:
        headline(c, "ONE SON SELLS", "$607,360", GOLD, lt - tY)
        nn = int(1 + 415 * ease(seg(lt, tY + 0.1, d - 1.0)) ** 1.6)
        tag(c, f"{nn} COWS  ·  ${nn * 1460:,} OF MILK A YEAR", 540, 520, PAPER)
        burst(c, lt, d - 1.0, 540, 1000, 22, 3, "bill", spread=900, up=900)
    flash(c, lt, tY, GOLD, 0.35)


def s1(c, lt, d, g):
    c.save(); cam(c, lt, d)
    field(c, g)
    spotlight(c, 540, 0, 1290, 160, 700, g, 0.14)
    person(c, 260, 1290, 0.9, dict(SONS[0], arm_r=-0.5 - 0.8 * math.sin(math.pi * seg(lt, 0.6, 1.1)), fore_r=0.8, look=0.6, smile=0.5 + 0.4 * ease(seg(lt, d - 1.2, d - 0.9)),
                                    blink=1.0 if (g % 2.6) < 0.1 else 0))
    wk = eout(seg(lt, 0.0, 0.9))
    cow(c, lerp(1250, 640, wk), 1240, 1.6, 1, -lt if wk < 1 else lt, -1)
    if lt > 0.6:
        u = seg(lt, 0.6, 1.0)
        if u < 1: bill(c, lerp(330, 600, u), 900 - 150 * math.sin(math.pi * u), u * 8)
    fill = clamp(seg(lt, 1.3, d - 0.4))
    bucket(c, 560, 1290, fill)
    for k in range(3):   # milk drops
        u = ((lt * 2.2 + k / 3) % 1)
        if lt > 1.3: c.arc(600, 1160 + 90 * u, 5, 0, 6.2832); c.set_source_rgba(*PAPER, (1 - u)); c.fill()
    c.restore()
    tag(c, "SON 1  ·  BUYS 1 COW", 540, 250, PAPER)
    if lt > 1.4:
        days = 1 + 364 * ease(seg(lt, 2.2, d - 0.9))
        k = eout(seg(lt, 1.4, 1.7))
        text(c, f"DAY {int(days)}", 540, 400, 40, SAGE, k, BODY, True, track=3)
        text(c, f"${5 * int(days):,}", 540, 540, 140, GOLD if days >= 365 else PAPER, k)
        text(c, "$5 OF MILK A DAY", 540, 610, 32, SAGE, k, BODY, True, track=2)
    if lt > d - 0.9:
        pop(c, lt, d - 0.9, 540, 720, lambda c, a: (rrect(c, -150, -45, 300, 90, 45), c.set_source_rgba(*GOLD, a), c.fill(), text(c, "PER YEAR", 0, 18, 46, BASE, a)))


def s2(c, lt, d, g):
    c.save(); cam(c, lt, d)
    field(c, g)
    person(c, 170, 1290, 0.85, dict(SONS[1], arm_r=-1.4 + 0.3 * math.sin(lt * 5), fore_r=0.6, look=0.6, smile=0.7, blink=1.0 if (g % 2.4) < 0.1 else 0))
    pos = [(420, 1150), (620, 1150), (820, 1150), (520, 1290), (760, 1290)]
    for i, (x, y) in enumerate(pos):
        t0 = 0.2 + i * 0.32; u = eout(seg(lt, t0, t0 + 0.6))
        if u <= 0: continue
        cow(c, lerp(1300, x, u), y, 1.05, 1, -lt if u < 1 else lt + i, -1)
    c.restore()
    tag(c, "SON 2  ·  RENTS 5 COWS", 540, 250, PAPER)
    for i, (x, y) in enumerate(pos):
        t0 = 0.6 + i * 0.32
        if lt > t0 and x < 900: tag(c, "$200", x, y - 230, BRONZE, clamp(seg(lt, t0, t0 + 0.2)))
    k = eout(seg(lt, 0.5, 0.8))
    text(c, f"{min(5, max(0, int((lt - 0.2) / 0.32) + 1))} COWS", 540, 430, 96, PAPER, k)
    if lt > d * 0.55:
        result(c, lt, d * 0.55, "$9,125", "PER YEAR  ·  5 COWS × $5 × 365", GOLD, 600, 110)


def contract(c, x, y, a=1.0, rot=0.0, title="1 YEAR OF MILK"):
    c.save(); c.translate(x, y); c.rotate(rot)
    rrect(c, -120, -150, 240, 300, 10); c.set_source_rgba(*PAPER, a); c.fill()
    text(c, "CONTRACT", 0, -100, 34, BASE, a)
    text(c, title, 0, -60, 22, BRONZE, a, BODY, True, track=1)
    c.set_source_rgba(*SAGE, 0.6 * a)
    for k in range(5): c.rectangle(-90, -30 + k * 30, 180 - (k % 2) * 50, 8); c.fill()
    c.set_source_rgba(*NAVY, a); c.set_line_width(3); c.move_to(-60, 120); c.curve_to(-30, 95, 0, 135, 40, 110); c.stroke()
    c.restore()


def s3(c, lt, d, g):
    c.save(); cam(c, lt, d)
    field(c, g, 0.7)
    person(c, 190, 1290, 0.85, dict(SONS[2], arm_r=-0.9 - 0.6 * ease(seg(lt, 1.3, 1.7)), fore_r=0.7, look=0.6, smile=0.6, blink=1.0 if (g % 2.5) < 0.1 else 0))
    buyer = {"top": hexc("#2E3A4E"), "hoodie": False, "lapels": True, "shirt": PAPER, "hair": "short", "hair_col": hexc("#2A2026")}
    bw = eout(seg(lt, 0.4, 1.0))
    person(c, lerp(1200, 860, bw), 1290, 0.85, dict(buyer, arm_l=-0.4, look=-0.7, smile=0.4, blink=1.0 if (g % 2.9) < 0.1 else 0))
    for i in range(5): cow(c, 350 + i * 85, 1290 - (i % 2) * 40, 0.62, 1, lt + i, 1)
    c.restore()
    tag(c, "SON 3  ·  SELLS THE MILK EARLY", 540, 250, PAPER)
    tc = 1.3
    if lt > tc:
        u = eout(seg(lt, tc, tc + 0.7)); contract(c, lerp(300, 620, u), 640, 1, lerp(-0.3, 0.08, u))
    tS = d * 0.62
    pop(c, lt, tS, 640, 560, lambda c, a: (c.rotate(-0.2), rrect(c, -150, -55, 300, 110, 16), c.set_source_rgba(*RED, 0.15 * a), c.fill_preserve(),
                                           c.set_source_rgba(*RED, a), c.set_line_width(6), c.stroke(), text(c, "20% OFF", 0, 30, 80, RED, a)), 0.3)
    if lt > tS + 0.5:
        k = eout(seg(lt, tS + 0.5, tS + 0.8)); text(c, "PAID NOW  $7,300", 540, 430, 72, GOLD, k)
        rain(c, lt, tS + 0.7, 8, 4, "bill", x0=60, x1=190, y_end=1150, speed=700)
    flash(c, lt, tS, RED, 0.12)


def herd_scene(c, lt, d, g, n, red=0.0, big=False, seq=True):
    c.save(); cam(c, lt, d, 1.0, 1.04, 540, 900)
    field(c, g, 0.5)
    c.restore()
    c.set_source_rgba(*BASE, 0.45); c.paint()
    herd(c, n, lt=lt, y0=640, red=red, big=big, seq=seq)


def s4(c, lt, d, g):
    n = 5 + 36 * ease(seg(lt, 0.2, 2.4))
    herd_scene(c, lt, d, g, n, big=True)
    tag(c, "SON 3  ·  RENTS 36 MORE", 540, 250, PAPER)
    text(c, f"{int(n)} COWS", 540, 430, 120, GOLD if int(n) == 41 else PAPER, 1)
    if lt > d * 0.62:
        result(c, lt, d * 0.62, "$59,860", "PER YEAR  ·  41 COWS AT 20% OFF", GOLD, 1150, 110, 620)


def pot(c, x, y, val, a=1.0):
    glow(c, x, y - 60, 200, GOLD, 0.2 * a)
    c.move_to(x - 110, y - 120); c.curve_to(x - 150, y - 20, x - 110, y + 20, x - 70, y + 20); c.line_to(x + 70, y + 20)
    c.curve_to(x + 110, y + 20, x + 150, y - 20, x + 110, y - 120); c.close_path(); c.set_source_rgba(*BRONZE, a); c.fill()
    rrect(c, x - 125, y - 140, 250, 30, 12); c.set_source_rgba(*GOLD, a); c.fill()
    text(c, val, x, y - 30, 64, BASE, a)


def s5(c, lt, d, g):
    tH = 1.5
    if lt < tH + 0.3:
        a0 = 1 - clamp(seg(lt, tH, tH + 0.3))
        c.save(); cam(c, lt, d); field(c, g, 0.7)
        for i, x in enumerate([200, 400, 680, 880]):
            person(c, x, 1290, 0.7, dict(SONS[i], arm_r=-1.6 if i == 3 else -0.6, fore_r=0.5, look=(0.5 if x < 540 else -0.5), smile=0.6), a0)
        c.restore()
        for i, x in enumerate([200, 400, 680, 880]):
            t0 = 0.2 + i * 0.25; u = seg(lt, t0, t0 + 0.35)
            if u > 0 and u < 1: bill(c, lerp(x, 540, u), lerp(860, 780, u) - 160 * math.sin(math.pi * u), u * 7, 1.0)
        val = 1000 * sum(1 for i in range(4) if lt > 0.55 + i * 0.25)
        pot(c, 540, 900, f"${val:,}", a0)
        tag(c, "SON 4  ·  POOLS THE FAMILY'S $4,000", 540, 250, PAPER, a0)
    else:
        n = 20 if lt < 3.2 else 20 + 146 * ease(seg(lt, 3.2, d - 0.3))
        herd_scene(c, lt, d, g, min(n, 20 * ease(seg(lt, tH + 0.2, 2.3)) + 0.99) if lt < 3.2 else n, big=lt < 3.2)
        tag(c, "SON 4  ·  20 COWS, MILK SOLD UPFRONT", 540, 250, PAPER)
        text(c, f"{int(n)} COWS", 540, 430, 120, PAPER, eout(seg(lt, tH + 0.2, tH + 0.5)))
        pop(c, lt, 2.4, 540, 545, lambda c, a: (c.rotate(-0.05), card(c, -260, -60, 520, 120, "+$29,200", "PAID UPFRONT", LIME, a, 70)))
    flash(c, lt, tH, GOLD, 0.15)


def s6(c, lt, d, g):
    n = 166 + 250 * ease(seg(lt, 1.0, d * 0.62))
    sx, sy = shake(lt, 0.25, 0.7, 10)
    c.save(); c.translate(sx, sy)
    herd_scene(c, lt, d, g, n)
    c.restore()
    tag(c, "SON 4  ·  BORROWS ON THE CONTRACTS", 540, 250, PAPER)
    pop(c, lt, 0.2, 540, 450, lambda c, a: card(c, -270, -80, 540, 160, "LOAN $50,000", "FROM THE BANK", RED, a, 74), 0.3)
    if lt > 1.0:
        k = eout(seg(lt, 1.0, 1.2)); text(c, f"{int(n)} COWS", 540, 620, 90, GOLD if int(n) == 416 else PAPER, k)
    if lt > d * 0.66:
        result(c, lt, d * 0.66, "$607,360", "PER YEAR  ·  416 × $1,460", GOLD, 1060, 120, 640)
        rain(c, lt, d * 0.66 + 0.2, 20, 9, "bill", y_end=1300)
    flash(c, lt, 0.2, RED, 0.2)


def s7(c, lt, d, g):
    tQ = 2.2
    if lt < tQ + 0.3:
        a0 = 1 - clamp(seg(lt, tQ, tQ + 0.3))
        c.save(); c.push_group()
        herd_scene(c, lt, d, g, 416, ease(seg(lt, 0.3, 1.2)))
        tag(c, "IF THE COWS GET SICK", 540, 250, RED)
        pop(c, lt, 0.4, 540, 480, lambda c, a: card(c, -280, -80, 560, 160, "STILL OWES $50,000", "BORROWING CUTS BOTH WAYS", RED, a, 60), 0.3)
        c.pop_group_to_source(); c.paint_with_alpha(a0); c.restore()
    else:
        c.save(); cam(c, lt - tQ, d - tQ); field(c, g, 0.5); c.restore()
        c.set_source_rgba(*BASE, 0.5); c.paint()
        headline(c, "WHICH SON", "ARE YOU?", GOLD, lt - tQ)
        rows = [("1", "$1,825"), ("2", "$9,125"), ("3", "$59,860"), ("4", "$607,360")]
        for i, (sn, v) in enumerate(rows):
            x = 300 if i % 2 == 0 else 720; y = 640 + (i // 2) * 230
            def dr(c, a, sn=sn, v=v, i=i):
                rrect(c, -190, -90, 380, 180, 24); c.set_source_rgba(*NIGHT, 0.95 * a); c.fill_preserve()
                c.set_source_rgba(*(GOLD if i == 3 else SAGE), 0.8 * a); c.set_line_width(3); c.stroke()
                text(c, f"SON {sn}", 0, -30, 34, SAGE, a, BODY, True, track=3)
                text(c, v, 0, 50, 72, GOLD if i == 3 else PAPER, a)
            pop(c, lt, tQ + 0.2 + i * 0.3, x, y, dr)
        if lt > tQ + 1.6:
            pop(c, lt, tQ + 1.6, 540, 1150, lambda c, a: (glow(c, 0, 0, 380, GOLD, 0.15 * a), rrect(c, -330, -64, 660, 128, 64), c.set_source_rgba(*GOLD, a), c.fill(),
                                                          text(c, "COMMENT 1, 2, 3 OR 4", 0, 22, 56, BASE, a)), 0.4)
    flash(c, lt, 0.3, RED, 0.15)


def sfx(starts, durs):
    out = [(s - 0.22, "whoosh", -24) for s in starts[1:]]
    out += [(starts[1] + 0.6, "coin", -26), (starts[2] + durs[2] * 0.55, "register", -24), (starts[3] + durs[3] * 0.62, "stomp", -22),
            (starts[5] + 2.4, "coin", -26), (starts[6] + 0.2, "stomp", -20), (starts[6] + durs[6] * 0.66, "coins_pour", -24), (starts[7] + 0.4, "crack", -24)]
    return out


EP = {"voice": "brothers", "lines": LINES, "tempo": 1.1, "lead": 0.2, "gap": 0.14, "tail": 1.0,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m01_tense_cinematic.mp3", "music_vol": 0.15, "sfx": sfx,
      "keys": ("brothers", "milk", "cow", "cows", "rents", "upfront", "off", "pools", "borrows", "losses", "son")}

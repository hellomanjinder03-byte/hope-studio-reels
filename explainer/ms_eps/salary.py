"""Remake of @thoughtlinevisuals DfwUAt7ozQD (19 s, 70K likes) "Same salary. Different future.": three stacked floors,
POOR MINDSET (red, top), MIDDLE CLASS MINDSET (gold), RICH MINDSET (bottom, turns teal). YEAR 1 to 5 with a progress bar.
Every year all three get +$3,000. Poor buys one thing a year (shoes, phone, chain, shopping, TV): the stuff piles on his
floor, balance stays $0. Middle drops it in a SAVED bin while an INFLATION card says value down: $15,000 at the end.
Rich buys BUSINESS, INVEST, ASSETS tiles; a gold coin tower grows under him, breaks through both floors and lifts him
onto the poor floor ($186,000). Poor: "BY LUCK!", middle: "WHAT?!", rich slaps poor off his feet. SAME SALARY.
DIFFERENT MINDSET. End card: Your salary doesn't decide where you end up. Example numbers. Not financial advice.
Our differences: stick figures, our own purchases (sneakers, phone, watch, party, big TV), our numbers, the rich one
wears a teal tie, closing words DIFFERENT HABITS."""
import math
import numpy as np
import cairocffi as cairo
from ms import person, coin, glow, label, seg, ease, eout, eob, clamp, lerp, GOLD, WHITE, GREY, text
import arena as A

T = 19.5
Y0 = 1.6; YD = 2.6                    # year k (1..5) starts at Y0 + (k-1)*YD
END5 = Y0 + 5 * YD                    # 14.6
FLO = [(380, 712), (712, 1052), (1052, 1392)]   # floor (top, floor line) for poor, middle, rich
RED = (0.95, 0.3, 0.32); MID = (0.95, 0.75, 0.3); TEAL = (0.3, 0.88, 0.75); GREEN = (0.4, 0.95, 0.55)
PALE = (0.72, 0.74, 0.79)
SP = 1.2
TX = 800                              # coin tower x
ITEMS = [("NEW SNEAKERS", "$300"), ("NEW PHONE", "$1,500"), ("GOLD WATCH", "$600"), ("PARTY", "$400"), ("BIG TV", "$800")]
SAVED = [0, 2400, 5300, 8600, 11900, 15000]
VAL = [0, 0, 18240, 44800, 98500, 186000]
TILES = [("BUSINESS", 1, 0), ("INVEST", 2, 0), ("ASSETS", 3, 0), ("BUSINESS", 4, 1), ("INVEST", 4, 1), ("ASSETS", 5, 1)]
TOWER_MAX = FLO[2][1] - FLO[0][1]     # 680 px: rich floor line to poor floor line
SLAP = 16.1


def year_at(t):
    return int(clamp((t - Y0) / YD, 0, 4.999)) + 1 if t >= Y0 else 0


def yfrac(t, k, a, b):
    s0 = Y0 + (k - 1) * YD
    return seg(t, s0 + a, s0 + b)


def interp(arr, t, a=0.5, b=2.2):
    """value that moves from arr[k-1] to arr[k] during year k"""
    if t < Y0: return arr[0]
    k = year_at(t)
    v = arr[k - 1] + (arr[k] - arr[k - 1]) * ease(yfrac(t, k, a, b))
    return v


def tower_h(t):
    return TOWER_MAX * interp(VAL, t, 0.4, 2.4) / VAL[5]


def floors(c, t):
    rich_teal = ease(seg(t, Y0 + YD, Y0 + YD + 0.8))
    tints = [(0.2, 0.06, 0.08), (0.18, 0.14, 0.05), (lerp(0.05, 0.04, rich_teal), lerp(0.08, 0.17, rich_teal), lerp(0.2, 0.15, rich_teal))]
    lines = [RED, MID, (lerp(0.35, TEAL[0], rich_teal), lerp(0.55, TEAL[1], rich_teal), lerp(1.0, TEAL[2], rich_teal))]
    for i, ((y0, y1), tn, ln) in enumerate(zip(FLO, tints, lines)):
        c.set_source_rgb(*tn); c.rectangle(0, y0, 1080, y1 - y0 + 8); c.fill()
        for x in range(0, 1080, 54):
            c.set_source_rgba(0, 0, 0, 0.18); c.rectangle(x, y0, 3, y1 - y0); c.fill()
        for sx in (220, 540, 860):   # soft ceiling spots
            g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgba(0, 1, 1, 0.9, 0.10); g.add_color_stop_rgba(1, 1, 1, 0.9, 0)
            c.set_source(g); c.move_to(sx - 20, y0); c.line_to(sx + 20, y0); c.line_to(sx + 90, y1); c.line_to(sx - 90, y1); c.close_path(); c.fill()
        c.set_source_rgb(0.06, 0.06, 0.08); c.rectangle(0, y1, 1080, 10); c.fill()
        c.set_source_rgba(*ln, 0.95); c.rectangle(0, y1 - 2, 1080, 4); c.fill()
        c.set_source_rgba(*ln, 0.6); c.rectangle(0, y0, 1080, 2); c.fill()
    if rich_teal > 0:
        for i in range(16):   # sparkles in the rich floor
            k = (t * 0.25 + i * 0.137) % 1
            x = 60 + (i * 137) % 860; y = FLO[2][0] + 40 + (i * 71) % 260
            c.set_source_rgba(1, 1, 0.85, 0.5 * rich_teal * math.sin(math.pi * k)); c.arc(x, y, 3, 0, 2 * math.pi); c.fill()


def header(c, t):
    fin = ease(seg(t, 16.7, 17.1))
    if t < Y0 + 0.1 or fin > 0:
        a = 1 - ease(seg(t, Y0 - 0.2, Y0 + 0.1)) if t < 10 else fin
        text(c, "SAME SALARY.", 540, 290, 64, WHITE, a, "anton")
        if t < 10:
            text(c, "DIFFERENT FUTURE.", 540, 350, 44, MID, a * ease(seg(t, 0.4, 0.8)), "anton")
        else:
            text(c, "DIFFERENT HABITS.", 540, 350, 44, GREEN, ease(seg(t, 17.0, 17.4)), "anton")
        return
    k = year_at(t)
    a = 1 - ease(seg(t, 16.4, 16.7))
    pop = eob(seg(t, Y0 + (k - 1) * YD, Y0 + (k - 1) * YD + 0.3))
    c.save(); c.translate(540, 285); c.scale(0.85 + 0.15 * pop, 0.85 + 0.15 * pop)
    text(c, f"YEAR {k}", 0, 0, 60, WHITE, a, "anton"); c.restore()
    prog = clamp((t - Y0) / (5 * YD))
    for i in range(5):
        x = 540 - 200 + i * 82
        c.set_source_rgba(1, 1, 1, 0.15 * a); A.rr(c, x, 320, 72, 10, 5); c.fill()
        f = clamp(prog * 5 - i)
        if f > 0:
            c.set_source_rgba(*GREEN, a); A.rr(c, x, 320, 72 * f, 10, 5); c.fill()


def plus3k(c, x, y, t):
    if t < Y0: return
    k = year_at(t); s0 = Y0 + (k - 1) * YD; u = seg(t, s0, s0 + 1.0)
    if 0 < u < 1:
        text(c, "+$3,000", x, y - 30 * eout(u), 26, GREEN, 1 - clamp((u - 0.6) / 0.4), "bold")


def item_icon(c, i, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    if i == 0:   # sneaker
        c.move_to(-26, 0); c.line_to(-24, -18); c.line_to(-6, -18); c.line_to(6, -8); c.line_to(26, -6); c.line_to(26, 0); c.close_path()
        c.set_source_rgb(0.98, 0.55, 0.7); c.fill(); c.set_source_rgb(1, 1, 1); c.rectangle(-26, -4, 52, 4); c.fill()
    elif i == 1:   # phone
        A.rr(c, -12, -40, 24, 40, 5); c.set_source_rgb(0.85, 0.87, 0.92); c.fill(); A.rr(c, -9, -36, 18, 30, 3); c.set_source_rgb(0.25, 0.5, 0.95); c.fill()
    elif i == 2:   # watch
        c.set_source_rgb(0.7, 0.52, 0.12); c.rectangle(-7, -40, 14, 40); c.fill()
        c.arc(0, -20, 14, 0, 2 * math.pi); c.set_source_rgb(*GOLD); c.fill(); c.arc(0, -20, 9, 0, 2 * math.pi); c.set_source_rgb(0.1, 0.1, 0.12); c.fill()
    elif i == 3:   # party bag
        c.set_source_rgb(0.95, 0.5, 0.75); A.rr(c, -18, -34, 36, 34, 4); c.fill()
        c.set_source_rgb(1, 1, 1); c.set_line_width(3); c.arc(0, -34, 9, math.pi, 0); c.stroke()
    else:   # tv
        c.set_source_rgb(0.75, 0.77, 0.82); A.rr(c, -34, -50, 68, 44, 4); c.fill(); c.set_source_rgb(0.2, 0.45, 0.85); c.rectangle(-30, -46, 60, 36); c.fill()
        c.set_source_rgb(0.75, 0.77, 0.82); c.rectangle(-4, -6, 8, 6); c.fill()
    c.restore()


ITEM_X = [370, 425, 480, 535, 605]
PX = 250


def poor_floor(c, t):
    y0, fy = FLO[0]
    label(c, "POOR MINDSET", 400, y0 + 46, 26, RED)
    k = year_at(t)
    for i in range(5):   # pile of stuff on the floor
        s0 = Y0 + i * YD + 0.7
        u = seg(t, s0, s0 + 0.5)
        if u > 0 and not (16.1 < t and False):
            x = lerp(PX + 60, ITEM_X[i], eout(u)); y = lerp(fy - 150, fy - 2, u) - 60 * math.sin(math.pi * u)
            item_icon(c, i, x, y, 1.25)
    if k >= 1 and t < END5 + 0.2:
        s0 = Y0 + (k - 1) * YD; u = seg(t, s0 + 0.5, s0 + 0.8); v = 1 - seg(t, s0 + 2.1, s0 + 2.5)
        if u > 0:
            nm, pr = ITEMS[k - 1]
            label(c, f"{nm}  -{pr}", 540, y0 + 82, 22, WHITE, u * v)
    text(c, "$0", 690, y0 + 170, 56, RED, 1, "anton")
    # the man
    lie = ease(seg(t, SLAP, SLAP + 0.5))
    if t < SLAP:
        P = {"armL": (-0.15, 0.2), "armR": (0.3, 0.4), "head": 0.05 * math.sin(t * 2)}
        if k >= 1:
            s0 = Y0 + (k - 1) * YD; hold = seg(t, s0 + 0.2, s0 + 0.5) * (1 - seg(t, s0 + 0.7, s0 + 0.9))
            P["armR"] = (lerp(0.3, 2.1, hold), lerp(0.4, 0.6, hold)); P["head"] = 0.25 * hold
            if hold > 0.2:
                item_icon(c, k - 1, PX + 10 + 70 * hold, fy - 150 - 40 * hold, 1.25)
        if t > 14.8:   # "BY LUCK!" points at him
            P = {"armL": (-0.2, 0.2), "armR": (1.6, 0.1), "head": -0.1}
        person(c, PX, fy - 84 * SP, SP, P, PALE, None, 1)
        plus3k(c, PX - 95, fy - 190, t)
    else:
        x = lerp(PX, PX - 60, eout(lie)); hy = lerp(fy - 84 * SP, fy - 14, eout(lie))
        P = {"lean": -0.75 * lie, "legL": (1.45 * lie, 0.0), "legR": (1.35 * lie, 0.1), "armL": (-0.6 - 0.6 * lie, 0.4), "armR": (0.4 + 0.6 * lie, 0.5), "head": 0.3 * lie}
        hd = person(c, x, hy, SP, P, PALE, None, 1)
        for i in range(5):   # dizzy stars
            a = t * 3 + i * 1.25
            c.set_source_rgba(*GOLD, 0.9 * lie); c.arc(hd[0] + math.cos(a) * 36, hd[1] - 34 + math.sin(a) * 10, 4, 0, 2 * math.pi); c.fill()
    if 14.7 < t < 15.55:
        bubble(c, "BY LUCK!", PX + 160, y0 + 92, seg(t, 14.7, 14.95) * (1 - seg(t, 15.4, 15.55)))


def bubble(c, s, x, y, k):
    if k <= 0: return
    sc = eob(k)
    c.save(); c.translate(x, y); c.scale(sc, sc)
    A.font(c, 30, "bold"); w = c.text_extents(s)[4] + 36
    A.rr(c, -w / 2, -28, w, 54, 16); c.set_source_rgb(1, 1, 1); c.fill()
    c.move_to(-w / 2 + 20, 24); c.line_to(-w / 2 + 8, 44); c.line_to(-w / 2 + 40, 24); c.fill()
    text(c, s, 0, 11, 30, (0.08, 0.08, 0.1), 1, "bold")
    c.restore()


def middle_floor(c, t):
    y0, fy = FLO[1]
    label(c, "MIDDLE CLASS MINDSET", 430, y0 + 46, 26, MID)
    k = year_at(t)
    # bin
    bx = 330
    c.set_source_rgb(0.22, 0.23, 0.26); A.rr(c, bx - 48, fy - 110, 96, 110, 10); c.fill()
    c.set_source_rgb(0.32, 0.33, 0.36); c.save(); c.translate(bx, fy - 110); c.scale(1, 0.3); c.arc(0, 0, 48, 0, 2 * math.pi); c.restore(); c.fill()
    fill = interp(SAVED, t, 0.6, 2.2) / SAVED[5]
    if fill > 0:
        c.set_source_rgb(*GOLD); c.save(); c.translate(bx, fy - 110 + 6); c.scale(1, 0.3); c.arc(0, 0, 40 * min(1, 0.4 + fill), 0, 2 * math.pi); c.restore(); c.fill()
    label(c, "SAVED", bx, fy - 64, 15, GREY)
    text(c, f"${int(interp(SAVED, t, 0.6, 2.2)):,}", bx, fy - 30, 26, WHITE, 1, "bold")
    # inflation card from year 2
    ia = ease(seg(t, Y0 + YD + 0.3, Y0 + YD + 0.8))
    if ia > 0:
        cx, cy = 560, y0 + 120
        A.rr(c, cx - 85, cy - 10, 170, 120, 10); c.set_source_rgba(0.06, 0.06, 0.08, ia); c.fill_preserve()
        c.set_source_rgba(*RED, 0.6 * ia); c.set_line_width(2); c.stroke()
        label(c, "INFLATION", cx, cy + 22, 18, WHITE, ia)
        pts = [(cx - 60, cy + 40), (cx - 25, cy + 52), (cx + 5, cy + 50), (cx + 35, cy + 70), (cx + 62, cy + 80)]
        dr = clamp(((t - Y0 - YD) * 0.4) % 1.0 * 1.4)
        c.set_source_rgba(*RED, ia); c.set_line_width(4); c.move_to(*pts[0])
        for j in range(1, len(pts)):
            f = clamp(dr * 4 - (j - 1))
            if f <= 0: break
            c.line_to(lerp(pts[j - 1][0], pts[j][0], f), lerp(pts[j - 1][1], pts[j][1], f))
        c.stroke()
        label(c, "VALUE DOWN", cx, cy + 100, 15, RED, ia)
    # the man drops a coin in the bin each year
    P = {"armL": (-0.15, 0.2), "armR": (0.3, 0.4), "head": 0.05 * math.sin(t * 2 + 1)}
    if k >= 1 and t < END5:
        s0 = Y0 + (k - 1) * YD; u = seg(t, s0 + 0.5, s0 + 1.1)
        P["armR"] = (lerp(0.3, 1.5, math.sin(math.pi * u)), 0.3)
        if 0 < u < 1:
            coin(c, lerp(205, bx, u), lerp(fy - 150, fy - 112, u) - 50 * math.sin(math.pi * u), 11, 1, t * 9)
    if t > 15.3:
        P = {"armL": (-0.6, 1.0), "armR": (0.6, -1.0), "head": -0.25, "lean": -0.08}
    person(c, 160, fy - 84 * SP, SP, P, PALE, None, 1)
    plus3k(c, 255, fy - 190, t)
    if t > 15.3:
        bubble(c, "WHAT?!", 270, y0 + 120, seg(t, 15.3, 15.55))


def tile(c, nm, x, y, k):
    sc = eob(k)
    c.save(); c.translate(x, y); c.scale(sc, sc)
    A.rr(c, -26, -26, 52, 52, 8); c.set_source_rgb(0.07, 0.09, 0.12); c.fill_preserve(); c.set_source_rgb(*TEAL); c.set_line_width(2.5); c.stroke()
    if nm == "BUSINESS":
        c.set_source_rgb(0.95, 0.95, 0.97); c.rectangle(-14, -6, 28, 20); c.fill()
        for j in range(4):
            c.set_source_rgb(*(RED if j % 2 == 0 else (1, 1, 1))); c.rectangle(-16 + j * 8, -14, 8, 8); c.fill()
    elif nm == "INVEST":
        c.set_source_rgb(*GREEN); c.set_line_width(4); c.move_to(-14, 12); c.line_to(-4, 0); c.line_to(4, 6); c.line_to(15, -12); c.stroke()
    else:
        c.set_source_rgb(*GOLD); c.move_to(-16, 0); c.line_to(0, -15); c.line_to(16, 0); c.close_path(); c.fill(); c.rectangle(-11, 0, 22, 14); c.fill()
    c.restore()


def tower(c, t):
    h = tower_h(t)
    if h < 2: return 0
    base = FLO[2][1]
    n = int(h / 9)
    glow(c, TX, base - h / 2, max(120, h * 0.6), GOLD, 0.18)
    for i in range(n):
        y = base - 4 - i * 9
        c.save(); c.translate(TX, y); c.scale(1, 0.32); c.arc(0, 0, 46, 0, 2 * math.pi); c.set_source_rgb(0.62, 0.43, 0.06); c.fill(); c.restore()
        c.save(); c.translate(TX, y - 3); c.scale(1, 0.32); c.arc(0, 0, 46, 0, 2 * math.pi); c.set_source_rgb(*GOLD); c.fill(); c.restore()
    # breaks through the slabs
    for slab in (FLO[1][1], FLO[0][1]):
        if base - h < slab + 6:
            c.set_source_rgb(0.08, 0.08, 0.1)
            for side in (-1, 1):
                c.move_to(TX + side * 50, slab - 4); c.line_to(TX + side * 70, slab - 12); c.line_to(TX + side * 64, slab + 2); c.line_to(TX + side * 82, slab + 10)
                c.set_line_width(3); c.set_source_rgba(0, 0, 0, 0.7); c.stroke()
            k = seg(t, 0, 99)
    return h


def rich(c, t):
    y0, fy = FLO[2]
    label(c, "RICH MINDSET", 400, y0 + 46, 26, TEAL)
    for i, (nm, yr, row) in enumerate(TILES):
        s0 = Y0 + (yr - 1) * YD + 0.6 + (0.4 if i == 4 else 0)
        k = seg(t, s0, s0 + 0.35)
        if k > 0:
            col = {"BUSINESS": 0, "INVEST": 1, "ASSETS": 2}[nm]
            x = 330 + col * 76; y = fy - 40 - row * 70
            tile(c, nm, x, y, k)
            if row == 0:
                label(c, nm, x, y - 42 - (16 if col == 1 else 0), 15, WHITE, k * (1 - seg(t, Y0 + 3 * YD + 0.4, Y0 + 3 * YD + 0.6)))
    h = tower(c, t)
    k = year_at(t)
    # where he stands
    walk = ease(seg(t, Y0 + 1.6, Y0 + 2.5))
    x = lerp(160, TX, walk)
    hipy = fy - 84 * SP - (h if walk >= 1 else 0)
    stepping = 0 < walk < 1
    P = {"armL": (-0.15, 0.2), "armR": (0.3, 0.4), "head": 0.04 * math.sin(t * 2)}
    if stepping:
        st = math.sin(t * 14) * 0.45
        P = {"legL": (st, 0.1), "legR": (-st, 0.1), "armL": (-st * 0.6, 0.3), "armR": (st * 0.6, 0.3)}
    if k >= 1 and t < END5 and not stepping:
        s0 = Y0 + (k - 1) * YD; u = seg(t, s0 + 0.4, s0 + 0.9)
        P["armR"] = (lerp(0.3, 1.3, math.sin(math.pi * u)), 0.2)
    # on the poor floor: steps off, walks to the poor man, slaps
    if t > END5 + 0.4:
        y0p, fyp = FLO[0]
        w2 = ease(seg(t, END5 + 0.5, SLAP - 0.15))
        x = lerp(TX, PX + 100, w2); hipy = fyp - 84 * SP
        st = math.sin(t * 14) * 0.45 * (0 < w2 < 1)
        P = {"legL": (st, 0.1), "legR": (-st, 0.1), "armL": (-0.2, 0.3), "armR": (0.2, 0.3)}
        if w2 >= 1:
            sl = seg(t, SLAP - 0.15, SLAP + 0.1)
            P = {"armR": (lerp(-1.5, 1.9, eout(sl)), 0.1), "armL": (-0.3, 0.3), "lean": -0.05 + 0.12 * sl}
            if t > SLAP + 0.6:
                P = {"armL": (-0.6, 1.9), "armR": (0.6, -1.9), "head": -0.1}   # arms crossed, done
        person(c, x, hipy, SP, P, WHITE, TEAL, -1)
        if SLAP - 0.05 < t < SLAP + 0.5:
            kk = seg(t, SLAP - 0.05, SLAP + 0.5)
            for i in range(8):
                a = i * math.pi / 4
                c.set_source_rgba(1, 1, 1, 1 - kk); c.set_line_width(4)
                c.move_to(PX + 30 + math.cos(a) * (20 + 40 * kk), fyp - 220 + math.sin(a) * (20 + 40 * kk))
                c.line_to(PX + 30 + math.cos(a) * (34 + 60 * kk), fyp - 220 + math.sin(a) * (34 + 60 * kk)); c.stroke()
            text(c, "SLAP!", PX + 210, fyp - 195, 44, WHITE, 1 - kk, "anton")
        return
    person(c, x, hipy, SP, P, WHITE, TEAL, 1)
    plus3k(c, x + 98 if walk >= 1 else x + 110, hipy - 110 if walk >= 1 else hipy - 40, t)
    if h > 2:
        v = interp(VAL, t, 0.4, 2.4)
        text(c, f"${int(v):,}", TX, hipy - 175, 34, GOLD, 1, "anton")


def draw(c, t):
    z = 1 + 0.03 * ease(seg(t, 0, T))
    c.save(); c.translate(540, 900); c.scale(z, z); c.translate(-540, -900)
    c.set_source_rgb(0.05, 0.05, 0.09); c.paint()
    floors(c, t)
    middle_floor(c, t)
    poor_floor(c, t)
    # the tower and the rich man sit on top of the floors they break through
    rich(c, t)
    c.restore()
    header(c, t)
    e = ease(seg(t, 18.0, 18.4))
    if e > 0:
        c.set_source_rgba(0.02, 0.02, 0.03, 0.88 * e); c.paint()
        text(c, "Your salary doesn't decide", 540, 860, 50, WHITE, e, "bold")
        text(c, "where you end up.", 540, 940, 58, GREEN, ease(seg(t, 18.3, 18.7)), "bold")
        label(c, "Example numbers. Not financial advice.", 540, 1010, 20, GREY, e)


def _sfx():
    s = []
    for k in range(5):
        s0 = Y0 + k * YD
        s += [(s0, "coin", 0.18), (s0 + 0.75, "whoosh", 0.12), (s0 + 0.9, "coin", 0.15), (s0 + 0.9, "register", 0.12)]
    s += [(11.35, "crack", 0.25), (14.25, "crack", 0.3), (END5 + 0.1, "coins_pour", 0.3),
          (SLAP, "stomp", 0.45), (SLAP + 0.35, "crash", 0.2), (18.0, "whoosh", 0.18)]
    return s


EP = {"seconds": T, "draw": draw, "music": "m03_upbeat_tech.mp3", "music_vol": 0.45, "mark": "", "sfx": _sfx()}

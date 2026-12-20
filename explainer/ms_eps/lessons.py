"""Remake of @lafangatoonsx DfEXSCmvI7C (39 s, 128K likes): 5 mini lessons side by side, neon stick figures, wordless.
1 MULTITASKING vs FOCUS: one digs many shallow holes along the ground, the other digs one deep shaft and strikes a
glowing gem. 2 YOUR WORDS vs YOUR ACTIONS on a hanging scale: a pile of word bricks loses to one small glowing action.
3 MOTIVATED vs DISCIPLINED at the gym with a calendar: motivated quits on day 2 and slumps, disciplined trains to day
365 and gets big. 4 EASY NOW, HARDER LATER vs HARD NOW, EASY LATER: one rides a ball downhill into a pit and must push
it out, the other pushes it uphill then strolls. 5 THE POWER OF CONSISTENCY: a crowd pushes boulders uphill and drops
out one by one (TOO HARD, THEY LAUGHED ...), one keeps going and crests at sunrise.
Our differences: money labels (SPEND NOW / INVEST NOW, the gem and the boulders are gold coins), our colours, a
SAVE + SHARE end card instead of their like/follow card."""
import math
import numpy as np
import cairocffi as cairo
from ms import stick, coin, glow, label, seg, ease, eout, eob, clamp, lerp, GOLD, WHITE, GREY, text
import arena as A

T = 38.5
BG = (0.035, 0.03, 0.1); EARTH = (0.11, 0.07, 0.27); EDGE = (0.45, 0.3, 1.0)
CORAL = (1.0, 0.56, 0.5); PINK = (1.0, 0.38, 0.78); VIOLET = (0.62, 0.45, 1.0)
SC = [(0.0, 7.0), (7.0, 13.6), (13.6, 21.0), (21.0, 28.2), (28.2, 35.6), (35.6, T)]


def ground_fill(c, pts, col=EARTH, edge=EDGE, bottom=1920):
    c.move_to(pts[0][0], bottom)
    for p in pts: c.line_to(*p)
    c.line_to(pts[-1][0], bottom); c.close_path(); c.set_source_rgb(*col); c.fill()
    c.set_source_rgba(*edge, 0.8); c.set_line_width(4); c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    c.stroke()


def title(c, s, x, y, col=WHITE, a=1.0, size=30):
    text(c, s, x, y, size, col, a, "bold")


def bigcoin(c, x, y, r, rot=0.0, a=1.0, glowk=0.4):
    glow(c, x, y, r * 2.0, GOLD, glowk * a)
    c.save(); c.translate(x, y); c.rotate(rot)
    c.arc(0, 0, r, 0, 6.3); c.set_source_rgba(0.75, 0.5, 0.08, a); c.fill()
    c.arc(0, 0, r * 0.8, 0, 6.3); c.set_source_rgba(1, 0.8, 0.28, a); c.fill()
    A.font(c, r * 0.9, "bold"); e = c.text_extents("$")
    c.move_to(-e[4] / 2 - e[0], e[3] / 2); c.set_source_rgba(0.75, 0.5, 0.08, a); c.show_text("$"); c.new_path()
    c.restore()


# ------------------------------------------------------------------ 1 multitasking vs focus
def scene1(c, t):
    u = t - SC[0][0]
    pan = 250 * ease(seg(u, 1.8, 6.0))
    GY = 820 - pan
    a = 1 - ease(seg(u, 6.6, 7.0))
    title(c, "MULTITASKING", 270, 330, CORAL, a); title(c, "FOCUS", 780, 330, WHITE, a)
    # ground with many shallow holes (left) and one deep shaft (right)
    nh = int(clamp((u - 0.3) / 0.75, 0, 8))
    pts = [(0, GY)]
    for k in range(8):
        hx = 70 + k * 62
        d = 34 if k < nh else (34 * seg((u - 0.3) % 0.75, 0, 0.6) if k == nh else 0)
        if d > 0:
            pts += [(hx - 24, GY), (hx - 14, GY + d), (hx + 14, GY + d), (hx + 24, GY)]
    depth = 30 + 560 * ease(seg(u, 0.3, 5.3))
    pts += [(735, GY), (735, GY + depth), (825, GY + depth), (825, GY), (1080, GY)]
    ground_fill(c, pts)
    c.set_source_rgb(*BG); c.rectangle(737, GY - 2, 86, depth); c.fill()
    g = cairo.LinearGradient(0, GY, 0, GY + depth); g.add_color_stop_rgba(0, *VIOLET, 0.0); g.add_color_stop_rgba(1, *VIOLET, 0.25)
    c.set_source(g); c.rectangle(737, GY, 86, depth); c.fill()
    # gem (gold nugget) under the shaft
    gy = GY + 600
    hit = seg(u, 5.3, 5.7)
    gk = 0.35 + 0.65 * hit
    glow(c, 780, gy, 120 + 260 * hit, GOLD, 0.5 * gk)
    c.save(); c.translate(780, gy); c.rotate(0.3)
    c.move_to(0, -26); c.line_to(24, 0); c.line_to(0, 26); c.line_to(-24, 0); c.close_path(); c.set_source_rgba(1, 0.85, 0.35, 0.6 + 0.4 * hit); c.fill()
    c.restore()
    if hit > 0:
        for j in range(14):
            ang = j / 14 * 6.28; r = 30 + 200 * eout(seg(u, 5.3, 6.3))
            c.set_source_rgba(1, 0.9, 0.5, 1 - seg(u, 5.6, 6.3)); c.arc(780 + math.cos(ang) * r, gy + math.sin(ang) * r * 0.6, 4, 0, 6.3); c.fill()
    # multitasker walks along, digs a little at each spot
    k = clamp((u - 0.3) / 0.75, 0, 8)
    hx = 70 + min(int(k), 7) * 62 - 40
    ph = k % 1
    dig = math.sin(ph * math.pi * 2)
    J = stick(c, (hx, GY - 74 + 4 * abs(dig)), (hx + 22 + 10 * dig, GY - 74 - 78), ((hx + 40, GY - 100 + 30 * dig), (hx + 58, GY - 70 + 30 * dig)),
              ((hx - 12, GY), (hx + 14, GY)), 0.95, CORAL, lbend=(-1, -1), abend=(1, 1))
    c.set_source_rgb(0.85, 0.85, 0.9); c.set_line_width(5); h1, h2 = J["hands"]
    c.move_to(*h1); c.line_to(h2[0] + 22, h2[1] + 40); c.stroke()
    # focus digger at the bottom of the shaft
    fy = GY + depth
    dig2 = math.sin(u * 8)
    fx = 780
    J2 = stick(c, (fx - 6, fy - 74 + 4 * abs(dig2)), (fx + 12 + 8 * dig2, fy - 74 - 78), ((fx + 14, fy - 110 + 34 * dig2), (fx + 24, fy - 80 + 34 * dig2)),
               ((fx - 20, fy), (fx + 8, fy)), 0.95, WHITE, lbend=(-1, -1), abend=(1, 1))
    c.set_source_rgb(0.85, 0.85, 0.9); c.set_line_width(5); h1, h2 = J2["hands"]
    c.move_to(*h1); c.line_to(h2[0] + 6, h2[1] + 44); c.stroke()
    for j in range(3):   # dirt flicks out of the shaft
        ph = (u * 1.3 + j / 3) % 1
        c.set_source_rgba(*VIOLET, 0.8 * (1 - ph)); c.arc(780 + (ph * 160) * (1 if j % 2 else -1), fy - 60 - ph * 260 + ph * ph * 300, 5, 0, 6.3); c.fill()
    if hit > 0:   # the digger raises the nugget
        title(c, "STRUCK GOLD", 780, max(420, GY + depth - 260), GOLD, ease(seg(u, 5.4, 5.7)) * a, 30)


# ------------------------------------------------------------------ 2 words vs actions on a scale
def scene2(c, t):
    u = t - SC[1][0]
    nw = int(clamp((u - 0.4) / 0.42, 0, 9))
    drop = seg(u, 4.6, 5.1)
    tilt = -0.03 * nw if drop <= 0 else lerp(-0.27, 0.3, eob(drop))
    tilt += 0.02 * math.sin(u * 3) * (1 - drop)
    px, py = 540, 560
    c.set_source_rgba(0.8, 0.8, 0.9, 0.7); c.set_line_width(3); c.move_to(px, 190); c.line_to(px, py); c.stroke()
    L = 290
    lx, ly = px - math.cos(tilt) * L, py - math.sin(tilt) * L
    rx, ry = px + math.cos(tilt) * L, py + math.sin(tilt) * L
    c.set_source_rgb(*WHITE); c.set_line_width(7); c.move_to(lx, ly); c.line_to(rx, ry); c.stroke()
    c.arc(px, py, 10, 0, 6.3); c.set_source_rgb(*PINK); c.fill()
    pans = []
    for (ex, ey) in ((lx, ly), (rx, ry)):
        by = ey + 190
        c.set_source_rgba(0.8, 0.8, 0.9, 0.6); c.set_line_width(2)
        c.move_to(ex, ey); c.line_to(ex - 90, by); c.move_to(ex, ey); c.line_to(ex + 90, by); c.stroke()
        c.save(); c.translate(ex, by); c.scale(1, 0.35); c.arc(0, 0, 100, 0, math.pi); c.restore()
        c.set_source_rgb(0.25, 0.18, 0.55); c.fill()
        c.set_source_rgb(*VIOLET); c.rectangle(ex - 100, by - 3, 200, 6); c.fill()
        pans.append((ex, by))
    (wx, wy), (ax, ay) = pans
    for b in range(nw):   # word bricks
        row, col = b // 3, b % 3
        c.set_source_rgb(0.72, 0.72, 0.8); A.rr(c, wx - 72 + col * 50, wy - 26 - row * 24, 44, 20, 3); c.fill()
        A.font(c, 11, "bold"); c.move_to(wx - 66 + col * 50, wy - 12 - row * 24); c.set_source_rgb(0.2, 0.2, 0.3); c.show_text("blah"); c.new_path()
    label(c, "YOUR WORDS", wx, wy + 70, 28, WHITE)
    label(c, "YOUR ACTIONS", ax, ay + 70, 28, PINK)
    # talker on the left keeps adding words
    tx = 130
    talk = math.sin(u * 7)
    J = stick(c, (tx, 1150 - 74), (tx + 4, 1150 - 74 - 80), ((tx + 40, 1000 + 20 * talk), (tx - 26, 1150 - 100)), ((tx - 12, 1150), (tx + 12, 1150)), 1.0, WHITE, lbend=(-1, -1), abend=(1, 1))
    if u < 4.4:
        hd = J["head"]
        for q in range(3):
            ph = (u * 2 + q / 3) % 1
            c.set_source_rgba(1, 1, 1, 0.6 * (1 - ph)); c.set_line_width(3); c.arc(hd[0] + 20, hd[1], 12 + ph * 30, -0.6, 0.6); c.stroke()
    if u < 4.4 and nw < 9:   # brick flying to the pan
        k = ((u - 0.4) / 0.42) % 1
        bx = lerp(tx + 40, wx - 72 + (nw % 3) * 50 + 22, k); by = lerp(990, wy - 16 - (nw // 3) * 24, k) - 120 * math.sin(math.pi * k)
        c.set_source_rgb(0.72, 0.72, 0.8); A.rr(c, bx - 22, by - 10, 44, 20, 3); c.fill()
    # doer on the right places one glowing block
    dx = 930
    k = ease(seg(u, 3.6, 4.6))
    hand = (lerp(dx - 30, ax + 10, k), lerp(1150 - 140, ay - 40, k))
    stick(c, (dx, 1150 - 74), (dx - 6, 1150 - 74 - 80), (hand, (dx - 30, 1150 - 110)), ((dx - 12, 1150), (dx + 12, 1150)), 1.0, CORAL, lbend=(1, 1), abend=(-1, -1))
    bx, by = (hand[0], hand[1]) if drop <= 0 else (ax, ay - 22)
    glow(c, bx, by, 90 + 80 * drop, GOLD, 0.5)
    c.set_source_rgb(1, 0.82, 0.35); A.rr(c, bx - 24, by - 18, 48, 36, 5); c.fill()
    c.set_source_rgba(*VIOLET, 0.6); c.set_line_width(2); c.move_to(0, 1150); c.line_to(1080, 1150); c.stroke()


# ------------------------------------------------------------------ 3 motivated vs disciplined
def press_rack(c, x, fy):
    c.set_source_rgba(0.35, 0.3, 0.6, 0.9); c.set_line_width(6)
    for dx in (-110, 110):
        c.move_to(x + dx, fy); c.line_to(x + dx, fy - 320); c.stroke()
    c.move_to(x - 110, fy - 320); c.line_to(x + 110, fy - 320); c.stroke()


def lifter(c, x, fy, s, col, lift, plates=1.0):
    hiph = 84 * s
    hip = (x, fy - hiph); sh = (x, hip[1] - 98 * s)
    bar_y = lerp(sh[1] - 4, sh[1] - 96 * s, lift)
    hands = ((x - 46 * s, bar_y), (x + 46 * s, bar_y))
    J = stick(c, hip, sh, hands, ((x - 22 * s, fy), (x + 22 * s, fy)), s, col, lbend=(1, -1), abend=(-1, 1))
    c.set_source_rgb(0.85, 0.85, 0.9); c.set_line_width(6); c.move_to(x - 120 * s, bar_y); c.line_to(x + 120 * s, bar_y); c.stroke()
    for side in (-1, 1):
        c.set_source_rgb(*PINK); A.rr(c, x + side * 100 * s - 9 * plates, bar_y - 30 * plates, 18 * plates, 60 * plates, 4); c.fill()
    return J


def scene3(c, t):
    u = t - SC[2][0]
    fy = 1200
    days = int(1 + 364 * ease(seg(u, 1.6, 6.6) ** 1.3)) if u > 1.6 else 1
    mdays = 1 if u < 1.3 else 2
    months = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
    import datetime
    dd = datetime.date(2027, 1, 1) + datetime.timedelta(days=days - 1)
    mon = months[dd.month - 1]; dom = dd.day
    # calendar
    c.set_source_rgb(0.95, 0.95, 0.98); A.rr(c, 485, 430, 110, 110, 10); c.fill()
    c.set_source_rgb(*PINK); A.rr(c, 485, 430, 110, 32, 10); c.fill(); c.rectangle(485, 450, 110, 12); c.fill()
    label(c, mon, 540, 455, 22, WHITE)
    label(c, str(dom), 540, 525, 48, (0.15, 0.12, 0.3))
    title(c, "MOTIVATED", 280, 330, CORAL); title(c, "DISCIPLINED", 800, 330, WHITE)
    label(c, f"DAY {mdays:03d}", 280, 375, 26, GREY); label(c, f"DAY {days:03d}", 800, 375, 26, GOLD if days > 300 else GREY)
    for x in (280, 800): press_rack(c, x, fy)
    c.set_source_rgba(*VIOLET, 0.6); c.set_line_width(3); c.move_to(60, fy); c.line_to(1020, fy); c.stroke()
    # motivated: lifts hard on day 1, quits on day 2, slumps on a bench
    if u < 1.3:
        lifter(c, 280, fy, 1.25, CORAL, 0.5 + 0.5 * math.sin(u * 7))
    else:
        k = ease(seg(u, 1.3, 1.8))
        c.set_source_rgb(0.25, 0.2, 0.45); c.rectangle(200, fy - 70, 170, 16); c.fill(); c.rectangle(215, fy - 54, 12, 54); c.rectangle(345, fy - 54, 12, 54); c.fill()
        c.set_source_rgb(0.85, 0.85, 0.9); c.set_line_width(6); c.move_to(170, fy - 12); c.line_to(400, fy - 12); c.stroke()
        for side in (-1, 1):
            c.set_source_rgb(*PINK); A.rr(c, 285 + side * 100 - 9, fy - 42, 18, 60, 4); c.fill()
        breathe = 4 * math.sin(u * 1.5)
        hip = (270, fy - 74); sh = (300, fy - 74 - 70 + breathe)
        stick(c, hip, sh, ((310, fy - 80), (330, fy - 82)), ((320, fy), (336, fy)), 1.25, CORAL, lbend=(-1, -1), abend=(1, 1), headr=19)
        for j in range(3):   # zzz / phone glow
            ph = (u * 0.6 + j / 3) % 1
            text(c, "z", 340 + ph * 30, fy - 200 - ph * 70, 26 + 10 * ph, CORAL, 0.8 * (1 - ph), "anton")
    # disciplined: keeps lifting, grows
    grow = ease(seg(u, 2.0, 6.8))
    s = 1.25 + 0.45 * grow
    J = lifter(c, 800, fy, s, WHITE, 0.5 + 0.5 * math.sin(u * 6), 1 + 0.5 * grow)
    if grow > 0.6:
        glow(c, 800, fy - 200, 260, GOLD, 0.3 * (grow - 0.6) / 0.4)


# ------------------------------------------------------------------ 4 easy now vs hard now
def ytop(x): return 800 - 0.0011 * (x - 520) ** 2
def ybot(x): return 1020 + 0.0012 * (x - 540) ** 2


def normal(f, x):
    d = (f(x + 2) - f(x - 2)) / 4
    L = math.hypot(1, d)
    return (1 / L, d / L), (d / L, -1 / L)   # tangent (rightwards), normal (up)


def pusher(c, f, bx, r, col, t, strain=1.0, s=0.95):
    (tx, ty), (nx, ny) = normal(f, bx)
    cx, cy = bx + nx * r, f(bx) + ny * r
    hand = (cx - tx * r * 0.95 + nx * 6, cy - ty * r * 0.95 + ny * 6)
    fx = bx - r - 70; ph = t * 7
    feet = ((fx + 16 * math.sin(ph), f(fx + 16 * math.sin(ph))), (fx - 16 * math.sin(ph), f(fx - 16 * math.sin(ph))))
    mid = (fx, f(fx))
    sh = (hand[0] - 55, hand[1] - 10)
    hip = (mid[0] + 10, mid[1] - 72)
    stick(c, hip, sh, (hand, (hand[0] - 4, hand[1] + 14)), feet, s, col, lbend=(-1, -1), abend=(1, 1))
    if strain > 0.5:
        for j in range(2):
            ph2 = (t * 1.5 + j / 2) % 1
            c.set_source_rgba(0.6, 0.85, 1, 0.9 * (1 - ph2)); c.arc(sh[0] - 4 + j * 8, sh[1] - 50 + ph2 * 30, 4, 0, 6.3); c.fill()
    return cx, cy


def scene4(c, t):
    u = t - SC[3][0]
    r = 52
    # top panel: SPEND NOW, HARDER LATER
    c.set_source_rgba(1, 1, 1, 0.06); c.rectangle(0, 858, 1080, 4); c.fill()
    pts = [(x, ytop(x)) for x in range(0, 1081, 20)]
    c.save(); c.rectangle(0, 200, 1080, 658); c.clip()
    ground_fill(c, pts, bottom=858)
    title(c, "SPEND NOW", 340, 300, CORAL, 1, 34)
    title(c, "HARDER LATER", 860, 790, CORAL, 1, 30)
    if u < 3.3:
        bx = lerp(110, 520, seg(u, 0.2, 3.3) ** 2)
        (tx, ty), (nx, ny) = normal(ytop, bx)
        cx, cy = bx + nx * r, ytop(bx) + ny * r
        bigcoin(c, cx, cy, r, (bx - 110) / r)
        top = (cx, cy - r)
        wob = math.sin(u * 10) * 4
        stick(c, (top[0], top[1] - 70), (top[0] + 4, top[1] - 150), ((top[0] - 50, top[1] - 200 + wob), (top[0] + 50, top[1] - 196 - wob)),
              ((top[0] - 14, top[1]), (top[0] + 14, top[1])), 0.95, CORAL, lbend=(1, -1), abend=(-1, 1))
    else:
        bx = lerp(520, 800, ease(seg(u, 3.5, 7.0)) * 0.9 + 0.1 * seg(u, 3.5, 7.0)) - 6 * abs(math.sin(u * 3))
        (tx, ty), (nx, ny) = normal(ytop, bx)
        cx, cy = bx + nx * r, ytop(bx) + ny * r
        bigcoin(c, cx, cy, r, (520 - 110) / r + (bx - 520) / r)
        pusher(c, ytop, bx, r, CORAL, u, 1)
    c.restore()
    # bottom panel: INVEST NOW, EASIER LATER
    pts = [(x, ybot(x)) for x in range(0, 1081, 20)]
    c.save(); c.rectangle(0, 862, 1080, 560); c.clip()
    ground_fill(c, pts, bottom=1420)
    title(c, "INVEST NOW", 230, 1330, WHITE, 1, 34)
    title(c, "EASIER LATER", 830, 1360, WHITE, 1, 30)
    if u < 3.5:
        bx = lerp(170, 520, ease(seg(u, 0.2, 3.5)) * 0.85 + 0.15 * seg(u, 0.2, 3.5))
        (tx, ty), (nx, ny) = normal(ybot, bx)
        cx, cy = bx + nx * r, ybot(bx) + ny * r
        bigcoin(c, cx, cy, r, bx / r)
        pusher(c, ybot, bx, r, WHITE, u, 1)
    else:
        bx = lerp(520, 1000, seg(u, 3.5, 5.2) ** 2) if u < 5.2 else 1000
        (tx, ty), (nx, ny) = normal(ybot, bx)
        cx, cy = bx + nx * r, ybot(bx) + ny * r
        bigcoin(c, cx, cy, r, bx / r, 1, 0.4 + 0.4 * seg(u, 5.2, 5.8))
        wx = lerp(450, 800, seg(u, 3.8, 7.2)); ph = u * 7
        feet = ((wx + 18 * math.sin(ph), ybot(wx + 18 * math.sin(ph))), (wx - 18 * math.sin(ph), ybot(wx - 18 * math.sin(ph))))
        hip = (wx, ybot(wx) - 80 + abs(math.sin(ph)) * 4); sh = (wx - 6, hip[1] - 78)
        stick(c, hip, sh, ((sh[0] - 30, sh[1] + 50), (sh[0] + 30, sh[1] + 50)), feet, 0.95, WHITE, lbend=(-1, -1), abend=(1, 1))
        if u > 5.3:   # whistles: music notes
            for j in range(2):
                ph2 = (u * 0.8 + j / 2) % 1
                text(c, "\u266a", sh[0] + 30 + ph2 * 30, sh[1] - 60 - ph2 * 60, 30, GOLD, 1 - ph2, "bold")
    c.restore()


# ------------------------------------------------------------------ 5 the power of consistency
P0, P1 = (-60, 1420), (900, 640)


def slope(s):
    return (lerp(P0[0], P1[0], s), lerp(P0[1], P1[1], s))


QUIT = [("TOO HARD", 0.9, 0.3), ("THEY LAUGHED", 1.7, 0.39), ("TOO SLOW", 2.5, 0.48), ("NO RESULTS", 3.2, 0.57),
        ("MAYBE LATER", 3.9, 0.66), ("NOT WORTH IT", 4.7, 0.76)]


def scene5(c, t):
    u = t - SC[4][0]
    sun = ease(seg(u, 5.0, 6.4))
    # sunrise behind the peak
    if sun > 0:
        glow(c, 930, 640, 300 + 300 * sun, (1, 0.6, 0.4), 0.5 * sun)
        c.arc(930, 660 - 80 * sun, 120, 0, 6.3); c.set_source_rgba(1, 0.75, 0.5, sun); c.fill()
    title(c, "THE POWER OF CONSISTENCY", 540, 300, WHITE, 1, 34)
    dx, dy = P1[0] - P0[0], P1[1] - P0[1]; L = math.hypot(dx, dy); tx, ty = dx / L, dy / L; nx, ny = ty, -tx
    pts = [P0, P1, (1100, 620)]
    ground_fill(c, pts)
    r = 46
    def yline(x):
        return lerp(P0[1], P1[1], (x - P0[0]) / dx) if x <= P1[0] else P1[1] - (x - P1[0]) * 0.11
    for i, (word, tq, s0) in enumerate(QUIT):
        climb = min(u, tq) * 0.035
        s = s0 + climb
        if u > tq:   # rolls back down
            back = (u - tq) ** 2 * 0.09
            s = max(-0.1, s - back)
        bx = slope(s)[0]
        cx, cy = bx + nx * r, yline(bx) + ny * r
        bigcoin(c, cx, cy, r, s * 30, 0.9, 0.2)
        if u <= tq:
            pusher(c, yline, bx, r, (0.75, 0.55, 0.85), u + i, 0.0, 0.85)
        else:   # the quitter sits down where he stopped
            qx = slope(s0 + tq * 0.035)[0] - r - 60
            qy = yline(qx)
            stick(c, (qx, qy - 40), (qx + 10, qy - 115), ((qx + 30, qy - 60), (qx + 40, qy - 55)), ((qx + 30, qy), (qx + 44, qy)), 0.85, (0.6, 0.45, 0.7), lbend=(-1, -1), abend=(1, 1))
            k = seg(u, tq, tq + 0.3) * (1 - seg(u, tq + 1.3, tq + 1.6))
            if k > 0:
                A.font(c, 22, "bold"); w = c.text_extents(word)[4] + 20
                c.save(); c.translate(qx - 80, qy - 200); c.scale(eob(min(1, k * 1.5)), eob(min(1, k * 1.5)))
                A.rr(c, -w / 2, -18, w, 34, 6); c.set_source_rgba(0.08, 0.06, 0.15, 0.95); c.fill()
                c.set_source_rgba(1, 1, 1, 0.8); c.set_line_width(2); A.rr(c, -w / 2, -18, w, 34, 6); c.stroke()
                text(c, word, 0, 7, 22, WHITE, 1, "bold"); c.restore()
            if i == 5 and u > 6.4:
                kk = ease(seg(u, 6.4, 6.8))
                text(c, "THIS CLOSE", qx - 80, qy - 200, 26, (1, 0.6, 0.6), kk, "bold")
    # the one who keeps going
    s = 0.22 + 0.78 * seg(u, 0.0, 5.6) ** 1.25
    bx = slope(min(1.0, s))[0] if s < 1 else P1[0]
    over = seg(u, 5.6, 6.6)
    if over > 0:
        bx = P1[0] + 120 * eout(over)
    cx, cy = bx + nx * r * (1 - over) + 0, yline(bx) - r
    if over <= 0:
        cx, cy = bx + nx * r, yline(bx) + ny * r
    bigcoin(c, cx, cy, r + 10, s * 40, 1, 0.5 + 0.4 * sun)
    if over <= 0:
        pusher(c, yline, bx, r + 10, WHITE, u * 1.2, 1.0, 1.0)
    else:   # stands on the peak, arms up
        x = P1[0] - 20; y = yline(x)
        stick(c, (x, y - 80), (x, y - 160), ((x - 50, y - 230), (x + 50, y - 230)), ((x - 16, y), (x + 16, y)), 1.0, WHITE, lbend=(1, -1), abend=(-1, 1))


# ------------------------------------------------------------------ end card
def scene6(c, t):
    u = t - SC[5][0]
    e = ease(seg(u, 0, 0.4))
    glow(c, 540, 820, 420 + 40 * math.sin(u * 3), VIOLET, 0.25 * e)
    for j in range(16):
        ph = (u * 0.3 + j * 0.13) % 1
        coin(c, 100 + (j * 173) % 880, 260 + ph * 1100, 12, 0.6 * e * math.sin(math.pi * ph), u * 4 + j)
    text(c, "5 lessons.", 540, 720, 64, WHITE, e, "bold")
    text(c, "Which one hit you?", 540, 800, 56, GOLD, ease(seg(u, 0.3, 0.7)), "bold")
    k = eob(seg(u, 0.8, 1.2))
    if k > 0:
        c.save(); c.translate(540, 960); c.scale(k, k)
        A.font(c, 40, "bold"); w = c.text_extents("SAVE + SHARE")[4] + 70
        A.rr(c, -w / 2, -40, w, 80, 40); c.set_source_rgb(*PINK); c.fill()
        text(c, "SAVE + SHARE", 0, 14, 40, WHITE, 1, "bold")
        c.restore()


SCENES = [scene1, scene2, scene3, scene4, scene5, scene6]


def draw(c, t):
    c.set_source_rgb(*BG); c.paint()
    g = cairo.RadialGradient(540, 700, 0, 540, 700, 1100); g.add_color_stop_rgba(0, 0.2, 0.1, 0.5, 0.35); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.set_source(g); c.paint()
    idx = max(i for i, (a, b) in enumerate(SC) if t >= a)
    a, b = SC[idx]
    z = 1 + 0.03 * seg(t, a, b)
    c.save(); c.translate(540, 820); c.scale(z, z); c.translate(-540, -820)
    SCENES[idx](c, t)
    c.restore()
    # lesson number tag
    if idx < 5:
        k = max(0.02, eob(seg(t, a, a + 0.35)))
        c.save(); c.translate(540, 230); c.scale(k, k)
        A.rr(c, -26, -26, 52, 52, 26); c.set_source_rgb(*PINK); c.fill()
        text(c, str(idx + 1), 0, 12, 32, WHITE, 1, "anton"); c.restore()
    # scene wipe flash
    f = 1 - seg(t, a, a + 0.25)
    if a > 0 and f > 0:
        c.set_source_rgba(0.6, 0.45, 1.0, 0.3 * f); c.paint()


def _sfx():
    s = [(a, "whoosh", 0.12) for a, b in SC[1:]]
    for k in range(8): s.append((0.5 + k * 0.75, "dig", 0.07))
    for k in range(6): s.append((0.6 + k * 0.95, "dig", 0.09))
    s += [(5.3, "chest", 0.25), (5.4, "coins_pour", 0.15), (SC[1][0] + 4.6, "stomp", 0.25), (SC[1][0] + 4.8, "coin", 0.2),
          (SC[2][0] + 1.4, "sigh", 0.18), (SC[2][0] + 6.6, "register", 0.15),
          (SC[3][0] + 0.4, "whoosh", 0.1), (SC[3][0] + 4.0, "sigh", 0.12), (SC[3][0] + 5.2, "coin", 0.15),
          (SC[4][0] + 5.0, "chest", 0.2), (SC[4][0] + 5.7, "coins_pour", 0.2), (SC[5][0] + 0.8, "coin", 0.2)]
    for w, tq, s0 in QUIT: s.append((SC[4][0] + tq, "crack", 0.06))
    return s


EP = {"seconds": T, "draw": draw, "music": "m08_deep_house_min.mp3", "music_vol": 0.42, "mark": "", "sfx": _sfx()}

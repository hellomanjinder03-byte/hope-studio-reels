"""Remake of @neuronvisuals DeZjO87xrHl (11.5 s, 137K shares, 1.12M likes, 40.7M views) SAME 5 MINUTES, DIFFERENT DAY.
Original beats: two stacked rooms at dawn, top 5 MINUTES, bottom NO TIME, a clock badge between them ticking 0:10 to
5:00. Top white figure: ALARM OFF and up, PUSH-UPS, EGGS, SHOWER, READY with a briefcase, out the bright door.
Bottom grey figure: SNOOZE (zzz), SNOOZE x2, wakes LATE!, DONUT, NO SHOWER, runs to the door. White flash, a city
street at sunset: the fresh white figure strolls with his briefcase, the grey one shuffles behind, messy (stink lines).
SAME 5 MINUTES. DIFFERENT DAY.
Our version (money twist, small changes only): same split, same clock and same order of beats; the top figure's EGGS
become $5 TO SAVINGS (a coin into a jar) and PACK LUNCH, the bottom's DONUT becomes TAXI, he walks the street with a
bought coffee; small per lane counters (SAVED TODAY / SPENT TODAY). Ending: DIFFERENT DAY turns into DIFFERENT YEAR with
a 1 year count, $5 x 365 = $1,825 saved vs $20 x 365 = $7,300 spent (example maths)."""
import math
import cairocffi as cairo
from ms import stick, glow, seg, ease, eout, eob, clamp, lerp, GOLD, WHITE, GREY, text
import arena as A

T = 14.5
RED = (1.0, 0.3, 0.32); GCOL = (0.6, 0.62, 0.68); BLUE = (0.2, 0.26, 0.5)
LANES = {"top": (40, 215, 1000, 565), "bot": (40, 880, 1000, 505)}
S = {"top": 1.15, "bot": 1.05}
FLASH = 8.15


def keys(ks, t):
    if t <= ks[0][0]: return ks[0][1]
    for (t0, v0), (t1, v1) in zip(ks, ks[1:]):
        if t0 <= t < t1: return lerp(v0, v1, ease(seg(t, t0, t1)))
    return ks[-1][1]


def L(p, q, k):
    return (lerp(p[0], q[0], k), lerp(p[1], q[1], k))


# ---------- poses (world x, screen y) ----------
def stand(x, fl, s, face=1, walk=0.0, ph=0.0, lean=0.0, bob=0.0):
    hip = (x, fl - 86 * s + abs(math.sin(ph)) * 4 * s * walk - bob)
    sh = (x + face * (4 + lean) * s, hip[1] - 68 * s + abs(lean) * 0.2 * s)
    st = 24 * s * walk
    f1 = (x + math.sin(ph) * st, fl - max(0, math.cos(ph)) * 10 * s * walk)
    f2 = (x - math.sin(ph) * st, fl - max(0, -math.cos(ph)) * 10 * s * walk)
    h1 = (sh[0] - math.sin(ph) * 20 * s * walk - 10 * s, sh[1] + 60 * s)
    h2 = (sh[0] + math.sin(ph) * 20 * s * walk + 10 * s, sh[1] + 60 * s)
    if not walk:
        f1, f2 = (x - 14 * s, fl), (x + 14 * s, fl)
    return [hip, sh, [h1, h2], [f1, f2]]


def lying(x, fl, s):
    bt = fl - 55 * s
    return [(x, bt - 14 * s), (x - 68 * s, bt - 18 * s), [(x - 30 * s, bt - 22 * s), (x - 24 * s, bt - 18 * s)],
            [(x + 86 * s, bt - 10 * s), (x + 86 * s, bt - 15 * s)]]


def mix(a, b, k):
    return [L(a[0], b[0], k), L(a[1], b[1], k), [L(a[2][0], b[2][0], k), L(a[2][1], b[2][1], k)],
            [L(a[3][0], b[3][0], k), L(a[3][1], b[3][1], k)]]


def plank(x, fl, s, d):
    return [(x + 8 * s, fl - 44 * s + d * 20 * s), (x - 56 * s, fl - 60 * s + d * 30 * s),
            [(x - 62 * s, fl), (x - 50 * s, fl)], [(x + 74 * s, fl), (x + 80 * s, fl)]]


def draw_pose(c, P, s, col, face=1):
    return stick(c, P[0], P[1], P[2], P[3], s=s, col=col, lbend=(-face, -face))


# ---------- the house (same for both lanes) ----------
def house(c, lane, fl, s, t, lit, camx):
    x0, y0, w, h = LANES[lane]
    wall = (lerp(0.07, 0.30, lit), lerp(0.08, 0.29, lit), lerp(0.13, 0.30, lit))
    c.set_source_rgb(*wall); c.rectangle(camx - 10, y0, w + 20, h); c.fill()
    c.set_source_rgb(lerp(0.05, 0.2, lit), lerp(0.05, 0.17, lit), lerp(0.08, 0.15, lit)); c.rectangle(camx - 10, fl, w + 20, y0 + h - fl); c.fill()
    # window with dawn over the bed
    wx, wy = 200, fl - 300 * s
    g = cairo.LinearGradient(0, wy, 0, wy + 120 * s); g.add_color_stop_rgb(0, 0.2, 0.2, 0.42); g.add_color_stop_rgb(1, 0.95, 0.6, 0.45)
    c.set_source(g); c.rectangle(wx, wy, 130 * s, 120 * s); c.fill()
    c.set_source_rgba(0.1, 0.1, 0.12, 1); c.set_line_width(5); c.rectangle(wx, wy, 130 * s, 120 * s); c.stroke()
    c.move_to(wx + 65 * s, wy); c.line_to(wx + 65 * s, wy + 120 * s); c.stroke()
    # nightstand + alarm
    c.set_source_rgb(0.22, 0.16, 0.12); c.rectangle(55, fl - 62 * s, 60 * s, 62 * s); c.fill()
    # bed
    c.set_source_rgb(0.25, 0.17, 0.12); c.rectangle(130, fl - 80 * s, 16 * s, 80 * s); c.fill()
    c.set_source_rgb(0.2, 0.22, 0.3); A.rr(c, 140, fl - 58 * s, 260 * s, 30 * s, 8); c.fill()
    c.set_source_rgb(0.82, 0.82, 0.86); A.rr(c, 150, fl - 70 * s, 60 * s, 18 * s, 8); c.fill()
    # mat, desk + jar, kitchen counter, shower, door
    c.set_source_rgb(0.18, 0.35, 0.4); c.rectangle(470, fl - 6, 190, 6); c.fill()
    c.set_source_rgb(0.3, 0.22, 0.16); c.rectangle(760, fl - 78 * s, 150, 10); c.fill(); c.rectangle(770, fl - 70 * s, 8, 70 * s); c.fill(); c.rectangle(892, fl - 70 * s, 8, 70 * s); c.fill()
    c.set_source_rgb(0.32, 0.3, 0.3); c.rectangle(1040, fl - 86 * s, 190, 86 * s); c.fill()
    c.set_source_rgb(0.5, 0.48, 0.46); c.rectangle(1030, fl - 92 * s, 210, 10); c.fill()
    c.set_source_rgba(0.6, 0.7, 0.8, 0.12 + 0.1 * lit); c.rectangle(1340, fl - 290 * s, 150, 290 * s); c.fill()
    c.set_source_rgb(0.7, 0.72, 0.75); c.rectangle(1395, fl - 290 * s, 40, 10); c.fill(); c.rectangle(1410, fl - 300 * s, 8, 14); c.fill()
    c.set_source_rgb(0.3, 0.18, 0.12); c.rectangle(1690, fl - 230 * s, 110, 230 * s); c.fill()
    c.set_source_rgb(0.85, 0.7, 0.3); c.arc(1702, fl - 115 * s, 5, 0, 6.3); c.fill()


def alarm(c, fl, s, t, ringing):
    x, y = 70, fl - 62 * s - 22
    sh = 3 * math.sin(t * 60) if ringing else 0
    c.set_source_rgb(0.15, 0.15, 0.18); A.rr(c, x + sh, y, 46, 22, 5); c.fill()
    glow(c, x + 23 + sh, y + 11, 40, RED, 0.5 if ringing else 0.25)
    text(c, "6:00", x + 23 + sh, y + 17, 15, RED, 1, "bold")


def door_open(c, fl, s, k):
    if k <= 0: return
    c.set_source_rgba(1, 0.95, 0.75, k); c.rectangle(1690, fl - 230 * s, 110 * k, 230 * s); c.fill()
    glow(c, 1745, fl - 115 * s, 260, (1, 0.9, 0.6), 0.5 * k)


def zz(c, x, y, t, t0):
    for i in range(3):
        ph = ((t - t0) * 0.7 + i / 3) % 1
        text(c, "z", x + 20 * ph + i * 6, y - 60 * ph, 22 + 10 * ph, (0.75, 0.78, 0.9), 0.9 * (1 - ph), "bold")


# ---------- top lane: 5 MINUTES ----------
TOP_X = [(0, 250), (1.15, 250), (1.5, 470), (2.65, 470), (3.0, 800), (4.05, 800), (4.4, 1110), (5.45, 1110), (5.8, 1415), (6.65, 1415), (7.6, 1690)]
TOP_LAB = [(0, "ALARM OFF"), (1.1, "PUSH UPS"), (2.6, "$5 TO SAVINGS"), (4.0, "PACK LUNCH"), (5.4, "SHOWER"), (6.6, "READY")]
BOT_X = [(0, 250), (4.9, 250), (5.2, 300), (6.4, 1500), (7.0, 1690)]
BOT_LAB = [(0, "SNOOZE"), (2.0, "SNOOZE x2"), (4.2, "LATE!"), (5.0, "NO SHOWER"), (6.5, "TAXI"), (7.3, "TAXI + COFFEE")]


def walking(ks, t):
    for (t0, v0), (t1, v1) in zip(ks, ks[1:]):
        if t0 <= t < t1 and v0 != v1: return True
    return False


def lane_top(c, t):
    lane = "top"; x0, y0, w, h = LANES[lane]; s = S[lane]; fl = y0 + 470
    x = keys(TOP_X, t); camx = clamp(x - 420, 0, 870)
    lit = ease(seg(t, 0.5, 0.8))
    c.save(); c.rectangle(x0, y0, w, h); c.clip(); c.translate(x0 - camx, 0)
    house(c, lane, fl, s, t, lit, camx)
    alarm(c, fl, s, t, t < 0.45)
    door_open(c, fl, s, ease(seg(t, 7.4, 7.9)))
    # jar on the desk
    jx, jy = 850, fl - 78 * s
    n = 6 + (1 if t > 3.55 else 0)
    c.set_source_rgba(0.75, 0.85, 0.95, 0.35); A.rr(c, jx - 26, jy - 70, 52, 70, 8); c.fill()
    for i in range(n):
        c.set_source_rgb(*GOLD); c.arc(jx - 12 + (i % 3) * 12, jy - 10 - (i // 3) * 11, 7, 0, 6.3); c.fill()
    # lunch box on the counter
    bx, by = 1135, fl - 92 * s
    if t < 6.6:
        c.set_source_rgb(0.25, 0.55, 0.45); A.rr(c, bx - 34, by - 30, 68, 30, 6); c.fill()
        lid = ease(seg(t, 4.9, 5.2))
        c.save(); c.translate(bx - 34, by - 30); c.rotate(-0.9 * (1 - lid) if t > 4.4 else 0)
        c.set_source_rgb(0.3, 0.65, 0.55); A.rr(c, 0, -8, 68, 9, 4); c.fill(); c.restore()
        if t < 5.0 and t > 4.45:
            for i in range(3):
                c.set_source_rgb(*((0.9, 0.75, 0.3), (0.4, 0.75, 0.35), (0.9, 0.4, 0.3))[i]); c.arc(bx - 18 + i * 18, by - 34 - 40 * (1 - seg(t, 4.45 + i * 0.15, 4.65 + i * 0.15)), 8, 0, 6.3); c.fill()
    # body
    walk = walking(TOP_X, t)
    ph = t * 11
    if t < 0.4:
        P = lying(250, fl, s); P[2][0] = L(P[2][0], (95, fl - 85 * s), ease(seg(t, 0.15, 0.35)))
    elif t < 1.15:
        P = mix(lying(250, fl, s), stand(250, fl, s), ease(seg(t, 0.45, 1.05)))
    elif 1.55 < t < 2.6:
        d = 0.5 - 0.5 * math.cos((t - 1.75) * 2 * math.pi / 0.3) if 1.75 < t < 2.35 else 0
        k = ease(seg(t, 1.55, 1.75)) * (1 - ease(seg(t, 2.4, 2.6)))
        P = mix(stand(470, fl, s), plank(470, fl, s, d), k)
    elif 3.05 < t < 4.0:   # coin into the jar
        P = stand(800, fl, s); r = ease(seg(t, 3.1, 3.35)) * (1 - ease(seg(t, 3.6, 3.85)))
        P[2][1] = L(P[2][1], (jx - 8, jy - 86), r)
    elif 4.45 < t < 5.4:
        P = stand(1110, fl, s); w2 = math.sin(t * 14) * 8 * s
        P[2][0] = (bx - 30 + w2, by - 40); P[2][1] = (bx + 20 - w2, by - 36)
    elif 5.85 < t < 6.65:
        P = stand(1415, fl, s); hd = P[1]
        P[2][0] = (hd[0] - 20 * s + math.sin(t * 20) * 6, hd[1] - 30 * s); P[2][1] = (hd[0] + 20 * s - math.sin(t * 20) * 6, hd[1] - 30 * s)
    else:
        P = stand(x, fl, s, 1, 1.0 if walk else 0.0, ph)
    if 5.85 < t < 6.65:   # shower water
        for i in range(14):
            yy = (t * 900 + i * 53) % (260 * s); xx = 1395 + (i * 7) % 40
            c.set_source_rgba(0.7, 0.85, 1, 0.6); c.set_line_width(2); c.move_to(xx, fl - 280 * s + yy); c.line_to(xx, fl - 268 * s + yy); c.stroke()
    J = draw_pose(c, P, s, WHITE)
    if t > 6.6:   # briefcase + lunch bag
        hx, hy = J["hands"][1]
        c.set_source_rgb(0.45, 0.3, 0.18); A.rr(c, hx - 18, hy, 36, 26, 4); c.fill()
    if 3.35 < t < 3.6:
        k = seg(t, 3.35, 3.6); c.set_source_rgb(*GOLD); c.arc(jx, lerp(jy - 86, jy - 30, k * k), 8, 0, 6.3); c.fill()
    if 3.55 < t < 4.4:
        k = seg(t, 3.55, 4.4); text(c, "+$5", jx, jy - 100 - 30 * eout(k), 34, GOLD, 1 - k * k, "anton")
    c.restore()
    return x0, y0, w, h


def lane_bot(c, t):
    lane = "bot"; x0, y0, w, h = LANES[lane]; s = S[lane]; fl = y0 + 420
    x = keys(BOT_X, t); camx = clamp(x - 420, 0, 870)
    c.save(); c.rectangle(x0, y0, w, h); c.clip(); c.translate(x0 - camx, 0)
    house(c, lane, fl, s, t, 0.0, camx)
    ring = t < 0.5 or 2.2 < t < 2.55 or 4.0 < t < 4.3
    alarm(c, fl, s, t, ring)
    door_open(c, fl, s, ease(seg(t, 6.6, 7.0)))
    ph = t * 15
    if t < 4.25:
        P = lying(250, fl, s)
        for t0, t1 in ((0.35, 0.65), (2.3, 2.6)):
            r = math.sin(seg(t, t0, t1) * math.pi)
            P[2][0] = L(P[2][0], (95, fl - 85 * s), r)
    elif t < 5.0:
        k = eob(seg(t, 4.25, 4.55))
        P = mix(lying(250, fl, s), stand(250, fl, s), k)
    else:
        P = stand(x, fl, s, 1, 1.4 if walking(BOT_X, t) else 0.0, ph, lean=18 if walking(BOT_X, t) else 0)
    J = draw_pose(c, P, s, GCOL)
    if t < 4.25:   # blanket over him
        c.set_source_rgb(*BLUE); A.rr(c, 205, fl - 92 * s, 200 * s, 40 * s, 14); c.fill()
        zz(c, 150, fl - 95 * s, t, 0)
    hd = J["head"]
    if 4.25 < t < 5.2:
        k = seg(t, 4.25, 4.45); text(c, "!", hd[0], hd[1] - 30 - 20 * eout(k), 54, RED, 1 - seg(t, 5.0, 5.2), "anton")
    if t > 5.0:   # messy hair + stink lines
        c.set_source_rgba(*GCOL, 1); c.set_line_width(4)
        for i in range(4):
            a = -1.2 + i * 0.7
            c.move_to(hd[0] + math.cos(a) * 18, hd[1] - abs(math.sin(a)) * 18); c.line_to(hd[0] + math.cos(a) * 30, hd[1] - abs(math.sin(a)) * 30 - 4); c.stroke()
        for i in range(2):
            c.set_source_rgba(0.55, 0.7, 0.4, 0.7); c.set_line_width(3)
            bx = hd[0] - 40 - i * 16; by = hd[1] + 10
            c.move_to(bx, by)
            for j in range(6): c.line_to(bx + math.sin(t * 9 + j + i) * 6, by - j * 8)
            c.stroke()
    if t > 6.4:   # phone: taxi booked
        hx, hy = J["hands"][1]
        c.set_source_rgb(0.1, 0.1, 0.12); A.rr(c, hx - 8, hy - 30, 18, 30, 3); c.fill()
        c.set_source_rgb(1, 0.85, 0.2); c.rectangle(hx - 5, hy - 26, 12, 22); c.fill()
    c.restore()
    return x0, y0, w, h


def lane_text(c, t, lane, title, labs, col):
    x0, y0, w, h = LANES[lane]
    sub = [s for a, s in labs if a <= t][-1]
    A.rr(c, x0 + 18, y0 + 16, 300, 80, 12); c.set_source_rgba(0, 0, 0, 0.35); c.fill()
    text(c, title, x0 + 34, y0 + 52, 32, col, 1, "bold", "l")
    text(c, sub, x0 + 34, y0 + 84, 24, (0.8, 0.82, 0.86) if sub != "LATE!" else RED, 1, "bold", "l")


def counter_box(c, x, y, title, val, col, k=1.0):
    if k <= 0: return
    A.rr(c, x - 230, y - 44, 230, 84, 12); c.set_source_rgba(0, 0, 0, 0.45 * k); c.fill()
    text(c, title, x - 16, y - 12, 20, (0.8, 0.82, 0.86), k, "bold", "r")
    text(c, val, x - 16, y + 28, 36, col, k, "anton", "r")


def rooms(c, t):
    c.set_source_rgb(0.02, 0.02, 0.03); c.paint()
    lane_top(c, t); lane_bot(c, t)
    lane_text(c, t, "top", "5 MINUTES", TOP_LAB, WHITE)
    lane_text(c, t, "bot", "NO TIME", BOT_LAB, GCOL)
    saved = 5 if t > 3.55 else 0
    spent = 20 if t > 7.4 else (15 if t > 6.7 else 0)
    counter_box(c, 1020, 265, "SAVED TODAY", f"${saved}", GOLD)
    counter_box(c, 920, 930, "SPENT TODAY", f"${spent}", RED if spent else (0.8, 0.82, 0.86))
    # clock badge
    secs = int(300 * clamp((t - 0.1) / 7.9))
    cx, cy = 540, 828
    c.arc(cx, cy, 44, 0, 6.3); c.set_source_rgb(0.05, 0.05, 0.07); c.fill()
    c.set_source_rgba(1, 1, 1, 0.9); c.set_line_width(4); c.arc(cx, cy, 44, -math.pi / 2, -math.pi / 2 + 2 * math.pi * secs / 300); c.stroke()
    text(c, f"{secs // 60}:{secs % 60:02d}", cx, cy + 10, 28, WHITE, 1, "bold")


def street(c, t):
    k = t - FLASH
    g = cairo.LinearGradient(0, 200, 0, 1200); g.add_color_stop_rgb(0, 0.07, 0.07, 0.18); g.add_color_stop_rgb(0.6, 0.35, 0.2, 0.35); g.add_color_stop_rgb(1, 0.95, 0.55, 0.35)
    c.set_source(g); c.paint()
    for i in range(18):   # skyline drifts left
        bx = (i * 97 - k * 30) % 1300 - 110; bw = 70 + (i * 37) % 60; bh = 200 + (i * 131) % 320
        c.set_source_rgb(0.08, 0.07, 0.14); c.rectangle(bx, 1150 - bh, bw, bh + 10); c.fill()
        for j in range(5):
            if (i * 7 + j * 3) % 4 == 0:
                c.set_source_rgba(1, 0.85, 0.5, 0.6); c.rectangle(bx + 10 + (j % 2) * 30, 1150 - bh + 30 + j * 40, 8, 10); c.fill()
    c.set_source_rgb(0.2, 0.15, 0.22); c.rectangle(0, 1150, 1080, 40); c.fill()
    c.set_source_rgb(0.12, 0.11, 0.15); c.rectangle(0, 1190, 1080, 730); c.fill()
    c.set_source_rgba(0.6, 0.5, 0.6, 0.4); c.set_line_width(3)
    for i in range(12):
        px = (i * 110 - k * 120) % 1320 - 120
        c.move_to(px, 1150); c.line_to(px, 1110); c.stroke()
    c.move_to(0, 1110); c.line_to(1080, 1110); c.stroke()
    for i in range(3):   # street lamps pass by
        lx = (i * 500 - k * 120) % 1500 - 200
        c.set_source_rgb(0.15, 0.14, 0.18); c.rectangle(lx, 760, 8, 430); c.fill()
        glow(c, lx + 4, 760, 120, (1, 0.85, 0.6), 0.35)
    fl = 1300; s = 1.5
    P = stand(640, fl, s, 1, 0.8, t * 6.5)
    J = draw_pose(c, P, s, WHITE)
    hx, hy = J["hands"][1]
    c.set_source_rgb(0.45, 0.3, 0.18); A.rr(c, hx - 24, hy, 48, 34, 5); c.fill()
    P2 = stand(330, fl, s * 0.95, 1, 0.55, t * 5.0 + 1, lean=24)
    J2 = draw_pose(c, P2, s * 0.95, GCOL)
    hx, hy = J2["hands"][1]
    c.set_source_rgb(0.92, 0.9, 0.86); c.move_to(hx - 12, hy - 30); c.line_to(hx + 12, hy - 30); c.line_to(hx + 9, hy + 4); c.line_to(hx - 9, hy + 4); c.close_path(); c.fill()
    c.set_source_rgb(0.5, 0.32, 0.2); c.rectangle(hx - 13, hy - 36, 26, 7); c.fill()
    hd = J2["head"]
    for i in range(2):
        c.set_source_rgba(0.55, 0.7, 0.4, 0.7); c.set_line_width(3); bx = hd[0] - 44 - i * 16; by = hd[1] + 10
        c.move_to(bx, by)
        for j in range(6): c.line_to(bx + math.sin(t * 9 + j + i) * 6, by - j * 9)
        c.stroke()
    # words
    a1 = ease(seg(t, FLASH + 0.4, FLASH + 0.8)); a2 = ease(seg(t, FLASH + 1.0, FLASH + 1.4))
    text(c, "SAME 5 MINUTES.", 540, 330, 82, WHITE, a1, "anton")
    yr = ease(seg(t, 11.08, 11.35))
    text(c, "DIFFERENT DAY.", 540, 430, 82, WHITE, a2 * (1 - seg(t, 10.9, 11.05)), "anton")
    if 10.6 < t < 11.1:
        w = 460 * ease(seg(t, 10.6, 10.85)); c.set_source_rgba(*RED, 1 - seg(t, 10.95, 11.1)); c.set_line_width(10)
        c.move_to(540 - 230, 404); c.line_to(540 - 230 + w, 404); c.stroke()
    text(c, "DIFFERENT YEAR.", 540, 430, 82, GOLD, yr, "anton")
    # one year count over each figure
    ck = ease(seg(t, 11.3, 12.8)); ca = ease(seg(t, 11.2, 11.5))
    saved = int(round(1825 * ck)); spent = int(round(7300 * ck))
    hdw = J["head"]
    for (x, y, top, val, col) in ((min(820, hdw[0] + 40), hdw[1] - 150, "SAVED IN 1 YEAR", f"+${saved:,}", GOLD),
                                  (max(250, hd[0] - 30), hd[1] - 290, "SPENT IN 1 YEAR", f"-${spent:,}", RED)):
        A.font(c, 58, "anton"); wv = max(c.text_extents("-$7,300")[4], 250) + 40
        A.rr(c, x - wv / 2, y - 62, wv, 116, 16); c.set_source_rgba(0.03, 0.03, 0.06, 0.8 * ca); c.fill()
        text(c, top, x, y - 26, 22, (0.85, 0.85, 0.9), ca, "bold")
        text(c, val, x, y + 34, 58, col, ca, "anton")
    if k < 0.45:
        c.set_source_rgba(1, 1, 1, 1 - k / 0.45); c.paint()


def draw(c, t):
    if t < FLASH:
        rooms(c, t)
        if t > FLASH - 0.2:
            c.set_source_rgba(1, 1, 1, seg(t, FLASH - 0.2, FLASH)); c.paint()
    else:
        street(c, t)


EP = {"seconds": T, "draw": draw, "music": "m02_lofi_focus.mp3", "music_vol": 0.45, "mark": "",
      "sfx": [(0.2, "coin", 0.12), (1.8, "stomp", 0.08), (2.1, "stomp", 0.08), (3.5, "coin", 0.3), (4.25, "whoosh", 0.18),
              (6.6, "register", 0.25), (7.4, "register", 0.15), (FLASH - 0.1, "whoosh", 0.3), (10.6, "crack", 0.15), (11.3, "coins_pour", 0.2)]}

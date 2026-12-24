"""Remake of @valueanimate (repost lifeinmotion866 DQbwDPCj-wY, 7 s loop, 353K shares, 1.75M likes, 34.2M views)
DON'T CHASE, ATTRACT.
Original beats (frame sheet studied 25 Dec): black stage, two stacked lanes on thin white floor lines, small white
labels on top of each lane. Top DON'T CHASE: a grey stick figure, crouched mid run, swings a butterfly net forward at a
small cloud of yellow butterflies that flutter just ahead of the net the whole time (never caught). Bottom ATTRACT: a
grey figure stands still; at about 1 s a little yellow flower appears in his raised hand; from 2 s butterflies drift
in from both sides one by one and circle him; by the end 6 or 7 butterflies flutter around him. Loops.
Our version (small changes only): the butterflies are little gold coins with wings (money), labels CHASE MONEY and
BUILD VALUE, the flower is a small glowing coin sprout, and a tiny counter under each lane: CAUGHT 0 vs CAUGHT 12.
10 s so it loops."""
import math
import numpy as np
from ms import stick, person, glow, seg, ease, eout, eob, clamp, lerp, GOLD, WHITE, GREY, text, coin

T = 10.0
FIG = (0.78, 0.8, 0.84)
FLOOR1, FLOOR2 = 745.0, 1310.0
SC = 1.25
GREEN = (0.45, 0.95, 0.55)


def floor(c, y):
    c.set_source_rgba(0.85, 0.86, 0.9, 0.85); c.set_line_width(3)
    c.move_to(0, y); c.line_to(1080, y); c.stroke()
    g_ = 0.18
    c.set_source_rgba(0.85, 0.86, 0.9, g_); c.set_line_width(14); c.move_to(0, y); c.line_to(1080, y); c.stroke()


def wcoin(c, x, y, t, ph, s=1.0, a=1.0):
    """a gold coin with two flapping wings"""
    f = math.sin(t * 22 + ph)
    for side in (-1, 1):
        c.save(); c.translate(x + side * 6 * s, y - 2 * s); c.scale(side, 1); c.rotate(-0.5 - 0.55 * f)
        c.scale(1, 0.45 + 0.25 * abs(f))
        c.arc(14 * s, 0, 14 * s, 0, 2 * math.pi); c.set_source_rgba(1.0, 0.92, 0.55, 0.85 * a); c.fill()
        c.restore()
    glow(c, x, y, 34 * s, GOLD, 0.30 * a)
    coin(c, x, y, 13 * s, a, 0.3 * math.sin(t * 3 + ph))


# ---------------------------------------------------------------- top lane: the chase
RX = 300.0
FLOCK = [(-10, -30, 0.0), (40, 10, 1.3), (90, -55, 2.1), (60, -95, 3.3), (130, -15, 4.0), (10, -110, 5.2), (120, -80, 0.7)]
SWIPES = [1.0, 2.9, 4.8, 6.6, 8.5]


def swipe(t):
    """0 = net back, 1 = net fully forward; a fast swipe every ~1.9 s"""
    v = 0.15 + 0.1 * math.sin(t * 9)
    for s0 in SWIPES:
        k = seg(t, s0 - 0.35, s0)          # wind up
        f = seg(t, s0, s0 + 0.22)          # strike
        r = seg(t, s0 + 0.22, s0 + 0.75)   # recover
        if s0 - 0.35 <= t < s0:
            v = lerp(0.15, -0.25, ease(k))
        elif s0 <= t < s0 + 0.22:
            v = lerp(-0.25, 1.0, eout(f))
        elif s0 + 0.22 <= t < s0 + 0.75:
            v = lerp(1.0, 0.15, ease(r))
    return v


def dodge(t):
    """the flock jinks away (up and forward) just as the net arrives"""
    d = 0.0
    for s0 in SWIPES:
        d += math.sin(math.pi * seg(t, s0 - 0.1, s0 + 0.7)) * (1 if seg(t, s0 - 0.1, s0 + 0.7) < 1 else 0)
    return d


def runner(c, t):
    ph = t * 9.0
    bob = abs(math.sin(ph)) * 10
    hip = (RX, FLOOR1 - 74 + bob * 0.6)
    lean = 0.38
    sh = (hip[0] + math.sin(lean) * 62, hip[1] - math.cos(lean) * 62)
    fl = (hip[0] + 55 * math.sin(ph), FLOOR1 - 4 - max(0, -math.cos(ph)) * 26)
    fr = (hip[0] + 55 * math.sin(ph + math.pi), FLOOR1 - 4 - max(0, -math.cos(ph + math.pi)) * 26)
    sw = swipe(t)
    # front hand holds the pole and swings it forward on each swipe
    ang = lerp(0.12, 1.3, sw)               # pole angle from straight up (positive = forward)
    hand = (sh[0] + 34 + 20 * sw, sh[1] + 6 - 10 * sw)
    back = (sh[0] - 30 - 10 * math.sin(ph), sh[1] + 42)
    J = stick(c, hip, sh, [back, hand], [fl, fr], 1.0, FIG, abend=(-1, -1), lbend=(1, 1))
    # the net: pole + hoop + mesh
    L = 130
    tip = (hand[0] + math.sin(ang) * L, hand[1] - math.cos(ang) * L)
    c.set_source_rgba(*FIG, 1); c.set_line_width(5); c.move_to(hand[0] - math.sin(ang) * 22, hand[1] + math.cos(ang) * 22); c.line_to(*tip); c.stroke()
    c.save(); c.translate(tip[0] + math.sin(ang) * 30, tip[1] - math.cos(ang) * 30); c.rotate(ang)
    c.scale(0.62, 1.0); c.set_line_width(5); c.arc(0, 0, 32, 0, 2 * math.pi); c.stroke()
    c.restore()
    cx, cy = tip[0] + math.sin(ang) * 30, tip[1] - math.cos(ang) * 30
    c.set_source_rgba(*FIG, 0.35); c.set_line_width(2)
    bag = (cx - math.cos(ang) * 0 - math.sin(ang) * 10 - 34 * (1 - sw) * 0.4, cy + 46)
    for k in (-1, -0.5, 0, 0.5, 1):
        px = cx + math.cos(ang) * 32 * k * 0.62; py = cy + math.sin(ang) * 32 * k * 0.62
        c.move_to(px, py); c.line_to(*bag); c.stroke()
    return cx, cy


def flock_top(c, t, net):
    d = dodge(t)
    base = (560 + 20 * math.sin(t * 1.3), FLOOR1 - 190)
    for i, (dx, dy, ph) in enumerate(FLOCK):
        x = base[0] + dx + 22 * math.sin(t * 2.1 + ph * 1.7) + d * (40 + 10 * i % 3)
        y = base[1] + dy * 0.7 + 18 * math.cos(t * 2.6 + ph) - d * (22 + 4 * (i % 4))
        # always out of reach: keep each coin at least 110 px from the hoop
        vx, vy = x - net[0], y - net[1]; r = math.hypot(vx, vy) or 1
        if r < 110:
            x, y = net[0] + vx / r * 110, net[1] + vy / r * 110
        wcoin(c, x, y, t, ph, 0.9)


def ground_ticks(c, t, y):
    """small marks on the floor slide left so you feel he is running (and getting nowhere)"""
    off = (t * 420) % 120
    c.set_source_rgba(0.85, 0.86, 0.9, 0.22); c.set_line_width(3)
    for i in range(11):
        x = i * 120 - off
        c.move_to(x, y + 14); c.line_to(x + 30, y + 14); c.stroke()


# ---------------------------------------------------------------- bottom lane: build value
BX = 540.0
ARRIVE = [2.0, 2.6, 3.1, 3.6, 4.1, 4.6, 5.1, 5.6, 6.1, 6.6, 7.1, 7.6]
ORB = [(150, 70, 0.0), (190, 95, 2.1), (120, 150, 4.0), (210, 60, 1.0), (160, 120, 3.0), (230, 110, 5.2),
       (140, 40, 0.5), (200, 150, 2.6), (175, 30, 4.5), (245, 80, 3.6), (110, 105, 1.6), (220, 140, 5.8)]
START = [(-60, 980), (1140, 1000), (-60, 1180), (1140, 1010), (-60, 1000), (1140, 1150),
         (-60, 1060), (1140, 1240), (-60, 1020), (1140, 1020), (-60, 1110), (1140, 1080)]


def grower(c, t):
    gp = (BX + 46, FLOOR2 - 150)        # hand with the sprout
    k = eout(seg(t, 0.7, 1.4))
    sway = 0.06 * math.sin(t * 2.2)
    top = (gp[0] + math.sin(sway) * 60 * k, gp[1] - 60 * k)
    if k > 0:
        c.set_source_rgba(*GREEN, 1); c.set_line_width(5); c.move_to(*gp)
        c.curve_to(gp[0] - 8, gp[1] - 25 * k, top[0] + 8, top[1] + 20 * k, *top); c.stroke()
        for side in (-1, 1):
            lk = eob(seg(t, 1.0, 1.4))
            if lk > 0:
                c.save(); c.translate(gp[0] + side * 2, gp[1] - 30 * k); c.rotate(side * 0.9 + sway); c.scale(lk, lk)
                c.scale(1, 0.45); c.arc(side * 14, 0, 14, 0, 2 * math.pi); c.set_source_rgba(*GREEN, 1); c.fill(); c.restore()
        bk = eob(seg(t, 1.2, 1.6))
        if bk > 0:
            pulse = 1 + 0.08 * math.sin(t * 5)
            glow(c, top[0], top[1], 90 * bk * pulse, GOLD, 0.45)
            coin(c, top[0], top[1], 17 * bk, 1.0, 0.25 * math.sin(t * 2))
    return top


def stander(c, t, n):
    # mostly still; he looks at the sprout, then gently follows the coins with his head
    look = 0.25 * math.sin(t * 1.4) * seg(t, 2.0, 3.0)
    breathe = 2 * math.sin(t * 2.0)
    P = {"lean": 0.0, "head": -0.15 + look, "legL": (0.08, 0.0), "legR": (-0.08, 0.0),
         "armL": (-0.18, 0.2), "armR": (lerp(0.25, 1.0, ease(seg(t, 0.4, 0.9))), lerp(0.3, 1.25, ease(seg(t, 0.4, 0.9))))}
    person(c, BX, FLOOR2 - 84 + breathe * 0.3, 1.0, P, FIG)


def flock_bottom(c, t, top):
    n = 0
    for i, ta in enumerate(ARRIVE):
        if t < ta - 1.6:
            continue
        rx, ry, ph = ORB[i]
        w = 1.3 + 0.12 * (i % 3)
        ang = t * w + ph
        cx, cy = BX + 10, FLOOR2 - 190
        ox, oy = cx + math.cos(ang) * rx * 0.85, cy + math.sin(ang) * ry * 0.6 - 20 * math.sin(ang * 0.5 + i)
        k = ease(seg(t, ta - 1.6, ta))
        sx, sy = START[i]
        mx, my = lerp(sx, (sx + ox) / 2, 1) , min(sy, oy) - 120
        # quadratic path in from the side to the orbit
        x = (1 - k) ** 2 * sx + 2 * (1 - k) * k * mx + k * k * ox
        y = (1 - k) ** 2 * sy + 2 * (1 - k) * k * my + k * k * oy
        x = clamp(x, -60, 1140)
        wcoin(c, x, y, t, ph + i, 0.85)
        if t >= ta:
            n += 1
    return n


def counter(c, s, n, y, col, pop):
    sc = 1 + 0.25 * (1 - eout(pop)) if pop < 1 else 1
    c.save(); c.translate(540, y); c.scale(sc, sc)
    text(c, s, -8, 0, 30, (0.62, 0.64, 0.68), 1, "bold", "r")
    text(c, str(n), 12, 0, 36, col, 1, "bold", "l")
    c.restore()


def draw(c, t):
    # lane labels
    text(c, "CHASE MONEY", 540, 290, 44, WHITE, 1, "bold")
    text(c, "BUILD VALUE", 540, 895, 44, WHITE, 1, "bold")
    # top lane
    ground_ticks(c, t, FLOOR1)
    floor(c, FLOOR1)
    c.save(); c.translate(540, FLOOR1); c.scale(SC, SC); c.translate(-540, -FLOOR1)
    net = runner(c, t)
    flock_top(c, t, net)
    c.restore()
    counter(c, "CAUGHT", 0, FLOOR1 + 62, (1.0, 0.4, 0.4), 1)
    # bottom lane
    floor(c, FLOOR2)
    c.save(); c.translate(540, FLOOR2); c.scale(SC, SC); c.translate(-540, -FLOOR2)
    stander(c, t, 0)
    top = grower(c, t)
    n = flock_bottom(c, t, top)
    c.restore()
    last = max([a for a in ARRIVE if a <= t], default=-9)
    counter(c, "CAUGHT", n, FLOOR2 + 62, GOLD, seg(t, last, last + 0.3))


EP = {"seconds": T, "draw": draw, "music": "m05_ambient_piano.mp3", "music_vol": 0.5, "mark": "",
      "sfx": [(s0, "whoosh", 0.10) for s0 in SWIPES] + [(a, "coin", 0.07) for a in ARRIVE]}

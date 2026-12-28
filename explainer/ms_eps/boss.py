"""Remake of @thesticksaga DV3cp-Rk6cz (6 s neon loop, 125,593 shares / 462K likes, 55M views) BOSS VS LEADER.
Original beats (frame sheet studied 29 Dec): black stage, two stacked neon lanes with labels BOSS (top) and LEADER
(bottom), both rows pull to the LEFT. BOSS: a red figure sits on an office chair ON TOP of a tracked cart labelled
MISSION and keeps cracking a whip (red sparks land on the workers); 3 blue workers in front drag the cart on one rope,
they start upright and end folded over, heads down, barely stepping. LEADER: the SAME red figure walks in front with
the rope over his shoulder, waving the team on; 5 blue workers pull behind him and the MISSION cart rolls forward.
Our version (small changes only): the cart carries a coin pile labelled PROFIT; under BOSS coins bounce off the back
with every crack and the pile shrinks while a DISTANCE counter crawls; under LEADER coins land on the pile and the
distance counter runs ahead. Wordless, 9 s."""
import math
import numpy as np
from ms import stick, glow, seg, ease, eout, eob, clamp, lerp, GOLD, WHITE, text, coin, rr

T = 9.0
RED = (1.0, 0.27, 0.25)
BLUE = (0.36, 0.58, 1.0)
F1, F2 = 790.0, 1300.0


def neon_floor(c, y, col):
    c.set_source_rgba(*col, 0.16); c.set_line_width(16); c.move_to(40, y); c.line_to(1040, y); c.stroke()
    c.set_source_rgba(*col, 0.9); c.set_line_width(3); c.move_to(40, y); c.line_to(1040, y); c.stroke()


def ticks(c, y, off, col):
    c.set_source_rgba(*col, 0.25); c.set_line_width(3)
    o = off % 120
    for i in range(-1, 11):
        x = i * 120 + o
        if 40 < x < 1010:
            c.move_to(x, y + 16); c.line_to(x + 28, y + 16); c.stroke()


def worker(c, x, fy, s, th, ph, rope_y, col, haul):
    """faces LEFT. th = torso lean toward the left (forward); haul 0..1 = rope over the shoulder instead of in front"""
    bob = abs(math.sin(ph)) * 5 * s
    hip = (x, fy - 80 * s + bob + 10 * s * max(0, th - 0.5))
    sh = (hip[0] - math.sin(th) * 64 * s, hip[1] - math.cos(th) * 64 * s)
    h_front = [(x - 62 * s, rope_y), (x - 36 * s, rope_y + 2)]
    h_shoul = [(sh[0] - 18 * s, sh[1] + 14 * s), (sh[0] - 4 * s, sh[1] + 26 * s)]
    hands = [(lerp(a[0], b[0], haul), lerp(a[1], b[1], haul)) for a, b in zip(h_front, h_shoul)]
    st = 26 * s
    back = 14 * s * max(0, -th) * 3      # leaning back plants the feet further forward
    fL = (x - back - st * math.sin(ph), fy - 12 * s * max(0, math.cos(ph)))
    fR = (x - back - st * math.sin(ph + math.pi), fy - 12 * s * max(0, math.cos(ph + math.pi)))
    glow(c, hip[0], hip[1] - 40 * s, 95 * s, col, 0.12)
    J = stick(c, hip, sh, hands, [fL, fR], s, col, abend=(-1, -1), lbend=(-1, -1))
    return J["hands"]


def cart(c, x0, x1, fy, s, roll, label):
    top = fy - 92 * s
    # treads
    c.set_line_width(3); c.set_source_rgba(*BLUE, 0.9)
    rr(c, x0 + 6, fy - 34 * s, x1 - x0 - 12, 32 * s, 16 * s); c.stroke()
    n = 5
    for i in range(n):
        wx = lerp(x0 + 26 * s, x1 - 26 * s, i / (n - 1)); wy = fy - 18 * s
        c.arc(wx, wy, 11 * s, 0, 2 * math.pi); c.stroke()
        a = roll + i
        c.move_to(wx, wy); c.line_to(wx + math.cos(a) * 10 * s, wy + math.sin(a) * 10 * s); c.stroke()
    # box
    c.set_source_rgba(0.04, 0.05, 0.12, 1); rr(c, x0, top, x1 - x0, 54 * s, 6); c.fill()
    c.set_source_rgba(*BLUE, 0.18); c.set_line_width(12); rr(c, x0, top, x1 - x0, 54 * s, 6); c.stroke()
    c.set_source_rgba(*BLUE, 1); c.set_line_width(3); rr(c, x0, top, x1 - x0, 54 * s, 6); c.stroke()
    text(c, label, (x0 + x1) / 2, top + 37 * s, 27 * s, GOLD, 1, "bold")
    return top


def coin_heap(c, cx, base, w, n, seed, a=1.0):
    """neat pyramid of n coins, base row fits inside w"""
    rnd = np.random.RandomState(seed)
    b = 1
    while b * (b + 1) // 2 < n:
        b += 1
    b = min(b, max(1, int(w / 20))); n = min(n, b * (b + 1) // 2)
    pts = []; k = 0; row = 0
    while k < n:
        per = max(1, b - row)
        for j in range(per):
            if k >= n: break
            px = cx - (per - 1) * 10 + j * 20 + rnd.uniform(-2, 2)
            pts.append((px, base - 10 - row * 12, rnd.uniform(-0.5, 0.5))); k += 1
        row += 1
    if n:
        glow(c, cx, base - row * 6, w * 0.8 + row * 6, GOLD, 0.22 * a)
    for px, py, sp in pts:
        coin(c, px, py, 10, a, sp)
    return base - row * 12


# ------------------------------------------------------------------ BOSS lane
CRACKS = [1.0, 2.6, 4.1, 5.5, 6.9, 8.2]
S1 = 1.1


def tired(t):
    return ease(seg(t, 0.3, 6.5))


def v1(t):
    return lerp(150, 35, tired(t))


def dist1(t):
    # integral of v1, numerically (cheap: 60 steps)
    n = 60; dt = t / n
    return sum(v1((i + 0.5) * dt) for i in range(n)) * dt


def whip_hand(t, sh):
    """returns hand point and whip tip"""
    k_up, k_dn = 0.0, 0.0
    hand = (sh[0] + 30, sh[1] + 30)
    tip = (sh[0] + 120, sh[1] + 120)
    best = None
    for c0 in CRACKS:
        if c0 - 0.55 <= t < c0 + 0.6:
            best = c0
    idle = (sh[0] + 34 + 6 * math.sin(t * 3), sh[1] - 30)
    idle_tip = (sh[0] + 150 + 20 * math.sin(t * 2.3), sh[1] - 170 + 15 * math.cos(t * 2.7))
    if best is None:
        return idle, idle_tip, 0
    u = t - best
    if u < 0:   # wind up: hand rises high and back
        k = ease(seg(u, -0.55, 0))
        hand = (lerp(idle[0], sh[0] + 30, k), lerp(idle[1], sh[1] - 78, k))
        tip = (lerp(idle_tip[0], sh[0] + 230, k), lerp(idle_tip[1], sh[1] - 120, k))
        return hand, tip, 0
    k = eout(seg(u, 0, 0.14))
    hand = (lerp(sh[0] + 30, sh[0] - 50, k), lerp(sh[1] - 78, sh[1] + 5, k))
    tip = (lerp(sh[0] + 230, 330, k), lerp(sh[1] - 120, F1 - 135, k))
    r = ease(seg(u, 0.25, 0.6))
    hand = (lerp(hand[0], idle[0], r), lerp(hand[1], idle[1], r))
    tip = (lerp(tip[0], idle_tip[0], r), lerp(tip[1], idle_tip[1], r))
    return hand, tip, seg(u, 0, 0.45)


def sparks(c, x, y, u, seed):
    if u <= 0 or u >= 1:
        return
    rnd = np.random.RandomState(seed)
    for i in range(16):
        a = rnd.uniform(0, 2 * math.pi); sp = rnd.uniform(40, 120)
        px, py = x + math.cos(a) * sp * u, y + math.sin(a) * sp * u + 60 * u * u
        c.arc(px, py, 3.2 * (1 - u) + 0.8, 0, 2 * math.pi); c.set_source_rgba(1.0, 0.55, 0.3, 1 - u); c.fill()
    glow(c, x, y, 90 * (1 - u), (1.0, 0.4, 0.25), 0.5 * (1 - u))


def boss_lane(c, t):
    s = S1
    off = dist1(t)
    ticks(c, F1, off, BLUE)
    neon_floor(c, F1, BLUE)
    td = tired(t)
    # flinch right after each crack
    fl = sum(math.sin(math.pi * seg(t, c0 + 0.12, c0 + 0.5)) for c0 in CRACKS)
    xs = [170, 305, 440]
    ph = off / 26.0
    rope_y = F1 - lerp(118, 84, td) * s
    hands = []
    for i, x in enumerate(xs):
        th = lerp(0.18, 1.05, clamp(td + 0.05 * i)) + 0.12 * fl
        hands.append(worker(c, x - 6 * fl, F1, s, th, ph + i * 1.9, rope_y, BLUE, ease(seg(td, 0.35, 0.8))))
    # cart
    x0, x1 = 530, 880
    roll = off / 11.0
    jolt = 4 * math.sin(math.pi * clamp((t % 0.9) / 0.9)) * (1 - td * 0.5)
    top = cart(c, x0, x1, F1, s, roll, "PROFIT")
    # rope from the last hands to the cart hook
    hook = (x0, top + 30)
    c.set_source_rgba(0.85, 0.86, 0.92, 0.9); c.set_line_width(4)
    c.move_to(hands[0][0][0] - 20, hands[0][0][1] + 6)
    for h in hands:
        c.line_to(*h[0]); c.line_to(*h[1])
    c.curve_to(hands[-1][1][0] + 30, hands[-1][1][1] + 18, hook[0] - 40, hook[1] + 10, *hook); c.stroke()
    # coin pile shrinks as coins fall off
    lost = sum(1 for c0 in CRACKS if t >= c0 + 0.15) * 2
    coin_heap(c, 610, top, 120, max(3, 18 - lost), 3)
    for j, c0 in enumerate(CRACKS):
        for q in range(2):
            u = t - (c0 + 0.15 + q * 0.12)
            if 0 <= u < 1.4:
                px = 650 + 30 * q + 0 * u
                py = top - 20
                bx = px - 50 - 140 * u
                by = py - 90 * u + 380 * u * u
                if by < F1 - 10:
                    coin(c, bx, by, 10, 1.0, u * 9)
                else:
                    coin(c, bx - 40 * (u - 0.6), F1 - 10, 10, clamp(1.4 - u), u * 9)
    # chair + boss
    bx, seat = 785, top - 6
    c.set_line_cap(1)
    c.set_source_rgba(*RED, 0.25); c.set_line_width(14)
    c.move_to(bx - 40, seat); c.line_to(bx + 30, seat); c.line_to(bx + 44, seat - 95); c.stroke()
    c.set_source_rgba(*RED, 1); c.set_line_width(5)
    c.move_to(bx - 40, seat); c.line_to(bx + 30, seat); c.move_to(bx + 26, seat); c.line_to(bx + 44, seat - 95)
    c.move_to(bx - 5, seat); c.line_to(bx - 5, seat + 4); c.stroke()
    hip = (bx, seat - 12)
    sh = (bx + 10, hip[1] - 66 * s)
    hand, tip, u = whip_hand(t, sh)
    glow(c, bx, seat - 70, 140, RED, 0.18)
    stick(c, hip, sh, [(bx - 8, hip[1] - 6), hand], [(bx - 62, seat + 6), (bx - 54, seat + 8)], s, RED,
          abend=(1, 1), lbend=(1, 1))
    # whip: lags behind the hand (overlap)
    mid = ((hand[0] + tip[0]) / 2 + 40, min(hand[1], tip[1]) - 60)
    c.set_source_rgba(*RED, 0.3); c.set_line_width(9)
    c.move_to(*hand); c.curve_to(mid[0], mid[1], mid[0], mid[1], *tip); c.stroke()
    c.set_source_rgba(1.0, 0.45, 0.4, 1); c.set_line_width(3)
    c.move_to(*hand); c.curve_to(mid[0], mid[1], mid[0], mid[1], *tip); c.stroke()
    for j, c0 in enumerate(CRACKS):
        sparks(c, 330, F1 - 135, (t - c0) / 0.6, j + 7)
    return off


# ------------------------------------------------------------------ LEADER lane
S2 = 0.92
V2 = 175.0
LAND = [0.6 + 0.62 * i for i in range(14)]


def leader_lane(c, t):
    s = S2
    off = V2 * t
    ticks(c, F2, off, BLUE)
    neon_floor(c, F2, BLUE)
    ph = off / 24.0
    rope_y = F2 - 108 * s
    xs = [300, 405, 510, 615, 720]
    hands = []
    for i, x in enumerate(xs):
        th = -0.12 + 0.05 * math.sin(ph + i)
        hands.append(worker(c, x, F2, s, th, ph + i * 1.3, rope_y + 3 * math.sin(ph + i), BLUE, 0.0))
    # leader in front: rope over the shoulder, free arm waves the team on
    lx = 150
    th = 0.42
    bob = abs(math.sin(ph)) * 6 * s
    hip = (lx, F2 - 80 * s + bob)
    sh = (hip[0] - math.sin(th) * 64 * s, hip[1] - math.cos(th) * 64 * s)
    wave = max(0, math.sin(t * 2.4 - 0.6)) ** 2
    free = (lerp(sh[0] - 40, sh[0] - 10, wave), lerp(sh[1] + 40, sh[1] - 70, wave))
    if wave < 0.2:
        free = (sh[0] - 18 * s, sh[1] + 16 * s)
    hold = (sh[0] + 6 * s, sh[1] + 22 * s)
    st = 32 * s
    fL = (lx - st * math.sin(ph), F2 - 14 * s * max(0, math.cos(ph)))
    fR = (lx - st * math.sin(ph + math.pi), F2 - 14 * s * max(0, math.cos(ph + math.pi)))
    glow(c, hip[0], hip[1] - 40, 130, RED, 0.2)
    stick(c, hip, sh, [free, hold], [fL, fR], s, RED, abend=(-1, -1), lbend=(-1, -1))
    # cart
    x0, x1 = 770, 980
    top = cart(c, x0, x1, F2, s, off / 10.0, "PROFIT")
    landed = sum(1 for a in LAND if t >= a)
    coin_heap(c, 875, top, 190, 4 + landed * 2, 5)
    for a in LAND:
        u = (t - (a - 0.45)) / 0.45
        if 0 <= u < 1:
            coin(c, lerp(820, 850, u) + 20 * math.sin(a * 5), lerp(top - 260, top - 30, u * u), 11, 1.0, u * 8)
    # rope: over the leader's shoulder, through every pair of hands, to the cart
    c.set_source_rgba(0.85, 0.86, 0.92, 0.9); c.set_line_width(4)
    c.move_to(sh[0] - 22, sh[1] - 4); c.line_to(*hold)
    for h in hands:
        c.line_to(*h[0]); c.line_to(*h[1])
    c.line_to(x0, top + 28); c.stroke()
    return off


def counter(c, label, val, y, col, a=1.0):
    text(c, label, 530, y, 30, (0.62, 0.64, 0.7), a, "bold", "r")
    text(c, val, 550, y, 38, col, a, "bold", "l")


def header(c, s, y, col):
    c.set_source_rgba(*col, 0.25); c.set_line_width(2)
    c.move_to(200, y - 15); c.line_to(370, y - 15); c.move_to(710, y - 15); c.line_to(880, y - 15); c.stroke()
    text(c, s, 540, y, 64, (1.0, 0.55, 0.5), 1, "bold")


def draw(c, t):
    # slow camera drift so nothing is ever still
    c.save()
    z = 1.0 + 0.015 * math.sin(t * 0.7)
    c.translate(540, 960); c.scale(z, z); c.translate(-540, -960)
    header(c, "BOSS", 330, RED)
    d1 = boss_lane(c, t)
    header(c, "LEADER", 985, RED)
    d2 = leader_lane(c, t)
    # divider
    c.set_source_rgba(*RED, 0.18); c.set_line_width(10); c.move_to(160, 905); c.line_to(920, 905); c.stroke()
    c.restore()
    counter(c, "DISTANCE", f"{d1 / 10:.0f} m", F1 + 66, (1.0, 0.5, 0.45))
    counter(c, "DISTANCE", f"{d2 / 10:.0f} m", F2 + 66, GOLD)


EP = {"seconds": T, "draw": draw, "music": "m08_deep_house_min.mp3", "music_vol": 0.5, "mark": "",
      "sfx": [(c0 + 0.12, "crack", 0.10) for c0 in CRACKS] + [(c0 + 0.3, "coin", 0.05) for c0 in CRACKS]
             + [(a, "coin", 0.05) for a in LAND[::2]]}

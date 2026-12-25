"""Remake of @rasel_vai36 Dfbw_1bz47M (17.5 s, 153K shares, 1.37M likes, 70.7M views) THE LOCKED DOOR AT THE TOP.
Original beats (frame sheet 26 Dec): a golden arch JOB, an endless crowd of white figures with briefcases walks through
it on a smooth road; one red figure in the crowd stops, turns away and climbs rough steps cut into the cliff beside the
road; at the top a wooden door BUSINESS, chained with a padlock; he pulls the lock, fails, holds his head; he picks up a
rock and smashes the lock; the doors open on gold coins and gems with light pouring out; he is suddenly in a suit,
grinning with his fists up.
Our version (small changes only): dusk instead of noon, the steps are labelled SKILL, SAVINGS, FIRST CLIENT and light
up as he passes, a TRIES counter (1, 2, then the rock breaks it on 3), and our own closing line."""
import math
import numpy as np
import cairocffi as cairo
from ms import glow, label, seg, ease, eout, eob, clamp, lerp, GOLD, WHITE, GREY, text, coin
from ms_eps.posekit import P, track, standp, walkp, draw_pose, mix
import arena as A

T = 20.0
RED = (0.96, 0.27, 0.25); STONE = (0.2, 0.2, 0.25); WOOD = (0.45, 0.28, 0.14); GEM = (0.35, 0.85, 1.0)
X0, RUN, RISE, N = 620.0, 90.0, 70.0, 14
TOPY = -N * RISE                       # ledge height (-980)
DX, DW, DH = 2230.0, 220.0, 330.0      # door centre x, width, height
STAND_X = 2110.0
ROCK0 = (2030.0, TOPY - 14)
C0, C1 = 3.3, 9.3                      # climb window
STEPS = {4: "SKILL", 8: "SAVINGS", 12: "FIRST CLIENT"}
TRY = [(10.15, 1), (11.0, 2), (14.0, 3)]
BREAK = 14.0; OPEN0, OPEN1 = 14.5, 15.6; SUIT = 16.0


def climb_p(t):
    return N * ease(seg(t, C0, C1)) if t < C1 else N + 0.0


def footpos(p, o):
    pp = p + o; base = 2 * math.floor(pp / 2); q = pp - base
    if q < 1:
        s = lerp(base, base + 2, ease(q)) - o; lift = math.sin(math.pi * q) * RISE * 1.1
    else:
        s = base + 2 - o; lift = 0.0
    s = clamp(s, 0, N)
    return (X0 - 45 + s * RUN, -s * RISE - lift)


def climbp(t):
    p = climb_p(t)
    a, b = footpos(p, 0), footpos(p, 1)
    mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    hip = (mid[0] - 22, mid[1] - 62)
    lean = 0.32
    sh = (hip[0] + math.sin(lean) * 96, hip[1] - math.cos(lean) * 96)
    sw = math.sin(p * math.pi) * 22
    return P(hip, sh, (sh[0] + 10 - sw, sh[1] + 58), (sh[0] + 10 + sw, sh[1] + 58), a, b)


def hero_pose(t):
    if t < 2.3:      # walking left with the crowd
        x = 900 - 90 * t
        return walkp(x, 0, -1, t * 7.5), -1
    if t < C0:
        x = 900 - 90 * 2.3
        ks = [(2.3, standp(x, 0, -1, 0.04)), (2.7, standp(x, 0, -1, -0.06, hands=((-10, 60), (10, 60)))),
              (2.9, standp(x, 0, 1, -0.12, hands=((-12, 58), (12, 58)))), (3.3, mix(standp(x, 0, 1, 0.2, crouch=10), climbp(C0), 0.5))]
        return track(ks, t), (1 if t > 2.85 else -1)
    if t < C1:
        return climbp(t), 1
    if t < 10.0:     # walk along the ledge to the door
        k = ease(seg(t, C1, 10.0)); x = lerp(X0 - 45 + N * RUN, STAND_X, k)
        if k < 1: return walkp(x, TOPY, 1, t * 8), 1
    sx = STAND_X; fy = TOPY
    lock = (DX - 6, TOPY - 165)
    reach = standp(sx, fy, 1, 0.12, hands=((lock[0] - sx - 22, 74), (lock[0] - sx - 6, 70)))
    reach = {**reach, "hL": (lock[0] - 12, lock[1] + 4), "hR": (lock[0] + 4, lock[1] + 6)}
    yank = standp(sx - 14, fy, 1, -0.28, crouch=10)
    yank = {**yank, "hL": (lock[0] - 16, lock[1] + 10), "hR": (lock[0], lock[1] + 12)}
    head = standp(sx - 20, fy, 1, -0.05, hands=((-30, -30), (26, -32)))
    look = standp(sx - 40, fy, -1, 0.5, crouch=26, hands=((40, 80), (50, 86)))
    lift = standp(sx - 20, fy, 1, -0.22, hands=((-10, -92), (12, -96)))
    smash = standp(sx + 6, fy, 1, 0.3, crouch=8)
    smash = {**smash, "hL": (lock[0] - 14, lock[1] - 6), "hR": (lock[0], lock[1] - 4)}
    awe = standp(sx - 60, fy, 1, -0.08, hands=((14, 50), (24, 52)))
    cheer = standp(sx - 60, fy, 1, 0.0, hands=((-46, -44), (46, -46)))
    pump = lambda tt: standp(sx - 60, fy - 14 * abs(math.sin((tt - 16.6) * 6)), 1, 0.0,
                             hands=((-46, -42 - 10 * math.sin(tt * 12)), (46, -44 + 10 * math.sin(tt * 12))))
    ks = [(10.0, standp(sx, fy, 1, 0.05)), (10.15, reach), (10.4, yank), (10.65, reach), (11.0, yank), (11.25, reach), (11.6, yank),
          (12.0, head), (12.9, head), (13.2, look), (13.45, look), (13.8, lift), (14.0, smash), (14.3, smash),
          (14.9, awe), (16.0, awe), (16.5, cheer), (16.6, pump), (T, pump)]
    face = -1 if 13.1 < t < 13.6 else 1
    return track(ks, t), face


def rock_pos(t, J):
    if t < 13.5: return ROCK0
    if t < 14.35:
        hL, hR = J["hands"]; return ((hL[0] + hR[0]) / 2, (hL[1] + hR[1]) / 2 - 8)
    k = seg(t, 14.35, 14.9)
    return (lerp(DX - 10, DX - 70, k), lerp(TOPY - 170, TOPY - 14, k * k))


def tries(t):
    n = 0
    for at, v in TRY:
        if t >= at: n = v
    return n


# ------------------------------------------------------------------ world
def sky(c, t):
    gr = cairo.LinearGradient(0, 0, 0, 1920)
    gr.add_color_stop_rgb(0, 0.03, 0.04, 0.09); gr.add_color_stop_rgb(0.6, 0.09, 0.08, 0.16); gr.add_color_stop_rgb(1, 0.22, 0.12, 0.12)
    c.set_source(gr); c.paint()
    rnd = np.random.RandomState(5)
    for j in range(50):
        x, y = rnd.uniform(0, 1080), rnd.uniform(150, 1100)
        c.set_source_rgba(1, 1, 1, 0.25 + 0.2 * math.sin(t * 2 + j)); c.arc(x, y, rnd.uniform(1, 2.2), 0, 6.3); c.fill()


def arch(c, t):
    ax, w, h = 230.0, 230.0, 330.0
    glow(c, ax, -h * 0.45, 330, GOLD, 0.35)
    gr = cairo.LinearGradient(0, -h, 0, 0); gr.add_color_stop_rgba(0, 1, 0.95, 0.8, 0.9); gr.add_color_stop_rgba(1, 1, 0.82, 0.45, 0.9)
    c.set_source(gr); c.rectangle(ax - w / 2, -h, w, h); c.fill()
    c.set_source_rgb(0.72, 0.55, 0.2)
    c.rectangle(ax - w / 2 - 56, -h - 20, 56, h + 20); c.fill(); c.rectangle(ax + w / 2, -h - 20, 56, h + 20); c.fill()
    c.rectangle(ax - w / 2 - 80, -h - 110, w + 160, 96); c.fill()
    c.set_source_rgb(0.95, 0.76, 0.3); c.rectangle(ax - w / 2 - 80, -h - 110, w + 160, 12); c.fill()
    text(c, "JOB", ax, -h - 36, 64, (0.25, 0.16, 0.03), 1, "anton")


def cliff(c, t, p):
    c.move_to(X0 - 90, 0)
    for s in range(1, N + 1):
        x = X0 - 90 + s * RUN
        c.line_to(x - RUN, -(s - 1) * RISE); c.line_to(x - RUN, -s * RISE); c.line_to(x, -s * RISE)
    c.line_to(3400, TOPY); c.line_to(3400, 3000); c.line_to(X0 - 90, 3000); c.close_path()
    gr = cairo.LinearGradient(X0, 0, X0 + 900, -900); gr.add_color_stop_rgb(0, 0.16, 0.14, 0.16); gr.add_color_stop_rgb(1, 0.13, 0.12, 0.17)
    c.set_source(gr); c.fill()
    # tread highlights
    for s in range(1, N + 1):
        x = X0 - 90 + s * RUN
        lit = p >= s - 0.3
        c.set_source_rgba(*((0.95, 0.6, 0.35) if lit else (0.36, 0.33, 0.38)), 0.9); c.set_line_width(4)
        c.move_to(x - RUN, -s * RISE); c.line_to(x, -s * RISE); c.stroke()
    rnd = np.random.RandomState(3)
    for j in range(80):
        y = -rnd.uniform(0, -TOPY); x = X0 + (-y) / RISE * RUN + rnd.uniform(20, 900)
        c.set_source_rgba(0, 0, 0, 0.3); c.arc(x, y, rnd.uniform(2, 5), 0, 6.3); c.fill()
    for s, nm in STEPS.items():
        x = X0 - 90 + s * RUN
        lit = p >= s - 0.2
        k = ease(seg(p, s - 0.2, s + 0.6))
        col = tuple(lerp(a, b, k) for a, b in zip((0.4, 0.38, 0.42), GOLD))
        if lit: glow(c, x + 20, -s * RISE + 40, 120, GOLD, 0.25 * k)
        la = 1 - ease(seg(t, 9.6, 10.1)) + ease(seg(t, 17.6, 18.2))
        text(c, nm, x + 18, -s * RISE + 60, 48, col, clamp(la), "bold", "l")


def door(c, t):
    top = TOPY - DH
    # stone wall block around the door
    c.set_source_rgb(*STONE); c.rectangle(DX - 260, TOPY - 520, 1200, 520); c.fill()
    c.set_source_rgba(0, 0, 0, 0.35); c.set_line_width(3)
    for r in range(6):
        y = TOPY - r * 86
        c.move_to(DX - 260, y); c.line_to(DX + 940, y); c.stroke()
        for j in range(8):
            x = DX - 260 + (j + 0.5 * (r % 2)) * 150
            c.move_to(x, y); c.line_to(x, y - 86); c.stroke()
    op = ease(seg(t, OPEN0, OPEN1))
    # inside: treasure and light
    c.set_source_rgb(0.25, 0.17, 0.06); c.rectangle(DX - DW / 2, top, DW, DH); c.fill()
    if op > 0:
        gr = cairo.LinearGradient(0, top, 0, TOPY); gr.add_color_stop_rgba(0, 1, 0.97, 0.8, op); gr.add_color_stop_rgba(1, 1, 0.78, 0.3, op)
        c.set_source(gr); c.rectangle(DX - DW / 2, top, DW, DH); c.fill()
        rnd = np.random.RandomState(8)
        c.save(); c.rectangle(DX - DW / 2, top, DW, DH); c.clip()
        for j in range(40):
            u = rnd.uniform(-1, 1); hh = 90 * (1 - u * u)
            coin(c, DX + u * DW * 0.5, TOPY - 6 - rnd.uniform(0, hh), 13, op, rnd.uniform(0, 3) + t * 2)
        for j in range(5):
            gx, gy = DX + rnd.uniform(-80, 80), TOPY - rnd.uniform(20, 80)
            c.save(); c.translate(gx, gy); c.rotate(0.785)
            c.set_source_rgba(*GEM, op); c.rectangle(-10, -10, 20, 20); c.fill(); c.restore()
        c.restore()
    # two leaves
    for side in (-1, 1):
        hx = DX + side * DW / 2
        w = DW / 2 * (1 - 0.82 * op)
        x0 = hx if side < 0 else hx - w
        c.set_source_rgb(*WOOD); c.rectangle(x0, top, w, DH); c.fill()
        c.set_source_rgba(0, 0, 0, 0.35); c.set_line_width(2)
        for j in range(1, 4):
            xx = x0 + w * j / 4; c.move_to(xx, top); c.line_to(xx, TOPY); c.stroke()
        c.set_source_rgb(0.25, 0.25, 0.28)
        for yy in (top + 50, TOPY - 60): c.rectangle(x0, yy, w, 12); c.fill()
    # frame and lintel
    c.set_source_rgb(0.34, 0.33, 0.38)
    c.rectangle(DX - DW / 2 - 26, top - 26, 26, DH + 26); c.fill(); c.rectangle(DX + DW / 2, top - 26, 26, DH + 26); c.fill()
    c.rectangle(DX - DW / 2 - 50, top - 96, DW + 100, 74); c.fill()
    text(c, "BUSINESS", DX, top - 42, 44, GOLD, 1, "anton")
    if op > 0:
        glow(c, DX, TOPY - DH * 0.5, 420, (1, 0.85, 0.45), 0.55 * op)
        for j in range(9):   # rays
            a0 = -math.pi / 2 + (j - 4) * 0.28 + 0.05 * math.sin(t + j)
            c.move_to(DX, TOPY - DH * 0.45)
            c.line_to(DX + math.cos(a0 - 0.05) * 900, TOPY - DH * 0.45 + math.sin(a0 - 0.05) * 900)
            c.line_to(DX + math.cos(a0 + 0.05) * 900, TOPY - DH * 0.45 + math.sin(a0 + 0.05) * 900); c.close_path()
            c.set_source_rgba(1, 0.9, 0.6, 0.045 * op); c.fill()
    # chain and padlock
    ly = TOPY - 165
    shake = 0.0
    for at in (10.4, 11.0, 11.6):
        shake += 7 * math.sin(math.pi * seg(t, at - 0.15, at + 0.15)) * math.sin(t * 60)
    if t < BREAK:
        c.set_source_rgb(0.62, 0.62, 0.66); c.set_line_width(7)
        for side in (-1, 1):
            for j in range(6):
                k = j / 6
                x = lerp(DX + side * (DW / 2 - 10), DX, k); y = lerp(ly - 70, ly - 10, k) + 18 * math.sin(math.pi * k)
                c.save(); c.translate(x + shake * 0.3, y); c.scale(1.6, 1); c.arc(0, 0, 6, 0, 6.3); c.restore(); c.stroke()
        lx = DX + shake
        crack = t > 13.95
        c.set_source_rgb(0.55, 0.55, 0.6); c.set_line_width(9); c.arc(lx, ly - 14, 20, math.pi, 2 * math.pi); c.stroke()
        A.rr(c, lx - 30, ly - 14, 60, 52, 8); c.set_source_rgb(0.95, 0.75, 0.25); c.fill()
        c.set_source_rgb(0.2, 0.15, 0.05); c.arc(lx, ly + 6, 6, 0, 6.3); c.fill(); c.rectangle(lx - 3, ly + 6, 6, 16); c.fill()
    else:
        k = seg(t, BREAK, BREAK + 0.7)
        for side in (-1, 1):   # lock halves fall
            c.save(); c.translate(DX + side * (14 + 60 * k), ly + 10 + 160 * k * k); c.rotate(side * 2.4 * k)
            c.set_source_rgba(0.95, 0.75, 0.25, 1 - seg(t, BREAK + 0.5, BREAK + 0.9)); c.rectangle(-14 if side > 0 else -16, -24, 30, 50); c.fill()
            c.restore()
        if k < 1:
            c.set_source_rgba(0.62, 0.62, 0.66, 1 - k); c.set_line_width(7)
            for side in (-1, 1):
                c.move_to(DX + side * (DW / 2 - 10), ly - 70); c.line_to(DX + side * 30, ly - 10 + 200 * k * k); c.stroke()


def crowd(c, t, back):
    s = 0.84 if back else 1.0
    col = (0.62, 0.64, 0.7) if back else (0.86, 0.87, 0.9)
    fy = -26 if back else 0
    sp = 78 if back else 90
    for j in range(16):
        span = 1500.0
        x = 1560 - ((t * sp + j * 95 + (40 if back else 0)) % span)
        if x > 1560 or x < 170: continue
        a = clamp((x - 170) / 110) * clamp((1560 - x) / 60)
        if not back and abs(x - (900 - 90 * min(t, 2.3))) < 50 and t < C0: continue
        ph = t * 7.5 + j * 1.3
        J = draw_pose(c, walkp(x, fy, -1, ph, s), -1, s, col, a)
        hx, hy = J["hands"][1]
        c.set_source_rgba(0.42, 0.28, 0.16, a); A.rr(c, hx - 16 * s, hy, 32 * s, 24 * s, 3); c.fill()


def suit(c, J, k):
    sh, hp = J["sh"], J["hip"]
    c.set_source_rgba(0.1, 0.11, 0.16, k)
    c.move_to(sh[0] - 20, sh[1] - 2); c.line_to(sh[0] + 20, sh[1] - 2); c.line_to(hp[0] + 22, hp[1] + 12); c.line_to(hp[0] - 22, hp[1] + 12)
    c.close_path(); c.fill()
    c.set_source_rgba(*GOLD, k); c.move_to(sh[0] - 6, sh[1] + 4); c.line_to(sh[0] + 6, sh[1] + 4); c.line_to(sh[0], sh[1] + 50); c.close_path(); c.fill()


CAM = [(0.0, (860.0, -420.0, 0.62)), (1.6, (820.0, -400.0, 0.66)), (2.6, (780.0, -330.0, 0.82)), (C0 + 0.4, (760.0, -330.0, 0.82)),
       (C1, (1960.0, -1120.0, 0.9)), (10.2, (2160.0, -1140.0, 1.3)), (13.0, (2160.0, -1140.0, 1.36)), (14.3, (2180.0, -1140.0, 1.45)),
       (15.8, (2170.0, -1150.0, 1.25)), (17.2, (2160.0, -1150.0, 1.3)), (18.6, (1390.0, -540.0, 0.4)), (T, (1380.0, -550.0, 0.38))]


def cam(t):
    if C0 + 0.4 < t < C1 - 0.6:
        J, _ = hero_pose(t)
        cx, cy, z = (J["hip"][0] + 120, J["hip"][1] - 150, 0.82)
        k = ease(seg(t, C0 + 0.4, C0 + 1.6))
        a = (760.0, -330.0, 0.82)
        return tuple(lerp(u, v, k) for u, v in zip(a, (cx, cy, z)))
    if C1 - 0.6 <= t < C1:
        J, _ = hero_pose(C1 - 0.6)
        a = (J["hip"][0] + 120, J["hip"][1] - 150, 0.82); b = (1960.0, -1120.0, 0.9)
        k = ease(seg(t, C1 - 0.6, C1)); return tuple(lerp(u, v, k) for u, v in zip(a, b))
    ks = CAM
    for (t0, v0), (t1, v1) in zip(ks, ks[1:]):
        if t0 <= t < t1:
            k = ease(seg(t, t0, t1)); return tuple(lerp(u, v, k) for u, v in zip(v0, v1))
    return ks[-1][1]


def draw(c, t):
    sky(c, t)
    cx, cy, z = cam(t)
    c.save(); c.translate(540, 960); c.scale(z, z); c.translate(-cx, -cy)
    p = climb_p(t) if t >= C0 else 0.0
    # road
    c.set_source_rgb(0.07, 0.07, 0.09); c.rectangle(-2000, 0, 6000, 3000); c.fill()
    c.set_source_rgba(0.5, 0.42, 0.3, 0.6); c.set_line_width(3); c.move_to(-2000, 0); c.line_to(X0, 0); c.stroke()
    arch(c, t)
    crowd(c, t, True)
    cliff(c, t, p)
    door(c, t)
    c.set_source_rgb(0.07, 0.07, 0.09); c.rectangle(-2000, 0, 6000, 3000); c.fill()
    c.set_source_rgba(0.5, 0.42, 0.3, 0.6); c.set_line_width(3); c.move_to(-2000, 0); c.line_to(X0 - 90, 0); c.stroke()
    crowd(c, t, False)
    pose, face = hero_pose(t)
    J = draw_pose(c, pose, face, 1.0, RED)
    if t > SUIT - 0.2:
        k = ease(seg(t, SUIT - 0.2, SUIT + 0.2)); suit(c, J, k)
        fl = math.sin(math.pi * seg(t, SUIT - 0.3, SUIT + 0.4))
        if fl > 0: glow(c, J["sh"][0], J["sh"][1], 200, (1, 1, 0.9), 0.8 * fl)
    # rock
    rp = rock_pos(t, J)
    if t < 15.2:
        c.set_source_rgb(0.5, 0.48, 0.5); c.save(); c.translate(*rp); c.scale(1.3, 1); c.arc(0, 0, 16, 0, 6.3); c.restore(); c.fill()
    # strike sparks
    sk = seg(t, BREAK - 0.02, BREAK + 0.5)
    if 0 < sk < 1:
        for j in range(12):
            an = j / 12 * 6.28; r = 30 + 160 * eout(sk)
            c.set_source_rgba(1, 0.85, 0.4, 1 - sk); c.arc(DX + math.cos(an) * r, TOPY - 165 + math.sin(an) * r, 5, 0, 6.3); c.fill()
    # coins spraying out when open
    if t > OPEN0 + 0.3:
        rnd = np.random.RandomState(11)
        for j in range(18):
            ph = ((t - OPEN0) * 0.7 + j / 18) % 1
            vx = rnd.uniform(-420, 420); vy = rnd.uniform(-620, -380)
            tt = ph * 1.4
            x = DX + vx * tt; y = TOPY - 150 + vy * tt + 900 * tt * tt
            if y < TOPY - 8: coin(c, x, y, 12, 1 - ph * 0.5, t * 5 + j)
    c.restore()

    # dust
    rnd = np.random.RandomState(21)
    for j in range(30):
        x0 = rnd.uniform(40, 1040); y0 = rnd.uniform(200, 1400); sp = rnd.uniform(14, 34); ph0 = rnd.uniform(0, 6.3)
        yy = 200 + (y0 - 200 - sp * t) % 1200; xx = x0 + 16 * math.sin(t * 0.7 + ph0)
        c.set_source_rgba(1, 0.85, 0.6, 0.16 + 0.1 * math.sin(t * 2 + ph0)); c.arc(xx, yy, rnd.uniform(1.5, 3.0), 0, 6.3); c.fill()
    # titles
    ta = 1 - ease(seg(t, 3.4, 3.9))
    if ta > 0:
        text(c, "EVERYONE TOOK THE JOB.", 540, 268, 58, WHITE, ta, "anton")
        text(c, "ONE TOOK THE STAIRS.", 540, 340, 58, RED, clamp(ta * ease(seg(t, 0.5, 1.0)) * 1.0), "anton")
    ca = ease(seg(t, 10.1, 10.4)) * (1 - ease(seg(t, 15.0, 15.4)))
    if ca > 0:
        n = tries(t)
        text(c, "TRIES", 540, 290, 32, GREY, ca, "bold")
        pulse = 0.0
        for at, _ in TRY: pulse += 0.25 * math.sin(math.pi * seg(t, at, at + 0.3))
        c.save(); c.translate(540, 390); c.scale(1 + pulse, 1 + pulse)
        text(c, str(n), 0, 0, 96, GOLD if n == 3 else WHITE, ca, "anton"); c.restore()
    ra = ease(seg(t, 13.3, 13.6)) * (1 - ease(seg(t, 14.6, 14.9)))
    if ra > 0:
        sx = 540 + (ROCK0[0] - 80 - cx) * z; sy = 960 + (ROCK0[1] - 260 - cy) * z
        A.rr(c, sx - 150, sy - 40, 300, 56, 10); c.set_source_rgba(0.05, 0.05, 0.06, 0.9 * ra); c.fill()
        text(c, "ONE MORE TRY", sx, sy, 32, WHITE, ra, "bold")
    ea = ease(seg(t, 17.4, 18.0))
    if ea > 0:
        text(c, "THE DOOR WAS LOCKED.", 540, 268, 60, WHITE, ea, "anton")
        text(c, "NOT CLOSED.", 540, 346, 64, GOLD, ease(seg(t, 17.9, 18.4)), "anton")


EP = {"seconds": T, "draw": draw, "music": "m02_lofi_focus.mp3", "music_vol": 0.55, "mark": "",
      "sfx": [(2.6, "whoosh", 0.06), (C0 + 0.2, "stomp", 0.04), (5.0, "stomp", 0.03), (7.0, "stomp", 0.03), (C1, "stomp", 0.04),
              (10.4, "stomp", 0.07), (11.0, "stomp", 0.07), (11.6, "stomp", 0.08), (12.1, "sigh", 0.08), (13.7, "whoosh", 0.08),
              (14.0, "crack", 0.2), (14.5, "chest", 0.1), (14.9, "coins_pour", 0.1), (16.0, "register", 0.07), (17.4, "whoosh", 0.06)]}

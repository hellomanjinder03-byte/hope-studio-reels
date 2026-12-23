"""Remake of @riseofwithin DgQhb1xoc49 (38 s, 595K shares, 2.21M likes, 60.9M views) LIFE HITS EVERY HOUSE.
Original beats (two stacked panels, same couple, same small house at the foot of a hill, both play at once):
EACH ALONE (red light): a boulder LIFE rolls down the hill. He walks up and pushes it alone ('HELP ME!'), she stays
by the house on her phone. He is pushed back, the boulder rolls over the house and smashes it. She: 'YOU COULDN'T EVEN
HOLD IT.' He: 'YOU WERE ON YOUR PHONE!' She: 'I'M DONE.' and walks away on her phone. He kneels, then takes a
sledgehammer, breaks the boulder into bricks and builds a brick fortress alone. She comes back: 'CAN WE START OVER?'
He: 'NO.' and goes inside. She is left by the ruins.
TOGETHER (warm gold light): the same boulder; both walk up and push it side by side, all the way up the hill (the
camera follows them). She slips, he holds her: 'I GOT YOU.' The boulder wears down as they push; a bigger two storey
house draws itself on the hilltop; the boulder crumbles at the top, the house lights up, they hug, hearts.
Wide shot: the small house at the bottom, the big house at the top.
Our version (small changes only): our own stage and colours, a SAVINGS counter in each panel ($8,000 in both: ALONE
drops to $0 when the house is hit, TOGETHER grows as they push), the end line 'LIFE HITS EVERY HOUSE.' with a tag ask."""
import math
import numpy as np
import cairocffi as cairo
from ms import stick, glow, label, seg, ease, eout, eob, clamp, lerp, GOLD, WHITE, GREY, text, coin
import arena as A

T = 36.0
RED = (0.95, 0.27, 0.33); WARM = (1.0, 0.8, 0.45); DRESS = (0.9, 0.18, 0.26); HAIR = (0.16, 0.14, 0.16)
ROCK_A = (0.72, 0.42, 0.38); ROCK_T = (0.82, 0.68, 0.48)
X0, X1, HH = 600.0, 1600.0, 420.0          # hill: flat to X0, rises HH by X1, plateau after
PANELS = {"A": (0, 205, 1080, 585), "B": (0, 812, 1080, 585)}


def keys(ks, t):
    if t <= ks[0][0]: return ks[0][1]
    for (t0, v0), (t1, v1) in zip(ks, ks[1:]):
        if t0 <= t < t1:
            k = ease(seg(t, t0, t1))
            return tuple(lerp(a, b, k) for a, b in zip(v0, v1)) if isinstance(v0, tuple) else lerp(v0, v1, k)
    return ks[-1][1]


def lin(ks, t):
    if t <= ks[0][0]: return ks[0][1]
    for (t0, v0), (t1, v1) in zip(ks, ks[1:]):
        if t0 <= t < t1: return lerp(v0, v1, seg(t, t0, t1))
    return ks[-1][1]


def g(x):
    u = clamp((x - X0) / (X1 - X0)); return -HH * u * u * (3 - 2 * u)


def gd(x):
    u = clamp((x - X0) / (X1 - X0)); return 0.0 if (x < X0 or x > X1) else -HH * 6 * u * (1 - u) / (X1 - X0)


def frame_at(x):
    d = gd(x); n = math.hypot(1, d)
    return (1 / n, d / n), (d / n, -1 / n)        # tangent (uphill right), normal (up)


def boulder_c(x, R):
    T_, N = frame_at(x); return (x + N[0] * R, g(x) + N[1] * R)


# ------------------------------------------------------------------ figures
def body(c, hip, sh, hands, feet, s, face, girl=False, a=1.0, phone=False):
    lb = (-1, -1) if face > 0 else (1, 1)
    ab = (1, -1) if face > 0 else (-1, 1)
    J = stick(c, hip, sh, hands, feet, s, WHITE, a=a, lbend=lb, abend=ab)
    if girl:
        shp, hp = J["sh"], J["hip"]
        ux, uy = shp[0] - hp[0], shp[1] - hp[1]
        m = (lerp(hp[0], shp[0], 0.62), lerp(hp[1], shp[1], 0.62))
        px, py = -uy, ux; L = math.hypot(px, py) or 1; px, py = px / L, py / L
        c.set_source_rgba(*DRESS, a)
        c.move_to(m[0] + px * 12 * s, m[1] + py * 12 * s); c.line_to(m[0] - px * 12 * s, m[1] - py * 12 * s)
        c.line_to(hp[0] - px * 34 * s - ux * 0.25, hp[1] - py * 34 * s - uy * 0.25)
        c.line_to(hp[0] + px * 34 * s - ux * 0.25, hp[1] + py * 34 * s - uy * 0.25); c.close_path(); c.fill()
        hd = J["head"]
        c.set_source_rgba(*HAIR, a)
        c.arc(hd[0] - face * 4 * s, hd[1] - 6 * s, 18 * s, math.pi * 0.95, math.pi * 2.05); c.fill()
        c.save(); c.translate(hd[0] - face * 20 * s, hd[1] - 4 * s); c.rotate(-face * 0.5)
        c.scale(1, 1.7); c.arc(0, 6 * s, 9 * s, 0, 2 * math.pi); c.restore(); c.fill()
    if phone:
        hx, hy = J["hands"][1]
        glow(c, hx, hy - 4, 40 * s, (0.6, 0.8, 1.0), 0.55 * a)
        c.set_source_rgba(0.75, 0.88, 1.0, a); A.rr(c, hx - 6 * s, hy - 16 * s, 12 * s, 20 * s, 3); c.fill()
    return J


def stand(c, x, face, s=1.0, hands=None, lean=0.04, girl=False, a=1.0, phone=False, drop=0.0, head=None):
    fy = g(x)
    hip = (x, fy - 84 * s + drop)
    sh = (hip[0] + face * math.sin(lean) * 96 * s, hip[1] - math.cos(lean) * 96 * s)
    if phone and hands is None:
        hands = ((-12, 60), (34, 22))
    hands = hands or ((-14, 62), (14, 62))
    hs = tuple((sh[0] + face * dx * s, sh[1] + dy * s) for dx, dy in hands)
    feet = ((x - 16 * s, fy), (x + 16 * s, fy))
    return body(c, hip, sh, hs, feet, s, face, girl, a, phone)


def walk(c, x, face, t, s=1.0, girl=False, a=1.0, phone=False, rate=9.0):
    p = t * rate
    f1 = x + 24 * s * math.sin(p); f2 = x - 24 * s * math.sin(p)
    feet = ((f1, g(f1) - 12 * max(0, math.cos(p))), (f2, g(f2) - 12 * max(0, -math.cos(p))))
    hip = (x, g(x) - 84 * s + abs(math.sin(p)) * 4)
    lean = 0.08 - 0.25 * gd(x) * face
    sh = (hip[0] + face * math.sin(lean) * 96 * s, hip[1] - math.cos(lean) * 96 * s)
    sw = math.sin(p) * 18
    hands = ((-12, 60), (34, 22)) if phone else ((-14 + sw, 62), (14 - sw, 62))
    hs = tuple((sh[0] + face * dx * s, sh[1] + dy * s) for dx, dy in hands)
    return body(c, hip, sh, hs, feet, s, face, girl, a, phone)


def kneel(c, x, face, s=1.0, a=1.0):
    fy = g(x)
    hip = (x, fy - 52 * s)
    sh = (hip[0] + face * 50 * s, hip[1] - 80 * s)
    hs = ((sh[0] + face * 30 * s, fy - 6), (sh[0] + face * 44 * s, fy - 6))
    feet = ((x - face * 58 * s, fy), (x - face * 50 * s, fy))
    return stick(c, hip, sh, hs, feet, s, WHITE, a=a, lbend=(1, 1) if face > 0 else (-1, -1), abend=(1, -1) if face > 0 else (-1, 1))


def push_pose(c, C, R, s, low, t, girl=False, slip=0.0, reach=None, lean_k=1.0):
    """pusher on the downhill side of the boulder; low = how far below centre the hands are (0..1)"""
    T_, N = frame_at(C[0] - R)
    hand = (C[0] - T_[0] * R * 0.92 - N[0] * R * low, C[1] - T_[1] * R * 0.92 - N[1] * R * low)
    sh = (hand[0] - T_[0] * 50 * s - N[0] * 4 * s, hand[1] - T_[1] * 50 * s - N[1] * 4 * s)
    hip = (sh[0] - T_[0] * 82 * s * lean_k - N[0] * 46 * s, sh[1] - T_[1] * 82 * s * lean_k - N[1] * 46 * s)
    hip = (hip[0] - slip * 40, hip[1] + slip * 26)
    ph = t * 6.0
    fx1 = hip[0] - 62 * s + 20 * s * math.sin(ph) - slip * 30
    fx2 = hip[0] - 62 * s - 20 * s * math.sin(ph) - slip * 50
    feet = ((fx1, g(fx1) - 8 * max(0, math.cos(ph))), (fx2, g(fx2) - 8 * max(0, -math.cos(ph))))
    h2 = (hand[0] + 6, hand[1] + 14 * s)
    hands = (hand, h2) if reach is None else (hand, reach)
    return body(c, hip, sh, hands, feet, s, 1, girl)


def bubble(c, s, x, y, k, size=24):
    if k <= 0: return
    sc = eob(min(1, k * 1.6)); al = min(1, k * 4)
    A.font(c, size, "bold"); w = c.text_extents(s)[4] + 30
    x = clamp(x, 40 + w / 2, 930 - w / 2)
    c.save(); c.translate(x, y); c.scale(sc, sc)
    A.rr(c, -w / 2, -size * 0.95, w, size * 1.75, 8); c.set_source_rgba(0.04, 0.04, 0.05, 0.95 * al); c.fill_preserve()
    c.set_source_rgba(1, 1, 1, 0.5 * al); c.set_line_width(2); c.stroke()
    text(c, s, 0, size * 0.38, size, WHITE, al, "bold")
    c.restore()


def bub(c, s, t, t0, t1, x, y, size=24):
    if t0 <= t <= t1:
        bubble(c, s, x, y, seg(t, t0, t0 + 0.35) * (1 - seg(t, t1 - 0.25, t1)), size)


def heart(c, x, y, r, a):
    c.save(); c.translate(x, y); c.scale(r / 10, r / 10)
    c.move_to(0, 4); c.curve_to(-12, -4, -6, -14, 0, -7); c.curve_to(6, -14, 12, -4, 0, 4); c.close_path()
    c.set_source_rgba(1, 0.35, 0.5, a); c.fill(); c.restore()


# ------------------------------------------------------------------ props
def boulder(c, C, R, rot, col, a=1.0, cracks=0):
    if R < 2: return
    c.save(); c.translate(*C); c.rotate(rot)
    c.arc(0, 0, R + 4, 0, 2 * math.pi); c.set_source_rgba(0.05, 0.03, 0.03, a); c.fill()
    gr = cairo.RadialGradient(-R * 0.35, -R * 0.4, R * 0.1, 0, 0, R)
    gr.add_color_stop_rgba(0, min(1, col[0] + 0.12), min(1, col[1] + 0.1), min(1, col[2] + 0.1), a)
    gr.add_color_stop_rgba(1, col[0] * 0.72, col[1] * 0.68, col[2] * 0.68, a)
    c.set_source(gr); c.arc(0, 0, R, 0, 2 * math.pi); c.fill()
    rnd = np.random.RandomState(3)
    for _ in range(6):
        ang = rnd.uniform(0, 6.28); rr_ = rnd.uniform(0.2, 0.7) * R
        c.save(); c.translate(math.cos(ang) * rr_, math.sin(ang) * rr_); c.scale(1, 0.7)
        c.arc(0, 0, R * rnd.uniform(0.06, 0.12), 0, 6.3); c.restore()
        c.set_source_rgba(0, 0, 0, 0.16 * a); c.fill()
    c.set_source_rgba(0.12, 0.06, 0.05, 0.8 * a); c.set_line_width(max(1.5, R * 0.025))
    for j in range(2 + cracks):
        ang = 0.7 + j * 2.1
        c.move_to(math.cos(ang) * R, math.sin(ang) * R)
        c.line_to(math.cos(ang) * R * 0.6 + R * 0.08, math.sin(ang) * R * 0.6)
        c.line_to(math.cos(ang + 0.3) * R * 0.35, math.sin(ang + 0.3) * R * 0.35); c.stroke()
    c.restore()
    if R > 34:
        c.save(); c.translate(*C)
        A.font(c, R * 0.36, "bold"); e = c.text_extents("LIFE")
        c.move_to(-e[4] / 2, R * 0.12); c.set_source_rgba(0.14, 0.07, 0.06, 0.85 * a); c.show_text("LIFE"); c.new_path()
        c.restore()


def small_house(c, x, col_line, roof, smash=0.0, t=0.0):
    """x = left edge, ground 0, 220 wide, walls 140, roof 70. smash 0..1 collapses it into rubble"""
    if smash <= 0:
        c.set_source_rgb(0.08, 0.08, 0.1); c.rectangle(x + 12, -140, 196, 140); c.fill()
        c.set_source_rgba(*col_line, 0.9); c.set_line_width(4); c.rectangle(x + 12, -140, 196, 140); c.stroke()
        for wx in (x + 40, x + 140):
            c.set_source_rgb(1.0, 0.82, 0.45); c.rectangle(wx, -110, 44, 38); c.fill()
            c.set_source_rgba(0.1, 0.08, 0.05, 1); c.set_line_width(3); c.move_to(wx + 22, -110); c.line_to(wx + 22, -72); c.stroke()
            glow(c, wx + 22, -90, 60, (1, 0.8, 0.4), 0.18)
        c.set_source_rgb(0.2, 0.17, 0.16); c.rectangle(x + 96, -78, 30, 78); c.fill()
        c.move_to(x - 6, -136); c.line_to(x + 110, -212); c.line_to(x + 226, -136); c.close_path()
        c.set_source_rgb(*roof); c.fill()
        c.set_source_rgb(roof[0] * 0.7, roof[1] * 0.7, roof[2] * 0.7); c.rectangle(x + 160, -205, 22, 40); c.fill()
        return
    k = ease(smash)
    rnd = np.random.RandomState(5)
    for j in range(9):     # wall planks fall over
        px = x + 10 + j * 24; ang = lerp(0, rnd.uniform(-1.3, 1.3), k)
        c.save(); c.translate(px, 0); c.rotate(ang)
        c.set_source_rgb(0.13, 0.12, 0.14); c.rectangle(-10, -lerp(140, rnd.uniform(30, 70), k), 20, lerp(140, rnd.uniform(30, 70), k)); c.fill()
        c.set_source_rgba(*col_line, 0.6); c.set_line_width(2.5); c.rectangle(-10, -lerp(140, 50, k), 20, lerp(140, 50, k)); c.stroke()
        c.restore()
    c.save(); c.translate(x + 40, -lerp(170, 60, k)); c.rotate(lerp(0, -0.9, k))
    c.move_to(-46, 34); c.line_to(30, -30); c.line_to(100, 34); c.close_path(); c.set_source_rgb(*roof); c.fill()
    c.set_source_rgb(roof[0] * 0.7, roof[1] * 0.7, roof[2] * 0.7); c.rectangle(52, -24, 18, 34); c.fill()
    c.restore()


def big_house(c, x, prog, lit):
    """two storey house on the plateau, left edge x, ground g(x); prog draws the outline, lit fills it"""
    y0 = -HH
    segs = [((x, y0), (x, y0 - 150)), ((x, y0 - 150), (x + 250, y0 - 150)), ((x + 250, y0 - 150), (x + 250, y0)),
            ((x - 14, y0 - 150), (x + 270, y0 - 150)), ((x + 30, y0 - 150), (x + 30, y0 - 270)), ((x + 30, y0 - 270), (x + 210, y0 - 270)),
            ((x + 210, y0 - 270), (x + 210, y0 - 150)), ((x + 16, y0 - 276), (x + 224, y0 - 276)),
            ((x + 210, y0 - 190), (x + 262, y0 - 190)), ((x + 262, y0 - 190), (x + 262, y0 - 150))]
    if lit > 0:
        glow(c, x + 130, y0 - 140, 380, WARM, 0.35 * lit)
        c.set_source_rgba(0.12, 0.1, 0.08, lit); c.rectangle(x, y0 - 150, 250, 150); c.rectangle(x + 30, y0 - 270, 180, 120); c.fill()
        c.set_source_rgba(1.0, 0.84, 0.5, lit)
        c.rectangle(x + 110, y0 - 120, 120, 90); c.rectangle(x + 50, y0 - 246, 60, 60); c.rectangle(x + 128, y0 - 246, 60, 60); c.fill()
        c.set_source_rgba(0.3, 0.22, 0.16, lit); c.rectangle(x + 34, y0 - 100, 40, 100); c.fill()
    n = len(segs); f = prog * n
    c.set_source_rgba(*WARM, 0.95); c.set_line_width(4)
    for i, (p, q) in enumerate(segs):
        k = clamp(f - i)
        if k <= 0: break
        c.move_to(*p); c.line_to(lerp(p[0], q[0], k), lerp(p[1], q[1], k)); c.stroke()
        if k < 1:
            glow(c, lerp(p[0], q[0], k), lerp(p[1], q[1], k), 30, WARM, 0.8)
    if lit > 0:
        c.set_source_rgba(*WARM, lit); c.set_line_width(3)
        for xx in range(int(x + 214), int(x + 262), 10):
            c.move_to(xx, y0 - 190); c.line_to(xx, y0 - 160); c.stroke()


# fortress: 5 columns x 9 rows of bricks, door in the middle column (rows 0..3), 3 battlements
FX, BW, BH = 420.0, 44.0, 22.0
SLOTS = []
for r in range(9):
    for col in range(5):
        if col == 2 and r < 4: continue
        SLOTS.append((FX + col * BW, -(r + 1) * BH))
for col in (0, 2, 4):
    SLOTS.append((FX + col * BW, -10 * BH))
NB = len(SLOTS)
# build schedule: three slow single bricks, then fast cycles
CYC = []          # (start, period, nbricks)
t0 = 16.2
for i in range(3):
    CYC.append((t0, 1.3, 1)); t0 += 1.3
left = NB - 3
while left > 0:
    k = min(5, left); CYC.append((t0, 0.5, k)); t0 += 0.5; left -= k
BUILD_END = t0
LAND = []
for (st, pe, k) in CYC:
    LAND += [st + pe] * k


def landed(t):
    return sum(1 for lt in LAND if lt <= t)


def brick(c, x, y, a=1.0, rot=0.0):
    c.save(); c.translate(x + BW / 2, y + BH / 2); c.rotate(rot)
    c.set_source_rgba(0.62, 0.3, 0.27, a); c.rectangle(-BW / 2 + 1.5, -BH / 2 + 1.5, BW - 3, BH - 3); c.fill()
    c.set_source_rgba(0.12, 0.05, 0.05, a); c.set_line_width(2); c.rectangle(-BW / 2 + 1.5, -BH / 2 + 1.5, BW - 3, BH - 3); c.stroke()
    c.restore()


def hammer(c, hand, ang, s=1.0):
    """hammer held at hand, ang from straight up (radians, + = clockwise)"""
    L = 78 * s
    hx, hy = hand[0] + math.sin(ang) * L, hand[1] - math.cos(ang) * L
    c.set_source_rgb(0.55, 0.38, 0.25); c.set_line_width(6 * s); c.move_to(hand[0] - math.sin(ang) * 10, hand[1] + math.cos(ang) * 10); c.line_to(hx, hy); c.stroke()
    c.save(); c.translate(hx, hy); c.rotate(ang)
    c.set_source_rgb(0.8, 0.36, 0.33); c.rectangle(-22 * s, -12 * s, 44 * s, 24 * s); c.fill()
    c.restore()


# ------------------------------------------------------------------ panel A: EACH ALONE
A_ROLL = [(0.0, 1560.0), (0.5, 1560.0), (2.9, 900.0), (3.2, 890.0), (5.9, 760.0), (6.8, 140.0)]
A_CAM = [(0.0, (840.0, -250.0, 0.60)), (2.6, (800.0, -220.0, 0.64)), (5.4, (700.0, -190.0, 0.9)), (6.4, (480.0, -150.0, 0.8)),
         (7.4, (360.0, -120.0, 1.0)), (13.0, (380.0, -120.0, 1.1)), (15.5, (400.0, -140.0, 1.0)), (24.0, (380.0, -170.0, 0.92)),
         (28.0, (340.0, -140.0, 1.05)), (32.0, (330.0, -140.0, 1.0)), (36.0, (330.0, -190.0, 0.86))]
CRASH = 6.8
RA = 120.0


def a_rock(t):
    x = keys(A_ROLL[:4], t) if t < 3.2 else (lin(A_ROLL[3:5], t) if t < 5.9 else lerp(760.0, 140.0, seg(t, 5.9, CRASH) ** 2))
    if t > CRASH:
        x = 140.0 + 14 * math.sin(math.pi * seg(t, CRASH, CRASH + 0.5)) * (1 - seg(t, CRASH, CRASH + 0.5))
    frac = landed(t) / NB
    R = RA * math.sqrt(max(0.0, 1 - frac))
    return x, R


def panel_bg(c, key, t, col, cam):
    px, py, pw, ph = PANELS[key]
    c.set_source_rgb(0.025, 0.025, 0.035); c.rectangle(px, py, pw, ph); c.fill()
    fl = 0.93 + 0.07 * math.sin(t * 1.7 + (0 if key == "A" else 2))
    gr = cairo.LinearGradient(0, py, 0, py + ph)
    gr.add_color_stop_rgba(0, *col, 0.42 * fl); gr.add_color_stop_rgba(1, *col, 0.04)
    c.set_source(gr)
    c.move_to(px + pw / 2 - 70, py + 40); c.line_to(px + pw / 2 + 70, py + 40); c.line_to(px + pw / 2 + 470, py + ph); c.line_to(px + pw / 2 - 470, py + ph); c.close_path(); c.fill()


def world(c, key, cam):
    px, py, pw, ph = PANELS[key]
    cx, cy, z = cam
    c.translate(px + pw / 2, py + ph * 0.5); c.scale(z, z); c.translate(-cx, -cy)


def S(key, cam, p):
    px, py, pw, ph = PANELS[key]; cx, cy, z = cam
    return (px + pw / 2 + (p[0] - cx) * z, py + ph * 0.5 + (p[1] - cy) * z)


def ground(c, col):
    xs = np.linspace(-1600, 3600, 220)
    c.move_to(xs[0], g(xs[0]))
    for x in xs[1:]: c.line_to(x, g(x))
    c.line_to(3600, 1200); c.line_to(-1600, 1200); c.close_path()
    gr = cairo.LinearGradient(0, -HH, 0, 300); gr.add_color_stop_rgb(0, 0.07, 0.07, 0.09); gr.add_color_stop_rgb(1, 0.035, 0.035, 0.045)
    c.set_source(gr); c.fill()
    c.move_to(xs[0], g(xs[0]))
    for x in xs[1:]: c.line_to(x, g(x))
    c.set_source_rgba(*col, 0.85); c.set_line_width(4); c.stroke()


def dust(c, x, y, t, t0, n=18, spread=240, col=(0.75, 0.68, 0.64)):
    k = seg(t, t0, t0 + 1.6)
    if k <= 0 or k >= 1: return
    rnd = np.random.RandomState(int(t0 * 10))
    for j in range(n):
        a = rnd.uniform(math.pi, 2 * math.pi); sp = rnd.uniform(0.3, 1) * spread
        r = 20 + 50 * k
        c.set_source_rgba(*col, 0.35 * (1 - k)); c.arc(x + math.cos(a) * sp * eout(k), y + math.sin(a) * sp * 0.5 * eout(k), r, 0, 6.3); c.fill()


def draw_alone(c, t):
    key = "A"; cam = keys(A_CAM, t)
    panel_bg(c, key, t, RED, cam)
    px, py, pw, ph = PANELS[key]
    c.save(); c.rectangle(px, py, pw, ph); c.clip()
    c.save(); world(c, key, cam)
    ground(c, RED)
    smash = seg(t, CRASH - 0.05, CRASH + 0.5)
    small_house(c, 0, RED, (0.7, 0.2, 0.22), smash, t)
    # fortress bricks
    n = landed(t)
    for i in range(n):
        brick(c, *SLOTS[i])
    if t > 31.2:   # door light once he is inside
        dk = ease(seg(t, 31.2, 31.8))
        c.set_source_rgba(1, 0.7, 0.45, 0.85 * dk); c.rectangle(FX + 2 * BW + 4, -4 * BH, BW - 8, 4 * BH); c.fill()
        c.set_source_rgba(0.1, 0.06, 0.06, ease(seg(t, 32.0, 32.6))); c.rectangle(FX + 2 * BW + 4, -4 * BH, BW - 8, 4 * BH); c.fill()
    # boulder
    bx, R = a_rock(t)
    C = boulder_c(bx, R) if R > 1 else (bx, 0)
    rot = -(1560 - bx) / RA
    struck = sum(1 for (st, pe, k) in CYC if t > st + pe * 0.42)
    boulder(c, C, R, rot, ROCK_A, 1.0, min(4, struck // 2))
    if t > 3.0 and t < CRASH:   # strain sparks under his feet
        pass
    # hammer lying on the ground before he picks it up
    HX = 300.0
    if CRASH < t < 15.9:
        k = seg(t, CRASH, CRASH + 0.7)
        hxp = lerp(120, HX, eout(k)); hyp = -260 * math.sin(math.pi * k) * (1 - k * 0.3)
        c.save(); c.translate(hxp, hyp - 6); c.rotate(1.57 + k * 6.0 if k < 1 else 1.57)
        c.set_source_rgb(0.55, 0.38, 0.25); c.set_line_width(6); c.move_to(0, 0); c.line_to(0, -70); c.stroke()
        c.set_source_rgb(0.8, 0.36, 0.33); c.rectangle(-22, -82, 44, 24); c.fill(); c.restore()
    # ---- her
    sj = None
    if t < 5.6:
        sj = stand(c, 250, 1, 0.92, girl=True, phone=True, lean=0.12, head=None)
    elif t < 6.4:
        k = ease(seg(t, 5.6, 6.4)); sj = walk(c, lerp(250, 330, k), 1, t, 0.92, girl=True)
    elif t < 12.9:
        if 7.5 < t < 9.8:
            sj = stand(c, 330, 1, 0.92, hands=((-12, 60), (70, -6)), girl=True, lean=0.1)
        else:
            sj = stand(c, 330, 1, 0.92, girl=True, lean=0.04 + 0.03 * math.sin(t * 2))
    elif t < 13.3:
        sj = stand(c, 330, -1, 0.92, girl=True, phone=True)
    elif t < 15.6:
        k = seg(t, 13.3, 15.6); sj = walk(c, lerp(330, -420, k), -1, t, 0.92, girl=True, phone=True)
    elif 24.2 < t < 26.2:
        k = ease(seg(t, 24.2, 26.2)); sj = walk(c, lerp(-420, 230, k), 1, t, 0.92, girl=True)
    elif 26.2 <= t < 31.8:
        sj = stand(c, 230, 1, 0.92, hands=((-14, 62), (44, 20)) if t < 28.5 else None, girl=True,
                   lean=0.08 if t < 28.5 else 0.04 + 0.2 * ease(seg(t, 29.0, 30.0)))
    elif t >= 31.8:
        k = ease(seg(t, 31.8, 34.2))
        if k < 1:
            sj = walk(c, lerp(230, 150, k), -1, t, 0.92, girl=True, rate=5.0)
        else:
            kneel(c, 150, -1, 0.92)
    # ---- him
    hj = None
    if t < 0.7:
        hj = stand(c, 330, 1)
    elif t < 2.9:
        k = ease(seg(t, 0.7, 2.9)); hj = walk(c, lerp(330, 640, k), 1, t)
    elif t < 6.0:
        lowk = 0.15
        hj = push_pose(c, C, R, 1.0, lowk, t * 1.4, slip=0.5 * seg(t, 4.5, 6.0), lean_k=1.0)
    elif t < 7.4:
        # thrown back and down, tumbles to the side
        k = seg(t, 6.0, 7.0)
        x = lerp(560, 470, eout(k))
        if t < 6.9:
            c.save(); c.translate(x, g(x) - 40); c.rotate(-1.2 * math.sin(math.pi * k)); c.translate(-x, -(g(x) - 40))
            hj = stand(c, x, -1, 1.0, hands=((-50, 0), (50, 10)), drop=30 * k)
            c.restore()
        else:
            hj = kneel(c, 470, -1, 1.0)
    elif t < 13.8:
        if 9.8 < t < 11.9:
            hj = stand(c, 470, -1, 1.0, hands=((-14, 62), (70, -4)), lean=0.12)
        elif 12.0 < t:
            hj = stand(c, 470, -1, 1.0, lean=0.1 + 0.15 * seg(t, 12.0, 13.0))
        else:
            hj = stand(c, 470, -1, 1.0, lean=0.04 + 0.03 * math.sin(t * 2.3))
    elif t < 15.0:
        hj = kneel(c, 470, -1, 1.0)
    elif t < 15.9:
        k = ease(seg(t, 15.0, 15.9)); hj = walk(c, lerp(470, 330, k), -1, t)
    elif t < 16.2:
        hj = stand(c, 330, -1, 1.0, hands=((-14, 62), (30, 70)), drop=20, lean=0.3)
        hammer(c, hj["hands"][1], 3.0)
    elif t < BUILD_END + 0.3:
        hj = builder(c, t)
    elif t < 26.4:
        hj = stand(c, 330, -1, 1.0, hands=((-14, 62), (16, 62)))
        hammer(c, hj["hands"][1], 2.8)
    elif t < 29.8:
        hj = stand(c, 330, -1, 1.0, hands=((-14, 62), (16, 62)), lean=0.06)
        hammer(c, hj["hands"][1], 2.8)
    elif t < 31.3:
        k = ease(seg(t, 29.8, 31.3)); x = lerp(330, FX + 2.5 * BW, k)
        hj = walk(c, x, 1, t, a=1 - seg(t, 31.0, 31.3))
    # money hit label at the crash
    c.restore()
    # screen space: bubbles
    if sj and t < 6.0:
        pass
    if hj:
        hs = S(key, cam, hj["head"])
        bub(c, "HELP ME!", t, 3.6, 5.8, hs[0] - 40, hs[1] - 70)
        bub(c, "YOU WERE ON YOUR PHONE!", t, 9.9, 11.9, hs[0] + 10, hs[1] - 70)
        bub(c, "NO.", t, 28.6, 29.9, hs[0], hs[1] - 70, 28)
    if sj:
        ss = S(key, cam, sj["head"])
        bub(c, "YOU COULDN'T EVEN HOLD IT.", t, 7.6, 9.7, ss[0] + 30, ss[1] - 70)
        bub(c, "I'M DONE.", t, 12.0, 13.5, ss[0], ss[1] - 70)
        bub(c, "CAN WE START OVER?", t, 26.4, 28.5, ss[0] + 40, ss[1] - 70)
    if t > CRASH:
        hp = S(key, cam, (110, -60))
        dust(c, hp[0], hp[1], t, CRASH, spread=260 * cam[2])
    c.restore()
    header(c, key, "EACH ALONE", t, RED)
    v = 8000 if t < CRASH else 0
    savings(c, key, v, t, RED if t >= CRASH else WHITE, pulse=math.sin(math.pi * seg(t, CRASH, CRASH + 0.4)))


def builder(c, t):
    """smash a brick off the boulder, pick it up, toss it onto the wall"""
    cyc = None
    for (st, pe, k) in CYC:
        if st <= t < st + pe: cyc = (st, pe, k)
    if cyc is None:
        J = stand(c, 330, -1, 1.0, hands=((-14, 62), (16, 62)))
        hammer(c, J["hands"][1], 2.8); return J
    st, pe, k = cyc; u = (t - st) / pe
    if u < 0.42:     # wind up and strike to the left
        w = u / 0.42
        if w < 0.7:
            ang = lerp(2.6, -0.4, ease(w / 0.7)); lean = lerp(0.05, -0.15, ease(w / 0.7))
        else:
            ang = lerp(-0.4, -2.0, (w - 0.7) / 0.3); lean = lerp(-0.15, 0.35, (w - 0.7) / 0.3)
        sh_off = (math.sin(ang) * 40, -math.cos(ang) * 40 + 30)
        J = stand(c, 330, -1, 1.0, hands=((-14, 62), (-sh_off[0] if False else 20 + 30 * math.sin(ang), 20 - 40 * math.cos(ang))), lean=lean)
        hammer(c, J["hands"][1], -ang)
        return J
    if u < 0.7:      # bend down to the bricks at his feet
        w = math.sin(math.pi * (u - 0.42) / 0.28)
        J = stand(c, 330, -1, 1.0, hands=((40, 80 + 10 * w), (30, 70)), lean=0.25 + 0.5 * w, drop=26 * w)
        hammer(c, J["hands"][1], 2.6 + 0.3 * w)
        for j in range(k):
            brick(c, 330 - 60 - j * 6, -BH - j * 4, 1.0, 0.2 * j)
        return J
    # turn right, lift and toss
    w = (u - 0.7) / 0.3
    J = stand(c, 330, 1, 1.0, hands=((-20, 60), (lerp(20, 60, w), lerp(40, -40, w))), lean=0.1)
    hammer(c, J["hands"][0], -2.8)
    i0 = landed(st + pe - 1e-3) - k
    for j in range(k):
        sx, sy = SLOTS[min(NB - 1, i0 + j)]
        hx, hy = J["hands"][1]
        x = lerp(hx - BW / 2, sx, w); y = lerp(hy - BH / 2, sy, w) - 90 * math.sin(math.pi * w)
        brick(c, x, y, 1.0, (1 - w) * 0.8)
    return J


# ------------------------------------------------------------------ panel B: TOGETHER
B_ROLL = [(0.0, 1560.0), (0.5, 1560.0), (2.9, 1000.0)]
B_PUSH = [(3.0, 1000.0), (8.6, 1200.0), (11.0, 1210.0), (17.6, 1560.0), (19.8, 1700.0)]
B_CAM = [(0.0, (840.0, -250.0, 0.60)), (2.6, (860.0, -230.0, 0.66)), (6.0, (1000.0, -270.0, 0.88)), (9.0, (1080.0, -300.0, 1.0)),
         (11.2, (1120.0, -320.0, 0.95)), (17.0, (1420.0, -420.0, 0.86)), (20.0, (1680.0, -500.0, 0.8)), (22.6, (1760.0, -540.0, 0.95)),
         (29.4, (1770.0, -560.0, 1.05)), (33.0, (1100.0, -330.0, 0.47)), (36.0, (1100.0, -320.0, 0.42))]
CRUMBLE = 19.8
HOUSE_X = 1740.0


def b_rock(t):
    if t < 3.0:
        x = keys(B_ROLL, t)
    else:
        x = lin(B_PUSH, t)
    prog = seg(t, 3.0, CRUMBLE)
    R = RA * (1 - 0.62 * prog) if t < CRUMBLE else RA * 0.38 * (1 - seg(t, CRUMBLE, CRUMBLE + 0.4))
    return x, R


def draw_together(c, t):
    key = "B"; cam = keys(B_CAM, t)
    panel_bg(c, key, t, WARM, cam)
    px, py, pw, ph = PANELS[key]
    c.save(); c.rectangle(px, py, pw, ph); c.clip()
    c.save(); world(c, key, cam)
    ground(c, WARM)
    small_house(c, 0, WARM, (0.62, 0.5, 0.32))
    lit = ease(seg(t, CRUMBLE + 0.3, CRUMBLE + 1.0))
    big_house(c, HOUSE_X, seg(t, 12.5, CRUMBLE), lit)
    bx, R = b_rock(t)
    C = boulder_c(bx, max(R, 1))
    boulder(c, C, R, -(1560 - bx) / RA if t < 3 else -(1560 - 1000) / RA + (bx - 1000) / RA * 0.9, ROCK_T, 1.0)
    # crumble: pebbles and coins
    if t > CRUMBLE - 0.1:
        k = seg(t, CRUMBLE - 0.1, CRUMBLE + 1.4)
        if k < 1:
            rnd = np.random.RandomState(11)
            for j in range(16):
                a = rnd.uniform(-math.pi, 0); sp = rnd.uniform(60, 200)
                x = C[0] + math.cos(a) * sp * eout(k); y = min(g(x) - 6, C[1] + math.sin(a) * sp * eout(k) + 260 * k * k)
                c.set_source_rgba(*ROCK_T, 1 - k); c.arc(x, y, rnd.uniform(5, 11), 0, 6.3); c.fill()
    # her (behind) and him (front)
    hug = t > 22.4
    if t < 0.7:
        hj = stand(c, 330, 1); sj = stand(c, 250, 1, 0.92, girl=True, phone=False)
    elif t < 2.9:
        k = ease(seg(t, 0.7, 2.9))
        sj = walk(c, lerp(250, 640, k), 1, t + 0.3, 0.92, girl=True)
        hj = walk(c, lerp(330, 740, k), 1, t)
    elif t < CRUMBLE:
        slip = math.sin(math.pi * seg(t, 8.7, 11.0)) if 8.7 < t < 11.0 else 0.0
        slip = min(1.0, slip * 1.6)
        hj = push_pose(c, C, R, 1.0, -0.25, t * 1.2)
        sj = push_pose(c, C, R, 0.92, 0.42, t * 1.2 + 1.3, girl=True, slip=0.9 * slip)
        if slip > 0:   # he reaches back and holds her arm
            sh_ = hj["sh"]; tgt = sj["sh"]
            k = slip
            hx = lerp(hj["hands"][1][0], tgt[0] + 10, k); hy = lerp(hj["hands"][1][1], tgt[1] + 14, k)
            c.set_source_rgb(0.05, 0.05, 0.07); c.set_line_width(15); c.move_to(*sh_); c.line_to(hx, hy); c.stroke()
            c.set_source_rgb(*WHITE); c.set_line_width(10); c.move_to(*sh_); c.line_to(hx, hy); c.stroke()
    elif t < 22.4:
        k = ease(seg(t, CRUMBLE, 22.4))
        sj = walk(c, lerp(1480, 1610, k), 1, t + 0.3, 0.92, girl=True, rate=6)
        hj = walk(c, lerp(1560, 1680, k), 1, t, rate=6)
        if k > 0.98:
            pass
    else:
        sj = stand(c, 1610, 1, 0.92, hands=((50, 20), (60, 30)), girl=True, lean=0.08)
        hj = stand(c, 1660, -1, 1.0, hands=((44, 10), (56, 22)), lean=0.1 + 0.03 * math.sin(t * 2))
    c.restore()
    if 8.9 < t < 11.2:
        hs = S(key, cam, hj["head"])
        bub(c, "I GOT YOU.", t, 9.0, 11.2, hs[0] - 70, hs[1] - 74)
    if hug:
        hs = S(key, cam, ((sj["head"][0] + hj["head"][0]) / 2, hj["head"][1]))
        for j in range(4):
            p = ((t - 22.4) * 0.6 + j / 4) % 1
            heart(c, hs[0] + 26 * math.sin(p * 7 + j * 1.7) * cam[2], hs[1] - (40 + 120 * p) * cam[2], 12 * cam[2] + 4, (1 - p) * clamp((t - 22.4) * 3))
    c.restore()
    header(c, key, "TOGETHER", t, WARM)
    v = 8000 + 23000 * ease(seg(t, 3.0, 22.4))
    savings(c, key, v, t, GOLD if t > CRUMBLE else WHITE, pulse=math.sin(math.pi * seg(t, CRUMBLE + 0.3, CRUMBLE + 0.7)))


# ------------------------------------------------------------------ chrome
def header(c, key, s, t, col):
    px, py, pw, ph = PANELS[key]
    c.set_source_rgba(0.02, 0.02, 0.03, 0.75); A.rr(c, 540 - 130, py + 14, 260, 46, 10); c.fill()
    text(c, s, 540, py + 47, 30, WHITE, 1, "bold")


def savings(c, key, v, t, col, pulse=0.0):
    px, py, pw, ph = PANELS[key]
    s = f"${int(round(v / 100.0)) * 100:,}"
    text(c, "SAVINGS", 70, py + 102, 22, GREY, 1, "bold", "l")
    c.save(); c.translate(70, py + 152); sc = 1 + 0.18 * pulse; c.scale(sc, sc)
    text(c, s, 0, 0, 50, col, 1, "anton", "l"); c.restore()


def motes(c, t):
    rnd = np.random.RandomState(21)
    for j in range(40):
        x0 = rnd.uniform(40, 1040); y0 = rnd.uniform(220, 1380); sp = rnd.uniform(12, 30); ph = rnd.uniform(0, 6.3)
        y = 220 + (y0 - 220 - sp * t) % 1160; x = x0 + 14 * math.sin(t * 0.7 + ph)
        col = WARM if y > 805 else (1, 0.6, 0.6)
        c.set_source_rgba(*col, 0.22 + 0.12 * math.sin(t * 2 + ph)); c.arc(x, y, rnd.uniform(1.5, 3.2), 0, 6.3); c.fill()


def draw(c, t):
    draw_alone(c, t)
    draw_together(c, t)
    c.set_source_rgba(0.5, 0.5, 0.55, 0.5); c.rectangle(60, 798, 960, 3); c.fill()
    motes(c, t)
    # end card over the top panel
    ek = ease(seg(t, 33.0, 33.7))
    if ek > 0:
        px, py, pw, ph = PANELS["A"]
        c.set_source_rgba(0.01, 0.01, 0.015, 0.72 * ek); c.rectangle(px, py, pw, ph); c.fill()
        c.save(); c.translate(540, py + 270 + 14 * (1 - ek)); sc = 1 + 0.06 * seg(t, 33.0, 36.0); c.scale(sc, sc)
        text(c, "LIFE HITS EVERY HOUSE.", 0, 0, 64, WHITE, ek, "anton"); c.restore()
        k2 = ease(seg(t, 33.7, 34.2))
        text(c, "Tag the one who pushes with you.", 540, py + 345, 36, WARM, k2, "bold")


def _sfx():
    fx = [(0.5, "whoosh", 0.10), (3.0, "stomp", 0.10), (CRASH, "crash", 0.30), (13.9, "sigh", 0.10)]
    for (st, pe, k) in CYC:
        fx.append((st + pe * 0.42, "crack", 0.07 if pe > 1 else 0.035))
        fx.append((st + pe, "stomp", 0.04))
    fx += [(CRUMBLE, "crack", 0.10), (CRUMBLE + 0.4, "coins_pour", 0.07), (29.9, "stomp", 0.05), (31.3, "stomp", 0.06), (33.4, "whoosh", 0.08)]
    return fx


EP = {"seconds": T, "draw": draw, "music": "m05_ambient_piano.mp3", "music_vol": 0.55, "mark": "", "sfx": _sfx()}

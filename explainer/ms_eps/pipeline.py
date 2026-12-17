"""Remake of @xeno.explained Dg-YPgUJHYD (85.6M views): the worker powers the money pipe, the boss bathes in coins;
the worker burns out, the flow stops, the boss flicks ONE coin down, the worker gets back to work. Loops.
Our differences: the worker pedals a bike generator (not a hand crank), the bottom label says YOU, a red tie boss."""
import math
import numpy as np
from ms import person, coin, glow, pile, label, seg, ease, eout, eob, clamp, lerp, GOLD, WHITE, GREY, text

T = 15.0
PATH = [(700, 1345), (860, 1345), (860, 300), (640, 300), (640, 360)]   # generator to the spout over the boss
VALVE = (860, 905); BR = [(860, 905), (720, 905), (720, 940)]
SPEED = 900.0


def flow(t):
    """1 while the worker pedals, 0 while he is spent"""
    if t < 6.0: return 1.0
    if t < 7.0: return 1 - ease(seg(t, 6.0, 7.0))
    if t < 12.2: return 0.0
    return ease(seg(t, 12.2, 13.0))


def omega(t):
    return 7.5 * flow(t)


def crank(t):
    # integral of omega
    s, a, dt = 0.0, 0.0, 1 / 60
    while s < t:
        a += omega(s) * dt; s += dt
    return a


CR = {}
def crank_c(t):
    k = round(t * 30)
    if k not in CR:
        CR[k] = crank(k / 30)
    return CR[k]


def path_len(P):
    return sum(math.dist(P[i], P[i + 1]) for i in range(len(P) - 1))


def at(P, d):
    for i in range(len(P) - 1):
        L = math.dist(P[i], P[i + 1])
        if d <= L:
            k = d / L; return (P[i][0] + (P[i + 1][0] - P[i][0]) * k, P[i][1] + (P[i + 1][1] - P[i][1]) * k)
        d -= L
    return None


LP = path_len(PATH)
EMIT = [i * 0.11 for i in range(int(T / 0.11) + 40)]


def pipe(c, P, w=34):
    c.set_line_cap(1); c.set_line_join(1)
    for col, ww in (((0.18, 0.19, 0.22), w), ((0.32, 0.33, 0.37), w - 10), ((0.42, 0.43, 0.48), 4)):
        c.set_source_rgb(*col); c.set_line_width(ww)
        c.move_to(*P[0])
        for p in P[1:]: c.line_to(*p)
        c.stroke()


def draw(c, t):
    c.save(); c.translate(540, 880); c.scale(1.22, 1.22); c.translate(-560, -870)
    _draw(c, t)
    c.restore()


def _draw(c, t):
    f = flow(t)
    # ---- pipes (drawn first, people sit in front)
    pipe(c, PATH); pipe(c, BR, 24)
    # valve wheel
    vx, vy = VALVE; c.set_line_width(5); c.set_source_rgb(0.6, 0.62, 0.68); c.arc(vx, vy, 26, 0, 2 * math.pi); c.stroke()
    for k in range(4):
        a = k * math.pi / 4 + t * f * 2; c.move_to(vx + math.cos(a) * 26, vy + math.sin(a) * 26); c.line_to(vx - math.cos(a) * 26, vy - math.sin(a) * 26); c.stroke()
    # ---- coins travelling up the pipe, and raining out of the spouts
    rain_boss, rain_mgr = [], []
    for i, te in enumerate(EMIT):
        te2 = te - 1.0   # emitted earlier so the pipe is full at t=0 (loop)
        if flow(te2 % T) < 0.5 and not (te2 < 0 and flow(te2 + T) >= 0.5):
            continue
        d = (t - te2) * SPEED
        to_mgr = i % 5 == 2
        if to_mgr:
            dv = 160 + (1345 - 905)
            if 0 <= d <= dv:
                p = at(PATH, d)
            elif dv < d <= dv + 175:
                p = at(BR, d - dv)
            else:
                if 0 <= (d - dv - 175) / SPEED < 0.45: rain_mgr.append((d - dv - 175) / SPEED)
                continue
        else:
            if 0 <= d <= LP:
                p = at(PATH, d)
            else:
                if 0 <= (d - LP) / SPEED < 0.5: rain_boss.append(((d - LP) / SPEED, i))
                continue
        if p:
            glow(c, p[0], p[1], 16, GOLD, 0.5); c.set_source_rgb(1, 0.85, 0.35); c.arc(p[0], p[1], 5, 0, 2 * math.pi); c.fill()
    # ---- CEO floor
    label(c, "CEO", 330, 430, 26)
    c.set_source_rgb(0.14, 0.14, 0.16); c.rectangle(250, 660, 560, 14); c.fill()
    pile(c, 500, 660, 330, 120, 3)
    # armchair
    c.set_source_rgb(0.24, 0.24, 0.27); A_ = __import__("arena"); A_.rr(c, 560, 470, 120, 150, 16); c.fill(); A_.rr(c, 440, 570, 220, 50, 14); c.fill()
    happy = f > 0.5
    q = t > 7.6 and t < 9.2
    bob = math.sin(t * 6) * 4 * f
    P = {"lean": -0.35 + 0.05 * math.sin(t * 3), "legL": (1.4, -1.3), "legR": (1.6, -1.4)}
    if happy:
        P.update(armL=(-2.6 + 0.3 * math.sin(t * 5), 0.4), armR=(2.4 + 0.3 * math.sin(t * 5 + 1), -0.4), head=-0.2)
    elif t < 9.2:
        P.update(armL=(-0.6, 0.6), armR=(0.5, 1.4), head=0.25 * math.sin(t * 4))
    elif t < 10.0:
        k = seg(t, 9.2, 10.0); P.update(armL=(-0.6, 0.6), armR=(lerp(0.5, 2.2, eout(k)), lerp(1.4, 0.1, k)), head=0.3)
    else:
        P.update(armL=(-0.6, 0.6), armR=(0.6, 1.2), head=0.1)
    P["belly"] = 25
    hx, hy = person(c, 560, 590 + bob, 1.15, P, WHITE, (0.86, 0.12, 0.16), 1)
    if q:
        text(c, "?", hx + 10, hy - 40, 54, WHITE, eob(seg(t, 7.8, 8.2)) * (1 - seg(t, 9.0, 9.3)), "anton")
    # spout rain on the boss
    for k, i in rain_boss:
        x = 640 + ((i * 37) % 60 - 30) * k * 2; y = 360 + 900 * k * k * 1.2 + 40 * k
        if y < 640: coin(c, x, y, 9, 1, i + t * 9)
    if f > 0.2:
        glow(c, 640, 380, 80, GOLD, 0.35 * f)
    # ---- the CEO tosses a handful down to the manager (9.9 s to 10.7 s)
    for j in range(6):
        k = seg(t, 9.9 + j * 0.05, 10.7 + j * 0.05)
        if 0 < k < 1:
            x = lerp(610, 600 + (j - 2.5) * 14, k); y = lerp(560, 930, k * k) - 120 * math.sin(math.pi * k) * (1 - k)
            glow(c, x, y, 26, GOLD, 0.5); coin(c, x, y, 11, 1, t * 12 + j)
    # ---- the manager keeps them all and flicks ONE coin down to you (11.1 s to 11.8 s)
    if 11.1 <= t <= 11.8:
        k = seg(t, 11.1, 11.8)
        x = lerp(640, 530, k); y = lerp(900, 1225, k * k) - 120 * math.sin(math.pi * k) * (1 - k)
        glow(c, x, y, 55, GOLD, 0.8); coin(c, x, y, 15, 1, t * 14)
    # ---- MANAGER floor
    label(c, "MANAGER", 380, 800, 26)
    c.set_source_rgb(0.14, 0.14, 0.16); c.rectangle(300, 1010, 520, 12); c.fill()
    pile(c, 520, 1010, 150, 38, 5)
    A_.rr(c, 600, 880, 80, 110, 12); c.set_source_rgb(0.22, 0.22, 0.25); c.fill(); A_.rr(c, 500, 950, 160, 40, 12); c.fill()
    look = 0.0
    if 9.9 <= t <= 10.8: look = -0.5 * math.sin(math.pi * seg(t, 9.9, 10.8))
    P2 = {"lean": -0.15, "legL": (1.4, -1.4), "legR": (1.5, -1.5), "armL": (-0.4, 1.2), "armR": (0.9 if f > 0.5 else 0.3, 1.0 if f > 0.5 else 0.8), "head": look, "belly": 16}
    if 10.3 <= t < 11.0:
        P2.update(armL=(-1.9, 0.6), armR=(1.9, -0.6))          # catches the handful
    elif 11.0 <= t < 11.25:
        P2.update(armR=(lerp(1.9, 0.3, seg(t, 11.0, 11.25)), 0.2))   # flicks one coin down
    if 10.7 <= t < 12.6:
        glow(c, 560, 945, 70, GOLD, 0.45)                     # keeps the rest in his lap
        for j in range(5): coin(c, 548 + j * 7, 948 - j * 4, 10, 1, j)
    person(c, 600, 955, 0.95, P2, WHITE, (0.3, 0.45, 0.9), 1)
    for k in rain_mgr:
        y = 940 + 500 * k * k + 30 * k
        if y < 1005: coin(c, 720, y, 8, 1, k * 20)
    # ---- YOU on the bike generator
    label(c, "YOU", 380, 1180, 28, WHITE)
    c.set_source_rgb(0.14, 0.14, 0.16); c.rectangle(250, 1430, 640, 12); c.fill()
    gx, gy = 700, 1345
    ang = crank_c(t)
    # generator wheel
    c.set_source_rgb(0.2, 0.2, 0.23); c.arc(gx, gy, 72, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(0.45, 0.46, 0.5); c.set_line_width(6); c.arc(gx, gy, 72, 0, 2 * math.pi); c.stroke()
    for k in range(6):
        a = ang + k * math.pi / 3; c.move_to(gx, gy); c.line_to(gx + math.cos(a) * 66, gy + math.sin(a) * 66); c.stroke()
    if f > 0.3: glow(c, gx, gy, 110, GOLD, 0.18 * f)
    # bike frame, seat, crank
    cx, cy = 575, 1360; seat = (495, 1290)
    c.set_source_rgb(0.5, 0.52, 0.58); c.set_line_width(8)
    c.move_to(*seat); c.line_to(cx, cy); c.line_to(gx - 70, gy); c.stroke(); c.move_to(cx, cy); c.line_to(cx - 30, 1430); c.move_to(cx, cy); c.line_to(cx + 40, 1430); c.stroke()
    c.set_line_width(5); c.move_to(cx, cy); c.line_to(gx, gy); c.stroke()
    spent = 7.0 <= t < 11.8
    slump = ease(seg(t, 6.8, 7.6)) * (1 - ease(seg(t, 11.8, 12.3)))
    hip = (seat[0], seat[1] - 8)
    # legs to the pedals (two bone IK)
    for side, off in ((0, 0.0), (1, math.pi)):
        a = ang + off; fx, fy = cx + math.cos(a) * 34, cy + math.sin(a) * 34
        if slump > 0.5 and side == 1:
            fx, fy = hip[0] + 70, 1428
        L1 = L2 = 62; dx, dy = fx - hip[0], fy - hip[1]; d = min(L1 + L2 - 1, math.hypot(dx, dy))
        base = math.atan2(dy, dx); k_ = math.acos(clamp((L1 * L1 + d * d - L2 * L2) / (2 * L1 * d), -1, 1))
        kx, ky = hip[0] + math.cos(base - k_) * L1, hip[1] + math.sin(base - k_) * L1
        for col, w in (((0.05, 0.05, 0.07), 15), (WHITE, 10)):
            c.set_source_rgb(*col); c.set_line_width(w); c.move_to(*hip); c.line_to(kx, ky); c.line_to(fx, fy); c.stroke()
    lean = lerp(0.55, 1.25, slump)
    shx, shy = hip[0] + math.sin(lean) * 80, hip[1] - math.cos(lean) * 80
    for col, w in (((0.05, 0.05, 0.07), 15), (WHITE, 10)):
        c.set_source_rgb(*col); c.set_line_width(w); c.move_to(*hip); c.line_to(shx, shy); c.stroke()
        # arms to the handlebar, or hanging when spent
        hb = (cx + 20, 1250) if slump < 0.5 else (shx + 10, shy + 70)
        c.move_to(shx, shy); c.line_to((shx + hb[0]) / 2, (shy + hb[1]) / 2 + 12); c.line_to(*hb); c.stroke()
    hx2, hy2 = shx + math.sin(lean + 0.2 * slump) * 28, shy - math.cos(lean + 0.6 * slump) * 28
    c.set_source_rgb(0.05, 0.05, 0.07); c.arc(hx2, hy2, 22, 0, 2 * math.pi); c.fill(); c.set_source_rgb(*WHITE); c.arc(hx2, hy2, 19, 0, 2 * math.pi); c.fill()
    # handlebar post
    c.set_source_rgb(0.5, 0.52, 0.58); c.set_line_width(7); c.move_to(cx, cy); c.line_to(cx + 20, 1250); c.stroke()
    if spent:
        for k in range(3):
            ph = (t * 0.8 + k / 3) % 1
            text(c, "z", hx2 - 40 - ph * 30, hy2 - 30 - ph * 90, 26 + 10 * ph, GREY, (1 - ph) * slump, "bold")
    if 11.8 <= t <= 12.6:
        k = seg(t, 11.8, 12.6); glow(c, hx2, hy2, 90, GOLD, 0.6 * (1 - k))
        for j in range(8):
            a = j * math.pi / 4; r = 40 + 60 * k
            c.set_source_rgba(1, 0.85, 0.35, 1 - k); c.arc(hx2 + math.cos(a) * r, hy2 + math.sin(a) * r, 4, 0, 2 * math.pi); c.fill()


EP = {"seconds": T, "draw": draw, "music": "m05_ambient_piano.mp3", "music_vol": 0.45, "mark": "",
      "sfx": [(0.0, "pedal", 0.35), (3.0, "pedal", 0.35), (0.2, "coins_pour", 0.35), (3.1, "coins_pour", 0.3), (7.0, "sigh", 0.6),
              (9.9, "coins_pour", 0.25), (10.7, "coin", 0.6), (11.1, "coin", 0.5), (11.8, "coin", 0.9), (12.2, "pedal", 0.35), (13.0, "coins_pour", 0.35)]}

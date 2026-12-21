"""Remake of @brickbybrick.labs DfzpMRtpjkg (25 s, 152K shares, 1.48M likes) TALENT VS EGO, BASKETS.
Original beats: dark gym, two spotlit hoops side by side with BASKETS MADE counters. White TALENT shoots one clean ball
at a time (1, 2, 3). Orange EGO stands by a pile of balls and machine guns shots that bounce off (0, 0, 0), balls flood
the floor. Then EGO starts landing some (6 vs 2, 10 vs 6), the camera pulls out (16 vs 13, 26 vs 22), wide: 40 vs 36,
54 vs 51, 68 vs 65, 83 vs 79, close race. Twist: far off on the left a third figure sinks long arc shots one after
another. Close up on him from behind shooting nonstop, the other two tiny in the back. End text:
TALENT BEATS EGO. X BEATS TALENT.
Our version: the third figure is our own hooded gold stick figure tagged CONSISTENCY (never a real player, no number),
his long arcs drop into his own gold hoop far right and his gold counter rockets past both (our small twist), end:
TALENT BEATS EGO. CONSISTENCY BEATS TALENT."""
import math
import numpy as np
import cairocffi as cairo
from ms import stick, glow, seg, ease, eout, eob, clamp, lerp, GOLD, WHITE, GREY, text
import arena as A

T = 25.0
FLOOR = 1250
ORANGE = (1.0, 0.5, 0.18); BALL = (0.95, 0.47, 0.12); TW = (0.93, 0.95, 1.0)
HT = (300, 760); HE = (700, 760); HG = (1260, 640)        # hoop rims (world)
PT = 230; PE = 820; PC = -900                             # player x (world)
WIDE = 13.0; CUT = 18.2


def keys(ks, t):
    if t <= ks[0][0]: return ks[0][1]
    for (t0, v0), (t1, v1) in zip(ks, ks[1:]):
        if t0 <= t < t1: return lerp(v0, v1, ease(seg(t, t0, t1)))
    return ks[-1][1]


def cam(t):
    s = keys([(0, 1.0), (8.6, 1.0), (11.6, 0.62), (WIDE, 0.62), (15.4, 0.33), (99, 0.33)], t)
    cx = keys([(0, 520), (8.6, 520), (11.6, 500), (WIDE, 500), (15.4, 180), (99, 190)], t) + 6 * math.sin(t * 0.5)
    cy = keys([(0, 930), (8.6, 930), (11.6, 960), (WIDE, 960), (15.4, 900), (99, 900)], t)
    return s, cx, cy


def W2S(p, C):
    s, cx, cy = C
    return 540 + (p[0] - cx) * s, 860 + (p[1] - cy) * s


# ---------- scores ----------
TAL_SHOTS = [1.1, 3.1, 5.6] + [8.0 + 0.5 * i for i in range(10)]           # launch times in the close shots
TAL_K = [(0, 0), (12.6, 0), (13.4, 16), (14.4, 26), (15.6, 40), (16.6, 54), (17.4, 68), (18.2, 83)]
EGO_K = [(0, 0), (12.6, 0), (13.4, 13), (14.4, 22), (15.6, 36), (16.6, 51), (17.4, 65), (18.2, 79)]
FLY_T = 0.9


def tal_score(t):
    if t < 12.6:
        return sum(1 for s in TAL_SHOTS if s + FLY_T <= t)
    return max(int(round(keys(TAL_K, t))), tal_score(12.59))


EGO_SHOTS = [1.3 + 0.13 * i for i in range(90)]                            # machine gun, 1.3 to 12.9 s


def ego_in(i):
    """from 8.4 s on, some of EGO's shots go in: roughly every third, then every second"""
    t0 = EGO_SHOTS[i]
    if t0 < 8.4: return False
    if t0 < 10.4: return i % 4 == 0
    return i % 3 == 0


def ego_score(t):
    if t < 12.6:
        return sum(1 for i, s in enumerate(EGO_SHOTS) if ego_in(i) and s + 0.6 <= t)
    return max(int(round(keys(EGO_K, t))), ego_score(12.59))


GOLD_SHOTS = [13.4 + 0.42 * i for i in range(30)]
GFLY = 1.5


def gold_score(t):
    n = sum(1 for s in GOLD_SHOTS if s + GFLY <= t)
    seq = [0, 3, 9, 27, 81, 240, 720, 2100, 6300, 9999]
    return seq[min(n, len(seq) - 1)]


# ---------- drawing helpers ----------
def ball(c, x, y, r, a=1.0, rot=0.0):
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(*BALL, a); c.fill()
    c.save(); c.translate(x, y); c.rotate(rot)
    c.set_source_rgba(0.35, 0.12, 0.02, 0.8 * a); c.set_line_width(max(1, r * 0.12))
    c.move_to(-r, 0); c.line_to(r, 0); c.stroke()
    c.arc(0, -r * 1.6, r * 1.3, math.pi * 0.28, math.pi * 0.72); c.stroke()
    c.restore()


def hoop(c, rim, C, col, lit, flash=0.0, a=1.0):
    s = C[0]
    x, y = W2S(rim, C)
    bw, bh = 170 * s, 115 * s
    by = y - 95 * s
    glow(c, x, by + bh / 2, 200 * s, col, (0.18 + 0.35 * flash) * a)
    A.rr(c, x - bw / 2, by, bw, bh, 6 * s); c.set_source_rgba(*(lerp(0.12, col[0], lit), lerp(0.12, col[1], lit), lerp(0.14, col[2], lit)), a); c.fill()
    c.set_source_rgba(0.95, 0.3, 0.2, 0.9 * a); c.set_line_width(max(1.5, 4 * s))
    c.rectangle(x - 34 * s, by + bh - 62 * s, 68 * s, 46 * s); c.stroke()
    # net
    c.set_source_rgba(0.95, 0.95, 1, 0.75 * a); c.set_line_width(max(1, 2.2 * s))
    for i in range(6):
        k = i / 5
        x0 = x - 40 * s + 80 * s * k; x1 = x - 24 * s + 48 * s * k + math.sin(flash * 9 + i) * 6 * s * flash
        c.move_to(x0, y); c.line_to(x1, y + 52 * s); c.stroke()
    c.move_to(x - 32 * s, y + 26 * s); c.line_to(x + 32 * s, y + 26 * s); c.stroke()
    c.set_source_rgba(0.98, 0.4, 0.12, a); c.set_line_width(max(2, 7 * s))
    c.move_to(x - 44 * s, y); c.line_to(x + 44 * s, y); c.stroke()
    c.set_source_rgba(0.6, 0.62, 0.68, a); c.set_line_width(max(1.5, 6 * s))
    c.move_to(x, by - 2); c.line_to(x, by - 40 * s); c.stroke()
    return x, by


def spot(c, x, C, col, a=1.0):
    s = C[0]
    sx, sy = W2S((x, 220), C)
    fx, fy = W2S((x, FLOOR), C)
    g = cairo.LinearGradient(0, sy, 0, fy); g.add_color_stop_rgba(0, *col, 0.20 * a); g.add_color_stop_rgba(1, *col, 0.05 * a)
    c.set_source(g); c.move_to(sx - 25 * s, sy); c.line_to(sx + 25 * s, sy); c.line_to(fx + 230 * s, fy); c.line_to(fx - 230 * s, fy); c.close_path(); c.fill()
    c.save(); c.translate(fx, fy); c.scale(1, 0.16); glow(c, 0, 0, 260 * s, col, 0.35 * a); c.restore()
    c.save(); c.translate(sx, sy); c.scale(1, 0.3); glow(c, 0, 0, 70 * s, col, 0.9 * a); c.restore()


def shooter(c, x, ph, C, col, face=1, sc=1.0, hold=True):
    """stick figure shooting. ph 0..1: 0 to 0.45 dip with the ball at the chest, 0.45 to 0.6 rise and release, then follow through.
    returns hand position (screen) and whether the ball is still held"""
    s = C[0] * sc
    fx, fy = W2S((x, FLOOR), C)
    dip = math.sin(clamp(ph / 0.45) * math.pi) * 16 if ph < 0.45 else -10 * math.sin(clamp((ph - 0.45) / 0.3) * math.pi)
    hip = (fx, fy - 86 * s + dip * s)
    sh = (fx + face * 6 * s, hip[1] - 70 * s)
    up = ease(seg(ph, 0.4, 0.6))
    hx = fx + face * lerp(26, 40, up) * s; hy = lerp(sh[1] + 10 * s, sh[1] - 66 * s, up)
    hands = [(hx - face * 8 * s, hy + 6 * s), (hx, hy)]
    feet = [(fx - 18 * s, fy), (fx + 18 * s, fy)]
    stick(c, hip, sh, hands, feet, s=s, col=col, lbend=(-face, -face))
    held = ph < 0.56
    return (hx, hy - 18 * s), held


def parabola(p0, p1, peak, k):
    x = lerp(p0[0], p1[0], k)
    y = lerp(p0[1], p1[1], k) - 4 * peak * k * (1 - k)
    return x, y


# ---------- close and wide scenes ----------
def gym(c, t, C):
    s = C[0]
    c.set_source_rgb(0.02, 0.025, 0.04); c.paint()
    fy = W2S((0, FLOOR), C)[1]
    g = cairo.LinearGradient(0, fy, 0, 1920); g.add_color_stop_rgb(0, 0.06, 0.07, 0.1); g.add_color_stop_rgb(1, 0.02, 0.02, 0.03)
    c.set_source(g); c.rectangle(0, fy, 1080, 1920 - fy); c.fill()
    c.set_source_rgba(0.5, 0.55, 0.7, 0.25); c.set_line_width(2); c.move_to(0, fy); c.line_to(1080, fy); c.stroke()
    for i in range(36):    # drifting dust
        x = (i * 151 + t * (8 + i % 5)) % 1080; y = 220 + (i * 89 + t * (5 + i % 4)) % 1100
        c.set_source_rgba(0.75, 0.8, 1, 0.10); c.arc(x, y, 1.4 + i % 3, 0, 6.3); c.fill()


def counter(c, x, y, n, col, k=1.0, size=120):
    text(c, "BASKETS MADE", x, y - size * 0.95, 24, (0.7, 0.72, 0.78), k, "bold")
    text(c, str(n), x, y, size, col, k, "anton")


def last_hit(times, t, fly):
    best = 9e9
    for s in times:
        d = t - (s + fly)
        if 0 <= d < best: best = d
    return clamp(1 - best / 0.5) if best < 9e8 else 0.0


def scene_court(c, t):
    C = cam(t); s = C[0]
    gym(c, t, C)
    wide = seg(t, WIDE + 0.4, 15.0)
    spot(c, PT, C, TW, 1.0); spot(c, PE, C, ORANGE, 1.0)
    if t > WIDE:
        spot(c, PC, C, GOLD, ease(seg(t, WIDE + 0.2, WIDE + 1.2)))
        spot(c, HG[0], C, GOLD, 0.6 * ease(seg(t, WIDE + 0.2, WIDE + 1.2)))
    ht = hoop(c, HT, C, TW, 0.85, last_hit(TAL_SHOTS, t, FLY_T) if t < 12.6 else 0.3 * (0.5 + 0.5 * math.sin(t * 9)))
    he = hoop(c, HE, C, (1.0, 0.75, 0.5), 0.8, 0.25 * (0.5 + 0.5 * math.sin(t * 7)) if t > 8.4 else 0)
    hg = None
    if t > WIDE:
        hg = hoop(c, HG, C, GOLD, 0.9, last_hit(GOLD_SHOTS, t, GFLY), ease(seg(t, WIDE + 0.2, WIDE + 1.2)))
    # EGO's floor flood (misses that landed)
    landed = [i for i, s0 in enumerate(EGO_SHOTS) if s0 + 1.25 <= t and not ego_in(i)]
    rnd = np.random.RandomState(4)
    offs = rnd.uniform(-1, 1, 200)
    for j, i in enumerate(landed):
        row = j // 22; col = j % 22
        wx = PE - 40 - col * 21 + offs[j] * 4 + (row % 2) * 10 - 0.0
        if col > 13: wx = PE + 60 + (col - 14) * 21
        wy = FLOOR - 11 - row * 18
        x, y = W2S((wx, wy), C); ball(c, x, y, 11 * s, 1, offs[j] * 3)
    # crate of balls next to EGO
    for i in range(14):
        wx = PE + 70 + (i % 5) * 22 - (i // 5) * 0; wy = FLOOR - 12 - (i // 5) * 20
        x, y = W2S((wx + (i // 5) * 11, wy), C); ball(c, x, y, 11 * s, 1, i)
    # TALENT: calm, one ball at a time
    if t < 12.6:
        cur = max([x for x in TAL_SHOTS if x - 1.0 <= t] or [TAL_SHOTS[0]])
        ph = clamp((t - (cur - 0.65)) / 1.2)
    else:
        ph = ((t - 12.6) / 0.6) % 1
    hand, held = shooter(c, PT, ph, C, TW, 1)
    if held: ball(c, hand[0], hand[1], 12 * s)
    for s0 in TAL_SHOTS if t < 12.6 else [12.6 + 0.6 * i for i in range(12)]:
        k = (t - (s0 + 0.0)) / FLY_T
        if 0 <= k < 1.35:
            p0 = W2S((PT + 40, FLOOR - 200), C); p1 = W2S((HT[0], HT[1] - 6), C)
            if k < 1: x, y = parabola(p0, p1, 260 * s, k)
            else: x, y = p1[0], p1[1] + (k - 1) * 260 * s
            ball(c, x, y, 12 * s, 1, k * 8)
    # EGO: frantic, a new ball every 0.13 s
    eph = (t * 7.7) % 1
    hand, held = shooter(c, PE, 0.45 + 0.2 * eph, C, ORANGE, -1)
    if eph < 0.5: ball(c, hand[0], hand[1], 12 * s)
    for i, s0 in enumerate(EGO_SHOTS):
        k = t - s0
        if k < 0 or k > 1.3: continue
        p0 = W2S((PE - 40, FLOOR - 200), C); board = W2S((HE[0] + 6, HE[1] - 50), C); rim = W2S((HE[0], HE[1] - 6), C)
        if ego_in(i):
            if k < 0.55: x, y = parabola(p0, rim, 140 * s, k / 0.55)
            else: x, y = rim[0], rim[1] + (k - 0.55) * 300 * s
            if k > 0.9: continue
        else:
            if k < 0.45:
                x, y = parabola(p0, board, 120 * s, k / 0.45)
            else:
                j = (k - 0.45) / 0.8
                tx = W2S((PE - 60 - (i * 37) % 300, FLOOR - 12), C)
                x = lerp(board[0], tx[0], j); y = lerp(board[1], tx[1], j * j) - 90 * s * math.sin(j * math.pi) * 0.6
        ball(c, x, y, 12 * s, 1, k * 9)
    # CONSISTENCY far left (only in the wide shot)
    if t > WIDE:
        a = ease(seg(t, WIDE + 0.2, WIDE + 1.0))
        gph = ((t - 13.4) / 0.42) % 1 if t > 13.4 else 0
        c.push_group()
        hand, held = shooter(c, PC, gph, C, GOLD, 1)
        hood(c, W2S((PC, FLOOR), C), s, 1)
        if held: ball(c, hand[0], hand[1], 12 * s)
        c.pop_group_to_source(); c.paint_with_alpha(a)
        for s0 in GOLD_SHOTS:
            k = (t - s0) / GFLY
            if 0 <= k < 1.25:
                p0 = W2S((PC + 40, FLOOR - 200), C); p1 = W2S((HG[0], HG[1] - 6), C)
                if k < 1: x, y = parabola(p0, p1, 1300 * s, k)
                else: x, y = p1[0], p1[1] + (k - 1) * 300 * s
                for d in range(1, 9):   # dotted trail
                    kk = k - d * 0.035
                    if 0 <= kk < 1:
                        tx, ty = parabola(p0, p1, 1300 * s, kk)
                        c.set_source_rgba(*BALL, 0.5 * (1 - d / 9)); c.arc(tx, ty, 4, 0, 6.3); c.fill()
                ball(c, x, y, 13 * s, 1, k * 10)
    # name tags above the boards
    lab_a = 1 - 0.5 * wide
    text(c, "TALENT", ht[0], ht[1] - 18 * s, max(24, 40 * s), TW, lab_a, "bold")
    text(c, "EGO", he[0], he[1] - 18 * s, max(24, 40 * s), ORANGE, lab_a, "bold")
    # counters stay big on screen above each hoop
    sz = lerp(130, 86, wide)
    ty = lerp(470, 560, ease(seg(t, 8.6, 11.6)))
    ty = lerp(ty, 640, wide)
    tx = lerp(ht[0], 290, wide); ex = lerp(he[0], 540, wide)
    tsc = tal_score(t); esc = ego_score(t)
    counter(c, tx, ty, tsc, TW, 1, sz); counter(c, ex, ty, esc, ORANGE, 1, sz)
    if t > WIDE:
        a = ease(seg(t, 15.2, 15.7))
        gx, gy = W2S((PC, FLOOR - 330), C)
        A.font(c, 30, "bold"); w = c.text_extents("CONSISTENCY")[4] + 36
        A.rr(c, gx - w / 2, gy - 34, w, 48, 14); c.set_source_rgba(*GOLD, a); c.fill()
        text(c, "CONSISTENCY", gx, gy, 30, (0.08, 0.06, 0.02), a, "bold")
        if hg:
            gs = gold_score(t)
            counter(c, 790, ty, gs, GOLD, a, sz)
    if t < 2.4:
        a = 1 - seg(t, 2.1, 2.4)
        text(c, "TALENT VS EGO", 540, 285, 80, WHITE, a * ease(seg(t, 0, 0.15)), "anton")
    return C


def hood(c, foot, s, face):
    """a gold hood drawn over the stick head (head sits about 184 units above the feet)"""
    x, y = foot[0] + face * 8 * s, foot[1] - 186 * s
    c.set_source_rgba(0.55, 0.38, 0.05, 1); c.arc(x - face * 4 * s, y + 2 * s, 25 * s, 0, 2 * math.pi); c.fill()
    c.set_source_rgba(*GOLD, 1); c.arc(x + face * 3 * s, y + 2 * s, 17 * s, 0, 2 * math.pi); c.fill()


# ---------- close up on CONSISTENCY ----------
CU_SHOTS = [CUT + 0.1 + 0.55 * i for i in range(14)]


def scene_close(c, t):
    k = t - CUT
    c.set_source_rgb(0.015, 0.018, 0.03); c.paint()
    z = 1.0 + 0.04 * ease(seg(t, CUT, T))
    c.save(); c.translate(540, 1000); c.scale(z, z); c.translate(-540, -1000)
    # back: tiny TALENT and EGO far behind on the left with their floor flood
    C2 = (0.22, 540, 900)
    for i in range(30):
        x, y = W2S((-1200 + (i % 15) * 22 + 1100, 1880 - (i // 15) * 18), C2); ball(c, x, y, 3, 0.55)
    for x0, col in ((150, TW), (300, ORANGE)):
        f = W2S((x0 - 1350 + 1150, 1880), C2)
        c.save(); c.translate(f[0], f[1]); glow(c, 0, -20, 50, col, 0.25); c.restore()
        stick(c, (f[0], f[1] - 19), (f[0], f[1] - 34), [(f[0] + 6, f[1] - 26), (f[0] - 6, f[1] - 26)], [(f[0] - 4, f[1]), (f[0] + 4, f[1])], s=0.22, col=col, a=0.7)
    # spotlight on CONSISTENCY
    g = cairo.LinearGradient(0, 200, 0, 1330); g.add_color_stop_rgba(0, *GOLD, 0.22); g.add_color_stop_rgba(1, *GOLD, 0.06)
    c.set_source(g); c.move_to(510, 200); c.line_to(570, 200); c.line_to(820, 1330); c.line_to(260, 1330); c.close_path(); c.fill()
    c.save(); c.translate(540, 1330); c.scale(1, 0.18); glow(c, 0, 0, 380, GOLD, 0.45); c.restore()
    c.set_source_rgba(0.5, 0.55, 0.7, 0.2); c.set_line_width(2); c.move_to(0, 1330); c.line_to(1080, 1330); c.stroke()
    C = (2.5, 540 + 0, FLOOR - (1330 - 860) / 2.5)
    cur = max([x for x in CU_SHOTS if x - 0.3 <= t] or [CU_SHOTS[0]])
    ph = clamp((t - (cur - 0.3)) / 0.55)
    hand, held = shooter(c, 500, ph, C, GOLD, 1)
    hood(c, W2S((500, FLOOR), C), 2.5, 1)
    if held: ball(c, hand[0], hand[1], 30)
    for s0 in CU_SHOTS:
        kk = t - s0
        if 0 <= kk < 1.0:
            x = hand[0] + 700 * kk + 30; y = 1000 - 1300 * kk + 500 * kk * kk - 80
            ball(c, x, y, 30 * (1 - 0.4 * kk), 1, kk * 9)
    for i in range(10):   # balls raining back far behind (his made shots)
        ph2 = (t * 0.6 + i * 0.137) % 1
        x = 120 + (i * 97) % 840; y = 200 + ph2 * 1100
        ball(c, x, y, 7, 0.35, t * 3 + i)
    c.restore()
    # tag above him
    a = ease(seg(t, CUT + 0.3, CUT + 0.8))
    A.font(c, 34, "bold"); w = c.text_extents("CONSISTENCY")[4] + 40
    A.rr(c, 540 - w / 2, 470, w, 56, 16); c.set_source_rgba(*GOLD, a * (1 - seg(t, 20.6, 21.0))); c.fill()
    text(c, "CONSISTENCY", 540, 510, 34, (0.08, 0.06, 0.02), a * (1 - seg(t, 20.6, 21.0)), "bold")
    # closing lines
    a1 = ease(seg(t, 20.6, 21.0)); a2 = ease(seg(t, 22.0, 22.4))
    text(c, "TALENT BEATS EGO.", 540, 330, 78, WHITE, a1, "anton")
    text(c, "CONSISTENCY", 540, 430, 78, GOLD, a2, "anton")
    text(c, "BEATS TALENT.", 540, 520, 78, WHITE, a2, "anton")
    if k < 0.35:
        c.set_source_rgba(1, 1, 1, 0.7 * (1 - k / 0.35)); c.paint()


def draw(c, t):
    if t < CUT:
        scene_court(c, t)
        if CUT - 0.25 < t:
            c.set_source_rgba(1, 1, 1, 0.7 * seg(t, CUT - 0.25, CUT)); c.paint()
    else:
        scene_close(c, t)


EP = {"seconds": T, "draw": draw, "music": "m04_dark_trap.mp3", "music_vol": 0.45, "mark": "",
      "sfx": [(1.1 + FLY_T, "coin", 0.25), (3.1 + FLY_T, "coin", 0.25), (5.6 + FLY_T, "coin", 0.25), (8.6, "whoosh", 0.18),
              (WIDE + 0.2, "whoosh", 0.25), (CUT - 0.1, "whoosh", 0.3), (20.6, "stomp", 0.25), (22.0, "register", 0.4)]}

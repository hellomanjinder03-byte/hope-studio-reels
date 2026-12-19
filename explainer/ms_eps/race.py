"""Remake of @flowwmindset DfXzZbXuh6U (25 s, 134K likes) "Which mindset are you?": a night stadium race of 4 neon
stick runners with name tags, OBSESSION, DISCIPLINE, EGO, MOTIVATION. 3 2 1. Ego and Motivation sprint off ("LET'S
GOOO!", "CAMERA ON ME.", "EASY.", "WHO'S THE SLOW GUY?", "LOL. SO SLOW."), Discipline keeps "same pace.", Obsession
"faster." then "not enough.". Motivation fades: "I'll go hard tomorrow." "...I'm done." and stops. Ego burns out and
collapses ("NOT LIKE THIS!"). Obsession hurts his leg (red glow) "I'M FINE.", Discipline "just keep going.". Finish:
1ST OBSESSION limping, 2ND DISCIPLINE, fist up.
Our differences: our own stadium (violet stands, gold curb), our colours (Obsession gold, Motivation violet), a straight
3 2 1 count in the sky, Discipline adds "so close.", Obsession "WORTH IT.", closing question WHICH ONE ARE YOU?"""
import math
import numpy as np
import cairocffi as cairo
from ms import stick, glow, label, seg, ease, eout, eob, clamp, lerp, GOLD, WHITE, GREY, text
import arena as A

T = 25.4
HOR = 640; K = 1060; F = 400; B = 20.0; CX = 480
START = 3.6
COL = {"OBSESSION": (1.0, 0.8, 0.2), "DISCIPLINE": (0.3, 0.72, 1.0), "EGO": (1.0, 0.27, 0.35), "MOTIVATION": (0.72, 0.45, 1.0)}
LANE = {"MOTIVATION": -1.5, "EGO": -0.5, "DISCIPLINE": 0.5, "OBSESSION": 1.5}
EGO_DOWN = 15.3; MOT_STOP = 10.6; HURT = 18.4; CROSS = 22.3


def speed(t):
    if t < START: return 0.0
    return 1.2 * ease(seg(t, START, START + 0.6)) * (1 - 0.75 * ease(seg(t, 23.0, 24.5)))


_DT = 1 / 120.0
_DIST = np.cumsum([speed(i * _DT) * _DT for i in range(int(30 / _DT))])


def dist(t):
    return float(_DIST[min(len(_DIST) - 1, max(0, int(t / _DT)))])


def keys(ks, t):
    if t <= ks[0][0]: return ks[0][1]
    for (t0, v0), (t1, v1) in zip(ks, ks[1:]):
        if t0 <= t < t1: return lerp(v0, v1, ease(seg(t, t0, t1)))
    return ks[-1][1]


DZ = {"DISCIPLINE": [(0, 1.8), (99, 1.8)],
      "OBSESSION": [(0, 1.8), (START, 1.8), (6, 2.0), (8, 2.15), (HURT, 2.15), (19.5, 2.05), (99, 2.05)],
      "EGO": [(0, 1.8), (START, 1.8), (5.5, 5.0), (9.5, 5.6), (12, 4.6), (14.5, 2.6), (EGO_DOWN, 2.3)],
      "MOTIVATION": [(0, 1.8), (START, 1.8), (5.0, 4.4), (7.6, 4.8), (9.6, 3.6), (MOT_STOP, 3.0)]}


def dz_of(nm, t):
    if nm == "EGO" and t > EGO_DOWN:
        return 2.3 - (dist(t) - dist(EGO_DOWN))
    if nm == "MOTIVATION" and t > MOT_STOP:
        return 3.0 - (dist(t) - dist(MOT_STOP))
    v = keys(DZ[nm], t)
    if nm == "DISCIPLINE": v += 0.02 * math.sin(t * 1.3)
    return v


ZF = dist(CROSS) + 2.05          # finish line in world units


def proj(X, dz):
    return CX + F * X / dz + B * dz, HOR + K / dz


def background(c, t):
    g = cairo.LinearGradient(0, 0, 0, HOR); g.add_color_stop_rgb(0, 0.02, 0.02, 0.06); g.add_color_stop_rgb(1, 0.09, 0.06, 0.18)
    c.set_source(g); c.rectangle(0, 0, 1080, HOR + 2); c.fill()
    # floodlights with soft beams
    for lx, ly in ((170, 250), (560, 205), (930, 240)):
        c.save()
        gb = cairo.LinearGradient(0, ly, 0, HOR + 200); gb.add_color_stop_rgba(0, 0.85, 0.85, 1, 0.13); gb.add_color_stop_rgba(1, 0.85, 0.85, 1, 0)
        c.set_source(gb); c.move_to(lx - 18, ly); c.line_to(lx + 18, ly); c.line_to(lx + 160, HOR + 200); c.line_to(lx - 160, HOR + 200); c.close_path(); c.fill()
        c.restore()
        for j in range(4):
            c.set_source_rgb(0.92, 0.94, 1); A.rr(c, lx - 30 + j * 16, ly - 8, 12, 10, 2); c.fill()
    # stands: rows of crowd dots with camera flashes
    for row in range(9):
        y = 450 + row * 20
        c.set_source_rgba(0.16, 0.12, 0.28, 1); c.rectangle(0, y - 8, 1080, 18); c.fill()
        for i in range(70):
            x = (i * 15.4 + row * 7) % 1080
            c.set_source_rgba(0.35, 0.32, 0.5, 0.7); c.arc(x, y, 3.2, 0, 6.3); c.fill()
    for i in range(14):
        ph = (t * 1.7 + i * 0.37) % 1
        if ph < 0.12:
            x = (i * 271) % 1080; y = 450 + (i * 53) % 170
            glow(c, x, y, 26, (1, 1, 1), 0.7 * (1 - ph / 0.12))
    for i in range(40):   # drifting dust in the light
        x = (i * 173 + t * (10 + i % 5)) % 1080; y = 220 + (i * 97 + t * (6 + i % 3)) % 420
        c.set_source_rgba(0.8, 0.8, 1, 0.12); c.arc(x, y, 1.5 + i % 3, 0, 6.3); c.fill()


def track(c, t):
    d0 = dist(t)
    zs = [0.55 + 0.05 * i for i in range(10)] + [1.0 + 0.25 * i for i in range(100)]
    edge = [proj(-2.15, z) for z in zs]; edge2 = [proj(2.15, z) for z in zs]
    c.move_to(*edge[0])
    for p in edge[1:]: c.line_to(*p)
    for p in reversed(edge2): c.line_to(*p)
    c.close_path()
    g = cairo.LinearGradient(0, HOR, 0, 1920); g.add_color_stop_rgb(0, 0.05, 0.05, 0.09); g.add_color_stop_rgb(1, 0.1, 0.1, 0.14)
    c.set_source(g); c.fill()
    # grass outside
    c.set_source_rgb(0.03, 0.06, 0.05); c.move_to(*edge[0])
    for p in edge[1:]: c.line_to(*p)
    c.line_to(0, HOR); c.line_to(0, 1920); c.close_path(); c.fill()
    c.move_to(*edge2[0])
    for p in edge2[1:]: c.line_to(*p)
    c.line_to(1080, HOR); c.line_to(1080, 1920); c.close_path(); c.fill()
    for X in (-2.0, -1.0, 0.0, 1.0, 2.0):   # lane lines
        pts = [proj(X, z) for z in zs]
        c.set_source_rgba(0.85, 0.87, 0.95, 0.55); c.set_line_width(3); c.move_to(*pts[0])
        for p in pts[1:]: c.line_to(*p)
        c.stroke()
    # gold curb dashes on the outside edges
    n0 = int(d0 / 0.4)
    for n in range(n0, n0 + 60):
        z = n * 0.4 - d0
        if z < 0.55: continue
        for X in (-2.15, 2.15):
            a = proj(X, z); b = proj(X, z + 0.2)
            c.set_source_rgba(*GOLD, clamp(2.2 - z * 0.12)); c.set_line_width(max(2, 16 / z)); c.move_to(*a); c.line_to(*b); c.stroke()
    # lane dashes in each runner's colour; X marks once a runner is out
    for nm, X in LANE.items():
        col = COL[nm]
        out_z = None
        if nm == "EGO" and t > EGO_DOWN: out_z = dist(EGO_DOWN) + 2.3
        if nm == "MOTIVATION" and t > MOT_STOP: out_z = dist(MOT_STOP) + 3.0
        for n in range(int(d0 / 0.45), int(d0 / 0.45) + 50):
            Z = n * 0.45; z = Z - d0
            if z < 0.6 or z > 18: continue
            al = clamp(1.6 - z * 0.09) * (0.35 + 0.65 * clamp((z - 0.6) / 1.6))
            if out_z is not None and Z > out_z:
                x, y = proj(X, z); r = 28 / z
                c.set_source_rgba(*col, 0.8 * al); c.set_line_width(max(2, 7 / z))
                c.move_to(x - r, y - r * 0.5); c.line_to(x + r, y + r * 0.5); c.move_to(x + r, y - r * 0.5); c.line_to(x - r, y + r * 0.5); c.stroke()
                continue
            a = proj(X, z); b = proj(X, z + 0.16); w = 46 / z
            c.set_source_rgba(*col, 0.85 * al); c.move_to(a[0] - w, a[1]); c.line_to(a[0] + w, a[1]); c.line_to(b[0] + w * z / (z + 0.16), b[1]); c.line_to(b[0] - w * z / (z + 0.16), b[1]); c.close_path(); c.fill()
    # finish line
    zf = ZF - d0
    if 0.5 < zf < 20:
        for i in range(16):
            for r in range(2):
                X0 = -2.15 + i * 4.3 / 16; X1 = X0 + 4.3 / 16
                za, zb = zf + r * 0.06, zf + (r + 1) * 0.06
                pts = [proj(X0, za), proj(X1, za), proj(X1, zb), proj(X0, zb)]
                c.set_source_rgba(*((0.95, 0.95, 0.97) if (i + r) % 2 == 0 else (0.08, 0.08, 0.1)), clamp(2 - zf * 0.1)); c.move_to(*pts[0])
                for p in pts[1:]: c.line_to(*p)
                c.close_path(); c.fill()
        a = proj(-2.15, zf); b = proj(2.15, zf)
        c.set_source_rgba(*GOLD, 0.9 * clamp(2 - zf * 0.1)); c.set_line_width(max(3, 14 / zf)); c.move_to(*a); c.line_to(*b); c.stroke()
        glow(c, (a[0] + b[0]) / 2, a[1], 400 / max(zf, 0.8), GOLD, 0.25)


def runner(c, nm, t):
    dz = dz_of(nm, t)
    if dz < 0.75: return None
    col = COL[nm]; X = LANE[nm]
    gx, gy = proj(X, dz); s = 3.4 / dz
    running = t > START
    hurt = nm == "OBSESSION" and t > HURT
    pace = {"OBSESSION": 11.5, "DISCIPLINE": 10.0, "EGO": 13.0, "MOTIVATION": 12.0}[nm]
    ph = t * pace + {"OBSESSION": 0.0, "DISCIPLINE": 1.3, "EGO": 2.1, "MOTIVATION": 0.7}[nm]
    lift = 34 * s; amp = 1.0
    state = "run" if running else "stand"
    if nm == "MOTIVATION" and t > MOT_STOP - 0.8:
        amp = 1 - seg(t, MOT_STOP - 0.8, MOT_STOP); state = "run" if amp > 0 else "tired"
    if nm == "EGO" and t > EGO_DOWN: state = "down"
    if t > 23.0: amp = 1 - 0.6 * seg(t, 23.0, 24.0)
    glow(c, gx, gy - 90 * s, 120 * s, col, 0.32)
    c.save(); c.translate(gx, gy); c.scale(1, 0.18); c.arc(0, 0, 40 * s, 0, 6.3); c.restore()
    c.set_source_rgba(*col, 0.25); c.fill()
    if state == "down":
        k = ease(seg(t, EGO_DOWN, EGO_DOWN + 0.5))
        hip = (gx, gy - lerp(84, 20, k) * s); sh = (gx + 40 * s * k, hip[1] - lerp(72, 40, k) * s)
        hands = ((gx - 46 * s, gy - lerp(60, 2, k) * s), (gx + 70 * s, gy - lerp(60, 2, k) * s))
        feet = ((gx - 26 * s, gy), (gx + 26 * s, gy))
        cc = col if int(t * 8) % 2 == 0 or t > EGO_DOWN + 1.2 else (1, 0.7, 0.7)
        J = stick(c, hip, sh, hands, feet, s, cc, lbend=(1, -1), abend=(-1, 1))
        return J, gx, gy, s
    if state == "tired":
        k = ease(seg(t, MOT_STOP, MOT_STOP + 0.5))
        hip = (gx, gy - 80 * s); sh = (gx + 4 * s, hip[1] - lerp(72, 52, k) * s)
        hands = ((gx - 22 * s, gy - 46 * s), (gx + 22 * s, gy - 46 * s))
        feet = ((gx - 24 * s, gy), (gx + 24 * s, gy))
        J = stick(c, hip, sh, hands, feet, s, col, lbend=(1, -1), abend=(1, -1))
        return J, gx, gy, s
    if state == "stand":
        bob = math.sin(t * 3 + LANE[nm]) * 2 * s
        hip = (gx, gy - 84 * s + bob); sh = (gx, hip[1] - 72 * s)
        hands = ((gx - 30 * s, hip[1] + 6 * s), (gx + 30 * s, hip[1] + 6 * s))
        if nm == "EGO" and t < 2.4:   # flexing at the line
            hands = ((gx - 50 * s, sh[1] - 30 * s), (gx + 50 * s, sh[1] - 30 * s))
        feet = ((gx - 22 * s, gy), (gx + 22 * s, gy))
        J = stick(c, hip, sh, hands, feet, s, col, lbend=(-1, 1), abend=(1, -1))
        return J, gx, gy, s
    l1 = max(0, math.sin(ph)) * amp; l2 = max(0, -math.sin(ph)) * amp
    if hurt: l1 *= 0.45
    bob = (abs(math.sin(ph)) * 10 * s * amp) + (6 * s * max(0, math.sin(ph)) if hurt else 0)
    hip = (gx + 3 * s * math.sin(ph) * amp, gy - 84 * s + 8 * s - bob)
    sh = (hip[0] - 2 * s * math.sin(ph) * amp, hip[1] - 72 * s)
    feet = ((gx - 16 * s, gy - lift * l1), (gx + 16 * s, gy - lift * l2))
    hands = ((gx - 34 * s, sh[1] + lerp(64, 30, l2) * s), (gx + 34 * s, sh[1] + lerp(64, 30, l1) * s))
    if t > 23.6 and nm == "OBSESSION":   # fist up
        k = ease(seg(t, 23.6, 24.0)); hands = (hands[0], (lerp(hands[1][0], gx + 46 * s, k), lerp(hands[1][1], sh[1] - 70 * s, k)))
    J = stick(c, hip, sh, hands, feet, s, col, lbend=(-1, 1), abend=(1, -1))
    if hurt:
        kx, ky = J["knees"][0]
        pul = 0.6 + 0.4 * math.sin(t * 9)
        glow(c, kx, ky, 46 * s, (1, 0.1, 0.1), 0.85 * pul * ease(seg(t, HURT, HURT + 0.3)))
        c.set_source_rgba(1, 0.2, 0.2, pul); c.arc(kx, ky, 7 * s, 0, 6.3); c.fill()
    return J, gx, gy, s


def tag(c, nm, x, y, t):
    rank = ""
    if nm == "OBSESSION" and t > CROSS: rank = "1ST  "
    if nm == "DISCIPLINE" and t > CROSS + 0.2: rank = "2ND  "
    s = rank + nm
    A.font(c, 19, "bold"); w = c.text_extents(s)[4] + 38
    pop = eob(seg(t, CROSS, CROSS + 0.3)) if rank and t < CROSS + 0.6 else 1
    c.save(); c.translate(x, y); c.scale(pop, pop)
    A.rr(c, -w / 2, -16, w, 30, 9); c.set_source_rgba(0.03, 0.03, 0.06, 0.88); c.fill_preserve()
    c.set_source_rgba(*COL[nm], 0.9); c.set_line_width(2); c.stroke()
    c.set_source_rgb(*COL[nm]); c.arc(-w / 2 + 14, -1, 5, 0, 6.3); c.fill()
    label(c, s, 9, 6, 19, WHITE if not rank else COL[nm])
    c.restore()


LINES = [(3.7, 4.8, "MOTIVATION", "LET'S GOOO!", -1), (4.0, 5.1, "EGO", "CAMERA ON ME.", 1), (5.2, 6.3, "DISCIPLINE", "same pace.", -1),
         (5.4, 6.5, "OBSESSION", "faster.", 0), (6.0, 7.0, "EGO", "EASY.", 1), (7.1, 8.3, "EGO", "WHO'S THE SLOW GUY?", 0),
         (7.6, 8.8, "OBSESSION", "not enough.", 0), (8.4, 9.6, "MOTIVATION", "I'll go hard tomorrow.", -1), (9.7, 10.8, "EGO", "LOL. SO SLOW.", 1),
         (10.0, 11.4, "MOTIVATION", "...I'm done.", -1), (11.2, 12.5, "OBSESSION", "don't stop.", 0), (14.8, 16.4, "EGO", "NOT LIKE THIS!", 0),
         (16.8, 18.0, "DISCIPLINE", "same pace.", 0), (18.6, 19.9, "OBSESSION", "I'M FINE.", 0), (20.2, 21.8, "DISCIPLINE", "just keep going.", -1),
         (22.7, 23.9, "DISCIPLINE", "so close.", -1), (23.6, 25.4, "OBSESSION", "WORTH IT.", 0)]


def TOFF(nm, far):
    if far: return {"MOTIVATION": -50, "EGO": 45}.get(nm, 0)
    return {"DISCIPLINE": -45, "OBSESSION": 40}.get(nm, 0)


def bubble(c, s, x, y, k, red):
    if k <= 0: return
    A.font(c, 27, "bold"); w = c.text_extents(s)[4] + 34
    x = clamp(x, 60 + w / 2, 1020 - w / 2)
    sc = eob(min(1, k)); al = min(1, k * 3)
    c.save(); c.translate(x, y); c.scale(sc, sc)
    A.rr(c, -w / 2, -26, w, 50, 14); c.set_source_rgba(1, 1, 1, al); c.fill()
    text(c, s, 0, 10, 27, (0.9, 0.15, 0.22) if red else (0.08, 0.08, 0.1), al, "bold")
    c.restore()


def draw(c, t):
    z = 1.0 + 0.015 * math.sin(t * 0.7) + 0.02 * ease(seg(t, 23, 25.4))
    shake = 5 * math.sin(t * 50) * (1 - seg(t, EGO_DOWN, EGO_DOWN + 0.4)) if EGO_DOWN < t < EGO_DOWN + 0.4 else 0
    c.save(); c.translate(540 + shake, 960); c.scale(z, z); c.translate(-540, -960)
    background(c, t)
    track(c, t)
    if t < START + 0.3:   # start line
        a = proj(-2.15, 1.8); b = proj(2.15, 1.8)
        c.set_source_rgba(1, 1, 1, 0.9 * (1 - seg(t, START, START + 0.3))); c.set_line_width(8); c.move_to(*a); c.line_to(*b); c.stroke()
    order = sorted(COL, key=lambda n: -dz_of(n, t))
    heads = {}
    for nm in order:
        r = runner(c, nm, t)
        if r: heads[nm] = r
    for nm, (J, gx, gy, s) in heads.items():
        hd = J["head"]
        if nm == "EGO" and t > EGO_DOWN + 1.4: continue
        dzn = dz_of(nm, t)
        if nm == "MOTIVATION" and (t > MOT_STOP + 1.6 or dzn < 1.7): continue
        far = dzn > 2.6
        tag(c, nm, hd[0] + TOFF(nm, far), hd[1] - 30 * s - 22, t)
    for a, b, nm, s, side in LINES:
        if a <= t < b and nm in heads:
            J, gx, gy, sc = heads[nm]; hd = J["head"]
            k = seg(t, a, a + 0.25) * (1 - seg(t, b - 0.2, b))
            bubble(c, s, hd[0] + side * 110 + TOFF(nm, dz_of(nm, t) > 2.6), hd[1] - 30 * sc - 70, k, nm == "EGO")
    if EGO_DOWN < t < EGO_DOWN + 0.5:
        c.set_source_rgba(1, 0.15, 0.2, 0.22 * (1 - seg(t, EGO_DOWN, EGO_DOWN + 0.5))); c.paint()
    if CROSS < t < CROSS + 0.6:
        c.set_source_rgba(1, 0.85, 0.4, 0.1 * (1 - seg(t, CROSS, CROSS + 0.6))); c.paint()
    c.restore()
    # hook, count, closing question
    if t < 2.5:
        a = 1 - seg(t, 2.25, 2.5)
        text(c, "WHICH MINDSET", 540, 330, 92, WHITE, a * ease(seg(t, 0, 0.2)), "anton")
        text(c, "ARE YOU?", 540, 430, 92, GOLD, a * ease(seg(t, 0.25, 0.5)), "anton")
    for i, (at, s) in enumerate(((2.45, "3"), (2.85, "2"), (3.25, "1"))):
        if at <= t < at + 0.42:
            k = seg(t, at, at + 0.42)
            c.save(); c.translate(540, 400); sc = 0.6 + 0.6 * eout(k); c.scale(sc, sc)
            text(c, s, 0, 70, 220, WHITE, 1 - k * k, "anton"); c.restore()
    if 3.65 <= t < 4.3:
        k = seg(t, 3.65, 4.3)
        c.save(); c.translate(540, 400); sc = 0.8 + 0.5 * eout(k); c.scale(sc, sc)
        text(c, "GO!", 0, 60, 180, GOLD, 1 - k, "anton"); c.restore()
    if t > 24.0:
        k = ease(seg(t, 24.0, 24.4))
        A.font(c, 70, "anton"); w = c.text_extents("WHICH ONE ARE YOU?")[4] + 60
        A.rr(c, 540 - w / 2, 270, w, 104, 22); c.set_source_rgba(0.02, 0.02, 0.05, 0.85 * k); c.fill()
        text(c, "WHICH ONE ARE YOU?", 540, 348, 70, GOLD, k, "anton")


EP = {"seconds": T, "draw": draw, "music": "m04_dark_trap.mp3", "music_vol": 0.45, "mark": "",
      "sfx": [(2.45, "coin", 0.25), (2.85, "coin", 0.25), (3.25, "coin", 0.25), (3.65, "whoosh", 0.4), (9.0, "laugh", 0.15),
              (MOT_STOP, "sigh", 0.3), (EGO_DOWN, "stomp", 0.45), (EGO_DOWN + 0.15, "crash", 0.2), (HURT, "crack", 0.25),
              (CROSS, "register", 0.5), (CROSS + 0.2, "coins_pour", 0.2), (24.0, "whoosh", 0.18)]}

"""Remake of @neuronvisuals DeQiTowR0af (11 s, 85,188 shares / 1.51M likes, 38.2M views) DON'T FOLLOW BLINDLY.
Original beats (frame sheet studied 2 Jan 2027, 2 fps): black stage, a long dark ground that ends in a jagged cliff on
the right. A crowd of grey stick figures with RED BLINDFOLDS marches right in several rows (back rows smaller, dimmer);
at the edge they keep stepping off and tumbling down. One figure in the front row stops, pulls his blindfold off (it
drops red on the floor) and turns bright white with a glow. Text: "DON'T FOLLOW BLINDLY." He turns to face the crowd,
braces with his arms out; the next walker bumps into him, then the one behind, a whole chain of blind walkers pushing
in a line. They shove him back to the edge and he falls, glowing, into the dark. Text line 2: "OR YOU'LL PAY THE
CONSEQUENCES." The blind chain keeps walking off the cliff one by one.
Our version (small changes only): a money lure at the edge (a green 100x COIN sign with a rising arrow, the thing
everyone is walking towards), the hero turns GOLD, not white, and the words: "DON'T FOLLOW THE HYPE." / "OR YOU'LL PAY
FOR IT." Same story, same order, same ending. Wordless, 11.5 s."""
import math
from ms import stick, glow, seg, ease, eout, clamp, lerp, GOLD, WHITE, text, rr
from ms_eps.posekit import walkp, standp, mix, P as Pose

T = 11.5
EDGE = 800.0
V = 125.0            # march speed px/s
VS = 78.0            # speed of the pushing chain
FY = 1180.0          # front row feet
RED = (0.88, 0.16, 0.2)
GREEN = (0.3, 0.9, 0.5)
# back rows: feet y, scale, brightness, speed, spacing, phase offset
ROWS = [(960.0, 0.62, 0.30, 112.0, 118.0, 37.0), (1030.0, 0.74, 0.40, 118.0, 135.0, 80.0), (1100.0, 0.86, 0.52, 121.0, 150.0, 15.0)]
FS = 1.05            # front row scale
GAP = 165.0          # front row spacing
HERO = 6             # index in the front row
TS = 2.0             # hero stops
XS = EDGE - 215.0    # where he stops
TB = 3.9             # chain reaches him
G = 2600.0           # gravity px/s^2


def front_nat(i, t):
    return XS - (HERO - i) * GAP + V * (t - TS)


def chain_front(t):
    return XS if t < TB else XS + VS * (t - TB)


def hero_x(t):
    return chain_front(t)


def front_x(i, t):
    """walking x before any fall (monotone in t)"""
    if i == HERO:
        return XS + V * (t - TS) if t < TS else hero_x(t)
    n = front_nat(i, t)
    if i < HERO:
        return min(n, chain_front(t) - 74.0 * (HERO - i) * FS)
    return n


def pushing(i, t):
    if i >= HERO:
        return False
    return front_nat(i, t) > chain_front(t) - 74.0 * (HERO - i) * FS + 0.5


def cross(fx, lo=-6.0, hi=T + 1):
    """time the walker's x reaches the edge"""
    if fx(hi) < EDGE:
        return None
    if fx(lo) >= EDGE:
        return lo
    for _ in range(40):
        m = (lo + hi) / 2
        if fx(m) >= EDGE: hi = m
        else: lo = m
    return hi


def blindfold(c, hd, s, face, a, col=RED):
    r = 19 * s
    c.save(); c.translate(*hd)
    c.set_source_rgba(*col, a); rr(c, -r * 1.05, -r * 0.42, r * 2.1, r * 0.55, r * 0.2); c.fill()
    # knot tails trailing behind
    c.set_line_width(3.2 * s); c.move_to(-face * r, -r * 0.15); c.line_to(-face * (r + 13 * s), r * 0.15); c.stroke()
    c.move_to(-face * r, -r * 0.15); c.line_to(-face * (r + 11 * s), -r * 0.45); c.stroke()
    c.restore()


def fig(c, pose, s, col, a=1.0, face=1):
    lb = (-1, -1) if face > 0 else (1, 1)
    ab = (1, -1) if face > 0 else (-1, 1)
    return stick(c, pose["hip"], pose["sh"], (pose["hL"], pose["hR"]), (pose["fL"], pose["fR"]), s, col, a=a, lbend=lb, abend=ab)


def falling(c, x0, fy, dt, vx, s, col, a, seed, bf=True, glowc=None):
    """tumble off the edge: hip follows a parabola, body spins, limbs flail"""
    x = x0 + vx * dt + 20 * s; y = fy - 84 * s + 0.5 * G * dt * dt
    if y > 2100:
        return
    ang = (1.6 + 0.4 * (seed % 3)) * dt * (1 if seed % 2 else 1.2)
    fl = math.sin(dt * 14 + seed) * 0.5
    def rot(px, py):
        ca, sa = math.cos(ang), math.sin(ang)
        return (x + px * ca - py * sa, y + px * sa + py * ca)
    hip = rot(0, 0); sh = rot(0, -96 * s)
    hL = rot(-60 * s, -140 * s + fl * 40 * s); hR = rot(60 * s, -130 * s - fl * 40 * s)
    fL = rot(-50 * s, 70 * s - fl * 30 * s); fR = rot(55 * s, 75 * s + fl * 30 * s)
    if glowc:
        glow(c, *rot(0, -60 * s), 170 * s, glowc, 0.45)
    J = stick(c, hip, sh, (hL, hR), (fL, fR), s, col, a=a)
    if bf:
        c.save(); c.translate(*J["head"]); c.rotate(ang); blindfold(c, (0, 0), s, 1, a); c.restore()


def walker(c, x, fy, s, col, a, push=False, bf=True):
    ph = x * 0.046
    if push:
        pose = walkp(x, fy, 1, ph * 0.9, s, lean=0.38, swing=0, hands=((52, 8), (66, -4)))
    else:
        pose = walkp(x, fy, 1, ph, s, lean=0.05, swing=20)
    J = fig(c, pose, s, col, a)
    if bf:
        blindfold(c, J["head"], s, 1, a)


def draw_row(c, t, fy, s, br, v, gap, off, idx):
    col = (br, br, br * 1.03)
    n = 14
    for k in range(n):
        x = -260 + ((v * t + k * gap + off) % (n * gap)) - 2 * gap
        # each walker loops; work out whether this one is mid fall
        if x < EDGE:
            if x > -80:
                walker(c, x, fy, s, col, 1.0)
        else:
            dt = (x - EDGE) / v
            falling(c, EDGE, fy, dt, v, s, col, 1.0, k + idx * 5)


def ground(c):
    # top surface (seen from slightly above) and the front face with a jagged cliff edge
    c.set_source_rgb(0.085, 0.085, 0.095)
    c.move_to(-10, 930); c.line_to(EDGE + 40, 930); c.line_to(EDGE + 40, FY + 8); c.line_to(-10, FY + 8); c.close_path(); c.fill()
    for y, a in ((930, 0.12), (FY + 8, 0.35)):
        c.set_source_rgba(0.9, 0.9, 0.95, a); c.set_line_width(2); c.move_to(-10, y); c.line_to(EDGE + 12, y); c.stroke()


def cliff_face(c):
    import cairocffi as cairo
    g = cairo.LinearGradient(0, FY + 8, 0, 1700); g.add_color_stop_rgba(0, 0.11, 0.11, 0.12, 1); g.add_color_stop_rgba(1, 0.02, 0.02, 0.025, 1)
    c.set_source(g)
    jag = [(EDGE + 12, FY + 8), (EDGE - 4, FY + 60), (EDGE + 10, FY + 120), (EDGE - 14, FY + 190), (EDGE + 2, FY + 260), (EDGE - 20, FY + 360), (EDGE - 6, FY + 460), (EDGE - 26, 1750)]
    c.move_to(-10, FY + 8)
    for p in jag: c.line_to(*p)
    c.line_to(-10, 1750); c.close_path(); c.fill()
    c.set_source_rgba(0.9, 0.9, 0.95, 0.25); c.set_line_width(2)
    c.move_to(*jag[0])
    for p in jag[1:]: c.line_to(*p)
    c.stroke()
    # the side of the top surface at the edge
    c.set_source_rgb(0.06, 0.06, 0.07)
    c.move_to(EDGE + 40, 930); c.line_to(EDGE + 12, FY + 8); c.line_to(EDGE + 40, FY + 8); c.close_path(); c.fill()
    c.set_source_rgba(0.9, 0.9, 0.95, 0.25); c.move_to(EDGE + 40, 930); c.line_to(EDGE + 12, FY + 8); c.stroke()


def sign(c, t):
    """the lure at the edge: a post with a green 100x COIN board and a rising arrow"""
    x, y = EDGE + 14, 925
    c.set_source_rgba(0.5, 0.52, 0.58, 1); c.set_line_width(7); c.move_to(x, y); c.line_to(x, y - 190); c.stroke()
    pul = 0.75 + 0.25 * math.sin(t * 5)
    glow(c, x, y - 250, 190, GREEN, 0.22 * pul)
    c.set_source_rgb(0.05, 0.12, 0.08); rr(c, x - 112, y - 322, 224, 132, 16); c.fill_preserve()
    c.set_source_rgba(*GREEN, 0.9); c.set_line_width(4); c.stroke()
    text(c, "100x COIN", x, y - 262, 40, GREEN, 1, "anton")
    # tiny rising chart line with an arrow
    pts = [(-78, -206), (-44, -212), (-10, -208), (26, -222), (64, -236)]
    prog = (t * 0.6) % 1.0
    c.set_line_width(5); c.set_source_rgba(*GREEN, 1); c.set_line_cap(1); c.set_line_join(1)
    c.move_to(x + pts[0][0], y + pts[0][1])
    for p in pts[1:]: c.line_to(x + p[0], y + p[1])
    c.stroke()
    ex, ey = x + pts[-1][0], y + pts[-1][1]
    c.move_to(ex + 8, ey - 6); c.line_to(ex - 14, ey - 4); c.line_to(ex - 2, ey + 14); c.close_path(); c.fill()


def hero(c, t):
    s = FS
    fy = FY
    x = front_x(HERO, t)
    turn = ease(seg(t, 3.0, 3.45))          # looks at the edge, then turns to face the crowd
    gold = ease(seg(t, 2.45, 2.85))
    col = tuple(lerp(w, g, gold) for w, g in zip((0.78, 0.78, 0.8), GOLD))
    # fall
    tf = cross(lambda u: hero_x(u) if u >= TS else -1e9, TB, T + 1)
    if tf is not None and t >= tf:
        falling(c, EDGE, fy, t - tf, VS * 1.6, s, GOLD, 1.0, 2, bf=False, glowc=GOLD)
        return
    if gold > 0:
        glow(c, x, fy - 120, 230, GOLD, 0.35 * gold)
    if t < TS:
        pose = walkp(x, fy, 1, x * 0.046, s, lean=0.05, swing=20); face = 1
    elif t < 2.2:
        pose = mix(walkp(x, fy, 1, XS * 0.046, s, 0.05, 20), standp(x, fy, 1, 0.02, s=s), ease(seg(t, TS, 2.2))); face = 1
    elif t < 3.0:
        # hand up to the head, pull the blindfold off
        k = seg(t, 2.2, 2.55); k2 = seg(t, 2.55, 2.8)
        up = ease(k) * (1 - ease(k2) * 0.6)
        pose = standp(x, fy, 1, 0.02 - 0.08 * ease(k2), hands=((-14, 62), (lerp(14, 22, up) + 30 * ease(k2), lerp(62, -40, up) - 30 * ease(k2))), s=s); face = 1
    elif t < TB - 0.25:
        k = turn
        if k < 0.5:
            pose = standp(x, fy, 1, 0.0, hands=((-14, 62), (14, 62)), s=s); face = 1
        else:
            pose = standp(x, fy, -1, -0.05, hands=((30, 20), (44, 10)), s=s); face = -1
        if t > 3.45:
            # braces, arms out towards the crowd
            kb = ease(seg(t, 3.45, TB - 0.25))
            pose = standp(x, fy, -1, lerp(-0.05, 0.22, kb), hands=((lerp(30, 64, kb), lerp(20, 4, kb)), (lerp(44, 72, kb), lerp(10, -6, kb))), s=s, crouch=14 * kb, spread=lerp(16, 30, kb))
    else:
        # pushed back: leans into the crowd, feet sliding towards the edge
        k = ease(seg(t, TB - 0.25, TB + 0.2))
        strain = 0.26 + 0.04 * math.sin(t * 9)
        pose = standp(x, fy, -1, lerp(0.22, strain, k), hands=((64, 4 + 4 * math.sin(t * 11)), (72, -6)), s=s, crouch=14, spread=30 + 6 * math.sin(x * 0.05))
        face = -1
        # last step: his back foot finds no floor
        if hero_x(t) > EDGE - 60:
            kk = seg(hero_x(t), EDGE - 60, EDGE)
            pose = dict(pose); pose["fL"] = (pose["fL"][0] + 30 * kk, pose["fL"][1] + 40 * kk)
            pose = standp(x, fy, -1, lerp(strain, -0.35, ease(kk)), hands=((lerp(64, 10, kk), lerp(4, -120, kk)), (lerp(72, -20, kk), lerp(-6, -110, kk))), s=s, crouch=14, spread=30)
    J = fig(c, pose, s, col, 1.0, face)
    if t < 2.62:
        lift = ease(seg(t, 2.45, 2.62)) * 18
        blindfold(c, (J["head"][0], J["head"][1] - lift), s, 1, 1.0)
    return pose


def dropped(c, t):
    """the blindfold: pulled off, flutters down, lies red on the floor"""
    if t < 2.62:
        return
    k = seg(t, 2.62, 3.15)
    x0, y0 = XS + 30, FY - 200
    x = lerp(x0, XS + 45, k) + 14 * math.sin(k * 7)
    y = lerp(y0, FY - 4, ease(k))
    c.save(); c.translate(x, y); c.rotate(lerp(0.4, 0.0, k) + 0.5 * math.sin(k * 9) * (1 - k))
    c.set_source_rgba(*RED, 1); rr(c, -22, -5, 44, 10, 4); c.fill()
    c.restore()


def front(c, t):
    col = (0.74, 0.74, 0.77)
    for i in range(HERO - 9, HERO + 4):
        if i == HERO:
            continue
        fx = (lambda u, i=i: front_x(i, u))
        x = fx(t)
        tc = cross(fx, -8, t)
        if tc is not None and x >= EDGE:
            vx = (fx(tc + 0.01) - fx(tc - 0.01)) / 0.02
            falling(c, EDGE, FY, t - tc, max(vx, 60), FS, col, 1.0, i + 11)
            continue
        if x < -90:
            continue
        walker(c, x, FY, FS, col, 1.0, push=pushing(i, t))


def caption(c, t):
    k1 = ease(seg(t, 0.15, 0.6))
    k2 = ease(seg(t, 6.6, 7.1))
    text(c, "DON'T FOLLOW THE HYPE.", 540, 360, 58, WHITE, k1, "anton")
    text(c, "OR YOU'LL PAY FOR IT.", 540, 440, 50, GOLD, k2, "anton")


def draw(c, t):
    zs = 1.17 + 0.04 * ease(t / T)
    c.save(); c.translate(540, 1000); c.scale(zs, zs); c.translate(-650 - 10 * t / T, -1000)
    ground(c)
    for ri, row in enumerate(ROWS):
        draw_row(c, t, *row, ri)
    sign(c, t)
    cliff_face(c)
    dropped(c, t)
    front(c, t)
    hero(c, t)
    c.restore()
    caption(c, t)


EP = {"seconds": T, "draw": draw, "music": "m01_tense_cinematic.mp3", "music_vol": 0.5, "mark": "",
      "sfx": [(i * 0.5, "stomp", 0.025) for i in range(23)] + [(2.6, "whoosh", 0.12), (3.9, "stomp", 0.12), (4.4, "stomp", 0.08),
              (6.7, "whoosh", 0.18), (7.3, "crash", 0.08)]}

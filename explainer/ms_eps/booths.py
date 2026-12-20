"""Remake of @rovo.stories DfuiRPDxd5H (20 s, 110K likes) "Same salary. Who hits $100K first?": a 2x2 grid of spot lit
booths, each a figure, a glass jar and a big balance. SPENDER (orange) climbs fastest while his girlfriend keeps taking
coins from his jar, then she takes it all ($19K, $9K, $0), slaps him and walks over to the INVESTOR. INVESTOR (blue)
starts slow ($0, $1K ...), SAVER (purple) is steady, HUSTLER (red) burns out at $7K (zzz), recovers and races to $95K,
where the camera zooms in and he stalls. Then the camera zooms on the INVESTOR: COMPOUNDING +10%, the jar fills itself,
$54K ... $100K FIRST, the girlfriend with hearts at his side. Pull back: SPENDER $0, INVESTOR $100K, SAVER $42K,
HUSTLER $95K.
Our differences: white stick figures with booth colour ties on our dark stage, no slap (she says BYE! and leaves),
coins pop into the partner's shopping bag, our own end question WHICH ONE ARE YOU?, a small example numbers note."""
import math
import numpy as np
import cairocffi as cairo
from ms import stick, coin, glow, label, seg, ease, eout, eob, clamp, lerp, GOLD, WHITE, GREY, text
import arena as A

T = 20.0
ORANGE = (1.0, 0.6, 0.2); BLUE = (0.35, 0.6, 1.0); PURPLE = (0.7, 0.45, 1.0); RED = (0.95, 0.3, 0.32)
PINK = (1.0, 0.5, 0.72); GREEN = (0.35, 0.92, 0.55)
BOOTHS = {"SPENDER": (300, 380, ORANGE), "INVESTOR": (760, 380, BLUE), "SAVER": (300, 900, PURPLE), "HUSTLER": (760, 900, RED)}
TAKE1, TAKE2, BYE, LEAVE, ARRIVE = 5.4, 6.0, 6.4, 6.9, 7.9
BURN0, BURN1 = 4.9, 7.5
Z_HUS, Z_INV, Z_OUT = 12.0, 14.5, 17.8
HUNDRED = 17.2


def keys(ks, t):
    if t <= ks[0][0]: return ks[0][1]
    for (t0, v0), (t1, v1) in zip(ks, ks[1:]):
        if t0 <= t < t1: return lerp(v0, v1, seg(t, t0, t1))
    return ks[-1][1]


BAL = {
    "SPENDER": [(0, 2000), (0.5, 5000), (1, 8000), (1.5, 11000), (2, 13000), (2.5, 15000), (3, 17000), (3.5, 18000), (4, 19000), (TAKE1, 19000), (TAKE1 + 0.15, 9000), (TAKE2, 9000), (TAKE2 + 0.15, 0)],
    "INVESTOR": [(0, 0), (1.0, 1000), (2.0, 2000), (3.0, 4000), (4.0, 7000), (5.0, 9000), (6.0, 14000), (7.0, 18000), (8.0, 22000), (12.0, 39000), (Z_INV, 51000), (15.2, 55000), (15.8, 65000), (16.3, 76000), (16.8, 90000), (HUNDRED, 100000)],
    "SAVER": [(0, 1000), (12, 27000), (20, 42000)],
    "HUSTLER": [(0, 1000), (BURN0, 7000), (BURN1, 7000), (8.5, 15000), (10, 30000), (11, 53000), (12, 79000), (12.6, 87000), (13.2, 91000), (13.7, 94000), (14.1, 95000)],
}


def bal(nm, t): return keys(BAL[nm], t)


# ---------------------------------------------------------------- pieces
def booth_bg(c, nm, t):
    cx, y0, col = BOOTHS[nm]
    x0 = cx - 220
    g = cairo.LinearGradient(0, y0, 0, y0 + 500); g.add_color_stop_rgb(0, 0.09, 0.1, 0.13); g.add_color_stop_rgb(1, 0.14, 0.15, 0.19)
    c.set_source(g); c.rectangle(x0 + 6, y0, 428, 500); c.fill()
    for x in range(int(x0) + 40, int(x0) + 430, 60):
        c.set_source_rgba(0, 0, 0, 0.2); c.rectangle(x, y0, 3, 440); c.fill()
    fl = 0.92 + 0.08 * math.sin(t * 2.3 + cx)
    g = cairo.LinearGradient(0, y0 + 30, 0, y0 + 440); g.add_color_stop_rgba(0, *col, 0.45 * fl); g.add_color_stop_rgba(1, *col, 0.08)
    c.set_source(g); c.move_to(cx - 20, y0 + 30); c.line_to(cx + 20, y0 + 30); c.line_to(cx + 190, y0 + 440); c.line_to(cx - 190, y0 + 440); c.close_path(); c.fill()
    c.set_source_rgb(0.3, 0.3, 0.34); c.set_line_width(3); c.move_to(cx, y0); c.line_to(cx, y0 + 18); c.stroke()
    c.move_to(cx - 22, y0 + 34); c.line_to(cx - 10, y0 + 18); c.line_to(cx + 10, y0 + 18); c.line_to(cx + 22, y0 + 34); c.close_path(); c.set_source_rgb(0.25, 0.25, 0.3); c.fill()
    glow(c, cx, y0 + 34, 40, (1, 0.9, 0.7), 0.7)
    label(c, nm, cx, y0 + 70, 26, col)
    c.set_source_rgb(0.06, 0.06, 0.08); c.rectangle(x0 + 6, y0 + 440, 428, 60); c.fill()
    glow(c, cx, y0 + 440, 160, col, 0.18)


def jar(c, x, fy, frac, t, glowk=0.0):
    w, h = 116, 190
    if glowk: glow(c, x, fy - h / 2, 220, GOLD, 0.45 * glowk)
    c.save()
    A.rr(c, x - w / 2, fy - h, w, h, 18); c.set_source_rgba(0.75, 0.85, 1, 0.1); c.fill()
    if frac > 0:
        c.save(); A.rr(c, x - w / 2 + 5, fy - h + 5, w - 10, h - 10, 14); c.clip()
        top = fy - 6 - (h - 16) * clamp(frac)
        c.set_source_rgb(0.85, 0.6, 0.12); c.rectangle(x - w / 2, top, w, fy - top); c.fill()
        for yy in np.arange(fy - 10, top, -12):
            c.set_source_rgba(1, 0.85, 0.35, 0.9); c.rectangle(x - w / 2, yy - 3, w, 5); c.fill()
        c.set_source_rgba(1, 0.9, 0.5, 1); c.rectangle(x - w / 2, top, w, 5); c.fill()
        c.restore()
    A.rr(c, x - w / 2, fy - h, w, h, 18); c.set_source_rgba(0.85, 0.92, 1, 0.75); c.set_line_width(4); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.25); c.rectangle(x - w / 2 + 12, fy - h + 20, 8, h - 50); c.fill()
    c.set_source_rgb(0.6, 0.62, 0.68); A.rr(c, x - w / 2 - 6, fy - h - 14, w + 12, 16, 5); c.fill()
    c.restore()


def money_text(v):
    k = int(round(v / 1000))
    return "$0" if k == 0 else f"${k}K"


def balance(c, nm, t, col=WHITE, size=60, pulse=0.0):
    cx, y0, _ = BOOTHS[nm]
    s = money_text(bal(nm, t))
    c.save(); c.translate(cx, y0 + 494); c.scale(1 + pulse, 1 + pulse)
    text(c, s, 0, 0, size, col, 1, "anton"); c.restore()


def person(c, x, fy, t, col, face=1, hands=None, lean=0.04, mode="stand", ph=0.0, s=1.05, tie=None):
    if mode == "walk":
        p = t * 9 + ph
        feet = ((x + 24 * s * math.sin(p), fy - 12 * max(0, math.cos(p))), (x - 24 * s * math.sin(p), fy - 12 * max(0, -math.cos(p))))
        hip = (x, fy - 84 * s + abs(math.sin(p)) * 4)
    elif mode == "slump":
        hip = (x, fy - 40); feet = ((x + face * 70, fy), (x + face * 80, fy))
    else:
        feet = ((x - 16, fy), (x + 16, fy)); hip = (x, fy - 84 * s)
    sh = (hip[0] + face * math.sin(lean) * 96 * s, hip[1] - math.cos(lean) * 96 * s)
    if hands is None:
        sw = math.sin(t * 9 + ph) * 18 if mode == "walk" else 0
        hands = ((-14 + sw, 62), (14 - sw, 62))
    hs = tuple((sh[0] + face * dx, sh[1] + dy) for dx, dy in hands)
    if mode == "slump":
        lb = (1, 1) if face > 0 else (-1, -1)
    else:
        lb = (-1, -1) if face > 0 else (1, 1)
    J = stick(c, hip, sh, hs, feet, s, col, lbend=lb, abend=(1, -1) if face > 0 else (-1, 1))
    if tie:
        shx, shy = J["sh"]; hx, hy = J["hip"]
        c.set_source_rgb(*tie); c.move_to(shx - 6, shy + 6); c.line_to(shx + 6, shy + 6)
        c.line_to(lerp(shx, hx, 0.5) + 3, lerp(shy, hy, 0.5)); c.line_to(lerp(shx, hx, 0.5) - 3, lerp(shy, hy, 0.5)); c.close_path(); c.fill()
    return J


def drop_cycle(t, period, start=0.0, stop=99.0):
    """0..1 phase of a coin drop arm swing, or None"""
    if t < start or t > stop: return None
    return ((t - start) % period) / period


def saver_arm(ph):
    if ph is None: return ((-14, 62), (20, 60))
    k = math.sin(math.pi * clamp(ph / 0.6))
    return ((-14, 62), (lerp(20, 100, k), lerp(60, -40, k)))


def falling_coin(c, ph, x, top, fy_fill, t):
    if ph is None or ph < 0.5: return
    k = (ph - 0.5) / 0.5
    coin(c, x, lerp(top, fy_fill, k * k), 11, 1 - 0.3 * k, t * 12)


def bubble(c, s, x, y, k, size=28, fg=(0.08, 0.08, 0.1), bg=(1, 1, 1)):
    if k <= 0: return
    sc = eob(min(1, k)); al = min(1, k * 3)
    c.save(); c.translate(x, y); c.scale(sc, sc)
    A.font(c, size, "bold"); w = c.text_extents(s)[4] + 30
    A.rr(c, -w / 2, -size * 0.95, w, size * 1.75, 14); c.set_source_rgba(*bg, al); c.fill()
    c.move_to(-8, size * 0.78); c.line_to(8, size * 0.78); c.line_to(0, size * 1.3); c.fill()
    text(c, s, 0, size * 0.36, size, fg, al, "bold")
    c.restore()


def heart(c, x, y, r, a):
    c.save(); c.translate(x, y); c.scale(r / 10, r / 10)
    c.move_to(0, 4); c.curve_to(-12, -4, -6, -14, 0, -7); c.curve_to(6, -14, 12, -4, 0, 4); c.close_path()
    c.set_source_rgba(1, 0.35, 0.55, a); c.fill(); c.restore()


# ---------------------------------------------------------------- booth contents
def spender(c, t):
    cx, y0, col = BOOTHS["SPENDER"]; fy = y0 + 440; jx = cx + 100
    v = bal("SPENDER", t); jar(c, jx, fy, v / 100000, t)
    sad = ease(seg(t, TAKE2, TAKE2 + 0.6))
    ph = drop_cycle(t, 0.5, 0, TAKE1 - 0.2)
    hands = saver_arm(ph) if ph is not None else ((-10, 64), (10 + 30 * (1 - sad), 64 - 40 * (1 - sad)))
    J = person(c, cx - 10, fy, t, WHITE, 1, hands, 0.06 + 0.3 * sad, tie=ORANGE)
    falling_coin(c, ph, jx, fy - 210, fy - 20 - 160 * v / 100000, t)
    # partner
    if t < LEAVE:
        px = cx - 120; face = 1
        grab = drop_cycle(t, 0.5, 0.25, TAKE2 + 0.3)
        if grab is not None:
            k = math.sin(math.pi * grab); ph_h = ((-10, 60), (lerp(20, 250, k), lerp(55, -30, k)))
        else:
            ph_h = ((-10, 60), (20, 55))
        if t > BYE - 0.1: face = -1; ph_h = ((-10, 60), (24, 40))
        pj = partner(c, px, fy, t, face, ph_h, "stand")
        if grab is not None and grab > 0.5:   # coin flies from his jar into her bag
            k = (grab - 0.5) / 0.5
            coin(c, lerp(jx, px - 30, k), lerp(fy - 200, fy - 90, k) - 60 * math.sin(math.pi * k), 11, 1, t * 10)
        for tt, s in ((TAKE1, "-$10K"), (TAKE2, "-$9K")):
            if tt < t < tt + 1.0:
                k = seg(t, tt, tt + 1.0)
                text(c, s, jx + 30, fy - 230 - 60 * k, 40, RED, 1 - k * k, "anton")
        if t > BYE:
            bubble(c, "BYE!", pj["head"][0] - 10, pj["head"][1] - 70, seg(t, BYE, BYE + 0.3))
    if sad > 0.5:   # little rain cloud of regret
        hd = J["head"]
        c.set_source_rgba(0.5, 0.52, 0.6, 0.9);
        for dx, r in ((-20, 18), (0, 24), (22, 18)): c.arc(hd[0] + dx, hd[1] - 70, r, 0, 6.3); c.fill()
        for j in range(4):
            ph2 = (t * 2 + j / 4) % 1
            c.set_source_rgba(0.5, 0.7, 1, 0.8 * (1 - ph2)); c.rectangle(hd[0] - 24 + j * 16, hd[1] - 50 + ph2 * 40, 3, 10); c.fill()
    col_v = RED if TAKE1 < t else WHITE
    balance(c, "SPENDER", t, col_v, pulse=0.12 * (1 - seg(t, TAKE1, TAKE1 + 0.3)) if TAKE1 < t < TAKE1 + 0.3 or TAKE2 < t < TAKE2 + 0.3 else 0)


def partner(c, x, fy, t, face, hands, mode, ph=0.0):
    J = person(c, x, fy, t, PINK, face, hands, 0.03, mode, ph, s=1.0)
    sh, hip = J["sh"], J["hip"]
    c.set_source_rgba(*PINK, 1); c.move_to(hip[0] - 34, hip[1] + 26); c.line_to(hip[0] + 34, hip[1] + 26); c.line_to(sh[0] + 10, sh[1] + 40); c.line_to(sh[0] - 10, sh[1] + 40); c.close_path(); c.fill()
    hd = J["head"]
    c.set_source_rgb(0.95, 0.2, 0.4); c.move_to(hd[0], hd[1] - 18); c.line_to(hd[0] - 18, hd[1] - 30); c.line_to(hd[0] - 18, hd[1] - 8); c.close_path(); c.fill()
    c.move_to(hd[0], hd[1] - 18); c.line_to(hd[0] + 18, hd[1] - 30); c.line_to(hd[0] + 18, hd[1] - 8); c.close_path(); c.fill()
    bx, by = J["hands"][0]   # shopping bag
    for i, bc in enumerate(((0.3, 0.75, 1), (1, 0.8, 0.2))):
        c.set_source_rgb(*bc); c.rectangle(bx - 30 + i * 22, by, 26, 32); c.fill()
    return J


def investor(c, t):
    cx, y0, col = BOOTHS["INVESTOR"]; fy = y0 + 440; jx = cx + 100
    v = bal("INVESTOR", t)
    g100 = ease(seg(t, HUNDRED, HUNDRED + 0.4))
    jar(c, jx, fy, v / 100000, t, g100)
    comp = Z_INV + 0.2 < t < HUNDRED
    ph = None if comp or t > HUNDRED else drop_cycle(t, 1.0, 0.3)
    hands = saver_arm(ph) if not g100 else ((-30, -40), (30, -46))
    J = person(c, cx - 70, fy, t, WHITE, 1, hands, 0.04, tie=BLUE)
    falling_coin(c, ph, jx, fy - 210, fy - 20 - 160 * v / 100000, t)
    if comp:   # coins jump in by themselves
        for j in range(4):
            p = (t * 1.6 + j / 4) % 1
            coin(c, jx - 30 + j * 20, fy - 330 + p * (150 - 160 * v / 100000 + 160), 10, 1 - p * 0.5, t * 10 + j)
        bubble(c, "COMPOUNDING", J["head"][0] + 30, J["head"][1] - 74, seg(t, Z_INV + 0.2, Z_INV + 0.5), 22, WHITE, (0.12, 0.25, 0.55))
        for j in range(1):
            p = (t * 1.2) % 1
            text(c, "+10%", jx + 70, fy - 220 - 60 * p, 30, GREEN, 1 - p, "anton")
    if t > HUNDRED:
        for j in range(14):   # gold burst
            p = (t - HUNDRED) * 0.9 + j * 0.07
            p = p % 1
            a = -math.pi / 2 + (j / 13 - 0.5) * 2.6
            coin(c, jx + math.cos(a) * 150 * p, fy - 200 + math.sin(a) * 120 * p + 200 * p * p, 9, 1 - p, t * 6 + j)
    # partner arrives
    if t > LEAVE:
        if t < ARRIVE:
            k = seg(t, LEAVE, ARRIVE)
            x = lerp(BOOTHS["SPENDER"][0] - 120, cx - 160, ease(k))
            partner(c, x, fy, t, 1, None, "walk")
        else:
            pj = partner(c, cx - 150, fy, t, 1, ((-10, 60), (40, 30)), "stand")
            for j in range(3):
                p = (t * 0.7 + j / 3) % 1
                heart(c, pj["head"][0] + 10 + 30 * math.sin(p * 6 + j), pj["head"][1] - 40 - 90 * p, 14, 1 - p)
    col_v = GOLD if t > HUNDRED else WHITE
    balance(c, "INVESTOR", t, col_v, 60 + 12 * g100, 0.15 * math.sin(math.pi * seg(t, HUNDRED, HUNDRED + 0.4)))
    if t > HUNDRED + 0.2:
        a = ease(seg(t, HUNDRED + 0.2, HUNDRED + 0.5))
        A.font(c, 22, "bold"); w = c.text_extents("FIRST")[4] + 26
        A.rr(c, jx - w / 2, fy - 262, w, 36, 10); c.set_source_rgba(*GOLD, a); c.fill()
        label(c, "FIRST", jx, fy - 236, 22, (0.1, 0.08, 0.02), a)


def saver(c, t):
    cx, y0, col = BOOTHS["SAVER"]; fy = y0 + 440; jx = cx + 100
    v = bal("SAVER", t); jar(c, jx, fy, v / 100000, t)
    ph = drop_cycle(t, 0.7, 0.1)
    person(c, cx - 70, fy, t, WHITE, 1, saver_arm(ph), 0.04, tie=PURPLE)
    falling_coin(c, ph, jx, fy - 210, fy - 20 - 160 * v / 100000, t)
    balance(c, "SAVER", t)


def hustler(c, t):
    cx, y0, col = BOOTHS["HUSTLER"]; fy = y0 + 440; jx = cx + 100
    v = bal("HUSTLER", t); jar(c, jx, fy, v / 100000, t)
    burn = BURN0 < t < BURN1
    stall = t > 14.1
    if burn or stall:
        k = ease(seg(t, BURN0, BURN0 + 0.4)) if burn else ease(seg(t, 14.1, 14.6))
        J = person(c, cx - 70, fy, t, WHITE, 1, ((30, 70), (40, 72)), 0.2 + 0.5 * k, "slump" if k > 0.5 else "stand", tie=RED)
        hd = J["head"]
        for j in range(3):
            p = (t * 0.8 + j / 3) % 1
            text(c, "z", hd[0] + 20 + p * 40, hd[1] - 30 - p * 60, 24 + 12 * p, WHITE, (1 - p) * 0.9, "anton")
        bubble(c, "BURNOUT", hd[0] - 10, hd[1] - 80, seg(t, BURN0 + 0.2, BURN0 + 0.5) if burn else (seg(t, 14.3, 14.6) if t < Z_INV - 0.3 or t > Z_OUT else 0), 22, WHITE, (0.55, 0.12, 0.14))
    else:
        fast = t > BURN1
        ph = drop_cycle(t, 0.3 if fast else 0.5, 0)
        J = person(c, cx - 70, fy, t, WHITE, 1, saver_arm(ph), 0.1 + 0.05 * math.sin(t * 20), tie=RED)
        falling_coin(c, ph, jx, fy - 210, fy - 20 - 160 * v / 100000, t)
        if fast:   # sweat
            hd = J["head"]
            for j in range(2):
                p = (t * 2 + j / 2) % 1
                c.set_source_rgba(0.6, 0.85, 1, 0.9 * (1 - p)); c.arc(hd[0] - 22 - j * 8, hd[1] - 6 + p * 40, 4, 0, 6.3); c.fill()
            glow(c, cx - 70, fy - 120, 140, RED, 0.12 + 0.06 * math.sin(t * 12))
    balance(c, "HUSTLER", t, (1, 0.8, 0.78) if t > 8 else WHITE)


# ---------------------------------------------------------------- camera + compose
def camera(t):
    grid = (540, 900, 1.0 + 0.02 * ease(seg(t, 0, Z_HUS)))
    hus = (760 - 20, 1150, 1.75)
    inv = (760 - 30, 630, 1.75)
    if t < Z_HUS - 0.4: return grid
    if t < Z_HUS + 0.3: a, b, k = grid, hus, ease(seg(t, Z_HUS - 0.4, Z_HUS + 0.3))
    elif t < Z_INV - 0.3: a, b, k = hus, hus, 0
    elif t < Z_INV + 0.3: a, b, k = hus, inv, ease(seg(t, Z_INV - 0.3, Z_INV + 0.3))
    elif t < Z_OUT: a, b, k = inv, inv, 0
    else: a, b, k = inv, (540, 900, 1.0), ease(seg(t, Z_OUT, Z_OUT + 0.7))
    (ax, ay, az), (bx, by, bz) = a, b
    cx, cy, z = lerp(ax, bx, k), lerp(ay, by, k), lerp(az, bz, k)
    if b == a and t > Z_HUS: z += 0.04 * seg(t, Z_HUS, Z_OUT)
    return cx, cy, z


def draw(c, t):
    c.set_source_rgb(0.05, 0.05, 0.07); c.paint()
    cx, cy, z = camera(t)
    c.save(); c.translate(540, 900); c.scale(z, z); c.translate(-cx, -cy)
    c.set_source_rgb(0.03, 0.03, 0.04); c.rectangle(-200, 360, 1500, 1060); c.fill()
    for nm in BOOTHS: booth_bg(c, nm, t)
    saver(c, t); hustler(c, t); investor(c, t); spender(c, t)
    c.restore()
    zoomed = Z_HUS < t < Z_OUT + 0.3
    a = 1 - ease(seg(t, Z_HUS - 0.4, Z_HUS)) if t < Z_OUT else ease(seg(t, Z_OUT + 0.4, Z_OUT + 0.8))
    if a > 0:
        if t < Z_OUT:
            text(c, "SAME SALARY.", 540, 260, 54, WHITE, a, "anton")
            text(c, "WHO HITS $100K FIRST?", 540, 328, 54, GOLD, a, "anton")
        else:
            text(c, "WHICH ONE ARE YOU?", 540, 290, 64, WHITE, a, "anton")
            label(c, "Example numbers. Not financial advice.", 540, 344, 20, GREY, a)


def _sfx():
    s = [(0.3 + 1.0 * i, "coin", 0.06) for i in range(5)]
    s += [(TAKE1, "coins_pour", 0.22), (TAKE2, "coins_pour", 0.22), (BYE, "whoosh", 0.12), (BURN0 + 0.2, "sigh", 0.2),
          (BURN1, "stomp", 0.12), (Z_HUS - 0.3, "whoosh", 0.25), (14.1, "sigh", 0.2), (Z_INV - 0.2, "whoosh", 0.25),
          (15.0, "coin", 0.12), (15.6, "coin", 0.12), (16.2, "coin", 0.14), (16.7, "coin", 0.15),
          (HUNDRED, "register", 0.3), (HUNDRED + 0.05, "coins_pour", 0.3), (Z_OUT, "whoosh", 0.2)]
    return s


EP = {"seconds": T, "draw": draw, "music": "m03_upbeat_tech.mp3", "music_vol": 0.42, "mark": "", "sfx": _sfx()}

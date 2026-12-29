"""Remake of @neuronvisuals DeXG5cpxVwj (13.3 s, 113K shares, 1.52M likes, 52M views) OVERTHINKER VS DOER.
Original beats (frame sheet studied 30 Dec): black night, two lattice diving towers with long boards (red tips) that
face each other over dark water with soft reflections, small name tags OVERTHINKER (left board) and DOER (right board).
DOER jumps at once: a flat ugly belly flop, big white splash; swims to his tower, climbs the ladder, walks out, bounces
and jumps again (a pike, better, smaller splash); climbs again, arms up, a tuck somersault and a clean head first entry
with only a ripple; then he treads water looking up at the other board. OVERTHINKER never leaves his board: looks down,
hands to his face, scratches his head, bends his knees and swings his arms as if to go, steps back, steps forward again.
Fades out with him still up there.
Our version (small changes only): tags WAITING FOR THE RIGHT TIME and JUST STARTED, a YEAR tag in the middle, a JUMPS
and a SAVED counter under each side (gold grows with every jump), gold tips instead of red, and our twist from the topic
row: every time the waiter steps back, his tower grows and the edge gets higher; last beat he looks down from the
clouds while the doer waves COME ON IN. Example numbers. Wordless, 14 s."""
import math
import numpy as np
import cairocffi as cairo
from ms import stick, glow, seg, ease, eout, eob, clamp, lerp, GOLD, WHITE, text
import arena as A

T = 14.0
WY = 1250.0                     # water line
DB = 860.0                      # doer board height
DTIP, DTX = 655.0, 885.0        # doer board tip x, tower centre x
WTIP, WTX = 310.0, 112.0        # waiter board tip x, tower centre x
FIG_W = (0.78, 0.8, 0.86)       # waiter: a little greyer
INK = (0.05, 0.05, 0.07)
RISES = [(2.2, 2.8), (5.6, 6.2), (8.7, 9.3), (11.3, 12.0)]
LEVELS = [860.0, 790.0, 715.0, 640.0, 560.0]
S = 1.3                         # figure scale
H84 = 84 * S
SPLASH = [(1.45, 630.0, 1.0), (6.25, 635.0, 0.55), (10.95, 625.0, 0.18)]
SAVED = ["$0", "$600", "$2,100", "$4,800"]


def wboard(t):
    y = LEVELS[0]
    for i, (a, b) in enumerate(RISES):
        y = lerp(y, LEVELS[i + 1], eob(seg(t, a, b)) if t >= a else 0) if t >= a else y
    return y


def rot(p, a):
    ca, sa = math.cos(a), math.sin(a)
    return (p[0] * ca - p[1] * sa, p[0] * sa + p[1] * ca)


def body(c, hip, ang, loc, col=WHITE, s=S, face=-1, a=1.0):
    """loc: local pose (hip at 0,0, up = -y, forward = face). Rotated by ang about the hip."""
    def w(p):
        q = rot((p[0] * face, p[1]), ang)
        return (hip[0] + q[0] * s, hip[1] + q[1] * s)
    lb = (1, 1) if face < 0 else (-1, -1)
    ab = (-1, 1) if face < 0 else (1, -1)
    return stick(c, w((0, 0)), w(loc["sh"]), (w(loc["hL"]), w(loc["hR"])), (w(loc["fL"]), w(loc["fR"])), s, col, a=a,
                 lbend=lb, abend=ab)


def L(sh, hL, hR, fL, fR):
    return {"sh": sh, "hL": hL, "hR": hR, "fL": fL, "fR": fR}


STAND = L((0, -96), (-12, -36), (14, -36), (-14, 84), (14, 84))
CROUCH = L((14, -86), (-30, -10), (-20, -8), (-22, 60), (12, 62))
ARMSUP = L((0, -96), (8, -176), (-6, -178), (-4, 84), (4, 84))
FLOP = L((0, -96), (-62, -120), (60, -128), (-30, 80), (26, 82))      # spread eagle
PIKE = L((0, -96), (6, -170), (-4, -170), (60, 60), (64, 58))
TUCK = L((20, -80), (44, -10), (50, -2), (40, 30), (50, 36))
STREAM = L((0, -96), (2, -178), (-2, -178), (-2, 86), (2, 86))


def mixL(a, b, k):
    return {n: (lerp(a[n][0], b[n][0], k), lerp(a[n][1], b[n][1], k)) for n in a}


# ---------------------------------------------------------------- scenery
def stars(c, t):
    rnd = np.random.RandomState(4)
    for _ in range(46):
        x, y, r = rnd.uniform(40, 1040), rnd.uniform(200, 1100), rnd.uniform(1, 2.4)
        c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.18 + 0.12 * math.sin(t * 1.5 + x)); c.fill()


def tower(c, cx, top, a=1.0, refl=False):
    w = 46
    c.set_line_width(5); c.set_source_rgba(0.62, 0.64, 0.7, a)
    for x in (cx - w, cx + w):
        c.move_to(x, top); c.line_to(x, WY); c.stroke()
    c.set_line_width(2.5); c.set_source_rgba(0.62, 0.64, 0.7, 0.75 * a)
    y = top + 10; k = 0
    while y < WY - 50:
        c.move_to(cx - w, y); c.line_to(cx + w, y); c.stroke()
        c.move_to(cx - w if k % 2 == 0 else cx + w, y); c.line_to(cx + w if k % 2 == 0 else cx - w, y + 60); c.stroke()
        y += 60; k += 1
    # rail at the top
    c.set_line_width(3); c.set_source_rgba(0.7, 0.72, 0.78, a)
    c.move_to(cx - w, top); c.line_to(cx - w, top - 60); c.line_to(cx + w, top - 60); c.line_to(cx + w, top); c.stroke()
    for x in (cx - w / 3, cx + w / 3):
        c.move_to(x, top); c.line_to(x, top - 60); c.stroke()


def ladder(c, x, top):
    c.set_source_rgba(0.55, 0.57, 0.63, 1); c.set_line_width(3)
    for xx in (x - 14, x + 14):
        c.move_to(xx, top); c.line_to(xx, WY + 10); c.stroke()
    y = top + 20
    while y < WY:
        c.move_to(x - 14, y); c.line_to(x + 14, y); c.stroke(); y += 34


def board(c, x0, x1, y, flex=0.0):
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_source_rgba(0.82, 0.84, 0.88, 1); c.set_line_width(9)
    tipx = x1 if abs(x1 - x0) else x1
    c.move_to(x0, y); c.curve_to(lerp(x0, x1, 0.5), y, lerp(x0, x1, 0.8), y + flex * 0.4, x1, y + flex); c.stroke()
    d = 1 if x1 > x0 else -1
    c.set_source_rgba(*GOLD, 1); c.move_to(x1 - d * 22, y + flex * 0.9); c.line_to(x1, y + flex); c.stroke()


def water(c, t):
    g = cairo.LinearGradient(0, WY, 0, 1920)
    g.add_color_stop_rgba(0, 0.04, 0.07, 0.12, 0.78); g.add_color_stop_rgba(1, 0.02, 0.03, 0.05, 1)
    c.set_source(g); c.rectangle(0, WY, 1080, 1920 - WY); c.fill()
    c.set_line_width(2)
    for i in range(14):
        y = WY + 10 + i * 18
        off = (t * (30 + i * 4) + i * 77) % 220
        c.set_source_rgba(0.7, 0.75, 0.85, 0.10 - i * 0.005)
        x = -off
        while x < 1080:
            c.move_to(x, y); c.line_to(x + 90, y); c.stroke(); x += 220
    c.set_source_rgba(0.85, 0.88, 0.95, 0.7); c.set_line_width(2.5); c.move_to(0, WY); c.line_to(1080, WY); c.stroke()


def reflect(c, t, fn):
    """mirror whatever fn draws about the water line, faint and wobbly"""
    c.save(); c.rectangle(0, WY, 1080, 260); c.clip()
    c.translate(0, 2 * WY); c.scale(1, -1)
    c.push_group(); fn(c); c.pop_group_to_source(); c.paint_with_alpha(0.16)
    c.restore()


def splash(c, t, t0, x, big):
    k = seg(t, t0, t0 + 1.1)
    if not 0 < k < 1:
        return
    rnd = np.random.RandomState(int(t0 * 10))
    n = int(14 + 40 * big)
    for i in range(n):
        ang = rnd.uniform(-math.pi * 0.95, -math.pi * 0.05); sp = rnd.uniform(160, 520) * (0.4 + big)
        tt = k * 1.1
        px = x + math.cos(ang) * sp * tt * 0.8; py = WY + math.sin(ang) * sp * tt + 700 * tt * tt
        if py > WY + 4:
            continue
        c.arc(px, py, rnd.uniform(2, 5) * (0.6 + big * 0.6), 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.9 * (1 - k)); c.fill()
    # ripple rings
    for j in range(3):
        r = (40 + 260 * big) * eout(seg(k, j * 0.12, 1))
        c.save(); c.translate(x, WY + 6); c.scale(1, 0.18)
        c.arc(0, 0, max(1, r), 0, 2 * math.pi); c.restore()
        c.set_source_rgba(0.85, 0.9, 1, 0.5 * (1 - k)); c.set_line_width(2.5); c.stroke()


# ---------------------------------------------------------------- the doer
J1, J2, J3 = 0.55, 5.35, 10.05            # launch times
SW = [(1.6, 3.0), (6.4, 7.7)]             # swims
CL = [(3.0, 4.4), (7.7, 9.0)]             # climbs
WK = [(4.4, 5.0), (9.0, 9.5)]             # walk out to the tip
LADX = DTX - 62


def flight(t, t0, t1, x1, ang_fn, pose_fn):
    k = seg(t, t0, t1)
    x = lerp(DTIP - 10, x1, ease(k))
    y = (DB - H84) + (WY + 50 - (DB - H84)) * k * k - 300 * math.sin(math.pi * k) * (1 - k) * 0.9
    return (x, y), ang_fn(k), pose_fn(k)


def doer(c, t):
    """returns the hip (for the bubble at the end)"""
    tipflex = 0.0
    # 1: belly flop
    if t < J1:
        k = seg(t, 0.15, J1)
        loc = mixL(STAND, CROUCH, math.sin(math.pi * k)); hip = (DTIP - 10, DB - H84 + 14 * math.sin(math.pi * k))
        tipflex = 16 * math.sin(math.pi * k)
        return body(c, hip, 0, loc), tipflex
    if t < SPLASH[0][0]:
        hip, ang, loc = flight(t, J1, SPLASH[0][0], 630, lambda k: lerp(0, -1.45, eout(k)), lambda k: mixL(ARMSUP, FLOP, eout(k)))
        return body(c, hip, ang, loc), 0
    # swims and climbs share the same moves
    for (s0, s1), (c0, c1), (w0, w1), x0 in zip(SW, CL, WK, (630, 635)):
        if s0 - 0.2 <= t < s1:
            k = ease(seg(t, s0, s1)); x = lerp(x0, LADX - 18, k)
            ph = t * 7
            hip = (x, WY + 30 + 4 * math.sin(ph * 0.5))
            loc = L((-8, -96), (-40 + 30 * math.sin(ph), -150 + 40 * math.cos(ph)), (-40 - 30 * math.sin(ph), -150 - 40 * math.cos(ph)), (-14, 84), (14, 84))
            body(c, hip, 1.25, loc, face=-1)
            return None, 0
        if c0 <= t < c1:
            k = seg(t, c0, c1); y = lerp(WY + 20, DB - H84, ease(k))
            ph = k * 12
            hip = (LADX - 4, y)
            loc = L((4, -96), (14, -150 + 16 * math.sin(ph)), (14, -150 - 16 * math.sin(ph)), (10, 40 + 20 * math.sin(ph)), (10, 40 - 20 * math.sin(ph)))
            return body(c, hip, 0, loc, face=1), 0
        if w0 <= t < w1 + 0.01:
            k = ease(seg(t, w0, w1)); x = lerp(LADX + 10, DTIP - 10, k)
            ph = t * 11
            loc = L((-6, -96), (-12 - 12 * math.sin(ph), -36), (12 + 12 * math.sin(ph), -36), (-20 * math.sin(ph), 84), (20 * math.sin(ph), 84))
            return body(c, (x, DB - H84 - abs(math.sin(ph)) * 3), 0, loc), 0
    # 2: pike, better
    if t < J2:
        k = seg(t, 5.0, J2)
        loc = mixL(ARMSUP, CROUCH, math.sin(math.pi * k)); hip = (DTIP - 10, DB - H84 + 18 * math.sin(math.pi * k))
        return body(c, hip, 0, loc), 20 * math.sin(math.pi * k)
    if t < SPLASH[1][0]:
        hip, ang, loc = flight(t, J2, SPLASH[1][0], 635, lambda k: lerp(0, -2.6, ease(k)),
                              lambda k: mixL(ARMSUP, PIKE, math.sin(math.pi * clamp(k * 1.1))) if k < 0.85 else mixL(PIKE, STREAM, seg(k, 0.6, 1)))
        return body(c, hip, ang, loc), 0
    # 3: arms up, tuck somersault, clean entry
    if t < J3:
        k = seg(t, 9.5, J3)
        loc = mixL(STAND, ARMSUP, ease(seg(t, 9.5, 9.75))) if t < 9.75 else mixL(ARMSUP, CROUCH, math.sin(math.pi * seg(t, 9.75, J3)))
        hip = (DTIP - 10, DB - H84 + 18 * math.sin(math.pi * seg(t, 9.75, J3)))
        return body(c, hip, 0, loc), 22 * math.sin(math.pi * seg(t, 9.75, J3))
    if t < SPLASH[2][0]:
        def a3(k): return -(2 * math.pi + math.pi) * ease(k)
        def p3(k):
            if k < 0.2: return mixL(ARMSUP, TUCK, seg(k, 0, 0.2))
            if k < 0.65: return TUCK
            return mixL(TUCK, STREAM, seg(k, 0.65, 0.85))
        hip, ang, loc = flight(t, J3, SPLASH[2][0], 625, a3, p3)
        return body(c, hip, ang, loc), 0
    # treading water, then waving
    k = seg(t, SPLASH[2][0], SPLASH[2][0] + 0.6)
    bob = 6 * math.sin(t * 3)
    hip = (615 - 60 * eout(seg(t, 11.0, 12.0)), lerp(WY + 170, WY + 62, eout(k)) + bob)
    wave = math.sin(t * 9) * seg(t, 11.8, 12.2)
    loc = L((0, -96), (-36 + 18 * math.sin(t * 4), -70), (lerp(30, -20, seg(t, 11.8, 12.2)) + 26 * wave, lerp(-60, -180, seg(t, 11.8, 12.2))),
            (-20 * math.sin(t * 4), 84), (20 * math.sin(t * 4), 84))
    return body(c, hip, 0, loc, face=1), 0


# ---------------------------------------------------------------- the waiter
def waiter(c, t, by):
    face = 1
    # x position: at the tip, steps back before each rise, forward again after
    x = WTIP - 14
    for a, b in RISES:
        back = ease(seg(t, a - 0.55, a - 0.05)); fwd = ease(seg(t, b + 0.15, b + 0.65)) if b < 11.9 else 0
        x -= 90 * back * (1 - fwd)
    hip = [x, by - H84]
    loc = dict(STAND)
    k_head = 0
    # beats: look down, scratch head, bend and swing arms, hand on chin
    if 0.3 <= t < 2.0:                          # looks down, scratches head
        sc = ease(seg(t, 0.9, 1.2)) * (1 - ease(seg(t, 1.7, 1.95)))
        loc = L((10, -94), (-12, -36), (lerp(14, 4, sc) + 6 * math.sin(t * 22) * sc, lerp(-36, -128, sc)), (-14, 84), (14, 84))
    elif 3.3 <= t < 5.2:                        # bends knees, swings arms, twice
        for s0 in (3.5, 4.3):
            q = math.sin(math.pi * seg(t, s0, s0 + 0.75))
            if s0 <= t < s0 + 0.75:
                sw = math.sin(2 * math.pi * seg(t, s0, s0 + 0.75))
                loc = L((18 * q, -90 + 6 * q), (-40 * sw, -20 - 20 * q), (-30 * sw, -22 - 20 * q), (-24 * q - 14, 70 - 6 * q + 14 * (1 - q)), (14 - 16 * q, 70 - 6 * q + 14 * (1 - q)))
                hip[1] += 22 * q
                if s0 == 4.3:
                    loc["sh"] = (18 * q * (1 - 0.6 * seg(t, s0 + 0.4, s0 + 0.75)), loc["sh"][1])
    elif 6.8 <= t < 8.2:                        # hand on chin, thinking
        q = ease(seg(t, 6.8, 7.1)) * (1 - ease(seg(t, 7.9, 8.2)))
        loc = L((6 * q, -96), (lerp(-12, 10, q), lerp(-36, -60, q)), (lerp(14, 16, q), lerp(-36, -112, q) + 3 * math.sin(t * 6) * q), (-14, 84), (14, 84))
    elif 9.8 <= t < 10.9:                       # one more almost
        q = math.sin(math.pi * seg(t, 9.8, 10.9))
        sw = math.sin(2 * math.pi * seg(t, 9.8, 10.9))
        loc = L((16 * q, -92), (-36 * sw, -24 - 16 * q), (-26 * sw, -26 - 16 * q), (-20 * q - 14, 74 + 10 * (1 - q)), (14 - 14 * q, 74 + 10 * (1 - q)))
        hip[1] += 18 * q
    elif t >= 12.0:                             # looks down from the clouds
        q = ease(seg(t, 12.1, 12.6))
        loc = L((12 * q, -94), (-10, -40), (16, -40), (-14, 84), (14, 84))
    # breathing and a little wobble every time the tower grows
    wob = sum(math.sin(math.pi * seg(t, a, b)) * math.sin(t * 30) * 3 for a, b in RISES)
    hip[1] += 1.5 * math.sin(t * 2.4) + wob
    body(c, tuple(hip), 0, loc, FIG_W, face=face)


def clouds(c, t, by):
    k = ease(seg(t, 11.4, 12.4))
    if k <= 0:
        return
    for row, (dy, x0, sp, a) in enumerate([(130, -40, 18, 0.16), (200, 90, -14, 0.22)]):
        y = by + dy * lerp(0.5, 1, k)
        for i in range(3):
            cx = x0 + i * 230 + sp * (t - 11.4)
            c.set_source_rgba(0.85, 0.88, 0.94, a * k)
            for dx, dyy, r in ((-60, 8, 30), (-15, -8, 40), (35, 0, 34), (75, 10, 24)):
                c.arc(cx + dx, y + dyy, r, 0, 2 * math.pi); c.fill()
            A.rr(c, cx - 90, y + 4, 190, 32, 16); c.fill()


# ---------------------------------------------------------------- labels and counters
def counters(c, t):
    n = sum(1 for s, _, _ in SPLASH if t >= s)
    last = max([s for s, _, _ in SPLASH if s <= t], default=-9)
    pop = seg(t, last, last + 0.35)
    for x, jumps, saved, col, p in ((270, 0, "$0", (0.62, 0.64, 0.7), 1), (720, n, SAVED[n], GOLD, pop)):
        sc = 1 + 0.3 * (1 - eout(p)) if p < 1 else 1
        c.save(); c.translate(x, 1316); c.scale(sc, sc)
        text(c, "JUMPS", -8, 0, 26, (0.6, 0.62, 0.68), 1, "bold", "r")
        text(c, str(jumps), 8, 0, 34, WHITE if jumps else (0.6, 0.62, 0.68), 1, "bold", "l")
        text(c, "SAVED", -8, 50, 26, (0.6, 0.62, 0.68), 1, "bold", "r")
        text(c, saved, 8, 50, 34, col, 1, "bold", "l")
        c.restore()


def year_tag(c, t):
    yrs = [(0, 1), (5.0, 2), (9.5, 3)]
    y = max(v for a, v in yrs if t >= a)
    a0 = max(a for a, v in yrs if t >= a)
    k = seg(t, a0, a0 + 0.3) if a0 > 0 else 1
    c.save(); c.translate(540 + 120, 270); c.scale(1 + 0.25 * (1 - eout(k)), 1 + 0.25 * (1 - eout(k)))
    A.rr(c, -78, -38, 156, 54, 27); c.set_source_rgba(1, 1, 1, 0.08); c.fill()
    text(c, f"YEAR {y}", 0, 0, 30, WHITE, 0.9, "bold")
    c.restore()


def bubble(c, x, y, s, k):
    if k <= 0:
        return
    sc = eob(k)
    A.font(c, 30, "bold"); w = c.text_extents(s)[4] + 40
    c.save(); c.translate(x, y); c.scale(sc, sc)
    A.rr(c, -w / 2, -34, w, 52, 22); c.set_source_rgba(1, 1, 1, 0.95); c.fill()
    c.move_to(-12, 18); c.line_to(0, 36); c.line_to(10, 18); c.fill()
    text(c, s, 0, 2, 30, INK, 1, "bold")
    c.restore()


def scene(c, t, by):
    tower(c, WTX, by); tower(c, DTX, DB)
    ladder(c, LADX, DB)
    board(c, WTX - 40, WTIP, by)


def draw(c, t):
    # slow camera drift so nothing is ever still
    z = 1.0 + 0.02 * math.sin(t * 0.5)
    c.save(); c.translate(540, 900); c.scale(z, z); c.translate(-540, -900)
    by = wboard(t)
    stars(c, t)
    scene(c, t, by)
    # doer board flexes under the jumps (drawn after the scene, before the figure)
    c.restore()
    c.save(); c.translate(540, 900); c.scale(z, z); c.translate(-540, -900)
    board(c, DTX + 40, DTIP, DB, DFLEX(t))
    waiter(c, t, by)
    clouds(c, t, by)
    c.save(); c.rectangle(0, 0, 1080, WY + 16); c.clip()
    doer(c, t)
    c.restore()
    water(c, t)
    reflect(c, t, lambda cc: (tower(cc, WTX, by), tower(cc, DTX, DB)))
    for s0, x, big in SPLASH:
        splash(c, t, s0, x, big)
    # name tags under the boards, riding with them
    text(c, "WAITING FOR", WTIP - 90, by + 52, 26, WHITE, 0.85, "bold")
    text(c, "THE RIGHT TIME", WTIP - 90, by + 84, 26, WHITE, 0.85, "bold")
    text(c, "JUST STARTED", DTIP + 90, DB + 52, 26, WHITE, 0.85, "bold")
    c.restore()
    year_tag(c, t)
    counters(c, t)
    if 11.9 <= t < 12.75:
        bubble(c, 560, WY - 190, "COME ON IN!", seg(t, 11.9, 12.2) * (1 - seg(t, 12.45, 12.75)))
    k = seg(t, 12.75, 13.1)
    if k > 0:
        A.font(c, 38, "bold"); w = c.text_extents("THE EDGE ONLY GETS HIGHER.")[4] + 56
        A.rr(c, 540 - w / 2, 962, w, 70, 20); c.set_source_rgba(0.02, 0.02, 0.03, 0.85 * k); c.fill()
        text(c, "THE EDGE ONLY GETS HIGHER.", 540, 1010, 38, GOLD, k, "bold")


def DFLEX(t):
    for a, b in ((0.15, J1), (5.0, J2), (9.75, J3)):
        if a <= t < b:
            return 20 * math.sin(math.pi * seg(t, a, b))
    # little recoil after the launch
    for j in (J1, J2, J3):
        if j <= t < j + 0.5:
            return -10 * math.sin(math.pi * seg(t, j, j + 0.5)) * (1 - seg(t, j, j + 0.5))
    return 0.0


SFX = [(J1, "whoosh", 0.08), (SPLASH[0][0], "crash", 0.07), (SPLASH[0][0] + 0.05, "coin", 0.05),
       (2.2, "crack", 0.04), (J2, "whoosh", 0.07), (SPLASH[1][0], "stomp", 0.06), (SPLASH[1][0] + 0.05, "coin", 0.05),
       (5.6, "crack", 0.04), (8.7, "crack", 0.04), (J3, "whoosh", 0.08), (SPLASH[2][0] + 0.05, "coin", 0.06),
       (11.3, "crack", 0.05), (12.6, "sigh", 0.05)]
EP = {"seconds": T, "draw": draw, "music": "m02_lofi_focus.mp3", "music_vol": 0.5, "mark": "", "sfx": SFX}

"""Remake of @shavy_ai DhDYeywtL0k (10 s, 290K shares, 322K likes, 22M views) HOW MUCH CAN YOU TAKE WITH YOU?
Original beats (frame sheet studied 28 Dec): a man in a suit runs left to right across a green field, a rod strapped to
his own back dangles a stack of cash just in front of his face; he grabs at it, it swings away, always out of reach.
A grave hole and a headstone with a dirt mound slide in from the right; he leaps for the cash, lands in the hole; the
rod sticks up out of the hole with the cash, then tips and slides down in; a stone lid flies in and slams shut with a
dust cloud; a photo and flowers appear on the headstone; his hand pushes up from under the slab still clutching the
cash; the notes blow away in the wind and settle on the grass; the hand drops limp.
Our version (small changes only): our white stick figure, a gold coin on the line instead of cash, an AGE counter
25 to 70 while he runs past an office, a car and a giant phone, the sky going from morning to sunset; the coins that
blow away are the ones in his fist. Title HOW MUCH CAN YOU TAKE WITH YOU?, answer NONE OF IT. No religious symbols."""
import math
import numpy as np
import cairocffi as cairo
from ms import stick, glow, coin, seg, ease, eout, eob, clamp, lerp, GOLD, WHITE, text
import arena as A

T = 13.0
S = 1.8                       # figure scale
GL = 1290.0                    # feet line
HZ = GL - 110                   # horizon
RX = 330.0                     # runner screen x
CX = 560.0                     # hole centre (screen) once the world stops
V = 380.0                      # run speed px/s
T_STOP0, T_STOP1 = 6.0, 7.2
LUNGES = [1.3, 2.7, 4.1, 5.4]
LEAP0, LEAP1, FALL1 = 6.5, 7.25, 7.7
SLAB_T = 8.95
GREY = (0.62, 0.64, 0.7)
POLE = (0.62, 0.55, 0.47)


def scr(t):
    if t <= T_STOP0:
        return V * t
    d = min(t, T_STOP1) - T_STOP0; D = T_STOP1 - T_STOP0
    return V * T_STOP0 + V * d - V / (2 * D) * d * d


PITW = scr(T_STOP1) + CX


def lunge(t):
    v = 0.0
    for l0 in LUNGES:
        v = max(v, math.sin(math.pi * seg(t, l0 - 0.1, l0 + 0.55)) if l0 - 0.1 <= t < l0 + 0.55 else 0)
    return v


# ---------------------------------------------------------------- sky and scenery
def sky(c, t):
    k = seg(t, 0.0, 8.0)
    keys = [(0.0, (0.16, 0.25, 0.42), (0.55, 0.62, 0.72)), (0.45, (0.2, 0.22, 0.4), (0.78, 0.62, 0.55)),
            (0.8, (0.18, 0.14, 0.28), (0.9, 0.52, 0.38)), (1.0, (0.1, 0.09, 0.18), (0.6, 0.36, 0.36))]
    for (k0, a0, b0), (k1, a1, b1) in zip(keys, keys[1:]):
        if k0 <= k <= k1:
            u = (k - k0) / (k1 - k0)
            top = tuple(lerp(a0[i], a1[i], u) for i in range(3)); hor = tuple(lerp(b0[i], b1[i], u) for i in range(3))
    g = cairo.LinearGradient(0, 0, 0, HZ)
    g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *hor)
    c.set_source(g); c.rectangle(0, 0, 1080, HZ + 2); c.fill()
    # the sun sinks as he ages
    sy = lerp(330, HZ + 40, ease(k)); sx = lerp(820, 760, k)
    glow(c, sx, sy, 260, (1.0, 0.75, 0.45), 0.35)
    c.save(); c.rectangle(0, 0, 1080, HZ); c.clip()
    c.arc(sx, sy, 46, 0, 2 * math.pi); c.set_source_rgba(1.0, lerp(0.92, 0.7, k), lerp(0.75, 0.5, k), 0.9); c.fill()
    c.restore()
    # far hills
    c.move_to(0, HZ)
    for x in range(0, 1100, 20):
        wx = x + scr(t) * 0.15
        c.line_to(x, HZ - 40 - 30 * (0.5 + 0.5 * math.sin(wx * 0.004)) - 10 * math.sin(wx * 0.013))
    c.line_to(1080, HZ); c.close_path(); c.set_source_rgba(*(lerp(top[i], 0.1, 0.4) for i in range(3)), 1); c.fill()


SIL = (0.13, 0.14, 0.2)


def office(c, x):
    c.set_source_rgb(*SIL); c.rectangle(x - 80, HZ - 330, 160, 330); c.fill()
    for r in range(8):
        for q in range(4):
            on = (r * 3 + q * 5) % 7 > 2
            c.set_source_rgba(1.0, 0.85, 0.5, 0.55 if on else 0.08); c.rectangle(x - 62 + q * 34, HZ - 305 + r * 36, 18, 20); c.fill()


def car(c, x):
    c.set_source_rgb(*SIL)
    A.rr(c, x - 110, HZ - 62, 220, 44, 14); c.fill()
    c.move_to(x - 62, HZ - 60); c.line_to(x - 34, HZ - 104); c.line_to(x + 40, HZ - 104); c.line_to(x + 72, HZ - 60); c.close_path(); c.fill()
    c.set_source_rgba(0.7, 0.78, 0.9, 0.3); c.move_to(x - 48, HZ - 64); c.line_to(x - 28, HZ - 96); c.line_to(x + 34, HZ - 96); c.line_to(x + 56, HZ - 64); c.close_path(); c.fill()
    for wx in (x - 64, x + 64):
        c.arc(wx, HZ - 16, 22, 0, 2 * math.pi); c.set_source_rgb(0.06, 0.06, 0.09); c.fill()


def phone(c, x, t):
    c.set_source_rgb(*SIL); c.rectangle(x - 6, HZ - 120, 12, 120); c.fill()
    A.rr(c, x - 70, HZ - 390, 140, 270, 22); c.fill()
    g = 0.55 + 0.2 * math.sin(t * 6)
    A.rr(c, x - 58, HZ - 372, 116, 228, 12); c.set_source_rgba(0.45, 0.65, 1.0, 0.35 * g); c.fill()
    for i in range(4):
        A.rr(c, x - 44, HZ - 352 + i * 52 - (t * 40) % 52, 88, 36, 6); c.set_source_rgba(0.8, 0.88, 1.0, 0.22); c.fill()


def scenery(c, t):
    off = scr(t) * 0.8
    for bx, fn in ((640, "office"), (1220, "car"), (1800, "phone")):
        x = bx - off
        if -250 < x < 1300:
            office(c, x) if fn == "office" else car(c, x) if fn == "car" else phone(c, x, t)


def ground(c, t):
    g = cairo.LinearGradient(0, HZ, 0, 1920)
    g.add_color_stop_rgb(0, 0.2, 0.27, 0.18); g.add_color_stop_rgb(0.35, 0.13, 0.18, 0.12); g.add_color_stop_rgb(1, 0.05, 0.06, 0.05)
    c.set_source(g); c.rectangle(0, HZ, 1080, 1920 - HZ); c.fill()
    # grass tufts scroll with the run
    o = scr(t)
    for row, (yy, sp, gap) in enumerate(((HZ + 30, 0.7, 140), (GL + 40, 1.0, 110), (GL + 140, 1.25, 90))):
        sh = (o * sp) % gap
        for i in range(14):
            x = i * gap - sh + (row * 37) % gap
            c.set_source_rgba(0.42, 0.55, 0.3, 0.5 - row * 0.1); c.set_line_width(3)
            for d in (-6, 0, 6):
                c.move_to(x, yy); c.line_to(x + d, yy - 12 - abs(d)); c.stroke()


# ---------------------------------------------------------------- the grave set
def hole_x(t):
    return PITW - scr(t)


def headstone(c, x, t):
    bx = x + 175
    c.set_source_rgb(0.42, 0.43, 0.48); A.rr(c, bx - 62, GL - 215, 124, 200, 50); c.fill()
    c.set_source_rgba(1, 1, 1, 0.08); A.rr(c, bx - 50, GL - 203, 50, 180, 40); c.fill()
    k = eob(seg(t, 9.45, 9.85))
    if k > 0:   # a little framed portrait of him and some flowers
        c.save(); c.translate(bx, GL - 140); c.scale(k, k)
        c.set_source_rgb(0.75, 0.6, 0.3); c.rectangle(-36, -42, 72, 84); c.fill()
        c.set_source_rgb(0.16, 0.17, 0.22); c.rectangle(-28, -34, 56, 68); c.fill()
        c.set_source_rgb(*WHITE); c.arc(0, -10, 12, 0, 2 * math.pi); c.fill()
        c.set_line_width(7); c.move_to(-18, 34); c.line_to(0, 6); c.line_to(18, 34); c.set_source_rgb(*WHITE); c.stroke()
        c.restore()
        for i, (fx, fy, col) in enumerate(((-46, 0, (1.0, 0.62, 0.25)), (-32, -10, (1, 1, 1)), (40, 2, (1.0, 0.62, 0.25)), (52, -12, (1, 1, 1)))):
            kk = eob(seg(t, 9.6 + i * 0.07, 9.95 + i * 0.07))
            if kk > 0:
                c.set_source_rgb(0.3, 0.5, 0.25); c.set_line_width(3); c.move_to(bx + fx, GL - 20); c.line_to(bx + fx, GL - 50 + fy); c.stroke()
                for p in range(5):
                    a = p * 2 * math.pi / 5
                    c.arc(bx + fx + math.cos(a) * 7 * kk, GL - 52 + fy + math.sin(a) * 7 * kk, 5 * kk, 0, 2 * math.pi)
                    c.set_source_rgb(*col); c.fill()


def mound(c, x):
    mx = x + 150
    c.move_to(mx - 70, GL + 30); c.curve_to(mx - 40, GL - 50, mx + 40, GL - 60, mx + 95, GL + 30); c.close_path()
    c.set_source_rgb(0.42, 0.27, 0.16); c.fill()
    for i in range(7):
        c.arc(mx - 40 + i * 20, GL + 5 - 20 * math.sin(i * 0.5), 5, 0, 2 * math.pi); c.set_source_rgba(0.3, 0.18, 0.1, 0.8); c.fill()


def hole(c, x):
    c.save(); c.translate(x, GL + 8); c.scale(1, 0.2)
    c.arc(0, 0, 138, 0, 2 * math.pi); c.set_source_rgb(0.36, 0.23, 0.13); c.fill()
    c.arc(0, 8, 124, 0, 2 * math.pi); c.set_source_rgb(0.04, 0.03, 0.03); c.fill()
    c.restore()


def hole_clip(c, x):
    c.rectangle(0, 0, 1080, GL + 6)
    c.save(); c.translate(x, GL + 9); c.scale(1, 0.2); c.arc(0, 0, 124, 0, 2 * math.pi); c.restore()
    c.clip()


def slab(c, t, x):
    if t < SLAB_T - 0.55:
        return
    k = seg(t, SLAB_T - 0.55, SLAB_T)
    sx = lerp(x - 900, x, eout(k) * 0.4 + k * 0.6); sy = lerp(GL - 520, GL, k * k)
    rot = lerp(-0.35, 0.0, ease(k))
    land = seg(t, SLAB_T, SLAB_T + 0.25)
    sq = 1 + 0.06 * math.sin(math.pi * land) if 0 < land < 1 else 1
    c.save(); c.translate(sx, sy); c.rotate(rot); c.scale(sq, 2 - sq)
    c.set_source_rgb(0.33, 0.33, 0.37); A.rr(c, -160, -6, 320, 34, 6); c.fill()
    c.set_source_rgb(0.62, 0.62, 0.66); A.rr(c, -160, -22, 320, 26, 8); c.fill()
    c.set_source_rgba(1, 1, 1, 0.12); A.rr(c, -150, -20, 140, 8, 4); c.fill()
    c.restore()


def dust(c, t, x):
    k = seg(t, SLAB_T, SLAB_T + 1.4)
    if not 0 < k < 1:
        return
    for i in range(12):
        side = -1 if i % 2 else 1
        px = x + side * (150 + 160 * eout(k) * (0.5 + (i * 0.37) % 0.8))
        py = GL + 10 - 60 * eout(k) * (0.4 + (i * 0.29) % 0.7)
        glow(c, px, py, 40 + 70 * k, (0.7, 0.62, 0.55), 0.45 * (1 - k))


# ---------------------------------------------------------------- the runner and his pole
def pole_rig(c, base, lean, t, swing_kick, a=1.0):
    """pole strapped to his back: up past his head, then forward; a coin hangs on a line just out of reach"""
    u = (math.sin(lean), -math.cos(lean)); f = (math.cos(lean), math.sin(lean))
    top = (base[0] + u[0] * 255 * S - f[0] * 8 * S, base[1] + u[1] * 255 * S - f[1] * 8 * S)
    tip = (top[0] + f[0] * 165 * S, top[1] + f[1] * 165 * S)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for w, col in ((11, (0.05, 0.05, 0.07)), (6, POLE)):
        c.set_source_rgba(*col, a); c.set_line_width(w * S / 1.45)
        c.move_to(*base); c.line_to(*top); c.curve_to(top[0] + f[0] * 60 * S, top[1] + f[1] * 60 * S - 6, tip[0] - f[0] * 40 * S, tip[1] - f[1] * 40 * S - 4, *tip); c.stroke()
    th = 0.22 * math.sin(t * 3.4) + swing_kick
    L = 88 * S
    cp = (tip[0] + math.sin(th) * L, tip[1] + math.cos(th) * L)
    c.set_source_rgba(0.85, 0.85, 0.88, 0.8 * a); c.set_line_width(2.5); c.move_to(*tip); c.line_to(*cp); c.stroke()
    glow(c, cp[0], cp[1], 70, GOLD, 0.35 * a)
    coin(c, cp[0], cp[1] + 14, 26, a, 0.5 * math.sin(t * 4))
    return top, tip, cp


def body_state(t):
    """returns hip, lean, sh, hands, feet for the runner at time t"""
    ln = lunge(t)
    if t < LEAP0:
        ph = t * 10.5
        bob = abs(math.sin(ph)) * 9 * S
        hip = (RX, GL - 76 * S + bob * 0.6)
        lean = 0.3 + 0.16 * ln
        fl = (hip[0] + 46 * S * math.sin(ph), GL - max(0, -math.cos(ph)) * 24 * S)
        fr = (hip[0] + 46 * S * math.sin(ph + math.pi), GL - max(0, -math.cos(ph + math.pi)) * 24 * S)
        feet = [fl, fr]
    else:
        k = seg(t, LEAP0, LEAP1)
        x = lerp(RX, CX + 6, ease(k))
        y = GL - 76 * S - 200 * math.sin(math.pi * min(1, k)) if t < LEAP1 else GL - 76 * S + 1650 * (t - LEAP1) ** 2
        y = min(y, GL + 200)
        hip = (x, y)
        lean = lerp(0.3, 0.5, math.sin(math.pi * min(1, k))) if t < LEAP1 else lerp(0.5, 0.05, seg(t, LEAP1, FALL1))
        sp = math.sin(math.pi * min(1, k)) if t < LEAP1 else 0.0
        feet = [(hip[0] + (10 + 50 * sp) * S, hip[1] + (82 - 30 * sp) * S), (hip[0] - (10 + 52 * sp) * S, hip[1] + (80 - 26 * sp) * S)]
    sh = (hip[0] + math.sin(lean) * 64 * S, hip[1] - math.cos(lean) * 64 * S)
    fl_ = math.sin(t * 21) * 7 * S
    if t < LEAP1:
        reach = 46 + 18 * ln + (14 if t >= LEAP0 else 0)
        hands = [(sh[0] + reach * S, sh[1] + (2 - 10 * ln) * S + fl_), (sh[0] + (reach - 8) * S, sh[1] + (10 - 8 * ln) * S - fl_)]
    else:
        up = seg(t, LEAP1, LEAP1 + 0.2)
        hands = [(sh[0] + lerp(50, 22, up) * S, sh[1] - lerp(0, 58, up) * S + fl_), (sh[0] - lerp(-40, 22, up) * S, sh[1] - lerp(0, 56, up) * S - fl_)]
    return hip, lean, sh, hands, feet


def runner(c, t):
    hip, lean, sh, hands, feet = body_state(t)
    f = (math.cos(lean), math.sin(lean))
    base = (hip[0] - f[0] * 18 * S, hip[1] - f[1] * 18 * S + 6)
    kick = 0.55 * lunge(t) + (0.45 * math.sin(math.pi * seg(t, LEAP0, LEAP1)) if t > LEAP0 else 0)
    if t < LEAP0 + 0.1:   # shadow on the grass
        c.save(); c.translate(hip[0], GL + 4); c.scale(1, 0.18); c.arc(0, 0, 70, 0, 2 * math.pi); c.set_source_rgba(0, 0, 0, 0.35); c.fill(); c.restore()
    if t < FALL1:
        pole_rig(c, base, lean, t, kick)
        stick(c, hip, sh, hands, feet, S, WHITE, abend=(1, 1), lbend=(-1, -1))
        # the strap across his chest
        c.set_source_rgba(*POLE, 1); c.set_line_width(4)
        c.move_to(base[0], base[1] - 20); c.line_to(lerp(hip[0], sh[0], 0.7) + 6, lerp(hip[1], sh[1], 0.7)); c.stroke()
    return base, lean


def lost_pole(c, t, x):
    """after he drops in, the pole stands out of the hole, then tips and slides down after him"""
    hip, lean, sh, hands, feet = body_state(FALL1)
    f = (math.cos(lean), math.sin(lean))
    base0 = (hip[0] - f[0] * 18 * S + (x - CX), hip[1] - f[1] * 18 * S + 6)
    wob = 0.06 * math.sin(t * 14) * (1 - seg(t, FALL1, 8.1))
    tip = ease(seg(t, 8.1, 8.45)) * 0.45
    slide = 520 * seg(t, 8.35, 8.75) ** 2
    if t < 8.8:
        pole_rig(c, (base0[0] + 30 * tip, base0[1] + slide), lean + wob + tip, t, 0.15 * math.sin(t * 9))


# ---------------------------------------------------------------- the hand and the coins
HAND_X = -140
COINS = [(0, -24, 0.0), (16, -34, 0.4), (-14, -36, 0.9), (6, -50, 1.4), (22, -18, 1.9)]
BLOW = [10.75, 10.95, 11.1, 11.3, 11.45]
LAND = [(CX + 110, GL + 34), (CX - 50, GL + 52), (CX + 160, GL + 22), (CX - 120, GL + 40), (CX + 40, GL + 58)]


def hand(c, t, x):
    if t < 9.9:
        return None
    up = eout(seg(t, 9.9, 10.35)); drop = ease(seg(t, 11.6, 12.2))
    root = (x + HAND_X, GL + 14)
    ang = lerp(-1.45, -0.12, drop)           # straight up, then limp onto the grass
    L = 120 * up
    tipx, tipy = root[0] + math.cos(ang) * L * (1 + 0.0 * drop), root[1] + math.sin(ang) * L
    shake = math.sin(t * 30) * 3 * (1 - seg(t, 10.5, 10.9)) * up
    for w, col in ((16, (0.05, 0.05, 0.07)), (11, WHITE)):
        c.set_line_width(w); c.set_source_rgb(*col); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(*root); c.line_to(tipx + shake, tipy); c.stroke()
    c.arc(tipx + shake, tipy, 15, 0, 2 * math.pi); c.set_source_rgb(0.05, 0.05, 0.07); c.fill()
    c.arc(tipx + shake, tipy, 12, 0, 2 * math.pi); c.set_source_rgb(*WHITE); c.fill()
    return (tipx + shake, tipy)


def coins_in_hand(c, t, fist):
    for i, (dx, dy, ph) in enumerate(COINS):
        b = BLOW[i]
        if fist is not None and t < b:
            glow(c, fist[0] + dx, fist[1] + dy, 40, GOLD, 0.3)
            coin(c, fist[0] + dx, fist[1] + dy, 17, 1.0, 0.4 + ph)
        elif t >= b:
            k = seg(t, b, b + 1.5)
            sx, sy = (CX + HAND_X + dx, GL - 120 + dy)
            ex, ey = LAND[i]
            x = lerp(sx, ex, eout(k)) + 40 * math.sin(k * 6 + ph) * (1 - k)
            y = lerp(sy, ey, k * k) - 220 * math.sin(math.pi * min(1, k * 1.15)) * (1 - k * 0.6)
            if k < 1:
                coin(c, x, y, 17, 1.0, t * 9 + ph)
            else:
                c.save(); c.translate(ex, ey); c.scale(1, 0.35); c.arc(0, 0, 18, 0, 2 * math.pi); c.set_source_rgb(0.75, 0.52, 0.08); c.fill()
                c.arc(0, -2, 14, 0, 2 * math.pi); c.set_source_rgb(*GOLD); c.fill(); c.restore()


def wind(c, t):
    k = seg(t, 10.55, 12.4)
    if not 0 < k < 1:
        return
    for i in range(7):
        y = 900 + i * 55 + 20 * math.sin(i * 1.7)
        x = ((t - 10.55) * 900 + i * 230) % 1400 - 200
        a = 0.28 * math.sin(math.pi * k)
        c.set_source_rgba(1, 1, 1, a); c.set_line_width(3)
        c.move_to(x, y); c.curve_to(x + 60, y - 10, x + 120, y + 8, x + 180, y - 4); c.stroke()


# ---------------------------------------------------------------- text
def header(c, t):
    fa = 1 - seg(t, 11.3, 11.6)
    if fa > 0:
        text(c, "HOW MUCH CAN YOU", 540, 300, 64, WHITE, fa, "anton")
        text(c, "TAKE WITH YOU?", 540, 376, 64, GOLD, fa, "anton")
    age_a = 1 - seg(t, 7.8, 8.2)
    if age_a > 0:
        age = int(round(lerp(25, 70, seg(t, 0.3, 7.1))))
        step = seg(t, 0.3, 7.1) * 45
        pop = 1 + 0.12 * (1 - (step - math.floor(step))) if t < 7.1 else 1
        text(c, "AGE", 470, 470, 30, (0.85, 0.86, 0.9), age_a, "bold", "r")
        c.save(); c.translate(490, 476); c.scale(pop, pop)
        text(c, str(age), 0, 0, 56, WHITE, age_a, "anton", "l")
        c.restore()
    ka = ease(seg(t, 11.6, 11.95)); kb = ease(seg(t, 12.0, 12.35))
    if ka > 0:
        text(c, "NONE OF IT.", 540, 330 - 12 * (1 - ka), 92, GOLD, ka, "anton")
    if kb > 0:
        text(c, "SO WHO ARE YOU RUNNING FOR?", 540, 425 - 10 * (1 - kb), 50, WHITE, kb, "anton")


def draw(c, t):
    zk = ease(seg(t, 7.6, 9.8))
    zoom = 1 + 0.95 * zk + 0.12 * seg(t, 9.8, 13.0)
    c.save(); c.translate(lerp(CX + 40, 520, zk), lerp(GL, 1230, zk)); c.scale(zoom, zoom); c.translate(-CX - 40, -GL)
    sky(c, t)
    scenery(c, t)
    ground(c, t)
    x = hole_x(t)
    if x < 1300:
        headstone(c, x, t)
        hole(c, x)
    c.save(); hole_clip(c, x if x < 1300 else 5000)
    base, lean = runner(c, t)
    if FALL1 <= t:
        lost_pole(c, t, x)
    c.restore()
    if x < 1300:
        mound(c, x)
        slab(c, t, x)
        dust(c, t, x)
        fist = hand(c, t, x)
        coins_in_hand(c, t, fist)
    wind(c, t)
    c.restore()
    header(c, t)
    if t > T - 0.4:
        c.set_source_rgba(0.02, 0.02, 0.03, seg(t, T - 0.4, T) * 0.7); c.paint()


SFX = [(l0, "whoosh", 0.07) for l0 in LUNGES]
SFX += [(LEAP0, "whoosh", 0.1), (FALL1 - 0.05, "stomp", 0.1), (8.5, "whoosh", 0.06), (SLAB_T, "crash", 0.13),
        (9.5, "coin", 0.05), (10.1, "coin", 0.07), (10.6, "whoosh", 0.08)] + [(b + 1.4, "coin", 0.04) for b in BLOW]
EP = {"seconds": T, "draw": draw, "music": "m02_lofi_focus.mp3", "music_vol": 0.5, "mark": "", "sfx": SFX}

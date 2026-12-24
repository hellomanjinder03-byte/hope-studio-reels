"""Remake of @aivictormoses DhM0PpITGuQ (43 s, 186K shares, 1.36M likes, 28M views) DISCIPLINE GETS UP ANYWAY.
Original beats (frame sheet studied 25 Dec): 1) dark bedroom, warm lamp, alarm clock 5:00. DISCIPLINE (orange hoodie,
headband) lies in bed; blue COMFORT (beanie) sits on him and keeps pressing +5 MIN, clock 5:05; Discipline struggles,
then throws Comfort off; Comfort becomes a small ghost icon in the top left corner. 2) Discipline gets up, walks to the
rainy night window; purple EXCUSES steps in and blocks him: "MAYBE TOMORROW."; Discipline kicks him away; Excuses
becomes a ghost icon top right. 3) red LAZINESS grabs his arm and holds him back; caption "EVEN WHEN IT'S HARD...";
Discipline throws him over his shoulder onto the floor; Laziness becomes a ghost icon top middle. 4) Discipline walks to
a door, opens it, golden light floods in. 5) He runs out along a rainy waterfront at sunrise: "WE GET UP. ANYWAY." and
it fades to light.
Our version (small changes only): our flat neon stick figures on a dark stage; the enemies are money habits too:
SNOOZE (blue, presses +5 MIN), EXCUSES says "I'LL SAVE NEXT MONTH.", SCROLLING (red, glowing phone) holds his arm;
same order, same three fights, same three ghost icons; on the final run a small SAVINGS bar fills under the title."""
import math
import numpy as np
import cairocffi as cairo
from ms import stick, glow, seg, ease, eout, eob, clamp, lerp, GOLD, WHITE, GREY, text, coin
import arena as A

T = 40.0
OR = (1.0, 0.6, 0.16); BLUE = (0.35, 0.72, 1.0); PURP = (0.66, 0.5, 1.0); RED = (1.0, 0.36, 0.32)
GROUND = 1160.0
S = 1.7
ICON = {"SNOOZE": (175.0, 330.0, BLUE), "SCROLLING": (540.0, 330.0, RED), "EXCUSES": (880.0, 330.0, PURP)}
Z = {"s1": (540.0, 1000.0, 1.15, 600.0), "room": (540.0, 1100.0, 1.2, 540.0)}
CUR = ["s1"]


def inv(X, Y):
    cx, cy, s, ox = Z[CUR[0]]
    return ox + (X - cx) / s, cy + (Y - cy) / s, s

# scene cuts
C1, C2, C3, C4 = 10.8, 18.6, 27.4, 32.2


def keys(ks, t):
    if t <= ks[0][0]:
        return ks[0][1]
    for (t0, v0), (t1, v1) in zip(ks, ks[1:]):
        if t0 <= t < t1:
            k = ease(seg(t, t0, t1))
            return tuple(lerp(a, b, k) for a, b in zip(v0, v1)) if isinstance(v0, tuple) else lerp(v0, v1, k)
    return ks[-1][1]


# ------------------------------------------------------------------ figure drawing (local coords, hip at 0,0)
def body(c, col, lean=0.0, hands=((-20, 60), (20, 60)), feet=((-14, 86), (14, 86)), a=1.0, band=False, hat=False,
         phone=False, abend=(-1, -1), lbend=(1, 1)):
    sh = (math.sin(lean) * 62, -math.cos(lean) * 62)
    hl = (sh[0] + hands[0][0], sh[1] + hands[0][1]); hr = (sh[0] + hands[1][0], sh[1] + hands[1][1])
    J = stick(c, (0, 0), sh, [hl, hr], list(feet), 1.0, col, a=a, abend=abend, lbend=lbend)
    hx, hy = J["head"]
    if band:   # white headband with two loose tails
        ang = math.atan2(sh[1], sh[0]) + math.pi / 2
        c.save(); c.translate(hx, hy); c.rotate(ang)
        c.set_source_rgba(1, 1, 1, a); c.set_line_width(6); c.move_to(-19, -4); c.line_to(19, -4); c.stroke()
        c.set_line_width(4); c.move_to(-19, -4); c.line_to(-29, 6); c.stroke()
        c.restore()
    if hat:    # beanie with a pom pom
        ang = math.atan2(sh[1], sh[0]) + math.pi / 2
        c.save(); c.translate(hx, hy); c.rotate(ang)
        c.arc(0, -2, 21, math.pi, 2 * math.pi); c.close_path(); c.set_source_rgba(0.16, 0.36, 0.62, a); c.fill()
        c.arc(0, -25, 7, 0, 2 * math.pi); c.fill()
        c.restore()
    if phone:
        px, py = J["hands"][1]
        glow(c, px, py, 60, (0.6, 0.85, 1.0), 0.35 * a)
        A.rr(c, px - 9, py - 16, 18, 30, 4); c.set_source_rgba(0.75, 0.9, 1.0, a); c.fill()
    return J


def place(c, x, y, s=S, face=1, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(face * s, s)


def tag(c, s, x, y, col, a=1.0):
    if a > 0:
        text(c, s, x, y, 30, col, a, "bold")


def walkfeet(ph, amp=26):
    f1 = (amp * math.sin(ph), 86 - max(0, math.cos(ph)) * 14)
    f2 = (amp * math.sin(ph + math.pi), 86 - max(0, math.cos(ph + math.pi)) * 14)
    return (f1, f2)


def runfeet(ph):
    f1 = (50 * math.sin(ph), 80 - max(0, math.cos(ph)) * 38)
    f2 = (50 * math.sin(ph + math.pi), 80 - max(0, math.cos(ph + math.pi)) * 38)
    return (f1, f2)


# ------------------------------------------------------------------ ghost icons (the beaten ones, top of frame)
def ghosts(c, t):
    for name, t0 in (("SNOOZE", 10.2), ("EXCUSES", 18.1), ("SCROLLING", 26.6)):
        if t < t0:
            continue
        x, y, col = ICON[name]
        k = ease(seg(t, t0, t0 + 0.4))
        bob = 5 * math.sin(t * 2.2 + x)
        glow(c, x, y + bob - 20, 80, col, 0.25 * k)
        place(c, x, y + bob, 0.62)
        body(c, col, 0, ((-22, 52), (22, 52)), ((-12, 86), (12, 86)), a=0.75 * k, hat=name == "SNOOZE", phone=name == "SCROLLING")
        c.restore()
        tag(c, name, x, y - 100 + bob, col, 0.95 * k)


def fly_to_icon(c, name, t, t0, t1, p0, draw_fn):
    """a beaten enemy spins up and shrinks into its icon spot"""
    X, Y, col = ICON[name]
    x, y, zs = inv(X, Y)
    k = seg(t, t0, t1)
    if k <= 0 or k >= 1:
        return
    e = eout(k)
    mx, my = (p0[0] + x) / 2, min(p0[1], y) - 120
    px = (1 - e) ** 2 * p0[0] + 2 * (1 - e) * e * mx + e * e * x
    py = (1 - e) ** 2 * p0[1] + 2 * (1 - e) * e * my + e * e * y
    place(c, px, py, lerp(S, 0.62 / zs, e), 1, (1 - e) * 6.0 * (1 if x < p0[0] else -1))
    draw_fn(1.0 - 0.25 * e)
    c.restore()


# ------------------------------------------------------------------ scene 1: bedroom, SNOOZE
BED = (210, 760, 1010)       # x0, x1, mattress top
CLOCK = (885.0, 975.0)       # wait: kept left of the right UI zone


def clock_time(t):
    return "5:00" if t < 1.6 else ("5:05" if t < 5.6 else "5:10")


def ringing(t):
    return (0.3 < t < 1.5) or (4.4 < t < 5.5)


def bedroom(c, t):
    # lamp glow and warm wall, muted
    glow(c, 820, 820, 420, (1.0, 0.62, 0.25), 0.16)
    c.set_source_rgba(0.08, 0.07, 0.09, 1); c.rectangle(0, GROUND, 1080, 400); c.fill()
    c.set_source_rgba(0.3, 0.28, 0.3, 1); c.set_line_width(3); c.move_to(0, GROUND); c.line_to(1080, GROUND); c.stroke()
    # picture frame on the wall
    c.set_source_rgba(0.5, 0.38, 0.22, 0.6); c.set_line_width(6); c.rectangle(360, 560, 260, 170); c.stroke()
    # bed: frame, mattress, pillow
    x0, x1, top = BED
    c.set_source_rgba(0.22, 0.15, 0.12, 1); c.rectangle(x0 - 20, top - 120, 26, GROUND - top + 120); c.fill()
    c.rectangle(x0, top + 30, x1 - x0, GROUND - top - 70); c.fill()
    c.set_source_rgba(0.2, 0.2, 0.26, 1); A.rr(c, x0, top, x1 - x0, 40, 12); c.fill()
    c.set_source_rgba(0.75, 0.75, 0.8, 1); A.rr(c, x0 + 14, top - 34, 120, 38, 16); c.fill()
    # nightstand + lamp (right side, kept left of x 950)
    c.set_source_rgba(0.2, 0.14, 0.11, 1); c.rectangle(775, 1010, 110, GROUND - 1010); c.fill()
    c.set_source_rgba(1.0, 0.72, 0.35, 0.95); c.move_to(785, 880); c.line_to(875, 880); c.line_to(860, 830); c.line_to(800, 830); c.close_path(); c.fill()
    c.set_source_rgba(0.45, 0.35, 0.25, 1); c.rectangle(827, 880, 6, 70); c.fill()


def draw_clock(c, t):
    x, y = 788.0, 990.0
    sh = 5 * math.sin(t * 60) if ringing(t) else 0
    rg = ringing(t)
    if rg:
        glow(c, x + 40, y - 20, 120, (1.0, 0.3, 0.25), 0.35)
    A.rr(c, x + sh, y - 50, 84, 52, 10); c.set_source_rgba(0.12, 0.1, 0.1, 1); c.fill()
    A.rr(c, x + sh, y - 50, 84, 52, 10); c.set_source_rgba(*((1.0, 0.4, 0.3) if rg else OR), 1); c.set_line_width(3); c.stroke()
    text(c, clock_time(t), x + 42 + sh, y - 13, 32, (1.0, 0.45, 0.32) if rg else OR, 1, "bold")


def plus5(c, t):
    for tp in (1.45, 5.45):
        k = seg(t, tp, tp + 1.3)
        if 0 < k < 1:
            a = ease(seg(t, tp, tp + 0.2)) * (1 - ease(seg(t, tp + 1.0, tp + 1.3)))
            A.pill(c, "+5 MIN", 790, 900 - 30 * eout(k), min(1, k * 5), BLUE, (0.02, 0.05, 0.1), 30)


def scene1(c, t):
    bedroom(c, t)
    draw_clock(c, t)
    # DISCIPLINE torso angle: lying (-1.45) -> tries (2.0-3.0) -> pushed back -> sits (6.0-7.0) -> stands (9.4-10.4)
    lean = keys([(0, -1.45), (2.0, -1.45), (2.7, -0.9), (3.1, -0.9), (3.45, -1.45), (5.9, -1.45), (6.9, -0.55),
                 (8.0, -0.5), (8.5, -0.75), (8.9, 0.1), (9.4, 0.0)], t)
    strain = 0.06 * math.sin(t * 40) if 7.0 < t < 8.4 else 0
    lean += strain
    hip = keys([(0, (520.0, 990.0)), (9.4, (520.0, 990.0)), (10.4, (560.0, GROUND - 86 * S))], t)
    standk = ease(seg(t, 9.4, 10.4))
    feet_lie = ((88, -4), (86, 6))
    feet_std = ((-14, 86), (14, 86))
    feet = tuple((lerp(a[0], b[0], standk), lerp(a[1], b[1], standk)) for a, b in zip(feet_lie, feet_std))
    thr = ease(seg(t, 8.5, 8.95))
    hands = ((lerp(28, -10, thr) - 12 * standk, lerp(-12, -80, thr) + 135 * standk), (lerp(36, 40, thr), lerp(4, -90, thr) + 140 * standk))
    place(c, *hip)
    J = body(c, OR, lean, hands, feet, band=True)
    c.restore()
    # blanket over his legs while in bed
    ba = 1 - ease(seg(t, 9.3, 9.8))
    if ba > 0:
        bx = hip[0] + 20; c.set_source_rgba(0.18, 0.32, 0.55, ba)
        A.rr(c, bx, 975, 220, 50, 18); c.fill()
    hd = (hip[0] + S * (math.sin(lean) * 62 + math.sin(lean) * 28), hip[1] + S * (-math.cos(lean) * 90))
    tag(c, "DISCIPLINE", hd[0] - 50, hd[1] - 60, OR, 1)
    # SNOOZE sits on him, presses the clock, pushes him down, then gets thrown
    if t < 8.95:
        press = max(math.sin(math.pi * seg(t, 1.1, 1.6)), math.sin(math.pi * seg(t, 5.1, 5.6)))
        push = max(math.sin(math.pi * seg(t, 2.9, 3.6)), 0.6 * (7.0 < t < 8.5))
        sx = 600 + 18 * push; sy = 925 + 6 * math.sin(t * 2.0)
        slean = -0.15 * push + 0.25 * press - 0.1
        hands_s = ((-60 - 30 * push, 30 + 10 * push), (lerp(30, 120, press), lerp(40, 50, press)))
        place(c, sx, sy)
        body(c, BLUE, slean, hands_s, ((50, 40), (60, 52)), hat=True)
        c.restore()
        tag(c, "SNOOZE", sx + 50, sy - 220, BLUE, 1)
    fly_to_icon(c, "SNOOZE", t, 8.95, 10.2, (600, 925),
                lambda a: body(c, BLUE, 0.4, ((-40, -60), (40, -60)), ((-40, 70), (40, 70)), a=a, hat=True))
    plus5(c, t)


# ------------------------------------------------------------------ rainy room (scenes 2 to 4)
RNG = np.random.RandomState(4)
RAIN = [(RNG.uniform(210, 870), RNG.uniform(0, 1), RNG.uniform(0.7, 1.3)) for _ in range(70)]
CITY = [(RNG.uniform(220, 860), RNG.uniform(800, 940), RNG.uniform(0.3, 1)) for _ in range(60)]


def room(c, t, door=0.0, door_x=760.0):
    c.set_source_rgba(0.05, 0.07, 0.13, 1); c.rectangle(200, 545, 680, 435); c.fill()   # window glass
    for x, y, b in CITY:
        c.set_source_rgba(1.0, 0.8, 0.45, 0.25 + 0.3 * b * (0.7 + 0.3 * math.sin(t * 1.5 + x))); c.rectangle(x, y, 4, 4); c.fill()
    c.set_source_rgba(0.55, 0.7, 1.0, 0.35); c.set_line_width(2)
    for x, ph, sp in RAIN:
        y = 545 + ((ph + t * 0.9 * sp) % 1.0) * 400
        c.move_to(x, y); c.line_to(x - 6, y + 34); c.stroke()
    c.set_source_rgba(0.18, 0.2, 0.28, 1); c.set_line_width(10); c.rectangle(200, 545, 680, 435); c.stroke()
    c.move_to(540, 545); c.line_to(540, 980); c.stroke()
    c.set_source_rgba(0.06, 0.07, 0.1, 1); c.rectangle(0, GROUND, 1080, 400); c.fill()
    c.set_source_rgba(0.25, 0.28, 0.36, 1); c.set_line_width(3); c.move_to(0, GROUND); c.line_to(1080, GROUND); c.stroke()
    # wet floor reflection of the window
    c.set_source_rgba(0.35, 0.5, 0.9, 0.06); c.rectangle(200, GROUND + 10, 680, 120); c.fill()


def bubble(c, lines, x, y, col, k):
    if k <= 0:
        return
    sc = eob(k)
    A.font(c, 40, "bold"); w = max(c.text_extents(s)[4] for s in lines) + 50; h = 56 * len(lines) + 24
    c.save(); c.translate(x, y); c.scale(sc, sc)
    A.rr(c, -w / 2, -h, w, h, 22); c.set_source_rgba(0.95, 0.95, 0.98, 1); c.fill()
    c.move_to(-10, 0); c.line_to(18, 0); c.line_to(0, 26); c.close_path(); c.fill()
    for i, s in enumerate(lines):
        text(c, s, 0, -h + 58 + 56 * i, 40, col, 1, "bold")
    c.restore()


def scene2(c, t):
    room(c, t)
    # DISCIPLINE walks in from the left, stops when EXCUSES blocks, steps back, kicks
    dx = keys([(C1, 250.0), (12.6, 430.0), (16.0, 430.0), (16.3, 400.0), (16.6, 470.0), (17.6, 470.0), (18.6, 560.0)], t)
    walking = (C1 < t < 12.6) or (17.6 < t < 18.6)
    ph = t * 8
    kick = math.sin(math.pi * seg(t, 16.35, 16.95))
    feet = walkfeet(ph) if walking else ((-14, 86), (14, 86))
    if kick > 0:
        feet = (feet[0], (lerp(14, 105, kick), lerp(86, 10, kick)))
    lean = 0.08 if walking else (-0.2 * kick + 0.03 * math.sin(t * 2))
    hands = ((-28 - 10 * math.sin(ph) * walking, 56), (28 + 10 * math.sin(ph) * walking, 56)) if kick == 0 else ((-50, 20), (10, 10))
    place(c, dx, GROUND - 86 * S)
    body(c, OR, lean, hands, feet, band=True)
    c.restore()
    tag(c, "DISCIPLINE", dx, GROUND - 86 * S - 210, OR, 1)
    # EXCUSES steps in from the right, arms wide, wags a finger, gets kicked away
    if t < 16.75:
        ex = keys([(12.0, 1130.0), (13.0, 640.0)], t)
        wag = 0.25 * math.sin(t * 9) if 13.6 < t < 16.0 else 0
        place(c, ex, GROUND - 86 * S, S, -1)
        body(c, PURP, -0.05, ((-55, 0), (40 + 20 * wag, -60 + 40 * wag)), walkfeet(t * 8) if t < 13.0 else ((-16, 86), (16, 86)))
        c.restore()
        if ex < 900:
            tag(c, "EXCUSES", ex, GROUND - 86 * S - 210, PURP, 1)
        k = seg(t, 13.6, 13.9) if t < 16.0 else 1 - seg(t, 16.0, 16.3)
        bubble(c, ["I'LL SAVE", "NEXT MONTH."], 700, GROUND - 86 * S - 260, PURP, k)
    fly_to_icon(c, "EXCUSES", t, 16.75, 18.1, (640, GROUND - 86 * S),
                lambda a: body(c, PURP, -0.4, ((-40, -60), (40, -60)), ((-40, 70), (40, 70)), a=a))


def scene3(c, t):
    room(c, t)
    # SCROLLING grabs his arm from behind; tug; DISCIPLINE throws him over his shoulder
    dx = 560.0 + 12 * math.sin(t * 7) * (19.6 < t < 24.0)
    tug = 19.4 < t < 24.2
    lean = keys([(C2, 0.05), (19.4, 0.05), (19.8, 0.35), (24.0, 0.35), (24.3, -0.25), (24.9, 0.45), (25.5, 0.05)], t)
    if tug:
        lean += 0.05 * math.sin(t * 11)
    ph = t * 6
    feet = ((26, 86), (-30, 86)) if t < 24.0 else ((-14, 86), (24, 86))
    throw = seg(t, 24.2, 25.0)
    if t < 24.2:
        hands = ((-62, 14), (30, 40))
    else:
        hands = ((lerp(-62, 10, eout(throw)), lerp(14, -110, eout(throw)) + 130 * seg(t, 25.0, 25.5)),
                 (lerp(-40, 30, eout(throw)), lerp(-60, -100, eout(throw)) + 150 * seg(t, 25.0, 25.5)))
    place(c, dx, GROUND - 86 * S)
    body(c, OR, lean, hands, feet, band=True)
    c.restore()
    tag(c, "DISCIPLINE", dx, GROUND - 86 * S - 210, OR, 1)
    # caption
    ka = ease(seg(t, 20.4, 20.8)); kb = ease(seg(t, 21.4, 21.8)); out = 1 - ease(seg(t, 24.0, 24.4))
    if ka * out > 0:
        text(c, "EVEN WHEN", 540, 640, 58, WHITE, ka * out, "bold")
    if kb * out > 0:
        text(c, "IT'S HARD...", 540, 705, 66, GOLD, kb * out, "bold")
    # SCROLLING
    if t < 24.2:
        sx = keys([(C2, -120.0), (19.4, 380.0)], t)
        pull = 0.25 + 0.06 * math.sin(t * 11) if tug else 0.0
        place(c, sx, GROUND - 86 * S)
        body(c, RED, -pull, ((95, -10), (35, 10)), ((30, 86), (-40, 86)) if tug else walkfeet(t * 8), phone=True)
        c.restore()
        if sx > 120:
            tag(c, "SCROLLING", sx - 30, GROUND - 86 * S - 210, RED, 1)
    elif t < 26.6:
        k = seg(t, 24.2, 24.95)
        if k < 1:   # arc over his shoulder
            e = ease(k)
            ang = lerp(math.pi, 0, e)
            cx, cy = 540 + 190 * math.cos(ang), GROUND - 260 - 330 * math.sin(ang)
            place(c, cx, cy, S, 1, lerp(0, math.pi * 1.3, e))
            body(c, RED, 0, ((-40, -40), (40, -40)), ((-30, 80), (30, 80)), phone=True)
            c.restore()
        else:       # lands flat, bounces, phone skids
            bump = 10 * math.sin(math.pi * seg(t, 24.95, 25.25))
            place(c, 730, GROUND - 22 - bump, S, 1, -math.pi / 2)
            body(c, RED, 0, ((-30, 40), (20, 50)), ((-20, 86), (20, 86)), a=1 - ease(seg(t, 26.0, 26.6)), phone=False)
            c.restore()
            px = 730 + 90 * eout(seg(t, 24.95, 25.8))
            A.rr(c, px - 15, GROUND - 14, 30, 14, 4); c.set_source_rgba(0.75, 0.9, 1.0, 1 - ease(seg(t, 26.0, 26.6))); c.fill()
            if t > 26.0:
                x, y, zs = inv(*ICON["SCROLLING"][:2]); e = eout(seg(t, 26.0, 26.6))
                place(c, lerp(730, x, e), lerp(GROUND - 160, y, e), lerp(S, 0.62 / zs, e))
                body(c, RED, 0, ((-22, 52), (22, 52)), ((-12, 86), (12, 86)), a=0.75, phone=True)
                c.restore()
    if 24.95 < t < 25.3:
        glow(c, 730, GROUND - 20, 160, WHITE, 0.25 * (1 - seg(t, 24.95, 25.3)))


def scene4(c, t):
    room(c, t)
    # door on the right of the window
    dk = ease(seg(t, 29.6, 30.6))
    x0, y0, w, h = 690.0, GROUND - 400, 190.0, 400.0
    if dk > 0:
        glow(c, x0 + w / 2, y0 + h / 2, 520 * (0.5 + dk), (1.0, 0.78, 0.4), 0.55 * dk)
        c.set_source_rgba(1.0, 0.86, 0.55, dk); c.rectangle(x0, y0, w, h); c.fill()
        c.set_source_rgba(1.0, 0.78, 0.4, 0.25 * dk); c.move_to(x0, GROUND); c.line_to(x0 + w, GROUND); c.line_to(x0 - 260, GROUND + 260); c.line_to(x0 - 520, GROUND + 260); c.close_path(); c.fill()
    c.set_source_rgba(0.26, 0.18, 0.12, 1); c.rectangle(x0, y0, w * (1 - 0.82 * dk), h); c.fill()
    c.set_source_rgba(0.4, 0.3, 0.2, 1); c.set_line_width(8); c.rectangle(x0, y0, w, h); c.stroke()
    c.set_source_rgba(1.0, 0.8, 0.4, 1 - dk); c.arc(x0 + w * (1 - 0.82 * dk) - 24, y0 + h / 2, 8, 0, 6.3); c.fill()
    dx = keys([(C3, 420.0), (29.4, 660.0), (30.8, 660.0), (32.0, 800.0)], t)
    walking = t < 29.4 or t > 30.8
    ph = t * 8
    reach = math.sin(math.pi * seg(t, 29.3, 30.4))
    place(c, dx, GROUND - 86 * S)
    body(c, OR, 0.08, ((-26 - 10 * math.sin(ph) * walking, 56), (lerp(28, 75, reach), lerp(56, 0, reach))),
         walkfeet(ph) if walking else ((-14, 86), (14, 86)), a=1 - ease(seg(t, 31.4, 32.0)), band=True)
    c.restore()
    tag(c, "DISCIPLINE", dx, GROUND - 86 * S - 210, OR, 1 - ease(seg(t, 31.0, 31.4)))


# ------------------------------------------------------------------ scene 5: run at sunrise
def scene5(c, t):
    k = seg(t, C4, T)
    g = cairo.LinearGradient(0, 300, 0, GROUND)
    g.add_color_stop_rgba(0, 0.10, 0.08, 0.18, 1); g.add_color_stop_rgba(0.7, 0.55, 0.28, 0.25, 1); g.add_color_stop_rgba(1, 0.95, 0.55, 0.3, 1)
    c.set_source(g); c.rectangle(0, 0, 1080, GROUND); c.fill()
    sun = GROUND - 40 - 160 * ease(k)
    glow(c, 760, sun, 420, (1.0, 0.75, 0.4), 0.55)
    c.arc(760, sun, 70, 0, 6.3); c.set_source_rgba(1.0, 0.88, 0.6, 1); c.fill()
    # water + railing + lamps scrolling left
    c.set_source_rgba(0.2, 0.14, 0.2, 1); c.rectangle(0, GROUND - 80, 1080, 80); c.fill()
    off = (t * 520) % 300
    for i in range(6):
        x = i * 300 - off
        c.set_source_rgba(0.12, 0.08, 0.1, 1); c.rectangle(x, GROUND - 330, 10, 330); c.fill()
        glow(c, x + 5, GROUND - 340, 70, (1.0, 0.8, 0.5), 0.6)
    c.set_source_rgba(0.12, 0.08, 0.1, 1); c.set_line_width(6)
    c.move_to(0, GROUND - 120); c.line_to(1080, GROUND - 120); c.stroke()
    c.set_source_rgba(0.14, 0.1, 0.13, 1); c.rectangle(0, GROUND, 1080, 400); c.fill()
    c.set_source_rgba(1.0, 0.7, 0.45, 0.25); c.set_line_width(3)
    for i in range(10):
        x = i * 120 - (t * 520) % 120
        c.move_to(x, GROUND + 22); c.line_to(x + 40, GROUND + 22); c.stroke()
    c.set_source_rgba(0.9, 0.8, 0.95, 0.3); c.set_line_width(2)
    for x, ph, sp in RAIN[:40]:
        y = ((ph + t * 1.1 * sp) % 1.0) * GROUND
        c.move_to(x * 1.2, y); c.line_to(x * 1.2 - 8, y + 30); c.stroke()
    # runner
    ph = t * 10
    bob = abs(math.sin(ph)) * 10
    place(c, 420, GROUND - 82 * S - bob)
    body(c, OR, 0.3, ((-30 - 30 * math.sin(ph), 40), (30 + 30 * math.sin(ph), 30)), runfeet(ph), band=True)
    c.restore()
    tag(c, "DISCIPLINE", 440, GROUND - 82 * S - bob - 210, OR, 1)
    # title + savings bar
    ka = ease(seg(t, 33.4, 33.9)); kb = ease(seg(t, 34.4, 34.9))
    if ka > 0:
        text(c, "WE GET UP.", 540, 470, 72, WHITE, ka, "bold")
    if kb > 0:
        glow(c, 540, 540, 300, GOLD, 0.18 * kb)
        text(c, "ANYWAY.", 540, 565, 96, GOLD, kb, "bold")
    sb = ease(seg(t, 35.6, 36.0))
    if sb > 0:
        fill = ease(seg(t, 35.8, 39.0))
        A.rr(c, 290, 1270, 500, 26, 13); c.set_source_rgba(0.1, 0.08, 0.1, 0.8 * sb); c.fill()
        A.rr(c, 290, 1270, max(26, 500 * fill), 26, 13); c.set_source_rgba(*GOLD, sb); c.fill()
        text(c, "SAVINGS", 540, 1250, 30, WHITE, sb, "bold")
    fade = ease(seg(t, 39.0, 40.0))
    if fade > 0:
        c.set_source_rgba(1.0, 0.93, 0.8, 0.85 * fade); c.paint()


def draw(c, t):
    CUR[0] = "s1" if t < C1 else "room"
    sc = 1.0 + 0.015 * math.sin(t * 0.4)
    c.save(); c.translate(540, 960); c.scale(sc, sc); c.translate(-540, -960)
    if t < C4:
        cx, cy, zs, ox = Z[CUR[0]]
        c.translate(cx, cy); c.scale(zs, zs); c.translate(-ox, -cy)
    if t < C1:
        scene1(c, t)
    elif t < C2:
        scene2(c, t)
    elif t < C3:
        scene3(c, t)
    elif t < C4:
        scene4(c, t)
    else:
        scene5(c, t)
    c.restore()
    if t < C4:
        ghosts(c, t)
    # quick dip to black at each cut
    for cut in (C1, C2, C3):
        d = 1 - abs(t - cut) / 0.18
        if d > 0:
            c.set_source_rgba(0, 0, 0, d); c.paint()
    d = 1 - abs(t - C4) / 0.3
    if d > 0:
        c.set_source_rgba(1.0, 0.9, 0.7, d); c.paint()


EP = {"seconds": T, "draw": draw, "music": "m01_tense_cinematic.mp3", "music_vol": 0.5, "mark": "",
      "sfx": [(0.3, "register", 0.10), (1.45, "coin", 0.06), (4.4, "register", 0.10), (5.45, "coin", 0.06),
              (8.9, "whoosh", 0.22), (C1, "whoosh", 0.10), (16.5, "stomp", 0.18), (16.8, "whoosh", 0.18),
              (C2, "whoosh", 0.10), (24.3, "whoosh", 0.2), (24.95, "crash", 0.22), (C3, "whoosh", 0.10),
              (30.0, "chest", 0.15), (C4, "whoosh", 0.18), (34.4, "stomp", 0.12)]}

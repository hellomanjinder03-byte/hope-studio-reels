"""Remake of @51mons DhVrmhLKNa7 (60 s, 287K shares, 13.9M views, wordless 3D) 2026 / 2027 DOOR.
Original beats (frame sheet studied 28 Dec): a split screen, a dark teal '2026' half on the left and a bright cream
'2027' half on the right, a glowing vertical line between them. A chubby sloth holding a soda and a burger walks from
2026 through the line into 2027; he stops, looks at the food in his hands, turns back, reaches through the line and
drops the soda and the burger on the 2026 floor; he turns and walks on as the 2026 half slides away and only 2027 is
left. Two future versions of him arrive: one on a red mobility scooter with a pizza box who offers him a slice, and a
fit one with a headband and a dumbbell. He looks from one to the other; he gets the headband; the scooter one rolls
away; the fit one and he stand together, then only he is left, headband on; close up.
Our version (money, small changes only): our stick figure carries a SHOPPING bag and a credit card (DEBT); he drops
them on the 2026 side. His two futures: one sits on a cart buried in bills with a DEBT counter and offers him the card,
one jogs in with a headband and a coin jar (SAVED counter). He takes the headband, the cart rolls away, the fit future
steps into him and he holds the jar. End: LEAVE IT IN 2026."""
import math
import cairocffi as cairo
from ms import stick, glow, coin, seg, ease, eout, eob, clamp, lerp, GOLD, WHITE, text
from ms_eps.posekit import standp, walkp, draw_pose, mix
import arena as A

T = 28.0
S = 1.9
FL = 1240.0
DARK = (0.03, 0.1, 0.13); CREAM = (0.93, 0.87, 0.78)
INK = (0.1, 0.1, 0.13); RED = (0.9, 0.25, 0.25); ORANGE = (1.0, 0.5, 0.2); FGREY = (0.68, 0.69, 0.74)
BAG = (0.85, 0.3, 0.45); CARD = (0.25, 0.4, 0.85)


def DX(t):
    """x of the glowing line; the 2026 half slides away while he walks on"""
    return lerp(540, -60, ease(seg(t, 11.0, 12.6)))


# ---------------------------------------------------------------- set
def stage(c, t):
    dx = DX(t)
    c.set_source_rgb(*DARK); c.rectangle(0, 0, max(0, dx), 1920); c.fill()
    c.set_source_rgb(*CREAM); c.rectangle(dx, 0, 1080 - dx, 1920); c.fill()
    cx = (max(dx, 0) + 1080) / 2
    c.save(); c.rectangle(dx, 0, 1080 - dx, 1920); c.clip()
    glow(c, cx, FL - 360, 620, (1.0, 0.97, 0.9), 0.55)
    c.restore()
    # floors
    g = cairo.LinearGradient(0, FL, 0, 1920)
    g.add_color_stop_rgb(0, 0.05, 0.14, 0.17); g.add_color_stop_rgb(1, 0.01, 0.03, 0.04)
    c.set_source(g); c.rectangle(0, FL, max(0, dx), 1920 - FL); c.fill()
    g = cairo.LinearGradient(0, FL, 0, 1920)
    g.add_color_stop_rgb(0, 0.86, 0.79, 0.69); g.add_color_stop_rgb(1, 0.55, 0.48, 0.4)
    c.set_source(g); c.rectangle(dx, FL, 1080 - dx, 1920 - FL); c.fill()
    c.set_source_rgba(1, 1, 1, 0.18); c.set_line_width(2); c.move_to(0, FL); c.line_to(1080, FL); c.stroke()
    # the glowing line
    if dx > -40:
        fl = 0.85 + 0.15 * math.sin(t * 7)
        for w, a in ((40, 0.12), (16, 0.3), (5, 1.0)):
            c.set_source_rgba(1.0, 0.95, 0.82, a * fl); c.set_line_width(w); c.move_to(dx, 0); c.line_to(dx, 1920); c.stroke()


def years(c, t):
    dx = DX(t)
    text(c, "2026", dx - 270, 330, 96, (0.85, 0.88, 0.86), 1, "anton")
    text(c, "2027", lerp(810, 540, ease(seg(t, 11.0, 12.6))), 330, 96, INK, 1, "anton")


def ripple(c, t, y, t0):
    k = seg(t, t0, t0 + 0.7)
    if 0 < k < 1:
        for r in (0, 0.25):
            kk = clamp(k - r)
            c.set_source_rgba(1, 0.95, 0.75, 0.8 * (1 - kk)); c.set_line_width(4)
            c.save(); c.translate(DX(t), y); c.scale(0.35, 1); c.arc(0, 0, 30 + 170 * kk, 0, 2 * math.pi); c.restore(); c.stroke()


# ---------------------------------------------------------------- props
def bag(c, x, y, rot=0.0, a=1.0, lab=True):
    c.save(); c.translate(x, y); c.rotate(rot)
    c.set_source_rgba(*INK, a); c.set_line_width(4); c.arc(0, 6, 14, math.pi, 2 * math.pi); c.stroke()
    A.rr(c, -36, 6, 72, 64, 6); c.set_source_rgba(*INK, a); c.fill()
    A.rr(c, -33, 9, 66, 58, 5); c.set_source_rgba(*BAG, a); c.fill()
    if lab:
        text(c, "SALE", 0, 46, 18, WHITE, a, "bold")
    c.restore()


def card(c, x, y, rot=0.0, a=1.0, sc=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc)
    A.rr(c, -30, -19, 60, 38, 6); c.set_source_rgba(*INK, a); c.fill()
    A.rr(c, -28, -17, 56, 34, 5); c.set_source_rgba(*CARD, a); c.fill()
    c.set_source_rgba(1.0, 0.8, 0.3, a); c.rectangle(-20, -8, 12, 9); c.fill()
    c.set_source_rgba(1, 1, 1, 0.6 * a); c.rectangle(-20, 7, 36, 3); c.fill()
    c.restore()


def jar(c, x, y, fill, t, a=1.0):
    """glass jar, base centre (x, y); fill 0..1 of gold"""
    w, h = 74, 96
    glow(c, x, y - h / 2, 110, GOLD, 0.3 * a * (0.4 + fill))
    c.save()
    A.rr(c, x - w / 2, y - h, w, h, 14); c.set_source_rgba(0.85, 0.92, 0.95, 0.35 * a); c.fill_preserve()
    c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    fh = (h - 12) * clamp(fill)
    if fh > 0:
        A.rr(c, x - w / 2 + 6, y - 6 - fh, w - 12, fh, 8); c.set_source_rgba(*GOLD, a); c.fill()
        for i in range(int(fh / 14)):
            c.set_source_rgba(0.75, 0.52, 0.08, 0.7 * a); c.set_line_width(2)
            c.move_to(x - w / 2 + 10, y - 12 - i * 14); c.line_to(x + w / 2 - 10, y - 12 - i * 14); c.stroke()
    c.set_source_rgba(*INK, a); c.rectangle(x - w / 2 + 4, y - h - 10, w - 8, 12); c.fill()
    c.restore()


def headband(c, head, s, a=1.0, flap=0.0, face=1):
    hx, hy = head; r = 19 * s
    c.save(); c.arc(hx, hy, r, 0, 2 * math.pi); c.clip()
    c.set_source_rgba(*ORANGE, a); c.rectangle(hx - r, hy - r * 0.55, 2 * r, r * 0.42); c.fill()
    c.restore()
    c.set_source_rgba(*ORANGE, a); c.set_line_width(5 * s / 1.6); c.set_line_cap(cairo.LINE_CAP_ROUND)
    bx = hx - face * r * 0.95
    for k in (0, 1):
        c.move_to(bx, hy - r * 0.35); c.line_to(bx - face * (22 + 6 * k) * s / 1.6, hy - r * 0.2 + (10 + 10 * k) * s / 1.6 + flap * (1 - 2 * k)); c.stroke()


def qmark(c, x, y, k):
    if 0 < k:
        c.save(); c.translate(x, y); s = eob(min(1, k * 2)); c.scale(s, s)
        text(c, "?", 0, 0, 64, INK, 1, "anton"); c.restore()


# ---------------------------------------------------------------- hero
def hero_pose(t):
    """returns pose, face, x"""
    if t < 1.3:
        return standp(250, FL, 1, 0.03 + 0.01 * math.sin(t * 3), ((-12, 64), (18, 58)), S), 1
    if t < 4.1:
        k = seg(t, 1.3, 4.1); x = lerp(250, 720, k)
        return walkp(x, FL, 1, (t - 1.3) * 7.5, S, 0.06, 16, ((-12 - 14 * math.sin((t - 1.3) * 7.5), 64), (18 + 10 * math.sin((t - 1.3) * 7.5), 58))), 1
    if t < 6.8:
        a = standp(720, FL, 1, 0.04, ((-12, 64), (18, 58)), S)
        b = standp(720, FL, 1, 0.2, ((26, 26), (36, 18)), S)
        k = ease(seg(t, 4.7, 5.5))
        p = mix(a, b, k)
        # raise the card a little higher to look at it
        r = ease(seg(t, 5.6, 6.1)) * (1 - ease(seg(t, 6.5, 6.8)))
        p["hR"] = (p["hR"][0] + 6 * r, p["hR"][1] - 22 * r)
        return p, 1
    if t < 8.6:
        k = seg(t, 7.0, 8.6); x = lerp(720, 610, k)
        if t < 7.0:
            return standp(720, FL, -1, 0.06, ((14, 40), (20, 40)), S), -1
        return walkp(x, FL, -1, (t - 7.0) * 7.5, S, 0.06, 12, ((16, 40), (22, 38))), -1
    if t < 10.7:
        a = standp(610, FL, -1, 0.06, ((16, 40), (22, 38)), S)
        b = standp(610, FL, -1, 0.3, ((100, 4), (96, 14)), S)
        k = ease(seg(t, 8.6, 9.2)) * (1 - ease(seg(t, 9.6, 10.1)))
        p = mix(a, b, k)
        dust = math.sin(t * 26) * 8 * math.sin(math.pi * seg(t, 10.0, 10.6))
        if t > 9.9:
            p["hL"] = (p["hL"][0] + dust, p["hL"][1] - 20 * math.sin(math.pi * seg(t, 10.0, 10.6)))
            p["hR"] = (p["hR"][0] - dust, p["hR"][1] - 22 * math.sin(math.pi * seg(t, 10.0, 10.6)))
        return p, -1
    if t < 12.5:
        if t < 10.85:
            return standp(610, FL, 1, 0.04, None, S), 1
        x = lerp(610, 540, seg(t, 10.85, 12.5))
        return walkp(x, FL, 1, (t - 10.85) * 7.5, S, 0.08, 18), 1
    # in 2027: he watches his two futures
    face = 1
    if 13.3 <= t < 16.0 or 17.0 <= t < 17.9:
        face = -1
    look = 0.04 + 0.03 * math.sin(t * 2.2)
    hands = None
    if t >= 19.25:   # hands up to the headband, then down
        r = math.sin(math.pi * seg(t, 19.25, 20.1))
        hands = ((lerp(-14, 6, r), lerp(62, -56, r)), (lerp(14, 26, r), lerp(62, -50, r)))
    if t >= 23.0:    # he holds the jar
        hk = ease(seg(t, 23.0, 23.4))
        hands = ((lerp(-14, 30, hk), lerp(62, 44, hk)), (lerp(14, 44, hk), lerp(62, 48, hk)))
    x = 540
    if t >= 26.4:
        k = seg(t, 26.4, 28.0)
        return walkp(lerp(540, 640, k), FL, 1, (t - 26.4) * 9, S, 0.12, 20, ((30, 44), (44, 48))), 1
    return standp(x, FL, face, look, hands, S), face


def hero(c, t):
    p, face = hero_pose(t)
    J = draw_pose(c, p, face, S, WHITE)
    hL, hR = J["hands"]
    # props in his hands until he lets go at 9.25
    if t < 9.25:
        sw = 0.12 * math.sin(t * 7.5) if (1.3 < t < 4.1 or 7 < t < 8.6) else 0.04 * math.sin(t * 3)
        bag(c, hL[0], hL[1], sw)
        card(c, hR[0] + 10 * face, hR[1] - 4, -0.2 * face)
        if 5.6 < t < 6.9:
            k = ease(seg(t, 5.6, 6.0)) * (1 - seg(t, 6.6, 6.9))
            text(c, "DEBT", hR[0] + 40 * face, hR[1] - 50, 34, RED, k, "anton")
    if t >= 19.25:
        headband(c, J["head"], S, 1, 4 * math.sin(t * 6), face)
    if t >= 23.0:
        jar(c, (hL[0] + hR[0]) / 2 + 6, max(hL[1], hR[1]) + 40, saved_fill(t), t)
    return J


def dropped(c, t):
    """bag and card fall on the 2026 floor and slide away with it"""
    if t < 9.25:
        return
    off = DX(t) - 540
    k = seg(t, 9.25, 9.65)
    bx = 470 + off; by = lerp(FL - 120, FL - 70, k * k)
    bag(c, bx - 10 * k, by, lerp(0, -0.35, k) if k < 1 else -0.35 + 0.05 * math.sin(math.pi * seg(t, 9.65, 9.9)))
    kc = seg(t, 9.25, 10.05)
    cx = 450 + off - 40 * kc + 25 * math.sin(kc * 9) * (1 - kc)
    cy = lerp(FL - 125, FL - 10, kc)
    card(c, cx, cy, 0.6 * math.sin(kc * 10) * (1 - kc), 1, lerp(1, 0.95, kc))


# ---------------------------------------------------------------- the two futures
DEBT_T0, SAVE_T0 = 13.6, 15.4
BILL_DROPS = [14.0 + i * 0.55 for i in range(14)]


def debt_x(t):
    return lerp(-260, 220, eout(seg(t, 12.8, 14.3))) - 520 * ease(seg(t, 20.0, 21.6)) ** 1.3


def debt_future(c, t):
    x = debt_x(t)
    if x < -320:
        return
    a = 1.0
    # cart
    by = FL - 62
    A.rr(c, x - 120, by - 20, 240, 40, 8); c.set_source_rgb(*INK); c.fill()
    A.rr(c, x - 116, by - 16, 232, 32, 6); c.set_source_rgb(0.75, 0.2, 0.22); c.fill()
    roll = (x / 30.0)
    for wx in (x - 78, x + 78):
        c.arc(wx, FL - 26, 26, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
        c.arc(wx, FL - 26, 10, 0, 2 * math.pi); c.set_source_rgb(0.6, 0.6, 0.65); c.fill()
        c.set_source_rgb(0.6, 0.6, 0.65); c.set_line_width(3)
        c.move_to(wx + math.cos(roll) * 20, FL - 26 + math.sin(roll) * 20); c.line_to(wx - math.cos(roll) * 20, FL - 26 - math.sin(roll) * 20); c.stroke()
    # pile of bills behind him, growing
    n = 6 + sum(1 for b in BILL_DROPS if t > b + 0.4)
    for i in range(n):
        px = x - 70 + ((i * 37) % 50) - 25; py = by - 26 - i * 13
        c.save(); c.translate(px, py); c.rotate(((i * 53) % 21 - 10) * 0.02)
        c.set_source_rgb(*INK); c.rectangle(-46, -9, 92, 18); c.fill()
        c.set_source_rgb(0.96, 0.95, 0.92); c.rectangle(-44, -7, 88, 14); c.fill()
        c.set_source_rgb(*RED); c.rectangle(-36, -2, 22, 4); c.fill()
        c.restore()
    for b in BILL_DROPS:   # a new bill floats down onto the pile
        k = seg(t, b, b + 0.4)
        if 0 < k < 1 and t < 20.0:
            i = sum(1 for bb in BILL_DROPS if t > bb + 0.4) + 6
            py = lerp(FL - 540, by - 26 - i * 13, k * k); px = x - 70 + 30 * math.sin(k * 7)
            c.save(); c.translate(px, py); c.rotate(0.5 * math.sin(k * 8))
            c.set_source_rgb(*INK); c.rectangle(-46, -9, 92, 18); c.fill()
            c.set_source_rgb(0.96, 0.95, 0.92); c.rectangle(-44, -7, 88, 14); c.fill()
            c.set_source_rgb(*RED); c.rectangle(-36, -2, 22, 4); c.fill(); c.restore()
    # shopping bags on the cart
    bag(c, x + 85, by - 88, 0.1, 1, False)
    # him, sitting heavy, facing right
    hip = (x - 10, by - 30)
    sh = (hip[0] + 4, hip[1] - 100)
    offer = ease(seg(t, 14.3, 14.9)) * (1 - ease(seg(t, 19.6, 20.1)))
    wig = math.sin(t * 9) * 8 * offer * (1 if 16.6 < t < 19.6 else 0.4)
    hR = (lerp(sh[0] + 40, sh[0] + 120, offer), lerp(sh[1] + 70, sh[1] + 30, offer) + wig)
    hL = (sh[0] + 30, sh[1] + 72)
    fe = [(x + 52, by - 24), (x + 62, by - 22)]
    J = stick(c, hip, sh, [hL, hR], fe, 1.8, FGREY, lbend=(-1, -1), abend=(1, 1))
    # belly
    c.save(); c.translate(hip[0] + 30, hip[1] - 46); c.scale(1, 1.15)
    c.arc(0, 0, 46, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
    c.arc(0, 0, 41, 0, 2 * math.pi); c.set_source_rgb(*FGREY); c.fill(); c.restore()
    if offer > 0.05:
        card(c, J["hands"][1][0] + 14, J["hands"][1][1] - 6, -0.25 + 0.1 * math.sin(t * 9) * (1 if 16.6 < t < 19.6 else 0), offer)
    # DEBT counter
    ca = ease(seg(t, DEBT_T0, DEBT_T0 + 0.4)) * (1 - seg(t, 20.2, 20.8))
    if ca > 0:
        v = int(lerp(18400, 26900, seg(t, DEBT_T0, 20.0)) / 100) * 100
        text(c, "DEBT", max(150, x), FL - 640, 30, RED, ca, "bold")
        text(c, f"${v:,}", max(150, x), FL - 580, 56, RED, ca, "anton")


def saved_fill(t):
    return lerp(0.25, 0.95, seg(t, SAVE_T0, 25.5))


JAR_DROPS = [SAVE_T0 + 0.5 + i * 0.45 for i in range(22)]


def fit_x(t):
    return lerp(1240, 810, eout(seg(t, 15.0, 16.6))) - lerp(0, 270, ease(seg(t, 21.6, 23.0)))


def fit_future(c, t):
    if t < 15.0 or t > 23.4:
        return
    x = fit_x(t)
    fade = 1 - seg(t, 22.9, 23.4)
    moving = (15.0 < t < 16.6) or (21.6 < t < 23.0)
    hands = ((-30, 44), (-44, 48))
    if moving:
        p = walkp(x, FL, -1, t * 10, S * 1.05, 0.1, 14, hands)
    else:
        b = abs(math.sin(t * 5)) * 6          # bounces on his toes
        p = standp(x, FL - b, -1, 0.05, hands, S * 1.05)
        if 18.5 < t < 19.3:                   # the toss
            r = math.sin(math.pi * seg(t, 18.5, 19.1))
            p["hR"] = (p["hR"][0] - 30 * r, p["hR"][1] - 80 * r)
    J = draw_pose(c, p, -1, S * 1.05, WHITE, fade)
    if t < 18.6:
        headband(c, J["head"], S * 1.05, fade, 4 * math.sin(t * 6), -1)
    else:
        # he keeps one on too: a second band appears on him after the toss
        headband(c, J["head"], S * 1.05, fade * ease(seg(t, 19.0, 19.4)), 4 * math.sin(t * 6), -1)
    hL, hR = J["hands"]
    jx, jy = (hL[0] + hR[0]) / 2 - 4, max(hL[1], hR[1]) + 40
    if t < 22.9:
        jar(c, jx, jy, saved_fill(t), t, fade)
        for d in JAR_DROPS:
            k = seg(t, d, d + 0.35)
            if 0 < k < 1:
                coin(c, jx, lerp(jy - 340, jy - 80, k * k), 14, fade, t * 8)
    if t > 22.6:
        glow(c, x, FL - 180, 260, (1, 0.95, 0.75), 0.7 * math.sin(math.pi * seg(t, 22.6, 23.6)))
    # SAVED counter over the jar
    ca = ease(seg(t, SAVE_T0, SAVE_T0 + 0.4)) * fade
    if ca > 0:
        v = int(lerp(6000, 12000, seg(t, SAVE_T0, 25.5)) / 100) * 100
        text(c, "SAVED", min(860, x), FL - 640, 30, (0.75, 0.55, 0.05), ca, "bold")
        text(c, f"${v:,}", min(860, x), FL - 580, 56, (0.75, 0.55, 0.05), ca, "anton")


def toss(c, t):
    k = seg(t, 18.6, 19.25)
    if 0 < k < 1:
        p0 = (fit_x(t) - 50, FL - 360); p1 = (540 - 4, FL - 84 * S - 96 * S - 28 * S)
        x = lerp(p0[0], p1[0], k); y = lerp(p0[1], p1[1], k) - 170 * math.sin(math.pi * k)
        c.save(); c.translate(x, y); c.rotate(k * 9)
        c.set_source_rgb(*ORANGE); c.set_line_width(8); c.save(); c.scale(1, 0.45); c.arc(0, 0, 26, 0, 2 * math.pi); c.restore(); c.stroke()
        c.restore()


def hero_counter(c, t):
    ca = ease(seg(t, 23.2, 23.6)) * (1 - seg(t, 24.4, 24.8))
    if ca > 0:
        v = int(lerp(6000, 12000, seg(t, SAVE_T0, 25.5)) / 100) * 100
        text(c, f"${v:,}", 540, FL - 610, 56, (0.75, 0.55, 0.05), ca, "anton")


def draw(c, t):
    z = 1 + 0.22 * ease(seg(t, 23.4, 28.0))
    c.save(); c.translate(540, FL - 200); c.scale(z, z); c.translate(-540, -(FL - 200))
    stage(c, t)
    c.restore()
    years(c, t)
    ka = 1 - seg(t, 4.2, 4.7)
    if ka > 0:
        A.rr(c, 170, 418, 740, 136, 24); c.set_source_rgba(0.02, 0.05, 0.07, 0.88 * ka); c.fill()
        text(c, "WHAT ARE YOU CARRYING", 540, 470, 46, WHITE, ka, "anton")
        text(c, "INTO 2027?", 540, 528, 46, GOLD, ka, "anton")
    c.save(); c.translate(540, FL - 200); c.scale(z, z); c.translate(-540, -(FL - 200))
    ripple(c, t, FL - 150, 2.85); ripple(c, t, FL - 170, 8.85)
    dropped(c, t)
    debt_future(c, t)
    fit_future(c, t)
    hero(c, t)
    toss(c, t)
    qmark(c, 760, FL - 400, seg(t, 6.0, 6.3) * (1 - seg(t, 6.7, 6.9)))
    c.restore()
    hero_counter(c, t)
    ka = ease(seg(t, 24.6, 25.0)); kb = ease(seg(t, 25.4, 25.8))
    if ka > 0:
        text(c, "LEAVE IT", 540, 500 - 10 * (1 - ka), 80, INK, ka, "anton")
        text(c, "IN 2026.", 540, 590 - 10 * (1 - ka), 80, (0.8, 0.55, 0.05), ka, "anton")
    if kb > 0:
        text(c, "Not the year. The habits.", 540, 660, 38, INK, kb, "bold")
    if t > T - 0.4:
        c.set_source_rgba(0.02, 0.02, 0.03, seg(t, T - 0.4, T) * 0.6); c.paint()


SFX = [(2.85, "whoosh", 0.08), (9.6, "stomp", 0.06), (9.95, "coin", 0.04), (11.0, "whoosh", 0.08),
       (12.8, "pedal", 0.05), (18.6, "whoosh", 0.06), (22.8, "coins_pour", 0.06), (20.0, "pedal", 0.04)]
SFX += [(d + 0.35, "coin", 0.025) for d in JAR_DROPS[::2]]
EP = {"seconds": T, "draw": draw, "music": "m05_ambient_piano.mp3", "music_vol": 0.5, "mark": "", "sfx": SFX}

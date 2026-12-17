"""Remake of @pathlightvisuals Dgam5yKBsvn (2.8M views) "Can he reach 5?": a man on a pull up bar does two easy reps;
EGO (grey, sunglasses) walks in and hangs on his ankles, then TALENT (blue) joins; they laugh, the strain creeps red up
his legs, he is stuck on 2/5 and cries; then he snaps, powers through 3, 4 and 5 with both of them hanging on, they drop
to the floor, he lands between them, glowing. Our differences: he turns GOLD (not red) when he breaks through, a
skyline at night, our counter style, and the closing question WHAT KEPT HIM GOING?"""
import math
import numpy as np
import cairocffi as cairo
from ms import stick, glow, label, seg, ease, eout, eob, clamp, lerp, GOLD, WHITE, GREY, text
import arena as A

T = 38.0
FLOOR = 1330
BAR_Y = 700
HX = 480
P1, P2 = 300, 660
S = 1.5; SE = 1.45
REDC = (0.93, 0.24, 0.2)
EGO_C = (0.58, 0.6, 0.65); TAL_C = (0.45, 0.62, 0.98)
BREAK = 22.8
EGO_GRAB, TAL_GRAB = 3.5, 9.0
LETGO = 34.0
REPS = [(0.3, 0.8, 1.2), (1.4, 1.9, 2.3), (23.2, 25.0, 25.8), (26.0, 28.4, 29.2), (29.4, 33.8, 34.4)]
FAILS = [(5.0, 6.2, 0.16), (11.0, 12.5, 0.13), (14.0, 15.5, 0.1), (17.0, 18.5, 0.08)]


def lift(t):
    """0 dead hang, 1 chin over the bar"""
    for a, top, b in REPS:
        if a <= t < top:
            k = seg(t, a, top)
            return ease(k) if top - a < 1 else ease(k) * (1 - 0.05 * math.sin(k * 30))
        if top <= t < b:
            return 1 - ease(seg(t, top, b))
    for a, b, h in FAILS:
        if a <= t < b:
            return h * math.sin(math.pi * seg(t, a, b))
    return 0.0


def reps_done(t):
    return sum(1 for a, top, b in REPS if t >= top)


def strain(t):
    if t < EGO_GRAB: return 0.0
    return min(0.55, 0.2 * ease(seg(t, EGO_GRAB, 8)) + 0.35 * ease(seg(t, TAL_GRAB, 20)))


def hero_geo(t):
    u = lift(t)
    shake = math.sin(t * 47) * 3 * (1 if (EGO_GRAB < t < 22.6 or 23.2 < t < LETGO) else 0)
    if t >= LETGO + 0.4:   # drops and lands between them
        k = seg(t, LETGO + 0.4, LETGO + 0.8)
        hipy = lerp(BAR_Y + 78 + 105, FLOOR - 120, k * k)
        if t > LETGO + 0.8:
            hipy = FLOOR - 120 + 18 * math.exp(-(t - LETGO - 0.8) * 8) * math.cos((t - LETGO - 0.8) * 25)
        sh = (HX, hipy - 105); hip = (HX, hipy)
        armk = ease(seg(t, LETGO + 0.4, LETGO + 0.9))
        hands = ((HX - lerp(60, 70, armk), lerp(BAR_Y, hipy - 20, armk)), (HX + lerp(60, 70, armk), lerp(BAR_Y, hipy - 20, armk)))
        feet = ((HX - 40, FLOOR - 2), (HX + 40, FLOOR - 2))
        return hip, sh, hands, feet
    shy = BAR_Y + lerp(78, -15, u)
    sh = (HX + shake, shy); hip = (HX + shake * 1.5, shy + 105)
    sw = math.sin(t * 2.2) * 4
    feet = ((hip[0] - 14 + sw, hip[1] + 125), (hip[0] + 14 + sw, hip[1] + 125))
    hands = ((HX - 60, BAR_Y), (HX + 60, BAR_Y))
    return hip, sh, hands, feet


def hero_col(t, feet_y, head_y):
    gold = ease(seg(t, BREAK, BREAK + 0.4))
    r = strain(t) * (1 - gold)
    th = feet_y - r * (feet_y - head_y) * 1.25

    def f(x, y):
        base = REDC if (r > 0 and y > th) else WHITE
        return tuple(lerp(base[i], (1.0, 0.8, 0.3)[i], gold) for i in range(3))
    return f


def eyes(c, hd, s, mode, t):
    x, y = hd
    c.set_source_rgb(0.05, 0.05, 0.07); c.set_line_width(3.5 * s / 1.5)
    if mode == "calm":
        c.arc(x - 8, y - 3, 3.4, 0, 6.3); c.arc(x + 8, y - 3, 3.4, 0, 6.3); c.fill()
        c.arc(x, y + 6, 7, 0.3, math.pi - 0.3); c.stroke()
    elif mode == "strain":
        for sx in (-1, 1):
            c.move_to(x + sx * 4, y - 6); c.line_to(x + sx * 13, y - 2); c.stroke()
        c.move_to(x - 9, y + 9); c.line_to(x + 9, y + 9); c.stroke()
        for k in range(4): c.move_to(x - 7 + k * 5, y + 6); c.line_to(x - 7 + k * 5, y + 12); c.stroke()
    elif mode == "cry":
        c.arc(x - 8, y - 3, 3.4, 0, 6.3); c.arc(x + 8, y - 3, 3.4, 0, 6.3); c.fill()
        c.arc(x, y + 14, 7, math.pi + 0.3, -0.3); c.stroke()
    elif mode == "fierce":
        for sx in (-1, 1):
            c.move_to(x + sx * 3, y - 5); c.line_to(x + sx * 14, y - 10); c.stroke()
            c.arc(x + sx * 8, y - 1, 3, 0, 6.3); c.fill()
        c.move_to(x - 8, y + 9); c.line_to(x + 8, y + 9); c.stroke()


def shades(c, hd):
    x, y = hd
    c.set_source_rgb(0.05, 0.05, 0.07)
    A.rr(c, x - 19, y - 9, 17, 11, 4); c.fill(); A.rr(c, x + 2, y - 9, 17, 11, 4); c.fill()
    c.set_line_width(3); c.move_to(x - 4, y - 5); c.line_to(x + 4, y - 5); c.stroke()


def sidekick(c, t, who):
    """EGO or TALENT: laughs at the side, walks in, hangs on his ankle, lifted with him, drops to the floor"""
    col = EGO_C if who == "EGO" else TAL_C
    x0 = 695 if who == "EGO" else 780
    grab = EGO_GRAB if who == "EGO" else TAL_GRAB
    gx = 455 if who == "EGO" else 515
    sit_x = 330 if who == "EGO" else 635
    hip_stand = FLOOR - 124
    hip, sh, hands, feet = None, None, None, None
    hero = hero_geo(t)
    ank = hero[3][0] if who == "EGO" else hero[3][1]
    if t < grab - 1.1:
        bob = abs(math.sin(t * 9)) * 6
        hip = (x0, hip_stand + bob); sh = (x0 - 4, hip[1] - 102)
        hands = ((x0 - 30, hip[1] - 40), (x0 + 30, hip[1] - 40))   # hands on belly, laughing
        feet = ((x0 - 28, FLOOR - 2), (x0 + 28, FLOOR - 2))
        mode = "laugh"
    elif t < grab:
        k = seg(t, grab - 1.1, grab - 0.15); x = lerp(x0, gx, ease(k)); ph = k * 6 * math.pi
        hip = (x, hip_stand + abs(math.sin(ph)) * -8); sh = (x - 6, hip[1] - 102)
        reach = seg(t, grab - 0.4, grab)
        hands = ((lerp(x - 34, ank[0] - 6, reach), lerp(hip[1] - 30, ank[1], reach)), (lerp(x + 34, ank[0] + 6, reach), lerp(hip[1] - 30, ank[1], reach)))
        feet = ((x - 22 + 22 * math.sin(ph), FLOOR - 2 - 14 * max(0, math.sin(ph))), (x + 22 - 22 * math.sin(ph), FLOOR - 2 - 14 * max(0, -math.sin(ph))))
        mode = "laugh"
    elif t < LETGO:
        hy = max(ank[1] + 186, 0)
        hip = (gx + math.sin(t * 2.2) * 3, min(hy, FLOOR - 100)); sh = (gx, hip[1] - 102)
        hands = ((ank[0] - 6, ank[1] + 4), (ank[0] + 6, ank[1] + 4))
        fy = min(FLOOR - 2, hip[1] + 124)
        feet = ((gx - 26, fy), (gx + 26, fy))
        mode = "scared" if t > BREAK + 0.3 else "laugh"
    else:
        k = ease(seg(t, LETGO, LETGO + 0.6))
        hy0 = min(hero_geo(LETGO - 0.01)[3][0][1] + 186, FLOOR - 100)
        x = lerp(gx, sit_x, k)
        hip = (x, lerp(hy0, FLOOR - 26, seg(t, LETGO, LETGO + 0.4) ** 2)); lean = (1 if who == "EGO" else -1)
        sh = (x - lean * 30 * k, hip[1] - 100 + 10 * k + math.sin(t * 3) * 2)
        hands = ((x - 60 * k - 10, FLOOR - 10 - 60 * (1 - k)), (x + 60 * k + 10, FLOOR - 10 - 60 * (1 - k)))
        feet = ((x - 80 * k - 10, FLOOR - 2), (x + 80 * k + 10, FLOOR - 2))
        mode = "scared"
    J = stick(c, hip, sh, hands, feet, SE, col, lbend=(1, -1), abend=(1, -1))
    hd = J["head"]
    if who == "EGO":
        shades(c, hd)
    else:
        c.set_source_rgb(0.05, 0.05, 0.07); c.arc(hd[0] - 8, hd[1] - 3, 3.2, 0, 6.3); c.arc(hd[0] + 8, hd[1] - 3, 3.2, 0, 6.3); c.fill()
    c.set_source_rgb(0.05, 0.05, 0.07); c.set_line_width(3)
    if mode == "laugh":
        c.arc(hd[0], hd[1] + 7, 8, 0.2, math.pi - 0.2); c.close_path(); c.fill()
    else:
        c.arc(hd[0], hd[1] + 10, 5, 0, 6.3); c.stroke()
    return hd, mode


def counter(c, t):
    n = reps_done(t)
    fail = 20.0 <= t < 22.7
    done = n == 5
    changes = [top for a, top, b in REPS] + [20.0]
    pop = max([eob(seg(t, x, x + 0.25)) if x <= t < x + 0.25 else 1.0 for x in changes] + [0]) if any(x <= t < x + 0.25 for x in changes) else 1.0
    w = 190 if (fail or done) else 140
    c.save(); c.translate(860, 560); c.scale(pop, pop)
    bg = (0.85, 0.2, 0.18) if fail else (GOLD if done else (0.1, 0.11, 0.15))
    A.rr(c, -w / 2, -34, w, 68, 34); c.set_source_rgb(*bg); c.fill()
    c.set_source_rgba(1, 1, 1, 0.25); c.set_line_width(2); A.rr(c, -w / 2, -34, w, 68, 34); c.stroke()
    tc = (0.06, 0.06, 0.08) if done else WHITE
    off = -22 if (fail or done) else 0
    text(c, f"{n}/5", off, 18, 50, tc, 1, "anton")
    c.set_line_width(7); c.set_source_rgb(*tc); c.set_line_cap(1)
    if fail:
        c.move_to(30, -12); c.line_to(54, 12); c.move_to(54, -12); c.line_to(30, 12); c.stroke()
    if done:
        c.move_to(28, 2); c.line_to(39, 13); c.line_to(58, -12); c.stroke()
    c.restore()


def card(c, s, y, a, col=WHITE, size=66):
    from arena import font
    font(c, size, "anton"); w = c.text_extents(s)[4] + 60
    A.rr(c, 540 - w / 2, y - size - 2, w, size + 34, 20); c.set_source_rgba(0.02, 0.02, 0.04, 0.85 * a); c.fill()
    text(c, s, 540, y, size, col, a, "anton")


def bubble(c, s, x, y, a):
    if a <= 0: return
    label(c, s, x, y, 30, (0.9, 0.9, 0.95), a)


def rays(c, x, y, k, t):
    if k <= 0: return
    c.save(); c.translate(x, y); c.rotate(t * 0.4)
    for i in range(18):
        a0 = i * 2 * math.pi / 18
        c.move_to(0, 0); c.arc(0, 0, 1400, a0, a0 + 0.12); c.close_path()
        c.set_source_rgba(1, 0.8, 0.35, 0.28 * k); c.fill()
    c.restore()


SKY = []
_r = np.random.RandomState(4)
x = -20
while x < 1100:
    w = _r.randint(60, 140); h = _r.randint(180, 520); SKY.append((x, w, h, _r.randint(0, 999))); x += w + _r.randint(0, 10)


def background(c, t):
    g = cairo.LinearGradient(0, 0, 0, 1920); g.add_color_stop_rgb(0, 0.03, 0.04, 0.08); g.add_color_stop_rgb(0.65, 0.07, 0.08, 0.14); g.add_color_stop_rgb(1, 0.02, 0.02, 0.03)
    c.set_source(g); c.paint()
    for i in range(50):
        sx = (i * 197) % 1080; sy = (i * 131) % 700 + 220
        c.set_source_rgba(1, 1, 1, 0.15 + 0.15 * math.sin(t * 2 + i)); c.arc(sx, sy, 1.5, 0, 6.3); c.fill()
    for x, w, h, sd in SKY:
        c.set_source_rgb(0.06, 0.07, 0.11); c.rectangle(x, FLOOR - h, w, h); c.fill()
        rr = np.random.RandomState(sd)
        for k in range(int(w * h / 1800)):
            wx = x + 8 + rr.randint(0, max(1, w - 16)); wy = FLOOR - h + 10 + rr.randint(0, max(1, h - 20))
            c.set_source_rgba(0.95, 0.8, 0.5, 0.10 + 0.08 * rr.rand()); c.rectangle(wx, wy, 4, 6); c.fill()
    c.set_source_rgb(0.04, 0.045, 0.07); c.rectangle(0, FLOOR, 1080, 600); c.fill()
    for i in range(30):    # drifting dust
        x = (i * 173 + t * (8 + i % 5)) % 1080; y = (i * 311 - t * (14 + i % 7) * 2) % 1920
        c.set_source_rgba(0.7, 0.75, 0.9, 0.12); c.arc(x, y, 1.6 + (i % 3), 0, 6.3); c.fill()


def rig(c):
    glow(c, HX, FLOOR - 4, 260, (1, 0.85, 0.55), 0.12)
    for x in (P1, P2):
        c.set_source_rgb(0.28, 0.29, 0.33); c.rectangle(x - 9, BAR_Y - 30, 18, FLOOR - BAR_Y + 30); c.fill()
        c.set_source_rgb(0.5, 0.52, 0.57); c.rectangle(x - 6, BAR_Y - 30, 6, FLOOR - BAR_Y + 30); c.fill()
    c.set_source_rgb(0.75, 0.77, 0.82); c.rectangle(P1 - 9, BAR_Y - 6, P2 - P1 + 18, 12); c.fill()
    c.set_source_rgb(0.2, 0.21, 0.25); c.rectangle(P1 - 40, FLOOR - 8, P2 - P1 + 80, 12); c.fill()


def cam(t):
    k_in = ease(seg(t, 20.0, 20.6)) * (1 - ease(seg(t, 22.6, 23.0)))
    z = lerp(1.35 + 0.05 * seg(t, 0, 20) + 0.04 * seg(t, 23, 34), 2.6, k_in)
    cy = lerp(1015, 745, k_in)
    return HX if k_in > 0 else lerp(540, HX, 0), cy, z, k_in


def draw(c, t):
    background(c, t)
    cx, cy, z, k_in = cam(t)
    cx = lerp(540, HX, k_in)
    c.save(); c.translate(540, 960); c.scale(z, z); c.translate(-cx, -cy)
    rays(c, HX, BAR_Y + 120, (seg(t, BREAK, BREAK + 0.2) * (1 - seg(t, BREAK + 0.6, BREAK + 1.4))), t)
    rays(c, HX, BAR_Y + 80, (seg(t, 33.8, 34.0) * (1 - seg(t, 34.6, 35.6))), t)
    rig(c)
    hip, sh, hands, feet = hero_geo(t)
    gold = ease(seg(t, BREAK, BREAK + 0.4))
    if gold > 0:
        fl = 0.85 + 0.15 * math.sin(t * 11)
        glow(c, sh[0], sh[1] + 40, 260, (1, 0.7, 0.2), 0.45 * gold * fl)
    ego_hd = tal_hd = None
    if t >= LETGO:
        ego_hd, em = sidekick(c, t, "EGO"); tal_hd, tm = sidekick(c, t, "TALENT")
    colfn = hero_col(t, max(feet[0][1], feet[1][1]), sh[1] - 70)
    J = stick(c, hip, sh, hands, feet, S, WHITE, colfn=colfn, abend=(-1, 1), lbend=(1, -1))
    hd = J["head"]
    if t < EGO_GRAB + 0.3: mode = "calm"
    elif t < 20.0: mode = "strain"
    elif t < BREAK: mode = "cry"
    else: mode = "fierce"
    eyes(c, hd, S, mode, t)
    if mode == "cry":
        for j in range(4):
            ph = (t * 1.3 + j / 4) % 1
            for sx in (-1, 1):
                c.set_source_rgba(0.55, 0.8, 1, 1 - ph); c.arc(hd[0] + sx * 10, hd[1] + 2 + ph * 60, 3.5, 0, 6.3); c.fill()
    if t > 24.0 and t < LETGO + 3.5:   # steam off his head
        for j in range(5):
            ph = (t * 0.9 + j / 5) % 1
            c.set_source_rgba(0.85, 0.85, 0.9, 0.35 * (1 - ph)); c.arc(hd[0] + math.sin(ph * 6 + j) * 10, hd[1] - 30 - ph * 80, 8 + 14 * ph, 0, 6.3); c.fill()
    if 28.4 <= t < 29.1:   # ring pulse on 4/5
        k = seg(t, 28.4, 29.1); c.set_source_rgba(1, 0.75, 0.3, 1 - k); c.set_line_width(4)
        c.save(); c.translate(HX, BAR_Y + 10); c.scale(1, 0.25); c.arc(0, 0, 90 + 200 * k, 0, 6.3); c.restore(); c.stroke()
    if t < LETGO:
        ego_hd, em = sidekick(c, t, "EGO"); tal_hd, tm = sidekick(c, t, "TALENT")
    # their name tags
    for hd2, nm in (((ego_hd, "EGO"), (tal_hd, "TALENT")) if k_in < 0.2 else ()):
        from arena import font
        font(c, 18, "bold"); w = c.text_extents(nm)[4] + 18; tx = hd2[0] + (-34 if nm == "EGO" and EGO_GRAB <= t < LETGO else (34 if nm == "TALENT" and TAL_GRAB <= t < LETGO else 0))
        ty = hd2[1] - 44 if not (EGO_GRAB <= t < LETGO and nm == "EGO" or TAL_GRAB <= t < LETGO and nm == "TALENT") else hd2[1] + 66
        A.rr(c, tx - w / 2, ty - 18, w, 25, 8); c.set_source_rgba(0.03, 0.04, 0.07, 0.85); c.fill()
        label(c, nm, tx, ty, 18, (0.88, 0.9, 0.95))
    # laughs
    for at, who in ((1.0, "EGO"), (4.2, "EGO"), (6.6, "EGO"), (9.8, "TALENT"), (11.6, "EGO"), (13.2, "TALENT"), (15.6, "EGO"), (17.6, "TALENT")):
        a = seg(t, at, at + 0.2) * (1 - seg(t, at + 1.2, at + 1.5))
        if a > 0:
            h2 = ego_hd if who == "EGO" else tal_hd
            side = -1 if who == "EGO" else 1
            bubble(c, "HAHA", h2[0] + side * 100, h2[1] - 50 + math.sin(t * 14) * 4, a)
    if BREAK + 0.3 < t < LETGO:
        for h2 in (ego_hd, tal_hd):
            text(c, "!", h2[0] + 26, h2[1] - 30, 40, (1, 0.85, 0.4), 0.9, "anton")
    c.restore()
    # flashes
    fr = 1 - seg(t, EGO_GRAB, EGO_GRAB + 0.4) if t >= EGO_GRAB else 0
    if fr > 0: c.set_source_rgba(0.9, 0.1, 0.1, 0.25 * fr); c.paint()
    fw = 1 - seg(t, TAL_GRAB, TAL_GRAB + 0.4) if t >= TAL_GRAB else 0
    if fw > 0: c.set_source_rgba(1, 1, 1, 0.25 * fw); c.paint()
    fg = 1 - seg(t, BREAK, BREAK + 0.5) if t >= BREAK else 0
    if fg > 0: c.set_source_rgba(1, 0.85, 0.5, 0.35 * fg); c.paint()
    # hook, counter, closing question
    if t < 3.2:
        card(c, "CAN HE REACH 5?", 330, 1 - seg(t, 2.9, 3.2))
    counter(c, t)
    if t > LETGO + 1.2:
        a = seg(t, LETGO + 1.2, LETGO + 1.6)
        card(c, "WHAT KEPT HIM GOING?", 330, a)


EP = {"seconds": T, "draw": draw, "music": "m01_tense_cinematic.mp3", "music_vol": 0.45, "mark": "",
      "sfx": [(0.8, "coin", 0.35), (1.9, "coin", 0.35), (EGO_GRAB, "stomp", 0.4), (4.2, "laugh", 0.25), (TAL_GRAB, "stomp", 0.4),
              (9.8, "laugh", 0.22), (15.6, "laugh", 0.2), (20.3, "sigh", 0.45), (BREAK, "whoosh", 0.5), (25.0, "coin", 0.45),
              (28.4, "coin", 0.5), (33.8, "register", 0.7), (LETGO + 0.4, "stomp", 0.35), (LETGO + 0.8, "stomp", 0.5)]}

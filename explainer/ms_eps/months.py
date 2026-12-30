"""Remake of @soulmatevisuals DM8KohUq1Kq (10 s, 112K shares, 274K likes, 8.8M views) THE YEAR'S NOT OVER.
Original beats (frame sheet studied 31 Dec): black stage, huge white year numbers '2024 2025' lying on the floor at
the bottom; a white silhouette walks right across them towards a small column of month names January to December;
a wrecking ball on a chain marked 58% swings in from the top and smashes January to July, which flash red and fly
away; the man stops beside the column, August glows green; title types in at the top 'The year's not over.' then
'42% is still in your hands.' (42% in glowing green); the 58% ball keeps swinging slowly in the background; loop.
Our version (new year flip from the topic row, small changes only): floor numbers '2026 2027'; the column is 2026's
months in grey; the wrecking ball is marked 2026 and smashes ALL of them; 2027's twelve months light up green in their
place; title '2026 is over.' then '100% of 2027 is still in your hands.'; our twist: one gold coin drops beside each
month (one coin a month) while the ball keeps swinging. Wordless, 10 s loop."""
import math
import numpy as np
import arena as A
from ms import stick, glow, coin, seg, ease, eout, eob, clamp, lerp, GOLD, WHITE, text
from ms_eps.posekit import standp, walkp, draw_pose, mix

T = 10.0
FL = 1235.0                  # floor (feet)
S = 2.0                     # figure scale
COLX = 680.0                 # month column centre x
TOP, STEP = 520.0, 58.0      # first month baseline, row height
MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November",
       "December"]
GREEN = (0.2, 1.0, 0.62); RED = (1.0, 0.2, 0.42); DIM = (0.62, 0.63, 0.68)
HIT = 2.25                   # ball contact
PIV = (560.0, -260.0); LEN = 1110.0


def ball_ang(t):
    """swings in from the left, hits the column at HIT, then keeps swinging slowly"""
    if t < HIT:
        k = seg(t, 1.0, HIT)
        return lerp(-1.25, 0.12, k * k)             # accelerating fall
    a = 0.12 + 0.55 * math.sin((t - HIT) * 1.9) * math.exp(-(t - HIT) * 0.12)
    return a


def wrecking_ball(c, t):
    if t < 1.0:
        return
    a = ball_ang(t)
    bx, by = PIV[0] + math.sin(a) * LEN, PIV[1] + math.cos(a) * LEN
    al = 1.0 if t < HIT + 0.6 else lerp(1.0, 0.3, seg(t, HIT + 0.6, HIT + 1.6))
    # chain: little links
    n = 34
    for i in range(n):
        k = i / n
        x, y = lerp(PIV[0], bx, k), lerp(PIV[1], by, k)
        c.save(); c.translate(x, y); c.rotate(-a + (math.pi / 2 if i % 2 else 0))
        c.scale(1, 0.55); c.arc(0, 0, 9, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(0.72, 0.74, 0.78, 0.8 * al); c.set_line_width(3); c.stroke()
    c.arc(bx, by + 46, 48, 0, 2 * math.pi); c.set_source_rgba(0.06, 0.06, 0.08, al); c.fill_preserve()
    c.set_source_rgba(0.9, 0.9, 0.93, al); c.set_line_width(4); c.stroke()
    text(c, "2026", bx, by + 58, 30, WHITE, al, "bold")


def floor_years(c, t):
    # huge numbers lying on the floor, the left one fading into the dark like the original
    text(c, "2026", 250, FL + 132, 150, (0.5, 0.52, 0.56), 0.55, "anton")
    text(c, "2027", 690, FL + 132, 150, WHITE, 0.95, "anton")


def months(c, t):
    for i, m in enumerate(MON):
        y = TOP + i * STEP
        # 2026: grey, shattered by the ball
        hit = HIT + 0.02 * (6 - abs(i - 5))
        if t < hit:
            text(c, m, COLX, y, 40, DIM, 0.9, "bold")
        else:
            k = seg(t, hit, hit + 1.2)
            if k < 1:
                rnd = np.random.RandomState(i + 3)
                vx, vy, sp = rnd.uniform(220, 520), rnd.uniform(-260, -60), rnd.uniform(-5, 5)
                tt = (t - hit)
                c.save(); c.translate(COLX + vx * tt, y + vy * tt + 900 * tt * tt); c.rotate(sp * tt)
                glow(c, 0, -10, 90, RED, 0.35 * (1 - k))
                text(c, m, 0, 0, 40, RED, 1 - k, "bold")
                c.restore()
        # 2027: lights up green from the top
        on = HIT + 0.35 + i * 0.08
        k = seg(t, on, on + 0.35)
        if k > 0:
            pulse = 0.5 + 0.5 * math.sin(t * 3 - i * 0.5)
            glow(c, COLX, y - 11, 120, GREEN, (0.16 + 0.06 * pulse) * k)
            c.save(); c.translate(COLX, y - 11); s = eob(k); c.scale(s, s)
            text(c, m, 0, 11, 40, GREEN, k, "bold")
            c.restore()
        # one coin a month
        ck = seg(t, 5.3 + i * 0.27, 5.3 + i * 0.27 + 0.3)
        if ck > 0:
            cx = COLX + 175
            yy = lerp(y - 220, y - 12, eout(ck))
            coin(c, cx, yy, 15, min(1, ck * 2), (1 - ck) * 9)
            if ck >= 1:
                glow(c, cx, y - 12, 40, GOLD, 0.25 + 0.1 * math.sin(t * 4 + i))


def title(c, t):
    s1 = "2026 is over."
    n = int(len(s1) * seg(t, 3.7, 4.4))
    if n:
        text(c, s1[:n], 540, 320, 54, WHITE, 1, "bold")
    k = seg(t, 4.6, 5.1)
    if k > 0:
        A.font(c, 46, "bold")
        w1 = c.text_extents("100% of 2027 ")[4]; w2 = c.text_extents("is still in your hands.")[4]
        x0 = 540 - (w1 + w2) / 2
        text(c, "100% of 2027", x0, 400, 46, GREEN, k, "bold", "l")
        text(c, "is still in your hands.", x0 + w1, 400, 46, WHITE, k, "bold", "l")


def hero(c, t):
    fy = FL
    if t < 3.0:
        x = lerp(110, 430, ease(seg(t, 0.0, 3.0)) * 0.3 + seg(t, 0.0, 3.0) * 0.7)
        ph = t * 6.2
        p = walkp(x, fy, 1, ph, S, lean=0.05, swing=16)
        if t > 2.55:
            p = mix(p, standp(430, fy, 1, 0.02, s=S), ease(seg(t, 2.55, 3.0)))
    else:
        b = 1.5 * math.sin(t * 2.2)
        look = ease(seg(t, 3.2, 3.7)) - ease(seg(t, 8.6, 9.2))
        p = standp(430, fy, 1, 0.02 + 0.05 * look, s=S, hands=((-10, 62), (12, 62)))
        p["sh"] = (p["sh"][0], p["sh"][1] + b)
        # small nod as the coins drop in
        nod = 0.6 * math.sin(math.pi * seg(t, 5.3, 8.6) * 6) * seg(t, 5.3, 5.6) * (1 - seg(t, 8.3, 8.6))
        p["sh"] = (p["sh"][0] + 6 * nod, p["sh"][1])
    # flinch on the hit
    fk = math.sin(math.pi * seg(t, HIT, HIT + 0.5))
    p["sh"] = (p["sh"][0] - 14 * fk, p["sh"][1] + 4 * fk)
    draw_pose(c, p, 1, S, WHITE)


def dust(c, t):
    rnd = np.random.RandomState(9)
    for _ in range(26):
        x0, y0, sp = rnd.uniform(60, 1020), rnd.uniform(200, 1350), rnd.uniform(8, 20)
        y = (y0 - t * sp) % 1200 + 200
        c.arc(x0 + 10 * math.sin(t + y0), y, 1.8, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.12); c.fill()


def impact(c, t):
    k = seg(t, HIT, HIT + 0.6)
    if 0 < k < 1:
        c.arc(COLX - 30, TOP + 170, 40 + 320 * eout(k), 0, 2 * math.pi)
        c.set_source_rgba(1, 1, 1, 0.5 * (1 - k)); c.set_line_width(4); c.stroke()
        rnd = np.random.RandomState(5)
        for _ in range(26):
            a, sp = rnd.uniform(0, 2 * math.pi), rnd.uniform(200, 620)
            c.arc(COLX - 30 + math.cos(a) * sp * k, TOP + 170 + math.sin(a) * sp * k, 3, 0, 2 * math.pi)
            c.set_source_rgba(*RED, 0.9 * (1 - k)); c.fill()


def draw(c, t):
    # slow push in, a little shake on the hit
    z = 1.0 + 0.035 * seg(t, 0, T)
    sh = 10 * math.sin(t * 60) * (1 - seg(t, HIT, HIT + 0.4)) if t >= HIT else 0
    c.save(); c.translate(540 + sh, 900); c.scale(z, z); c.translate(-540, -900)
    dust(c, t)
    glow(c, 540, FL, 520, (1, 1, 1), 0.05)
    c.set_source_rgba(1, 1, 1, 0.14); c.set_line_width(2); c.move_to(40, FL + 2); c.line_to(1040, FL + 2); c.stroke()
    floor_years(c, t)
    wrecking_ball(c, t)
    months(c, t)
    impact(c, t)
    hero(c, t)
    c.restore()
    title(c, t)


SFX = [(1.55, "whoosh", 0.06), (HIT, "crash", 0.06), (HIT + 0.05, "crack", 0.04)] + \
      [(5.3 + i * 0.27 + 0.25, "coin", 0.025) for i in range(0, 12, 2)] + [(8.6, "coins_pour", 0.03)]
EP = {"seconds": T, "draw": draw, "music": "m05_ambient_piano.mp3", "music_vol": 0.5, "mark": "", "sfx": SFX}

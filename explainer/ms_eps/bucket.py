"""Remake of @nobodynoticed__ DhKUlDGN29r (84 s, 395K shares, 865K likes, 17M views) ONE BUCKET A YEAR.
Original beats (frame sheet + transcript studied 30 Dec): night, a moon, a man in a hat stands at the edge of a pond
cut into the earth and lowers a bucket on a rope; one bucket of water a year. The fish barely notice. The oldest
(big grey) fish says the water used to reach the tree roots; the young ones laugh, to them the pond was always this
size. He comes back year after year, the level drops in steps. The old fish dies and the memory of deep water goes
with her. A new generation is born in half a pond, then a puddle, and they thank him for not taking it all. He takes
the last bucket: nobody calls it theft, they call it NORMAL (steps of generations, each level tagged "NORMAL").
Close: an old man and a child stand at the edge, he points down, the pond shows full again: how deep was the water?
Our version (money, wordless, captions only, 30 s; small changes): the pond is a big glass savings jar sunk in the
earth, the water is gold coins, the fish are small stick people living on the coins (the oldest has grey hair and a
cane). Each bucket is a small leak, labelled on the bucket: SUBSCRIPTION, BIGGER PHONE, CAR EMI, BANK FEES ... and a
YEAR tag ticks; a NORMAL tag rides down with the level; the old one points at a WAS HERE line, the young laugh. She
fades, the line fades. New ones are born at half, then thank him at a puddle. Last bucket, empty: NORMAL. Close on an
old figure and a child at the rim, the full jar showing again as a memory. No theft wording: they are leaks."""
import math
import numpy as np
import cairocffi as cairo
from ms import stick, person, glow, coin, seg, ease, eout, eob, clamp, lerp, GOLD, WHITE, text
import arena as A

T = 30.0
GY = 600.0                               # ground line
JX0, JX1, JB = 200.0, 880.0, 1340.0      # jar body inner left, right, bottom
NX0, NX1 = 330.0, 750.0                  # neck
FULL = 700.0
ROPEX = 390.0
INK = (0.05, 0.05, 0.07)
OLD = (0.66, 0.68, 0.74)
YOUNG = (0.94, 0.94, 0.96)
MANC = (0.6, 0.62, 0.68)

# (time the bucket hits the coins, label, level after, year)
BUCKETS = [(0.75, "SUBSCRIPTION", 810.0, 1), (6.3, "BIGGER PHONE", 870.0, 8), (7.6, "CAR EMI", 930.0, 15),
           (8.9, "BANK FEES", 990.0, 22), (10.2, "DELIVERY APPS", 1050.0, 30), (16.9, "UPGRADE", 1130.0, 38),
           (18.2, "LATE FEES", 1200.0, 45), (19.5, "SALE", 1265.0, 52), (22.3, "JUST ONE MORE", JB - 4, 60)]
CAPS = [(0.0, 2.6, "ONE BUCKET A YEAR."), (2.6, 4.5, "THE OLDEST ONE REMEMBERED."), (4.5, 6.1, "THE YOUNG ONES LAUGHED."),
        (6.1, 11.4, "YEAR AFTER YEAR."), (11.4, 14.2, "SHE WAS GONE. SO WAS THE MEMORY."),
        (14.2, 16.7, "THE NEW ONES WERE BORN AT HALF."), (16.7, 20.3, "BUCKET AFTER BUCKET."),
        (20.3, 22.1, "THEY SAID THANKS FOR LEAVING SOME."), (22.1, 25.2, "THE LAST ONE? THEY CALLED IT NORMAL."),
        (25.2, 27.6, "NOBODY TOOK IT IN ONE NIGHT."), (27.6, 30.1, "ASK SOMEONE OLDER: HOW FULL WAS IT?")]


def level(t):
    y = FULL + 40 * 0  # starts just under the shoulder
    y = 785.0
    for tb, _, nl, _ in BUCKETS:
        if t >= tb:
            y = lerp(y, nl, eout(seg(t, tb, tb + 0.45)))
    return y


def year(t):
    y = 1
    for tb, _, _, yr in BUCKETS:
        if t >= tb:
            y = yr
    return y


def jar_path(c):
    c.new_path()
    c.move_to(NX0, GY - 10)
    c.line_to(NX0, 650)
    c.curve_to(NX0, 690, JX0, 680, JX0, 740)
    c.line_to(JX0, JB - 80)
    c.curve_to(JX0, JB, JX0, JB, JX0 + 80, JB)
    c.line_to(JX1 - 80, JB)
    c.curve_to(JX1, JB, JX1, JB, JX1, JB - 80)
    c.line_to(JX1, 740)
    c.curve_to(JX1, 680, NX1, 690, NX1, 650)
    c.line_to(NX1, GY - 10)


# ---------------------------------------------------------------- the world
def sky(c, t):
    g = cairo.LinearGradient(0, 0, 0, GY)
    g.add_color_stop_rgb(0, 0.03, 0.04, 0.08); g.add_color_stop_rgb(1, 0.07, 0.09, 0.15)
    c.set_source(g); c.rectangle(0, 0, 1080, GY); c.fill()
    rnd = np.random.RandomState(2)
    for _ in range(40):
        x, y = rnd.uniform(30, 1050), rnd.uniform(200, GY - 120)
        c.arc(x, y, rnd.uniform(1, 2.2), 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.2 + 0.15 * math.sin(t * 1.3 + x)); c.fill()
    glow(c, 600, 420, 120, (0.95, 0.95, 0.85), 0.18)
    c.arc(600, 420, 34, 0, 2 * math.pi); c.set_source_rgba(0.95, 0.94, 0.86, 0.95); c.fill()
    # far hills
    c.move_to(0, GY); c.curve_to(200, GY - 70, 420, GY - 30, 600, GY - 60); c.curve_to(780, GY - 90, 950, GY - 40, 1080, GY - 60)
    c.line_to(1080, GY); c.close_path(); c.set_source_rgba(0.1, 0.12, 0.18, 1); c.fill()


def earth(c):
    g = cairo.LinearGradient(0, GY, 0, 1920)
    g.add_color_stop_rgb(0, 0.17, 0.13, 0.11); g.add_color_stop_rgb(1, 0.08, 0.06, 0.05)
    c.set_source(g); c.rectangle(0, GY, 1080, 1920 - GY); c.fill()
    rnd = np.random.RandomState(7)
    for _ in range(70):
        x, y = rnd.uniform(0, 1080), rnd.uniform(GY + 20, 1500)
        c.save(); c.translate(x, y); c.scale(1, 0.6); c.arc(0, 0, rnd.uniform(3, 9), 0, 2 * math.pi); c.restore()
        c.set_source_rgba(0.28, 0.22, 0.18, 0.5); c.fill()
    c.set_source_rgba(0.45, 0.38, 0.32, 0.9); c.set_line_width(3); c.move_to(0, GY); c.line_to(1080, GY); c.stroke()


def coins_fill(c, t, lv, a=1.0, ghost=False):
    c.save(); jar_path(c); c.line_to(NX0, GY - 10); c.close_path(); c.clip()
    if lv < JB:
        g = cairo.LinearGradient(0, lv, 0, JB)
        g.add_color_stop_rgba(0, 0.95, 0.74, 0.25, 0.95 * a); g.add_color_stop_rgba(1, 0.55, 0.36, 0.08, 0.95 * a)
        c.set_source(g); c.rectangle(0, lv, 1080, JB - lv + 4); c.fill()
        if not ghost:
            rnd = np.random.RandomState(3)
            for i in range(420):
                x, y = rnd.uniform(JX0, JX1), rnd.uniform(FULL, JB)
                if y < lv + 8:
                    continue
                c.save(); c.translate(x, y); c.scale(1, 0.55)
                c.arc(0, 0, 13, 0, 2 * math.pi); c.set_source_rgba(0.62, 0.42, 0.1, 0.55 * a); c.set_line_width(2.5); c.stroke()
                c.restore()
            # glints
            for i in range(14):
                x = JX0 + 40 + ((i * 97 + t * 40) % (JX1 - JX0 - 80)); y = lv + 30 + (i * 53) % 300
                if y < JB - 10:
                    k = 0.5 + 0.5 * math.sin(t * 3 + i)
                    glow(c, x, y, 14, (1, 0.95, 0.7), 0.5 * k * a)
        # surface line with a small wave
        c.set_source_rgba(1.0, 0.9, 0.55, 0.9 * a); c.set_line_width(4)
        c.move_to(0, lv)
        for x in range(0, 1081, 30):
            c.line_to(x, lv + 3 * math.sin(x * 0.03 + t * 2.5))
        c.stroke()
    c.restore()


def jar_glass(c, t):
    jar_path(c)
    c.set_source_rgba(0.75, 0.85, 0.95, 0.75); c.set_line_width(5); c.stroke()
    # highlight
    c.set_source_rgba(1, 1, 1, 0.12); c.set_line_width(10)
    c.move_to(JX0 + 30, 780); c.line_to(JX0 + 30, 1180); c.stroke()
    # rim
    c.set_source_rgba(0.75, 0.85, 0.95, 0.9); c.set_line_width(7)
    c.move_to(NX0 - 16, GY - 10); c.line_to(NX0 + 6, GY - 10); c.stroke()
    c.move_to(NX1 - 6, GY - 10); c.line_to(NX1 + 16, GY - 10); c.stroke()


# ---------------------------------------------------------------- the bucket and the man
def bucket_state(t):
    """(y of bucket, label, coins inside, alpha) or None"""
    for tb, lab, nl, yr in BUCKETS:
        if tb - 0.75 <= t < tb + 1.15:
            pre = level(tb - 0.01)
            top = GY - 150
            if t < tb:
                y = lerp(top, pre - 22, ease(seg(t, tb - 0.75, tb)))
                return y, lab, False, 1.0
            if t < tb + 0.2:
                return pre - 22 + 10 * math.sin(math.pi * seg(t, tb, tb + 0.2)), lab, True, 1.0
            y = lerp(pre - 22, top, ease(seg(t, tb + 0.2, tb + 0.95)))
            return y, lab, True, 1 - seg(t, tb + 0.95, tb + 1.15)
    return None


def bucket(c, x, y, full, a, lab, t):
    c.set_source_rgba(0.8, 0.8, 0.84, a); c.set_line_width(3)
    c.move_to(x - 30, y - 30); c.curve_to(x - 30, y - 70, x + 30, y - 70, x + 30, y - 30); c.stroke()
    c.move_to(x - 32, y - 30); c.line_to(x + 32, y - 30); c.line_to(x + 24, y + 26); c.line_to(x - 24, y + 26); c.close_path()
    c.set_source_rgba(0.72, 0.74, 0.8, a); c.fill_preserve(); c.set_source_rgba(0.95, 0.95, 1, a); c.set_line_width(2.5); c.stroke()
    if full:
        for i in range(6):
            coin(c, x - 22 + i * 9, y - 32 - 6 * math.sin(i * 1.3) ** 2, 9, a, i)
    # label riding next to the bucket
    A.font(c, 26, "bold"); w = c.text_extents(lab)[4] + 28
    A.rr(c, x - 44 - w, y - 24, w, 42, 12); c.set_source_rgba(0.85, 0.25, 0.25, 0.92 * a); c.fill()
    text(c, lab, x - 44 - w / 2, y + 6, 26, WHITE, a, "bold")


def man(c, t, by):
    """grey figure in a hat on the left rim, hands on the rope; pulls hand over hand while the bucket rises"""
    wk = seg(t, 24.0, 27.4)
    fx = 250.0 - 330 * wk
    pull = by is not None
    lean = 0.35 if pull else lerp(0.12, -0.1, ease(seg(t, 23.8, 24.2)))
    hip = (fx, GY - 84 * 1.2)
    sh = (hip[0] + math.sin(lean) * 96 * 1.2, hip[1] - math.cos(lean) * 96 * 1.2)
    ph = t * 9
    if pull:
        h1 = (ROPEX - 8, sh[1] + 30 + 18 * math.sin(ph)); h2 = (ROPEX - 6, sh[1] + 30 - 18 * math.sin(ph))
    else:
        h1 = (sh[0] - 20, sh[1] + 70); h2 = (sh[0] + 14, sh[1] + 72)
    if 0 < wk < 1:
        ph2 = t * 8
        feet = [(fx - 24 * math.sin(ph2), GY - 10 * max(0, math.cos(ph2))), (fx + 24 * math.sin(ph2), GY - 10 * max(0, -math.cos(ph2)))]
        h1 = (sh[0] + 20 * math.sin(ph2), sh[1] + 70); h2 = (sh[0] - 20 * math.sin(ph2), sh[1] + 72)
    else:
        feet = [(fx - 20, GY), (fx + 22, GY)]
    J = stick(c, hip, sh, [h1, h2], feet, 1.2, MANC, abend=(-1, -1), lbend=(1, 1))
    hx, hy = J["head"]
    c.set_source_rgba(0.35, 0.33, 0.32, 1)
    c.rectangle(hx - 32, hy - 16, 64, 7); c.fill()
    c.rectangle(hx - 18, hy - 38, 36, 24); c.fill()
    return J


# ---------------------------------------------------------------- the people on the coins
PEOPLE = [  # x, born, scale, colour, kind
    (470.0, -9, 0.95, OLD, "old"), (590.0, -9, 0.85, YOUNG, "y"), (680.0, -9, 0.82, YOUNG, "y"), (770.0, -9, 0.82, YOUNG, "y"),
    (520.0, 14.6, 0.62, YOUNG, "new"), (830.0, 15.2, 0.62, YOUNG, "new")]


def people(c, t, lv):
    for i, (x, born, s, col, kind) in enumerate(PEOPLE):
        if t < born:
            continue
        a = 1.0
        k_born = eob(seg(t, born, born + 0.5)) if born > 0 else 1
        if k_born < 0.03:
            continue
        if kind == "old":
            a = 1 - ease(seg(t, 11.6, 13.2))
            if a <= 0:
                # a small light rises where she stood
                k = seg(t, 12.4, 14.0)
                if 0 < k < 1:
                    glow(c, x, lv - 120 - 220 * k, 30, (1, 1, 0.9), 0.5 * (1 - k))
                continue
        # x stays inside the jar as the level sinks into the round bottom
        if kind == "y":
            x = x - 70 * ease(seg(t, 12.0, 13.6)) * (1 if i == 1 else 0.6)
        xx = clamp(x, JX0 + 50, JX1 - 50)
        bob = 3 * math.sin(t * 2 + i)
        hip_y = lv - 84 * s * k_born + bob
        P = {"lean": 0.0, "head": 0.0, "legL": (0.1, 0.0), "legR": (-0.1, 0.0),
             "armL": (-0.25 + 0.1 * math.sin(t * 1.7 + i), 0.3), "armR": (0.25 - 0.1 * math.sin(t * 1.5 + i), 0.3)}
        face = -1 if xx > 560 else 1
        if kind == "old":
            P["lean"] = 0.12
            pt = ease(seg(t, 2.7, 3.1)) * (1 - ease(seg(t, 6.0, 6.4)))
            P["armR"] = (lerp(0.3, 2.75, pt), lerp(0.4, 0.05, pt))
            P["head"] = -0.4 * pt
            face = 1
        if kind == "y" and 4.5 <= t < 6.1:      # laughing: shoulders shake, heads back
            q = math.sin(math.pi * seg(t, 4.5, 6.1))
            P["lean"] = -0.15 * q + 0.05 * math.sin(t * 28) * q
            P["armL"] = (-0.4, 1.6 * q); P["armR"] = (0.4, 1.6 * q)
        if kind in ("y", "new") and 20.3 <= t < 22.1 and i in (1, 4):   # waving thanks up at the bucket
            q = ease(seg(t, 20.3, 20.6)) * (1 - ease(seg(t, 21.8, 22.1)))
            P["armR"] = (lerp(0.25, 2.6, q) + 0.25 * math.sin(t * 10) * q, 0.2)
            face = 1
        if t >= 22.3 + 0.3:                     # empty: they sit at the bottom looking around
            q = ease(seg(t, 22.6, 23.2))
            P["legL"] = (lerp(0.1, 1.3, q), lerp(0, -1.4, q)); P["legR"] = (lerp(-0.1, 1.1, q), lerp(0, -1.2, q))
            hip_y = lv - lerp(84 * s, 24 * s, q) + bob * 0.3
        person(c, xx, hip_y, s * k_born, P, col, face=face, a=a)
        if kind == "old" and a > 0:
            # cane
            c.set_source_rgba(*OLD, a); c.set_line_width(4)
            c.move_to(xx - 34 * s, hip_y + 10 * s); c.line_to(xx - 40 * s, lv); c.stroke()


def was_here(c, t):
    k = ease(seg(t, 2.9, 3.4)) * (1 - ease(seg(t, 11.8, 13.4)))
    if k <= 0:
        return
    c.save(); jar_path(c); c.line_to(NX0, GY - 10); c.close_path(); c.clip()
    c.set_source_rgba(1, 1, 1, 0.55 * k); c.set_line_width(3); c.set_dash([16, 12])
    c.move_to(JX0, 680); c.line_to(JX1, 680); c.stroke(); c.set_dash([])
    c.restore()
    text(c, "WAS HERE", JX0 + 100, 668, 24, WHITE, 0.8 * k, "bold")


def normal_tag(c, t, lv):
    k = seg(t, 6.1, 6.5)
    if k <= 0 or t >= 22.2:
        if t >= 22.7:
            k2 = seg(t, 22.7, 23.1)
            A.pill(c, "NORMAL", 540, JB - 150, k2, GOLD, INK, 44)
        return
    A.pill(c, "NORMAL", JX1 - 100, lv + 46, k, (0.2, 0.22, 0.28), WHITE, 24, 14, glow=False)


def year_tag(c, t):
    if t >= 25.0:
        return
    yr = year(t)
    last = max([tb for tb, *_ in BUCKETS if tb <= t], default=-9)
    p = seg(t, last, last + 0.3)
    sc = 1 + 0.25 * (1 - eout(p))
    c.save(); c.translate(760, 545); c.scale(sc, sc)
    A.rr(c, -80, -34, 160, 50, 25); c.set_source_rgba(1, 1, 1, 0.1); c.fill()
    text(c, f"YEAR {yr}", 0, 2, 28, WHITE, 0.92, "bold")
    c.restore()


def caption(c, t):
    for a, b, s in CAPS:
        if a <= t < b:
            k = seg(t, a, a + 0.3) * (1 - seg(t, b - 0.25, b))
            gold = s.startswith(("NOBODY", "ASK"))
            text(c, s, 540, 300, 42, GOLD if gold else WHITE, k, "bold", maxw=900)


def bubble(c, x, y, s, k, size=26):
    if k <= 0:
        return
    sc = eob(k)
    A.font(c, size, "bold"); w = c.text_extents(s)[4] + 34
    c.save(); c.translate(x, y); c.scale(sc, sc)
    A.rr(c, -w / 2, -30, w, 46, 18); c.set_source_rgba(1, 1, 1, 0.95); c.fill()
    c.move_to(-10, 14); c.line_to(0, 30); c.line_to(8, 14); c.fill()
    text(c, s, 0, 1, size, INK, 1, "bold")
    c.restore()


def ending(c, t):
    """an old figure and a child at the right rim; he points down; the full jar shows as a memory"""
    k = ease(seg(t, 26.8, 27.6))
    if k <= 0:
        return
    pt = ease(seg(t, 27.8, 28.3))
    P = {"lean": 0.18, "head": 0.3 * pt, "armR": (lerp(0.3, 1.9, pt), lerp(0.3, 0.1, pt)), "armL": (-0.2, 0.3)}
    person(c, 900, GY - 84 * 0.95, 0.95, P, OLD, face=-1, a=k)
    c.set_source_rgba(*OLD, k); c.set_line_width(4); c.move_to(900 + 30, GY - 70); c.line_to(900 + 38, GY); c.stroke()
    Pc = {"lean": 0.0, "head": 0.25 * pt, "armR": (0.2, 0.3), "armL": (-0.2, 0.3)}
    person(c, 820, GY - 84 * 0.6, 0.6, Pc, YOUNG, face=-1, a=k)


def draw(c, t):
    z = 1.0 + 0.015 * math.sin(t * 0.35) + 0.03 * ease(seg(t, 22.3, 26)) + 0.07 * math.sin(math.pi * seg(t, 11.2, 14.6))
    c.save(); c.translate(540, 900); c.scale(z, z); c.translate(-540, -900)
    sky(c, t); earth(c)
    # inside of the jar is darker than the earth
    jar_path(c); c.line_to(NX0, GY - 10); c.close_path(); c.set_source_rgba(0.04, 0.05, 0.08, 0.92); c.fill()
    lv = level(t)
    coins_fill(c, t, lv)
    # the memory: the full jar fades back in at the end
    mk = ease(seg(t, 28.2, 29.2))
    if mk > 0:
        coins_fill(c, t, 680, 0.55 * mk, ghost=True)
    was_here(c, t)
    people(c, t, lv)
    bs = bucket_state(t)
    J = man(c, t, bs[0] if bs else None)
    if bs:
        by, lab, full, a = bs
        c.set_source_rgba(0.85, 0.82, 0.75, a); c.set_line_width(2.5)
        c.move_to(ROPEX - 6, J["hands"][0][1]); c.line_to(ROPEX, by - 66); c.stroke()
        bucket(c, ROPEX, by, full, a, lab, t)
    jar_glass(c, t)
    ending(c, t)
    normal_tag(c, t, lv)
    if 20.4 <= t < 22.1:
        bubble(c, 610, lv - 190, "THANKS!", seg(t, 20.4, 20.7) * (1 - seg(t, 21.8, 22.1)))
    if 4.6 <= t < 6.1:
        bubble(c, 720, lv - 185, "HA HA", seg(t, 4.6, 4.9) * (1 - seg(t, 5.8, 6.1)))
    c.restore()
    year_tag(c, t)
    caption(c, t)


SFX = [(tb, "coins_pour", 0.05) for tb, *_ in BUCKETS] + [(tb - 0.7, "whoosh", 0.03) for tb, *_ in BUCKETS] + \
      [(4.6, "laugh", 0.03), (11.8, "sigh", 0.05), (14.6, "coin", 0.05), (15.2, "coin", 0.05), (22.7, "stomp", 0.05),
       (28.2, "coins_pour", 0.04)]
EP = {"seconds": T, "draw": draw, "music": "m05_ambient_piano.mp3", "music_vol": 0.55, "mark": "", "sfx": SFX}

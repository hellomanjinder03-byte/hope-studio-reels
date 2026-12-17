"""Remake of @pathlightvisuals DgVhB4NBVUt (32.6M views): 4 minds dig for treasure. Motivation quits early, Discipline
never stops, Ego hits a boulder and smashes it in a rage, Obsession locks in; three reach the gold. Our differences:
a gold vein instead of chests only, FOCUS MODE and RAGE MODE, ending KEEP DIGGING."""
import math
import numpy as np
from ms import person, coin, glow, label, seg, ease, eout, eob, clamp, lerp, GOLD, WHITE, GREY, text
import arena as A

T = 30.0
SX = {"MOTIVATION": 165, "DISCIPLINE": 405, "EGO": 655, "OBSESSION": 900}
COL = {"MOTIVATION": (1.0, 0.82, 0.3), "DISCIPLINE": (0.68, 0.55, 1.0), "EGO": (1.0, 0.35, 0.35), "OBSESSION": (0.3, 0.9, 1.0)}
GOLDY = 2500     # depth of the gold vein
ROCK = 1350      # boulder in Ego's shaft


def depth(name, t):
    if name == "MOTIVATION":
        d = 150 * min(t, 4) + 60 * max(0, min(t, 7) - 4)
        return d if t < 9.5 else d - 600 * ease(seg(t, 9.5, 11.5))    # climbs out
    if name == "DISCIPLINE":
        return min(GOLDY, 100 * t)
    if name == "EGO":
        if t < 7.5: return 175 * t
        if t < 20.8: return ROCK - 10 + 6 * math.sin(t * 9)      # stuck on the rock, hacking at it
        return min(GOLDY, ROCK + 230 * (t - 20.8))
    if name == "OBSESSION":
        if t < 13: return 80 * t
        return min(GOLDY, 1040 + 230 * (t - 13))


def mode(name, t):
    if name == "OBSESSION" and 13 <= t < 20: return "FOCUS MODE", seg(t, 13, 13.4) * (1 - seg(t, 16.5, 17.2))
    if name == "EGO" and 19.6 <= t < 25: return "RAGE MODE", seg(t, 19.6, 20.0) * (1 - seg(t, 22.5, 23.2))
    return None, 0


def cam(t):
    if t < 8: f = sum(depth(n, t) for n in SX) / 4
    elif t < 12.5: f = depth("EGO", t) * 0.5 + depth("DISCIPLINE", t) * 0.5
    elif t < 19.0: f = depth("OBSESSION", t)
    elif t < 23.5: f = depth("EGO", t)
    else: f = GOLDY
    return clamp(f - 700, 0, GOLDY - 820)


CAMS = {}
def camy(t):
    k = round(t * 30)
    if k not in CAMS:
        # smooth the follow camera over 0.6 s
        CAMS[k] = sum(cam(max(0, k / 30 - j / 30)) for j in range(18)) / 18
    return CAMS[k]


RND = np.random.RandomState(7)
SPECK = [(RND.uniform(0, 1080), RND.uniform(80, GOLDY + 900), RND.uniform(2, 7)) for _ in range(420)]
STONES = [(RND.uniform(0, 1080), RND.uniform(200, GOLDY + 800), RND.uniform(10, 26)) for _ in range(40)]


def draw(c, t):
    cy = camy(t); Y = lambda wy: 380 + wy - cy
    # sky and soil bands
    c.set_source_rgb(0.05, 0.07, 0.16); c.rectangle(0, 0, 1080, max(0, Y(0))); c.fill()
    c.set_source_rgba(1, 1, 0.9, 0.9); c.arc(90, Y(-260), 22, 0, 2 * math.pi); c.fill()
    bands = [(0, (0.36, 0.25, 0.16)), (500, (0.27, 0.19, 0.13)), (1100, (0.2, 0.17, 0.15)), (1800, (0.15, 0.14, 0.15)), (GOLDY - 120, (0.12, 0.11, 0.12))]
    for i, (d0, col) in enumerate(bands):
        d1 = bands[i + 1][0] if i + 1 < len(bands) else GOLDY + 2000
        c.set_source_rgb(*col); c.rectangle(0, Y(d0), 1080, d1 - d0); c.fill()
    c.set_source_rgb(0.2, 0.5, 0.25); c.rectangle(0, Y(0) - 10, 1080, 12); c.fill()   # grass line
    for x, y, r in SPECK:
        sy = Y(y)
        if -10 < sy < 1930: c.set_source_rgba(0.5, 0.45, 0.4, 0.5); c.arc(x, sy, r * 0.5, 0, 2 * math.pi); c.fill()
    for x, y, r in STONES:
        sy = Y(y)
        if -30 < sy < 1950: c.set_source_rgba(0.45, 0.44, 0.46, 0.9); c.arc(x, sy, r, 0, 2 * math.pi); c.fill()
    # the gold vein
    gy = Y(GOLDY + 60)
    if gy < 2000:
        glow(c, 540, gy, 700, GOLD, 0.12 + 0.25 * seg(t, 25.5, 27))
        c.set_source_rgb(0.55, 0.4, 0.12); c.rectangle(0, gy - 40, 1080, 130); c.fill()
        for i in range(60):
            x = (i * 97) % 1080; yy = gy + ((i * 53) % 90) - 30
            c.set_source_rgb(0.95, 0.72, 0.2); A.rr(c, x, yy, 46, 18, 4); c.fill()
            c.set_source_rgb(1, 0.88, 0.5); c.rectangle(x + 4, yy + 3, 38, 4); c.fill()
    # boulder
    if t < 21.4:
        bx, by = SX["EGO"], Y(ROCK + 200)
        sh = math.sin(t * 40) * 3 * (19.6 < t < 21)
        c.save(); c.translate(bx + sh, by)
        pts = [(math.cos(a) * r, math.sin(a) * r * 0.85) for a, r in zip(np.linspace(0, 2 * math.pi, 11)[:-1], [130, 120, 138, 125, 134, 118, 128, 140, 122, 131])]
        c.move_to(*pts[0])
        for p in pts[1:]: c.line_to(*p)
        c.close_path(); c.set_source_rgb(0.62, 0.63, 0.66); c.fill_preserve(); c.set_source_rgb(0.3, 0.3, 0.33); c.set_line_width(5); c.stroke()
        kc = seg(t, 20.0, 21.0)
        if kc > 0:
            c.set_source_rgba(1, 0.3, 0.3, kc); c.set_line_width(4)
            for a in range(6):
                ang = a * 1.05; c.move_to(0, 0); c.line_to(math.cos(ang) * 120 * kc, math.sin(ang) * 100 * kc); c.stroke()
        c.restore()
    elif t < 22.4:
        k = seg(t, 21.4, 22.4)
        for i in range(14):
            a = i * 0.45; r = 60 + 380 * k
            c.set_source_rgba(0.6, 0.6, 0.64, 1 - k); c.arc(SX["EGO"] + math.cos(a) * r, Y(ROCK + 200) + math.sin(a) * r * 0.7 + 300 * k * k, 22, 0, 2 * math.pi); c.fill()
    # shafts and diggers
    for name, x in SX.items():
        d = max(0.0, depth(name, t)); col = COL[name]
        top = Y(0)
        maxd = max(depth(name, s / 10) for s in range(0, int(t * 10) + 1)) if t > 0 else 0
        c.set_source_rgba(0.05, 0.04, 0.05, 0.92); c.rectangle(x - 55, top, 110, max(0, maxd + 90)); c.fill()
        m, km = mode(name, t)
        fy = Y(d + 80)
        gone = name == "MOTIVATION" and t > 11.5
        if not gone:
            glow(c, x, fy - 60, 120 + 60 * km, col, 0.25 + 0.3 * km)
            digging = not (name == "MOTIVATION" and t > 7) and d < GOLDY
            sw = math.sin(t * (14 if km > 0 else 8) + x)
            if name == "MOTIVATION" and 7 < t < 9.5:
                P = {"lean": 0.3, "legL": (1.4, -1.4), "legR": (1.5, -1.5), "armL": (-0.2, 0.3), "armR": (0.4, 0.4), "head": 0.4}   # sits, gives up
                yy = fy + 30
            elif name == "MOTIVATION" and t >= 9.5:
                P = {"armL": (-2.6, 0.2), "armR": (2.6, 0.2), "legL": (0.4 * sw, 0), "legR": (-0.4 * sw, 0)}; yy = fy
            elif d >= GOLDY:
                P = {"armL": (-2.5 + 0.3 * math.sin(t * 6 + x), 0.2), "armR": (2.5 + 0.3 * math.sin(t * 6 + x + 1), 0.2), "head": -0.2}; yy = fy - abs(math.sin(t * 5 + x)) * 14        # cheering on the gold
            else:
                P = {"lean": 0.35 + 0.2 * sw, "armL": (0.9 + 0.6 * sw, 0.4), "armR": (1.2 + 0.6 * sw, 0.2), "legL": (0.3, -0.3), "legR": (-0.2, 0.1), "head": 0.3}; yy = fy
            figcol = col if km > 0.3 else WHITE
            hx, hy = person(c, x, yy, 0.95, P, figcol, None, 1 if x < 540 else -1)
            # shovel
            if digging and d < GOLDY:
                tipx = x + (30 if x < 540 else -30); tipy = yy + 70
                c.set_source_rgb(0.7, 0.7, 0.72); c.set_line_width(5); c.move_to(hx, hy + 40); c.line_to(tipx, tipy); c.stroke()
                c.arc(tipx, tipy + 6, 10, 0, math.pi); c.fill()
                for j in range(3):   # dirt flying
                    ph = (t * 2.2 + j / 3 + x) % 1
                    c.set_source_rgba(0.5, 0.38, 0.25, 1 - ph); c.arc(tipx + (j - 1) * 25 * ph, tipy - 80 * math.sin(math.pi * ph), 5, 0, 2 * math.pi); c.fill()
            # name tag (above head while near the top, then small)
            font = 22
            label(c, name, x, hy - 40, font, col, 1.0 if not gone else 0)
            if m and km > 0:
                for r in (90, 130):
                    c.set_source_rgba(*col, 0.5 * km * (1 - ((t * 1.5 + r / 100) % 1))); c.set_line_width(4); c.arc(x, fy - 60, r * (1 + ((t * 1.5 + r / 100) % 1) * 0.4), 0, 2 * math.pi); c.stroke()
                c.save(); c.translate(min(860, max(220, x)), fy - 230); c.scale(eob(km), eob(km))
                text(c, m, 0, 0, 52, col, min(1, km), "anton"); c.restore()
        # treasure chest at the bottom of each shaft that reaches the gold
        if d >= GOLDY - 1 and name != "MOTIVATION":
            ko = seg(t, 25.8, 26.6)
            cxp, cyp = x + (60 if x < 540 else -60), Y(GOLDY + 70)
            A.rr(c, cxp - 40, cyp - 30, 80, 50, 6); c.set_source_rgb(0.55, 0.33, 0.12); c.fill()
            c.set_source_rgb(0.85, 0.65, 0.2); c.rectangle(cxp - 40, cyp - 12, 80, 6); c.fill()
            if ko > 0:
                glow(c, cxp, cyp - 40, 220 * ko, GOLD, 0.6 * ko)
                for j in range(10):
                    a = -math.pi / 2 + (j - 4.5) * 0.25; r = 160 * ko
                    c.set_source_rgba(1, 0.9, 0.5, 0.5 * ko); c.set_line_width(6); c.move_to(cxp, cyp - 30); c.line_to(cxp + math.cos(a) * r, cyp - 30 + math.sin(a) * r); c.stroke()
    # sparkles rising off the gold
    if t > 25.8:
        for i in range(40):
            ph = (t * 0.5 + i / 40) % 1
            x = (i * 131) % 1080 + math.sin(t * 2 + i) * 15
            y = Y(GOLDY + 40) - ph * 700
            c.set_source_rgba(1, 0.86, 0.4, (1 - ph) * seg(t, 25.8, 26.6)); c.arc(x, y, 3 + 3 * (i % 3), 0, 2 * math.pi); c.fill()
    # the ending
    ke = seg(t, 27.4, 28.0)
    if ke > 0:
        A.rr(c, 250, 520, 580, 100, 20); c.set_source_rgba(0.02, 0.02, 0.03, 0.85 * ke); c.fill()
        text(c, "KEEP DIGGING.", 540, 592, 66, WHITE, ke, "anton")


SFXL = [(0.2 + i * 0.75, "dig", 0.18) for i in range(30)] + [(13.0, "whoosh", 0.6), (19.6, "whoosh", 0.6), (20.9, "crack", 0.9), (25.8, "chest", 0.9)]
EP = {"seconds": T, "draw": draw, "music": "m01_tense_cinematic.mp3", "music_vol": 0.5, "mark": "", "sfx": SFXL}

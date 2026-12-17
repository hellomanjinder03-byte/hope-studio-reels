"""Remake of @finance.arc01 DgD6-DVCnM0 (20.5M views, copied by another page to 32.5M): a busy cheap stall vs a quiet
expensive stall; sales race, profit hidden, month end reveal: more sales, less profit. Our differences: juice stands,
$4 vs $12 cups, 900 vs 95 sales, $900 vs $950."""
import math
import numpy as np
from ms import person, coin, glow, label, seg, ease, eout, eob, clamp, lerp, GOLD, WHITE, GREY, text
import arena as A

T = 14.0
END = 9.4
LX, RX = 290, 790


def board(c, x, sales, profit, reveal, col):
    A.rr(c, x - 220, 250, 440, 130, 18); c.set_source_rgb(0.08, 0.08, 0.1); c.fill_preserve()
    c.set_source_rgba(1, 1, 1, 0.12); c.set_line_width(2); c.stroke()
    label(c, "SALES", x - 110, 292, 22); label(c, "PROFIT", x + 110, 292, 22, GOLD if col else GREY)
    text(c, f"{sales:,}", x - 110, 355, 56, WHITE, 1, "anton")
    if reveal <= 0:
        text(c, "???", x + 110, 355, 52, (0.6, 0.6, 0.65), 1, "anton")
    else:
        sc = eob(reveal); c.save(); c.translate(x + 110, 337); c.scale(sc, sc)
        text(c, f"${profit:,.0f}", 0, 18, 52, col or (0.4, 0.95, 0.6), 1, "anton"); c.restore()


def stand(c, x, price, gold, per, k_per):
    # awning
    awn = (0.85, 0.66, 0.2) if gold else (0.35, 0.36, 0.4)
    c.set_source_rgb(*awn); c.move_to(x - 190, 620); c.line_to(x + 190, 620); c.line_to(x + 170, 570); c.line_to(x - 170, 570); c.close_path(); c.fill()
    for i in range(7):
        c.set_source_rgb(*(1, 1, 1) if i % 2 else awn); c.arc(x - 165 + i * 55, 622, 27, 0, math.pi); c.fill()
    A.rr(c, x - 85, 590, 170, 56, 10); c.set_source_rgb(0.06, 0.06, 0.08); c.fill()
    if k_per <= 0:
        text(c, price, x, 634, 40, GOLD if gold else WHITE, 1, "anton")
    else:
        text(c, per, x, 630, 30, GOLD if gold else (0.4, 0.95, 0.6), 1, "anton"); label(c, "PROFIT PER CUP", x, 648, 13)
    c.set_source_rgb(0.3, 0.31, 0.35); c.rectangle(x - 180, 640, 12, 300); c.fill(); c.rectangle(x + 168, 640, 12, 300); c.fill()


def counter(c, x):
    A.rr(c, x - 200, 860, 400, 90, 8); c.set_source_rgb(0.18, 0.18, 0.21); c.fill()
    c.set_source_rgb(0.26, 0.26, 0.3); c.rectangle(x - 200, 860, 400, 14); c.fill()


def cups(c, x, n, gold, seed):
    rnd = np.random.RandomState(seed)
    for i in range(n):
        cx = x - 160 + i * 28 + rnd.uniform(-3, 3)
        A.rr(c, cx, 824, 20, 34, 4); c.set_source_rgb(*(GOLD if gold else (0.95, 0.75, 0.35))); c.fill()
        c.set_source_rgb(1, 1, 1); c.rectangle(cx + 2, 830, 16, 4); c.fill()


def crowd(c, x, n, t, seed, a=1.0):
    rnd = np.random.RandomState(seed)
    for i in range(n):
        px = x - 170 + (i % 6) * 66 + rnd.uniform(-10, 10) + math.sin(t * 2 + i) * 4
        py = 1060 + (i // 6) * 95 + rnd.uniform(-8, 8)
        s = 0.62 + rnd.uniform(-0.04, 0.04)
        step = math.sin(t * 7 + i * 1.3) * 0.25
        person(c, px, py, s, {"legL": (0.1 + step, 0), "legR": (-0.1 - step, 0), "armL": (-0.2, 0.2), "armR": (0.2, 0.2), "head": math.sin(t + i) * 0.1}, (0.45, 0.47, 0.52), None, 1 if i % 2 else -1, a)


def draw(c, t):
    c.save(); c.translate(540, 780); c.scale(1.12, 1.12); c.translate(-540, -640)
    _draw(c, t)
    c.restore()
    kt = seg(t, END + 2.3, END + 2.8)
    if kt > 0:
        A.rr(c, 150, 1318, 780, 96, 20); c.set_source_rgba(0.02, 0.02, 0.03, 0.92 * kt); c.fill()
        text(c, "MORE SALES. LESS PROFIT.", 540, 1390, 60, WHITE, kt, "anton")


def _draw(c, t):
    reveal = seg(t, END + 0.6, END + 1.2)
    k_per = seg(t, END + 0.1, END + 0.4)
    ls = int(900 * min(1, t / END)); rs = int(95 * min(1, t / END))
    lp = int(900 * eout(reveal)); rp = int(950 * eout(reveal))
    board(c, LX, ls, lp, reveal, (0.4, 0.95, 0.6)); board(c, RX, rs, rp, reveal, GOLD)
    if t > END:
        A.rr(c, 440, 400, 200, 44, 22); c.set_source_rgb(0.12, 0.12, 0.15); c.fill(); label(c, "MONTH END", 540, 430, 22, WHITE)
    # city silhouette
    c.set_source_rgb(0.05, 0.05, 0.065)
    for i in range(14):
        h = 120 + (i * 53) % 160; c.rectangle(i * 80, 860 - h, 70, h)
    c.fill()
    stand(c, LX, "$4", False, "x $1", k_per); stand(c, RX, "$12", True, "x $10", k_per)
    # sellers
    rush = t < END
    tired = ease(seg(t, END + 1.6, END + 2.4))
    sw = math.sin(t * 14)
    P = {"armL": (-1.2 + 0.6 * sw * rush, 0.5), "armR": (1.3 - 0.6 * sw * rush, 0.4), "head": 0.15 * sw * rush, "lean": 0.1 * sw * rush}
    if tired > 0:
        P = {"lean": lerp(0, 1.35, tired), "armL": (lerp(-1.2, -0.4, tired), 0.4), "armR": (lerp(1.3, 0.4, tired), 0.4), "head": 0.5 * tired}
    person(c, LX, 790, 1.0, P, WHITE, None, 1)
    if rush:
        for j in range(3):   # sweat drops
            ph = (t * 1.6 + j / 3) % 1
            c.set_source_rgba(0.55, 0.75, 1, 1 - ph); c.arc(LX + 30 + j * 12, 700 + ph * 50, 4, 0, 2 * math.pi); c.fill()
    calm = math.sin(t * 1.5) * 0.08
    P2 = {"armL": (-0.25, 0.3), "armR": (0.25, 0.3), "head": calm}
    if t > END + 1.0:
        P2 = {"armL": (-0.3, 0.2), "armR": (2.0 + 0.1 * math.sin(t * 3), 1.6), "head": 0.0}   # sips his juice
    person(c, RX, 790, 1.0, P2, WHITE, None, -1)
    counter(c, LX); counter(c, RX)
    cups(c, LX, 12, False, 1); cups(c, RX, 5, True, 2)
    # coins flying from the queue to the left counter, a slow trickle on the right
    for i in range(40):
        t0 = i * 0.23
        k = (t - t0) / 0.5
        if 0 <= k <= 1 and t < END:
            coin(c, lerp(LX - 120 + (i * 41) % 240, LX + 40, k), lerp(1050, 860, k) - 80 * math.sin(math.pi * k), 9, 1, t * 10)
    for i in range(5):
        t0 = 0.8 + i * 1.9; k = (t - t0) / 0.6
        if 0 <= k <= 1 and t < END:
            coin(c, lerp(RX - 40, RX + 30, k), lerp(1050, 860, k) - 80 * math.sin(math.pi * k), 11, 1, t * 10)
    crowd(c, LX, 18, t, 3)
    crowd(c, RX + 110, 1, t, 9)


EP = {"seconds": T, "draw": draw, "music": "m03_upbeat_tech.mp3", "music_vol": 0.45, "mark": "",
      "sfx": [(0.5 + i * 0.7, "coin", 0.25) for i in range(13)] + [(0.8 + i * 1.9, "coin", 0.4) for i in range(5)]
             + [(END + 0.6, "register", 0.8), (END + 1.6, "sigh", 0.6)]}

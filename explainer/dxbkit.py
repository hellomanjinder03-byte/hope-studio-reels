"""Shared overlay pieces for the DXB Explained v2 reels (dark smoked glass, gold hairlines)."""
from mk import *
from dxb import *
import d3


def info(c, x, y, w, h, a, kick, big, sub=None, col=None, big_size=60):
    if a <= 0: return
    dcard(c, x, y, w, h, a); kicker(c, kick, x + 36, y + 52, a)
    serif(c, big, x + 36, y + 120, big_size, col or GOLD3, a, "l")
    if sub: serif(c, sub, x + 36, y + 172, 34, IVORY2, a, "l", False)


def two(c, a1, a2, items, y=250, h=200):
    """two side by side number cards: items = [(big, label, col), (big, label, col)]"""
    for x, k, (big, lab, col) in ((80, a1, items[0]), (560, a2, items[1])):
        if k <= 0: continue
        dcard(c, x, y, 440, h, k); serif(c, big, x + 220, y + 110, 80, col, k); small(c, lab, x + 220, y + 160, 17, MUTE2, k, "c", 3)


def lab(EPID, g, key, x, y, name, sub, a, col=None):
    if a <= 0: return None
    ax, ay = d3.anc(EPID, g, key)
    return (x, y, ax, ay, name, sub, a, col)


def lab_rect(l):
    return (l[0], l[1], max(300, 24 * len(l[4]) + 70), 112 if l[5] else 80, l[6])


def paint(EPID, c, g, labs=(), rects=(), save=0):
    labs = [l for l in labs if l and not d3.in_foot(EPID, g)]
    rr = [lab_rect(l) for l in labs] + [r for r in rects if r[4] > 0]
    if save > 0: rr.append((280, 905, 520, 150, eout(save)))
    d3.bg(EPID, c, g, rr)
    for l in labs: label(c, *l)


def ep(voice, lines, scenes, keys, gap=0.4):
    return {"voice": voice, "lines": lines, "tempo": 1.0, "lead": 0.2, "gap": gap, "tail": 1.0, "cap": DCAP2, "motes": False, "alive": False,
            "scenes": scenes, "music": "m05_ambient_piano.mp3", "music_vol": 0.14,
            "sfx": lambda starts, durs: [(s - 0.15, "whoosh", -28) for s in starts[1:]], "keys": keys}

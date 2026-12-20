"""DXB Explained (3D): what's inside the Burj Khalifa. Same voice and facts as dxb_burj (see that file for sources).
Background: dxb3d/eps/dxb_burj3.js rendered by d3.py; overlays are glass cards anchored to the tower."""
import math
from mk import *
from dxb import *
import d3
from mk_eps.dxb_burj import LINES

EPID = "dxb_burj3"
INKD = hexc("#1C1E1E")


def tag(c, g, key, label, sub, a, side, col, ys=0):
    """glass label card with a leader line to a floor of the tower"""
    if a <= 0: return []
    x, y = d3.anc(EPID, g, "y" + key)
    w, h = 400, 112
    cx = 540 + side * 250; cx = max(60 + w / 2, min(900 - w / 2, cx)); cy = max(330, min(1130, y + ys))
    bx, by = cx - w / 2, cy - h / 2
    return [(bx, by, w, h, a, x, y, label, sub, col, side)]


def draw_tags(c, tags):
    for (bx, by, w, h, a, x, y, label, sub, col, side) in tags:
        ex = bx if side > 0 else bx + w
        c.set_source_rgba(*IVORY, 0.95 * a); c.set_line_width(2.5); c.move_to(x, y); c.line_to(ex, by + h / 2); c.stroke()
        glow(c, x, y, 26, IVORY, 0.8 * a); c.arc(x, y, 7, 0, 6.2832); c.set_source_rgba(*IVORY, a); c.fill()
        s = 0.94 + 0.06 * back(a)
        c.save(); c.translate(bx + w / 2, by + h / 2); c.scale(s, s); c.translate(-bx - w / 2, -by - h / 2)
        gcard(c, bx, by, w, h, a)
        c.set_source_rgba(*col, a); rrect(c, bx + 20, by + 22, 6, h - 44, 3); c.fill()
        serif(c, label, bx + 44, by + 56, 40, INKD, a, "l")
        small(c, sub, bx + 44, by + 90, 18, CHAMP_D, a, "l", 3)
        c.restore()


def paint(c, g, tags=(), extra=()):
    rects = [(t[0], t[1], t[2], t[3], t[4]) for t in tags] + list(extra)
    d3.bg(EPID, c, g, rects)
    draw_tags(c, tags)


def level_chip(c, g, m, a=1.0):
    x, y = d3.anc(EPID, g, "ycur", (540, 900))


def stat_card(c, x, y, big, lab, a, w=300, h=150):
    if a <= 0: return
    gcard(c, x - w / 2, y - h / 2, w, h, a)
    serif(c, big, x, y + 14, 64, TEAL, a); small(c, lab, x, y + 50, 18, CHAMP_D, a, "c", 4)


def hook_title(c, lt, a=1.0):
    k1, k2 = eout(seg(lt, 0.0, 0.5)), eout(seg(lt, 0.15, 0.65))
    small(c, "Inside the Burj Khalifa", 540, 250, 24, IVORY, k1 * a)
    for i, (s_, col) in enumerate((("What's inside", IVORY), ("all 163 floors?", hexc("#F3D9A4")))):
        k = (k1, k2)[i]
        c.save(); c.set_source_rgba(0, 0, 0, 0)
        serif(c, s_, 540, 330 + i * 84 + 20 * (1 - k), 84, (0.08, 0.1, 0.1), 0.25 * k * a)
        serif(c, s_, 540, 326 + i * 84 + 20 * (1 - k), 84, col, k * a); c.restore()


def s0(c, lt, d, g):
    ka, kb = eout(seg(lt, 0.7, 1.1)), eout(seg(lt, 1.1, 1.5))
    paint(c, g, extra=[(670, 700, 300, 150, ka), (670, 880, 300, 150, kb)])
    hook_title(c, lt)
    stat_card(c, 820, 775, "828 m", "To the tip", ka); stat_card(c, 820, 955, "163", "Floors", kb)


def s1(c, lt, d, g):
    k1 = eout(seg(lt, 1.0, 1.5)); k2 = eout(seg(lt, d * 0.5, d * 0.5 + 0.5))
    paint(c, g, tag(c, g, "hotel", "Armani Hotel", "Up to level 8", k1, -1, CHAMP) + tag(c, g, "res", "Armani Residences", "Levels 9 to 16", k2, 1, hexc("#C99A6A"), -150))


def s2(c, lt, d, g):
    kb = eout(seg(lt, 0.3, 0.9)); n = int(900 * eout(seg(lt, 0.4, d - 0.2)))
    paint(c, g, tag(c, g, "homes", f"About {n} homes", "Levels 19 to 108", kb, 1, TEAL_L))


def s3(c, lt, d, g):
    ko = eout(seg(lt, 0.8, 1.3)); kr = eout(seg(lt, d * 0.35, d * 0.35 + 0.4)); ka = eout(seg(lt, d * 0.65, d * 0.65 + 0.4))
    paint(c, g, tag(c, g, "off", "Offices", "Corporate Suites", ko, -1, hexc("#5F86A6"), 120) + tag(c, g, "rest", "Restaurant", "Level 122", kr, 1, hexc("#E0603E"), 60)
          + tag(c, g, "top", "At the Top", "Levels 124 and 125", ka, -1, hexc("#F0B040"), -140))


def s4(c, lt, d, g):
    k1 = eout(seg(lt, 0.3, 0.8)); k2 = eout(seg(lt, d * 0.5, d * 0.5 + 0.5))
    paint(c, g, tag(c, g, "deck", "555 m deck", "Level 148", k1, -1, hexc("#F0B040"), 140) + tag(c, g, "lounge", "Highest lounge", "585 m, levels 152 to 154", k2, 1, hexc("#C7506E"), -120))


def s5(c, lt, d, g):
    km = eout(seg(lt, 0.4, 0.9)) * (1 - eout(seg(lt, 2.6, 3.0))); kt = eout(seg(lt, 1.6, 2.0)) * (1 - eout(seg(lt, 3.4, 3.8)))
    ks = seg(lt, d - 2.4, d - 1.8)
    tg = tag(c, g, "mech", "Machines", "Broadcast and plant floors", km, -1, GREY, 120) + tag(c, g, "tip", "828 m", "The spire tip", kt, 1, CHAMP, 120)
    kf = eout(seg(lt, 3.6, 4.1))
    paint(c, g, tg, [(390, 640, 300, 150, kf)] + ([(300, 1000 - 70, 480, 140, eout(ks))] if ks > 0 else []))
    stat_card(c, 540, 715, "163 floors", "828 metres", kf, 300, 150)
    save_card(c, ks, 1000)


EP = {"voice": "dxb_burj", "lines": LINES, "tempo": 1.06, "lead": 0.2, "gap": 0.3, "tail": 1.0, "cap": DCAP, "motes": False, "alive": False,
      "scenes": [s0, s1, s2, s3, s4, s5], "music": "m05_ambient_piano.mp3", "music_vol": 0.14,
      "sfx": lambda starts, durs: [(s - 0.15, "whoosh", -28) for s in starts[1:]],
      "keys": ("burj", "khalifa", "armani", "hotel", "residences", "homes", "offices", "restaurant", "lounge", "spire")}

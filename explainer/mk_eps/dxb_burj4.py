"""DXB Explained v2 (3D dusk look): what's inside the Burj Khalifa. Facts and voice as dxb_burj."""
from mk import *
from dxb import *
import d3
from mk_eps.dxb_burj import LINES

EPID = "dxb_burj4"


def L(g, key, name, sub, a, side, col, dy=0):
    """returns (draw fn, glass rect) for a label pointing at a floor"""
    if a <= 0: return None
    ax, ay = d3.anc(EPID, g, "y" + key)
    w = max(300, 24 * len(name) + 70); h = 112
    x = 70 if side < 0 else W - 230 - w if False else 1010 - w - 140
    x = 60 if side < 0 else min(1010 - w, 640)
    y = max(330, min(1100, ay - h / 2 + dy))
    return (x, y, w, h, a, ax, ay, name, sub, col)


def paint(c, g, labs=(), extra=()):
    labs = [l for l in labs if l]
    d3.bg(EPID, c, g, [(l[0], l[1], l[2], l[3], l[4]) for l in labs] + list(extra))
    for (x, y, w, h, a, ax, ay, name, sub, col) in labs: label(c, x, y, ax, ay, name, sub, a, col)


def s0(c, lt, d, g):
    ka, kb = eout(seg(lt, 0.8, 1.2)), eout(seg(lt, 1.2, 1.6))
    paint(c, g, extra=[(680, 840, 290, 150, ka), (680, 1010, 290, 150, kb)])
    hero(c, "Inside the Burj Khalifa", "What's inside", "all 163 floors?", lt, 230)
    chip(c, 825, 915, "828 m", "To the tip", ka); chip(c, 825, 1085, "163", "Floors", kb)


def s1(c, lt, d, g):
    k1 = eout(seg(lt, 1.0, 1.5)); k2 = eout(seg(lt, d * 0.5, d * 0.5 + 0.5))
    paint(c, g, [L(g, "hotel", "Armani Hotel", "Up to level 8", k1, -1, GOLD2), L(g, "res", "Armani Residences", "Levels 9 to 16", k2, 1, hexc("#E8B98A"), -160)])


def s2(c, lt, d, g):
    kb = eout(seg(lt, 0.3, 0.9)); n = int(900 * eout(seg(lt, 0.4, d - 0.2)))
    paint(c, g, [L(g, "homes", f"About {n} homes", "Levels 19 to 108", kb, 1, hexc("#5FD0C0"))])


def s3(c, lt, d, g):
    ko = eout(seg(lt, 0.8, 1.3)); kr = eout(seg(lt, d * 0.35, d * 0.35 + 0.4)); ka = eout(seg(lt, d * 0.65, d * 0.65 + 0.4))
    paint(c, g, [L(g, "off", "Offices", "Corporate Suites", ko, -1, hexc("#7FA8D8"), 130), L(g, "rest", "Restaurant", "Level 122", kr, 1, hexc("#F07A55"), 60),
                 L(g, "top", "At the Top", "Levels 124 and 125", ka, -1, GOLD3, -150)])


def s4(c, lt, d, g):
    k1 = eout(seg(lt, 0.3, 0.8)); k2 = eout(seg(lt, d * 0.5, d * 0.5 + 0.5))
    paint(c, g, [L(g, "deck", "555 m deck", "Level 148", k1, -1, GOLD3, 150), L(g, "lounge", "Highest lounge", "585 m, levels 152 to 154", k2, 1, hexc("#E26D8E"), -130)])


def s5(c, lt, d, g):
    km = eout(seg(lt, 0.4, 0.9)) * (1 - eout(seg(lt, 2.6, 3.0))); kt = eout(seg(lt, 1.6, 2.0)) * (1 - eout(seg(lt, 3.4, 3.8)))
    ks = seg(lt, d - 2.4, d - 1.8); kf = eout(seg(lt, 3.6, 4.1)) * (1 - eout(seg(lt, d - 2.8, d - 2.4)))
    paint(c, g, [L(g, "mech", "Machines", "Plant and broadcast floors", km, -1, MUTE2, 120), L(g, "tip", "828 m", "The spire tip", kt, 1, GOLD3, 120)],
          [(395, 640, 290, 150, kf)] + ([(280, 905, 520, 150, eout(ks))] if ks > 0 else []))
    chip(c, 540, 715, "163 floors", "828 metres", kf, 290, 150)
    save2(c, ks, 980)


EP = {"voice": "dxb_burj", "lines": LINES, "tempo": 1.06, "lead": 0.2, "gap": 0.3, "tail": 1.0, "cap": DCAP2, "motes": False, "alive": False,
      "scenes": [s0, s1, s2, s3, s4, s5], "music": "m05_ambient_piano.mp3", "music_vol": 0.14,
      "sfx": lambda starts, durs: [(s - 0.15, "whoosh", -28) for s in starts[1:]],
      "keys": ("burj", "khalifa", "armani", "hotel", "residences", "homes", "offices", "restaurant", "lounge", "spire")}


def FOOT(tm):
    """real Dubai footage (Mixkit free licence) for the hook, the place shots and the ending"""
    S, T = tm["starts"], tm["total"]
    return [(0.0, S[1], "dubai-burj-khalifa-tower-time-lapse-20109.mp4", 0.0, "full", 0.5, 0.06),
            (S[5] + 3.8, T + 0.1, "burj-khalifa-lit-up-at-night-in-the-city-36290.mp4", 0.0, "full", 0.5, 0.05)]


EP["foot"] = FOOT

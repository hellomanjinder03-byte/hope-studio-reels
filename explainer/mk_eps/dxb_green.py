"""DXB Explained v2: how Dubai stays green in the desert. Remake of the proven @sellingdxb_team recycled water reel
(782 shares). Facts: Dubai Media Office and Dubai Municipality (about 90 percent of wastewater recycled, used for green
spaces and landscaping; network of 240 pumping stations), Zawya and Dubai Media Office (about 22 million cubic metres
of reclaimed water a month for irrigation), the same sources on reducing reliance on energy heavy desalination."""
from mk import *
from dxb import *
import d3

EPID = "dxb_green"
LINES = ["Dubai is a desert. So how are its parks and roadsides this green?",
         "Not with drinking water. Fresh water here is made from seawater, and that takes a lot of energy.",
         "So Dubai cleans the water you flush, and uses it again.",
         "About 90 percent of its wastewater is recycled, and sent through 240 pumping stations to parks, roads and gardens.",
         "Around 22 million cubic metres a month goes to irrigation.",
         "So every green verge you pass runs on recycled water. Save this, and share it with someone who thinks Dubai wastes water."]
AQUA = hexc("#6FE8E8")


def info(c, x, y, w, h, a, kick, big, sub=None, col=None):
    if a <= 0: return
    dcard(c, x, y, w, h, a); kicker(c, kick, x + 36, y + 52, a)
    serif(c, big, x + 36, y + 120, 60, col or GOLD3, a, "l")
    if sub: serif(c, sub, x + 36, y + 172, 34, IVORY2, a, "l", False)


def s0(c, lt, d, g):
    ka = 0 if d3.in_foot(EPID, g) else eout(seg(lt, 1.8, 2.3))
    ax, ay = d3.anc(EPID, g, "verge")
    d3.bg(EPID, c, g, [(80, 900, 420, 112, ka)] if ka > 0 else [])
    hero(c, "Dubai explained", "A desert,", "this green?", lt, 230)
    if ka > 0: label(c, 80, 900, ax, ay, "Sprinklers", "Every evening", ka, AQUA)


def s1(c, lt, d, g):
    k = eout(seg(lt, 0.5, 1.0)); kb = eout(seg(lt, d * 0.45, d * 0.45 + 0.4)); kc = eout(seg(lt, d * 0.7, d * 0.7 + 0.4))
    d3.bg(EPID, c, g, [(140, 250, 800, 230, k), (300, 1010, 480, 140, kc)])
    info(c, 140, 250, 800, 230, k, "Not drinking water", "Desalination", "fresh water made from seawater" if kb > 0 else None)
    chip(c, 540, 1080, "Energy heavy", "Costly to make", kc, 480, 140)


def s2(c, lt, d, g):
    k = eout(seg(lt, 0.3, 0.8))
    d3.bg(EPID, c, g, [(140, 250, 800, 230, k)])
    info(c, 140, 250, 800, 230, k, "Wastewater", "Cleaned and reused", "at treatment plants like this", AQUA)


def s3(c, lt, d, g):
    k1 = eout(seg(lt, 0.4, 0.9)); v = 90 * eout(seg(lt, 0.6, d * 0.4)); k2 = eout(seg(lt, d * 0.42, d * 0.42 + 0.4)); n = int(240 * eout(seg(lt, d * 0.45, d * 0.9)))
    d3.bg(EPID, c, g, [(80, 250, 440, 190, k1), (560, 250, 440, 190, k2)])
    for (x, k, big, lab) in ((80, k1, f"{v:.0f}%", "of wastewater recycled"), (560, k2, f"{n}", "pumping stations")):
        if k <= 0: continue
        dcard(c, x, 250, 440, 190, k); serif(c, big, x + 220, 352, 84, AQUA if x > 100 else GOLD3, k); small(c, lab, x + 220, 405, 17, MUTE2, k, "c", 3)


def s4(c, lt, d, g):
    k = eout(seg(lt, 0.4, 0.9)); v = 22 * eout(seg(lt, 0.6, d - 0.3))
    d3.bg(EPID, c, g, [(140, 250, 800, 230, k)])
    info(c, 140, 250, 800, 230, k, "Every month", f"{v:.0f} million m³", "of recycled water for irrigation", AQUA)


def s5(c, lt, d, g):
    k1 = eout(seg(lt, 0.6, 1.0)) * (1 - eout(seg(lt, d - 3.0, d - 2.6))); ks = seg(lt, d - 2.4, d - 1.8)
    if d3.in_foot(EPID, g): k1 = 0
    ax, ay = d3.anc(EPID, g, "verge")
    rects = ([(90, 420, 470, 112, k1)] if k1 > 0 else []) + ([(280, 905, 520, 150, eout(ks))] if ks > 0 else [])
    d3.bg(EPID, c, g, rects)
    if k1 > 0: label(c, 90, 420, ax, ay, "Recycled water", "Keeps this verge green", k1, AQUA)
    save2(c, ks, 980)


EP = {"voice": "dxb_green", "lines": LINES, "tempo": 1.0, "lead": 0.2, "gap": 0.35, "tail": 1.0, "cap": DCAP2, "motes": False, "alive": False,
      "scenes": [s0, s1, s2, s3, s4, s5], "music": "m05_ambient_piano.mp3", "music_vol": 0.14,
      "sfx": lambda starts, durs: [(s - 0.15, "whoosh", -28) for s in starts[1:]],
      "keys": ("desert", "green", "drinking", "seawater", "energy", "flush", "recycled", "pumping", "irrigation", "verge")}


def FOOT(tm):
    """real Dubai footage (Mixkit free licence) for the hook, the place shots and the ending"""
    S, T = tm["starts"], tm["total"]
    return [(0.0, S[1], "highway-in-the-dubai-marina-on-a-sunny-day-28704.mp4", 0.0, "full", 0.5, 0.05),
            (S[5] + 2.4, T + 0.1, "dubai-skyscrapers-and-highway-28641.mp4", 0.0, "full", 0.5, 0.05)]


EP["foot"] = FOOT

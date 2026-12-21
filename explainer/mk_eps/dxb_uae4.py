"""DXB Explained v2 (3D dusk look): UAE vs Dubai vs Abu Dhabi with real emirate borders. Facts and voice as dxb_uae3."""
from mk import *
from dxb import *
import d3
from mk_eps.dxb_uae3 import LINES, SMALL

EPID = "dxb_uae4"


def flash(c, lt, d):
    k = max(0, 1 - abs(lt - d - 0.1) / 0.25) if lt > d - 0.3 else 0
    if k > 0: c.set_source_rgba(1, 0.96, 0.88, k * 0.9); c.paint()


def info(c, x, y, w, h, a, kick, big, sub=None, col=None):
    if a <= 0: return
    dcard(c, x, y, w, h, a); kicker(c, kick, x + 36, y + 52, a)
    serif(c, big, x + 36, y + 118, 60, col or GOLD3, a, "l")
    if sub: serif(c, sub, x + 36, y + 170, 34, IVORY2, a, "l", False)


def s0(c, lt, d, g):
    k1, k2 = eout(seg(lt, 1.0, 1.4)), eout(seg(lt, 2.6, 3.0))
    d3.bg(EPID, c, g, [(190, 580, 700, 100, k1), (190, 700, 700, 100, k2)])
    hero(c, "UAE explained", "Dubai is not", "a country", lt, 230)
    for i, (q, k) in enumerate((("A country?", k1), ("The capital?", k2))):
        if k <= 0: continue
        y = 580 + i * 120; dcard(c, 190, y, 700, 100, k, 22); serif(c, q, 230, y + 64, 46, IVORY2, k, "l")
        kx = eout(seg(lt, (1.4, 3.0)[i], (1.7, 3.3)[i]))
        if kx > 0: rrect(c, 720, y + 22, 136, 56, 28); c.set_source_rgba(*hexc("#C2553F"), kx); c.fill(); small(c, "No", 788, y + 59, 24, IVORY2, kx, "c", 4)
    flash(c, lt, d + 0.2)


def s1(c, lt, d, g):
    k = eout(seg(lt, 0.8, 1.3)); kb = eout(seg(lt, d * 0.55, d * 0.55 + 0.4))
    d3.bg(EPID, c, g, [(140, 250, 800, 220, k)])
    info(c, 140, 250, 800, 220, k, "The country", "United Arab Emirates", "Seven emirates, seven rulers" if kb > 0 else None)


def s2(c, lt, d, g):
    d3.bg(EPID, c, g, [(170, 250, 740, 160, 1)])
    k0 = eout(seg(lt, 0.2, 0.6)); cur = None
    for i, (key, name, area, f) in enumerate(SMALL):
        nxt = SMALL[i + 1][3] * d if i + 1 < len(SMALL) else 99
        a = eout(seg(lt, f * d - 0.35, f * d + 0.05)) * (1 - eout(seg(lt, nxt - 0.35, nxt - 0.05)))
        if a > 0: cur = (key, name, area, a, i)
    dcard(c, 170, 250, 740, 160, k0)
    if cur is None: serif(c, "The small ones first", 540, 350, 52, IVORY2, k0)
    else:
        key, name, area, a, i = cur; x, y = d3.anc(EPID, g, "c_" + key)
        c.set_source_rgba(*GOLD3, 0.95 * a); c.set_line_width(2.5); c.move_to(540, 410); c.line_to(x, y); c.stroke()
        glow(c, x, y, 34, GOLD3, 0.9 * a); c.arc(x, y, 8, 0, 6.2832); c.set_source_rgba(*IVORY2, a); c.fill()
        kicker(c, "Smallest" if i == 0 else f"Number {i + 1} by size", 540, 300, a, "c")
        serif(c, name, 540, 364, 60, IVORY2, a); small(c, area, 540, 396, 18, GOLD2, a, "c", 3)


def s3(c, lt, d, g):
    k = eout(seg(lt, 0.5, 1.0)); kc = eout(seg(lt, d * 0.62, d * 0.62 + 0.4)); v = 84 * eout(seg(lt, 0.7, d * 0.55))
    d3.bg(EPID, c, g, [(140, 250, 800, 230, k)])
    info(c, 140, 250, 800, 230, k, "Biggest emirate", f"Abu Dhabi  {v:.0f}%", "of the whole country, 67,340 km²")
    if kc > 0:
        ax, ay = d3.anc(EPID, g, "c_abucity"); label(c, 120, 560, ax, ay, "Capital city", "Abu Dhabi", kc, GOLD2)


def s4(c, lt, d, g):
    k = eout(seg(lt, 0.3, 0.8))
    d3.bg(EPID, c, g, [(140, 250, 800, 230, k)])
    info(c, 140, 250, 800, 230, k, "Second biggest", "Dubai  5%", "of the land, 4,114 km²", hexc("#6FE0CF"))


def s5(c, lt, d, g):
    ka = eout(seg(lt, 0.2, 0.7)); kb = eout(seg(lt, d * 0.5, d * 0.5 + 0.5))
    d3.bg(EPID, c, g, [(60, 250, 470, 280, ka), (550, 250, 470, 280, kb)])
    for (x, k, kick, big, ls, col) in ((60, ka, "Abu Dhabi", "Capital", ["Most of the oil", "84% of the land"], GOLD3),
                                        (550, kb, "Dubai", "The hub", ["Business and trade", "Tourism"], hexc("#6FE0CF"))):
        if k <= 0: continue
        dcard(c, x, 250, 470, 280, k); kicker(c, kick, x + 32, 302, k); serif(c, big, x + 32, 366, 56, col, k, "l")
        for i, l in enumerate(ls): serif(c, l, x + 32, 420 + i * 44, 32, IVORY2, k, "l", False)
    flash(c, lt, d + 0.2)


def s6(c, lt, d, g):
    k = eout(seg(lt, 0.9, 1.4)); ks = seg(lt, d - 2.6, d - 2.0)
    d3.bg(EPID, c, g, [(170, 250, 740, 230, k)] + ([(280, 905, 520, 150, eout(ks))] if ks > 0 else []))
    if k > 0:
        dcard(c, 170, 250, 740, 230, k); kicker(c, "Dubai", 540, 305, k, "c")
        serif(c, "One emirate, one city", 540, 378, 58, GOLD3, k); serif(c, "Not a country", 540, 440, 40, IVORY2, k)
    save2(c, ks, 980)


EP = {"voice": "dxb_uae2", "lines": LINES, "tempo": 1.07, "lead": 0.2, "gap": 0.2, "tail": 1.0, "cap": DCAP2, "motes": False, "alive": False,
      "scenes": [s0, s1, s2, s3, s4, s5, s6], "music": "m05_ambient_piano.mp3", "music_vol": 0.14,
      "sfx": lambda starts, durs: [(s - 0.15, "whoosh", -28) for s in starts[1:]],
      "keys": ("dubai", "country", "capital", "uae", "emirates", "abu", "dhabi", "ajman", "sharjah", "fujairah", "khaimah", "quwain", "oil", "hub")}


def FOOT(tm):
    """real Dubai footage (Mixkit free licence) for the hook, the place shots and the ending"""
    S, T = tm["starts"], tm["total"]
    return [(0.0, S[1], "dubai-city-skyscrapers-and-the-burj-khalifa-20114.mp4", 1.0, "full", 0.62, 0.05),
            (S[5] + 3.5, S[6], "dubai-marina-time-lapse-20206.mp4", 1.0, "full", 0.5, 0.05),
            (S[6] + 3.0, T + 0.1, "dubai-city-skyscrapers-time-lapse-20113.mp4", 0.0, "full", 0.6, 0.05)]


EP["foot"] = FOOT

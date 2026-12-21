"""DXB Explained v2: how the Dubai Fountain works. Proven topic (Dubai Fountain explainers, about 9K likes for the
maintenance reel; owner picked it 21 Dec 2026). Facts: Wikipedia and The National (275 m long, five circles and two
arcs, jets up to 150 m, like a 50 storey building, 6,600 lights and 25 colour projectors, about 83,000 litres of water
in the air, high pressure shooters and oarsmen water robots by WET, the Bellagio fountain designers)."""
from dxbkit import *

EPID = "dxb_fountain"
LINES = ["The Dubai Fountain shoots water up to 150 metres high. As tall as a 50 storey building.",
         "It stretches 275 metres across Burj Lake, in five circles and two arcs.",
         "High pressure shooters fire the water up, and robotic nozzles called oarsmen swing it so it dances.",
         "More than 6,600 lights and 25 colour projectors light every move.",
         "At any moment of a show, around 83,000 litres of water are in the air.",
         "It was built by the team behind the Bellagio fountains in Las Vegas. Save this, and share it with someone visiting Dubai."]
AQUA = hexc("#7FE8FF")


def s0(c, lt, d, g):
    k = eout(seg(lt, 1.4, 1.9)); v = 150 * eout(seg(lt, 0.4, 2.2))
    paint(EPID, c, g, rects=[(300, 600, 480, 150, k)])
    hero(c, "Dubai Fountain", "Water shot", f"{v:.0f} m high", lt, 230)
    chip(c, 540, 675, "50 storeys", "As tall as a tower of", k, 480, 150)


def s1(c, lt, d, g):
    k = eout(seg(lt, 0.4, 0.9)); kc = eout(seg(lt, d * 0.3, d * 0.3 + 0.4)); ka = eout(seg(lt, d * 0.6, d * 0.6 + 0.4))
    labs = [lab(EPID, g, "ring", 600, 1010, "5 circles", None, kc, AQUA), lab(EPID, g, "arc", 80, 1010, "2 arcs", None, ka, GOLD3)]
    paint(EPID, c, g, labs, [(140, 250, 800, 220, k)])
    info(c, 140, 250, 800, 220, k, "Across Burj Lake", "275 metres long")
    (lx, ly), (rx, ry) = d3.anc(EPID, g, "left"), d3.anc(EPID, g, "right"); km = eout(seg(lt, 0.8, 1.6))
    if km > 0:
        c.set_source_rgba(*GOLD3, km); c.set_line_width(3); c.move_to(lx, ly); c.line_to(lx + (rx - lx) * km, ly + (ry - ly) * km); c.stroke()
        for x, y in ((lx, ly), (rx, ry)): c.arc(x, y, 7, 0, 6.2832); c.fill()


def s2(c, lt, d, g):
    k1 = eout(seg(lt, 0.8, 1.2)); k2 = eout(seg(lt, d * 0.5, d * 0.5 + 0.4))
    paint(EPID, c, g, [lab(EPID, g, "top", 80, 330, "Shooters", "Fire water straight up", k1, AQUA), lab(EPID, g, "oar", 520, 560, "Oarsmen", "Robots that swing the jets", k2, GOLD3)])


def s3(c, lt, d, g):
    k1 = eout(seg(lt, 0.3, 0.7)); k2 = eout(seg(lt, d * 0.45, d * 0.45 + 0.4)); n = int(6600 * eout(seg(lt, 0.4, d * 0.45)))
    paint(EPID, c, g, rects=[(80, 250, 440, 200, k1), (560, 250, 440, 200, k2)])
    two(c, k1, k2, [(f"{n:,}", "lights", GOLD3), ("25", "colour projectors", AQUA)])


def s4(c, lt, d, g):
    k = eout(seg(lt, 0.4, 0.9)); v = 83000 * eout(seg(lt, 0.5, d - 0.4))
    paint(EPID, c, g, rects=[(140, 250, 800, 230, k)])
    info(c, 140, 250, 800, 230, k, "In the air, at any moment", f"{v:,.0f} litres", "of water", AQUA)


def s5(c, lt, d, g):
    k = eout(seg(lt, 0.5, 1.0)) * (1 - eout(seg(lt, d - 2.8, d - 2.4))); ks = seg(lt, d - 2.4, d - 1.8)
    paint(EPID, c, g, rects=[(140, 250, 800, 230, k)], save=ks)
    info(c, 140, 250, 800, 230, k, "Designed by WET", "The Bellagio team", "the fountain makers of Las Vegas")
    save2(c, ks, 980)


EP = ep("dxb_fountain", LINES, [s0, s1, s2, s3, s4, s5], ("fountain", "150", "275", "circles", "arcs", "shooters", "oarsmen", "6,600", "lights", "projectors", "83,000", "bellagio"))


def FOOT(tm):
    """real Dubai footage (Mixkit free licence) for the hook, the place shots and the ending"""
    S, T = tm["starts"], tm["total"]
    return [(0.0, 4.5, "dubai-burj-khalifa-at-night-and-fountain-20112.mp4", 0.0, "full", 0.5, 0.05),
            (S[3], S[4], "downtown-dubai-lake-with-fontaine-at-night-30995.mp4", 0.5, "full", 0.5, 0.05),
            (S[5] + 2.5, T + 0.1, "burj-khalifa-skyscraper-at-night-and-fountain-20111.mp4", 0.0, "full", 0.5, 0.05)]


EP["foot"] = FOOT

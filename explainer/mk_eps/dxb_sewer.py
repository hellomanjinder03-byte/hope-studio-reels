"""DXB Explained: Dubai's deep sewer tunnels. Proven topic: The B1M "Dubai has a sewage problem" video and its
shorts. Facts: Dubai Strategic Sewerage Tunnels (DSST), Dubai Municipality: two deep tunnels, Bur Dubai 50 km and
Deira 25 km, about 140 km of link sewers, two terminal pump stations (Zawya, MEED); depths up to 90 m (The B1M);
converts the network from pumped to gravity (MEED, Parsons); replaces 11 major and more than 100 other pump
stations (MEED); about 120 pump stations replaced, saving about 100 GWh of electricity a year (MEED, Sep 2024,
source close to the project); total lifecycle cost AED80 billion, about 22 billion dollars (Zawya, MEED)."""
from dxbkit import *

EPID = "dxb_sewer"
LINES = ["Dubai is digging tunnels up to 90 metres under the city. For its sewage.",
         "Right now, more than 100 pump stations push the city's waste through pipes across town.",
         "The plan is two deep tunnels. 50 kilometres under Bur Dubai, and 25 under Deira.",
         "The tunnels slope gently downhill, so gravity moves the water. No pumping along the way.",
         "That lets Dubai switch off around 120 pump stations, and save about 100 gigawatt hours of power a year.",
         "Total cost? About 22 billion dollars. Save this, and share it with someone in Dubai."]
AQUA = hexc("#8FF0DC"); RED = hexc("#FF6A4D")


def s0(c, lt, d, g):
    v = 90 * eout(seg(lt, 0.3, 2.0))
    paint(EPID, c, g)
    hero(c, "Under Dubai", "Tunnels", f"{v:.0f} m deep", lt, 230)
    kr = eout(seg(lt, d - 1.6, d - 0.8))
    if kr > 0:
        (gx, gy), (tx, ty) = d3.anc(EPID, g, "ground"), d3.anc(EPID, g, "tbm")
        c.set_source_rgba(*GOLD3, kr); c.set_line_width(3); c.set_dash([10, 8]); c.move_to(gx, gy); c.line_to(gx, gy + (ty - gy) * kr); c.stroke(); c.set_dash([])
        serif(c, "90 m", gx + 24, (gy + ty) / 2 + 12, 40, GOLD3, kr, "l")


def s1(c, lt, d, g):
    k = eout(seg(lt, 0.3, 0.8)); n = int(100 * eout(seg(lt, 0.4, 2.0)))
    paint(EPID, c, g, rects=[(140, 250, 800, 230, k)])
    info(c, 140, 250, 800, 230, k, "Today", f"{n}+ pump stations", "push sewage across the city", RED)


def s2(c, lt, d, g):
    k1 = eout(seg(lt, 1.6, 2.0)); k2 = eout(seg(lt, d * 0.72, d * 0.72 + 0.4))
    paint(EPID, c, g, rects=[(80, 250, 440, 200, k1), (560, 250, 440, 200, k2)])
    two(c, k1, k2, [("50 km", "under Bur Dubai", GOLD3), ("25 km", "under Deira", GOLD3)])


def s3(c, lt, d, g):
    k = eout(seg(lt, 0.3, 0.8)); ka = eout(seg(lt, 1.2, 2.4))
    paint(EPID, c, g, rects=[(140, 250, 800, 230, k)])
    info(c, 140, 250, 800, 230, k, "A gentle slope", "Gravity does the work", "no pumping along the way", AQUA)
    if ka > 0:
        x0, y0, x1, y1 = 260, 1180, 260 + 560 * ka, 1180 + 90 * ka
        c.set_source_rgba(*AQUA, ka); c.set_line_width(8); c.set_line_cap(1); c.move_to(x0, y0); c.line_to(x1, y1); c.stroke()
        a = math.atan2(y1 - y0, x1 - x0)
        c.move_to(x1, y1); c.line_to(x1 - 30 * math.cos(a - 0.5), y1 - 30 * math.sin(a - 0.5)); c.move_to(x1, y1); c.line_to(x1 - 30 * math.cos(a + 0.5), y1 - 30 * math.sin(a + 0.5)); c.stroke()
        small(c, "FLOW", (x0 + x1) / 2, (y0 + y1) / 2 - 26, 20, AQUA, ka, "c", 5)


def s4(c, lt, d, g):
    k1 = eout(seg(lt, 0.4, 0.8)); k2 = eout(seg(lt, d * 0.5, d * 0.5 + 0.4))
    n = int(120 * eout(seg(lt, 0.6, d * 0.8))); gw = int(100 * eout(seg(lt, d * 0.5, d - 0.3)))
    paint(EPID, c, g, rects=[(80, 250, 440, 200, k1), (560, 250, 440, 200, k2)])
    two(c, k1, k2, [(f"{n}", "pump stations off", GOLD3), (f"{gw} GWh", "of power saved a year", AQUA)])


def s5(c, lt, d, g):
    k = eout(seg(lt, 0.4, 0.9)) * (1 - eout(seg(lt, d - 2.8, d - 2.4))); ks = seg(lt, d - 2.4, d - 1.8); v = 22 * eout(seg(lt, 0.6, 2.2))
    paint(EPID, c, g, rects=[(140, 250, 800, 230, k)], save=ks)
    info(c, 140, 250, 800, 230, k, "Whole life cost", f"${v:.0f} billion", "Dubai's sewer tunnels")
    save2(c, ks, 980)


EP = ep("dxb_sewer2", LINES, [s0, s1, s2, s3, s4, s5], ("90", "100", "pump", "stations", "50", "25", "gravity", "120", "gigawatt", "22", "billion"))

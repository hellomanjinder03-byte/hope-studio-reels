"""DXB Explained v2: the driverless Dubai Metro. Proven topic (Dubai Metro reels, 3.5M views; owner asked for metros
21 Dec 2026). Facts: RTA via The National and Gulf News (driven from the Operations Control Centre in Al Rashidiya,
backup in Jebel Ali; about 20 staff per shift in the OCC; Thales SelTrac communications based train control, trains
report their position by radio), Gulf News 2025 (nearly 90 km and 55 stations on the Red and Green Lines)."""
from dxbkit import *
import math

EPID = "dxb_metro"
LINES = ["Dubai's metro has no driver. So who is driving the train?",
         "Computers. Every train is run from a control centre in Al Rashidiya, with a backup in Jebel Ali.",
         "The trains talk to the system by radio, so it always knows where each one is, and keeps them safely apart.",
         "About 20 people per shift watch the whole network on giant screens.",
         "Today it runs almost 90 kilometres, with 55 stations on the Red and Green Lines.",
         "A city wide train, with nobody in the cab. Save this, and share it with someone who rides the metro."]
RED = hexc("#E0413A"); GRN = hexc("#3CC36A")


def s0(c, lt, d, g):
    k = eout(seg(lt, 1.4, 1.9))
    paint(EPID, c, g, [lab(EPID, g, "cab", 90, 1000, "The cab", "Nobody inside", k, GOLD3)])
    hero(c, "Dubai Metro", "No driver.", "So who drives?", lt, 230)


def s1(c, lt, d, g):
    k = eout(seg(lt, 0.5, 1.0)); kb = eout(seg(lt, d * 0.62, d * 0.62 + 0.4))
    paint(EPID, c, g, rects=[(140, 250, 800, 230, k), (300, 1000, 480, 130, kb)])
    info(c, 140, 250, 800, 230, k, "Operations Control Centre", "Al Rashidiya", "every train runs from here")
    chip(c, 540, 1065, "Jebel Ali", "Backup centre", kb, 480, 130)


def s2(c, lt, d, g):
    k = eout(seg(lt, 0.4, 0.9)); ax, ay = d3.anc(EPID, g, "cab")
    paint(EPID, c, g, rects=[(140, 250, 800, 230, k)])
    info(c, 140, 250, 800, 230, k, "Radio train control", "Always knows where", "each train is, and keeps them apart")
    for j in range(3):
        u = (g * 0.9 + j / 3) % 1; c.new_sub_path(); c.arc(ax, ay, 20 + 220 * u, 0, 6.2832); c.set_source_rgba(*hexc("#7FE0FF"), (1 - u) * 0.8 * k); c.set_line_width(3); c.stroke()


def s3(c, lt, d, g):
    k = eout(seg(lt, 0.4, 0.9)); n = int(20 * eout(seg(lt, 0.5, d * 0.7)))
    paint(EPID, c, g, rects=[(300, 250, 480, 200, k)])
    if k > 0: dcard(c, 300, 250, 480, 200, k); serif(c, f"About {n}", 540, 352, 76, GOLD3, k); small(c, "people per shift", 540, 404, 18, MUTE2, k, "c", 4)


def s4(c, lt, d, g):
    k = eout(seg(lt, 0.3, 0.8)); u = eout(seg(lt, 0.6, d * 0.6)); km = 90 * u; st = int(round(55 * u))
    paint(EPID, c, g, rects=[(90, 250, 900, 520, k)])
    if k <= 0: return
    dcard(c, 90, 250, 900, 520, k); kicker(c, "The network", 130, 302, k)
    red = [(150, 700), (290, 650), (430, 590), (560, 520), (650, 470), (760, 420), (880, 360), (950, 320)]
    grn = [(500, 360), (580, 420), (650, 470), (720, 540), (820, 610), (930, 660)]
    def poly(pts, col, frac):
        n = len(pts) - 1; f = frac * n; c.set_source_rgba(*col, k); c.set_line_width(10); c.move_to(*pts[0])
        for i in range(1, n + 1):
            if i <= f: c.line_to(*pts[i])
            else:
                a, b = pts[i - 1], pts[i]; r = f - (i - 1)
                if r > 0: c.line_to(a[0] + (b[0] - a[0]) * r, a[1] + (b[1] - a[1]) * r)
                break
        c.stroke()
    poly(red, RED, u); poly(grn, GRN, u)
    serif(c, f"{km:.0f} km", 130, 400, 70, GOLD3, k, "l"); serif(c, f"{st} stations", 130, 460, 44, IVORY2, k, "l")
    small(c, "Red Line", 160, 745, 16, RED, k, "l", 3); small(c, "Green Line", 800, 745, 16, GRN, k, "l", 3)


def s5(c, lt, d, g):
    k = eout(seg(lt, 0.5, 1.0)) * (1 - eout(seg(lt, d - 2.8, d - 2.4))); ks = seg(lt, d - 2.4, d - 1.8)
    paint(EPID, c, g, rects=[(170, 250, 740, 200, k)], save=ks)
    if k > 0: dcard(c, 170, 250, 740, 200, k); kicker(c, "A city wide train", 540, 305, k, "c"); serif(c, "Nobody in the cab", 540, 385, 58, GOLD3, k)
    save2(c, ks, 980)


EP = ep("dxb_metro", LINES, [s0, s1, s2, s3, s4, s5], ("metro", "driver", "computers", "control", "rashidiya", "jebel", "radio", "20", "screens", "90", "55", "stations", "cab"))


def FOOT(tm):
    """real Dubai footage (Mixkit free licence) for the hook, the place shots and the ending"""
    S, T = tm["starts"], tm["total"]
    return [(0.0, S[1], "fast-travel-in-the-dubai-metro-30182.mp4", 4.0, "full", 0.5, 0.03),
            (S[2], S[2] + 3.8, "dubai-train-station-and-highway-with-fast-traffic-20210.mp4", 0.0, "full", 0.4, 0.05),
            (S[4], S[5], "big-highway-in-dubai-city-39441.mp4", 0.0, "full", 0.5, 0.04),
            (S[5], T + 0.1, "fast-travel-in-the-dubai-metro-30182.mp4", 14.0, "full", 0.5, 0.03)]


EP["foot"] = FOOT

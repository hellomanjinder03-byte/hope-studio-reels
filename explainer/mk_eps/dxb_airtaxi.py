"""DXB Explained v2: the Dubai air taxi. Proven topic (Dubai flying taxi reels, about 8.3M views). Facts: Joby Aviation
S4 electric aircraft, vertical take off then wing borne cruise with six tilting propellers, top speed about 320 km/h,
range up to about 160 km (Joby); Dubai network starts with vertiports at Dubai International Airport (DXB) and Dubai
Marina, with Downtown Dubai and Palm Jumeirah next; DXB to Dubai Marina in about 10 minutes versus about 45 minutes by
car (RTA, AIN, Aerospace America, Dec 2026)."""
from dxbkit import *

EPID = "dxb_airtaxi"
LINES = ["Dubai Airport to Dubai Marina, in about 10 minutes. By air taxi.",
         "It's an electric aircraft by Joby. It lifts off straight up like a helicopter, then flies like a plane.",
         "Its propellers tilt forward for cruise, and it can reach up to 320 kilometres an hour.",
         "It lands on vertiports. The first two are at Dubai International Airport and Dubai Marina.",
         "By car, that trip can take up to 45 minutes in traffic.",
         "Next on the map, Downtown and the Palm. Save this, and share it with someone stuck in traffic."]
CY = hexc("#7FE0FF")


def s0(c, lt, d, g):
    k = eout(seg(lt, 0.2, 0.6)); n = int(10 * eout(seg(lt, 0.4, 2.0)))
    paint(EPID, c, g, [lab(EPID, g, "air", 560, 1000, "Air taxi", "Electric", eout(seg(lt, 1.8, 2.2)), CY)], rects=[(190, 230, 700, 250, k)])
    if k > 0:
        dcard(c, 190, 230, 700, 250, k); kicker(c, "DXB to Dubai Marina", 540, 285, k, "c")
        serif(c, f"{n} minutes", 540, 385, 84, GOLD3, k); small(c, "by air", 540, 440, 18, MUTE2, k, "c", 4)


def s1(c, lt, d, g):
    k = eout(seg(lt, 0.4, 0.9)); a1 = eout(seg(lt, d * 0.4, d * 0.4 + 0.4)); a2 = eout(seg(lt, d * 0.7, d * 0.7 + 0.4))
    paint(EPID, c, g, rects=[(140, 250, 800, 230, k), (80, 1000, 440, 130, a1), (560, 1000, 440, 130, a2)])
    info(c, 140, 250, 800, 230, k, "Joby, electric", "Up like a helicopter", "then flies like a plane")
    chip(c, 300, 1065, "Take off", "straight up", a1, 440, 130); chip(c, 780, 1065, "Cruise", "on its wing", a2, 440, 130)


def s2(c, lt, d, g):
    k = eout(seg(lt, 0.4, 0.9)); v = int(320 * eout(seg(lt, d * 0.45, d * 0.85)))
    paint(EPID, c, g, rects=[(240, 250, 600, 230, k)])
    if k > 0: dcard(c, 240, 250, 600, 230, k); kicker(c, "Propellers tilt forward", 540, 305, k, "c"); serif(c, f"{v} km/h", 540, 400, 84, GOLD3, k); small(c, "top speed", 540, 448, 17, MUTE2, k, "c", 4)


def s3(c, lt, d, g):
    k = eout(seg(lt, 0.4, 0.9)); a2 = eout(seg(lt, d * 0.55, d * 0.55 + 0.4))
    paint(EPID, c, g, [lab(EPID, g, "mar", 560, 1000, "Vertiport", "Dubai Marina", a2, CY)], rects=[(140, 250, 800, 230, k)])
    info(c, 140, 250, 800, 230, k, "Vertiports", "DXB and Marina", "the first two in Dubai")


def s4(c, lt, d, g):
    a1 = eout(seg(lt, 0.3, 0.8)); a2 = eout(seg(lt, d * 0.45, d * 0.45 + 0.4))
    paint(EPID, c, g, rects=[(80, 250, 440, 200, a1), (560, 250, 440, 200, a2)])
    two(c, a1, a2, [("10 min", "air taxi", CY), ("45 min", "by car, in traffic", hexc("#F0A35E"))])


def s5(c, lt, d, g):
    k = eout(seg(lt, 0.5, 1.0)) * (1 - eout(seg(lt, d - 2.8, d - 2.4))); ks = seg(lt, d - 2.4, d - 1.8)
    paint(EPID, c, g, rects=[(170, 250, 740, 200, k)], save=ks)
    if k > 0: dcard(c, 170, 250, 740, 200, k); kicker(c, "Next on the map", 540, 305, k, "c"); serif(c, "Downtown and the Palm", 540, 385, 52, GOLD3, k)
    save2(c, ks, 980)


EP = ep("dxb_airtaxi", LINES, [s0, s1, s2, s3, s4, s5], ("dubai", "marina", "10", "minutes", "air", "taxi", "joby", "helicopter", "plane", "tilt", "320", "vertiports", "45", "downtown", "palm"))


def FOOT(tm):
    """real Dubai footage (Mixkit free licence) for the hook, the place shots and the ending"""
    S, T = tm["starts"], tm["total"]
    return [(S[4], S[5], "dubai-city-roads-with-traffic-28705.mp4", 0.0, "full", 0.5, 0.05),
            (S[5], S[5] + 2.8, "downtown-dubai-cityscape-from-above-20211.mp4", 0.0, "full", 0.5, 0.05),
            (S[5] + 2.8, T + 0.1, "landscape-of-the-palm-jumeirah-in-dubai-30985.mp4", 2.0, "full", 0.5, 0.05)]


EP["foot"] = FOOT

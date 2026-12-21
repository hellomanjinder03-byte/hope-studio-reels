"""DXB Explained v2: how Sheikh Zayed Road keeps moving (Salik). Proven topic (Dubai roads explained reels, about 5M
views). Facts: Salik (RTA) launched July 2007, free flow RFID tag on the windscreen read by gates above the road, no
toll booths (salik.gov.ae, Gulf News); Al Garhoud and Al Barsha style gates on Sheikh Zayed Road span up to 12 lanes,
described as among the widest toll gates in the world (Gulf News); tariff Dh4, Dh6 at peak hours under variable
pricing from 31 January 2025 (RTA, Khaleej Times)."""
from dxbkit import *

EPID = "dxb_roads"
LINES = ["Sheikh Zayed Road is the busiest road in Dubai. Here's how it keeps moving.",
         "Salik has no toll booths. Gates above the road read a tag on your windscreen as you drive through.",
         "One gate on Sheikh Zayed Road covers 12 lanes, one of the widest toll gates in the world.",
         "Each pass costs 4 dirhams, or 6 at peak times.",
         "Salik started in 2007, to ease traffic on this road and push drivers onto other routes.",
         "No booths, no stopping, just a beep. Save this, and share it with someone who drives Sheikh Zayed Road every day."]
CY = hexc("#7FE0FF")


def s0(c, lt, d, g):
    k = eout(seg(lt, 1.6, 2.1))
    paint(EPID, c, g, rects=[(240, 1000, 600, 130, k)])
    hero(c, "Sheikh Zayed Road", "Never stops.", "Here's how.", lt, 230)
    chip(c, 540, 1065, "Salik", "the secret", k, 600, 130)


def s1(c, lt, d, g):
    k = eout(seg(lt, 0.4, 0.9)); kt = eout(seg(lt, 1.6, 2.0))
    paint(EPID, c, g, [lab(EPID, g, "gate", 560, 1000, "Salik gate", "Reads your tag", kt, CY)], rects=[(140, 250, 800, 230, k)])
    info(c, 140, 250, 800, 230, k, "Salik", "No toll booths", "a gate above the road reads a windscreen tag")


def s2(c, lt, d, g):
    k = eout(seg(lt, 0.4, 0.9)); n = int(12 * eout(seg(lt, 0.6, d * 0.6)))
    paint(EPID, c, g, rects=[(240, 250, 600, 230, k)])
    if k > 0: dcard(c, 240, 250, 600, 230, k); kicker(c, "One gate", 540, 305, k, "c"); serif(c, f"{max(n, 1)} lane" + ("s" if n > 1 else ""), 540, 400, 84, GOLD3, k); small(c, "among the widest in the world", 540, 448, 17, MUTE2, k, "c", 3)


def s3(c, lt, d, g):
    a1 = eout(seg(lt, 0.3, 0.8)); a2 = eout(seg(lt, d * 0.45, d * 0.45 + 0.4))
    paint(EPID, c, g, rects=[(80, 250, 440, 200, a1), (560, 250, 440, 200, a2)])
    two(c, a1, a2, [("Dh 4", "each pass", GOLD3), ("Dh 6", "at peak times", hexc("#F0A35E"))])


def s4(c, lt, d, g):
    k = eout(seg(lt, 0.4, 0.9)); yr = int(2000 + 7 * eout(seg(lt, 0.5, 1.4)))
    paint(EPID, c, g, rects=[(140, 250, 800, 230, k)])
    info(c, 140, 250, 800, 230, k, "Since", "July 2007", "to ease this road and spread the traffic")


def s5(c, lt, d, g):
    k = eout(seg(lt, 0.5, 1.0)) * (1 - eout(seg(lt, d - 2.8, d - 2.4))); ks = seg(lt, d - 2.4, d - 1.8)
    paint(EPID, c, g, rects=[(170, 250, 740, 200, k)], save=ks)
    if k > 0: dcard(c, 170, 250, 740, 200, k); kicker(c, "No booths, no stopping", 540, 305, k, "c"); serif(c, "Just a beep", 540, 385, 64, GOLD3, k)
    save2(c, ks, 980)


EP = ep("dxb_roads", LINES, [s0, s1, s2, s3, s4, s5], ("sheikh", "zayed", "salik", "booths", "gates", "tag", "12", "lanes", "4", "6", "peak", "2007", "beep"))


def FOOT(tm):
    """real Dubai footage (Mixkit free licence) for the hook, the place shots and the ending"""
    S, T = tm["starts"], tm["total"]
    return [(0.0, S[1], "big-highway-in-dubai-city-39441.mp4", 0.0, "full", 0.5, 0.05),
            (S[3], S[4], "dubai-city-roads-with-traffic-28705.mp4", 0.0, "full", 0.5, 0.05),
            (S[4], S[4] + 3.6, "aerial-view-of-dubai-city-traffic-28600.mp4", 0.0, "full", 0.5, 0.05),
            (S[4] + 3.6, S[5], "fast-traffic-on-the-highway-bridge-on-dubai-28702.mp4", 0.0, "full", 0.5, 0.05),
            (S[5] + 2.0, T + 0.1, "roads-with-traffic-in-dubais-night-28601.mp4", 0.0, "full", 0.5, 0.04)]


EP["foot"] = FOOT

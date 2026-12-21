"""DXB Explained v2: how the UAE makes more rain (cloud seeding). Proven topic (UAE cloud seeding reels, about 3.6M
views). Facts: National Centre of Meteorology (NCM) runs the UAE Research Program for Rain Enhancement Science; a
network of Doppler weather radars spots suitable convective clouds and pilots fire hygroscopic (salt) flares into
them; the salt particles help water vapour condense so droplets grow heavy enough to fall; NCM operates four seeding
aircraft and seven Doppler radars; seeding can raise rainfall by about 10 to 25 percent in suitable clouds (NCM via
Gulf News, The National, Khaleej Times); the UAE averages about 100 mm of rain a year (NCM via The National, Mar 2026;
Khaleej Times). Real footage: Mixkit free licence (Burj time lapse, desert rainstorm, storm clouds, rainy highway, skyline)."""
from dxbkit import *
import math

EPID = "dxb_rain"
LINES = ["The UAE gets very little rain. So it helps the clouds make more.",
         "Radar finds the right clouds. Then a plane flies in and fires salt flares into them.",
         "The salt pulls water vapour together, so the drops grow heavy enough to fall as rain.",
         "The National Centre of Meteorology uses four aircraft, and seven Doppler radars watching the sky.",
         "Studies show seeding can boost rainfall by 10 to 25 percent, in the right conditions.",
         "Rain, helped on purpose. Save this, and share it with someone who thinks it never rains here."]
CY = hexc("#7FE0FF")


def s0(c, lt, d, g):
    k = eout(seg(lt, 2.6, 3.0))
    paint(EPID, c, g, rects=[(240, 1000, 600, 130, k)])
    hero(c, "UAE", "Making rain", "on purpose", lt, 230)
    chip(c, 540, 1065, "Very little rain", "about 100 mm a year", k, 600, 130)


def s1(c, lt, d, g):
    a1 = eout(seg(lt, 0.4, 0.9)); a2 = eout(seg(lt, 3.4, 3.8))
    key, nm, sub = ("radar", "Doppler radar", "finds the right clouds") if lt < 3.2 else ("plane", "Seeding plane", "fires salt flares")
    paint(EPID, c, g, [lab(EPID, g, key, 90 if key == "radar" else 420, 1000, nm, sub, a1 if key == "radar" else a2, CY)], rects=[(140, 250, 800, 200, a1)])
    if a1 > 0: dcard(c, 140, 250, 800, 200, a1); kicker(c, "Step 1, then step 2", 180, 302, a1); serif(c, "Find it. Seed it.", 180, 380, 56, GOLD3, a1, "l")


def s2(c, lt, d, g):
    k = eout(seg(lt, 0.3, 0.8)); gr = eout(seg(lt, 1.0, d * 0.8))
    paint(EPID, c, g, rects=[(140, 250, 800, 420, k)])
    if k <= 0: return
    dcard(c, 140, 250, 800, 420, k); kicker(c, "Inside the cloud", 180, 302, k)
    cx, cy = 540, 480
    c.set_source_rgba(*IVORY2, k); c.rectangle(cx - 9, cy - 9, 18, 18); c.fill(); small(c, "salt", cx, cy + 50, 15, MUTE2, k, "c", 3)
    for i in range(14):
        a = i * 2 * math.pi / 14 + g * 0.3; r0 = 170 - 120 * gr; x = cx + r0 * math.cos(a); y = cy + r0 * 0.6 * math.sin(a)
        c.set_source_rgba(*CY, k * (1 - gr * 0.6)); c.arc(x, y, 5, 0, 6.2832); c.fill()
    R = 14 + 38 * gr; c.set_source_rgba(*CY, 0.85 * k * gr); c.move_to(cx, cy - R * 1.5)
    c.curve_to(cx + R, cy - R * 0.3, cx + R, cy + R, cx, cy + R); c.curve_to(cx - R, cy + R, cx - R, cy - R * 0.3, cx, cy - R * 1.5); c.fill()
    serif(c, "Heavy drop, falls" if gr > 0.8 else "Vapour gathers", 900, 640, 34, GOLD3, k, "r")


def s3(c, lt, d, g):
    a1 = eout(seg(lt, 0.6, 1.1)); a2 = eout(seg(lt, d * 0.55, d * 0.55 + 0.4)); k = eout(seg(lt, 0.3, 0.7))
    paint(EPID, c, g, rects=[(140, 250, 800, 120, k), (80, 400, 440, 200, a1), (560, 400, 440, 200, a2)])
    if k > 0: dcard(c, 140, 250, 800, 120, k); serif(c, "National Centre of Meteorology", 540, 325, 36, IVORY2, k)
    two(c, a1, a2, [("4", "aircraft", GOLD3), ("7", "Doppler radars", CY)], y=400)


def s4(c, lt, d, g):
    k = eout(seg(lt, 0.4, 0.9)); a = 10 * eout(seg(lt, 0.6, 1.4)); b = 25 * eout(seg(lt, 0.6, 2.4))
    paint(EPID, c, g, rects=[(190, 250, 700, 250, k)])
    if k > 0: dcard(c, 190, 250, 700, 250, k); kicker(c, "More rain", 540, 305, k, "c"); serif(c, f"+{a:.0f} to {b:.0f}%", 540, 405, 84, GOLD3, k); small(c, "in the right conditions", 540, 460, 17, MUTE2, k, "c", 4)


def s5(c, lt, d, g):
    k = eout(seg(lt, 0.5, 1.0)) * (1 - eout(seg(lt, d - 2.8, d - 2.4))); ks = seg(lt, d - 2.4, d - 1.8)
    paint(EPID, c, g, rects=[(170, 250, 740, 200, k)], save=ks)
    if k > 0: dcard(c, 170, 250, 740, 200, k); kicker(c, "Rain", 540, 305, k, "c"); serif(c, "Helped on purpose", 540, 385, 60, GOLD3, k)
    save2(c, ks, 980)


EP = ep("dxb_rain", LINES, [s0, s1, s2, s3, s4, s5], ("rain", "clouds", "radar", "plane", "salt", "flares", "vapour", "drops", "four", "aircraft", "seven", "doppler", "10", "25", "percent", "purpose"))


def FOOT(tm):
    S, T = tm["starts"], tm["total"]
    return [(0.0, 2.7, "dubai-burj-khalifa-tower-time-lapse-20109.mp4", 1.0, "full", 0.5, 0.06),
            (2.7, S[1], "rainstorm-clouds-approaching-the-desert-9592.mp4", 1.0, "full", 0.5, 0.05),
            (S[2], S[3], "dark-storm-clouds-and-rain-20749.mp4", 2.0, "full", 0.5, 0.04),
            (S[5] + 2.6, T + 0.1, "dubai-city-skyscrapers-and-the-burj-khalifa-20114.mp4", 1.0, "full", 0.62, 0.05)]


EP["foot"] = FOOT

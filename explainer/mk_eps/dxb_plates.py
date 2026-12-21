"""DXB Explained v2: the 55 million dirham number plate. Proven topic ($10 million plate reels, 5.4M and 3.7M views).
Facts: plate P 7 sold for Dh55 million at the Most Noble Numbers charity auction, April 2023, a world record for a
number plate (Khaleej Times, The National, Guinness); AA 9 for Dh38 million and D 5 for Dh33 million at earlier
Dubai auctions (Khaleej Times, The National); fewer digits and short codes fetch the highest prices; proceeds of the
Most Noble Numbers auctions go to charity (1 Billion Meals). Real footage: Mixkit free licence (Downtown Dubai,
Dubai Marina and Burj Khalifa at night). Plates drawn in the white Dubai plate style."""
from dxbkit import *

EPID = "dxb_plates"
LINES = ["In Dubai, a car number plate sold for 55 million dirhams. Just the plate.",
         "It was P 7, sold in 2023 at a charity auction, a world record.",
         "The rule is simple. The fewer the digits, the higher the price.",
         "Single digits and short codes sell for millions, like AA 9 for 38 million, and D 5 for 33 million.",
         "Buyers see them as a status symbol, like a rare watch, and big auctions often raise money for charity.",
         "So here, your plate can cost more than your car. Save this, and share it with a car lover."]


import math
RED = hexc("#D21F2B")


def plate(c, cx, cy, code, num, a, s=1.0, rot=0.0):
    """a white Dubai plate: code and DUBAI on the left, the number big on the right"""
    if a <= 0: return
    w, h = 520 * s, 120 * s
    c.save(); c.translate(cx, cy); c.rotate(rot); c.translate(-w / 2, -h / 2)
    rrect(c, 6 * s, 10 * s, w, h, 12 * s); c.set_source_rgba(0, 0, 0, 0.45 * a); c.fill()
    rrect(c, 0, 0, w, h, 12 * s); c.set_source_rgba(0.985, 0.985, 0.975, a); c.fill_preserve()
    c.set_source_rgba(0.1, 0.1, 0.1, a); c.set_line_width(4 * s); c.stroke()
    rrect(c, 8 * s, 8 * s, w - 16 * s, h - 16 * s, 8 * s); c.set_source_rgba(0.1, 0.1, 0.1, 0.5 * a); c.set_line_width(1.5 * s); c.stroke()
    c.select_font_face("Helvetica", 0, 1)
    c.set_font_size(30 * s); c.set_source_rgba(*RED, a); c.move_to(26 * s, 46 * s); c.show_text("DUBAI")
    c.set_font_size(54 * s); c.set_source_rgba(0.08, 0.08, 0.08, a); c.move_to(26 * s, 100 * s); c.show_text(code)
    c.set_font_size(96 * s); ext = c.text_extents(num); c.move_to(w - 30 * s - ext[4], 96 * s); c.show_text(num)
    c.restore()


def money(c, txt, y, a, sub=None):
    if a <= 0: return
    dcard(c, 190, y, 700, 200 if sub else 150, a); serif(c, txt, 540, y + 100, 78, GOLD3, a)
    if sub: small(c, sub, 540, y + 160, 18, MUTE2, a, "c", 4)


def s0(c, lt, d, g):
    k = eout(seg(lt, 0.15, 0.55)); n = 55 * eout(seg(lt, 0.3, 2.2)); kp = eout(seg(lt, 0.2, 0.9))
    paint(EPID, c, g, rects=[(190, 230, 700, 250, k)])
    if k > 0:
        dcard(c, 190, 230, 700, 250, k); kicker(c, "One number plate", 540, 285, k, "c")
        serif(c, f"Dh {n:.0f} million", 540, 385, 78, GOLD3, k); small(c, "just the plate", 540, 440, 18, MUTE2, k, "c", 4)
    plate(c, 540, 800 + 60 * (1 - kp), "P", "7", kp, 1.55 + 0.05 * math.sin(lt * 1.3), -0.03 + 0.02 * math.sin(lt))


def s1(c, lt, d, g):
    k = eout(seg(lt, 0.4, 0.9)); st = seg(lt, 1.6, 2.1)
    paint(EPID, c, g, rects=[(140, 250, 800, 230, k)])
    info(c, 140, 250, 800, 230, k, "Most Noble Numbers, 2023", "Charity auction", "a world record for a plate")
    plate(c, 540, 820, "P", "7", 1, 1.35, 0.0)
    if st > 0:
        sc = back(st); c.save(); c.translate(760, 720); c.rotate(-0.18); c.scale(sc, sc)
        rrect(c, -150, -44, 300, 88, 14); c.set_source_rgba(*NAVY, 0.92); c.fill_preserve(); c.set_source_rgba(*GOLD3, 1); c.set_line_width(4); c.stroke()
        serif(c, "World record", 0, 14, 42, GOLD3, 1); c.restore()


def s2(c, lt, d, g):
    k = eout(seg(lt, 0.3, 0.8)); r = [eout(seg(lt, 0.8 + i * 0.6, 1.2 + i * 0.6)) for i in range(3)]
    paint(EPID, c, g, rects=[(140, 250, 800, 160, k)])
    if k > 0: dcard(c, 140, 250, 800, 160, k); kicker(c, "The rule", 540, 300, k, "c"); serif(c, "Fewer digits, higher price", 540, 372, 44, GOLD3, k)
    for i, (code, num, p, col) in enumerate((("K", "48213", "cheap", MUTE2), ("K", "482", "pricey", IVORY2), ("P", "7", "millions", GOLD3))):
        y = 560 + i * 170; a = r[i]
        if a <= 0: continue
        plate(c, 400, y, code, num, a, 0.85)
        serif(c, p, 920, y + 16, 48, col, a, "r")


def s3(c, lt, d, g):
    a1 = eout(seg(lt, 0.6, 1.1)); a2 = eout(seg(lt, d * 0.62, d * 0.62 + 0.4))
    paint(EPID, c, g, rects=[(80, 250, 440, 200, a1), (560, 250, 440, 200, a2)])
    two(c, a1, a2, [("Dh 38m", "AA 9", GOLD3), ("Dh 33m", "D 5", GOLD3)])
    plate(c, 540, 640 + 40 * (1 - a1), "AA", "9", a1, 1.2, -0.02)
    plate(c, 540, 900 + 40 * (1 - a2), "D", "5", a2, 1.2, 0.02)


def s4(c, lt, d, g):
    k = eout(seg(lt, 0.4, 0.9)); kb = eout(seg(lt, d * 0.55, d * 0.55 + 0.4))
    paint(EPID, c, g, rects=[(140, 250, 800, 230, k), (240, 1000, 600, 130, kb)])
    info(c, 140, 250, 800, 230, k, "Why buy one", "A status symbol", "like a rare watch")
    chip(c, 540, 1065, "Charity", "where big auctions give", kb, 600, 130)


def s5(c, lt, d, g):
    k = eout(seg(lt, 0.5, 1.0)) * (1 - eout(seg(lt, d - 2.8, d - 2.4))); ks = seg(lt, d - 2.4, d - 1.8)
    paint(EPID, c, g, rects=[(170, 250, 740, 200, k)], save=ks)
    if k > 0: dcard(c, 170, 250, 740, 200, k); kicker(c, "In Dubai", 540, 305, k, "c"); serif(c, "Plate > car", 540, 385, 64, GOLD3, k)
    plate(c, 540, 700, "P", "7", k, 1.3)
    save2(c, ks, 980)


EP = ep("dxb_plates", LINES, [s0, s1, s2, s3, s4, s5], ("55", "million", "plate", "p", "7", "2023", "charity", "record", "fewer", "digits", "price", "aa", "9", "38", "d", "5", "33", "status", "watch", "car"))


def FOOT(tm):
    S, T = tm["starts"], tm["total"]
    return [(0.0, S[1], "city-buildings-and-burj-khalifa-at-night-20118.mp4", 0.0, "full", 0.55, 0.06),
            (S[1], S[2], "downtown-dubai-lake-with-fontaine-at-night-30995.mp4", 1.0, "full", 0.5, 0.05),
            (S[2], S[3], "dubai-city-skyscrapers-at-night-20115.mp4", 0.0, "full", 0.5, 0.05),
            (S[3], S[3] + 5.0, "dubai-marina-traffic-at-night-30971.mp4", 0.0, "full", 0.5, 0.05),
            (S[3] + 5.0, S[4], "dubai-cityscape-at-night-30992.mp4", 0.0, "full", 0.5, 0.05),
            (S[4], S[5], "aerial-view-of-dubai-downtown-30991.mp4", 0.0, "framed", 0.5, 0.04) if False else (S[4], S[4] + 4.8, "aerial-view-of-dubai-downtown-30991.mp4", 0.0, "full", 0.5, 0.04),
            (S[4] + 4.8, S[5], "dubai-billboard-and-cityscape-at-night-31014.mp4", 0.0, "full", 0.5, 0.04),
            (S[5], T + 0.1, "night-view-of-burj-kalifa-and-the-city-of-dubai-39451.mp4", 0.0, "full", 0.5, 0.05)]


EP["foot"] = FOOT

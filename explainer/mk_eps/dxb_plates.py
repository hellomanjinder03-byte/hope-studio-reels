"""DXB Explained v2: the 55 million dirham number plate. Proven topic ($10 million plate reels, 5.4M and 3.7M views).
Facts: plate P 7 sold for Dh55 million at the Most Noble Numbers charity auction, April 2023, a world record for a
number plate (Khaleej Times, The National, Guinness); AA 9 for Dh38 million and D 5 for Dh33 million at earlier
Dubai auctions (Khaleej Times, The National); fewer digits and short codes fetch the highest prices; proceeds of the
Most Noble Numbers auctions go to charity (1 Billion Meals)."""
from dxbkit import *

EPID = "dxb_plates"
LINES = ["In Dubai, a car number plate sold for 55 million dirhams. Just the plate.",
         "It was P 7, sold in 2023 at a charity auction, a world record.",
         "The rule is simple. The fewer the digits, the higher the price.",
         "Single digits and short codes sell for millions, like AA 9 for 38 million, and D 5 for 33 million.",
         "Buyers see them as a status symbol, like a rare watch, and big auctions often raise money for charity.",
         "So here, your plate can cost more than your car. Save this, and share it with a car lover."]


def s0(c, lt, d, g):
    k = eout(seg(lt, 0.2, 0.6)); n = 55 * eout(seg(lt, 0.3, 2.2))
    paint(EPID, c, g, rects=[(190, 230, 700, 250, k)])
    if k > 0:
        dcard(c, 190, 230, 700, 250, k); kicker(c, "One number plate", 540, 285, k, "c")
        serif(c, f"Dh {n:.0f} million", 540, 385, 78, GOLD3, k); small(c, "just the plate", 540, 440, 18, MUTE2, k, "c", 4)


def s1(c, lt, d, g):
    k = eout(seg(lt, 0.4, 0.9)); kl = eout(seg(lt, 1.0, 1.4))
    paint(EPID, c, g, [lab(EPID, g, "plate", 90, 1000, "P 7", "World record", kl, GOLD3)], rects=[(140, 250, 800, 230, k)])
    info(c, 140, 250, 800, 230, k, "Most Noble Numbers, 2023", "Charity auction", "a world record for a plate")


def s2(c, lt, d, g):
    k = eout(seg(lt, 0.3, 0.8)); r = [eout(seg(lt, 0.8 + i * 0.5, 1.2 + i * 0.5)) for i in range(3)]
    paint(EPID, c, g, rects=[(140, 250, 800, 400, k)])
    if k <= 0: return
    dcard(c, 140, 250, 800, 400, k); kicker(c, "The rule", 180, 302, k)
    for i, (pl, p, col) in enumerate((("12345", "cheap", MUTE2), ("123", "pricey", IVORY2), ("7", "millions", GOLD3))):
        y = 380 + i * 88; a = k * r[i]
        if a <= 0: continue
        rrect(c, 180, y - 34, 260, 64, 8); c.set_source_rgba(1, 1, 1, 0.92 * a); c.fill()
        serif(c, pl, 310, y + 12, 40, hexc("#111111"), a); serif(c, p, 900, y + 12, 44, col, a, "r")


def s3(c, lt, d, g):
    a1 = eout(seg(lt, 0.6, 1.1)); a2 = eout(seg(lt, d * 0.62, d * 0.62 + 0.4))
    paint(EPID, c, g, [lab(EPID, g, "plate2", 600, 1000, "AA 9" if a2 <= 0 else "D 5", "Dh 38 million" if a2 <= 0 else "Dh 33 million", a1, GOLD3)],
          rects=[(80, 250, 440, 200, a1), (560, 250, 440, 200, a2)])
    two(c, a1, a2, [("Dh 38m", "AA 9", GOLD3), ("Dh 33m", "D 5", GOLD3)])


def s4(c, lt, d, g):
    k = eout(seg(lt, 0.4, 0.9)); kb = eout(seg(lt, d * 0.55, d * 0.55 + 0.4))
    paint(EPID, c, g, rects=[(140, 250, 800, 230, k), (240, 1000, 600, 130, kb)])
    info(c, 140, 250, 800, 230, k, "Why buy one", "A status symbol", "like a rare watch")
    chip(c, 540, 1065, "Charity", "where big auctions give", kb, 600, 130)


def s5(c, lt, d, g):
    k = eout(seg(lt, 0.5, 1.0)) * (1 - eout(seg(lt, d - 2.8, d - 2.4))); ks = seg(lt, d - 2.4, d - 1.8)
    paint(EPID, c, g, rects=[(170, 250, 740, 200, k)], save=ks)
    if k > 0: dcard(c, 170, 250, 740, 200, k); kicker(c, "In Dubai", 540, 305, k, "c"); serif(c, "Plate > car", 540, 385, 64, GOLD3, k)
    save2(c, ks, 980)


EP = ep("dxb_plates", LINES, [s0, s1, s2, s3, s4, s5], ("55", "million", "plate", "p", "7", "2023", "charity", "record", "fewer", "digits", "price", "aa", "9", "38", "d", "5", "33", "status", "watch", "car"))

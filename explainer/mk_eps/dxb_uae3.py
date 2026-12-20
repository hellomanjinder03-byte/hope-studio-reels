"""DXB Explained (3D): UAE vs Dubai vs Abu Dhabi, with the real emirate borders (Natural Earth admin 1).
Owner 20 Dec 2026: show every emirate's real area on the map, small ones first, then Abu Dhabi, then Dubai, then the
difference, end on Dubai. Facts: MOFA UAE pages (Ajman 259 km2 smallest; Umm Al Quwain 720 km2 second smallest;
Ras Al Khaimah 1,684 km2; Sharjah 2,590 km2 third largest; Dubai 4,114 km2 second largest, about 5 percent; Abu Dhabi
67,340 km2, 84 percent, its city the federal capital), Wikipedia emirates table (Fujairah 1,166 km2), PBS (Abu Dhabi
produces most of the UAE's oil)."""
from mk import *
from dxb import *
import d3

EPID = "dxb_uae3"
INKD = hexc("#1C1E1E")
LINES = ["Dubai is not a country, and it isn't the capital. Here's the real map.",
         "The country is the UAE, seven emirates, each with its own ruler.",
         "The small ones first. Ajman, the smallest. Umm Al Quwain, Fujairah, Ras Al Khaimah, and Sharjah.",
         "Then Abu Dhabi, about 84 percent of the whole country. Its city is the capital.",
         "And Dubai, the second biggest, about 5 percent of the land.",
         "Abu Dhabi has the capital and most of the oil. Dubai is the hub for business, trade and tourism.",
         "So Dubai is one emirate and its city, not a country. Save this, and share it with someone who calls Dubai a country."]
SMALL = [("ajman", "Ajman", "259 km²", 0.27), ("umm", "Umm Al Quwain", "720 km²", 0.47), ("fujairah", "Fujairah", "1,166 km²", 0.62),
         ("ras", "Ras Al Khaimah", "1,684 km²", 0.75), ("sharjah", "Sharjah", "2,590 km²", 0.93)]
GLASS = []


def pill(c, g, key, name, sub, a, dx=0, dy=-70, col=TEAL):
    """name label floating above an emirate, with a hairline down to it"""
    if a <= 0: return
    x, y = d3.anc(EPID, g, "c_" + key)
    w = max(150, 22 * len(name) + 40); h = 78 if sub else 54
    bx, by = x + dx - w / 2, y + dy - h
    bx = max(50, min(W - 230 - w, bx)) if x > 700 else max(50, min(W - 60 - w, bx))
    c.set_source_rgba(*IVORY, 0.9 * a); c.set_line_width(2); c.move_to(x, y); c.line_to(bx + w / 2, by + h); c.stroke()
    c.arc(x, y, 6, 0, 6.2832); c.fill()
    gcard(c, bx, by, w, h, a, 16)
    c.set_source_rgba(*col, a); rrect(c, bx + 14, by + 14, 5, h - 28, 2.5); c.fill()
    serif(c, name, bx + 30, by + (36 if sub else 37), 30, INKD, a, "l")
    if sub: small(c, sub, bx + 30, by + 62, 16, CHAMP_D, a, "l", 2)
    return (bx, by, w, h, a)


def info(c, x, y, w, h, a, kicker, big, lines=(), col=TEAL):
    if a <= 0: return
    gcard(c, x, y, w, h, a)
    small(c, kicker, x + 34, y + 50, 18, CHAMP_D, a, "l", 4)
    serif(c, big, x + 34, y + 108, 54, col, a, "l")
    for i, l in enumerate(lines): serif(c, l, x + 34, y + 160 + i * 44, 32, INKD, a, "l", False)


def flash(c, lt, d):
    """soft white dip that hides the hard cut between the city and the map"""
    k = max(0, 1 - abs(lt - d - 0.1) / 0.25) if lt > d - 0.3 else 0
    if k > 0: c.set_source_rgba(1, 0.98, 0.94, k * 0.9); c.paint()


def s0(c, lt, d, g):
    k1, k2 = eout(seg(lt, 1.0, 1.4)), eout(seg(lt, 2.6, 3.0))
    d3.bg(EPID, c, g, [(200, 560, 680, 96, k1), (200, 680, 680, 96, k2)])
    ka, kb = eout(seg(lt, 0, 0.5)), eout(seg(lt, 0.15, 0.65))
    small(c, "UAE explained", 540, 250, 24, IVORY, ka)
    serif(c, "Dubai is not", 540, 340 + 20 * (1 - ka), 84, IVORY, ka); serif(c, "a country", 540, 424 + 20 * (1 - kb), 84, hexc("#F3D9A4"), kb)
    for i, (q, k) in enumerate((("A country?", k1), ("The capital?", k2))):
        if k <= 0: continue
        y = 560 + i * 120; gcard(c, 200, y, 680, 96, k); serif(c, q, 240, y + 62, 46, INKD, k, "l")
        kx = eout(seg(lt, (1.4, 3.0)[i], (1.7, 3.3)[i]))
        if kx > 0: rrect(c, 720, y + 20, 130, 56, 28); c.set_source_rgba(*hexc("#B5523E"), kx); c.fill(); small(c, "No", 785, y + 57, 24, IVORY, kx, "c", 4)
    flash(c, lt, d + 0.2)


def s1(c, lt, d, g):
    k = eout(seg(lt, 0.8, 1.3)); kb = eout(seg(lt, d * 0.55, d * 0.55 + 0.4))
    d3.bg(EPID, c, g, [(140, 250, 800, 230, k)])
    info(c, 140, 250, 800, 230, k, "The country", "United Arab Emirates", ["Seven emirates, seven rulers"] if kb > 0 else [])


def s2(c, lt, d, g):
    d3.bg(EPID, c, g, [(170, 250, 740, 150, 1)])
    k0 = eout(seg(lt, 0.2, 0.6))
    cur = None
    for i, (key, name, area, f) in enumerate(SMALL):
        nxt = SMALL[i + 1][3] * d if i + 1 < len(SMALL) else 99
        a = eout(seg(lt, f * d - 0.35, f * d + 0.05)) * (1 - eout(seg(lt, nxt - 0.35, nxt - 0.05)))
        if a > 0: cur = (key, name, area, a, i)
    gcard(c, 170, 250, 740, 150, k0)
    if cur is None:
        serif(c, "The small ones first", 540, 345, 50, INKD, k0)
    else:
        key, name, area, a, i = cur
        x, y = d3.anc(EPID, g, "c_" + key)
        c.set_source_rgba(*IVORY, 0.95 * a); c.set_line_width(2.5); c.move_to(540, 400); c.line_to(x, y); c.stroke()
        glow(c, x, y, 30, IVORY, 0.9 * a); c.arc(x, y, 8, 0, 6.2832); c.set_source_rgba(*IVORY, a); c.fill()
        small(c, ("Smallest" if i == 0 else f"Number {i + 1} by size"), 540, 300, 18, CHAMP_D, a, "c", 4)
        serif(c, name, 540, 360, 56, TEAL, a); small(c, area, 540, 390, 18, GREY, a, "c", 3)


def s3(c, lt, d, g):
    k = eout(seg(lt, 0.5, 1.0)); kc = eout(seg(lt, d * 0.62, d * 0.62 + 0.4)); v = 84 * eout(seg(lt, 0.7, d * 0.55))
    d3.bg(EPID, c, g, [(140, 250, 800, 250, k)])
    info(c, 140, 250, 800, 250, k, "Biggest emirate", f"Abu Dhabi  {v:.0f}%", ["of the whole country, 67,340 km²"], CHAMP_D)
    if kc > 0: pill(c, g, "abucity", "Capital city", "Abu Dhabi", kc, 0, -90, CHAMP)


def s4(c, lt, d, g):
    k = eout(seg(lt, 0.3, 0.8))
    d3.bg(EPID, c, g, [(140, 250, 800, 250, k)])
    info(c, 140, 250, 800, 250, k, "Second biggest", "Dubai  5%", ["of the land, 4,114 km²"], TEAL)


def s5(c, lt, d, g):
    ka = eout(seg(lt, 0.2, 0.7)); kb = eout(seg(lt, d * 0.5, d * 0.5 + 0.5))
    d3.bg(EPID, c, g, [(60, 250, 470, 270, ka), (550, 250, 470, 270, kb)])
    for (x, k, kick, big, ls, col) in ((60, ka, "Abu Dhabi", "Capital", ["Most of the oil", "84% of the land"], CHAMP_D),
                                        (550, kb, "Dubai", "The hub", ["Business and trade", "Tourism"], TEAL)):
        if k <= 0: continue
        gcard(c, x, 250, 470, 270, k); small(c, kick, x + 30, 300, 18, CHAMP_D, k, "l", 4); serif(c, big, x + 30, 360, 52, col, k, "l")
        for i, l in enumerate(ls): serif(c, l, x + 30, 412 + i * 42, 31, INKD, k, "l", False)
    flash(c, lt, d + 0.2)


def s6(c, lt, d, g):
    k = eout(seg(lt, 0.9, 1.4)); ks = seg(lt, d - 2.6, d - 2.0)
    d3.bg(EPID, c, g, [(170, 250, 740, 230, k)] + ([(300, 830, 480, 140, eout(ks))] if ks > 0 else []))
    if k > 0:
        gcard(c, 170, 250, 740, 230, k); small(c, "Dubai", 540, 305, 20, CHAMP_D, k, "c", 5)
        serif(c, "One emirate, one city", 540, 375, 56, TEAL, k); serif(c, "Not a country", 540, 440, 40, INKD, k)
    save_card(c, ks, 900)


EP = {"voice": "dxb_uae2", "lines": LINES, "tempo": 1.07, "lead": 0.2, "gap": 0.2, "tail": 1.0, "cap": DCAP, "motes": False, "alive": False,
      "scenes": [s0, s1, s2, s3, s4, s5, s6], "music": "m05_ambient_piano.mp3", "music_vol": 0.14,
      "sfx": lambda starts, durs: [(s - 0.15, "whoosh", -28) for s in starts[1:]],
      "keys": ("dubai", "country", "capital", "uae", "emirates", "abu", "dhabi", "ajman", "sharjah", "fujairah", "khaimah", "quwain", "oil", "hub")}

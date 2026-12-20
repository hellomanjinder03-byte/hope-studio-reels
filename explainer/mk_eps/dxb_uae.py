"""DXB Explained: UAE vs Dubai vs Abu Dhabi (remake of @geoglobe_tales DSQCn4yCVZ5, 144K shares / 24M views).
Facts: u.ae fact sheet and MOFA (federation of seven emirates, Abu Dhabi city is the capital, Abu Dhabi about 84 percent
of the land), CIA World Factbook (83,600 sq km; president elected by the Federal Supreme Council; the Ruler of Abu Dhabi)."""
import math
from mk import *
from dxb import *
from wdx import world

LINES = ["Dubai is not a country, and it isn't the capital. Here's how it works.",
         "The country is the United Arab Emirates, made of seven emirates.",
         "Abu Dhabi, Dubai, Sharjah, Ajman, Umm Al Quwain, Ras Al Khaimah and Fujairah. Each has its own ruler.",
         "The seven rulers form the Federal Supreme Council and elect the President, by tradition the Ruler of Abu Dhabi.",
         "Abu Dhabi is the biggest emirate, about 84 percent of the land, and its city is the capital.",
         "Dubai is an emirate and a city, the business hub. Save this, and share it with someone who calls Dubai a country."]

EM = [("Abu Dhabi", 54.37, 24.47, "abu", -1), ("Dubai", 55.27, 25.20, "dubai", 1), ("Sharjah", 55.39, 25.35, "sharjah", -1),
      ("Ajman", 55.44, 25.41, "ajman", -1), ("Umm Al Quwain", 55.55, 25.56, "umm", -1), ("Ras Al Khaimah", 55.94, 25.79, "ras", 1),
      ("Fujairah", 56.33, 25.13, "fujairah", 1)]


class Map:
    def __init__(s, lon, lat, k, cx=540, cy=880):
        s.lon, s.lat, s.k, s.cx, s.cy = lon, lat, k, cx, cy
        s.f = math.cos(math.radians(24.5))
    def p(s, lon, lat): return s.cx + (lon - s.lon) * s.k * s.f, s.cy - (lat - s.lat) * s.k


def mlerp(a, b, u):
    u = ease(u); return Map(lerp(a[0], b[0], u), lerp(a[1], b[1], u), math.exp(lerp(math.log(a[2]), math.log(b[2]), u)))


FULL = (54.0, 24.35, 175); DXB = (55.3, 25.2, 300); NORTH = (55.6, 25.4, 300)


def draw_map(c, M, g, prog=1.0, hi=None, hi_a=0.0, dim=0.0):
    # sea
    gr = cairo.LinearGradient(0, 0, 0, H); gr.add_color_stop_rgb(0, *hexc("#D6E6E3")); gr.add_color_stop_rgb(1, *hexc("#BBD5D1"))
    c.set_source(gr); c.paint()
    off = (g * 8) % 40
    c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(1)
    for i in range(60):
        y = i * 40 + off; c.move_to(0, y); c.line_to(W, y); c.stroke()
    Wd = world()
    for code in ("SAU", "OMN", "QAT", "IRN"):
        for poly in Wd[code]["polys"]:
            for i, (lo, la) in enumerate(poly[0]): (c.move_to if i == 0 else c.line_to)(*M.p(lo, la))
            c.close_path()
        c.set_source_rgba(*SAND, 0.9); c.fill_preserve(); c.set_source_rgba(*DUNE, 0.6); c.set_line_width(1.5); c.stroke()
    # UAE: drawn in, fill fades in after the outline
    polys = Wd["ARE"]["polys"]
    for poly in polys:
        for i, (lo, la) in enumerate(poly[0]): (c.move_to if i == 0 else c.line_to)(*M.p(lo, la))
        c.close_path()
    c.set_source_rgba(*IVORY, clamp(prog * 1.5 - 0.5)); c.fill_preserve()
    c.set_source_rgba(*TEAL, 1); c.set_line_width(3)
    c.set_dash([4000 * prog, 4000]); c.stroke(); c.set_dash([])
    if dim > 0:
        c.set_source_rgba(*SAND, dim * 0.5); c.paint()


def num_pin(c, x, y, n, k, col, g):
    if k <= 0: return
    u = (g * 0.7 + n * 0.13) % 1
    c.new_sub_path(); c.arc(x, y, 14 + 26 * u, 0, 6.2832); c.set_source_rgba(*col, (1 - u) * 0.45 * k); c.set_line_width(3); c.stroke()
    s_ = back(k); c.arc(x, y, 17 * s_, 0, 6.2832); c.set_source_rgba(*col, k); c.fill()
    small(c, str(n), x, y + 7, 18, IVORY, k, "c", 0)


def emirate_list(c, ks, y0=1010, hi=None):
    for i, (name, *_r) in enumerate(EM):
        k = ks[i]
        if k <= 0: continue
        col_ = i % 2; row = i // 2
        x = 130 + col_ * 370; y = y0 + row * 58 + 12 * (1 - k)
        c.arc(x, y - 8, 15, 0, 6.2832); c.set_source_rgba(*(CHAMP_D if hi == name else TEAL), k); c.fill()
        small(c, str(i + 1), x, y - 1, 16, IVORY, k, "c", 0)
        serif(c, name, x + 30, y + 4, 36, INK, k, "l")


def emirate_pins(c, M, g, ks, labels=True, hi=None):
    for i, (name, lo, la, _, side) in enumerate(EM):
        k = ks[i] if isinstance(ks, (list, tuple)) else ks
        if k <= 0: continue
        x, y = M.p(lo, la)
        col = CHAMP_D if (hi and name == hi) else TEAL
        num_pin(c, x, y, i + 1, k, col, g)


def s0(c, lt, d, g):
    dusk(c, g, 1180); sea(c, g, 1180); skyline(c, 1180 + 30 * (1 - eout(seg(lt, 0, 1.0))), g, 1.0 + 0.04 * lt / d, 540, 0.5, 0.8)
    title(c, "UAE explained", "Dubai is not", "a country", lt, 300)
    for i, (q, t0) in enumerate((("A country?", 0.9), ("The capital?", 2.2))):
        k = eout(seg(lt, t0, t0 + 0.35))
        if k <= 0: continue
        yy = 560 + i * 120
        card(c, 220, yy - 50, 640, 100, k)
        serif(c, q, 270, yy + 14, 48, INK, k, "l")
        kx = eout(seg(lt, t0 + 0.4, t0 + 0.7))
        if kx > 0:
            rrect(c, 690, yy - 32, 140, 64, 32); c.set_source_rgba(*hexc("#B5523E"), kx); c.fill()
            small(c, "No", 760, yy + 9, 26, IVORY, kx, "c", 4)


def s1(c, lt, d, g):
    M = mlerp(DXB, FULL, seg(lt, 0, 1.4))
    draw_map(c, M, g, eout(seg(lt, 0.3, 2.0)))
    k = eout(seg(lt, 0.6, 1.1))
    small(c, "The country", 540, 300, 26, CHAMP_D, k)
    serif(c, "United Arab Emirates", 540, 380, 70, INK, k)
    ks = [eout(seg(lt, d * 0.55 + i * 0.12, d * 0.55 + i * 0.12 + 0.3)) for i in range(7)]
    emirate_pins(c, M, g, ks, False)
    kn = eout(seg(lt, d * 0.55, d * 0.55 + 0.4))
    stat(c, 540, 1180, "7", "Emirates", kn, TEAL, 240, 140, 76)


def s2(c, lt, d, g):
    M = Map(54.0 + 0.6 * ease(seg(lt, 0, d)), 24.75 + 0.35 * ease(seg(lt, 0, d)), 175 + 60 * ease(seg(lt, 0, d)), 540, 640)
    draw_map(c, M, g)
    ks = [eout(seg(lt, 0.1 + i * d * 0.1, 0.4 + i * d * 0.1)) for i in range(7)]
    emirate_pins(c, M, g, ks, False)
    card(c, 80, 960, 800, 260, 1); emirate_list(c, ks, 1010)
    kr = eout(seg(lt, d * 0.8, d * 0.8 + 0.4))
    if kr > 0:
        card(c, 270, 250, 540, 110, kr); serif(c, "7 emirates, 7 rulers", 540, 322, 50, TEAL, kr)


def s3(c, lt, d, g):
    paper(c, g)
    kt = eout(seg(lt, 0.2, 0.7))
    small(c, "Highest authority", 540, 300, 24, CHAMP_D, kt)
    serif(c, "Federal Supreme Council", 540, 380, 66, INK, kt)
    cx, cy, R = 540, 820, 250
    # round table
    c.arc(cx, cy, 150, 0, 6.2832); c.set_source_rgba(*SAND, kt); c.fill_preserve(); c.set_source_rgba(*CHAMP, kt); c.set_line_width(3); c.stroke()
    kp = seg(lt, d * 0.55, d * 0.55 + 0.6)
    for i, (name, *_r) in enumerate(EM):
        a0 = -math.pi / 2 + i * 2 * math.pi / 7 + 0.15 * math.sin(g * 0.3)
        k = eout(seg(lt, 0.4 + i * 0.12, 0.8 + i * 0.12))
        if k <= 0: continue
        rr = R + 120 * (1 - k)
        x, y = cx + rr * math.cos(a0), cy + rr * math.sin(a0)
        pres = (i == 0)
        col = CHAMP if (pres and kp > 0) else TEAL
        s = 1 + (0.25 * back(kp) if pres else 0)
        c.arc(x, y, 46 * s, 0, 6.2832); c.set_source_rgba(*col, k); c.fill()
        c.arc(x, y - 10 * s, 13 * s, 0, 6.2832); c.set_source_rgba(*IVORY, k); c.fill()
        c.save(); c.translate(x, y + 18 * s); c.scale(1, 0.6); c.arc(0, 0, 22 * s, math.pi, 0); c.restore(); c.fill()
        small(c, name, x, y + 72 * s, 16, INK, k, "c", 2)
    if kp > 0:
        card(c, 230, 1110, 620, 120, eout(kp)); serif(c, "President", 540, 1165, 52, CHAMP_D, eout(kp))
        small(c, "By tradition, the Ruler of Abu Dhabi", 540, 1205, 20, GREY, eout(kp), "c", 3)


def s4(c, lt, d, g):
    M = mlerp((54.6, 25.1, 235), FULL, seg(lt, 0, 1.0))
    draw_map(c, M, g)
    x, y = M.p(54.37, 24.47)
    num_pin(c, x, y, 1, 1, CHAMP_D, g)
    k = eout(seg(lt, 0.4, 1.0)); v = 84 * eout(seg(lt, 0.6, d * 0.6))
    card(c, 160, 270, 760, 190, k)
    small(c, "Share of the UAE's land", 540, 320, 22, GREY, k)
    rrect(c, 210, 350, 660, 46, 23); c.set_source_rgba(*SAND, k); c.fill()
    rrect(c, 210, 350, 660 * v / 100, 46, 23); c.set_source_rgba(*TEAL, k); c.fill()
    serif(c, f"Abu Dhabi  {v:.0f}%", 540, 440, 48, TEAL, k)
    kc = eout(seg(lt, d * 0.62, d * 0.62 + 0.4))
    if kc > 0:
        stat(c, 540, 1130, "Capital", "Abu Dhabi city", kc, CHAMP_D, 420, 150, 70)


def s5(c, lt, d, g):
    if lt < 1.6:
        M = mlerp(FULL, DXB, seg(lt, 0, 1.6)); draw_map(c, M, g)
        x, y = M.p(55.27, 25.20); num_pin(c, x, y, 2, 1, TEAL, g)
    else:
        dusk(c, g, 1180); sea(c, g, 1180); skyline(c, 1180, g, 1.0, 540, eout(seg(lt, 1.6, 3.0)), 0.8)
        ka = eout(seg(lt, 1.7, 2.2))
        card(c, 190, 260, 700, 170, ka); serif(c, "Emirate + City", 540, 345, 64, TEAL, ka)
        small(c, "The UAE's business hub", 540, 395, 22, CHAMP_D, ka)
    save_card(c, seg(lt, d - 2.4, d - 1.8), 900)


def sfx(starts, durs):
    return [(s - 0.15, "whoosh", -28) for s in starts[1:]]


EP = {"voice": "dxb_uae", "lines": LINES, "tempo": 1.06, "lead": 0.2, "gap": 0.3, "tail": 1.0, "cap": DCAP, "motes": False,
      "scenes": [s0, s1, s2, s3, s4, s5], "music": "m05_ambient_piano.mp3", "music_vol": 0.14, "sfx": sfx,
      "keys": ("dubai", "country", "capital", "uae", "emirates", "abu", "dhabi", "president", "council", "ruler", "hub")}

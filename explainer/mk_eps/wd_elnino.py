"""World Decoded (GLOBE look): the strongest El Nino since 1950 is about to peak (23 Dec 2026).
Sources published 23 Dec 2026: Al Jazeera with AFP ("UN says 'exceptional' El Nino will peak in January, then remain strong"),
The Hawk with IANS ("Exceptional El Nino nears peak, impacts to persist into 2027: WMO"), Afreeque ("El Nino, the strongest since
1950, to peak in January, WMO says"). Original: WMO news release 22 Dec 2026; AFP via Yahoo 22 Dec; Fiji: PINA 21 Dec (state of
disaster extended 30 days).
Facts used: strongest El Nino since records began in 1950 (AJ, Afreeque); peak around January, very strong until March (AJ, Hawk,
Afreeque); El Nino = central and eastern equatorial Pacific warmer than normal, shifting winds and rainfall worldwide (AJ, Meridian,
WMO); deadly floods in Ecuador this week (AJ, Afreeque); Fiji drought emergency (Afreeque, AFP, WMO, PINA); 2026 one of the warmest
years on record, 2027 expected even warmer (AJ, Hawk, Afreeque)."""
import math, random
from mk import *
from wdg import *
from mk_eps.wd_crimeabridge import topfade, hl as _hl, pop, label_at
from mk_eps.wd_gitmo import soft


def hl(c, l1, l2, col2, t): _hl(c, l1, l2, col2, t, y=340)


LINES = ["The strongest El Niño since 1950 is about to peak... and it's messing with weather everywhere.",
         "El Niño means a huge strip of the Pacific Ocean, along the equator, gets much warmer than normal.",
         "That warm water moves the rain clouds... and shifts rain around the whole planet.",
         "So some places flood. This week, deadly floods hit Ecuador.",
         "Others dry out. Fiji is in a drought emergency.",
         "The UN weather agency says it peaks in January... and stays very strong until March.",
         "And 2027 could be even hotter than 2026, already one of the warmest years on record.",
         "One warm ocean, and the whole planet feels it. Save this, and send it to someone who blames the weather."]

FAR = (-70, 5, 470, 540, 880)
PAC = (-125, 2, 620, 540, 900)
PAC2 = (-115, 0, 1050, 540, 920)
ECU = (-78.5, -1.5, 3200, 540, 900)
FIJ = (-181.5, -17.5, 4200, 540, 900)
HOTW, HOTC = ORANGE, hexc("#FFB347")
RAINC = SKY
EARTHB, EARTHD = hexc("#7A5A3C"), hexc("#4A3524")


# ---------------- props ----------------
def warm(c, G, a, g, grow=1.0):
    """the warm strip of the Pacific along the equator: grows west from South America"""
    if a <= 0: return
    e = -82; w_ = -175 + (1 - grow) * 90
    for layer, (lat_h, col, al) in enumerate(((9, HOTW, 0.42), (5.5, HOTW, 0.6), (2.6, HOTC, 0.75))):
        pts = []
        for i in range(41):
            u = i / 40; lon = lerp(w_, e, u)
            h = lat_h * math.sin(math.pi * u) ** 0.6 * (1 + 0.08 * math.sin(g * 2.2 + u * 9 + layer))
            pts.append((lon, h))
        ring = pts + [(lo, -h * 0.85) for lo, h in reversed(pts)]
        first = True
        for lo, la in ring:
            x, y, z = G.p(lo, la)
            if z < 0: continue
            (c.move_to if first else c.line_to)(x, y); first = False
        if first: continue
        c.close_path(); c.set_source_rgba(*col, al * a); c.fill()
    cx, cy, z = G.p(lerp(w_, e, 0.55), 0)
    if z > 0: glow(c, cx, cy, G.R * 0.5, HOTW, 0.28 * a)


def equator(c, G, prog, a):
    c.set_source_rgba(*ICE, 0.75 * a); c.set_line_width(3); c.set_dash([14, 10]); first = True
    for i in range(int(361 * clamp(prog))):
        x, y, z = G.p(-180 + i, 0)
        if z < 0.05: first = True; continue
        (c.move_to if first else c.line_to)(x, y); first = False
    c.stroke(); c.set_dash([])


def cloud(c, x, y, s, a, rain=0.0, g=0.0, col=ICE):
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    if rain > 0:
        c.set_source_rgba(*RAINC, 0.8 * a * rain); c.set_line_width(4); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for k in range(7):
            ph = (g * 2.4 + k * 0.37) % 1; xx = -60 + k * 20
            c.move_to(xx - 6 * ph, 20 + 70 * ph); c.line_to(xx - 6 * ph - 6, 20 + 70 * ph + 24); c.stroke()
    for dx, dy, r in ((-45, 0, 34), (0, -22, 46), (46, 0, 34), (0, 8, 40)):
        c.new_sub_path(); c.arc(dx, dy, r, 0, 6.2832)
    c.set_source_rgba(*col, a); c.fill()
    c.restore()


def house(c, x, y, s, a, col=STEEL):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.rectangle(-70, -110, 140, 110); c.set_source_rgba(*col, a); c.fill()
    c.move_to(-90, -106); c.line_to(0, -180); c.line_to(90, -106); c.close_path(); c.set_source_rgba(*lerp3(col, SPACE, 0.35), a); c.fill()
    c.rectangle(-46, -80, 34, 34); c.rectangle(14, -80, 34, 34); c.set_source_rgba(*HOTC, 0.8 * a); c.fill()
    c.restore()


def flood(c, lt, g, a):
    """side view: rain, houses, water rising"""
    for i, (x, s) in enumerate(((270, 1.2), (540, 1.45), (810, 1.15))):
        house(c, x, 1160, s, a)
    for i in range(5):
        cloud(c, 160 + i * 190, 560 + 30 * math.sin(g + i), 1.05, a * 0.9, 1.0, g + i * 0.3, STEEL)
    lvl = 1200 - 190 * eout(seg(lt, 0.0, 1.8))
    c.move_to(60, lvl)
    for k in range(0, 961, 20): c.line_to(60 + k, lvl + 10 * math.sin(g * 4 + k * 0.03))
    c.line_to(1020, 1230); c.line_to(60, 1230); c.close_path()
    gr = cairo.LinearGradient(0, lvl, 0, 1230); gr.add_color_stop_rgba(0, *hexc("#3A7BC8"), 0.85 * a); gr.add_color_stop_rgba(1, *hexc("#0B2340"), 0.95 * a)
    c.set_source(gr); c.fill()


def drought(c, lt, g, a):
    """side view: blazing sun, cracked ground, an empty water tank"""
    glow(c, 540, 660, 330, HOTC, 0.35 * a)
    r = 110 + 6 * math.sin(g * 3)
    c.new_sub_path(); c.arc(540, 660, r, 0, 6.2832); c.set_source_rgba(*HOTC, a); c.fill()
    c.set_source_rgba(*HOTC, 0.8 * a); c.set_line_width(8); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(12):
        an = k * math.pi / 6 + g * 0.3
        c.move_to(540 + math.cos(an) * (r + 24), 660 + math.sin(an) * (r + 24)); c.line_to(540 + math.cos(an) * (r + 62), 660 + math.sin(an) * (r + 62)); c.stroke()
    c.rectangle(60, 1040, 960, 190); c.set_source_rgba(*EARTHB, a); c.fill()
    rr = random.Random(5); u = eout(seg(lt, 0.2, 1.6))
    c.set_source_rgba(*EARTHD, a); c.set_line_width(5)
    for k in range(9):
        x = 110 + k * 105 + rr.uniform(-20, 20); c.move_to(x, 1040)
        y = 1040
        for j in range(4):
            x += rr.uniform(-30, 30); y += 45 * u; c.line_to(x, y)
        c.stroke()


def timeline(c, lt, g, a):
    months = ["DEC", "JAN", "FEB", "MAR", "APR"]
    x0, x1, base = 140, 860, 1100
    c.set_source_rgba(*ICE, 0.5 * a); c.set_line_width(3); c.move_to(x0, base); c.line_to(x1, base); c.stroke()
    for i, m in enumerate(months):
        x = lerp(x0, x1, i / 4); text(c, m, x, base + 54, 34, ORANGE if m == "JAN" else ICE, a, GH)
    vals = [0.82, 1.0, 0.92, 0.78, 0.5]
    prog = eout(seg(lt, 0.2, 2.6)); n = 80
    pts = []
    for k in range(n + 1):
        u = k / n * 4; i = min(3, int(u)); f = u - i; f = f * f * (3 - 2 * f)
        v = lerp(vals[i], vals[i + 1], f); pts.append((lerp(x0, x1, k / n), base - 520 * v))
    m = int(n * prog)
    if m > 1:
        c.move_to(x0, base)
        for x, y in pts[:m + 1]: c.line_to(x, y)
        c.line_to(pts[m][0], base); c.close_path()
        gr = cairo.LinearGradient(0, base - 520, 0, base); gr.add_color_stop_rgba(0, *ORANGE, 0.55 * a); gr.add_color_stop_rgba(1, *ORANGE, 0.05 * a)
        c.set_source(gr); c.fill()
        c.set_source_rgba(*ORANGE, a); c.set_line_width(7)
        for i, (x, y) in enumerate(pts[:m + 1]): (c.move_to if i == 0 else c.line_to)(x, y)
        c.stroke()
    px, py = pts[n // 4]
    if prog > 0.3:
        k = eout(seg(lt, 0.9, 1.3)); glow(c, px, py, 70, ORANGE, 0.8 * k * a)
        c.new_sub_path(); c.arc(px, py, 14, 0, 6.2832); c.set_source_rgba(*ICE, k * a); c.fill()
        text(c, "PEAK", px, py - 40, 42, ICE, k * a, GH)
    # very strong band to March
    kb = eout(seg(lt, 2.4, 3.0))
    if kb > 0:
        xm = lerp(x0, x1, 3 / 4); xe = lerp(x0, xm, kb)
        rrect(c, x0, base + 84, xe - x0, 46, 23); c.set_source_rgba(*ORANGE, 0.9 * a); c.fill()
        text(c, "VERY STRONG UNTIL MARCH", (x0 + xm) / 2, base + 117, 26, SPACE, kb * a, GH)


def thermo(c, x, base, h, fill, a, col=ORANGE, label="", sub="", subcol=ICE):
    """a tall thermometer bar with a bulb, filled to `fill` of h"""
    if a <= 0: return
    rrect(c, x - 36, base - h, 72, h, 36); c.set_source_rgba(*hexc("#0E1A2B"), 0.9 * a); c.fill_preserve(); c.set_source_rgba(*ICE, 0.5 * a); c.set_line_width(3); c.stroke()
    fh = (h - 30) * fill
    rrect(c, x - 22, base - fh, 44, fh + 10, 22); c.set_source_rgba(*col, a); c.fill()
    c.new_sub_path(); c.arc(x, base + 30, 58, 0, 6.2832); c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(*ICE, 0.5 * a); c.stroke()
    glow(c, x, base - fh, 90, col, 0.4 * a)
    if label: text(c, label, x, base + 140, 64, ICE, a, GH)
    if sub:
        for i, line in enumerate(sub.split("|")): text(c, line, x, base + 186 + i * 34, 24, subcol, a, BODY, True, track=2)


# ---------------- scenes ----------------
def s0(c, lt, d, g):
    space(c, g)
    G = cam(FAR, PAC, seg(lt, 0.0, 2.6))
    orbit(c, G, g, 0.22 * (1 - seg(lt, 1.6, 2.6)))
    earth(c, G, g, {}, 1)
    warm(c, G, 0.75 + 0.25 * math.sin(g * 3), g)
    label_at(c, G, -128, 13, "PACIFIC", eout(seg(lt, 2.4, 2.9)), ICE, 36)
    topfade(c, 520)
    hl(c, "STRONGEST EL NIÑO", "SINCE 1950", ORANGE, lt + 0.7)
    pop(c, 540, 1110, lt, 3.0, lambda a: stat(c, 0, 0, "PEAK: JANUARY", "ABOUT TO HIT ITS HIGHEST", a, size=74, w=620))


def s1(c, lt, d, g):
    space(c, g)
    G = cam(PAC, PAC2, seg(lt, 0, d))
    earth(c, G, g, {}, 1)
    equator(c, G, seg(lt, 0.3, 1.8), 1)
    x, y, z = G.p(-150, 0)
    if lt > 1.4: text(c, "EQUATOR", 250, y - 200, 32, ICE, eout(seg(lt, 1.4, 1.8)), GH)
    warm(c, G, eout(seg(lt, 2.0, 2.6)), g, eout(seg(lt, 2.0, 3.6)))
    label_at(c, G, -112, 22, "PACIFIC OCEAN", eout(seg(lt, 0.8, 1.2)), ICE, 36)
    topfade(c, 520)
    hl(c, "EL NIÑO =", "A HOT PACIFIC", ORANGE, lt)
    pop(c, 540, 1120, lt, 3.7, lambda a: stat(c, 0, 0, "MUCH WARMER", "THAN NORMAL", a, size=64, w=620, h=170))


def s2(c, lt, d, g):
    space(c, g)
    G = Globe(-150 + 3 * lt, 5, 560, 540, 920)
    earth(c, G, g, {}, 1)
    warm(c, G, 1, g)
    # rain clouds drift east from Asia toward the warm water
    u = eout(seg(lt, 0.2, 2.4))
    for i, (lo0, la) in enumerate(((150, 2), (160, -6), (140, 8))):
        x, y, z = G.p(lerp(lo0, lo0 + 60 + i * 8, u), la)
        if z > 0: cloud(c, x, y - 50, 1.05, 1, 1.0, g + i, ICE)
    # arcs: rain pushed around the planet
    if lt > 2.2:
        for i, dst in enumerate(((-60, 40), (-150, 55), (130, -25), (-60, -25))):
            great_arc(c, G, (-110, 0), dst, seg(lt, 2.2 + i * 0.25, 3.2 + i * 0.25), 0.9, SKY)
    topfade(c, 520)
    hl(c, "IT MOVES", "THE RAIN", ORANGE, lt)


def s3(c, lt, d, g):
    space(c, g)
    if lt < 1.3:
        G = cam(PAC2, ECU, seg(lt, 0, 1.1))
        earth(c, G, g, {"ECU": ORANGE}, 1)
        pin(c, G, -78.5, -1.5, "ECUADOR", g, eout(seg(lt, 0.5, 0.9)), side=1, dy=-140)
        topfade(c, 520)
        hl(c, "SOME PLACES", "FLOOD", SKY, lt)
        return
    t = lt - 1.3
    horizon(c, g, 0.55, -78 + t, -40)
    flood(c, t, g, eout(seg(t, 0, 0.3)))
    topfade(c, 470)
    hl(c, "DEADLY FLOODS", "ECUADOR", SKY, lt)
    pop(c, 540, 530, lt, 1.6, lambda a: (rrect(c, -150, -30, 300, 60, 30), c.set_source_rgba(*ORANGE, a), c.fill(), text(c, "THIS WEEK", 0, 11, 28, SPACE, a, GH)))


def s4(c, lt, d, g):
    space(c, g)
    if lt < 1.2:
        G = cam((-172, -14, 900, 540, 900), FIJ, seg(lt, 0, 1.0))
        earth(c, G, g, {"FJI": ORANGE}, 1)
        pin(c, G, 178.5, -17.5, "FIJI", g, eout(seg(lt, 0.4, 0.8)), side=-1, dy=-140)
        topfade(c, 520)
        hl(c, "OTHERS", "DRY OUT", HOTC, lt)
        return
    t = lt - 1.2
    horizon(c, g, 0.55, 178 + t, -45)
    drought(c, t, g, eout(seg(t, 0, 0.3)))
    topfade(c, 470)
    hl(c, "FIJI", "DROUGHT EMERGENCY", HOTC, t)


def s5(c, lt, d, g):
    space(c, g); horizon(c, g, 0.55, -120 + lt, -42)
    topfade(c, 470)
    hl(c, "UN WEATHER AGENCY:", "PEAK IN JANUARY", ORANGE, lt)
    timeline(c, lt, g, eout(seg(lt, 0, 0.3)))


def s6(c, lt, d, g):
    space(c, g); horizon(c, g, 0.55, -100 + lt, -42)
    topfade(c, 470)
    hl(c, "2027", "EVEN HOTTER?", ORANGE, lt)
    k1 = eout(seg(lt, 0.2, 1.4)); k2 = eout(seg(lt, 1.0, 2.6))
    thermo(c, 330, 1000, 520, 0.72 * k1, eout(seg(lt, 0.0, 0.3)), STEEL, "2026", "ONE OF THE WARMEST|ON RECORD")
    thermo(c, 750, 1000, 520, 0.95 * k2, eout(seg(lt, 0.6, 0.9)), ORANGE, "2027", "COULD BE|EVEN HOTTER", ORANGE)
    if lt > 2.6:
        k = back(seg(lt, 2.6, 3.0)); text(c, "?", 880, 640 + 8 * math.sin(g * 3), 120 * max(k, .02), ORANGE, clamp(k), GH)


def s7(c, lt, d, g):
    space(c, g)
    G = cam(PAC2, (-120, 5, 430, 540, 870), seg(lt, 0, 2.8)); orbit(c, G, g, 0.22 * seg(lt, 1.8, 2.8))
    earth(c, G, g, {}, 1, dim=.85)
    warm(c, G, 0.8 + 0.2 * math.sin(g * 3), g)
    topfade(c, 520)
    hl(c, "ONE WARM OCEAN", "THE WHOLE PLANET FEELS IT", ORANGE, lt)
    pop(c, 540, 1110, lt, 3.4, lambda a: pill(c, "SAVE + SHARE", 0, 0, a))
    text(c, "SEND IT TO SOMEONE", 540, 1215, 28, ICE, clamp(seg(lt, 3.8, 4.1)), BODY, True, track=2)
    text(c, "WHO BLAMES THE WEATHER", 540, 1255, 28, ICE, clamp(seg(lt, 3.8, 4.1)), BODY, True, track=2)


def sfx(starts, durs):
    fx = [(s - 0.2, "whoosh", -24) for s in starts[1:]]
    fx += [(starts[0] + 3.0, "stomp", -30), (starts[3] + 1.3, "crash", -30), (starts[4] + 1.2, "crack", -30),
           (starts[5] + 1.0, "stomp", -30), (starts[7] + 3.4, "chest", -28)]
    return fx


EP = {"voice": "wd_elnino_en", "lines": LINES, "tempo": 1.07, "lead": 0.2, "gap": 0.2, "tail": 0.9, "cap": CAP_STYLE,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m01_tense_cinematic.mp3", "music_vol": 0.15, "sfx": sfx,
      "keys": ("strongest", "el", "niño", "1950", "peak", "pacific", "equator", "warmer", "rain", "clouds", "flood", "floods", "ecuador",
               "dry", "fiji", "drought", "agency", "january", "march", "2027", "2026", "hotter", "warmest", "ocean", "save")}

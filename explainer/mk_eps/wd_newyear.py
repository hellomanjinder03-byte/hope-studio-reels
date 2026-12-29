"""World Decoded (GLOBE look): who celebrates New Year first, and who last (posted 29 Dec 2026, for New Year 2027).
Proven angle: geoglobe_tales DSc5_i6EdGM (470,943 shares), scout 26 Dec pm, TIME SENSITIVE 29 to 31 Dec.
Sources (Dec 2026 New Year 2027 guides, each fact in 2+): Blueprint (Nigeria) 28 Dec; Mental Floss 26 Dec; Cityscope Media 23 Dec
(citing National Geographic and NPR); Nexirolab 23 Dec; CDN (Dominican Republic) 22 Dec; News Minimalist 16 Dec.
Facts used: Kiritimati (Christmas Island), Kiribati, UTC+14 (14 hours ahead of Greenwich / London), first inhabited place into 2027
(Blueprint, Cityscope, Nexirolab, CDN, Mental Floss); the date line once ran through Kiribati so its islands sat on two dates, and in 1995
it was moved east around its islands (Blueprint, CDN, Cityscope, Nexirolab without the year); then New Zealand, Australia, Asia ... (CDN,
Mental Floss, Cityscope table); Samoa skipped a day in Dec 2011 (Thu 29 straight to Sat 31) to line up with Australia and New Zealand
(Cityscope citing NPR, Nexirolab); American Samoa did not change; Samoa UTC+13 vs American Samoa UTC-11 = 24 hours (Blueprint, Cityscope);
American Samoa among the last inhabited places (Blueprint, Cityscope, Nexirolab, News Minimalist, Mental Floss); last of all Baker and
Howland Islands, uninhabited US territories (Blueprint, Cityscope, Nexirolab, News Minimalist); about 26 hours in total (Blueprint,
Cityscope, Nexirolab, News Minimalist). Dropped: the 70 km distance between the Samoas (no second source), village names in Kiribati."""
import math, random
from mk import *
from wdg import *
from mk_eps.wd_crimeabridge import topfade, hl as _hl, pop
from mk_eps.wd_aichips import badge
from mk_eps.wd_starship import counter


def hl(c, l1, l2, col2, t): _hl(c, l1, l2, col2, t, y=340)


LINES = ["New Year takes 26 hours to cross the Earth... and two neighbours celebrate a whole day apart.",
         "Midnight moves west from the International Date Line... the line where each new calendar day begins.",
         "First in is Kiritimati, or Christmas Island, in Kiribati... 14 hours ahead of London.",
         "Kiribati once sat across that line, its islands on two different days. So in 1995, it moved the line east.",
         "Then New Zealand, Australia, Asia, Europe, Africa... and the Americas.",
         "In 2011, Samoa skipped a whole day... to match Australia and New Zealand.",
         "Its neighbour, American Samoa, did not... so it celebrates 24 hours later.",
         "Last of all? Two empty US islands. Save this, and send it to someone you'll text at midnight."]

SKYB = hexc("#5AA9FF"); SLATE = hexc("#2C3646"); PAPER_W = hexc("#EDF2F8"); GOLDISH = hexc("#FFC37A")
KIRI = (-157.4, 1.87); TARAWA = (173.0, 1.35); APIA = (-171.76, -13.83); PAGO = (-170.70, -14.28)
BAKER = (-176.48, 0.19); HOWL = (-176.62, 0.81)
# simplified International Date Line, longitudes kept continuous past 180 (east of 180 = 180 + x)
IDL = [(180, 80), (180, 72), (191, 66), (191, 64), (172, 53), (180, 48), (180, 6), (210, 6), (210, -10), (188.9, -10),
       (188.9, -16), (187.5, -16), (187.5, -45), (180, -52), (180, -80)]
WHOLE = (176, 6, 470, 540, 900)


def wt(i, word, d):
    ws = LINES[i].replace("...", "").split(); lens = [len(w) + 2 for w in ws]; tot = sum(lens); acc = 0
    key = word.strip(".,?!':").lower()
    for w, L in zip(ws, lens):
        if w.strip(".,?!':").lower() == key: return acc / tot * d * 0.94
        acc += L
    return 0.0


# ---------------- drawing helpers ----------------
def ll_path(c, G, pts, prog=1.0, a=1.0, col=ICE, w=5, dash=None, n=24):
    """polyline on the globe through lon/lat points (straight in lon/lat), drawn up to prog; returns head xy"""
    if a <= 0 or prog <= 0: return None
    segs = len(pts) - 1; tot = segs * n; m = max(1, int(tot * clamp(prog))); xy = []
    for j in range(m + 1):
        si = min(segs - 1, j // n); u = (j - si * n) / n
        lo = lerp(pts[si][0], pts[si + 1][0], u); la = lerp(pts[si][1], pts[si + 1][1], u)
        xy.append(G.p(lo, la))
    c.save(); c.new_path(); c.arc(G.cx, G.cy, G.R, 0, 6.2832); c.clip()
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for lw, al in ((w * 3.2, 0.18), (w, 1.0)):
        if dash: c.set_dash(dash)
        c.set_source_rgba(*col, al * a); c.set_line_width(lw); first = True
        for x, y, z in xy:
            if z < 0: first = True; continue
            (c.move_to if first else c.line_to)(x, y); first = False
        c.stroke(); c.set_dash([])
    c.restore()
    x, y, z = xy[-1]
    return (x, y) if z > 0 else None


def band(c, G, L, a=1.0, g=0):
    """midnight: everything between the date line (180) and longitude L (west of it) is already in the new year"""
    if a <= 0: return
    c.save(); c.new_path(); c.arc(G.cx, G.cy, G.R, 0, 6.2832); c.clip()
    pts = [(180, la) for la in range(-75, 76, 5)] + [(L, la) for la in range(75, -76, -5)]
    pp = [G.p(lo, la) for lo, la in pts]
    if max(p[2] for p in pp) > 0:
        first = True
        for x, y, z in pp:
            if z < 0:
                k = G.R / max(1e-6, math.hypot(x - G.cx, y - G.cy)); x, y = G.cx + (x - G.cx) * k, G.cy + (y - G.cy) * k
            (c.move_to if first else c.line_to)(x, y); first = False
        c.close_path(); c.set_source_rgba(*ORANGE, 0.16 * a); c.fill()
    c.restore()
    ll_path(c, G, [(L, 75), (L, -75)], 1, a * (0.85 + 0.15 * math.sin(g * 6)), GOLDISH, 4)


def firework(c, x, y, u, r=90, col=ORANGE, seed=1, a=1.0):
    """u 0..1: rocket climbs (0 to 0.25), bursts, sparks fall and fade"""
    if u <= 0 or u >= 1 or a <= 0: return
    rnd = random.Random(seed)
    if u < 0.25:
        k = u / 0.25; yy = lerp(y + r * 1.8, y, eout(k))
        c.set_source_rgba(*ICE, 0.8 * a); c.set_line_width(3); c.move_to(x, yy); c.line_to(x, yy + 40); c.stroke()
        glow(c, x, yy, 18, col, 0.9 * a); return
    k = (u - 0.25) / 0.75; rad = r * eout(min(1, k * 1.6)); fade = (1 - k) ** 1.3
    glow(c, x, y, r * 1.1, col, 0.35 * fade * a)
    for i in range(22):
        ang = i / 22 * 6.2832 + rnd.uniform(-0.1, 0.1); rr = rad * rnd.uniform(0.75, 1.0)
        px, py = x + rr * math.cos(ang), y + rr * math.sin(ang) + 60 * k * k
        c.set_source_rgba(*(col if i % 3 else ICE), fade * a); c.set_line_width(3)
        c.move_to(px, py); c.line_to(x + rr * 0.78 * math.cos(ang), y + rr * 0.78 * math.sin(ang) + 50 * k * k); c.stroke()
        c.arc(px, py, 3.5, 0, 6.2832); c.fill()


def fireworks_loop(c, spots, lt, a=1.0, period=1.6, r=80):
    for j, (x, y, col) in enumerate(spots):
        u = ((lt + j * 0.53) % period) / period
        firework(c, x, y, u, r, col, seed=j * 7 + int((lt + j * 0.53) // period), a=a)


def clockface(c, x, y, r, a, hh, mm, col=ORANGE, label=None):
    if a <= 0: return
    glass(c, x - r - 20, y - r - 20, 2 * r + 40, 2 * r + 40 + (44 if label else 0), a, col)
    c.new_sub_path(); c.arc(x, y, r, 0, 6.2832); c.set_source_rgba(*ICE, 0.12 * a); c.fill_preserve()
    c.set_source_rgba(*ICE, 0.8 * a); c.set_line_width(4); c.stroke()
    for i in range(12):
        ang = i / 12 * 6.2832; r0 = r * (0.8 if i % 3 == 0 else 0.88)
        c.move_to(x + r0 * math.sin(ang), y - r0 * math.cos(ang)); c.line_to(x + r * 0.95 * math.sin(ang), y - r * 0.95 * math.cos(ang)); c.stroke()
    am = mm / 60 * 6.2832; ah = (hh % 12 + mm / 60) / 12 * 6.2832
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_line_width(9); c.move_to(x, y); c.line_to(x + r * 0.5 * math.sin(ah), y - r * 0.5 * math.cos(ah)); c.stroke()
    c.set_source_rgba(*col, a); c.set_line_width(6); c.move_to(x, y); c.line_to(x + r * 0.8 * math.sin(am), y - r * 0.8 * math.cos(am)); c.stroke()
    c.arc(x, y, 8, 0, 6.2832); c.fill()
    if label: text(c, label, x, y + r + 52, 26, ICE, 0.9 * a, BODY, True, track=2)


def calpage(c, x, y, s, a, dow, day, mon="DEC", col=ORANGE, cross=0.0, tilt=0.0):
    """tear off calendar page: coloured top strip with the month, big day number, weekday under it"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s)
    glow(c, 0, 0, 220, SKYB, 0.12 * a)
    rrect(c, -120, -150, 240, 300, 18); c.set_source_rgba(*PAPER_W, a); c.fill()
    rrect(c, -120, -150, 240, 70, 18); c.set_source_rgba(*col, a); c.fill(); c.rectangle(-120, -100, 240, 20); c.fill()
    for k in (-60, 60): c.arc(k, -150, 10, 0, 6.2832); c.set_source_rgba(*SLATE, a); c.fill()
    text(c, mon, 0, -98, 36, SPACE, a, GH)
    text(c, str(day), 0, 60, 120, SPACE, a, GH)
    text(c, dow, 0, 118, 30, STEEL, a, BODY, True, track=3)
    if cross > 0:
        k = ease(cross); c.set_source_rgba(*ORANGE, a); c.set_line_width(16); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(-95, -55); c.line_to(lerp(-95, 95, k), lerp(-55, 135, k)); c.stroke()
        if cross > 0.5:
            k2 = ease((cross - 0.5) * 2); c.move_to(95, -55); c.line_to(lerp(95, -95, k2), lerp(-55, 135, k2)); c.stroke()
    c.restore()


def tag_at(c, G, lon, lat, s, a, col=ICE, fg=None, size=28, dx=0, dy=0):
    x, y, z = G.p(lon, lat)
    if z > 0 and a > 0: badge(c, s, x + dx, y + dy, a, col, size, fg)


def kcam(keys, t):
    """piecewise camera: keys = [(time, (lon, lat, R, cx, cy)), ...]"""
    if t <= keys[0][0]: return Globe(*keys[0][1])
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if t <= t1: return cam(a, b, seg(t, t0, t1))
    return Globe(*keys[-1][1])


# ---------------- scenes ----------------
def s0(c, lt, d, g):
    space(c, g)
    G = cam(WHOLE, (168, 2, 520, 540, 900), seg(lt, 0, d))
    orbit(c, G, g, 0.2)
    tn = wt(0, "neighbours", d)
    earth(c, G, g, {"WSM": ORANGE, "ASM": SKYB, "KIR": ORANGE}, 1, lift=5)
    L = 180 - 30 * ((lt + 1.2) % 4.2) / 4.2 * 2.2   # midnight sweeping west, from frame 1
    band(c, G, L, 1, g)
    ll_path(c, G, IDL, 1, 0.9, ICE, 3, [10, 10])
    # fireworks along the midnight line
    spots = []
    for j, la in enumerate((28, 8, -14)):
        x, y, z = G.p(L + 4, la)
        if z > 0: spots.append((x, y, ORANGE if j != 1 else GOLDISH))
    fireworks_loop(c, spots, lt, 1, 1.4, 60)
    ka = clamp(seg(lt, tn - 0.3, tn + 0.2))
    if ka > 0:
        x1, y1, _ = G.p(*APIA); x2, y2, _ = G.p(*PAGO)
        for (x, y, col) in ((x1, y1, ORANGE), (x2, y2, SKYB)):
            glow(c, x, y, 50, col, 0.9 * ka); c.arc(x, y, 9, 0, 6.2832); c.set_source_rgba(*ICE, ka); c.fill()
        c.set_source_rgba(*ICE, 0.9 * ka); c.set_line_width(3)
        c.move_to(x1 - 8, y1 + 8); c.line_to(300, 1130); c.stroke(); c.move_to(x2 + 8, y2 + 8); c.line_to(760, 1130); c.stroke()
        pop(c, 300, 1150, lt, tn - 0.1, lambda a: badge(c, "SAMOA", 0, 0, a, ORANGE, 32))
        pop(c, 740, 1150, lt, tn + 0.15, lambda a: badge(c, "AMERICAN SAMOA", 0, 0, a, SKYB, 30))
    topfade(c, 620)
    hl(c, "NEW YEAR TAKES", "26 HOURS", ORANGE, lt + 0.7)
    pop(c, 540, 590, lt, wt(0, "whole", d) - 0.2, lambda a: badge(c, "NEIGHBOURS, A WHOLE DAY APART", 0, 0, a, ICE, 30))


def s1(c, lt, d, g):
    space(c, g)
    G = cam((168, 2, 520, 540, 900), (182, 8, 1050, 540, 930), seg(lt, -0.2, 2.0))
    earth(c, G, g, {}, 1)
    tl = wt(1, "international", d); tc = wt(1, "calendar", d)
    L = 180 - 26 * seg(lt, 0.0, d)   # midnight keeps moving west
    band(c, G, L, clamp(seg(lt, 0, 0.4)), g)
    head = ll_path(c, G, IDL, seg(lt, tl - 0.4, tl + 1.8), 1, ICE, 5)
    if head and lt < tl + 1.9:   # glowing pen tip
        glow(c, head[0], head[1], 34, ICE, 0.9); c.arc(head[0], head[1], 7, 0, 6.2832); c.set_source_rgba(*ICE, 1); c.fill()
    # day tags either side of the line
    tag_at(c, G, 165, 16, "FRI 1 JAN", clamp(seg(lt, tc - 0.4, tc)), ORANGE, None, 30)
    tag_at(c, G, 197, 16, "THU 31 DEC", clamp(seg(lt, tc - 0.1, tc + 0.3)), SKYB, None, 30)
    # arrow showing midnight moving west
    ka = clamp(seg(lt, 0.3, 0.8))
    if ka > 0:
        y = 1130; x0 = 760 - 60 * ((lt * 0.8) % 1)
        c.set_source_rgba(*GOLDISH, ka); c.set_line_width(8); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(x0, y); c.line_to(x0 - 300, y); c.stroke(); c.move_to(x0 - 330, y); c.line_to(x0 - 296, y - 24); c.line_to(x0 - 296, y + 24); c.close_path(); c.fill()
        text(c, "MIDNIGHT MOVES WEST", 540, y + 64, 28, ICE, ka, BODY, True, track=3)
    topfade(c, 620)
    if lt < tc - 0.4: hl(c, "THE DATE LINE", "A NEW DAY STARTS", ORANGE, lt)
    else: hl(c, "WEST OF IT", "IS TOMORROW", ORANGE, lt - tc + 0.4)


def s2(c, lt, d, g):
    space(c, g)
    tk = wt(2, "kiritimati,", d); tch = wt(2, "christmas", d); t14 = wt(2, "14", d)
    G = cam((KIRI[0] + 360, KIRI[1], 2400, 540, 880), (KIRI[0] + 360, KIRI[1], 9000, 540, 880), seg(lt, -0.2, 2.2))
    earth(c, G, g, {"KIR": ORANGE}, 1, lift=6)
    pin(c, G, KIRI[0] + 360, KIRI[1], "KIRITIMATI", g, clamp(seg(lt, -0.25, 0.1)), side=1, dy=-120)
    fireworks_loop(c, [(220, 760, ORANGE), (380, 640, GOLDISH), (820, 900, ORANGE)], lt - 0.4, clamp(seg(lt, 0.4, 0.8)), 1.5, 95)
    topfade(c, 600)
    hl(c, "FIRST INTO 2027", "KIRIBATI", ORANGE, lt)
    pop(c, 540, 590, lt, tch - 0.2, lambda a: badge(c, "ALSO CALLED CHRISTMAS ISLAND", 0, 0, a, ICE, 30))
    pop(c, 300, 1110, lt, 0.3, lambda a: clockface(c, 0, 0, 70, a, 0, 0 + 60 * 0, ORANGE, "MIDNIGHT"))
    pop(c, 690, 1110, lt, t14 - 0.3, lambda a: stat(c, 0, 0, "+14 HOURS", "AHEAD OF LONDON", a, ORANGE, 400, 170, 62))


def s3(c, lt, d, g):
    space(c, g)
    t95 = wt(3, "1995,", d); tmv = wt(3, "moved", d); ttwo = wt(3, "two", d)
    G = cam((KIRI[0] + 360, KIRI[1], 3000, 540, 880), (193, -1, 1150, 540, 930), seg(lt, -0.3, 0.6))
    earth(c, G, g, {"KIR": ORANGE}, 1, lift=6)
    m = ease(seg(lt, tmv - 0.1, tmv + 1.0))   # 0 = old straight line, 1 = new bulge east
    e = lerp(180, 210, m)
    line = [(180, 22), (180, 6), (e, 6), (e, -10), (180, -10), (180, -24)]
    ll_path(c, G, line, 1, clamp(seg(lt, -0.2, 0.3)), ICE, 5, None if m > 0 else [14, 10])
    # island groups
    for lon, lat, nm in ((173.0, 1.3, "TARAWA, CAPITAL"), (KIRI[0] + 360, KIRI[1], "EASTERN ISLANDS")):
        x, y, z = G.p(lon, lat)
        if z > 0:
            glow(c, x, y, 44, ORANGE, 0.8); c.arc(x, y, 8, 0, 6.2832); c.set_source_rgba(*ICE, 1); c.fill()
    ka = clamp(seg(lt, -0.2, 0.2))
    x1, y1, _ = G.p(173.0, 1.3); x2, y2, _ = G.p(KIRI[0] + 360, KIRI[1])
    if ka > 0:
        badge(c, "CAPITAL", x1 + 70, y1 + 70, ka, ICE, 26)
        badge(c, "EAST", x2 - 30, y2 + 70, ka, ICE, 26)
    # two days, then one
    kd = clamp(seg(lt, ttwo - 0.3, ttwo + 0.1))
    if kd > 0:
        pop(c, x1 + 60, 690, lt, ttwo - 0.3, lambda a: badge(c, "FRIDAY", 0, 0, a, ORANGE, 34))
        same = clamp(seg(lt, tmv + 0.9, tmv + 1.3))
        if same < 1: pop(c, x2 - 40, 690, lt, ttwo, lambda a: badge(c, "THURSDAY", 0, 0, a * (1 - same), SKYB, 34))
        if same > 0: pop(c, x2 - 40, 690, lt, tmv + 0.9, lambda a: badge(c, "FRIDAY", 0, 0, a, ORANGE, 34))
    topfade(c, 600)
    if lt < t95 - 0.3: hl(c, "ONE COUNTRY", "TWO DAYS", ORANGE, lt)
    else: hl(c, "1995: THE LINE", "MOVED EAST", ORANGE, lt - t95 + 0.3)
    if lt > tmv + 0.3:   # arrow showing the push east
        k = ease(seg(lt, tmv, tmv + 1.0)); xa, ya, _ = G.p(lerp(181, 206, k), -2)
        c.set_source_rgba(*GOLDISH, 0.9); c.move_to(xa + 26, ya); c.line_to(xa - 8, ya - 22); c.line_to(xa - 8, ya + 22); c.close_path(); c.fill()


REGIONS = [("new", ["NZL"], 172, -38), ("australia,", ["AUS"], 134, -25), ("asia,", ["JPN", "CHN", "IND", "IDN", "KOR", "THA", "VNM", "PHL", "PAK", "BGD"], 100, 25),
           ("europe,", ["FRA", "DEU", "GBR", "ESP", "ITA", "POL", "UKR", "SWE", "NOR", "ROU", "FIN"], 15, 48), ("africa", ["NGA", "EGY", "ZAF", "COD", "ETH", "DZA", "KEN", "SDN", "AGO", "MAR"], 18, 5),
           ("americas.", ["USA", "BRA", "CAN", "MEX", "ARG", "COL", "PER", "CHL", "VEN"], -75, 12)]


def s4(c, lt, d, g):
    space(c, g)
    times = [wt(4, w, d) for w, *_ in REGIONS]
    keys = [(-0.2, (182, 8, 1050, 540, 930)), (times[0] + 0.1, (172, -30, 650, 540, 900))]
    for t, (w, cs, lo, la) in zip(times[1:], REGIONS[1:]):
        keys.append((t + 0.25, (lo, la * 0.6, 520, 540, 900)))
    G = kcam(keys, lt)
    hot = {}
    for t, (w, cs, lo, la) in zip(times, REGIONS):
        k = clamp(seg(lt, t - 0.15, t + 0.2))
        if k > 0:
            for cc in cs:
                hot[cc] = lerp3(SLATE, ORANGE, k * (1 - 0.35 * clamp(seg(lt, t + 0.9, t + 1.6))))
    earth(c, G, g, hot, 1, lift=6)
    # midnight band follows the newest region
    cur = max([i for i, t in enumerate(times) if lt >= t - 0.2] or [0])
    L = REGIONS[cur][2] - 8 * seg(lt, times[cur], times[cur] + 0.8)
    band(c, G, L if L < 180 else 179, 0.8, g)
    for i, (t, (w, cs, lo, la)) in enumerate(zip(times, REGIONS)):
        x, y, z = G.p(lo, la)
        if z > 0: firework(c, x, y - 20, seg(lt, t - 0.1, t + 1.2), 85, ORANGE if i % 2 == 0 else GOLDISH, seed=i * 5)
    topfade(c, 600)
    hl(c, "MIDNIGHT", "SWEEPS WEST", ORANGE, lt)
    names = ["NEW ZEALAND", "AUSTRALIA", "ASIA", "EUROPE", "AFRICA", "THE AMERICAS"]
    pop(c, 540, 590, lt, times[cur] - 0.15, lambda a: badge(c, names[cur], 0, 0, a, ORANGE, 34))


def s5(c, lt, d, g):
    space(c, g); horizon(c, g, 0.5, -172 + lt * 0.4, -38)
    tsk = wt(5, "skipped", d); tau = wt(5, "australia", d)
    a0 = clamp(seg(lt, 0.0, 0.3))
    calpage(c, 230, 860, 0.95, a0, "THURSDAY", 29)
    # Friday gets crossed, then flies off
    fly = seg(lt, tsk + 0.8, tsk + 1.4)
    calpage(c, 540, 860 - 400 * fly ** 2, 0.95, clamp(seg(lt, 0.15, 0.45)) * (1 - fly), "FRIDAY", 30, cross=seg(lt, tsk - 0.1, tsk + 0.5), tilt=0.5 * fly)
    calpage(c, 850 - 310 * ease(seg(lt, tsk + 1.2, tsk + 1.9)), 860, 0.95, clamp(seg(lt, 0.3, 0.6)), "SATURDAY", 31)
    topfade(c, 600)
    hl(c, "2011: SAMOA", "SKIPPED A DAY", ORANGE, lt)
    pop(c, 540, 1140, lt, tau - 0.3, lambda a: badge(c, "TO MATCH AUSTRALIA AND NEW ZEALAND", 0, 0, a, ICE, 28))


def s6(c, lt, d, g):
    space(c, g)
    t24 = wt(6, "24", d); tas = wt(6, "american", d)
    G = cam((-171.4, -13.9, 5000, 540, 960), (-171.15, -14.0, 9800, 540, 960), seg(lt, -0.3, 1.6))
    earth(c, G, g, {"WSM": ORANGE, "ASM": SKYB}, 1, lift=7)
    ll_path(c, G, [(-171.15, -11.5), (-171.15, -16.5)], 1, 1, ICE, 5, [14, 10])
    tag_at(c, G, -172.2, -13.0, "SAMOA", 1, ORANGE, None, 32)
    tag_at(c, G, -170.4, -13.85, "AMERICAN SAMOA", clamp(seg(lt, tas - 0.3, tas + 0.1)), SKYB, None, 28, dx=30, dy=60)
    topfade(c, 600)
    hl(c, "NEIGHBOURS", "A DAY APART", ORANGE, lt)
    pop(c, 300, 1110, lt, 0.4, lambda a: stat(c, 0, 0, "1 JAN", "SAMOA, MIDNIGHT", a, ORANGE, 380, 160, 70))
    pop(c, 730, 640, lt, tas, lambda a: stat(c, 0, 0, "31 DEC", "SAME MOMENT HERE", a, SKYB, 320, 160, 66))
    pop(c, 690, 1140, lt, t24 - 0.3, lambda a: counter(c, 0, 0, "HOURS LATER", "24", a, SKYB, w=300))


def s7(c, lt, d, g):
    space(c, g)
    ts = wt(7, "save", d); tem = wt(7, "empty", d)
    keys = [(-0.3, (-176.55, 0.5, 24000, 540, 880)), (0.9, (-176.55, 0.5, 30000, 540, 880)), (ts - 0.2, (-176.55, 0.5, 34000, 540, 880)), (ts + 1.6, (-184, 6, 470, 540, 900))]
    G = kcam(keys, lt)
    if G.R < 900: orbit(c, G, g, 0.22 * seg(lt, ts + 0.6, ts + 1.6))
    earth(c, G, g, {"WSM": ORANGE, "ASM": SKYB}, 1, lift=5)
    ka = clamp(seg(lt, -0.1, 0.3)) * (1 - seg(lt, ts - 0.2, ts + 0.2))
    if ka > 0:
        for (lo, la), nm, sd, dy in ((BAKER, "BAKER", 1, -90), (HOWL, "HOWLAND", -1, -70)):
            pin(c, G, lo, la, nm, g, ka, side=sd, col=SKYB, dy=dy)
    if lt > ts:
        L = 180 - 40 * ((lt - ts) % 2.0)
        band(c, G, L, clamp(seg(lt, ts + 0.8, ts + 1.4)), g)
    topfade(c, 600)
    if lt < ts - 0.2: hl(c, "LAST OF ALL", "NOBODY LIVES THERE", ORANGE, lt)
    else: hl(c, "26 HOURS", "ONE NEW YEAR", ORANGE, lt - ts + 0.2)
    pop(c, 540, 560, lt, 0.3, lambda a: badge(c, "2 EMPTY US ISLANDS", 0, 0, a * (1 - seg(lt, ts - 0.2, ts + 0.2)), ICE, 30))
    pop(c, 540, 1130, lt, ts + 0.2, lambda a: pill(c, "SAVE + SHARE", 0, 0, a))


def sfx(starts, durs):
    fx = [(s - 0.2, "whoosh", -28) for s in starts[1:8]]
    fx += [(starts[2] + 0.9, "crack", -36), (starts[4] + wt(4, "new", durs[4]) + 0.3, "crack", -38),
           (starts[4] + wt(4, "europe,", durs[4]) + 0.3, "crack", -38), (starts[5] + wt(5, "skipped", durs[5]) + 0.9, "whoosh", -30),
           (starts[6] + wt(6, "24", durs[6]), "stomp", -33), (starts[7] + durs[7] - 1.3, "chest", -29)]
    return fx


EP = {"voice": "wd_newyear_en", "lines": LINES, "tempo": 1.08, "lead": 0.2, "gap": 0.15, "tail": 1.4, "cap": CAP_STYLE,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m03_upbeat_tech.mp3", "music_vol": 0.10, "sfx": sfx,
      "keys": ("new", "year", "26", "hours", "neighbours", "day", "apart.", "midnight", "west", "date", "line", "calendar",
               "first", "kiritimati,", "christmas", "island,", "kiribati", "london.", "two", "days.", "1995,", "east.", "zealand,",
               "australia,", "asia,", "europe,", "africa", "americas.", "samoa", "skipped", "whole", "american", "24", "later.",
               "last", "empty", "islands.", "save", "send")}

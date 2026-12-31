"""World Decoded (GLOBE look): Iran says seven oil tankers caught fire after hitting naval mines in the Strait of Hormuz overnight
(Wed 30 to Thu 31 Dec 2026), oil jumps.
Sources dated 31 Dec 2026: Anadolu Agency (oil +5%, IRIB citing the navy), Al Jazeera (oil spikes, a fifth of supply before the war, 13 in two
days), Business Recorder (Reuters, Dubai: Reuters could not verify; CENTCOM disputed a similar claim earlier this month), OilPrice.com
(Brent +5.6% to $89.02, a fifth of world oil before the conflict, CENTCOM disputed a similar claim earlier in December), TRT World (13 in two
nights, restricted area, Araghchi), Free Malaysia Today / Bernama, WANA, Devdiscourse Reuters summary, The Tech Pencil world report.
Facts used (each in 2+ of them): Iran's army / navy (state media) says 7 tankers caught fire after hitting naval mines overnight in the eastern
strait; Iran says 13 in two nights; Iran says they entered a restricted area without coordinating with its armed forces; Reuters could not
verify; US Central Command disputed a similar Iranian claim earlier this month; before the war about a fifth of the world's oil went through
the strait; Brent rose more than 5% to about $89 a barrel; Trump met his national security team (Wed) about resuming major strikes on Iran,
no final decision; Iran's foreign minister says Iran is ready for war.
Dropped: tanker nationalities and casualties (not given), the experts' drones and missiles view (one source), the Houthi and Jazan attacks."""
import math, random
from mk import *
from wdg import *
from mk_eps.wd_crimeabridge import topfade, hl as _hl, pop, xmark, boom
from mk_eps.wd_aichips import badge, gc
from mk_eps.wd_finmissile import quote
from mk_eps.wd_irannavy import magnifier, listdoc, stamp
from mk_eps.wd_sulina import cship
from mk_eps.wd_starship import counter
from mk_eps.wd_newyear import tag_at


def hl(c, l1, l2, col2, t): _hl(c, l1, l2, col2, t, y=340)


LINES = ["Iran says seven oil tankers caught fire in one night. Here's why your fuel price could feel it.",
         "This is the Strait of Hormuz, a narrow sea lane. Before the war, a fifth of the world's oil sailed through it.",
         "Iran says they hit naval mines, bombs hidden in water that explode when a ship touches them.",
         "It says thirteen burned in two nights, after entering its restricted zone without asking.",
         "Reuters could not verify this. The US disputed a similar claim this month.",
         "Still, Brent, the world's main oil price, jumped over five percent, to about eighty nine dollars.",
         "Trump met his security team about new strikes. No decision yet. Iran says it is ready for war.",
         "Riskier sea, pricier oil, for everyone. Send this to a friend who drives."]

SKYB = hexc("#5AA9FF"); SLATE = hexc("#2C3646"); USB = hexc("#2F5A86"); OILK = hexc("#1B2230")
HOT = {"IRN": ORANGE}
HOT6 = {"IRN": ORANGE, "USA": USB}
FIRES = [(56.66, 26.22), (56.86, 26.02), (56.70, 25.78), (57.02, 25.68), (56.90, 25.45), (57.22, 25.50), (56.60, 25.55),
         (57.35, 25.28), (56.75, 25.22), (57.05, 25.15), (56.55, 25.85), (57.48, 25.10), (56.55, 25.32)]
LANE = [(53.2, 26.2), (55.4, 26.25), (56.25, 26.62), (56.62, 26.35), (57.0, 25.75), (57.6, 25.2), (58.8, 24.6)]
FAR = (35, 20, 640, 540, 920)
GULF = (55.6, 26.0, 2500, 540, 960)
STR = (56.95, 25.7, 9000, 540, 960)
STRW = (56.85, 25.95, 6500, 540, 940)
MARA = (-80.04, 26.68); TEH = (51.39, 35.69)


def wt(i, word, d):
    ws = LINES[i].split(); lens = [len(w) + 2 for w in ws]; tot = sum(lens); acc = 0
    key = word.strip(".,?!':").lower()
    for w, L in zip(ws, lens):
        if w.strip(".,?!':").lower() == key: return acc / tot * d * 0.94
        acc += L
    return 0.0


# ---------------- props ----------------
def map_flame(c, x, y, s, a, g, seed=0):
    """small flickering fire with smoke on the map"""
    if a <= 0: return
    f = 0.85 + 0.15 * math.sin(g * 17 + seed * 2.1)
    for k in range(3):
        u = (g * 0.7 + k / 3 + seed * 0.13) % 1
        c.new_sub_path(); c.arc(x + 6 * math.sin(seed + g * 2 + k), y - 20 * s - 46 * s * u, (8 + 14 * u) * s, 0, 6.2832)
        c.set_source_rgba(0.25, 0.25, 0.28, 0.5 * (1 - u) * a); c.fill()
    glow(c, x, y, 46 * s, ORANGE, 0.85 * a)
    c.move_to(x - 13 * s, y); c.curve_to(x - 14 * s, y - 16 * s, x - 3 * s, y - 20 * s, x, y - 36 * s * f)
    c.curve_to(x + 4 * s, y - 20 * s, x + 15 * s, y - 14 * s, x + 13 * s, y); c.close_path()
    c.set_source_rgba(*ORANGE, a); c.fill()
    c.move_to(x - 6 * s, y); c.curve_to(x - 6 * s, y - 9 * s, x, y - 12 * s, x, y - 20 * s * f); c.curve_to(x + 2 * s, y - 10 * s, x + 7 * s, y - 8 * s, x + 6 * s, y); c.close_path()
    c.set_source_rgba(1, 0.86, 0.5, a); c.fill()


def fires_on(c, G, pts, lt, t0, step, a, g, s=1.0):
    n = 0
    for k, ll in enumerate(pts):
        tk = t0 + k * step
        if lt < tk: continue
        x, y, z = G.p(*ll)
        if z <= 0: continue
        n += 1
        boom(c, x, y, seg(lt, tk, tk + 0.6), a)
        map_flame(c, x, y, s * eout(seg(lt, tk, tk + 0.25)), a, g, k)
    return n


def tanker_top(c, x, y, ang, s, a, col=ICE):
    """tanker seen from above on the map, bow pointing along ang"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    glow(c, 0, 0, 30, col, 0.35 * a)
    c.move_to(-22, -7); c.line_to(16, -7); c.curve_to(24, -7, 28, 0, 28, 0); c.curve_to(28, 0, 24, 7, 16, 7); c.line_to(-22, 7); c.close_path()
    c.set_source_rgba(*col, a); c.fill()
    c.rectangle(-21, -6, 8, 12); c.set_source_rgba(*SPACE, 0.6 * a); c.fill()
    c.restore()


def lane_point(u):
    segs = len(LANE) - 1; u = clamp(u) * segs; i = min(segs - 1, int(u))
    return gc(LANE[i], LANE[i + 1], u - i)


def lane_ships(c, G, lt, a, n=6, rate=0.07):
    for k in range(n):
        u = (lt * rate + k / n) % 1
        lo, la = lane_point(u); lo2, la2 = lane_point(min(1, u + 0.01))
        x, y, z = G.p(lo, la); x2, y2, _ = G.p(lo2, la2)
        if z <= 0: continue
        fa = a * min(1, u * 8, (1 - u) * 8)
        tanker_top(c, x, y, math.atan2(y2 - y, x2 - x), 0.9, fa)


def lane_line(c, G, a, prog=1.0):
    if a <= 0: return
    n = 80; m = max(1, int(n * clamp(prog)))
    c.set_dash([10, 12]); c.set_source_rgba(*ICE, 0.55 * a); c.set_line_width(4)
    for j in range(m + 1):
        x, y, _ = G.p(*lane_point(j / n)); (c.move_to if j == 0 else c.line_to)(x, y)
    c.stroke(); c.set_dash([])


def ring_tile(c, x, y, a, k, g):
    """1 in 5: a ring filling to 20 percent with five barrels, one lit"""
    if a <= 0: return
    glass(c, x - 230, y - 150, 460, 300, a, ORANGE)
    cx, cy = x - 110, y - 10
    c.new_sub_path(); c.arc(cx, cy, 70, 0, 6.2832); c.set_source_rgba(*STEEL, 0.35 * a); c.set_line_width(22); c.stroke()
    c.new_sub_path(); c.arc(cx, cy, 70, -math.pi / 2, -math.pi / 2 + 2 * math.pi * 0.2 * k); c.set_source_rgba(*ORANGE, a); c.stroke()
    text(c, "1 IN 5", cx, cy + 14, 38, ICE, a, GH)
    text(c, "OF THE", x + 100, y - 46, 26, ICE, 0.85 * a, BODY, True, track=2)
    text(c, "WORLD'S", x + 100, y - 6, 44, ORANGE, a, GH)
    text(c, "OIL", x + 100, y + 50, 56, ORANGE, a, GH)
    text(c, "BEFORE THE WAR", x, y + 122, 24, ICE, 0.85 * a, BODY, True, track=3)


def sea_window(c, x, y, w, h, a, g):
    """glass cutaway: sky line, water, sea floor"""
    glass(c, x, y, w, h, a, SKYB)
    c.save(); rrect(c, x + 6, y + 8, w - 12, h - 14, 18); c.clip()
    wy = y + 250
    gr = cairo.LinearGradient(0, wy, 0, y + h); gr.add_color_stop_rgba(0, *hexc("#16508C"), 0.9 * a); gr.add_color_stop_rgba(1, *hexc("#051326"), 0.95 * a)
    c.set_source(gr); c.rectangle(x, wy, w, h); c.fill()
    c.set_source_rgba(*SKY, 0.7 * a); c.set_line_width(3)
    for xx in range(int(x), int(x + w) + 40, 40):
        o = 6 * math.sin(g * 2 + xx * 0.05)
        (c.move_to if xx == int(x) else c.line_to)(xx, wy + o)
    c.stroke()
    c.set_source_rgba(*hexc("#2A2F38"), a); c.move_to(x, y + h); c.line_to(x, y + h - 40)
    for xx in range(int(x), int(x + w) + 60, 60): c.line_to(xx, y + h - 40 - 12 * math.sin(xx * 0.03))
    c.line_to(x + w, y + h); c.close_path(); c.fill()
    c.restore()
    return wy


def mine(c, x, y, s, a, g, floor_y):
    if a <= 0: return
    yy = y + 6 * math.sin(g * 1.6)
    c.set_source_rgba(*STEEL, 0.8 * a); c.set_line_width(3); c.set_dash([6, 6]); c.move_to(x, yy + 40 * s); c.line_to(x, floor_y); c.stroke(); c.set_dash([])
    c.save(); c.translate(x, yy); c.scale(s, s)
    glow(c, 0, 0, 90, ORANGE, 0.25 * a * (0.6 + 0.4 * math.sin(g * 5)))
    c.set_source_rgba(*hexc("#3A414C"), a); c.set_line_width(8)
    for k in range(8):
        an = k * math.pi / 4; c.move_to(30 * math.cos(an), 30 * math.sin(an)); c.line_to(52 * math.cos(an), 52 * math.sin(an)); c.stroke()
        c.new_sub_path(); c.arc(54 * math.cos(an), 54 * math.sin(an), 7, 0, 6.2832); c.fill()
    c.new_sub_path(); c.arc(0, 0, 40, 0, 6.2832); c.set_source_rgba(*hexc("#4A525E"), a); c.fill_preserve(); c.set_source_rgba(*ICE, 0.4 * a); c.set_line_width(2); c.stroke()
    c.new_sub_path(); c.arc(-12, -12, 10, 0, 6.2832); c.set_source_rgba(1, 1, 1, 0.18 * a); c.fill()
    c.restore()


def barrel(c, x, y, s, a, g):
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -70, -100, 140, 200, 18); c.set_source_rgba(*OILK, a); c.fill_preserve(); c.set_source_rgba(*ICE, 0.6 * a); c.set_line_width(3); c.stroke()
    for yy in (-50, 50):
        c.rectangle(-70, yy - 6, 140, 12); c.set_source_rgba(*ORANGE, a); c.fill()
    c.save(); c.scale(1, 0.25); c.new_sub_path(); c.arc(0, -400, 70, 0, 6.2832); c.restore(); c.set_source_rgba(*STEEL, a); c.fill()
    text(c, "OIL", 0, 14, 40, ICE, a, GH)
    c.restore()


def price_chart(c, x, y, w, h, a, k, g):
    """glass chart: a flat, dipping line that jumps up at the end"""
    if a <= 0: return
    glass(c, x, y, w, h, a, ORANGE)
    pts = [0.52, 0.5, 0.55, 0.48, 0.45, 0.47, 0.42, 0.40, 0.43, 0.38, 0.36, 0.34]
    n = len(pts); jump = 0.92
    xs = [x + 40 + i * (w - 80) / n for i in range(n + 1)]
    ys = [y + h - 40 - p * (h - 90) for p in pts] + [y + h - 40 - lerp(pts[-1], jump, ease(k)) * (h - 90)]
    c.set_source_rgba(*ICE, 0.12 * a); c.set_line_width(1.5)
    for r in range(4):
        yy = y + 50 + r * (h - 90) / 3; c.move_to(x + 30, yy); c.line_to(x + w - 30, yy); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.set_source_rgba(*STEEL, a); c.set_line_width(6)
    for i in range(n): (c.move_to if i == 0 else c.line_to)(xs[i], ys[i])
    c.stroke()
    if k > 0:
        c.set_source_rgba(*ORANGE, a); c.set_line_width(9); c.move_to(xs[n - 1], ys[n - 1]); c.line_to(xs[n], ys[n]); c.stroke()
        glow(c, xs[n], ys[n], 50, ORANGE, 0.9 * a); c.new_sub_path(); c.arc(xs[n], ys[n], 10, 0, 6.2832); c.set_source_rgba(*ICE, a); c.fill()


def hourglass(c, x, y, s, a, g):
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(0.08 * math.sin(g * 1.5)); c.scale(s, s)
    c.set_source_rgba(*ICE, a); c.rectangle(-46, -78, 92, 10); c.fill(); c.rectangle(-46, 68, 92, 10); c.fill()
    c.move_to(-36, -68); c.line_to(36, -68); c.line_to(6, 0); c.line_to(36, 68); c.line_to(-36, 68); c.line_to(-6, 0); c.close_path()
    c.set_source_rgba(*SKY, 0.2 * a); c.fill_preserve(); c.set_source_rgba(*ICE, a); c.set_line_width(4); c.stroke()
    u = (g * 0.25) % 1
    c.move_to(-30 * (1 - u), -60 + 56 * u); c.line_to(30 * (1 - u), -60 + 56 * u); c.line_to(0, -4); c.close_path(); c.set_source_rgba(*ORANGE, a); c.fill()
    c.move_to(-34 * u, 66); c.line_to(34 * u, 66); c.line_to(0, 66 - 50 * u); c.close_path(); c.fill()
    c.set_source_rgba(*ORANGE, a); c.set_line_width(3); c.move_to(0, -4); c.line_to(0, 66); c.stroke()
    c.restore()


def chip_tile(c, x, y, a, line1, line2, col=ORANGE, w=420):
    if a <= 0: return
    glass(c, x - w / 2, y - 80, w, 160, a, col)
    text(c, line1, x, y - 10, 28, col, a, BODY, True, track=3)
    font(c, GH, 46); sz = min(46, 46 * (w - 50) / max(1, c.text_extents(line2)[4]))
    text(c, line2, x, y + 46, sz, ICE, a, GH)


# ---------------- scenes ----------------
def s0(c, lt, d, g):
    space(c, g)
    G = cam(FAR, STRW, seg(lt, -0.2, 2.6))
    if G.R < 900: orbit(c, G, g, 0.22 * (1 - seg(lt, 0.2, 1.2)))
    earth(c, G, g, HOT, 1, lift=6 + 6 * seg(lt, 0.6, 2.0))
    n = fires_on(c, G, FIRES[:7], lt, -0.2, 0.3, 1, g, 1.0 if G.R > 3000 else 0.7)
    tag_at(c, G, 57.5, 28.2, "IRAN", clamp(seg(lt, 1.8, 2.2)), hexc("#0E1A2B"), ORANGE, 28, dy=-20)
    topfade(c, 620)
    hl(c, "IRAN SAYS 7 TANKERS", "CAUGHT FIRE IN ONE NIGHT", ORANGE, lt + 0.7)
    pop(c, 330, 640, lt, -0.5, lambda a: counter(c, 0, 0, "TANKERS ON FIRE", max(1, n), a, ORANGE, 340))


def s1(c, lt, d, g):
    space(c, g)
    tn = wt(1, "narrow", d); tf = wt(1, "fifth", d)
    G = cam(STRW, GULF, seg(lt, 0, d))
    earth(c, G, g, HOT, 1, lift=8)
    lane_line(c, G, 1, seg(lt, 0, 1.2))
    lane_ships(c, G, lt, clamp(seg(lt, 0.3, 0.8)), n=7)
    fires_on(c, G, FIRES[:7], 99, 0, 0, 0.8, g, 0.55)
    tag_at(c, G, 55.5, 29.0, "IRAN", 1 - seg(lt, tf - 0.5, tf - 0.2), hexc("#0E1A2B"), ORANGE, 28)
    tag_at(c, G, 57.3, 23.2, "OMAN", clamp(seg(lt, 0.4, 0.8)), ICE, SPACE, 26)
    tag_at(c, G, 54.0, 23.9, "UAE", clamp(seg(lt, 0.6, 1.0)), ICE, SPACE, 24)
    topfade(c, 560)
    hl(c, "THE STRAIT", "OF HORMUZ", ICE, lt)
    fb = 1 - seg(lt, tf - 0.5, tf - 0.2)
    pop(c, 540, 620, lt, tn - 0.2, lambda a: badge(c, "STRAIT = A NARROW SEA LANE", 0, 0, a * fb, ICE, 30))
    pop(c, 540, 690, lt, tf - 0.3, lambda a: ring_tile(c, 0, 0, a, seg(lt, tf - 0.1, tf + 0.8), g))


def s2(c, lt, d, g):
    space(c, g); horizon(c, g, 0.45, 56 + lt * 0.4, -24)
    tm = wt(2, "mines,", d); tt = wt(2, "touches", d)
    wy = sea_window(c, 90, 560, 850, 600, 1, g)
    floor_y = 560 + 600 - 50
    hit = tt + 0.05
    sx = lerp(-40, 560, ease(seg(lt, 0.0, hit))) if lt < hit else 560 + 8 * (lt - hit)
    fire = clamp(seg(lt, hit, hit + 0.6))
    c.save(); rrect(c, 96, 568, 838, 586, 18); c.clip()
    mine(c, 640, wy + 120, 0.9, clamp(seg(lt, tm - 0.6, tm - 0.2)) * (1 - seg(lt, hit, hit + 0.2)), g, floor_y)
    cship(c, sx, wy - 4, 1.05, "tanker", 1, g, fire)
    boom(c, 640, wy + 10, seg(lt, hit, hit + 0.9), 1)
    c.restore()
    topfade(c, 560)
    hl(c, "NAVAL MINES", "BOMBS HIDDEN IN WATER", ORANGE, lt)
    pop(c, 720, wy + 290, lt, tm, lambda a: badge(c, "NAVAL MINE", 0, 0, a * (1 - seg(lt, hit, hit + 0.3)), ORANGE, 30))


def s3(c, lt, d, g):
    space(c, g)
    t13 = wt(3, "thirteen", d); tr = wt(3, "restricted", d)
    G = cam(STRW, STR, seg(lt, 0, d))
    earth(c, G, g, HOT, 1, lift=8)
    fires_on(c, G, FIRES[:7], 99, 0, 0, 1, g, 0.9)
    n = 7 + fires_on(c, G, FIRES[7:], lt, t13 - 0.1, 0.16, 1, g, 0.9)
    topfade(c, 560)
    hl(c, "IRAN SAYS", "13 IN TWO NIGHTS", ICE, lt)
    pop(c, 300, 640, lt, 0.1, lambda a: counter(c, 0, 0, "TANKERS ON FIRE", n, a, ORANGE, 340))
    pop(c, 760, 640, lt, t13 + 0.2, lambda a: counter(c, 0, 0, "NIGHTS", 2, a, ICE, 240))
    pop(c, 500, 1080, lt, tr - 0.3, lambda a: quote(c, 0, 0, 740, "IRAN SAYS THEY ENTERED", "ITS RESTRICTED ZONE", "WITHOUT ASKING", a, ORANGE))


def s4(c, lt, d, g):
    space(c, g); horizon(c, g, 0.45, 56 + lt * 0.4, -24)
    tu = wt(4, "us", d)
    listdoc(c, 380, 820, 0.95, clamp(seg(lt, 0, 0.4)), "IRAN'S CLAIM", rows=4, rot=-0.06 + 0.02 * math.sin(g * 1.5))
    mx = 380 + 90 * math.sin(lt * 2.2); my = 800 + 60 * math.cos(lt * 1.7)
    magnifier(c, mx, my, 1.0, clamp(seg(lt, 0.2, 0.6)), g)
    stamp(c, 380, 860, 0.9, clamp(seg(lt, 1.0, 1.2)), "NOT VERIFIED", seg(lt, 1.0, 1.4), ICE)
    topfade(c, 560)
    hl(c, "REUTERS COULD", "NOT VERIFY IT", SKYB, lt)
    pop(c, 760, 700, lt, 0.5, lambda a: chip_tile(c, 0, 0, a, "REUTERS", "NOT VERIFIED", SKYB, 330))
    pop(c, 760, 980, lt, tu - 0.3, lambda a: chip_tile(c, 0, 0, a, "THE US", "DISPUTED A", SKYB, 330))
    pop(c, 760, 1110, lt, tu + 0.3, lambda a: text(c, "SIMILAR CLAIM THIS MONTH", 0, 0, 24, ICE, a, BODY, True, track=2))


def s5(c, lt, d, g):
    space(c, g); horizon(c, g, 0.45, 56 + lt * 0.4, -24)
    tb = wt(5, "brent,", d); tj = wt(5, "jumped", d); te = wt(5, "eighty", d)
    barrel(c, 220, 880, 1.15, clamp(seg(lt, 0.1, 0.5)), g)
    k = seg(lt, tj - 0.1, tj + 0.8)
    price_chart(c, 380, 640, 500, 430, clamp(seg(lt, 0.2, 0.6)), k, g)
    v = 84.3 + (89.0 - 84.3) * ease(seg(lt, tj, te + 0.6))
    pop(c, 630, 1140, lt, tj - 0.2, lambda a: badge(c, f"${v:.0f} A BARREL", 0, 0, a, ORANGE, 34))
    pop(c, 800, 600, lt, tj + 0.3, lambda a: badge(c, "+5%", 0, 0, a, ICE, 34))
    topfade(c, 560)
    if lt < tj - 0.2: hl(c, "BRENT", "THE WORLD'S MAIN OIL PRICE", ORANGE, lt)
    else: hl(c, "OIL PRICE", "JUMPS OVER 5%", ORANGE, lt - tj + 0.2)


def s6(c, lt, d, g):
    space(c, g)
    tn = wt(6, "no", d); ti = wt(6, "iran", d)
    G = cam((50, 28, 1500, 540, 1000), (-20, 30, 520, 540, 980), seg(lt, 0, 2.2))
    earth(c, G, g, HOT6, 1, lift=6)
    great_arc(c, G, MARA, TEH, seg(lt, 1.6, 3.0), 1, ICE)
    pin(c, G, *MARA, "", g, clamp(seg(lt, 1.4, 1.8)), col=ICE)
    topfade(c, 560)
    hl(c, "NEW STRIKES?", "NO DECISION YET", ORANGE, lt)
    fa = 1 - seg(lt, ti - 0.5, ti - 0.2)
    pop(c, 540, 650, lt, 0.4, lambda a: chip_tile(c, 0, 0, a * fa, "TRUMP MET", "HIS SECURITY TEAM", SKYB, 560))
    pop(c, 840, 1100, lt, tn - 0.3, lambda a: hourglass(c, 0, 0, 0.9, a * fa, g))
    pop(c, 540, 650, lt, ti - 0.2, lambda a: quote(c, 0, 0, 760, "IRAN SAYS", "IT IS READY", "FOR WAR", a, ORANGE))


def s7(c, lt, d, g):
    space(c, g)
    ts = wt(7, "send", d)
    G = cam(STR, (45, 22, 480, 540, 900), seg(lt, 0.2, d - 0.4))
    if G.R < 900: orbit(c, G, g, 0.25 * seg(lt, d - 1.8, d - 0.8))
    earth(c, G, g, HOT, 1, lift=6)
    fires_on(c, G, FIRES, 99, 0, 0, 1, g, 0.9 if G.R > 3000 else 0.5)
    topfade(c, 600)
    if lt < ts - 0.3: hl(c, "RISKIER SEA", "PRICIER OIL", ICE, lt)
    else: hl(c, "SEND THIS TO", "A FRIEND WHO DRIVES", ORANGE, lt - ts + 0.3)
    pop(c, 540, 1130, lt, d - 1.6, lambda a: pill(c, "SAVE + SHARE", 0, 0, a))


def sfx(starts, durs):
    fx = [(s - 0.2, "whoosh", -27) for s in starts[1:8]]
    fx += [(starts[0] + 1.0, "crack", -34),
           (starts[2] + wt(2, "touches", durs[2]) + 0.05, "thunder", -31),
           (starts[3] + wt(3, "thirteen", durs[3]), "crack", -34),
           (starts[4] + 1.0, "stomp", -31),
           (starts[5] + wt(5, "jumped", durs[5]), "register", -30),
           (starts[7] + durs[7] - 1.3, "chest", -28)]
    return fx


EP = {"voice": "wd_hormuzmines_en", "lines": LINES, "tempo": 1.05, "lead": 0.2, "gap": 0.15, "tail": 1.4, "cap": CAP_STYLE,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m01_tense_cinematic.mp3", "music_vol": 0.10, "sfx": sfx,
      "keys": ("iran", "seven", "tankers", "fire", "fuel", "price", "strait", "hormuz,", "narrow", "fifth", "oil", "naval", "mines,",
               "bombs", "explode", "thirteen", "two", "nights,", "restricted", "reuters", "verify", "disputed", "brent,", "jumped",
               "five", "percent,", "eighty", "nine", "dollars.", "strikes.", "decision", "war.", "riskier", "pricier", "send")}

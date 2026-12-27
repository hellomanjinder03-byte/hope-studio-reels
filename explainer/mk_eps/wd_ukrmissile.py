"""World Decoded (GLOBE look): Ukraine says it hit a Russian missile parts plant using only its own missiles, a first (27 Dec 2026).
Sources published 27 Dec 2026: The Defense Post (14:32 UTC), Kyiv Post (15:04), UNITED24 Media (11:28), SBS News Korea (23:14 KST, citing TASS
and AP), Clash Report (11:40 GMT), MediaBias News (14:45, citing AFP).
Facts used (each in 2+ of them): Zelensky says Ukraine struck the Elektrodetal plant in Karachev, Bryansk region, Russia, overnight; first strike
on Russian territory using only Ukrainian missiles; FP 5 Flamingo and Neptune cruise missiles, Sapsan and FP 7 ballistic missiles; he says the
plant makes parts for Iskander and Kinzhal missiles that Russia uses against Ukrainian cities; he says the 2026 goal of ballistic missiles in
practical use is achieved; the Bryansk governor says three men were hurt and homes, schools and kindergartens damaged (SBS, Clash); Russian
officials did not mention the plant (SBS, UNITED24, Defense Post); claims not independently verified (Defense Post, AFP via MediaBias).
Dropped (one source or conflicting): the FP 7 range (200 vs 250 km), 115 km from the border, the governor's name, 25,000 connector types."""
import math, random
from mk import *
from wdg import *
from mk_eps.wd_crimeabridge import topfade, hl as _hl, pop, boom, calendar, label_at
from mk_eps.wd_starship import counter, smoke
from mk_eps.wd_aichips import badge, factory
from mk_eps.wd_irannavy import stamp, magnifier
from mk_eps.wd_finmissile import cmissile, quote
from mk_eps.wd_pollard import bust
from mk_eps.wd_elnino import house


def hl(c, l1, l2, col2, t): _hl(c, l1, l2, col2, t, y=340)


LINES = ["Ukraine says it just hit a Russian missile factory... using only missiles it built itself. A first.",
         "Zelensky says the target was the Elektrodetal plant, in Karachev, in Russia's Bryansk region.",
         "He says it makes parts for Iskander and Kinzhal, Russian missiles used against Ukrainian cities.",
         "Four Ukrainian missiles flew. Two cruise missiles, Neptune and Flamingo, fly low, like planes.",
         "Two ballistic missiles, Sapsan and the new FP 7, shoot up high... and dive down fast.",
         "Zelensky says Ukraine's goal for this year, ballistic missiles in real use, is done.",
         "Russia's regional governor says three men were hurt, and homes and schools were damaged. Russia has said nothing about the plant.",
         "No one outside has confirmed the damage yet. Save this, and send it to a friend who follows the war."]

KAR = (34.98, 53.12); BRY = (34.37, 53.25); KYIV = (30.52, 50.45)
LAUNCH = [(31.6, 50.9), (32.6, 50.6), (33.4, 51.0), (30.9, 51.3)]
SKYB = hexc("#5AA9FF"); SLATE = hexc("#2C3646"); METAL = hexc("#C9D6E6"); PAPERW = hexc("#F4F7FB")
FAR = (30, 47, 480, 540, 880)
EUR = (32.5, 51, 1500, 540, 1000)
BRY1 = (34.0, 52.3, 3000, 540, 900)
BRY2 = (34.98, 53.12, 4400, 540, 800)
HOT = {"UKR": ORANGE, "RUS": SLATE}


def wt(i, word, d):
    """time in a line when a word is spoken (same formula as the captions)"""
    ws = LINES[i].replace("...", "").split(); lens = [len(w) + 2 for w in ws]; tot = sum(lens); acc = 0
    key = word.strip(".,?!':").lower()
    for w, L in zip(ws, lens):
        if w.strip(".,?!':").lower() == key: return acc / tot * d * 0.94
        acc += L
    return 0.0


# ---------------- props ----------------
def bmissile(c, x, y, s, a, g, ang=-math.pi / 2, flame=1.0, col=None):
    """ballistic missile drawn along +x (nose right), rotated by ang: slim body, cone nose, 4 fins, rocket flame"""
    if a <= 0: return
    col = col or ICE
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    if flame > 0:
        L = 90 + 25 * math.sin(g * 37)
        gr = cairo.LinearGradient(-150, 0, -150 - L, 0); gr.add_color_stop_rgba(0, *ORANGE, 0.95 * a * flame); gr.add_color_stop_rgba(1, *ORANGE, 0)
        c.move_to(-148, -14); c.line_to(-150 - L, 0); c.line_to(-148, 14); c.close_path(); c.set_source(gr); c.fill()
        glow(c, -160, 0, 50, ORANGE, 0.6 * a * flame)
    c.set_source_rgba(*lerp3(METAL, SPACE, 0.3), a)
    c.move_to(-150, -18); c.line_to(-160, -46); c.line_to(-110, -18); c.close_path(); c.fill()
    c.move_to(-150, 18); c.line_to(-160, 46); c.line_to(-110, 18); c.close_path(); c.fill()
    gr = cairo.LinearGradient(0, -20, 0, 20); gr.add_color_stop_rgba(0, *col, a); gr.add_color_stop_rgba(1, *lerp3(METAL, SPACE, 0.4), a)
    c.move_to(-150, -20); c.line_to(90, -20); c.curve_to(130, -20, 165, -8, 180, 0); c.curve_to(165, 8, 130, 20, 90, 20); c.line_to(-150, 20); c.close_path()
    c.set_source(gr); c.fill()
    c.rectangle(60, -20, 10, 40); c.set_source_rgba(*ORANGE, a); c.fill()
    c.set_source_rgba(*SPACE, 0.35 * a); c.set_line_width(2)
    for xx in (-90, -10): c.move_to(xx, -20); c.line_to(xx, 20); c.stroke()
    c.restore()


def rmissile(c, x, y, s, a, label, col=STEEL):
    """a standing Russian missile silhouette with a name tag under it (feet at y)"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-22, 0); c.line_to(-22, -260); c.curve_to(-22, -300, -6, -330, 0, -345); c.curve_to(6, -330, 22, -300, 22, -260); c.line_to(22, 0); c.close_path()
    c.set_source_rgba(*col, a); c.fill()
    c.move_to(-22, 0); c.line_to(-50, 20); c.line_to(-22, -50); c.close_path(); c.fill()
    c.move_to(22, 0); c.line_to(50, 20); c.line_to(22, -50); c.close_path(); c.fill()
    c.set_source_rgba(*SPACE, 0.4 * a); c.rectangle(-22, -200, 44, 6); c.fill(); c.rectangle(-22, -120, 44, 6); c.fill()
    c.restore()
    text(c, label, x, y + 60, 30, ICE, a, GH)


def part(c, x, y, s, a, rot=0.0):
    """a small electrical connector: plug body with pins and a short cable"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.set_source_rgba(*ORANGE, 0.9 * a); c.set_line_width(5); c.move_to(-34, 0); c.curve_to(-50, -10, -60, 10, -76, 0); c.stroke()
    rrect(c, -34, -16, 44, 32, 6); c.set_source_rgba(*METAL, a); c.fill()
    c.set_source_rgba(*ICE, a)
    for k in (-8, 0, 8): c.rectangle(10, k - 2, 14, 4); c.fill()
    c.restore()


def hills(c, y, a, g, off=0.0):
    """dark rolling hills across the bottom for the low flight scene"""
    c.move_to(-20, H)
    for x in range(-20, W + 41, 20):
        c.line_to(x, y + 30 * math.sin((x + off) * 0.012) + 18 * math.sin((x + off) * 0.031))
    c.line_to(W + 40, H); c.close_path(); c.set_source_rgba(*hexc("#17251F"), a); c.fill()
    for k in range(14):   # small trees scroll past
        xx = (k * 97 - off * 1.0) % (W + 120) - 60; yy = y + 30 * math.sin((xx + off) * 0.012) + 18 * math.sin((xx + off) * 0.031)
        c.move_to(xx - 14, yy + 4); c.line_to(xx, yy - 34); c.line_to(xx + 14, yy + 4); c.close_path(); c.set_source_rgba(*hexc("#2B4638"), a); c.fill()


def skyline(c, x, y, s, a, g):
    """a city skyline (Ukrainian cities), feet at y"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    blds = [(-200, 70, 120), (-130, 60, 190), (-70, 70, 140), (0, 60, 230), (60, 70, 160), (130, 70, 200)]
    for i, (bx, bw, bh) in enumerate(blds):
        c.rectangle(bx, -bh, bw - 8, bh); c.set_source_rgba(*METAL, a); c.fill()
        for wy in range(-bh + 18, -14, 30):
            for wx in (bx + 10, bx + bw - 30):
                on = 0.4 + 0.4 * math.sin(g * 1.3 + wx * 0.1 + wy)
                c.rectangle(wx, wy, 12, 14); c.set_source_rgba(*SKY, on * a); c.fill()
    c.restore()


def goal_card(c, x, y, a, tick, g):
    """glass goal card: 2026 GOAL / BALLISTIC MISSILES / IN REAL USE + a tick box"""
    glass(c, x - 380, y - 170, 760, 340, a, ORANGE)
    text(c, "2026 GOAL", x - 330, y - 92, 28, ORANGE, a, BODY, True, align="l", track=4)
    text(c, "BALLISTIC MISSILES", x - 330, y - 10, 44, ICE, a, GH, align="l")
    text(c, "IN REAL USE", x - 330, y + 56, 44, ICE, a, GH, align="l")
    bmissile(c, x - 330 + 420, y + 120, 0.5, a, g, 0.0, 0.0)
    bx, by = x + 290, y - 10
    rrect(c, bx - 60, by - 60, 120, 120, 18); c.set_source_rgba(*ICE, a); c.set_line_width(6); c.stroke()
    if tick > 0:
        k = clamp(tick); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(16); c.set_source_rgba(*ORANGE, a)
        p = [(bx - 34, by + 2), (bx - 8, by + 30), (bx + 40, by - 32)]
        c.move_to(*p[0])
        if k < 0.4: c.line_to(lerp(p[0][0], p[1][0], k / 0.4), lerp(p[0][1], p[1][1], k / 0.4))
        else: c.line_to(*p[1]); c.line_to(lerp(p[1][0], p[2][0], (k - 0.4) / 0.6), lerp(p[1][1], p[2][1], (k - 0.4) / 0.6))
        c.stroke()


def school(c, x, y, s, a, g):
    """school: long low building with a clock and a flag pole, feet at y"""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.rectangle(-120, -100, 240, 100); c.set_source_rgba(*METAL, a); c.fill()
    c.move_to(-40, -100); c.line_to(0, -150); c.line_to(40, -100); c.close_path(); c.fill()
    c.arc(0, -112, 14, 0, 6.2832); c.set_source_rgba(*SPACE, a); c.fill()
    for k in range(4): c.rectangle(-100 + k * 56, -76, 30, 30); c.set_source_rgba(*SKY, 0.7 * a); c.fill()
    c.restore()


def crack(c, x, y, s, a, k):
    """jagged crack lines drawn up to k"""
    if a <= 0 or k <= 0: return
    pts = [(0, 0), (14, 22), (4, 40), (20, 64), (10, 86)]
    m = max(2, int(len(pts) * clamp(k)))
    c.set_source_rgba(*ORANGE, a); c.set_line_width(4)
    for i, (px, py) in enumerate(pts[:m]): (c.move_to if i == 0 else c.line_to)(x + px * s, y + py * s)
    c.stroke()


def map_rocket(c, x, y, ang, a, s=1.2):
    if a <= 0: return
    glow(c, x, y, 40, ICE, 0.5 * a)
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.move_to(-26, 0); c.line_to(-60, -6); c.line_to(-60, 6); c.close_path(); c.set_source_rgba(*ORANGE, 0.85 * a); c.fill()
    rrect(c, -26, -6, 48, 12, 6); c.set_source_rgba(*ICE, a); c.fill()
    c.move_to(22, -6); c.line_to(36, 0); c.line_to(22, 6); c.close_path(); c.fill()
    c.restore()


def strike_arcs(c, G, lt, t0, a=1.0, n=4, dur=1.2):
    """4 arcs from Ukraine to Karachev, staggered; returns the arrival time"""
    for i in range(n):
        s0 = t0 + i * 0.22
        u = seg(lt, s0, s0 + dur)
        if u <= 0: continue
        great_arc(c, G, LAUNCH[i], KAR, u, a * (0.95 - 0.1 * i), ICE)
    return t0 + (n - 1) * 0.22 + dur


# ---------------- scenes ----------------
def s0(c, lt, d, g):
    space(c, g)
    G = cam(FAR, EUR, seg(lt, -0.2, 2.2)) if lt < 2.2 else cam(EUR, BRY1, seg(lt, 2.2, 4.4))
    if G.R < 900: orbit(c, G, g, 0.22 * (1 - seg(lt, 0.4, 1.6)))
    earth(c, G, g, HOT, 1, lift=6 + 8 * seg(lt, 1.5, 3))
    arr = strike_arcs(c, G, lt, 0.5, 1.0, 4, 1.4)
    kx, ky, kz = G.p(*KAR)
    if kz > 0 and lt > arr - 0.6:
        boom(c, kx, ky, seg(lt, arr - 0.6, arr + 0.5), 1.0)
        glow(c, kx, ky, 70, ORANGE, (0.45 + 0.2 * math.sin(g * 6)) * seg(lt, arr - 0.4, arr))
    pin(c, G, *KAR, "MISSILE PLANT", g, eout(seg(lt, arr, arr + 0.4)), side=1, dy=-150)
    tb = wt(0, "built", d); tf = wt(0, "first.", d)
    topfade(c, 620)
    hl(c, "UKRAINE SAYS IT HIT", "A RUSSIAN MISSILE PLANT", ORANGE, lt + 0.7)
    pop(c, 300, 1120, lt, tb - 0.3, lambda a: badge(c, "BUILT IN UKRAINE", 0, 0, a, SPACE, 30, ORANGE))
    pop(c, 760, 1120, lt, tf - 0.2, lambda a: badge(c, "A FIRST", 0, 0, a, ICE, 34))
    if arr - 0.55 < lt < arr - 0.45: c.set_source_rgba(1, 1, 1, 0.08); c.paint()


def s1(c, lt, d, g):
    space(c, g)
    G = cam(BRY1, BRY2, seg(lt, 0.0, 2.6))
    earth(c, G, g, HOT, 1, lift=8)
    te = wt(1, "elektrodetal", d); tk = wt(1, "karachev,", d); tb = wt(1, "bryansk", d)
    pin(c, G, *KAR, "KARACHEV", g, eout(seg(lt, tk - 0.3, tk + 0.1)), side=-1, dy=-130)
    text(c, "RUSSIA", 800, 720, 34, STEEL, 0.8 * clamp(seg(lt, 0.2, 0.6)), GH)
    pop(c, 760, 930, lt, tb - 0.3, lambda a: badge(c, "BRYANSK REGION", 0, 0, a, SLATE, 26, ICE))
    topfade(c, 560)
    hl(c, "THE TARGET", "ELEKTRODETAL PLANT", ORANGE, lt)
    def fac(a):
        glass(c, -190, -150, 380, 300, a, ORANGE)
        factory(c, 0, 40, 1.15, a, g, 1.0)
        text(c, "ELEKTRODETAL", 0, 128, 26, ICE, a, GH)
    pop(c, 300, 1090, lt, te - 0.3, fac)


def s2(c, lt, d, g):
    space(c, g); horizon(c, g, 0.5, 34 + lt * 0.5, 30)
    tp = wt(2, "parts", d); ti = wt(2, "iskander", d); tk = wt(2, "kinzhal,", d); tu = wt(2, "used", d); tc = wt(2, "cities.", d)
    topfade(c, 560)
    if lt < tu - 0.3: hl(c, "ZELENSKY: IT MAKES", "MISSILE PARTS", ORANGE, lt)
    else: hl(c, "USED AGAINST", "UKRAINIAN CITIES", ORANGE, lt - tu + 0.3)
    fade = 1 - seg(lt, tu - 0.4, tu)
    def fac(a):
        glass(c, -170, -150, 340, 300, a, ORANGE)
        factory(c, 0, 40, 1.05, a, g, 1.0)
    pop(c, 220, 880, lt, 0.0, lambda a: fac(a * fade))
    # parts roll out of the factory toward the two missiles
    if lt > tp - 0.3 and fade > 0:
        for k in range(6):
            u = (lt * 0.55 + k / 6) % 1
            px = lerp(400, 820, u); py = 1010 - 18 * math.sin(u * math.pi)
            part(c, px, py, 0.8, fade * clamp(seg(lt, tp - 0.3, tp + 0.2)) * (1 - seg(u, 0.85, 1.0)), 0.1 * math.sin(g * 3 + k))
        c.set_source_rgba(*ICE, 0.35 * fade); c.rectangle(380, 1036, 470, 6); c.fill()
    rmissile(c, 640, 980, 0.95, clamp(seg(lt, ti - 0.3, ti + 0.1)) * fade, "ISKANDER")
    rmissile(c, 840, 980, 0.95, clamp(seg(lt, tk - 0.3, tk + 0.1)) * fade, "KINZHAL")
    pop(c, 740, 610, lt, ti - 0.2, lambda a: badge(c, "RUSSIAN MISSILES", 0, 0, a * fade, STEEL, 26, ICE))
    # then a city, which the voice says these missiles are fired at
    ka = clamp(seg(lt, tu - 0.2, tu + 0.3))
    if ka > 0:
        skyline(c, 540, 1130, 1.6, ka, g)
        for i in range(3):
            u = seg(lt, tu + 0.1 + i * 0.25, tu + 1.2 + i * 0.25)
            if 0 < u < 1:
                x0, y0, x1, y1 = 1000, 560, 300 + i * 220, 980
                c.set_source_rgba(*ORANGE, 0.35 * (1 - u)); c.set_line_width(5); c.move_to(x0, y0); c.line_to(lerp(x0, x1, u), lerp(y0, y1, u)); c.stroke()
        pop(c, 540, 620, lt, tc - 0.4, lambda a: badge(c, "ZELENSKY SAYS", 0, 0, a, STEEL, 24, ICE))


def s3(c, lt, d, g):
    space(c, g)
    hills(c, 1130, 1, g, lt * 260)
    tn = wt(3, "neptune", d); tf = wt(3, "flamingo,", d); tl = wt(3, "low,", d); t4 = wt(3, "four", d)
    topfade(c, 560)
    if lt < tn - 0.6: hl(c, "4 MISSILES", "ALL MADE IN UKRAINE", ORANGE, lt)
    else: hl(c, "CRUISE MISSILES", "FLY LOW, LIKE PLANES", ORANGE, lt - tn + 0.6)
    # speed streaks
    for i in range(8):
        u = (lt * 1.4 + i / 8) % 1
        yy = 700 + i * 48; xx = W - u * (W + 300)
        c.set_source_rgba(*SKY, 0.16); c.set_line_width(3); c.move_to(xx, yy); c.line_to(xx + 140, yy); c.stroke()
    for k, (t0, yy, name) in enumerate(((tn - 0.5, 860, "NEPTUNE"), (tf - 0.5, 1010, "FLAMINGO"))):
        u = seg(lt, t0, t0 + 1.4)
        if u <= 0: continue
        x = lerp(-220, 470 + k * 60, eout(u)) + 12 * math.sin(g * 1.4 + k)
        y = yy + 8 * math.sin(g * 2 + k)
        cmissile(c, x, y, 0.95, clamp(u * 3), g, 0.0, 0.0, 1.0, 1.0)
        text(c, name, x + 10, y - 52, 32, ORANGE, clamp(seg(lt, t0 + 0.6, t0 + 1.0)), GH)
    n = 0 if lt < tn - 0.4 else (1 if lt < tf - 0.4 else 2)
    pop(c, 760, 650, lt, tn - 0.4, lambda a: counter(c, 0, 0, "OF 4 MISSILES", f"{n}", a, ORANGE, w=300))


def s4(c, lt, d, g):
    space(c, g); horizon(c, g, 0.5, 33 + lt * 0.5, 31)
    ts = wt(4, "sapsan", d); tfp = wt(4, "fp", d); th = wt(4, "high", d); tdv = wt(4, "dive", d)
    topfade(c, 560)
    hl(c, "BALLISTIC MISSILES", "UP HIGH, DOWN FAST", ORANGE, lt)
    # two launches from the left that arc high and dive to the right
    for k, (t0, name, x0) in enumerate(((ts - 0.4, "SAPSAN", 170), (tfp - 0.4, "FP 7", 300))):
        u = seg(lt, t0, t0 + 2.6)
        if u <= 0: continue
        x1, apex, yg = 760 + k * 80, 600, 1120
        def P(v): return lerp(x0, x1, v), yg - 4 * (yg - apex) * v * (1 - v)
        # dotted trail
        m = int(40 * u)
        for j in range(0, m, 2):
            px, py = P(j / 40); c.arc(px, py, 4, 0, 6.2832); c.set_source_rgba(*ICE, 0.45); c.fill()
        if u < 1:
            px, py = P(u); qx, qy = P(min(1, u + 0.01))
            bmissile(c, px, py, 0.55, 1, g, math.atan2(qy - py, qx - px), 1.0 if u < 0.6 else 0.2)
            text(c, name, px + (-130 if u < 0.5 else 130), py - 30, 32, ORANGE, clamp(seg(u, 0.05, 0.2)), GH)
        else:
            boom(c, x1, yg, seg(lt, t0 + 2.6, t0 + 3.4), 1.0)
    # launch pad
    c.set_source_rgba(*METAL, 0.8); c.rectangle(130, 1120, 220, 14); c.fill()
    pop(c, 280, 700, lt, th - 0.3, lambda a: badge(c, "UP HIGH", 0, 0, a, ICE, 28))
    pop(c, 700, 860, lt, tdv - 0.3, lambda a: badge(c, "DOWN FAST", 0, 0, a, ORANGE, 28))


def s5(c, lt, d, g):
    space(c, g); horizon(c, g, 0.45, 31 + lt * 0.5, 32)
    tg = wt(5, "goal", d); tr = wt(5, "ballistic", d); td = wt(5, "done.", d)
    topfade(c, 560)
    hl(c, "THIS YEAR'S GOAL", "REACHED, HE SAYS", ORANGE, lt)
    def zq(a):
        glass(c, -190, -100, 380, 200, a, STEEL)
        bust(c, -110, 14, 1.8, a, ORANGE)
        text(c, "ZELENSKY", 30, -6, 34, ICE, a, GH, align="l")
        text(c, "SAYS", 30, 40, 26, STEEL, a, BODY, True, align="l", track=3)
    pop(c, 300, 640, lt, 0.05, zq)
    pop(c, 760, 640, lt, tg - 0.3, lambda a: calendar(c, 0, 0, "2026", "THIS YEAR", a, True))
    pop(c, 540, 960, lt, tr - 0.6, lambda a: goal_card(c, 0, 0, a, seg(lt, td - 0.2, td + 0.4), g))


def s6(c, lt, d, g):
    space(c, g)
    G = cam(BRY2, (35.0, 53.1, 9000, 540, 860), seg(lt, 0.0, 2.4))
    earth(c, G, g, HOT, 1, lift=8)
    tg = wt(6, "governor", d); t3 = wt(6, "three", d); th = wt(6, "homes", d); tn = wt(6, "nothing", d)
    pin(c, G, *KAR, "KARACHEV", g, eout(seg(lt, 0.1, 0.5)), side=-1, dy=-120, col=SKYB)
    topfade(c, 560)
    if lt < tn - 0.4: hl(c, "RUSSIA'S SIDE", "3 MEN HURT", SKYB, lt)
    else: hl(c, "AND THE PLANT?", "NO WORD FROM RUSSIA", SKYB, lt - tn + 0.4)
    pop(c, 760, 640, lt, tg - 0.3, lambda a: badge(c, "REGIONAL GOVERNOR", 0, 0, a, SKYB, 24))
    pop(c, 270, 1080, lt, t3 - 0.3, lambda a: counter(c, 0, 0, "MEN HURT", "3", a, SKYB, w=300))
    def dmg(a):
        glass(c, -200, -150, 400, 300, a, SKYB)
        house(c, -95, 60, 0.75, a, METAL); school(c, 85, 60, 0.7, a, g)
        crack(c, -110, -60, 1.0, a, seg(lt, th, th + 0.5)); crack(c, 80, -40, 0.9, a, seg(lt, th + 0.3, th + 0.8))
        text(c, "HOMES + SCHOOLS", 0, 118, 24, ICE, a, GH)
    pop(c, 700, 1080, lt, th - 0.3, dmg)


def s7(c, lt, d, g):
    space(c, g)
    tc = wt(7, "confirmed", d); tsv = wt(7, "save", d)
    G = cam((35.0, 53.1, 9000, 540, 860), (35.0, 53.1, 5000, 540, 800), seg(lt, 0, 1.6))
    if lt > tsv - 0.6: G = cam((35.0, 53.1, 5000, 540, 800), (32, 45, 470, 540, 860), seg(lt, tsv - 0.6, tsv + 1.8))
    if G.R < 900: orbit(c, G, g, 0.25 * seg(lt, tsv, tsv + 1.0))
    earth(c, G, g, HOT, 1, lift=8)
    topfade(c, 600)
    fade = 1 - seg(lt, tsv - 0.6, tsv - 0.1)
    if lt < tsv - 0.1: hl(c, "THE DAMAGE?", "NOT CONFIRMED YET", ORANGE, lt)
    else: hl(c, "UKRAINE'S OWN", "MISSILES, A FIRST", ORANGE, lt - tsv + 0.1)
    def look(a):
        glass(c, -200, -150, 400, 300, a, STEEL)
        factory(c, -10, 40, 1.0, a, g, 1.0)
        mx = 30 * math.sin(g * 1.5); my = 20 * math.cos(g * 1.9)
        magnifier(c, 40 + mx, -10 + my, 0.85, a, g)
        text(c, "?", 40 + mx, 10 + my, 60, ORANGE, a, GH)
    pop(c, 540, 1040, lt, max(0.05, tc - 0.6), lambda a: look(a * fade))
    pop(c, 540, 1180, lt, tsv + 0.1, lambda a: pill(c, "SAVE + SHARE", 0, 0, a))


def sfx(starts, durs):
    fx = [(s - 0.2, "whoosh", -27) for s in starts[1:8]]
    fx += [(starts[0] + 0.5 + 0.66 + 1.4 - 0.6, "crack", -30),
           (starts[4] + wt(4, "dive", durs[4]) + 0.6, "crack", -31),
           (starts[5] + wt(5, "done.", durs[5]), "stomp", -32),
           (starts[7] + wt(7, "save", durs[7]) + 0.3, "chest", -28)]
    return fx


EP = {"voice": "wd_ukrmissile_en", "lines": LINES, "tempo": 1.15, "lead": 0.2, "gap": 0.15, "tail": 1.0, "cap": CAP_STYLE,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m01_tense_cinematic.mp3", "music_vol": 0.12, "sfx": sfx,
      "keys": ("ukraine", "russian", "missile", "factory", "itself.", "first.", "elektrodetal", "karachev,", "bryansk", "iskander", "kinzhal,",
               "cities.", "four", "cruise", "neptune", "flamingo,", "low,", "ballistic", "sapsan", "fp", "high", "dive", "goal", "done.",
               "governor", "three", "hurt,", "nothing", "plant.", "confirmed", "save", "send")}

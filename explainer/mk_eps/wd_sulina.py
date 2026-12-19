"""World Decoded (GLOBE look): drones hit 3 cargo ships off Sulina, Romania, 18 Dec 2026.
Sources (19 Dec 2026): spotmedia.ro, tafs.uz (citing Reuters), Cyprus Inform, UA.NEWS (citing Der Spiegel), Reuters via Arab News."""
import math, random
from mk import *
from wdg import *

LINES = ["In one day, drones hit three cargo ships off Romania... a member of NATO, the Western defence alliance.",
         "It happened near Sulina... where the Danube river flows into the Black Sea, right next to Ukraine.",
         "One tanker caught fire. All three ships had sailed from Turkey.",
         "Romania sent rescue boats, a helicopter, and F16 fighter jets... after radar spotted seven targets in the sky.",
         "Why here? Ukraine's sea ports came under Russian attack... so this canal, the river's road to the sea, is now its main route for grain. More than ten ships have been hit nearby since October.",
         "So who sent the drones? Romania hasn't said... and Russia denies targeting Ukraine's neighbours.",
         "Save this, and send it to a friend who follows the war."]

FAR = (5, 35, 470)
ROM = (26.5, 45.2, 2300, 540, 860)
SEA = (29.0, 45.2, 13000, 540, 1010)
SEA2 = (29.2, 45.3, 13000, 540, 1010)
WIDE = (30.0, 45.6, 5200, 540, 800)
SULINA, IZMAIL, ODESA, ISTANBUL = (29.66, 45.16), (28.84, 45.35), (30.73, 46.48), (28.97, 41.01)
DANUBE = [(27.9, 45.43), (28.05, 45.43), (28.2, 45.47), (28.4, 45.38), (28.6, 45.32), (28.84, 45.33), (29.0, 45.3), (29.2, 45.22), (29.45, 45.18), (29.66, 45.16)]
SEAWAY = (30.3, 44.9)
WATER, WATER2 = hexc("#0A2440"), hexc("#04101E")


def hl(c, l1, l2, col2, t, y=252, maxw=900):
    """gheadline with sizes shrunk to fit maxw px"""
    k1, k2 = eout(seg(t, 0.0, 0.45)), eout(seg(t, 0.12, 0.6))
    for s_, sz, yy, col, k in ((l1, 74, y, ICE, k1), (l2, 80, y + 92, col2, k2)):
        if not s_: continue
        font(c, GH, sz); w_ = c.text_extents(s_)[4]; sz = min(sz, sz * maxw / max(1, w_))
        text(c, s_, W / 2, yy + 24 * (1 - k), sz, col, k, GH)


def topfade(c, h=470, a=1.0):
    gr = cairo.LinearGradient(0, 0, 0, h); gr.add_color_stop_rgba(0, *SPACE, a); gr.add_color_stop_rgba(0.6, *SPACE, a * 0.7); gr.add_color_stop_rgba(1, *SPACE, 0)
    c.set_source(gr); c.rectangle(0, 0, W, h); c.fill()


def poly_on(c, G, pts, prog, col, a=1.0, w=6):
    m = max(2, int(len(pts) * clamp(prog) + 1)); q = [G.p(*p) for p in pts[:m]]
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for ww, al in ((w * 3, 0.22), (w, 1.0)):
        c.set_source_rgba(*col, al * a); c.set_line_width(ww)
        for i, (x, y, z) in enumerate(q): (c.move_to if i == 0 else c.line_to)(x, y)
        c.stroke()


def label_at(c, G, lon, lat, s, a, col=ICE, size=34, dy=0):
    x, y, z = G.p(lon, lat)
    if z > 0 and a > 0: text(c, s, x, y + dy, size, col, a, GH)


def drone(c, x, y, s, ang, a=1.0, g=0):
    """delta wing attack drone, side light blinking orange"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.move_to(40, 0); c.line_to(-30, -34); c.line_to(-20, 0); c.line_to(-30, 34); c.close_path()
    c.set_source_rgba(*hexc("#C9D3E0"), a); c.fill_preserve(); c.set_source_rgba(*SPACE, a); c.set_line_width(2); c.stroke()
    c.rectangle(-34, -4, 14, 8); c.set_source_rgba(*STEEL, a); c.fill()
    if math.sin(g * 14) > 0: glow(c, -30, 0, 22, ORANGE, 0.9 * a)
    c.restore()


def cship(c, x, y, s, kind, a=1.0, g=0, fire=0.0):
    """side on merchant ship: 'tanker' (low deck, pipes) or 'box' (stacked containers)"""
    if a <= 0: return
    bob = 4 * math.sin(g * 1.8 + x * 0.01); rock = 0.015 * math.sin(g * 1.3 + x)
    c.save(); c.translate(x, y + bob); c.rotate(rock); c.scale(s, s)
    c.move_to(-150, -30); c.line_to(160, -30); c.line_to(130, 22); c.line_to(-140, 22); c.close_path()
    c.set_source_rgba(*hexc("#2B3646"), a); c.fill()
    c.rectangle(-140, 8, 270, 14); c.set_source_rgba(*hexc("#6E2A22"), a); c.fill()
    c.rectangle(-150, -34, 310, 6); c.set_source_rgba(*STEEL, a); c.fill()
    c.rectangle(-140, -86, 52, 52); c.set_source_rgba(*ICE, a); c.fill()
    for i in range(3): c.rectangle(-132 + i * 16, -76, 10, 8); c.set_source_rgba(*SPACE, a); c.fill()
    c.rectangle(-122, -108, 14, 22); c.set_source_rgba(*STEEL, a); c.fill()
    if kind == "tanker":
        c.set_source_rgba(*hexc("#8A97A8"), a); c.set_line_width(5)
        for k in range(3): c.move_to(-80, -40 - k * 6); c.line_to(150, -40 - k * 6); c.stroke()
        for k in range(4): c.arc(-40 + k * 55, -44, 16, math.pi, 0); c.fill()
    else:
        cols = [hexc("#4C6A8C"), hexc("#7F8EA3"), hexc("#3A4C63"), hexc("#A8B4C4")]
        for k in range(6):
            for r in range(2): c.rectangle(-78 + k * 38, -62 - r * 26, 34, 24); c.set_source_rgba(*cols[(k + r) % 4], a); c.fill()
    if fire > 0:
        for k in range(6):
            u = (g * 1.6 + k / 6) % 1
            c.new_sub_path(); c.arc(-110 + 10 * math.sin(k + g * 3), -100 - 90 * u, (18 + 26 * u) * fire, 0, 6.2832)
            c.set_source_rgba(0.22, 0.22, 0.25, 0.55 * (1 - u) * a * fire); c.fill()
        fl = 0.85 + 0.15 * math.sin(g * 20)
        glow(c, -112, -70, 110 * fire, ORANGE, 0.75 * a)
        c.move_to(-150, -40); c.curve_to(-140, -110 * fl * fire, -120, -60, -112, -140 * fl * fire); c.curve_to(-100, -70, -80, -110 * fl * fire, -76, -40); c.close_path()
        c.set_source_rgba(*ORANGE, 0.95 * a * min(1, fire * 1.5)); c.fill()
        c.move_to(-132, -40); c.curve_to(-126, -80 * fl * fire, -110, -60, -104, -92 * fl * fire); c.curve_to(-98, -60, -92, -70, -90, -40); c.close_path()
        c.set_source_rgba(1, 0.86, 0.5, a * min(1, fire * 1.5)); c.fill()
    c.restore()


def sea(c, g, y0=1000, a=1.0):
    glow(c, 540, y0, 900, hexc("#2D6CC0"), 0.22 * a)
    vgrad(c, 0, y0, W, H - y0, WATER, WATER2, a, a)
    c.set_source_rgba(*SKY, 0.5 * a); c.set_line_width(3); c.move_to(0, y0); c.line_to(W, y0); c.stroke()
    for r in range(7):
        yy = y0 + 22 + r * 34; c.set_source_rgba(*SKY, (0.16 - r * 0.018) * a); c.set_line_width(2)
        for x0 in range(-200, W + 200, 160):
            xx = x0 + (g * (40 + r * 8) + r * 70) % 160
            c.move_to(xx, yy); c.curve_to(xx + 20, yy - 6, xx + 40, yy - 6, xx + 60, yy); c.stroke()


def heli(c, x, y, s, a, g):
    if a <= 0: return
    c.save(); c.translate(x, y + 6 * math.sin(g * 2)); c.scale(s, s)
    c.set_source_rgba(*ICE, a); c.arc(0, 0, 30, 0, 6.2832); c.fill()
    c.rectangle(0, -6, 80, 10); c.fill(); c.rectangle(74, -20, 8, 28); c.fill()
    c.set_source_rgba(*SPACE, a); c.arc(-8, -4, 14, math.pi, 1.5 * math.pi); c.line_to(-8, -4); c.fill()
    w_ = 90 * abs(math.sin(g * 25)) + 20; c.set_source_rgba(*ICE, 0.8 * a); c.rectangle(-w_, -38, 2 * w_, 4); c.fill(); c.rectangle(-2, -38, 4, 10); c.fill()
    c.set_source_rgba(*ICE, a); c.set_line_width(4); c.move_to(-26, 40); c.line_to(26, 40); c.stroke()
    c.restore()


def fjet(c, x, y, s, ang, a=1.0):
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.move_to(60, 0); c.line_to(10, -10); c.line_to(-20, -40); c.line_to(-30, -40); c.line_to(-18, -10); c.line_to(-46, -8); c.line_to(-56, -24); c.line_to(-62, -24); c.line_to(-58, 0)
    c.line_to(-62, 24); c.line_to(-56, 24); c.line_to(-46, 8); c.line_to(-18, 10); c.line_to(-30, 40); c.line_to(-20, 40); c.line_to(10, 10); c.close_path()
    c.set_source_rgba(*ICE, a); c.fill()
    glow(c, -64, 0, 30, ORANGE, 0.7 * a)
    c.restore()


# ---------- scenes ----------
def s0(c, lt, d, g):
    space(c, g)
    G = cam(FAR, ROM, seg(lt, 0.0, 3.0))
    if G.R < 900: orbit(c, G, g, 0.22 * (1 - seg(lt, 1.4, 2.4)))
    earth(c, G, g, {"ROU": ORANGE}, 0.6 + 0.4 * eout(seg(lt, 1.2, 2.2)))
    hl(c, "DRONES HIT 3 SHIPS", "OFF A NATO COUNTRY", ORANGE, lt + 0.7)
    if lt > 2.4: pin(c, G, *SULINA, "SULINA", g, eout(seg(lt, 2.4, 2.9)), side=1, dy=-150)
    if lt > 2.2: label_at(c, G, 24.6, 45.9, "ROMANIA", eout(seg(lt, 2.2, 2.7)), SPACE, 40)
    for i in range(3):     # drones streak toward the coast
        t0 = 0.4 + i * 0.5; u = seg(lt, t0, t0 + 1.6)
        if 0 < u < 1: drone(c, lerp(-80, 1160, u), 620 + i * 140 + 60 * math.sin(u * 3), 0.7, 0.05, math.sin(math.pi * u), g)
    if lt > 3.3:
        k = back(seg(lt, 3.3, 3.8)); a = clamp(seg(lt, 3.3, 3.6))
        c.save(); c.translate(540, 1150); c.scale(max(k, 0.02), max(k, 0.02)); stat(c, 0, 0, "NATO", "WESTERN DEFENCE ALLIANCE", a, ORANGE, 600, 170, 84); c.restore()


def s1(c, lt, d, g):
    space(c, g)
    G = cam(ROM, SEA, seg(lt, 0.0, 2.2))
    earth(c, G, g, {"ROU": ORANGE}); topfade(c)
    hl(c, "WHERE THE DANUBE", "MEETS THE SEA", ORANGE, lt)
    if lt > 1.0: poly_on(c, G, DANUBE, seg(lt, 1.0, 2.6), SKY, 1.0, 7)
    if lt > 1.4: label_at(c, G, 28.45, 45.2, "DANUBE RIVER", eout(seg(lt, 1.4, 1.9)), SPACE, 34, 0)
    if lt > 2.4: pin(c, G, *SULINA, "SULINA", g, eout(seg(lt, 2.4, 2.9)), side=1, dy=-170)
    if lt > 3.0: label_at(c, G, 30.0, 44.75, "BLACK SEA", eout(seg(lt, 3.0, 3.5)), ICE, 40)
    if lt > 3.9:
        k = eout(seg(lt, 3.9, 4.4)); label_at(c, G, 29.0, 45.9, "UKRAINE", k, ICE, 46)
        x, y, _ = G.p(28.2, 45.5); xb, yb, _ = G.p(29.7, 45.42)
        c.set_source_rgba(*ICE, 0.7 * k); c.set_line_width(3); c.set_dash([12, 10]); c.move_to(x, y); c.line_to(xb, yb); c.stroke(); c.set_dash([])


def s2(c, lt, d, g):
    space(c, g); sea(c, g, 1000)
    hl(c, "ONE TANKER", "CAUGHT FIRE", ORANGE, lt)
    hit = 0.9
    fire = eout(seg(lt, hit, hit + 0.5))
    cship(c, 300, 995, 1.5, "tanker", eout(seg(lt, 0.0, 0.4)), g, fire)
    cship(c, 665, 1005, 0.8, "box", eout(seg(lt, 0.1, 0.5)), g)
    cship(c, 862, 985, 0.45, "box", eout(seg(lt, 0.2, 0.6)), g)
    u = seg(lt, 0.15, hit)
    if u < 1: drone(c, lerp(1100, 200, u), lerp(470, 880, u), 0.9, 2.7, 1.0, g)
    flash(c, lt, hit, ORANGE, 0.3, 0.25)
    if lt > 1.7:
        k = eout(seg(lt, 1.7, 2.2)); glass(c, 210, 560, 660, 150, k)
        text(c, "ALL 3 SAILED", 540, 625, 50, ICE, k, GH); text(c, "FROM TURKEY", 540, 685, 46, ORANGE, k, GH)


def s3(c, lt, d, g):
    space(c, g); sea(c, g, 1060)
    hl(c, "ROMANIA", "SENDS JETS", ORANGE, lt)
    cx, cy, R = 540, 640, 215; ka = eout(seg(lt, 0.1, 0.6))
    c.arc(cx, cy, R, 0, 6.2832); c.set_source_rgba(*hexc("#0E1A2B"), 0.85 * ka); c.fill()
    for r in (0.33, 0.66, 1.0):
        c.arc(cx, cy, R * r, 0, 6.2832); c.set_source_rgba(*SKY, 0.35 * ka); c.set_line_width(2); c.stroke()
    c.move_to(cx - R, cy); c.line_to(cx + R, cy); c.move_to(cx, cy - R); c.line_to(cx, cy + R); c.stroke()
    sw = g * 2.2
    for k in range(18):
        c.move_to(cx, cy); c.arc(cx, cy, R, sw - 0.03 * (k + 1), sw - 0.03 * k); c.close_path(); c.set_source_rgba(*SKY, 0.18 * (1 - k / 18) * ka); c.fill()
    rnd = random.Random(4); n = 0
    for i in range(7):
        t0 = d - 2.6 + i * 0.22; ang = rnd.uniform(0, 6.28); rr_ = rnd.uniform(0.3, 0.9) * R
        if lt > t0:
            n += 1; k = eout(seg(lt, t0, t0 + 0.2)); x, y = cx + rr_ * math.cos(ang), cy + rr_ * math.sin(ang)
            glow(c, x, y, 34, ORANGE, 0.8 * k); c.arc(x, y, 8, 0, 6.2832); c.set_source_rgba(*ORANGE, k); c.fill()
    if lt > 0.5:
        for j in range(2): cship(c, 200 + j * 230, 1050 + j * 6, 0.55, "box", eout(seg(lt, 0.5 + j * 0.15, 0.9 + j * 0.15)), g)
        text(c, "RESCUE BOATS", 310, 1150, 30, ICE, eout(seg(lt, 0.6, 1.0)), BODY, True, track=2)
    if lt > 1.3:
        heli(c, lerp(1000, 830, eout(seg(lt, 1.3, 2.3))), 1000, 0.8, eout(seg(lt, 1.3, 1.6)), g)
        text(c, "HELICOPTER", 800, 1150, 30, ICE, eout(seg(lt, 1.6, 2.0)), BODY, True, track=2)
    if lt > 2.1:
        for j in range(2):
            u = seg(lt, 2.1 + j * 0.25, 3.6 + j * 0.25)
            fjet(c, lerp(-120, 1200, u), 470 + j * 90 + 40 * u, 1.1, 0.04, clamp(u * 8) * clamp((1 - u) * 8))
        if lt < 4.2: text(c, "F16 FIGHTER JETS", 540, 410, 38, ICE, eout(seg(lt, 2.2, 2.6)) * (1 - seg(lt, 3.8, 4.2)), GH)
    if n:
        k = eout(seg(lt, d - 2.6, d - 2.2)); glass(c, 240, 860, 600, 92, k)
        text(c, f"{n} TARGETS IN THE SKY", 540, 921, 40, ORANGE, k, GH)


def s4(c, lt, d, g):
    space(c, g)
    G = cam(SEA2, WIDE, seg(lt, 0.0, 2.0))
    earth(c, G, g, {"ROU": ORANGE}); topfade(c)
    hl(c, "WHY", "HERE?", ORANGE, lt)
    # 1) Ukraine's sea ports attacked
    if lt > 1.0:
        k = eout(seg(lt, 1.0, 1.5)); label_at(c, G, 31.2, 47.6, "UKRAINE", k, ICE, 44)
        pin(c, G, *ODESA, "SEA PORTS", g, k, side=1, dy=-120, col=ICE)
        x, y, z = G.p(*ODESA)
        if z > 0 and lt > 1.6:
            kk = back(seg(lt, 1.6, 2.0)); c.save(); c.translate(x, y); c.scale(max(kk, 0.02), max(kk, 0.02))
            c.set_source_rgba(*ORANGE, 1); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.move_to(-36, -36); c.line_to(36, 36); c.move_to(36, -36); c.line_to(-36, 36); c.stroke(); c.restore()
            if lt < 3.6: text(c, "UNDER RUSSIAN ATTACK", 540, 1150, 44, ORANGE, eout(seg(lt, 2.0, 2.4)) * (1 - seg(lt, 3.3, 3.6)), GH)
    # 2) the canal route: Izmail -> Sulina -> sea
    if lt > 3.6:
        route = [IZMAIL] + DANUBE[6:] + [SEAWAY]
        poly_on(c, G, route, seg(lt, 3.6, 5.6), ORANGE, 1.0, 8)
        if lt > 4.2: pin(c, G, *SULINA, "SULINA CANAL", g, eout(seg(lt, 4.2, 4.7)), side=-1, dy=150)
        if 5.0 < lt < 8.6:
            k = eout(seg(lt, 5.0, 5.5)) * (1 - seg(lt, 8.2, 8.6)); glass(c, 190, 1050, 700, 130, k)
            text(c, "UKRAINE'S MAIN", 540, 1105, 40, ICE, k, GH); text(c, "GRAIN ROUTE", 540, 1158, 44, ORANGE, k, GH)
        for j in range(5):   # grain sacks sliding along the route
            u = ((lt - 5.0) * 0.18 + j * 0.2) % 1
            if lt > 5.0:
                pts = route; f = u * (len(pts) - 1); i0 = int(f); fr = f - i0
                lo = lerp(pts[i0][0], pts[min(i0 + 1, len(pts) - 1)][0], fr); la = lerp(pts[i0][1], pts[min(i0 + 1, len(pts) - 1)][1], fr)
                x, y, z = G.p(lo, la)
                if z > 0: rrect(c, x - 13, y - 10, 26, 20, 6); c.set_source_rgba(*hexc("#F2D9A6"), 0.95); c.fill()
    # 3) more than ten ships hit nearby since October
    if lt > 8.6:
        rnd = random.Random(9)
        for j in range(11):
            t0 = 8.7 + j * 0.12; lo, la = 29.6 + rnd.uniform(-0.2, 0.9), 44.95 + rnd.uniform(-0.5, 0.25)
            x, y, z = G.p(lo, la); k = back(seg(lt, t0, t0 + 0.3))
            if lt > t0 and z > 0:
                c.save(); c.translate(x, y); c.scale(max(k, 0.02), max(k, 0.02)); glow(c, 0, 0, 26, ORANGE, 0.7)
                c.move_to(-14, -4); c.line_to(14, -4); c.line_to(9, 6); c.line_to(-10, 6); c.close_path(); c.set_source_rgba(*ICE, 1); c.fill(); c.restore()
        k = back(seg(lt, 9.0, 9.5)); a = clamp(seg(lt, 9.0, 9.3))
        c.save(); c.translate(540, 1150); c.scale(max(k, 0.02), max(k, 0.02)); stat(c, 0, 0, "10+ SHIPS", "HIT NEARBY SINCE OCTOBER", a, ORANGE, 620, 170, 76); c.restore()


def s5(c, lt, d, g):
    space(c, g); horizon(c, g, 0.85, 28, 44)
    hl(c, "WHO SENT", "THE DRONES?", ORANGE, lt)
    for i in range(3):   # drones circling in the dark
        ang = g * 0.9 + i * 2.09; drone(c, 540 + 360 * math.cos(ang), 1000 + 50 * math.sin(ang), 1.0, ang + 1.57, 0.9, g)
    for i, (who, what, t0) in enumerate((("ROMANIA", "HAS NOT SAID", 1.5), ("RUSSIA", "DENIES TARGETING NEIGHBOURS", 3.0))):
        k = back(seg(lt, t0, t0 + 0.45)); a = clamp(seg(lt, t0, t0 + 0.3))
        if a <= 0: continue
        c.save(); c.translate(540, 520 + i * 220); c.scale(max(k, 0.02), max(k, 0.02))
        glass(c, -400, -85, 800, 170, a, ORANGE if i == 0 else STEEL)
        text(c, who, 0, 0, 62, ICE, a, GH); text(c, what, 0, 52, 30, ICE if i else ORANGE, a, BODY, True, track=2)
        c.restore()


def s6(c, lt, d, g):
    space(c, g)
    G = cam(ROM, (15, 30, 520), seg(lt, 0, d + 0.9)); orbit(c, G, g, 0.2 * seg(lt, 1, 2)); earth(c, G, g, {"ROU": ORANGE}, 0.85)
    k = back(seg(lt, 0.2, 0.7)); a = clamp(seg(lt, 0.2, 0.5))
    c.save(); c.translate(540, 1110); c.scale(max(k, 0.02), max(k, 0.02)); pill(c, "SAVE + SHARE", 0, 0, a); c.restore()
    text(c, "SEND IT TO A FRIEND WHO FOLLOWS THE WAR", 540, 1215, 28, ICE, a, BODY, True, track=2)


def sfx(starts, durs):
    fx = [(s - 0.2, "whoosh", -24) for s in starts[1:]]
    fx.append((starts[2] + 0.9, "crack", -26))
    return fx


EP = {"voice": "wd_sulina_en", "lines": LINES, "tempo": 1.1, "lead": 0.2, "gap": 0.25, "tail": 0.9, "cap": CAP_STYLE,
      "scenes": [s0, s1, s2, s3, s4, s5, s6], "music": "m01_tense_cinematic.mp3", "music_vol": 0.15, "sfx": sfx,
      "keys": ("drones", "three", "romania", "nato", "sulina", "danube", "ukraine", "fire", "turkey", "f16", "seven", "russian", "grain", "ten", "october", "russia", "denies")}

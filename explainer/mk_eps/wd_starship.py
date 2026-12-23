"""World Decoded (GLOBE look): SpaceX catches BOTH halves of Starship for the first time (Flight 16, 21 to 22 Dec 2026).
Sources published 23 Dec 2026: The Next Web ("SpaceX catches both Starship stages on one flight for the first time", 10:45 GMT),
Aerospace Global News ("SpaceX makes history with first double Starship catch", 12:24 UTC). Also: Universe Today 22 Dec,
Teslarati 22 Dec, Gulf News 22 Dec, Anadolu Morning Briefing 23 Dec.
Facts used (both 23 Dec sources): launched Monday 21 Dec from Starbase, Texas; Super Heavy booster caught by the tower's arms minutes
after liftoff (about six minutes); Ship 43 stayed in orbit about 22.5 hours, 14 orbits; 24 Starlink V3 satellites released; fired one
Raptor engine to leave orbit, crossed (northern) Mexico; caught by the tower on Tuesday 22 Dec about 19:45 UTC; first time an orbital
launch vehicle fully recovered; Musk: both will be reflown; a version of Starship is NASA's Artemis Moon lander."""
import math, random
from mk import *
from wdg import *
from mk_eps.wd_crimeabridge import topfade, hl as _hl, pop, label_at


def hl(c, l1, l2, col2, t): _hl(c, l1, l2, col2, t, y=340)


LINES = ["A rocket flew to space, and both halves came back and got caught by a tower. That's never happened before.",
         "On Monday, SpaceX launched its giant Starship rocket from Texas.",
         "Minutes later, the bottom half, the booster, flew back... and two giant arms on the tower caught it.",
         "The top half, the ship, stayed in orbit, circling Earth 14 times, and dropped off 24 Starlink internet satellites.",
         "On Tuesday, it fired one engine to come down, crossed Mexico... and the same tower caught it too.",
         "Most rockets are thrown away after one flight. Catching both halves means they can fly again.",
         "Reusing rockets is how launches get cheaper... and a version of Starship is meant to land astronauts on the Moon.",
         "Save this, and send it to someone who loves space."]

TX = (-97.16, 25.99)          # Starbase, Boca Chica, Texas
FAR = (-40, 18, 470, 540, 880)
USA = (-97, 33, 1050, 540, 1000)
REG = (-104, 21, 1500, 540, 980)
STEELC, STEELD, STEELH = hexc("#C9D2DC"), hexc("#7D8894"), hexc("#F4F8FC")
FIRE, FIRE2 = hexc("#FFB347"), hexc("#FFE08A")


# ---------------- props ----------------
def _hull(c, x, top, w, h, a, nose=False):
    gr = cairo.LinearGradient(x - w / 2, 0, x + w / 2, 0)
    gr.add_color_stop_rgba(0, *STEELD, a); gr.add_color_stop_rgba(0.35, *STEELH, a); gr.add_color_stop_rgba(1, *STEELD, a)
    if nose:
        c.move_to(x - w / 2, top + h); c.line_to(x - w / 2, top + w * 0.9)
        c.curve_to(x - w / 2, top + w * 0.2, x - w * 0.1, top, x, top)
        c.curve_to(x + w * 0.1, top, x + w / 2, top + w * 0.2, x + w / 2, top + w * 0.9)
        c.line_to(x + w / 2, top + h); c.close_path()
    else:
        c.rectangle(x - w / 2, top, w, h)
    c.set_source(gr); c.fill()
    c.set_source_rgba(*STEELD, 0.6 * a); c.set_line_width(1.5)
    for k in range(1, 6):
        yy = top + h * k / 6
        if nose and yy < top + w: continue
        c.move_to(x - w / 2, yy); c.line_to(x + w / 2, yy); c.stroke()


def ship(c, x, y, s, a, flame=0.0, g=0.0, glowk=0.0):
    """Starship upper stage, bottom of the engines at (x, y)"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    if glowk > 0: glow(c, 0, -60, 170, ORANGE, 0.7 * glowk * a)
    if flame > 0: _flame(c, 0, 0, 150 * flame, 26, g, a)
    _hull(c, 0, -260, 56, 250, a, nose=True)
    c.set_source_rgba(*hexc("#2A3138"), a)   # flaps
    for sx in (-1, 1):
        c.move_to(sx * 28, -205); c.line_to(sx * 44, -190); c.line_to(sx * 44, -165); c.line_to(sx * 28, -170); c.close_path(); c.fill()
        c.move_to(sx * 28, -60); c.line_to(sx * 50, -40); c.line_to(sx * 50, -12); c.line_to(sx * 28, -16); c.close_path(); c.fill()
    c.rectangle(-22, -10, 44, 10); c.fill()
    c.restore()


def booster(c, x, y, s, a, flame=0.0, g=0.0):
    """Super Heavy booster, bottom of the engines at (x, y)"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    if flame > 0: _flame(c, 0, 0, 220 * flame, 34, g, a)
    _hull(c, 0, -360, 58, 350, a)
    c.set_source_rgba(*hexc("#2A3138"), a)
    for sx in (-1, 1):    # grid fins
        c.rectangle(sx * 29 - (22 if sx < 0 else 0), -345, 22, 26); c.fill()
    c.rectangle(-26, -10, 52, 10); c.fill()
    c.restore()


def _flame(c, x, y, L, w, g, a):
    fl = 1 + 0.12 * math.sin(g * 40) + 0.08 * math.sin(g * 23)
    glow(c, x, y + L * 0.3, L * 0.9, FIRE, 0.55 * a)
    for ww, col, al, ll in ((w, FIRE, 0.85, 1.0), (w * 0.55, FIRE2, 1.0, 0.6)):
        c.move_to(x - ww, y); c.curve_to(x - ww, y + L * ll * 0.4 * fl, x - 4, y + L * ll * fl, x, y + L * ll * fl)
        c.curve_to(x + 4, y + L * ll * fl, x + ww, y + L * ll * 0.4 * fl, x + ww, y); c.close_path()
        c.set_source_rgba(*col, al * a); c.fill()


def tower(c, x, base, a, arm_y, close=0.0, held=None):
    """launch tower: lattice, with two catch arms ('chopsticks') at arm_y. close 0 = open, 1 = closed."""
    if a <= 0: return
    TH = 640; top = base - TH
    c.rectangle(x - 36, top, 72, TH); c.set_source_rgba(*hexc("#1B2430"), a); c.fill()
    c.set_source_rgba(*STEELC, 0.55 * a); c.set_line_width(2)
    for k in range(0, TH - 40, 48):
        c.move_to(x - 36, top + k); c.line_to(x + 36, top + k + 48); c.move_to(x + 36, top + k); c.line_to(x - 36, top + k + 48)
    c.stroke()
    c.set_source_rgba(*STEELC, 0.9 * a); c.set_line_width(4); c.rectangle(x - 36, top, 72, TH); c.stroke()
    glow(c, x, top, 30, hexc("#FF4040"), 0.8 * a * (0.5 + 0.5 * math.sin(base + 6 * (arm_y or 0))))   # red light
    # carriage + two arms
    c.rectangle(x - 44, arm_y - 18, 88, 36); c.set_source_rgba(*hexc("#2E3A48"), a); c.fill()
    ang = lerp(0.2, 0.03, ease(close))
    for sgn in (-1, 1):
        c.save(); c.translate(x - 40, arm_y + sgn * 10); c.rotate(sgn * ang)
        c.rectangle(-280, -8, 280, 16); c.set_source_rgba(*STEELC, a); c.fill()
        c.set_source_rgba(*ORANGE, a); c.rectangle(-280, -8, 18, 16); c.fill()
        c.restore()
    # ground + pad
    c.rectangle(x - 400, base, 540, 16); c.set_source_rgba(*hexc("#2E3A48"), a); c.fill()


def smoke(c, x, y, lt, a, seed=3):
    rr = random.Random(seed)
    for k in range(16):
        u = (lt * 0.5 + rr.random()) % 1
        dx = rr.uniform(-1, 1) * 260 * u; r = 40 + 90 * u
        c.new_sub_path(); c.arc(x + dx, y - 20 * u, r, 0, 6.2832); c.set_source_rgba(*STEELC, 0.32 * (1 - u) * a); c.fill()


def counter(c, x, y, label, v, a, col=ORANGE, w=300):
    glass(c, x - w / 2, y - 80, w, 160, a, col)
    text(c, str(v), x, y + 24, 86, col, a, GH)
    text(c, label, x, y + 62, 24, ICE, 0.85 * a, BODY, True, track=3)


def moon(c, x, y, r, a):
    if a <= 0: return
    glow(c, x, y, r * 1.6, ICE, 0.25 * a)
    gr = cairo.RadialGradient(x - r * 0.3, y - r * 0.3, r * 0.1, x, y, r)
    gr.add_color_stop_rgba(0, *hexc("#F2F2EE"), a); gr.add_color_stop_rgba(1, *hexc("#8E9196"), a)
    c.new_sub_path(); c.arc(x, y, r, 0, 6.2832); c.set_source(gr); c.fill()
    for dx, dy, rr in ((-0.3, -0.2, 0.18), (0.25, 0.15, 0.22), (-0.05, 0.4, 0.12), (0.35, -0.35, 0.1)):
        c.new_sub_path(); c.arc(x + dx * r, y + dy * r, rr * r, 0, 6.2832); c.set_source_rgba(*hexc("#7A7D82"), 0.55 * a); c.fill()


def orbit_ring(c, G, a, tilt=-0.35, k=1.28):
    c.save(); c.translate(G.cx, G.cy); c.rotate(tilt); c.scale(1, 0.28); c.new_sub_path(); c.arc(0, 0, G.R * k, 0, 6.2832); c.restore()
    c.set_source_rgba(*ORANGE, 0.75 * a); c.set_line_width(3); c.set_dash([12, 10]); c.stroke(); c.set_dash([])


def orbit_pt(G, ang, tilt=-0.35, k=1.28):
    x, y = G.R * k * math.cos(ang), G.R * k * 0.28 * math.sin(ang)
    return G.cx + x * math.cos(tilt) - y * math.sin(tilt), G.cy + x * math.sin(tilt) + y * math.cos(tilt), math.sin(ang)


def badge(c, s, x, y, a, col=ORANGE):
    rrect(c, x - 150, y - 30, 300, 60, 30); c.set_source_rgba(*col, a); c.fill(); text(c, s, x, y + 11, 28, SPACE, a, GH)


# ---------------- scenes ----------------
def s0(c, lt, d, g):
    space(c, g)
    G = cam(FAR, USA, seg(lt, 0.0, 3.0))
    orbit(c, G, g, 0.22 * (1 - seg(lt, 2.0, 3.0)))
    earth(c, G, g, {"USA": ORANGE}, 1)
    pin(c, G, *TX, "STARBASE, TEXAS", g, eout(seg(lt, 2.6, 3.0)), side=-1, dy=-150)
    # both halves rise from Texas and come back down
    x, y, z = G.p(*TX)
    if z > 0:
        u = (lt * 0.42 + 0.15) % 1; up = math.sin(math.pi * u); sc = 0.3 + 0.2 * seg(lt, 0, 3.0)
        by = max(600, y - 20 - 200 * up); sy = max(600, y - 20 - 300 * up)
        booster(c, x - 30, by, sc, 1, 0.8, g)
        ship(c, x + 30, sy, sc, 1, 0.7, g)
    topfade(c, 520)
    hl(c, "BOTH HALVES", "CAUGHT", ORANGE, lt + 0.7)
    pop(c, 540, 1120, lt, 3.4, lambda a: stat(c, 0, 0, "A WORLD FIRST", "NEVER DONE BEFORE", a, size=72, w=620, h=170))


def s1(c, lt, d, g):
    space(c, g); horizon(c, g, 0.55, -97 + lt, -40)
    rise = eout(seg(lt, 0.6, d)) ** 1.6
    smoke(c, 280, 1190, lt, clamp(seg(lt, 0.3, 0.8)))
    tower(c, 640, 1190, 1, 700, 0.0)
    shk = 3 * math.sin(g * 50) * (1 - rise)
    booster(c, 280 + shk, 1170 - 900 * rise, 1.0, 1, clamp(seg(lt, 0.2, 0.6)) * 1.2, g)
    ship(c, 280 + shk, 1170 - 360 - 900 * rise, 1.0, 1)
    topfade(c, 470)
    hl(c, "STARSHIP", "LAUNCHED MONDAY", ORANGE, lt)
    pop(c, 785, 1080, lt, 1.0, lambda a: badge(c, "TEXAS", 0, 0, a))


def s2(c, lt, d, g):
    space(c, g); horizon(c, g, 0.55, -96 + lt, -40)
    arm_y = 700
    dn = eout(seg(lt, 0.0, 2.6))
    by = lerp(480, arm_y + 230, dn)
    close = seg(lt, 2.5, 3.1)
    tower(c, 640, 1190, 1, arm_y, close)
    booster(c, 380, by, 1.0, 1, 0.9 * (1 - seg(lt, 2.6, 3.0)), g)
    if lt > 3.0:
        k = eout(seg(lt, 3.0, 3.4)); glow(c, 380, arm_y, 160 * k, ORANGE, 0.5 * (1 - seg(lt, 3.4, 4.2)))
    topfade(c, 470)
    hl(c, "THE BOOSTER", "CAUGHT BY THE TOWER", ORANGE, lt)
    pop(c, 220, 1060, lt, 0.8, lambda a: badge(c, "BOTTOM HALF", 0, 0, a, ICE))
    pop(c, 820, 560, lt, 3.1, lambda a: badge(c, "CAUGHT!", 0, 0, a))


def s3(c, lt, d, g):
    space(c, g)
    G = cam((-97, 26, 700, 540, 860), (-80, 15, 330, 540, 800), seg(lt, 0, 1.2))
    a_r = clamp(seg(lt, 0.6, 1.2))
    # back half of the ring, earth, front half
    earth(c, G, g, {"USA": ORANGE}, 1)
    if a_r > 0: orbit_ring(c, G, a_r)
    n = clamp(seg(lt, 1.2, d - 0.3)); orb = 14 * n
    ang = orb * 2 * math.pi + 1.2
    x, y, zz = orbit_pt(G, ang)
    if a_r > 0: ship(c, x, y + 30, 0.32, a_r, 0, g, 0.6)
    # satellites peel away in a trail
    nsat = int(24 * clamp(seg(lt, 2.6, d - 0.6)))
    for k in range(nsat):
        sa = 1.2 + k * 0.26; sx, sy, _ = orbit_pt(G, sa, k=1.38 + 0.02 * (k % 3))
        if sx > 925 or sx < 60: continue
        c.rectangle(sx - 7, sy - 3, 14, 6); c.set_source_rgba(*SKY, 0.95); c.fill()
        c.rectangle(sx - 16, sy - 1, 32, 2); c.fill()
    topfade(c, 470)
    hl(c, "THE SHIP", "14 TIMES AROUND EARTH", ORANGE, lt)
    pop(c, 330, 1110, lt, 1.4, lambda a: counter(c, 0, 0, "ORBITS", max(1, int(math.ceil(orb))) if orb > 0 else 1, a))
    pop(c, 750, 1110, lt, 2.7, lambda a: counter(c, 0, 0, "SATELLITES", nsat, a, SKY))


def s4(c, lt, d, g):
    space(c, g)
    if lt < 3.0:
        G = cam((-115, 20, 1200, 540, 900), REG, seg(lt, 0, 2.8))
        earth(c, G, g, {"MEX": ORANGE}, 1, lift=8)
        great_arc(c, G, (-135, 17), TX, seg(lt, 0.3, 2.4), 1, FIRE)
        # glowing ship at the head of the streak
        u = seg(lt, 0.3, 2.4)
        if 0 < u < 1:
            lo, la = lerp(-135, TX[0], u), lerp(17, TX[1], u)
            x, y, z = G.p(lo, la)
            if z > 0: glow(c, x, y, 90, ORANGE, 0.9); c.new_sub_path(); c.arc(x, y, 12, 0, 6.2832); c.set_source_rgba(*FIRE2, 1); c.fill()
        label_at(c, G, -103, 24, "MEXICO", eout(seg(lt, 0.8, 1.2)), ICE, 36)
        pin(c, G, *TX, "STARBASE", g, eout(seg(lt, 1.8, 2.2)), side=1, dy=-140)
        topfade(c, 520)
        hl(c, "TUESDAY", "COMING HOME", ORANGE, lt)
        pop(c, 540, 1120, lt, 1.0, lambda a: stat(c, 0, 0, "1 ENGINE FIRED", "TO LEAVE ORBIT", a, size=62, w=600, h=170))
        return
    t = lt - 3.0
    horizon(c, g, 0.55, -96 + t, -40)
    arm_y = 700
    dn = eout(seg(t, 0.0, 1.4))
    tower(c, 640, 1190, 1, arm_y, seg(t, 1.3, 1.8))
    ship(c, 380, lerp(330, arm_y + 200, dn), 1.0, 1, 0.8 * (1 - seg(t, 1.3, 1.7)), g)
    if t > 1.7: glow(c, 380, arm_y, 150, ORANGE, 0.5 * (1 - seg(t, 2.0, 2.8)))
    topfade(c, 470)
    hl(c, "THE SHIP", "CAUGHT TOO", ORANGE, lt - 3.0)
    pop(c, 820, 560, lt, 4.8, lambda a: badge(c, "2 FOR 2", 0, 0, a))


def s5(c, lt, d, g):
    space(c, g); horizon(c, g, 0.55, -60 + lt, -40)
    topfade(c, 470)
    hl(c, "MOST ROCKETS", "USED ONCE", ORANGE, lt)
    ka = clamp(seg(lt, 0.2, 0.5)); kb = clamp(seg(lt, 2.4, 2.8))
    # left: old rocket falls into the sea, crossed out
    glass(c, 70, 560, 440, 640, ka, STEEL)
    text(c, "OLD WAY", 290, 630, 34, ICE, ka, GH)
    fall = eout(seg(lt, 0.4, 2.0))
    c.save(); c.rectangle(70, 560, 440, 640); c.clip()
    c.save(); c.translate(290, lerp(900, 1180, fall)); c.rotate(0.9 * fall)
    booster(c, 0, 120, 0.6, ka)
    c.restore()
    c.rectangle(70, 1080, 440, 120); c.set_source_rgba(*hexc("#16406E"), 0.9 * ka); c.fill()
    c.restore()
    if lt > 1.6:
        k = eout(seg(lt, 1.6, 2.0)); c.set_source_rgba(*hexc("#FF4A4A"), k); c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(190, 760); c.line_to(190 + 200 * k, 760 + 200 * k); c.move_to(390, 760); c.line_to(390 - 200 * k, 760 + 200 * k); c.stroke()
    text(c, "THROWN AWAY", 290, 1170, 30, ICE, ka, GH)
    # right: caught, loop arrow, flies again
    glass(c, 570, 560, 440 - 70, 640, kb)
    text(c, "STARSHIP", 755, 630, 34, ORANGE, kb, GH)
    if kb > 0:
        hop = math.sin(g * 2.2) * 60
        booster(c, 755, 1080 - abs(hop), 0.6, kb, 0.6 * (abs(hop) > 10), g)
        ang = g * 2.5
        c.set_source_rgba(*ORANGE, kb); c.set_line_width(8); c.new_sub_path(); c.arc(755, 860, 150, ang, ang + 4.6); c.stroke()
        ex, ey = 755 + 150 * math.cos(ang + 4.6), 860 + 150 * math.sin(ang + 4.6)
        glow(c, ex, ey, 40, ORANGE, 0.9 * kb)
    text(c, "FLIES AGAIN", 755, 1170, 30, ICE, kb, GH)


def s6(c, lt, d, g):
    space(c, g)
    G = cam((-97, 26, 520, 540, 900), (-97, 26, 420, 380, 1050), seg(lt, 0, 1.5))
    earth(c, G, g, {"USA": ORANGE}, 1)
    mk_ = clamp(seg(lt, 2.0, 2.6)); moon(c, 820, 560, 80, mk_)
    if lt > 2.3:
        u = eout(seg(lt, 2.3, d - 0.4))
        x0, y0 = G.cx + G.R * 0.5, G.cy - G.R * 0.75; x1, y1 = 760, 610
        cxp, cyp = 760, 960
        c.set_source_rgba(*ORANGE, 0.9); c.set_line_width(5); c.set_dash([14, 10])
        pts = [((1 - t) ** 2 * x0 + 2 * (1 - t) * t * cxp + t * t * x1, (1 - t) ** 2 * y0 + 2 * (1 - t) * t * cyp + t * t * y1) for t in [i / 40 * u for i in range(41)]]
        for i, (px, py) in enumerate(pts): (c.move_to if i == 0 else c.line_to)(px, py)
        c.stroke(); c.set_dash([])
        px, py = pts[-1]; ship(c, px, py + 30, 0.28, 1, 0.6, g)
    topfade(c, 470)
    hl(c, "CHEAPER LAUNCHES", "NEXT STOP: THE MOON", ORANGE, lt)
    pop(c, 540, 1130, lt, 0.4, lambda a: stat(c, 0, 0, "REUSE = SAVINGS", "FLY, LAND, FLY AGAIN", a, size=62, w=600, h=170))


def s7(c, lt, d, g):
    space(c, g)
    G = cam(USA, (-75, 18, 380, 520, 840), seg(lt, 0, 2.4)); orbit(c, G, g, 0.25 * seg(lt, 1.2, 2.2))
    earth(c, G, g, {"USA": ORANGE}, 1, dim=.85)
    a_r = seg(lt, 0.6, 1.4); orbit_ring(c, G, a_r, k=1.08)
    x, y, _ = orbit_pt(G, g * 1.6, k=1.08); ship(c, x, y + 25, 0.3, a_r, 0, g, 0.6)
    topfade(c, 520)
    hl(c, "ROCKETS", "THAT COME BACK", ORANGE, lt)
    pop(c, 540, 1110, lt, 1.2, lambda a: pill(c, "SAVE + SHARE", 0, 0, a))
    text(c, "SEND IT TO SOMEONE", 540, 1215, 28, ICE, clamp(seg(lt, 1.6, 1.9)), BODY, True, track=2)
    text(c, "WHO LOVES SPACE", 540, 1255, 28, ICE, clamp(seg(lt, 1.6, 1.9)), BODY, True, track=2)


def sfx(starts, durs):
    fx = [(s - 0.2, "whoosh", -24) for s in starts[1:]]
    fx += [(starts[0] + 3.4, "stomp", -30), (starts[2] + 3.0, "crash", -30), (starts[4] + 4.7, "crash", -30),
           (starts[5] + 1.6, "crack", -30), (starts[7] + 1.2, "chest", -28)]
    return fx


EP = {"voice": "wd_starship_en", "lines": LINES, "tempo": 1.08, "lead": 0.2, "gap": 0.2, "tail": 0.9, "cap": CAP_STYLE,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m01_tense_cinematic.mp3", "music_vol": 0.15, "sfx": sfx,
      "keys": ("rocket", "space", "both", "halves", "caught", "tower", "spacex", "starship", "texas", "booster", "arms", "ship", "orbit",
               "earth", "starlink", "satellites", "engine", "mexico", "thrown", "away", "again", "cheaper", "moon", "save")}

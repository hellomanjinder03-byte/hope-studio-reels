"""World Decoded (GLOBE look): Poland tells people to fill their cars and keep cash at home over Christmas after a wave of cyberattacks.
Sources published 24 Dec 2026: Taipei Times "World News Quick Take" (Poland item), Pollar ("Poland urges fuel and cash reserves amid
cyberattack wave", 03:54 UTC), Shelter ("Ahead of the holidays, Poles were urged to stock up on cash and fuel", 06:55). Background 23 Dec:
UNITED24 Media and BSC News (both citing Bloomberg), Notes from Poland 18 Dec.
Facts used (each in at least two of the 24 Dec sources): deputy energy minister Piotr Maslowski on RMF radio (Tue 22 Dec) urged people to fill
their cars and keep some cash at home over Christmas and New Year; hacks last week hit Orlen, Poland's largest fuel / energy company, and left
gas stations unable to operate (Taipei Times, Shelter; Pollar: card payments suspended at some); about 900 cyber incidents a day in December
(Pollar, Shelter); attacks on financial institutions in November and early December exceeded the previous two years combined (Pollar, Shelter);
attackers increasingly use AI (all three); officials say Kremlin / Russia linked groups target Poland but nobody has been formally blamed and
investigations go on (Taipei Times, Shelter, Pollar)."""
import math, random
from mk import *
from wdg import *
from mk_eps.wd_crimeabridge import topfade, hl as _hl, pop, label_at
from mk_eps.wd_starship import counter, badge


def hl(c, l1, l2, col2, t): _hl(c, l1, l2, col2, t, y=340)


LINES = ["Poland just told its people: fill up your car, and keep some cash at home this Christmas.",
         "Last week, hackers hit Orlen, Poland's biggest fuel company... and some of its petrol stations stopped working.",
         "Poland now records about 900 cyber incidents... every single day.",
         "That means digital attacks, like fake emails that steal passwords, or ransomware, which locks files until you pay.",
         "Since November, banks have faced more attacks than in the two years before... and hackers now use AI.",
         "Officials say groups linked to Russia's government target Poland... but nobody has been officially blamed.",
         "So the advice is simple: a full tank, and some cash, in case cards or pumps stop.",
         "Save this, and send it to a friend who never carries cash."]

WAW = (21.01, 52.23)          # Warsaw
PLOCK = (19.70, 52.55)        # Orlen's main refinery
MOW = (37.6, 55.75)
FAR = (-25, 30, 470, 540, 880)
POL = (19.5, 52.0, 2300, 540, 900)
POL2 = (19.5, 52.0, 2600, 540, 920)
REG = (28, 53, 1250, 540, 900)
RED_ = hexc("#FF4A4A"); CASHG = hexc("#BFD8C8"); DARKP = hexc("#1B2430")


# ---------------- props ----------------
def pump(c, x, y, s, a, screen="", blink=0.0, g=0.0):
    """fuel pump, base at (x, y)"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -70, -300, 140, 300, 14); c.set_source_rgba(*hexc("#D9E1EA"), a); c.fill()
    rrect(c, -70, -300, 140, 40, 14); c.set_source_rgba(*ORANGE, a); c.fill()
    rrect(c, -50, -240, 100, 70, 8); c.set_source_rgba(*SPACE, a); c.fill()
    if screen:
        on = 1 if blink <= 0 else (0.35 + 0.65 * (math.sin(g * 9) > 0))
        text(c, screen, 0, -195, 26 if len(screen) > 4 else 34, RED_ if blink > 0 else ICE, a * on, GH)
    c.set_source_rgba(*DARKP, a); c.rectangle(70, -220, 16, 12); c.fill()
    c.set_line_width(7); c.move_to(86, -214); c.curve_to(130, -200, 120, -80, 96, -40); c.stroke()
    rrect(c, 84, -60, 26, 44, 6); c.fill()
    c.restore()


def station(c, x, y, a, err=0.0, g=0.0):
    """petrol station: canopy + two pumps, base line at y"""
    if a <= 0: return
    glow(c, x, y - 260, 420, SKY, 0.12 * a)
    rrect(c, x - 330, y - 470, 660, 56, 10); c.set_source_rgba(*hexc("#E8EEF4"), a); c.fill()
    c.set_source_rgba(*ORANGE, a); c.rectangle(x - 330, y - 424, 660, 10); c.fill()
    c.set_source_rgba(*hexc("#9AA6B4"), a)
    for dx in (-260, 260): c.rectangle(x + dx - 9, y - 414, 18, 414); c.fill()
    # downlights flicker when hacked
    for k, dx in enumerate((-180, 0, 180)):
        fl = 1 - err * (0.7 * (math.sin(g * 13 + k * 2) > 0.2))
        glow(c, x + dx, y - 400, 140, ICE, 0.25 * a * fl)
    pump(c, x - 120, y, 0.9, a, "ERROR" if err > 0 else "42.0", err, g)
    pump(c, x + 120, y, 0.9, a, "ERROR" if err > 0 else "18.5", err, g + 0.4)
    c.rectangle(x - 400, y, 800, 12); c.set_source_rgba(*hexc("#2E3A48"), a); c.fill()


def hacker_code(c, x, y, w, h, lt, a):
    """falling glyph rain inside a box, orange"""
    if a <= 0: return
    rr = random.Random(7); font(c, BODY, 22, True)
    c.save(); c.rectangle(x, y, w, h); c.clip()
    for col in range(int(w // 26)):
        sp = rr.uniform(120, 260); off = rr.uniform(0, h)
        for k in range(8):
            yy = y + (off + lt * sp + k * 28) % (h + 60) - 30
            c.set_source_rgba(*ORANGE, a * (0.15 + 0.1 * k)); c.move_to(x + col * 26, yy); c.show_text(rr.choice("01X#<>/"))
    c.restore()


def envelope(c, x, y, s, a):
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -110, -70, 220, 140, 10); c.set_source_rgba(*hexc("#EDF2F8"), a); c.fill()
    c.set_source_rgba(*STEEL, a); c.set_line_width(4); c.move_to(-110, -70); c.line_to(0, 10); c.line_to(110, -70); c.stroke()
    c.restore()


def hook(c, x, y, s, a):
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(*ORANGE, a); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(0, -160); c.line_to(0, 20); c.arc_negative(-30, 20, 30, 0, math.pi * 0.95); c.stroke()
    c.restore()


def padlock(c, x, y, s, a, shut=1.0):
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(*ICE, a); c.set_line_width(16)
    lift = 40 * (1 - ease(shut))
    c.new_sub_path(); c.arc(0, -40 - lift, 48, math.pi, 0); c.line_to(48, -lift); c.move_to(-48, -lift); c.line_to(-48, -40 - lift); c.stroke()
    rrect(c, -72, -20, 144, 110, 14); c.set_source_rgba(*ORANGE, a); c.fill()
    c.arc(0, 25, 12, 0, 6.2832); c.set_source_rgba(*SPACE, a); c.fill(); c.rectangle(-5, 25, 10, 30); c.fill()
    c.restore()


def folder(c, x, y, s, a):
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -120, -90, 100, 30, 8); c.set_source_rgba(*hexc("#8EC5FF"), a); c.fill()
    rrect(c, -120, -70, 240, 160, 12); c.fill()
    c.restore()


def bank(c, x, y, s, a, g, hit=0.0):
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    glow(c, 0, -150, 300, SKY, 0.15 * a)
    c.set_source_rgba(*ICE, a)
    c.move_to(-200, -230); c.line_to(0, -330); c.line_to(200, -230); c.close_path(); c.fill()
    for i in range(5): c.rectangle(-170 + i * 80, -210, 30, 190); c.fill()
    rrect(c, -220, -20, 440, 26, 4); c.fill()
    c.restore()


def shield(c, x, y, r, a, g, hits=0.0):
    if a <= 0: return
    c.save(); c.translate(x, y)
    c.move_to(0, -r); c.curve_to(r * 0.7, -r * 0.8, r, -r * 0.7, r, -r * 0.5); c.curve_to(r, r * 0.3, r * 0.4, r * 0.8, 0, r)
    c.curve_to(-r * 0.4, r * 0.8, -r, r * 0.3, -r, -r * 0.5); c.curve_to(-r, -r * 0.7, -r * 0.7, -r * 0.8, 0, -r); c.close_path()
    c.set_source_rgba(*SKY, 0.18 * a); c.fill_preserve(); c.set_source_rgba(*SKY, 0.8 * a); c.set_line_width(5); c.stroke()
    c.restore()


def bolt_in(c, x0, y0, x1, y1, u, a, col=ORANGE):
    """a short glowing streak travelling from (x0,y0) to (x1,y1), u in 0..1"""
    if a <= 0 or u <= 0 or u >= 1: return
    xa, ya = lerp(x0, x1, max(0, u - 0.18)), lerp(y0, y1, max(0, u - 0.18)); xb, yb = lerp(x0, x1, u), lerp(y0, y1, u)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for w_, al in ((12, 0.25), (4, 1.0)):
        c.set_source_rgba(*col, al * a); c.set_line_width(w_); c.move_to(xa, ya); c.line_to(xb, yb); c.stroke()
    glow(c, xb, yb, 26, col, 0.8 * a)


def bill(c, x, y, rot, s, a):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rrect(c, -90, -45, 180, 90, 8); c.set_source_rgba(*CASHG, a); c.fill()
    c.set_source_rgba(*hexc("#5C7A68"), a); c.set_line_width(3); rrect(c, -78, -34, 156, 68, 6); c.stroke()
    c.arc(0, 0, 20, 0, 6.2832); c.stroke()
    c.restore()


def cash_stack(c, x, y, s, a, n=5):
    if a <= 0: return
    for k in range(n): bill(c, x + 3 * math.sin(k * 1.7), y - k * 16, 0.04 * math.sin(k * 2.1), s, a)


def card(c, x, y, s, a, cross=0.0):
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -130, -82, 260, 164, 16); c.set_source_rgba(*hexc("#3A4A60"), a); c.fill()
    c.set_source_rgba(*ORANGE, a); rrect(c, -100, -40, 50, 38, 6); c.fill()
    c.set_source_rgba(*ICE, 0.6 * a); c.rectangle(-100, 30, 200, 10); c.fill()
    if cross > 0:
        k = eout(cross); c.set_source_rgba(*RED_, a); c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(-110, -90); c.line_to(-110 + 220 * k, -90 + 180 * k); c.move_to(110, -90); c.line_to(110 - 220 * k, -90 + 180 * k); c.stroke()
    c.restore()


def gauge(c, x, y, r, v, a):
    """fuel gauge, v 0 (E) .. 1 (F)"""
    if a <= 0: return
    glass(c, x - r - 30, y - r - 40, 2 * r + 60, r + 110, a)
    c.set_line_width(10); c.set_source_rgba(*STEEL, a); c.new_sub_path(); c.arc(x, y + 30, r, math.pi, 2 * math.pi); c.stroke()
    c.set_source_rgba(*ORANGE, a); c.new_sub_path(); c.arc(x, y + 30, r, math.pi, math.pi + math.pi * v); c.stroke()
    text(c, "E", x - r + 4, y + 70, 30, ICE, a, GH); text(c, "F", x + r - 4, y + 70, 30, ICE, a, GH)
    ang = math.pi + math.pi * v
    c.set_source_rgba(*ICE, a); c.set_line_width(7); c.move_to(x, y + 30); c.line_to(x + (r - 26) * math.cos(ang), y + 30 + (r - 26) * math.sin(ang)); c.stroke()
    c.arc(x, y + 30, 12, 0, 6.2832); c.fill()


def sparks_on(c, G, lt, a, n=14, seed=5, target=(19.5, 52.0), rate=1.0):
    """incoming cyber hits: streaks fly into the target country from all sides"""
    if a <= 0: return
    rr = random.Random(seed); tx, ty, _ = G.p(*target)
    for k in range(n):
        ang = rr.uniform(0, 6.2832); dist = rr.uniform(360, 620); ph = rr.random(); sp = rr.uniform(0.7, 1.2) * rate
        u = (lt * sp * 0.8 + ph) % 1
        jx, jy = rr.uniform(-110, 110), rr.uniform(-70, 70)
        bolt_in(c, tx + jx + dist * math.cos(ang), ty + jy + dist * math.sin(ang), tx + jx, ty + jy, u, a)
        if u > 0.93: glow(c, tx + jx, ty + jy, 50, ORANGE, a * (1 - (u - 0.93) / 0.07))


# ---------------- scenes ----------------
def s0(c, lt, d, g):
    space(c, g)
    G = cam(FAR, POL, seg(lt, 0.0, 3.0))
    orbit(c, G, g, 0.22 * (1 - seg(lt, 1.6, 2.6)))
    earth(c, G, g, {"POL": ORANGE}, 1)
    pin(c, G, *WAW, "WARSAW", g, eout(seg(lt, 2.4, 2.9)), side=1, dy=-150)
    topfade(c, 520)
    hl(c, "FILL YOUR TANK", "KEEP CASH AT HOME", ORANGE, lt + 0.7)
    pop(c, 330, 1110, lt, 1.4, lambda a: (glass(c, -170, -120, 340, 240, a), pump(c, -30, 95, 0.62, a, "FULL"),
                                          text(c, "FUEL", 80, 10, 40, ICE, a, GH)))
    pop(c, 750, 1110, lt, 2.0, lambda a: (glass(c, -170, -120, 340, 240, a), cash_stack(c, -40, 50, 0.6, a, 4 + int(min(3, lt * 2) % 4)),
                                          text(c, "CASH", 90, 10, 40, ICE, a, GH)))
    pop(c, 540, 590, lt, 3.4, lambda a: badge(c, "THIS CHRISTMAS", 0, 0, a, ICE))


def s1(c, lt, d, g):
    space(c, g); horizon(c, g, 0.55, 19 + lt, -38)
    err = seg(lt, 2.6, 3.0)
    hacker_code(c, 120, 520, 840, 640, lt, 0.5 * clamp(seg(lt, 0.4, 1.0)) * (1 - 0.6 * err))
    station(c, 540, 1180, clamp(seg(lt, 0.1, 0.5)), err, g)
    if err > 0:
        flash(c, lt, 2.7, RED_, 0.18)
    topfade(c, 470)
    hl(c, "HACKERS HIT", "POLAND'S FUEL GIANT", ORANGE, lt)
    pop(c, 540, 560, lt, 1.2, lambda a: badge(c, "ORLEN", 0, 0, a))
    pop(c, 540, 650, lt, 3.0, lambda a: (rrect(c, -230, -34, 460, 68, 34), c.set_source_rgba(*RED_, a), c.fill(),
                                         text(c, "STATIONS DOWN", 0, 12, 34, SPACE, a, GH)))


def s2(c, lt, d, g):
    space(c, g)
    G = cam(POL, POL2, seg(lt, 0, d))
    earth(c, G, g, {"POL": ORANGE}, 1)
    sparks_on(c, G, lt, clamp(seg(lt, 0.2, 0.6)), n=18, rate=1.4)
    topfade(c, 520)
    hl(c, "ABOUT 900", "EVERY SINGLE DAY", ORANGE, lt)
    v = int(900 * eout(seg(lt, 0.3, 2.4)))
    pop(c, 540, 1110, lt, 0.3, lambda a: (glass(c, -300, -100, 600, 200, a), text(c, f"{v}", 0, 24, 100, ORANGE, a, GH),
                                          text(c, "CYBER INCIDENTS A DAY", 0, 78, 26, ICE, 0.85 * a, BODY, True, track=3)))


def s3(c, lt, d, g):
    space(c, g); horizon(c, g, 0.5, 15 + lt, -38)
    topfade(c, 470)
    hl(c, "WHAT'S A", "CYBER INCIDENT?", ORANGE, lt)
    ka = clamp(seg(lt, 0.4, 0.8)); kb = clamp(seg(lt, 3.2, 3.6))
    # left: fake email, a hook pulls out the password
    glass(c, 70, 560, 440, 620, ka, STEEL)
    text(c, "FAKE EMAIL", 290, 615, 38, ICE, ka, GH)
    envelope(c, 290, 900, 1.25, ka)
    if ka > 0:
        up = eout(seg(lt, 1.2, 2.6))
        hook(c, 330, 800 - 60 * up, 0.6, ka)
        rrect(c, 200, 960 - 200 * up, 180, 54, 10); c.set_source_rgba(*ORANGE, ka); c.fill()
        text(c, "******", 290, 1000 - 200 * up, 34, SPACE, ka, GH)
        text(c, "STEALS PASSWORDS", 290, 1130, 26, ORANGE, ka * seg(lt, 1.8, 2.2), BODY, True, track=2)
    # right: ransomware, padlock snaps shut on the files
    glass(c, 570, 560, 370, 620, kb, STEEL)
    text(c, "RANSOMWARE", 755, 615, 34, ICE, kb, GH)
    if kb > 0:
        folder(c, 755, 930, 1.0, kb)
        padlock(c, 755, 860, 0.9, kb, seg(lt, 4.0, 4.6))
        if lt > 4.6:
            k = back(seg(lt, 4.6, 5.0)); c.save(); c.translate(755, 1080); c.scale(max(k, .02), max(k, .02)); badge(c, "PAY TO UNLOCK", 0, 0, 1); c.restore()


def s4(c, lt, d, g):
    space(c, g); horizon(c, g, 0.5, 22 + lt, -38)
    topfade(c, 470)
    hl(c, "BANKS", "UNDER ATTACK", ORANGE, lt)
    ka = clamp(seg(lt, 0.2, 0.6))
    bank(c, 300, 1000, 0.95, ka, g)
    shield(c, 300, 850, 250, ka * 0.9, g)
    rr = random.Random(9)
    for k in range(9):
        u = (lt * 0.9 + rr.random()) % 1; sx = rr.choice((-1, 1)) * rr.uniform(300, 500) + 300; sy = rr.uniform(560, 1150)
        bolt_in(c, sx, sy, 300 + (sx - 300) * 0.45, 850 + (sy - 850) * 0.45, u, ka * 0.8)
    # bars: two years before vs since November
    kb = clamp(seg(lt, 1.2, 1.6))
    glass(c, 600, 600, 340, 560, kb)
    h1 = 150 * eout(seg(lt, 1.4, 2.6)); h2 = 330 * eout(seg(lt, 1.4, 2.6))
    for x0, hh, col, lab1, lab2 in ((640, h1, STEEL, "2 YEARS", "BEFORE"), (790, h2, ORANGE, "SINCE", "NOV")):
        rrect(c, x0, 1040 - hh, 110, hh, 8); c.set_source_rgba(*col, kb); c.fill()
        text(c, lab1, x0 + 55, 1080, 24, ICE, kb, GH); text(c, lab2, x0 + 55, 1110, 24, ICE, kb, GH)
    pop(c, 770, 650, lt, 2.9, lambda a: text(c, "MORE", 0, 0, 40, ORANGE, a, GH))
    pop(c, 540, 1180, lt, d - 1.3, lambda a: badge(c, "+ AI TOOLS", 0, 0, a))


def s5(c, lt, d, g):
    space(c, g)
    G = cam(POL, REG, seg(lt, 0, 1.8))
    earth(c, G, g, {"POL": ORANGE, "RUS": hexc("#4A5566")}, 1, lift=6)
    label_at(c, G, 22, 51.3, "POLAND", eout(seg(lt, 0.8, 1.2)), SPACE, 34)
    label_at(c, G, 40, 57, "RUSSIA", eout(seg(lt, 1.0, 1.4)), ICE, 40)
    if lt > 1.4:
        great_arc(c, G, MOW, WAW, seg(lt, 1.4, 2.8), 0.9, ICE)
        x1, y1, _ = G.p(32, 55.5); pop(c, x1, y1 - 70, lt, 2.4, lambda a: text(c, "?", 0, 0, 90, ORANGE, a, GH))
    topfade(c, 520)
    hl(c, "WHO IS", "BEHIND IT?", ORANGE, lt)
    pop(c, 540, 1110, lt, 2.9, lambda a: stat(c, 0, 0, "NO ONE", "OFFICIALLY BLAMED YET", a, ICE, 560, 170, 72))


def s6(c, lt, d, g):
    space(c, g); horizon(c, g, 0.5, 19 + lt, -38)
    topfade(c, 470)
    hl(c, "THE ADVICE", "FULL TANK + CASH", ORANGE, lt)
    ka = clamp(seg(lt, 0.2, 0.5))
    gauge(c, 300, 760, 170, eout(seg(lt, 0.5, 1.8)) + 0.01 * math.sin(g * 6), ka)
    kb = clamp(seg(lt, 0.9, 1.3)); glass(c, 580, 600, 380, 330, kb)
    if kb > 0: cash_stack(c, 770, 840, 0.9, kb, 1 + int(5 * eout(seg(lt, 1.0, 2.2))))
    kc = clamp(seg(lt, 2.4, 2.8)); card(c, 540, 1100, 0.9, kc, seg(lt, 3.0, 3.5))
    pop(c, 540, 1225, lt, 3.4, lambda a: text(c, "IF CARDS STOP", 0, 0, 30, ICE, a, BODY, True, track=3))


def s7(c, lt, d, g):
    space(c, g)
    G = cam(POL2, (0, 35, 430, 540, 860), seg(lt, 0, 2.4)); orbit(c, G, g, 0.25 * seg(lt, 1.2, 2.2))
    earth(c, G, g, {"POL": ORANGE}, 1, dim=.85)
    sparks_on(c, G, lt, 0.6 * (1 - seg(lt, 0.5, 2.0)), n=10)
    topfade(c, 520)
    hl(c, "CASH IS", "THE BACKUP", ORANGE, lt)
    pop(c, 540, 1060, lt, 1.0, lambda a: pill(c, "SAVE + SHARE", 0, 0, a))
    text(c, "SEND IT TO A FRIEND", 540, 1170, 28, ICE, clamp(seg(lt, 1.4, 1.7)), BODY, True, track=2)
    text(c, "WHO NEVER CARRIES CASH", 540, 1210, 28, ICE, clamp(seg(lt, 1.4, 1.7)), BODY, True, track=2)


def sfx(starts, durs):
    fx = [(s - 0.2, "whoosh", -24) for s in starts[1:]]
    fx += [(starts[1] + 2.6, "crash", -30), (starts[3] + 4.1, "crack", -30), (starts[6] + 3.0, "crack", -31), (starts[7] + 1.0, "chest", -28)]
    return fx


EP = {"voice": "wd_polandcash_en", "lines": LINES, "tempo": 1.06, "lead": 0.2, "gap": 0.2, "tail": 0.9, "cap": CAP_STYLE,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m01_tense_cinematic.mp3", "music_vol": 0.15, "sfx": sfx,
      "keys": ("poland", "car", "cash", "christmas", "hackers", "orlen", "fuel", "petrol", "stations", "cyber", "incidents", "day",
               "fake", "emails", "passwords", "ransomware", "locks", "banks", "attacks", "ai", "russia's", "blamed", "tank", "cards", "pumps", "save")}

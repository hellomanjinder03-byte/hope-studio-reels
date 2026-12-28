"""World Decoded (GLOBE look): fake GPS locations hit 2,355 cases on six UK airlines in a year (28 Dec 2026).
Sources: Seoul Economic Daily (28 Dec 2026, 05:45 KST), Daily Curated News roundup (28 Dec 2026), SBS News Korea (27 Dec, 22:05 KST),
Gulf News (27 Dec), TRT World (27 Dec), Newsy Today (27 Dec), UkrMedia (27 Dec), all reporting SkAI Data Services figures first
published by The Telegraph.
Facts used (each in 2+ of them): six UK airlines (British Airways, easyJet, Jet2, Virgin Atlantic, Wizz Air, Ryanair UK) logged 2,355
GPS spoofing cases in the past year (aviation data firm SkAI); spoofing = fake satellite signals so the receiver shows a wrong position
(jamming just blocks them); about 1,500 cases in Eastern Europe near Russia's border (others Middle East, Southeast Asia); a British
Airways jet over the Black Sea appeared about 800 km (500 miles) from its real position; a Virgin Atlantic jet over Bulgaria was shown
over Crimea; experts suspect Russia, possibly trying to confuse drones near its military sites, civil flights caught up in it; no
response from Russia reported; pilots switch to other navigation equipment and experts say passenger safety was not compromised; the
pilots' union (Balpa) warns crews sometimes have to switch off safety systems (terrain alerts), which could become routine.
Dropped (one source, or not needed): per airline counts, 4 min 56 s average, eLoran 155 million pounds, the warship and 140 flights."""
import math, random
from mk import *
from wdg import *
from mk_eps.wd_crimeabridge import topfade, hl as _hl, pop, drone
from mk_eps.wd_starship import counter
from mk_eps.wd_aichips import badge, gc
from mk_eps.wd_santa import satellite
from mk_eps.wd_finmissile import quote


def hl(c, l1, l2, col2, t): _hl(c, l1, l2, col2, t, y=340)


LINES = ["Over two thousand British flights were told they were somewhere they were not.",
         "Six UK airlines logged 2,355 fake location cases in the past year, an aviation data firm says.",
         "Planes find where they are with GPS, signals from satellites in space.",
         "Spoofing means faking those signals... so the cockpit screen shows the wrong spot.",
         "One British Airways jet appeared 800 kilometres off. A Virgin jet over Bulgaria showed up over Crimea.",
         "About 1,500 cases were near Russia's border. Experts suspect Russia, possibly confusing drones near its bases. Russia has not responded.",
         "Pilots switch to backup instruments, and experts say passengers stayed safe. But the pilots' union warns some safety alarms get switched off.",
         "So if your flight map ever jumps... now you know why."]

SKYB = hexc("#5AA9FF"); SLATE = hexc("#2C3646"); METAL = hexc("#C9D6E6"); DARKP = hexc("#0B1626")
LHR = (-0.45, 51.47)
DEST = [(28.8, 41.0), (55.3, 25.3), (77.1, 28.6), (26.1, 44.4), (34.8, 32.0)]
FAR = (8, 46, 470, 540, 900)
EUR = (18, 47, 1250, 540, 900)
BS = (30.5, 44.2, 2600, 540, 900)
EE = (27, 52, 1650, 540, 920)
CRIMEA = (34.1, 45.1); BGRP = (25.2, 42.7); BAP = (31.0, 43.2)


def wt(i, word, d):
    ws = LINES[i].replace("...", "").split(); lens = [len(w) + 2 for w in ws]; tot = sum(lens); acc = 0
    key = word.strip(".,?!':").lower()
    for w, L in zip(ws, lens):
        if w.strip(".,?!':").lower() == key: return acc / tot * d * 0.94
        acc += L
    return 0.0


# ---------------- props ----------------
def plane_top(c, x, y, ang, s, a, col=ICE, ghost=False):
    """airliner seen from above, nose along +x after rotation"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    if ghost: c.set_dash([5, 4])
    c.move_to(30, 0); c.curve_to(30, -5, 24, -6, 18, -6); c.line_to(-26, -5); c.line_to(-30, 0); c.line_to(-26, 5); c.line_to(18, 6); c.curve_to(24, 6, 30, 5, 30, 0); c.close_path()
    c.move_to(6, -5); c.line_to(-8, -34); c.line_to(-16, -34); c.line_to(-8, -5); c.close_path()
    c.move_to(6, 5); c.line_to(-8, 34); c.line_to(-16, 34); c.line_to(-8, 5); c.close_path()
    c.move_to(-20, -4); c.line_to(-30, -15); c.line_to(-34, -15); c.line_to(-28, -3); c.close_path()
    c.move_to(-20, 4); c.line_to(-30, 15); c.line_to(-34, 15); c.line_to(-28, 3); c.close_path()
    if ghost:
        c.set_source_rgba(*col, a); c.set_line_width(2.5 / s); c.stroke()
    else:
        c.set_source_rgba(*col, a); c.fill()
    c.set_dash([]); c.restore()


def airliner(c, x, y, s, a, g, tail=ORANGE):
    """side view airliner, nose right, centre at (x, y)"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-160, 24); c.line_to(-150, 6); c.line_to(-180, -62); c.line_to(-150, -62); c.line_to(-110, -4); c.close_path()
    c.set_source_rgba(*tail, a); c.fill()
    gr = cairo.LinearGradient(0, -24, 0, 26); gr.add_color_stop_rgba(0, *ICE, a); gr.add_color_stop_rgba(1, *lerp3(METAL, SPACE, 0.35), a)
    c.move_to(-170, 0); c.curve_to(-150, -24, -100, -24, 120, -24); c.curve_to(165, -24, 190, -8, 196, 6); c.curve_to(190, 20, 165, 26, 120, 26)
    c.line_to(-110, 26); c.curve_to(-140, 26, -160, 16, -170, 0); c.close_path(); c.set_source(gr); c.fill()
    c.set_source_rgba(*SPACE, 0.75 * a)
    rrect(c, 150, -14, 26, 12, 4); c.fill()
    for k in range(13): c.arc(-100 + k * 18, -6, 4, 0, 6.2832); c.fill()
    c.move_to(-10, 10); c.line_to(40, 10); c.line_to(-40, 54); c.line_to(-62, 54); c.close_path(); c.set_source_rgba(*METAL, a); c.fill()
    rrect(c, -16, 30, 46, 18, 8); c.set_source_rgba(*lerp3(METAL, SPACE, 0.3), a); c.fill()
    c.restore()


def signal(c, x0, y0, x1, y1, lt, a, col=ICE, rate=1.2, n=3, w=4):
    """dashed beam with pulses travelling from (x0, y0) to (x1, y1)"""
    if a <= 0: return
    c.set_dash([10, 12]); c.set_source_rgba(*col, 0.35 * a); c.set_line_width(w * 0.6); c.move_to(x0, y0); c.line_to(x1, y1); c.stroke(); c.set_dash([])
    for k in range(n):
        u = (lt * rate + k / n) % 1
        px, py = lerp(x0, x1, u), lerp(y0, y1, u)
        glow(c, px, py, 22, col, 0.7 * a); c.arc(px, py, w + 1, 0, 6.2832); c.set_source_rgba(*col, a); c.fill()


def tower(c, x, y, s, a, g, col=ORANGE):
    """fake signal transmitter: lattice mast with a blinking top, feet at y"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(*METAL, a); c.set_line_width(5)
    c.move_to(-50, 0); c.line_to(0, -220); c.line_to(50, 0); c.stroke()
    c.set_line_width(3)
    for k in range(1, 5):
        yy = -k * 44; hw = 50 * (1 - k * 44 / 220)
        c.move_to(-hw, yy); c.line_to(hw, yy); c.stroke()
        c.move_to(-hw, yy); c.line_to(hw * 0.8, yy + 44); c.stroke()
    on = 0.5 + 0.5 * math.sin(g * 8)
    glow(c, 0, -226, 40, col, 0.8 * a * on); c.arc(0, -226, 10, 0, 6.2832); c.set_source_rgba(*col, a); c.fill()
    for k in range(3):
        u = (g * 0.9 + k / 3) % 1
        c.new_sub_path(); c.arc(0, -226, 20 + 140 * u, math.pi * 1.1, math.pi * 1.9); c.set_source_rgba(*col, (1 - u) * 0.8 * a); c.set_line_width(5); c.stroke()
    c.restore()


def screen_map(c, x, y, w, h, a, g, lt, jump):
    """cockpit navigation screen: grid map, a real track, plane dot that jumps to a wrong spot (jump 0..1)"""
    rrect(c, x - w / 2 - 14, y - h / 2 - 14, w + 28, h + 28, 26); c.set_source_rgba(*hexc("#1A2433"), a); c.fill()
    rrect(c, x - w / 2, y - h / 2, w, h, 16); c.set_source_rgba(*DARKP, a); c.fill()
    c.save(); rrect(c, x - w / 2, y - h / 2, w, h, 16); c.clip()
    c.set_source_rgba(*SKY, 0.14 * a); c.set_line_width(1.5)
    for k in range(-6, 7):
        c.move_to(x + k * 50, y - h / 2); c.line_to(x + k * 50, y + h / 2); c.stroke()
        c.move_to(x - w / 2, y + k * 50); c.line_to(x + w / 2, y + k * 50); c.stroke()
    # coast line
    c.set_source_rgba(*LANDG_E, 0.6 * a); c.set_line_width(4)
    c.move_to(x - w / 2, y + 60)
    for k in range(0, 21): c.line_to(x - w / 2 + k * w / 20, y + 60 + 30 * math.sin(k * 0.9))
    c.stroke()
    rx, ry = x - w * 0.22, y - 20; fx, fy = x + w * 0.3, y - h * 0.28
    c.set_source_rgba(*ICE, 0.5 * a); c.set_line_width(4); c.set_dash([12, 10]); c.move_to(x - w / 2 + 20, ry + 40); c.line_to(rx, ry); c.stroke(); c.set_dash([])
    k = ease(jump)
    if k > 0.01:
        c.set_source_rgba(*ORANGE, 0.6 * a * k); c.set_line_width(3); c.set_dash([8, 8]); c.move_to(rx, ry); c.line_to(lerp(rx, fx, k), lerp(ry, fy, k)); c.stroke(); c.set_dash([])
        plane_top(c, rx, ry, -0.2, 1.0, a * k * 0.6, ICE, ghost=True)
    px, py = lerp(rx, fx, k), lerp(ry, fy, k)
    col = lerp3(ICE, ORANGE, k)
    glow(c, px, py, 46, col, 0.7 * a); plane_top(c, px, py, -0.2 - 0.6 * k, 1.3, a, col)
    c.restore()
    text(c, "NAV DISPLAY", x - w / 2 + 24, y - h / 2 + 40, 22, STEEL, a, BODY, True, align="l", track=3)


def instruments(c, x, y, a, g, gps_off, backup_on):
    """cockpit panel: GPS screen that fails + two backup gauges that light up"""
    glass(c, x - 380, y - 150, 760, 300, a, SKYB)
    # GPS box
    bx, by = x - 230, y + 4
    rrect(c, bx - 110, by - 90, 220, 180, 16); c.set_source_rgba(*DARKP, a); c.fill()
    text(c, "GPS", bx, by - 20, 50, lerp3(ICE, STEEL, gps_off), a, GH)
    if gps_off > 0:
        k = clamp(gps_off); c.set_source_rgba(*ORANGE, a); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(bx - 60, by + 10); c.line_to(lerp(bx - 60, bx + 60, k), lerp(by + 10, by + 70, k)); c.stroke()
        if k > 0.5: c.move_to(bx + 60, by + 10); c.line_to(lerp(bx + 60, bx - 60, (k - 0.5) * 2), lerp(by + 10, by + 70, (k - 0.5) * 2)); c.stroke()
    # backup gauges
    for j, gx in enumerate((x + 40, x + 250)):
        lit = clamp(backup_on * 1.5 - j * 0.5)
        c.arc(gx, y - 6, 82, 0, 6.2832); c.set_source_rgba(*DARKP, a); c.fill()
        c.arc(gx, y - 6, 82, 0, 6.2832); c.set_source_rgba(*lerp3(STEEL, SKYB, lit), a); c.set_line_width(5); c.stroke()
        if j == 0:   # attitude ball: sky over ground, tilting
            c.save(); c.arc(gx, y - 6, 74, 0, 6.2832); c.clip(); c.translate(gx, y - 6); c.rotate(0.15 * math.sin(g * 1.3) * lit)
            c.rectangle(-90, -90, 180, 90); c.set_source_rgba(*lerp3(SLATE, hexc("#2F6DB0"), lit), a); c.fill()
            c.rectangle(-90, 0, 180, 90); c.set_source_rgba(*lerp3(SLATE, hexc("#7A5634"), lit), a); c.fill()
            c.restore()
            c.set_source_rgba(*ORANGE, a * lit); c.set_line_width(6); c.move_to(gx - 44, y - 6); c.line_to(gx - 14, y - 6); c.move_to(gx + 14, y - 6); c.line_to(gx + 44, y - 6); c.stroke()
        else:        # compass needle
            ang = -1.2 + 0.25 * math.sin(g * 1.1) * lit + 0.9 * lit
            c.save(); c.translate(gx, y - 6); c.rotate(ang)
            c.move_to(0, -64); c.line_to(10, 0); c.line_to(-10, 0); c.close_path(); c.set_source_rgba(*ORANGE, a * (0.3 + 0.7 * lit)); c.fill()
            c.move_to(0, 64); c.line_to(10, 0); c.line_to(-10, 0); c.close_path(); c.set_source_rgba(*ICE, a * (0.3 + 0.7 * lit)); c.fill()
            c.restore()
            text(c, "N", gx, y - 46, 20, ICE, a * lit, BODY, True)
    text(c, "BACKUP", x + 145, y + 122, 24, lerp3(STEEL, SKYB, backup_on), a, BODY, True, track=4)


def shield_tick(c, x, y, s, a, k):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(0, -70); c.curve_to(40, -50, 60, -52, 64, -50); c.curve_to(64, 20, 40, 52, 0, 74); c.curve_to(-40, 52, -64, 20, -64, -50); c.curve_to(-60, -52, -40, -50, 0, -70); c.close_path()
    c.set_source_rgba(*SKYB, a); c.fill()
    if k > 0:
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(12); c.set_source_rgba(*SPACE, a)
        p = [(-28, 2), (-6, 26), (30, -22)]; kk = clamp(k); c.move_to(*p[0])
        if kk < 0.4: c.line_to(lerp(p[0][0], p[1][0], kk / 0.4), lerp(p[0][1], p[1][1], kk / 0.4))
        else: c.line_to(*p[1]); c.line_to(lerp(p[1][0], p[2][0], (kk - 0.4) / 0.6), lerp(p[1][1], p[2][1], (kk - 0.4) / 0.6))
        c.stroke()
    c.restore()


def bell_switch(c, x, y, a, g, off):
    """terrain alarm: a bell with sound waves and a toggle that flips to OFF"""
    glass(c, x - 300, y - 130, 600, 260, a, ORANGE)
    bx, by = x - 140, y - 4
    ring = (1 - off) * 0.18 * math.sin(g * 18)
    c.save(); c.translate(bx, by - 50); c.rotate(ring); c.translate(0, 50)
    c.move_to(-56, 40); c.curve_to(-50, -10, -46, -60, 0, -64); c.curve_to(46, -60, 50, -10, 56, 40); c.close_path()
    c.set_source_rgba(*lerp3(ORANGE, STEEL, off), a); c.fill()
    c.rectangle(-66, 38, 132, 12); c.fill(); c.arc(0, 58, 12, 0, 6.2832); c.fill()
    c.restore()
    for k in range(2):
        u = (g * 1.4 + k / 2) % 1; al = (1 - u) * (1 - off) * a
        for sd in (-1, 1):
            c.new_sub_path(); c.arc(bx, by - 10, 80 + 40 * u, (math.pi if sd < 0 else 0) - 0.5, (math.pi if sd < 0 else 0) + 0.5)
            c.set_source_rgba(*ORANGE, al); c.set_line_width(5); c.stroke()
    # toggle
    tx, ty = x + 140, y - 4
    rrect(c, tx - 90, ty - 44, 180, 88, 44); c.set_source_rgba(*lerp3(ORANGE, SLATE, off), a); c.fill()
    kx = lerp(tx + 46, tx - 46, ease(off)); c.arc(kx, ty, 36, 0, 6.2832); c.set_source_rgba(*ICE, a); c.fill()
    text(c, "OFF" if off > 0.5 else "ON", tx, ty + 84, 26, ICE, a, BODY, True, track=3)
    text(c, "TERRAIN ALERT", bx, y + 104, 22, ICE, 0.85 * a, BODY, True, track=2)


def phone_map(c, x, y, a, g, lt):
    """a passenger's phone with a flight map; the plane icon jumps sideways and back"""
    w, h = 330, 600
    rrect(c, x - w / 2, y - h / 2, w, h, 44); c.set_source_rgba(*hexc("#1A2433"), a); c.fill()
    rrect(c, x - w / 2 + 14, y - h / 2 + 14, w - 28, h - 28, 32); c.set_source_rgba(*DARKP, a); c.fill()
    c.save(); rrect(c, x - w / 2 + 14, y - h / 2 + 14, w - 28, h - 28, 32); c.clip()
    c.set_source_rgba(*LANDG, 0.8 * a); c.arc(x - 90, y + 160, 170, 0, 6.2832); c.fill(); c.arc(x + 120, y - 180, 140, 0, 6.2832); c.fill()
    c.set_source_rgba(*ICE, 0.6 * a); c.set_line_width(4); c.set_dash([10, 10]); c.move_to(x - 100, y + 230); c.curve_to(x - 40, y + 60, x + 30, y - 40, x + 90, y - 220); c.stroke(); c.set_dash([])
    j = 1 if (lt * 1.6) % 1 < 0.35 else 0
    px, py = (x - 20, y + 60) if not j else (x + 100, y + 120)
    if j: glow(c, px, py, 50, ORANGE, 0.6 * a)
    plane_top(c, px, py, -1.25, 1.2, a, ORANGE if j else ICE)
    c.restore()


# ---------------- scenes ----------------
def flights(c, G, lt, a=1.0, ghost_from=99, ghost_a=1.0):
    """planes flying out of London on great circles; one shows a ghost at a wrong position"""
    for k, dst in enumerate(DEST):
        great_arc(c, G, LHR, dst, 1.0, 0.18 * a, SKY)
        u = (lt * 0.06 + 0.15 + k * 0.17) % 1
        lo, la = gc(LHR, dst, u); lo2, la2 = gc(LHR, dst, min(1, u + 0.01))
        x, y, z = G.p(lo, la); x2, y2, _ = G.p(lo2, la2)
        if z <= 0: continue
        ang = math.atan2(y2 - y, x2 - x)
        if k == 0 and lt > ghost_from:
            ka = clamp(seg(lt, ghost_from, ghost_from + 0.3)) * ghost_a
            gx, gy, gz = G.p(lo + 14, la + 7)
            if gz > 0:
                c.set_dash([8, 8]); c.set_source_rgba(*ORANGE, 0.8 * ka); c.set_line_width(3); c.move_to(x, y); c.line_to(gx, gy); c.stroke(); c.set_dash([])
                glow(c, gx, gy, 50, ORANGE, 0.7 * ka * (0.6 + 0.4 * math.sin(lt * 9)))
                plane_top(c, gx, gy, ang, 1.1, ka, ORANGE)
                text(c, "FAKE", gx, gy - 46, 26, ORANGE, ka, GH)
            glow(c, x, y, 30, ICE, 0.5 * a); plane_top(c, x, y, ang, 1.0, a, ICE, ghost=True)
            text(c, "REAL", x, y + 52, 22, ICE, ka, GH)
        else:
            glow(c, x, y, 30, ICE, 0.5 * a); plane_top(c, x, y, ang, 1.0, a, ICE)


def s0(c, lt, d, g):
    space(c, g)
    G = cam(FAR, EUR, seg(lt, -0.2, 2.8))
    if G.R < 900: orbit(c, G, g, 0.22 * (1 - seg(lt, 0.3, 1.4)))
    earth(c, G, g, {"GBR": ORANGE}, 1, lift=6 + 6 * seg(lt, 0.5, 2))
    flights(c, G, lt, 1.0, ghost_from=-1.0)
    topfade(c, 620)
    hl(c, "BRITISH FLIGHTS FED", "A FAKE LOCATION", ORANGE, lt + 0.7)
    tt = wt(0, "thousand", d)
    pop(c, 540, 1130, lt, tt - 0.3, lambda a: badge(c, "2,000+ FLIGHTS", 0, 0, a, ORANGE, 34))


def s1(c, lt, d, g):
    space(c, g); horizon(c, g, 0.5, -10 + lt * 0.6, 34)
    ts = wt(1, "six", d); tn = wt(1, "2,355", d); tf = wt(1, "firm", d); tp = wt(1, "past", d)
    topfade(c, 560)
    hl(c, "6 UK AIRLINES", "2,355 CASES", ORANGE, lt)
    for k in range(6):
        x = (250, 540, 830)[k % 3] + 6 * math.sin(g * 1.2 + k); y = (680, 820)[k // 3] + 5 * math.sin(g * 1.7 + k)
        pop(c, x, y, lt, ts - 0.3 + k * 0.1, lambda a: airliner(c, 0, 0, 0.62, a, g))
    v = int(2355 * ease(seg(lt, tn - 0.2, tn + 1.6)))
    pop(c, 540, 1020, lt, tn - 0.3, lambda a: counter(c, 0, 0, "FAKE LOCATION CASES", f"{v:,}", a, ORANGE, w=520))
    pop(c, 540, 1150, lt, tp - 0.2, lambda a: badge(c, "IN THE PAST YEAR", 0, 0, a, ICE, 26))
    if lt > tf - 0.3:
        pop(c, 540, 515, lt, tf - 0.3, lambda a: badge(c, "AVIATION DATA FIRM", 0, 0, a, SKYB, 24))


def s2(c, lt, d, g):
    space(c, g); horizon(c, g, 0.55, 5 + lt * 0.6, 36)
    tg = wt(2, "gps,", d); ts = wt(2, "satellites", d); tsp = wt(2, "space.", d)
    topfade(c, 560)
    if lt < tg - 0.2: hl(c, "HOW DOES A PLANE", "KNOW WHERE IT IS?", ORANGE, lt)
    else: hl(c, "GPS", "SIGNALS FROM SPACE", ORANGE, lt - tg + 0.2)
    px, py = 540 + 30 * math.sin(g * 0.8), 980 + 8 * math.sin(g * 1.6)
    sats = [(190, 560), (540, 520), (880, 600)]
    for k, (sx, sy) in enumerate(sats):
        a = clamp(seg(lt, ts - 0.5 + k * 0.15, ts - 0.1 + k * 0.15)) if lt < 99 else 1
        a = max(a, clamp(seg(lt, 0.0, 0.4)) * 0.0)
        sx2 = sx + 10 * math.sin(g * 0.7 + k)
        satellite(c, sx2, sy, 2.0, a, 0.3 * math.sin(g * 0.5 + k))
        signal(c, sx2, sy + 30, px, py - 30, lt, a, ICE, 1.0)
    airliner(c, px, py, 0.9, clamp(seg(lt, 0.0, 0.3)), g)
    if lt > tg - 0.2:
        glow(c, px, py - 80, 50, ORANGE, 0.6)
        pop(c, px, py - 110, lt, tg - 0.1, lambda a: badge(c, "YOU ARE HERE", 0, 0, a, ORANGE, 24))
    pop(c, 540, 1140, lt, tsp - 0.3, lambda a: badge(c, "GPS = SATELLITE SIGNALS", 0, 0, a, SKYB, 26))


def s3(c, lt, d, g):
    space(c, g); horizon(c, g, 0.45, 20 + lt * 0.6, 36)
    tf = wt(3, "faking", d); tc = wt(3, "cockpit", d); tw = wt(3, "wrong", d)
    topfade(c, 560)
    if lt < tc - 0.3: hl(c, "SPOOFING", "FAKING THE SIGNAL", ORANGE, lt)
    else: hl(c, "THE SCREEN SHOWS", "THE WRONG SPOT", ORANGE, lt - tc + 0.3)
    satellite(c, 820, 560, 1.6, 1, 0.2 * math.sin(g * 0.5))
    signal(c, 820, 590, 600, 790, lt, 0.5, ICE, 0.8, 2, 3)
    text(c, "REAL", 870, 650, 26, ICE, 0.8, GH)
    ta = clamp(seg(lt, tf - 0.4, tf))
    tower(c, 170, 1130, 1.0, ta, g)
    if ta > 0:
        signal(c, 170, 904, 380, 860, lt, ta, ORANGE, 1.8, 4, 6)
        text(c, "FAKE", 170, 1170, 26, ORANGE, ta, GH)
    screen_map(c, 600, 860, 520, 330, 1.0, g, lt, seg(lt, tw - 0.5, tw + 0.3))
    pop(c, 760, 1120, lt, tw - 0.1, lambda a: badge(c, "WRONG POSITION", 0, 0, a, ORANGE, 26))


def s4(c, lt, d, g):
    space(c, g)
    tv = wt(4, "virgin", d); t8 = wt(4, "800", d); tc = wt(4, "crimea.", d); tb = wt(4, "bulgaria", d)
    G = cam(EUR, BS, seg(lt, -0.2, 1.4))
    earth(c, G, g, {"BGR": SKYB, "RUS": SLATE} if lt > tv - 0.4 else {"RUS": SLATE}, 1, lift=6)
    fa = 1 - seg(lt, tv - 0.5, tv - 0.1)
    # part 1: British Airways jet over the Black Sea, shown 800 km away
    x, y, z = G.p(*BAP)
    if fa > 0 and z > 0:
        rpx = G.R * 800 / 6371 * ease(seg(lt, t8 - 0.3, t8 + 0.7))
        if rpx > 4:
            c.set_dash([14, 12]); c.new_sub_path(); c.arc(x, y, rpx, 0, 6.2832); c.set_source_rgba(*ORANGE, 0.9 * fa); c.set_line_width(5); c.stroke(); c.set_dash([])
            c.set_source_rgba(*ORANGE, 0.8 * fa); c.set_line_width(3); c.move_to(x, y); c.line_to(x + rpx, y); c.stroke()
            text(c, "800 KM", x + rpx / 2, y - 18, 34, ORANGE, fa * seg(lt, t8, t8 + 0.4), GH)
        glow(c, x, y, 40, ICE, 0.6 * fa); plane_top(c, x, y, 0.1, 1.5, fa, ICE)
    pop(c, 540, 1130, lt, 0.2, lambda a: badge(c, "BRITISH AIRWAYS JET", 0, 0, a * fa, ICE, 28))
    # part 2: Virgin jet over Bulgaria shown over Crimea
    fb = clamp(seg(lt, tv - 0.3, tv + 0.1))
    if fb > 0:
        bx, by, bz = G.p(*BGRP); cx_, cy_, cz = G.p(*CRIMEA)
        glow(c, bx, by, 40, ICE, 0.6 * fb); plane_top(c, bx, by, 0.4, 1.5, fb, ICE)
        text(c, "BULGARIA", bx - 10, by + 70, 30, ICE, fb * seg(lt, tb - 0.3, tb), GH)
        k = ease(seg(lt, tc - 0.9, tc - 0.1))
        if k > 0:
            mx, my = lerp(bx, cx_, 0.5), min(by, cy_) - 120
            c.set_dash([10, 10]); c.set_source_rgba(*ORANGE, 0.9 * fb); c.set_line_width(4)
            c.move_to(bx, by); n = 30
            for i in range(1, int(n * k) + 1):
                u = i / n; qx = (1 - u) ** 2 * bx + 2 * (1 - u) * u * mx + u * u * cx_; qy = (1 - u) ** 2 * by + 2 * (1 - u) * u * my + u * u * cy_
                c.line_to(qx, qy)
            c.stroke(); c.set_dash([])
            ka = seg(k, 0.85, 1.0)
            glow(c, cx_, cy_, 50, ORANGE, 0.8 * ka); plane_top(c, cx_, cy_, 0.4, 1.5, ka, ORANGE)
            text(c, "CRIMEA", cx_ + 10, cy_ + 72, 30, ORANGE, ka, GH)
        pop(c, 540, 1130, lt, tv - 0.1, lambda a: badge(c, "VIRGIN JET", 0, 0, a, ICE, 28))
    topfade(c, 600)
    if lt < tv - 0.3: hl(c, "OVER THE BLACK SEA", "800 KM OFF", ORANGE, lt)
    else: hl(c, "OVER BULGARIA", "SHOWN OVER CRIMEA", ORANGE, lt - tv + 0.3)


def s5(c, lt, d, g):
    space(c, g)
    t15 = wt(5, "1,500", d); te = wt(5, "experts", d); tdr = wt(5, "drones", d); tr = wt(5, "responded.", d); trs = wt(5, "has", d)
    G = cam(BS, EE, seg(lt, -0.2, 1.6))
    earth(c, G, g, {"RUS": SLATE, "GBR": ORANGE}, 1, lift=6)
    rnd = random.Random(7); pts = []
    zones = [((19, 28), (54.5, 60)), ((28, 38), (42, 46)), ((20, 25), (53.5, 55.5)), ((23, 25), (50.5, 54)), ((26, 30), (56, 59.5))]
    for k in range(150):
        (l0, l1), (a0, a1) = zones[k % 5]; pts.append((rnd.uniform(l0, l1), rnd.uniform(a0, a1)))
    n = int(150 * ease(seg(lt, t15 - 0.4, t15 + 1.8)))
    for k, (lo, la) in enumerate(pts[:n]):
        x, y, z = G.p(lo, la)
        if z <= 0: continue
        fl = 0.6 + 0.4 * math.sin(g * 4 + k)
        glow(c, x, y, 16, ORANGE, 0.5 * fl); c.arc(x, y, 4, 0, 6.2832); c.set_source_rgba(*ORANGE, fl); c.fill()
    rx, ry, rz = G.p(38, 56)
    if rz > 0: text(c, "RUSSIA", rx, ry, 40, STEEL, 0.9, GH)
    topfade(c, 600)
    if lt < te - 0.3: hl(c, "ABOUT 1,500 CASES", "NEAR RUSSIA'S BORDER", ORANGE, lt)
    else: hl(c, "EXPERTS SUSPECT", "RUSSIA", ORANGE, lt - te + 0.3)
    v = int(1500 * ease(seg(lt, t15 - 0.4, t15 + 1.8)))
    pop(c, 280, 1070, lt, t15 - 0.4, lambda a: counter(c, 0, 0, "CASES", f"{v:,}", a, ORANGE, w=300))
    fd = 1 - seg(lt, trs - 0.5, trs - 0.1)
    def drones(a):
        glass(c, -170, -130, 340, 260, a, STEEL)
        for k in range(3):
            dx = -90 + k * 90 + 18 * math.sin(g * 2.3 + k * 2); dy = -40 + 14 * math.cos(g * 2.9 + k)
            drone(c, dx, dy, 0.8, a, g)
            text(c, "?", dx + 30, dy - 22, 30, ORANGE, a * (0.5 + 0.5 * math.sin(g * 5 + k)), GH)
        text(c, "CONFUSE DRONES?", 0, 92, 24, ICE, a, BODY, True, track=2)
    pop(c, 730, 1070, lt, tdr - 0.4, lambda a: drones(a * fd))
    pop(c, 730, 1070, lt, trs - 0.1, lambda a: badge(c, "RUSSIA: NO RESPONSE", 0, 0, a, SLATE, 26, ICE))


def s6(c, lt, d, g):
    space(c, g); horizon(c, g, 0.4, 0 + lt * 0.5, 36)
    tb = wt(6, "backup", d); ts = wt(6, "safe.", d); tu = wt(6, "union", d); to = wt(6, "off.", d); tal = wt(6, "alarms", d)
    topfade(c, 560)
    if lt < tu - 0.4: hl(c, "PILOTS SWITCH", "TO BACKUP", SKYB, lt)
    else: hl(c, "THE PILOTS' UNION", "WARNS", ORANGE, lt - tu + 0.4)
    fa = 1 - seg(lt, tu - 0.5, tu - 0.1)
    if fa > 0:
        instruments(c, 540, 760, fa * clamp(seg(lt, 0, 0.3)), g, seg(lt, 0.2, 0.8), seg(lt, tb - 0.3, tb + 0.6))
        def safe(a):
            glass(c, -260, -90, 520, 180, a, SKYB)
            shield_tick(c, -160, 0, 0.9, a, seg(lt, ts - 0.2, ts + 0.4))
            text(c, "PASSENGERS", 40, -8, 36, ICE, a, GH)
            text(c, "STAYED SAFE", 40, 40, 36, SKYB, a, GH)
        pop(c, 540, 1060, lt, ts - 0.6, lambda a: safe(a * fa))
    fb = clamp(seg(lt, tu - 0.3, tu + 0.1))
    if fb > 0:
        bell_switch(c, 540, 760, fb, g, seg(lt, to - 0.6, to))
        pop(c, 540, 1060, lt, tal - 0.4, lambda a: quote(c, 0, 0, 760, "PILOTS' UNION WARNS", "SAFETY ALARMS", "GET SWITCHED OFF", a))


def s7(c, lt, d, g):
    space(c, g)
    tk = wt(7, "know", d)
    z0 = (2, 51, 1500, 540, 860); z1 = (10, 40, 470, 540, 860)
    G = cam(z0, z1, seg(lt, 1.0, 2.8))
    if G.R < 900: orbit(c, G, g, 0.25 * seg(lt, 2.0, 3.0))
    earth(c, G, g, {"GBR": ORANGE}, 1, lift=8)
    flights(c, G, lt + 10, 0.8 * seg(lt, 1.2, 2.0))
    fp = 1 - seg(lt, 1.1, 1.5)
    if fp > 0:
        c.set_source_rgba(*SPACE, 0.55 * fp); c.paint()
        phone_map(c, 540, 860 + 60 * (1 - fp), fp, g, lt)
    topfade(c, 600)
    if lt < tk - 0.3: hl(c, "FLIGHT MAP JUMPED?", "", ORANGE, lt)
    else: hl(c, "FLIGHT MAP JUMPED?", "NOW YOU KNOW WHY", ORANGE, lt + 0.6)
    pop(c, 540, 1150, lt, 1.7, lambda a: pill(c, "SAVE + SHARE", 0, 0, a))


def sfx(starts, durs):
    fx = [(s - 0.2, "whoosh", -27) for s in starts[1:8]]
    fx += [(starts[1] + wt(1, "2,355", durs[1]) + 1.5, "stomp", -31),
           (starts[3] + wt(3, "wrong", durs[3]) - 0.4, "whoosh", -31),
           (starts[4] + wt(4, "crimea.", durs[4]) - 0.2, "crack", -33),
           (starts[6] + wt(6, "off.", durs[6]) - 0.1, "stomp", -32),
           (starts[7] + 1.7, "chest", -28)]
    return fx


EP = {"voice": "wd_gpsspoof_en", "lines": LINES, "tempo": 1.15, "lead": 0.2, "gap": 0.15, "tail": 1.2, "cap": CAP_STYLE,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m06_news_pulse.mp3", "music_vol": 0.11, "sfx": sfx,
      "keys": ("british", "flights", "somewhere", "six", "airlines", "fake", "location", "gps,", "satellites", "space.", "spoofing",
               "faking", "wrong", "spot.", "800", "kilometres", "bulgaria", "crimea.", "1,500", "russia's", "border.", "russia,", "drones",
               "responded.", "backup", "safe.", "union", "alarms", "off.", "jumps", "why.")}

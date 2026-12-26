"""World Decoded (GLOBE look): Iran names the Royal Australian Navy a terrorist organisation, a tit for tat reply (26 Dec 2026).
Sources published 26 Dec 2026: Xinhua "Daily World Briefing, Dec. 26"; IANS via Telangana Today (00:25 IST) and The Hans India (05:02 IST);
Connected to India (03:53 UTC). Background also in The Defense Post (25 Dec) and Israel.com (25 Dec, citing Reuters).
Facts used (each in 2+ sources dated 26 Dec): on Friday (25 Dec) Iran's foreign ministry designated the Royal Australian Navy a terrorist
organisation; it is a response to Australia's listing of the IRGC (Revolutionary Guards) as a terrorist entity / state sponsor of terrorism in
November 2025; the IRGC is a main pillar of Iran's armed forces; ASIO (Australia's intelligence agency) assessed the IRGC orchestrated attacks
against Australia's Jewish community; Iran says Australia's move violates international law and all consequences rest with Australia; Iran used a
domestic law requiring reciprocal countermeasures against countries that comply with or support the US designation of the IRGC; last month
(November) Iran designated Argentina's navy and air force, and earlier in November Britain's Royal Navy, Royal Air Force and MI6.
Dropped (only 25 Dec sources): the 2019 date of the law, the Sydney and Melbourne attack sites, no practical measures announced, the 2025
expulsion of Iran's ambassador."""
import math
from mk import *
from wdg import *
from mk_eps.wd_crimeabridge import topfade, hl as _hl, pop
from mk_eps.wd_sulina import fjet
from mk_eps.wd_gitmo import soldier
from mk_eps.wd_starship import counter
from mk_eps.wd_aichips import badge, gc
from mk_eps.wd_glasses import gavel


def hl(c, l1, l2, col2, t): _hl(c, l1, l2, col2, t, y=340)


LINES = ["Iran just put a whole navy on its terror list... Australia's.",
         "On Friday, Iran named the Royal Australian Navy a terrorist organisation.",
         "Why? Last year, Australia listed Iran's Revolutionary Guards, a powerful part of its military, as a sponsor of terrorism.",
         "Australia's spy agency concluded the Guards were behind attacks on its Jewish community.",
         "Iran says that breaks international law, and that Australia will carry all the consequences.",
         "An Iranian law orders a reply to any country that follows America in listing the Guards.",
         "Last month, Iran did the same to Argentina's navy and air force, and to Britain's navy, air force and spy agency.",
         "List the Guards, and Iran lists you back. Save this, and send it to a friend."]

TEH = (51.4, 35.7); CAN = (149.1, -35.3); SYD = (151.2, -33.9); IRC = (54.0, 32.5)
BUE = (-58.4, -34.6); LON = (-0.13, 51.5); ARGC = (-64.5, -36.0)
SKYB = hexc("#5AA9FF"); SLATE = hexc("#2C3646"); METAL = hexc("#C9D6E6"); NAVYG = hexc("#7D8C9E")
FAR = (114, 2, 470, 500, 880)
AUS1 = (134, -26, 1250, 500, 980)
AUS2 = (134, -27, 1500, 540, 1000)
MID = (110, 0, 620, 470, 960)
IRN1 = (54, 31, 1100, 700, 720)
HOT = {"AUS": ORANGE, "IRN": SKYB}


def wt(i, word, d):
    """time in a line when a word is spoken (same formula as the captions)"""
    ws = LINES[i].replace("...", "").split(); lens = [len(w) + 2 for w in ws]; tot = sum(lens); acc = 0
    key = word.strip(".,?!'").lower()
    for w, L in zip(ws, lens):
        if w.strip(".,?!").lower() == key: return acc / tot * d * 0.94
        acc += L
    return 0.0


# ---------------- props ----------------
def frigate(c, x, y, s, a, g, col=None):
    """modern grey frigate, side on, bow to the right, waterline at y"""
    if a <= 0: return
    hull = col or NAVYG
    c.save(); c.translate(x, y + 4 * math.sin(g * 2)); c.rotate(0.01 * math.sin(g * 1.5)); c.scale(s, s)
    # wake
    for k in range(5):
        u = (g * 0.8 + k / 5) % 1
        c.set_source_rgba(*ICE, 0.35 * (1 - u) * a); c.set_line_width(4); c.move_to(-330 - 260 * u, 46); c.line_to(-250 - 260 * u, 46); c.stroke()
    c.move_to(-320, -20); c.line_to(330, -20); c.line_to(380, -46); c.line_to(300, 46); c.line_to(-300, 46); c.close_path()
    c.set_source_rgba(*hull, a); c.fill_preserve(); c.set_source_rgba(*ICE, 0.7 * a); c.set_line_width(3); c.stroke()
    # superstructure
    c.move_to(-170, -20); c.line_to(-150, -110); c.line_to(90, -110); c.line_to(130, -20); c.close_path(); c.set_source_rgba(*lerp3(hull, ICE, 0.25), a); c.fill()
    c.move_to(-60, -110); c.line_to(-40, -170); c.line_to(40, -170); c.line_to(60, -110); c.close_path(); c.set_source_rgba(*lerp3(hull, ICE, 0.35), a); c.fill()
    for k in range(4): c.rectangle(-30 + k * 18, -158, 12, 10); c.set_source_rgba(*SKY, 0.8 * a); c.fill()
    # mast + spinning radar
    c.set_source_rgba(*ICE, a); c.set_line_width(5); c.move_to(0, -170); c.line_to(0, -250); c.stroke()
    rw = 40 * math.cos(g * 4); c.rectangle(-abs(rw), -262, 2 * abs(rw) + 2, 10); c.fill()
    # gun at the bow
    c.arc(230, -28, 20, math.pi, 0); c.fill(); c.set_line_width(7); c.move_to(240, -38); c.line_to(300, -54); c.stroke()
    # hull number
    c.restore()


def stamp(c, x, y, s, a, word, k=1.0, col=ORANGE, rot=-0.18):
    """rubber stamp mark that slams in (k 0..1)"""
    if a <= 0 or k <= 0: return
    sc = s * (1 + 1.2 * (1 - eout(k)))
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc)
    font(c, GH, 54); tw = c.text_extents(word)[4]
    rrect(c, -tw / 2 - 34, -52, tw + 68, 104, 14); c.set_source_rgba(*SPACE, 0.55 * a * k); c.fill_preserve()
    c.set_source_rgba(*col, a * k); c.set_line_width(8); c.stroke()
    text(c, word, 0, 20, 54, col, a * k, GH)
    c.restore()


def listdoc(c, x, y, s, a, title, rows=4, mark=0.0, rot=-0.05, hot_row=None):
    """a paper list with a title and rows; hot_row (index) glows orange"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rrect(c, -150, -190, 300, 380, 14); c.set_source_rgba(*ICE, a); c.fill()
    font(c, GH, 30); tsz = min(30, 30 * 250 / max(1, c.text_extents(title)[4]))
    text(c, title, 0, -134, tsz, SPACE, a, GH)
    c.set_source_rgba(*SPACE, a); c.rectangle(-110, -116, 220, 3); c.fill()
    for k in range(rows):
        yy = -80 + k * 52
        if hot_row == k:
            rrect(c, -124, yy - 10, 248, 40, 8); c.set_source_rgba(*ORANGE, a * clamp(mark)); c.fill()
        c.set_source_rgba(*STEEL, a); c.rectangle(-104, yy + 4, 190 - (k % 3) * 40, 10); c.fill()
    c.restore()


def magnifier(c, x, y, s, a, g):
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    c.new_sub_path(); c.arc(0, 0, 70, 0, 6.2832); c.set_source_rgba(*SKY, 0.18 * a); c.fill_preserve()
    c.set_source_rgba(*ICE, a); c.set_line_width(12); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(22); c.move_to(52, 52); c.line_to(130, 130); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.5 * a); c.set_line_width(6); c.new_sub_path(); c.arc(0, 0, 48, 3.6, 4.4); c.stroke()
    c.restore()


def casefile(c, x, y, s, a, label="CASE FILE"):
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -170, -150, 120, 40, 10); c.set_source_rgba(*hexc("#C9A46A"), a); c.fill()
    rrect(c, -170, -125, 340, 250, 14); c.set_source_rgba(*hexc("#D9B87E"), a); c.fill()
    rrect(c, -150, -105, 300, 210, 8); c.set_source_rgba(*ICE, a); c.fill()
    text(c, label, 0, -50, 30, SPACE, a, GH)
    c.set_source_rgba(*STEEL, a)
    for k in range(3): c.rectangle(-110, -14 + k * 34, 220 - k * 50, 10); c.fill()
    c.restore()


def agency(c, x, y, s, a, g):
    """intelligence agency building with a dish and lit windows, feet at (x, y)"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    c.rectangle(-220, -260, 440, 260); c.set_source_rgba(*SLATE, a); c.fill()
    c.rectangle(-220, -260, 440, 260); c.set_source_rgba(*ICE, 0.25 * a); c.set_line_width(2); c.stroke()
    for r in range(4):
        for k in range(7):
            on = 0.45 + 0.4 * math.sin(g * 1.3 + r * 2 + k * 1.7)
            c.rectangle(-190 + k * 56, -235 + r * 58, 34, 30); c.set_source_rgba(*SKY, on * a); c.fill()
    # dish on the roof
    c.save(); c.translate(120, -280); c.rotate(-0.5 + 0.2 * math.sin(g * 0.8))
    c.new_sub_path(); c.arc(0, 0, 50, 0, math.pi); c.close_path(); c.set_source_rgba(*METAL, a); c.fill(); c.restore()
    c.set_source_rgba(*METAL, a); c.rectangle(114, -280, 12, 22); c.fill()
    c.restore()


def scales(c, x, y, s, a, tilt=0.0):
    """scales of justice; tilt -1..1"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(*METAL, a); c.set_line_width(10); c.move_to(0, 120); c.line_to(0, -120); c.stroke()
    rrect(c, -80, 116, 160, 20, 8); c.fill()
    c.save(); c.translate(0, -110); c.rotate(0.25 * tilt)
    c.set_line_width(8); c.move_to(-150, 0); c.line_to(150, 0); c.stroke()
    for sx in (-150, 150):
        yy = 0
        c.set_line_width(3); c.move_to(sx, yy); c.line_to(sx - 50, yy + 110); c.move_to(sx, yy); c.line_to(sx + 50, yy + 110); c.stroke()
        c.save(); c.translate(sx, yy + 110); c.rotate(-0.25 * tilt)
        c.new_sub_path(); c.arc(0, 0, 60, 0, math.pi); c.close_path(); c.set_source_rgba(*METAL, a); c.fill(); c.restore()
    c.restore()
    c.arc(0, -120, 14, 0, 6.2832); c.set_source_rgba(*ORANGE, a); c.fill()
    c.restore()


def eye(c, x, y, s, a, g):
    """spy agency icon: an eye with a scanning iris"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-60, 0); c.curve_to(-30, -40, 30, -40, 60, 0); c.curve_to(30, 40, -30, 40, -60, 0); c.close_path()
    c.set_source_rgba(*ICE, a); c.fill()
    ix = 14 * math.sin(g * 1.7)
    c.arc(ix, 0, 20, 0, 6.2832); c.set_source_rgba(*SPACE, a); c.fill(); c.arc(ix + 6, -6, 5, 0, 6.2832); c.set_source_rgba(1, 1, 1, a); c.fill()
    c.restore()


def mini_ship(c, x, y, s, a, col=ICE):
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-40, -6); c.line_to(44, -6); c.line_to(34, 10); c.line_to(-34, 10); c.close_path(); c.set_source_rgba(*col, a); c.fill()
    c.rectangle(-16, -20, 30, 14); c.fill(); c.rectangle(-2, -32, 4, 12); c.fill()
    c.restore()


def icon_tile(c, x, y, a, g, kind, label, col=ORANGE):
    glass(c, x - 95, y - 95, 190, 190, a, col)
    if kind == "ship": frigate(c, x, y + 10, 0.24, a, g)
    elif kind == "jet": fjet(c, x, y - 10, 0.95, -0.25, a)
    elif kind == "eye": eye(c, x, y - 10, 1.1, a, g)
    text(c, label, x, y + 72, 22, ICE, a, GH)


def arrow_arc(c, x0, y0, x1, y1, bend, u, a, col, w=8):
    """curved arrow drawn up to u"""
    if a <= 0 or u <= 0: return
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2 - bend
    pts = []
    for i in range(41):
        t = i / 40 * clamp(u)
        pts.append(((1 - t) ** 2 * x0 + 2 * (1 - t) * t * mx + t * t * x1, (1 - t) ** 2 * y0 + 2 * (1 - t) * t * my + t * t * y1))
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*col, a); c.set_line_width(w)
    for i, (px, py) in enumerate(pts): (c.move_to if i == 0 else c.line_to)(px, py)
    c.stroke()
    (ax, ay), (bx, by) = pts[-3], pts[-1]; an = math.atan2(by - ay, bx - ax)
    c.move_to(bx + 22 * math.cos(an), by + 22 * math.sin(an))
    c.line_to(bx + 18 * math.cos(an + 2.4), by + 18 * math.sin(an + 2.4)); c.line_to(bx + 18 * math.cos(an - 2.4), by + 18 * math.sin(an - 2.4)); c.close_path(); c.fill()


def sea_band(c, g, y0=1180, a=1.0):
    gr = cairo.LinearGradient(0, y0, 0, H); gr.add_color_stop_rgba(0, *hexc("#0B2340"), a); gr.add_color_stop_rgba(1, *SPACE, a)
    c.set_source(gr); c.rectangle(0, y0, W, H - y0); c.fill()
    for k in range(6):
        yy = y0 + 18 + k * 30; c.set_source_rgba(*SKY, 0.12 * a); c.set_line_width(2)
        for i in range(12):
            xx = (i * 110 + g * (30 + k * 8)) % (W + 110) - 60
            c.move_to(xx, yy); c.line_to(xx + 50, yy); c.stroke()


# ---------------- scenes ----------------
def s0(c, lt, d, g):
    space(c, g)
    G = cam(FAR, AUS1, seg(lt, 0.9, 3.6))
    if G.R < 900: orbit(c, G, g, 0.22 * (1 - seg(lt, 1.0, 2.2)))
    earth(c, G, g, HOT, 1, lift=6 + 6 * seg(lt, 2, 3))
    ta = wt(0, "australia's.", d)
    # Iran's list arc flies to Australia
    great_arc(c, G, TEH, SYD, seg(lt, -0.6, 0.5), 1.0 - 0.6 * seg(lt, 2.4, 3.2), SKYB)
    pin(c, G, *TEH, "IRAN", g, eout(seg(lt, -0.5, 0.0)) * (1 - seg(lt, 1.6, 2.0)), side=1, col=SKYB, dy=-120)
    sx, sy, sz = G.p(128, -38.5)
    if sz > 0: mini_ship(c, sx + 10 * math.sin(g), sy, 1.3, 1, ICE)
    ax, ay, az = G.p(134, -25)
    if az > 0: stamp(c, ax, ay, 0.8 + 0.25 * seg(lt, 1.0, 3.0), 1, "TERRORIST", 0.55 + 0.45 * seg(lt, -0.2, 0.1), ICE)
    if 0.0 < lt < 0.1: c.set_source_rgba(1, 1, 1, 0.12); c.paint()
    topfade(c, 620)
    hl(c, "A WHOLE NAVY", "ON A TERROR LIST", ORANGE, lt + 0.7)
    pop(c, 660, 650, lt, ta - 0.2, lambda a: badge(c, "AUSTRALIA'S NAVY", 0, 0, a, ORANGE))


def s1(c, lt, d, g):
    space(c, g); horizon(c, g, 0.5, 134 + lt * 0.8, -48)
    tf = wt(1, "friday,", d); tr = wt(1, "royal", d); tt = wt(1, "terrorist", d)
    sea_band(c, g, 1160, clamp(seg(lt, 0, 0.4)))
    x = lerp(-300, 470, eout(seg(lt, 0.0, 2.2)))
    frigate(c, x, 1150, 1.05, clamp(seg(lt, 0, 0.3)), g)
    topfade(c, 560)
    hl(c, "ROYAL AUSTRALIAN NAVY", "TERRORIST, SAYS IRAN", ORANGE, lt)
    pop(c, 280, 700, lt, tf - 0.1, lambda a: counter(c, 0, 0, "FRIDAY", "25 DEC", a, SKYB, w=330))
    def ldoc(a):
        listdoc(c, 0, 0, 0.82, a, "IRAN'S LIST", 4, seg(lt, tt, tt + 0.4), hot_row=3)
        stamp(c, 0, 40, 0.62, a, "TERRORIST", seg(lt, tt, tt + 0.35))
    pop(c, 720, 760, lt, tr - 0.2, ldoc)
    if tt < lt < tt + 0.12: c.set_source_rgba(1, 1, 1, 0.1); c.paint()


def s2(c, lt, d, g):
    space(c, g)
    tl = wt(2, "listed", d); tg = wt(2, "guards,", d); tm = wt(2, "military,", d); ts = wt(2, "sponsor", d)
    G = cam(AUS2, MID, seg(lt, 0.0, 1.6)) if lt < tl + 0.6 else cam(MID, IRN1, seg(lt, tl + 0.6, tl + 2.4))
    earth(c, G, g, HOT, 1, lift=8)
    # Australia's listing flies to Iran (orange = Australia acting)
    if lt > 0.5:
        great_arc(c, G, CAN, TEH, seg(lt, 0.5, tl + 0.3), 1 - 0.7 * seg(lt, tl + 1.6, tl + 2.2), ORANGE)
    pin(c, G, *TEH, "TEHRAN", g, eout(seg(lt, tl + 2.0, tl + 2.4)), side=1, col=SKYB, dy=-140)
    topfade(c, 560)
    if lt < tg - 0.3: hl(c, "WHY? AUSTRALIA", "LISTED IRAN'S GUARDS", ORANGE, lt)
    else: hl(c, "THE REVOLUTIONARY", "GUARDS", SKYB, lt - tg + 0.3)
    pop(c, 280, 640, lt, 0.3, lambda a: counter(c, 0, 0, "LAST YEAR", "2025", a, ORANGE, w=300))
    def guards(a):
        glass(c, -190, -260, 380, 400, a, SKYB)
        for i, (dx, sc) in enumerate(((-90, 0.36), (90, 0.36), (0, 0.42))):
            soldier(c, dx, 120, sc, a, g, i)
    pop(c, 250, 1000, lt, tg - 0.5, guards)
    pop(c, 250, 1190, lt, tm - 0.3, lambda a: badge(c, "PART OF IRAN'S MILITARY", 0, 0, a, SKYB, 24))
    def spons(a):
        listdoc(c, 0, 0, 0.62, a, "AUSTRALIA'S LIST", 3, seg(lt, ts, ts + 0.4), hot_row=1, rot=0.05)
    pop(c, 760, 1080, lt, ts - 0.4, spons)


def s3(c, lt, d, g):
    space(c, g); horizon(c, g, 0.5, 140 + lt * 0.6, -50)
    ts = wt(3, "spy", d); tc = wt(3, "concluded", d); tg = wt(3, "guards", d); ta = wt(3, "attacks", d)
    agency(c, 300, 1180, 0.95, clamp(seg(lt, 0, 0.35)), g)
    topfade(c, 560)
    hl(c, "AUSTRALIA'S SPIES", "POINTED AT THE GUARDS", ORANGE, lt)
    pop(c, 300, 1250, lt, ts - 0.2, lambda a: badge(c, "SPY AGENCY", 0, 0, a, ICE, 26))
    def fileb(a):
        casefile(c, 0, 0, 0.95, a, "CASE FILE")
        mx = -60 + 120 * math.sin(lt * 1.8); my = 10 * math.cos(lt * 2.3)
        magnifier(c, mx, my, 0.8, a * clamp(seg(lt, tc - 0.3, tc)), g)
    pop(c, 720, 680, lt, 0.4, fileb)
    def gtok(a):
        glass(c, -150, -170, 300, 300, a, SKYB)
        soldier(c, 0, 100, 0.4, a, g, 2)
    pop(c, 720, 1080, lt, tg - 0.4, gtok)
    # a red string line from the file to the guard
    if lt > tg - 0.1:
        u = seg(lt, tg - 0.1, tg + 0.4)
        c.set_source_rgba(*ORANGE, 0.9); c.set_line_width(6); c.set_dash([16, 10])
        c.move_to(720, 800); c.line_to(720, 800 + 110 * u); c.stroke(); c.set_dash([])
    pop(c, 470, 960, lt, ta - 0.2, lambda a: badge(c, "ATTACKS", 0, 0, a, ORANGE, 26))


def s4(c, lt, d, g):
    space(c, g); horizon(c, g, 0.5, 52 + lt * 0.6, -38)
    tb = wt(4, "breaks", d); tc = wt(4, "consequences.", d); tca = wt(4, "carry", d)
    topfade(c, 560)
    hl(c, "IRAN'S", "ANSWER", SKYB, lt)
    def q1(a):
        glass(c, -380, -120, 760, 240, a, SKYB)
        text(c, "IRAN'S FOREIGN MINISTRY", -330, -40, 28, SKYB, a, GH, align="l")
        text(c, "IT BREAKS", -330, 18, 46, ICE, a, GH, align="l")
        text(c, "INTERNATIONAL LAW", -330, 74, 46, ICE, a, GH, align="l")
    pop(c, 470, 640, lt, 0.2, q1)
    scales(c, 300, 1060, 0.9, clamp(seg(lt, tb - 0.4, tb)), seg(lt, tb, tb + 0.6) * math.sin(g * 1.2) * 0.5 + seg(lt, tb, tb + 0.6) * 0.6)
    def q2(a):
        glass(c, -210, -140, 420, 280, a, ORANGE)
        text(c, "AUSTRALIA", 0, -50, 40, ORANGE, a, GH)
        text(c, "CARRIES ALL", 0, 10, 38, ICE, a, GH)
        text(c, "CONSEQUENCES", 0, 62, 38, ICE, a, GH)
    pop(c, 690, 1040, lt, tca - 0.3, q2)


def s5(c, lt, d, g):
    space(c, g); horizon(c, g, 0.5, 40 + lt * 0.5, -40)
    tl = wt(5, "law", d); tr = wt(5, "reply", d); ta = wt(5, "america", d); tgd = wt(5, "guards.", d)
    topfade(c, 560)
    hl(c, "IRAN'S LAW:", "A REPLY FOR EVERY LIST", SKYB, lt)
    # the law book
    def law(a):
        glass(c, -170, -150, 340, 300, a, SKYB)
        listdoc(c, 0, 0, 0.62, a, "IRAN'S LAW", 3, 0, rot=0.0)
    pop(c, 540, 680, lt, 0.1, law)
    # three tokens: America lists, a country follows, Iran replies
    def tok(x, label, col, t0):
        def f(a):
            glass(c, -125, -90, 250, 180, a, col)
            text(c, label, 0, 14, 34 if len(label) < 9 else 28, col, a, GH)
        pop(c, x, 1040, lt, t0, f)
    tok(220, "AMERICA", ICE, ta - 0.4)
    tok(540, "A COUNTRY", ORANGE, ta + 0.2)
    tok(860 - 70, "IRAN", SKYB, tr - 0.5)
    # arrows: America to the country (lists the Guards), Iran back to the country (reply)
    arrow_arc(c, 300, 960, 470, 960, 70, seg(lt, ta + 0.3, ta + 0.9), 1, ICE, 6)
    arrow_arc(c, 720, 1130, 610, 1130, -70, seg(lt, tgd, tgd + 0.6), 1, SKYB, 8)
    pop(c, 540, 1230, lt, tgd + 0.2, lambda a: badge(c, "REPLY", 0, 0, a, SKYB, 26))


def s6(c, lt, d, g):
    space(c, g)
    tar = wt(6, "argentina's", d); tb = wt(6, "britain's", d); tn = wt(6, "navy", d)
    ARGV = (296, -36, 1100, 640, 840); UKV = (360, 52, 1250, 540, 880)
    if lt < tb - 0.6: G = cam(AUS1, ARGV, seg(lt, 0.0, tar))
    else: G = cam(ARGV, UKV, seg(lt, tb - 0.6, tb + 0.4))
    hot = {"AUS": ORANGE, "IRN": SKYB}
    if lt > tar - 0.3: hot["ARG"] = lerp3(LANDG, ORANGE, clamp(seg(lt, tar - 0.3, tar + 0.2)))
    if lt > tb - 0.4: hot["GBR"] = lerp3(LANDG, ORANGE, clamp(seg(lt, tb - 0.4, tb + 0.1)))
    earth(c, G, g, hot, 1, lift=8)
    pin(c, G, *BUE, "ARGENTINA", g, eout(seg(lt, tar, tar + 0.4)) * (1 - seg(lt, tb - 1.0, tb - 0.6)), side=1, dy=-150)
    pin(c, G, *LON, "BRITAIN", g, eout(seg(lt, tb + 0.3, tb + 0.7)), side=1, dy=-160)
    topfade(c, 560)
    if lt < tb - 0.4: hl(c, "LAST MONTH:", "ARGENTINA", ORANGE, lt)
    else: hl(c, "LAST MONTH:", "BRITAIN", ORANGE, lt - tb + 0.4)
    if lt < tb - 0.4:
        pop(c, 220, 1100, lt, tar + 0.2, lambda a: icon_tile(c, 0, 0, a, g, "ship", "NAVY"))
        pop(c, 440, 1100, lt, tar + 0.6, lambda a: icon_tile(c, 0, 0, a, g, "jet", "AIR FORCE"))
    else:
        t2 = tb + 0.3
        pop(c, 180, 1100, lt, t2, lambda a: icon_tile(c, 0, 0, a, g, "ship", "NAVY"))
        pop(c, 400, 1100, lt, t2 + 0.4, lambda a: icon_tile(c, 0, 0, a, g, "jet", "AIR FORCE"))
        pop(c, 620, 1100, lt, t2 + 0.9, lambda a: icon_tile(c, 0, 0, a, g, "eye", "SPY AGENCY"))


def s7(c, lt, d, g):
    space(c, g)
    tlb = wt(7, "lists", d); tsv = wt(7, "save", d)
    G = cam((360, 52, 1250, 540, 880), (470, -2, 470, 500, 880), seg(lt, 0.0, tsv + 0.6))
    if G.R < 900: orbit(c, G, g, 0.25 * seg(lt, tsv, tsv + 1.0))
    earth(c, G, g, {"AUS": ORANGE, "IRN": SKYB, "ARG": ORANGE, "GBR": ORANGE}, 1, lift=6)
    topfade(c, 600)
    hl(c, "LIST THE GUARDS,", "GET LISTED BACK", ORANGE, lt)
    if lt < tsv:
        def mirror(a):
            glass(c, -380, -110, 760, 220, a, SKYB)
            text(c, "YOU", -250, 18, 52, ORANGE, a, GH); text(c, "IRAN", 250, 18, 52, SKYB, a, GH)
            arrow_arc(c, -170, -20, 170, -20, 40, seg(lt, 0.4, 1.0), a, ORANGE, 6)
            arrow_arc(c, 170, 50, -170, 50, -40, seg(lt, tlb, tlb + 0.6), a, SKYB, 6)
        pop(c, 470, 1090, lt, 0.1, lambda a: mirror(a * (1 - seg(lt, tsv - 0.4, tsv))))
    pop(c, 540, 1100, lt, tsv + 0.2, lambda a: pill(c, "SAVE + SHARE", 0, 0, a))


def sfx(starts, durs):
    fx = [(s - 0.2, "whoosh", -26) for s in starts[1:7]]
    fx += [(starts[0] + 1.1, "stomp", -30), (starts[1] + wt(1, "terrorist", durs[1]), "stomp", -32),
           (starts[3] + wt(3, "guards", durs[3]), "crack", -34), (starts[7] + wt(7, "save", durs[7]) + 0.3, "chest", -28)]
    return fx


EP = {"voice": "wd_irannavy_en", "lines": LINES, "tempo": 1.05, "lead": 0.2, "gap": 0.25, "tail": 1.1, "cap": CAP_STYLE,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m01_tense_cinematic.mp3", "music_vol": 0.13, "sfx": sfx,
      "keys": ("iran", "navy", "terror", "australia's", "australian", "friday", "terrorist", "revolutionary", "guards", "military",
               "sponsor", "spy", "agency", "attacks", "law", "consequences", "reply", "america", "argentina's", "britain's", "air",
               "force", "lists", "back", "save", "send")}

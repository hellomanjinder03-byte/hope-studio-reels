"""World Decoded (GLOBE look): Serbia votes for president on Sun 27 Dec 2026; the favourite is a chemistry professor backed by the student list.
Sources published 27 Dec 2026: GlobeTV (00:04 UTC, citing Reuters, France 24, Euronews, Straits Times); Goa Chronicle (07:42 IST, Reuters inputs);
Newsy Today (00:12 UTC, citing Reuters, AP, EFE, Euronews). Background also in Clash Report and Pollar (26 Dec), Kyiv Post (26 Dec), Latin Times (25 Dec).
Facts used (each in 2+ sources dated 27 Dec): Serbians vote Sunday for president; over 6 million voters; Radomir Saicic, 65, chemistry professor,
Student List candidate, clear favourite, one poll (Latenta) about 77% (76.7 / 76); the Student List won a majority in the 25 October parliamentary
election, ending the rule of Aleksandar Vucic, who dominated for 12 years as prime minister and president and resigned in September; his party
(SNS) lost and is boycotting the vote; rivals Ivica Dacic (outgoing interior minister, longtime Vucic ally) and businessman Bogoljub Karic;
12 Dec blast at a munitions plant near Belgrade killed 20; a New York Times report said US intelligence assessed Russian military intelligence was
behind it, Moscow denies it; the presidency is largely ceremonial, executive power with the government and prime minister.
Dropped (one source today or older only): 1,700 injured, TNT producer, the Novi Sad canopy collapse, the runoff rule, poll hours, PM designate Soskic."""
import math, random
from mk import *
from wdg import *
from mk_eps.wd_crimeabridge import topfade, hl as _hl, pop, boom, calendar
from mk_eps.wd_starship import counter, smoke
from mk_eps.wd_aichips import badge, factory
from mk_eps.wd_irannavy import stamp, arrow_arc
from mk_eps.wd_finmissile import quote
from mk_eps.wd_pollard import bust


def hl(c, l1, l2, col2, t): _hl(c, l1, l2, col2, t, y=340)


LINES = ["Serbia votes today... and the favourite is a chemistry professor, backed by students.",
         "Radomir Saicic, 65, leads one poll with about 77 percent.",
         "In October, his student backed list won a majority in parliament, ending 12 years of Aleksandar Vucic at the top.",
         "Vucic's party lost, and now it is boycotting today's vote, sitting it out.",
         "His rivals: interior minister Ivica Dacic, a Vucic ally, and businessman Bogoljub Karic.",
         "The vote comes two weeks after a blast at an ammunition factory near Belgrade killed 20 people.",
         "A New York Times report says U.S. intelligence blames Russia's military intelligence. Moscow denies it.",
         "The president's job is mostly ceremonial. Real power sits with the prime minister. Save this, and send it to a friend."]

BEL = (20.46, 44.82); BAR = (20.26, 44.65); MOS = (37.6, 55.75); SRBC = (20.9, 44.0)
SKYB = hexc("#5AA9FF"); SLATE = hexc("#2C3646"); METAL = hexc("#C9D6E6"); PAPERW = hexc("#F4F7FB")
FAR = (5, 35, 500, 540, 860)
EUR = (18, 44, 1300, 540, 1000)
SRB1 = (20.8, 44.1, 6200, 520, 1020)
SRB2 = (20.6, 44.4, 9000, 540, 1040)
HOT = {"SRB": ORANGE}


def wt(i, word, d):
    """time in a line when a word is spoken (same formula as the captions)"""
    ws = LINES[i].replace("...", "").split(); lens = [len(w) + 2 for w in ws]; tot = sum(lens); acc = 0
    key = word.strip(".,?!':").lower()
    for w, L in zip(ws, lens):
        if w.strip(".,?!':").lower() == key: return acc / tot * d * 0.94
        acc += L
    return 0.0


# ---------------- props ----------------
def flask(c, x, y, s, a, g, fill=1.0):
    """chemistry flask with bubbling orange liquid"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    def body():
        c.move_to(-22, -110); c.line_to(-22, -40); c.line_to(-80, 60); c.curve_to(-88, 78, -78, 90, -60, 90)
        c.line_to(60, 90); c.curve_to(78, 90, 88, 78, 80, 60); c.line_to(22, -40); c.line_to(22, -110); c.close_path()
    c.save(); body(); c.clip()
    lv = 90 - 120 * clamp(fill)
    c.rectangle(-100, lv + 4 * math.sin(g * 3), 200, 200); c.set_source_rgba(*ORANGE, 0.85 * a); c.fill()
    for k in range(5):
        u = (g * 0.7 + k / 5) % 1
        c.arc(-40 + k * 20, 85 - 120 * u, 5 + 3 * k % 4, 0, 6.2832); c.set_source_rgba(*ICE, 0.7 * (1 - u) * a); c.fill()
    c.restore()
    body(); c.set_source_rgba(*ICE, a); c.set_line_width(6); c.stroke()
    rrect(c, -30, -122, 60, 14, 6); c.fill()
    c.restore()


def ballot_box(c, x, y, s, a, g, glowk=0.0):
    """glass ballot box, front on, slot on top, feet at y"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    if glowk > 0: glow(c, 0, -120, 260, ORANGE, 0.45 * glowk * a)
    rrect(c, -170, -250, 340, 250, 18); c.set_source_rgba(*hexc("#13233A"), 0.92 * a); c.fill_preserve()
    c.set_source_rgba(*ICE, 0.8 * a); c.set_line_width(4); c.stroke()
    rrect(c, -190, -276, 380, 34, 10); c.set_source_rgba(*METAL, a); c.fill()
    rrect(c, -80, -264, 160, 12, 6); c.set_source_rgba(*SPACE, a); c.fill()
    for k in range(4):   # papers inside
        c.save(); c.translate(-90 + k * 60, -50 - (k % 2) * 30); c.rotate(-0.3 + 0.2 * k)
        c.rectangle(-40, -26, 80, 52); c.set_source_rgba(*PAPERW, 0.55 * a); c.fill(); c.restore()
    text(c, "VOTE", 0, -120, 54, ICE, 0.9 * a, GH)
    c.restore()


def ballot(c, x, y, s, a, rot=0.0, mark=1.0):
    """one ballot paper with a tick"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.rectangle(-60, -80, 120, 160); c.set_source_rgba(*PAPERW, a); c.fill()
    for k in range(3):
        c.rectangle(-44, -52 + k * 44, 22, 22); c.set_source_rgba(*STEEL, a); c.set_line_width(3); c.stroke()
        c.rectangle(-12, -46 + k * 44, 60, 9); c.fill()
    if mark > 0:
        c.set_source_rgba(*ORANGE, a * clamp(mark)); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(-42, -42); c.line_to(-34, -32); c.line_to(-18, -58); c.stroke()
    c.restore()


def poll_bar(c, x, y, w, frac, a, label, col=ORANGE):
    """horizontal bar: glass track + coloured fill + live percent"""
    if a <= 0: return
    rrect(c, x, y - 34, w, 68, 34); c.set_source_rgba(*hexc("#0E1A2B"), 0.85 * a); c.fill_preserve()
    c.set_source_rgba(*ICE, 0.25 * a); c.set_line_width(2); c.stroke()
    fw = max(68, w * frac)
    rrect(c, x, y - 34, fw, 68, 34); c.set_source_rgba(*col, a); c.fill()
    text(c, f"{round(frac * 100)}%", x + fw - 24, y + 16, 44, SPACE, a, GH, align="r")
    text(c, label, x, y - 56, 26, ICE, 0.9 * a, BODY, True, align="l", track=2)


def parliament(c, x, y, s, a, g, lit=0.0):
    """parliament building with a dome, feet at y"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    col = lerp3(METAL, ORANGE, 0.0)
    c.set_source_rgba(*col, a)
    c.rectangle(-300, -20, 600, 20); c.fill(); c.rectangle(-280, -40, 560, 20); c.fill()
    for k in range(8):
        c.rectangle(-250 + k * 70, -220, 30, 180); c.fill()
    c.move_to(-300, -220); c.line_to(300, -220); c.line_to(0, -300); c.close_path(); c.fill()
    c.rectangle(-70, -340, 140, 50); c.fill()
    c.new_sub_path(); c.arc(0, -340, 90, math.pi, 0); c.close_path(); c.set_source_rgba(*lerp3(METAL, ORANGE, lit), a); c.fill()
    c.set_source_rgba(*METAL, a); c.rectangle(-4, -470, 8, 40); c.fill()
    fl = 6 * math.sin(g * 3)
    c.move_to(4, -470); c.line_to(54, -460 + fl); c.line_to(4, -440); c.close_path(); c.set_source_rgba(*ORANGE, a); c.fill()
    c.restore()


def seats(c, cx, cy, r, a, n_lit, n=40):
    """hemicycle of n seats, the first n_lit glow orange"""
    if a <= 0: return
    rows = (24, 16)
    i = 0
    for ri, cnt in enumerate(rows):
        rr = r - ri * 46
        for k in range(cnt):
            an = math.pi + math.pi * (k + 0.5) / cnt
            px, py = cx + rr * math.cos(an), cy + rr * math.sin(an)
            on = i < n_lit
            c.arc(px, py, 14, 0, 6.2832); c.set_source_rgba(*(ORANGE if on else STEEL), a * (1 if on else 0.55)); c.fill()
            i += 1


def year_bar(c, x0, x1, y, a, prog, y0=2014, y1=2026):
    """12 year bar that fills, with a rolling year"""
    if a <= 0: return
    rrect(c, x0, y - 8, x1 - x0, 16, 8); c.set_source_rgba(*STEEL, 0.45 * a); c.fill()
    rrect(c, x0, y - 8, (x1 - x0) * clamp(prog), 16, 8); c.set_source_rgba(*SKYB, a); c.fill()
    text(c, str(y0), x0, y + 54, 30, STEEL, a, GH, align="l")
    text(c, str(int(lerp(y0, y1, clamp(prog)))), x1, y + 54, 30, ICE, a, GH, align="r")


def cand_card(c, x, y, a, g, kind, name, role, col=STEEL, hot=0.0):
    """candidate card: icon + name + role (no faces)"""
    w, h = 290, 330
    glass(c, x - w / 2, y - h / 2, w, h, a, ORANGE if hot else col)
    if hot: glow(c, x, y - 60, 140, ORANGE, 0.3 * a * hot)
    if kind == "flask": flask(c, x, y - 60, 0.6, a, g)
    elif kind == "shield":
        c.save(); c.translate(x, y - 60)
        c.move_to(0, -66); c.line_to(56, -44); c.line_to(50, 20); c.curve_to(40, 50, 14, 64, 0, 72); c.curve_to(-14, 64, -40, 50, -50, 20); c.line_to(-56, -44); c.close_path()
        c.set_source_rgba(*METAL, a); c.fill(); text(c, "★", 0, 18, 54, SLATE, a, BODY); c.restore()
    elif kind == "case":
        c.save(); c.translate(x, y - 50)
        rrect(c, -70, -40, 140, 96, 12); c.set_source_rgba(*METAL, a); c.fill()
        rrect(c, -28, -62, 56, 28, 8); c.set_source_rgba(*METAL, a); c.set_line_width(8); c.stroke()
        c.rectangle(-70, -2, 140, 6); c.set_source_rgba(*SLATE, a); c.fill(); c.restore()
    text(c, name, x, y + 72, 40, ORANGE if hot else ICE, a, GH)
    text(c, role, x, y + 118, 21, ICE, 0.85 * a, BODY, True, track=2)


def newspaper(c, x, y, s, a, rot=-0.04):
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.rectangle(-230, -170, 460, 340); c.set_source_rgba(*PAPERW, a); c.fill()
    text(c, "NEW YORK TIMES", 0, -118, 34, SPACE, a, GH)
    c.set_source_rgba(*SPACE, a); c.rectangle(-200, -100, 400, 3); c.fill()
    text(c, "U.S. INTELLIGENCE:", -200, -46, 30, SPACE, a, GH, align="l")
    text(c, "RUSSIA'S MILITARY", -200, -4, 30, ORANGE, a, GH, align="l")
    text(c, "INTELLIGENCE", -200, 38, 30, ORANGE, a, GH, align="l")
    c.set_source_rgba(*STEEL, a)
    for k in range(3): c.rectangle(-200, 74 + k * 26, 400 - k * 90, 10); c.fill()
    c.restore()


def crown(c, x, y, s, a, g):
    if a <= 0: return
    c.save(); c.translate(x, y + 6 * math.sin(g * 2)); c.scale(s, s)
    c.move_to(-90, 50); c.line_to(-100, -40); c.line_to(-50, 0); c.line_to(0, -70); c.line_to(50, 0); c.line_to(100, -40); c.line_to(90, 50); c.close_path()
    c.set_source_rgba(*METAL, a); c.fill()
    for px in (-100, 0, 100): c.arc(px, -50 if px else -80, 12, 0, 6.2832); c.set_source_rgba(*SKYB, a); c.fill()
    c.restore()


def desk(c, x, y, s, a, g):
    """prime minister's desk with papers and a pen that signs"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -170, -20, 340, 30, 8); c.set_source_rgba(*METAL, a); c.fill()
    c.rectangle(-150, 10, 24, 110); c.rectangle(126, 10, 24, 110); c.fill()
    for k in range(3):
        c.save(); c.translate(-60 + k * 30, -34 - k * 6); c.rotate(-0.08 + 0.06 * k)
        c.rectangle(-60, -20, 120, 28); c.set_source_rgba(*PAPERW, a); c.fill(); c.restore()
    px = 60 + 30 * math.sin(g * 4)
    c.save(); c.translate(px, -70); c.rotate(0.7)
    rrect(c, -6, -60, 12, 70, 5); c.set_source_rgba(*ORANGE, a); c.fill(); c.restore()
    c.restore()


# ---------------- scenes ----------------
def s0(c, lt, d, g):
    space(c, g)
    G = cam(FAR, EUR, seg(lt, -0.2, 2.2)) if lt < 2.2 else cam(EUR, SRB1, seg(lt, 2.2, 4.4))
    if G.R < 900: orbit(c, G, g, 0.22 * (1 - seg(lt, 0.4, 1.6)))
    earth(c, G, g, HOT, 1, lift=6 + 8 * seg(lt, 1.5, 3))
    pin(c, G, *BEL, "BELGRADE", g, eout(seg(lt, 3.0, 3.5)), side=1, dy=-150)
    tp = wt(0, "professor,", d); ts = wt(0, "students.", d)
    topfade(c, 620)
    hl(c, "SERBIA VOTES TODAY", "A PROFESSOR LEADS", ORANGE, lt + 0.7)
    # glass tiles: ballot drops into a box, a flask (the professor), a student cap
    def boxtile(a):
        glass(c, -130, -150, 260, 300, a, ORANGE)
        ballot_box(c, 0, 120, 0.55, a, g, 0.5)
        k = (lt * 0.8) % 1
        ballot(c, 0, lerp(-170, -40, eout(k)), 0.45, a * (1 - seg(k, 0.85, 1.0)), 0.2 * math.sin(lt * 3))
    pop(c, 190, 1060, lt, -0.2, boxtile)
    def proftile(a):
        glass(c, -150, -150, 300, 300, a, ORANGE)
        flask(c, 0, -10, 0.85, a, g)
        text(c, "PROFESSOR", 0, 120, 28, ICE, a, GH)
    pop(c, 760, 1060, lt, tp - 0.35, proftile)
    pop(c, 470, 1225, lt, ts - 0.2, lambda a: badge(c, "BACKED BY STUDENTS", 0, 0, a, ORANGE, 30))


def s1(c, lt, d, g):
    space(c, g); horizon(c, g, 0.5, 21 + lt * 0.5, -30)
    tn = wt(1, "radomir", d); t6 = wt(1, "65,", d); tp = wt(1, "poll", d); t7 = wt(1, "77", d)
    topfade(c, 560)
    hl(c, "RADOMIR SAICIC", "THE FAVOURITE", ORANGE, lt)
    def prof(a):
        glass(c, -170, -210, 340, 420, a, ORANGE)
        bust(c, 0, 10, 3.0, a, ORANGE, ring=0.6)
        flask(c, 92, 120, 0.42, a, g)
        text(c, "CHEMISTRY", -40, 172, 26, ICE, a, GH)
    pop(c, 260, 760, lt, tn - 0.1, prof)
    pop(c, 700, 640, lt, t6 - 0.2, lambda a: counter(c, 0, 0, "YEARS OLD", "65", a, ORANGE, w=280))
    def bar(a):
        glass(c, -420, -130, 840, 260, a, ORANGE)
        text(c, "ONE POLL", -380, -78, 26, SKYB, a, BODY, True, align="l", track=3)
        poll_bar(c, -380, 40, 760, 0.77 * eout(seg(lt, t7 - 0.6, t7 + 0.4)), a, "SAICIC")
    pop(c, 480, 1120, lt, tp - 0.3, bar)


def s2(c, lt, d, g):
    space(c, g); horizon(c, g, 0.5, 20 + lt * 0.5, -32)
    to = wt(2, "october,", d); tm = wt(2, "majority", d); t12 = wt(2, "12", d); tv = wt(2, "aleksandar", d)
    topfade(c, 560)
    if lt < t12 - 0.4: hl(c, "OCTOBER: STUDENTS", "WON PARLIAMENT", ORANGE, lt)
    else: hl(c, "12 YEARS", "OF VUCIC ENDED", SKYB, lt - t12 + 0.4)
    pop(c, 230, 660, lt, to - 0.2, lambda a: calendar(c, 0, 0, "25", "OCTOBER", a, True))
    parliament(c, 640, 900, 0.62, clamp(seg(lt, 0, 0.35)), g, seg(lt, tm, tm + 0.6))
    # hemicycle fills: the student list takes a majority of seats
    nl = int(23 * eout(seg(lt, tm - 0.6, tm + 0.5)))
    def hemi(a):
        glass(c, -330, -170, 660, 230, a, ORANGE)
        seats(c, 0, 40, 180, a, nl)
        text(c, "MAJORITY", 0, 40, 34, ORANGE if nl > 20 else ICE, a, GH)
    pop(c, 540, 1110, lt, tm - 0.8, lambda a: hemi(a * (1 - seg(lt, t12 - 0.5, t12 - 0.1))))
    def yb(a):
        glass(c, -380, -70, 760, 150, a, SKYB)
        bust(c, -320, 10, 1.4, a, SKYB)
        year_bar(c, -260, 330, -6, a, seg(lt, t12 - 0.2, tv + 1.0))
    pop(c, 540, 1130, lt, t12 - 0.1, yb)


def s3(c, lt, d, g):
    space(c, g); horizon(c, g, 0.5, 20.5 + lt * 0.4, -30)
    tl = wt(3, "lost,", d); tb = wt(3, "boycotting", d); ts = wt(3, "sitting", d)
    topfade(c, 560)
    hl(c, "HIS PARTY", "SITS THIS ONE OUT", SKYB, lt)
    def party(a):
        glass(c, -160, -150, 320, 300, a, SKYB)
        for i, dx in enumerate((-70, 0, 70)):
            bust(c, dx, 40 - (i == 1) * 20, 1.8, a, SKYB if i == 1 else STEEL)
        text(c, "VUCIC'S PARTY", 0, 118, 24, ICE, a, GH)
    pop(c, 250, 700, lt, 0.1, party)
    stamp(c, 250, 760, 0.62, 1, "LOST", seg(lt, tl - 0.1, tl + 0.3), ICE)
    # the box waits, the party walks the other way
    ballot_box(c, 720, 1180, 0.9, clamp(seg(lt, 0.2, 0.6)), g)
    arrow_arc(c, 560, 1000, 300, 1040, -40, seg(lt, tb, tb + 0.6), 1, SKYB, 8)
    pop(c, 540, 880, lt, tb - 0.2, lambda a: badge(c, "BOYCOTT = NOT TAKING PART", 0, 0, a, SKYB, 28))


def s4(c, lt, d, g):
    space(c, g); horizon(c, g, 0.5, 21 + lt * 0.4, -30)
    tr = wt(4, "rivals:", d); ti = wt(4, "interior", d); tb = wt(4, "businessman", d)
    topfade(c, 560)
    hl(c, "3 NAMES", "ON THE BALLOT", ORANGE, lt)
    pop(c, 190, 900, lt, tr - 0.5, lambda a: cand_card(c, 0, 0, a, g, "flask", "SAICIC", "PROFESSOR", hot=1.0))
    pop(c, 490, 900, lt, ti - 0.2, lambda a: cand_card(c, 0, 0, a, g, "shield", "DACIC", "INTERIOR MINISTER"))
    pop(c, 790 - 30, 900, lt, tb - 0.2, lambda a: cand_card(c, 0, 0, a, g, "case", "KARIC", "BUSINESSMAN"))
    ta = wt(4, "ally,", d)
    pop(c, 490, 1140, lt, ta - 0.2, lambda a: badge(c, "VUCIC ALLY", 0, 0, a, SKYB, 26))
    # ballot paper slides in under the cards
    ballot(c, lerp(-200, 190, eout(seg(lt, 0, 1.2))), 1160, 0.75, 1, -0.1, seg(lt, 1.2, 1.6))


def s5(c, lt, d, g):
    space(c, g)
    tw = wt(5, "two", d); tb = wt(5, "blast", d); tbe = wt(5, "belgrade", d); tk = wt(5, "killed", d)
    G = cam(SRB1, (20.6, 44.3, 6000, 470, 830), seg(lt, 0.0, tbe + 0.5))
    earth(c, G, g, HOT, 1, lift=10)
    pin(c, G, *BEL, "BELGRADE", g, eout(seg(lt, 0.2, 0.6)), side=-1, dy=-120)
    bx, by, bz = G.p(*BAR)
    if bz > 0:
        k = seg(lt, tb, tb + 1.1)
        boom(c, bx, by, k)
        if lt > tb: glow(c, bx, by, 80, ORANGE, 0.5 + 0.2 * math.sin(g * 6))
    topfade(c, 560)
    hl(c, "2 WEEKS AGO:", "A FACTORY BLAST", ORANGE, lt)
    pop(c, 800, 660, lt, tw - 0.3, lambda a: calendar(c, 0, 0, "12", "DECEMBER", a, True))
    def fac(a):
        glass(c, -190, -150, 380, 300, a, ORANGE)
        factory(c, 0, 40, 1.1, a, g, 1 - seg(lt, tb, tb + 0.3))
        if lt > tb: smoke(c, 0, -20, lt, a * 0.9 * seg(lt, tb, tb + 0.5))
        boom(c, 0, 0, seg(lt, tb, tb + 0.8))
        text(c, "AMMUNITION", 0, 128, 24, ICE, a, GH)
    pop(c, 250, 1100, lt, tb - 0.6, fac)
    pop(c, 700, 1130, lt, tk - 0.2, lambda a: counter(c, 0, 0, "PEOPLE KILLED", "20", a, ORANGE, w=300))
    if tb < lt < tb + 0.1: c.set_source_rgba(1, 1, 1, 0.08); c.paint()


def s6(c, lt, d, g):
    space(c, g)
    tn = wt(6, "new", d); tr = wt(6, "russia's", d); tm = wt(6, "moscow", d); td = wt(6, "denies", d)
    V1 = (29, 50, 1800, 540, 960)
    G = cam((20.6, 44.3, 6000, 470, 830), V1, seg(lt, 0.0, 1.4))
    earth(c, G, g, {"SRB": ORANGE, "RUS": SLATE}, 1, lift=8)
    great_arc(c, G, MOS, BAR, seg(lt, tr - 0.3, tr + 0.8), 0.9, SKYB)
    pin(c, G, *MOS, "MOSCOW", g, eout(seg(lt, tm - 0.3, tm + 0.1)), side=1, col=SKYB, dy=-120)
    topfade(c, 560)
    hl(c, "WHO DID IT?", "A CLAIM, AND A DENIAL", SKYB, lt)
    pop(c, 330, 760, lt, tn - 0.3, lambda a: newspaper(c, 0, 0, 0.82, a))
    def deny(a):
        quote(c, 0, 0, 420, "MOSCOW", "WE DID", "NOT DO IT", a, SKYB)
    pop(c, 680, 1120, lt, tm - 0.1, deny)
    stamp(c, 720, 1040, 0.55, 1, "DENIES", seg(lt, td, td + 0.3), SKYB, rot=0.12)


def s7(c, lt, d, g):
    space(c, g)
    tc = wt(7, "ceremonial.", d); tp = wt(7, "prime", d); tsv = wt(7, "save", d)
    G = cam((20.8, 44.1, 3600, 540, 700), FAR, seg(lt, tsv - 1.4, tsv + 1.2))
    if G.R < 900: orbit(c, G, g, 0.25 * seg(lt, tsv, tsv + 1.0))
    earth(c, G, g, HOT, 1, lift=8)
    topfade(c, 600)
    hl(c, "PRESIDENT VS", "PRIME MINISTER", ORANGE, lt)
    fade = 1 - seg(lt, tsv - 0.6, tsv - 0.1)
    def pres(a):
        glass(c, -190, -180, 380, 360, a, STEEL)
        crown(c, 0, -40, 0.9, a, g)
        text(c, "PRESIDENT", 0, 86, 30, ICE, a, GH)
        text(c, "MOSTLY CEREMONIAL", 0, 132, 20, STEEL, a, BODY, True, track=2)
    pop(c, 260, 1040, lt, 0.1, lambda a: pres(a * fade))
    def pm(a):
        glass(c, -190, -180, 380, 360, a, ORANGE)
        desk(c, 0, -10, 0.8, a, g)
        text(c, "PRIME MINISTER", 0, 86, 30, ORANGE, a, GH)
        text(c, "REAL POWER", 0, 132, 20, ICE, a, BODY, True, track=2)
    pop(c, 690, 1040, lt, tp - 0.3, lambda a: pm(a * fade))
    pop(c, 540, 1180, lt, tsv + 0.1, lambda a: pill(c, "SAVE + SHARE", 0, 0, a))


def sfx(starts, durs):
    fx = [(s - 0.2, "whoosh", -27) for s in starts[1:8]]
    fx += [(starts[3] + wt(3, "lost,", durs[3]), "stomp", -32),
           (starts[5] + wt(5, "blast", durs[5]), "crack", -30),
           (starts[6] + wt(6, "denies", durs[6]), "stomp", -33),
           (starts[7] + wt(7, "save", durs[7]) + 0.3, "chest", -28)]
    return fx


EP = {"voice": "wd_serbiavote_en", "lines": LINES, "tempo": 1.1, "lead": 0.2, "gap": 0.2, "tail": 1.0, "cap": CAP_STYLE,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m01_tense_cinematic.mp3", "music_vol": 0.12, "sfx": sfx,
      "keys": ("serbia", "votes", "today", "chemistry", "professor,", "students.", "saicic,", "65,", "77", "october,", "majority",
               "parliament,", "12", "vucic", "boycotting", "rivals:", "dacic,", "karic.", "blast", "belgrade", "20",
               "intelligence", "russia's", "denies", "ceremonial.", "prime", "minister.", "save", "send")}

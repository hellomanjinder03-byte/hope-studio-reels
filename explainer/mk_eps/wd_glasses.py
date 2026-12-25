"""World Decoded (GLOBE look): a Dutch court stops Meta selling its smart glasses in the Netherlands (25 Dec 2026).
Sources published 25 Dec 2026: Business Standard (Reuters, Sterling and Meijer, 9:22 AM IST) "Netherlands orders Meta to halt smart glasses
sales over privacy risks"; The Nation, Pakistan (news wire, 25 Dec) "Meta ordered to halt sales of smart glasses in the Netherlands";
Interaksyon / Philstar (Reuters, 25 Dec); SBS Morning Wide (25 Dec, KST). Backed by AP via PBS NewsHour and Al Jazeera (24 Dec).
Facts used (each in at least two of the 25 Dec sources): Amsterdam District Court interim ruling on Thursday 24 Dec; Meta must immediately
halt sales of its smart glasses in the Netherlands; discreet design + ineffective recording light make covert filming easier; Meta barred
from processing recordings of people living in the Netherlands or using them to train AI; 100,000 euros a day for non compliance, capped
at 10 million euros, starting 18 January; brought by Consumentenbond, Offlimits and The Firewall; Meta disagrees, says the ruling rests on
an incorrect assessment, will appeal; wider scrutiny: French probe, Texas and California, temporary ban in Pakistan's Punjab province,
South Korea privacy guidelines, Norway proposed restrictions in public spaces.
Dropped (single source): owners may keep wearing them (BBC via Yahoo), 7 million sold (AP only), 18% sold in Western Europe (on screen
not needed)."""
import math, random
from mk import *
from wdg import *
from mk_eps.wd_crimeabridge import topfade, hl as _hl, pop, label_at
from mk_eps.wd_starship import counter
from mk_eps.wd_polandcash import padlock


def hl(c, l1, l2, col2, t): _hl(c, l1, l2, col2, t, y=340)


LINES = ["The Netherlands just stopped Meta selling its smart glasses... because they can film you without you knowing.",
         "On Thursday, a court in Amsterdam ordered the sales to stop, right away.",
         "They look like normal glasses... and the recording light, which shows the camera is on, is too easy to miss.",
         "Meta also can't use recordings of people there to teach its AI.",
         "From January 18th, every day it ignores the order costs 100,000 euros... up to 10 million.",
         "Meta says the ruling is wrong, and will appeal.",
         "And it's not just the Dutch. France, Norway, South Korea, and parts of the US and Pakistan are looking at these glasses too.",
         "Save this, and send it to a friend who wears smart glasses."]

NL = (5.3, 52.2); AMS = (4.9, 52.37)
FAR = (0, 44, 900, 540, 950)
NLC = (5.3, 52.0, 5200, 540, 1000)
NLC2 = (5.0, 52.2, 7200, 540, 1040)
SKYB = hexc("#5AA9FF"); RED_ = hexc("#FF3B3B"); FRAME = hexc("#33435C"); LENS = hexc("#0B1420")
HOT = {"NLD": ORANGE}


def wt(i, word, d):
    """time in a line when a word is spoken (same formula as the captions)"""
    ws = LINES[i].replace("...", "").split(); lens = [len(w) + 2 for w in ws]; tot = sum(lens); acc = 0
    for w, L in zip(ws, lens):
        if w.strip(".,?!").lower() == word.strip(".,?!").lower(): return acc / tot * d * 0.94
        acc += L
    return 0.0


# ---------------- props ----------------
def badge(c, s, x, y, a, col=ORANGE, size=28):
    font(c, GH, size); tw = c.text_extents(s)[4]
    rrect(c, x - tw / 2 - 30, y - 30, tw + 60, 60, 30); c.set_source_rgba(*col, a); c.fill(); text(c, s, x, y + 11, size, SPACE, a, GH)


def glasses(c, x, y, s, a, g=0.0, light=0.0, cam_on=1.0, cone=0.0, cone_ang=0.0):
    """smart glasses, front view, centre at (x, y). light = recording dot brightness, cone = filming cone"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    if cone > 0:   # filming cone from the camera lens
        c.save(); c.translate(-215, -78); c.rotate(cone_ang)
        gr = cairo.LinearGradient(0, 0, 0, 620); gr.add_color_stop_rgba(0, *ORANGE, 0.45 * cone * a); gr.add_color_stop_rgba(1, *ORANGE, 0)
        c.move_to(0, 0); c.line_to(-210, 620); c.line_to(210, 620); c.close_path(); c.set_source(gr); c.fill()
        c.restore()
    c.save(); c.scale(1, 0.12); glow(c, 0, 1100, 320, (0, 0, 0), 0.5 * a); c.restore()
    # temples (side arms) going back
    c.set_source_rgba(*FRAME, a); c.set_line_width(22); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for sx in (-1, 1):
        c.move_to(sx * 268, -70); c.line_to(sx * 300, -95); c.stroke()
    # lenses
    for sx in (-1, 1):
        rrect(c, sx * 148 - 118, -92, 236, 170, 58)
        gr = cairo.LinearGradient(0, -92, 0, 78); gr.add_color_stop_rgba(0, *hexc("#24364E"), a); gr.add_color_stop_rgba(1, *LENS, a)
        c.set_source(gr); c.fill_preserve()
        c.set_source_rgba(*FRAME, a); c.set_line_width(26); c.stroke()
        # moving reflection
        u = (g * 0.35 + (0.3 if sx > 0 else 0)) % 1
        c.save(); rrect(c, sx * 148 - 108, -82, 216, 150, 50); c.clip()
        c.set_source_rgba(*ICE, 0.13 * a); c.move_to(sx * 148 - 160 + 320 * u, -92); c.line_to(sx * 148 - 110 + 320 * u, -92)
        c.line_to(sx * 148 - 190 + 320 * u, 80); c.line_to(sx * 148 - 240 + 320 * u, 80); c.close_path(); c.fill(); c.restore()
    # bridge
    c.set_source_rgba(*FRAME, a); c.set_line_width(22); c.move_to(-34, -40); c.curve_to(-14, -64, 14, -64, 34, -40); c.stroke()
    # rim highlight
    for sx in (-1, 1):
        rrect(c, sx * 148 - 131, -105, 262, 196, 66); c.set_source_rgba(*ICE, 0.18 * a); c.set_line_width(2); c.stroke()
    # camera lens (left corner)
    c.arc(-215, -78, 15, 0, 6.2832); c.set_source_rgba(*hexc("#2E3C52"), a); c.fill()
    c.arc(-215, -78, 9, 0, 6.2832); c.set_source_rgba(*SKY, 0.75 * a * cam_on); c.fill()
    c.arc(-218, -81, 3, 0, 6.2832); c.set_source_rgba(1, 1, 1, 0.9 * a); c.fill()
    # recording light (right corner): small and faint
    c.arc(215, -78, 6, 0, 6.2832); c.set_source_rgba(*lerp3(hexc("#3A2A2A"), RED_, light), a); c.fill()
    if light > 0.6: glow(c, 215, -78, 16, RED_, 0.35 * light * a)
    c.restore()


def bystander(c, x, y, s, a, g, i=0):
    person(c, x, y, s, {"top": hexc("#3A4658"), "smile": 0.1}, a=a, rim=SKY)


def court(c, x, y, s, a):
    """generic courthouse: steps, columns, pediment"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    glow(c, 0, -160, 360, SKY, 0.16 * a)
    c.set_source_rgba(*hexc("#C9D6E6"), a)
    for k in range(3): c.rectangle(-230 + k * 18, -12 + k * 14 - 28, 460 - k * 36, 14); c.fill()
    c.set_source_rgba(*ICE, a)
    c.rectangle(-210, -230, 420, 26); c.fill()
    for k in range(6): c.rectangle(-190 + k * 72, -204, 28, 166); c.fill()
    c.rectangle(-220, -40, 440, 16); c.fill()
    c.move_to(-230, -230); c.line_to(0, -320); c.line_to(230, -230); c.close_path(); c.fill()
    c.arc(0, -262, 18, 0, 6.2832); c.set_source_rgba(*SPACE, 0.55 * a); c.fill()
    c.restore()


def gavel(c, x, y, s, a, hit=0.0):
    """gavel swinging down onto its block; hit 0 = raised, 1 = struck"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -90, 40, 180, 34, 8); c.set_source_rgba(*hexc("#8A5A3C"), a); c.fill()
    c.save(); c.translate(150, 6); c.rotate(0.9 * (1 - ease(hit)))
    c.set_source_rgba(*hexc("#A8714B"), a); rrect(c, -150, -8, 150, 16, 8); c.fill()
    rrect(c, -190, -40, 80, 70, 12); c.set_source_rgba(*hexc("#B97E55"), a); c.fill()
    c.set_source_rgba(*ICE, 0.3 * a); c.rectangle(-190, -26, 80, 6); c.fill(); c.rectangle(-190, 12, 80, 6); c.fill()
    c.restore()
    c.restore()


def clip_card(c, x, y, s, a, g, i):
    """a small video clip tile"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(0.15 * math.sin(g * 2 + i)); c.scale(s, s)
    rrect(c, -46, -32, 92, 64, 10); c.set_source_rgba(*hexc("#22324A"), a); c.fill_preserve(); c.set_source_rgba(*ICE, 0.6 * a); c.set_line_width(2); c.stroke()
    c.move_to(-12, -16); c.line_to(18, 0); c.line_to(-12, 16); c.close_path(); c.set_source_rgba(*ICE, a); c.fill()
    c.restore()


def ai_chip(c, x, y, s, a, g, blocked=0.0):
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    glow(c, 0, 0, 220, SKYB, 0.3 * a * (1 - 0.7 * blocked))
    c.set_source_rgba(*STEEL, a); c.set_line_width(8)
    for k in range(5):
        o = -72 + k * 36
        for (x1, y1, x2, y2) in ((o, -110, o, -136), (o, 110, o, 136), (-110, o, -136, o), (110, o, 136, o)):
            c.move_to(x1, y1); c.line_to(x2, y2); c.stroke()
    rrect(c, -110, -110, 220, 220, 26); c.set_source_rgba(*hexc("#132238"), a); c.fill_preserve()
    c.set_source_rgba(*lerp3(SKYB, STEEL, blocked), a); c.set_line_width(5); c.stroke()
    text(c, "AI", 0, 34, 100, lerp3(ICE, STEEL, blocked), a, GH)
    c.restore()


def euro_coin(c, x, y, s, a):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.save(); c.scale(1, 0.32); c.arc(0, 0, 70, 0, 6.2832); c.restore(); c.set_source_rgba(*hexc("#8D9AAE"), a); c.fill()
    c.save(); c.translate(0, -8); c.scale(1, 0.32); c.arc(0, 0, 70, 0, 6.2832); c.restore(); c.set_source_rgba(*ICE, a); c.fill()
    c.restore()


def calendar(c, x, y, s, a, top="JAN", big="18"):
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -120, -130, 240, 260, 22); c.set_source_rgba(*ICE, a); c.fill()
    c.save(); rrect(c, -120, -130, 240, 80, 22); c.clip(); c.set_source_rgba(*ORANGE, a); c.paint(); c.restore()
    text(c, top, 0, -72, 44, SPACE, a, GH)
    text(c, big, 0, 80, 130, SPACE, a, GH)
    c.restore()


def quote_card(c, x, y, a, who, line, stamp=0.0):
    if a <= 0: return
    c.save(); c.translate(x, y)
    glass(c, -360, -120, 720, 240, a, STEEL)
    text(c, who, -310, -40, 34, STEEL, a, GH, align="l")
    text(c, line, -310, 40, 48, ICE, a, GH, align="l")
    c.restore()


def up_arrow(c, x, y, s, a, g):
    if a <= 0: return
    c.save(); c.translate(x, y - 10 * math.sin(g * 3)); c.scale(s, s)
    c.move_to(0, -120); c.line_to(90, -20); c.line_to(36, -20); c.line_to(36, 110); c.line_to(-36, 110); c.line_to(-36, -20); c.line_to(-90, -20); c.close_path()
    c.set_source_rgba(*ORANGE, a); c.fill()
    c.restore()


# ---------------- scenes ----------------
def s0(c, lt, d, g):
    space(c, g)
    G = cam(FAR, NLC, seg(lt, 0.0, 3.2))
    orbit(c, G, g, 0.22 * (1 - seg(lt, 1.6, 2.6)))
    earth(c, G, g, HOT, 1, lift=6 + 6 * seg(lt, 2, 3))
    pin(c, G, *NL, "NETHERLANDS", g, eout(seg(lt, 2.6, 3.1)), side=1, dy=-120)
    topfade(c, 600)
    hl(c, "SMART GLASSES", "SALES STOPPED", ORANGE, lt + 0.7)
    tf = wt(0, "film", d)
    pop(c, 330, 1090, lt, -0.6, lambda a: (glass(c, -250, -130, 500, 260, a), glasses(c, 0, 20, 0.7, a, g, 0.25 + 0.15 * math.sin(g * 6), cone=0.6, cone_ang=0.5 + 0.2 * math.sin(g))))
    pop(c, 770, 1020, lt, 1.6, lambda a: badge(c, "META GLASSES", 0, 0, a, ICE))
    pop(c, 770, 1110, lt, tf, lambda a: badge(c, "CAN FILM YOU", 0, 0, a))


def s1(c, lt, d, g):
    space(c, g)
    G = cam(NLC, NLC2, seg(lt, 0, d))
    earth(c, G, g, HOT, 1, lift=10)
    pin(c, G, *AMS, "AMSTERDAM", g, eout(seg(lt, 0.3, 0.7)), side=-1, dy=-110)
    topfade(c, 560)
    hl(c, "AMSTERDAM COURT", "THURSDAY 24 DEC", ORANGE, lt)
    th = wt(1, "stop", d)
    pop(c, 760, 1130, lt, 0.5, lambda a: (glass(c, -190, -130, 380, 230, a), court(c, 0, 70, 0.62, a)))
    pop(c, 300, 1130, lt, 0.8, lambda a: (glass(c, -190, -130, 380, 230, a), gavel(c, -40, 0, 1.0, a, seg(lt, th - 0.35, th))))
    pop(c, 540, 680, lt, th, lambda a: badge(c, "STOP SELLING NOW", 0, 0, a))
    if 0 < lt - th < 0.18: c.set_source_rgba(1, 1, 1, 0.12 * (1 - (lt - th) / 0.18)); c.paint()


def s2(c, lt, d, g):
    space(c, g); horizon(c, g, 0.55, 5 + lt, -38)
    topfade(c, 520)
    hl(c, "LOOKS LIKE", "NORMAL GLASSES", ORANGE, lt)
    tl = wt(2, "recording", d); tm = wt(2, "miss.", d) or wt(2, "miss", d)
    blink = 0.35 + 0.15 * math.sin(g * 5)
    sc = 1.15 + 0.2 * ease(seg(lt, tl, tl + 1.0))
    ox = lerp(0, -100, ease(seg(lt, tl, tl + 1.0)))   # slide so the light comes to the middle
    glasses(c, 540 + ox, 860, sc, clamp(seg(lt, 0, 0.4)), g, blink)
    if lt > tl + 0.8:   # magnifier ring around the recording light
        k = eout(seg(lt, tl + 0.8, tl + 1.3)); lx = 540 + ox + 215 * sc; ly = 860 - 78 * sc
        c.new_sub_path(); c.arc(lx, ly, 70 * k, 0, 6.2832); c.set_source_rgba(*ORANGE, k); c.set_line_width(6); c.stroke()
        c.set_line_width(14); c.move_to(lx + 50 * k, ly + 50 * k); c.line_to(lx + 110 * k, ly + 110 * k); c.stroke()
        pop(c, min(lx, 700), 1120, lt, tl + 1.2, lambda a: (glass(c, -230, -70, 460, 140, a), text(c, "RECORDING LIGHT", 0, -6, 34, ICE, a, GH),
                                                            text(c, "SHOWS THE CAMERA IS ON", 0, 34, 22, ICE, 0.8 * a, BODY, True, track=2)))
    pop(c, 540, 600, lt, max(tm - 0.3, tl + 2.0), lambda a: badge(c, "TOO EASY TO MISS", 0, 0, a))


def s3(c, lt, d, g):
    space(c, g); horizon(c, g, 0.5, 6 + lt, -38)
    topfade(c, 520)
    hl(c, "NO AI TRAINING", "ON DUTCH CLIPS", ORANGE, lt)
    tb = wt(3, "teach", d)
    glasses(c, 290, 860, 0.5, clamp(seg(lt, 0, 0.35)), g, 0.4)
    ai_chip(c, 800, 860, 0.85, clamp(seg(lt, 0.2, 0.55)), g, seg(lt, tb, tb + 0.4))
    for i in range(5):   # clips stream from the glasses toward the AI chip, stopped at the wall
        u = ((lt * 0.7 + i / 5) % 1)
        x = lerp(470, 690, u); wall = 560
        if lt > tb and x > 590: continue
        clip_card(c, x, 860 + 40 * math.sin(u * 6.28 + i), 0.9, clamp(seg(lt, 0.3, 0.6)) * clamp(u * 5) * clamp((1 - u) * 5), g, i)
    if lt > tb:
        k = eout(seg(lt, tb, tb + 0.35))
        c.set_source_rgba(*ORANGE, k); rrect(c, 588, 860 - 200 * k, 24, 400 * k, 10); c.fill()
        pop(c, 600, 1120, lt, tb + 0.1, lambda a: padlock(c, 0, 0, 0.7, a, 1.0))


def s4(c, lt, d, g):
    space(c, g)
    G = cam((5.0, 52.2, 7200, 540, 1150), (5.2, 52.1, 6200, 540, 1150), seg(lt, 0, d))
    earth(c, G, g, HOT, 0.5, dim=0.35)
    topfade(c, 520)
    hl(c, "100,000 EUROS", "EVERY DAY", ORANGE, lt)
    t100 = wt(4, "costs", d); t10 = wt(4, "10", d)
    pop(c, 270, 690, lt, 0.2, lambda a: calendar(c, 0, 0, 0.85, a))
    days = 1 + int(99 * ease(seg(lt, t100, d)))
    tot = min(10_000_000, days * 100_000) if lt > t100 else 0
    pop(c, 690, 690, lt, t100 - 0.2, lambda a: counter(c, 0, 0, "DAYS IGNORED", days, a, ICE, w=380))
    # coin stack grows
    n = int(9 * ease(seg(lt, t100, d)))
    for k in range(n): euro_coin(c, 540 + 8 * math.sin(k * 1.7), 1190 - k * 20, 1.0, 1.0)
    # cap bar
    if lt > t100:
        a = clamp(seg(lt, t100, t100 + 0.3)); glass(c, 120, 850, 840, 120, a)
        fr = tot / 10_000_000
        rrect(c, 160, 910, 760 * max(0.01, fr), 30, 15); c.set_source_rgba(*ORANGE, a); c.fill()
        rrect(c, 160, 910, 760, 30, 15); c.set_source_rgba(*ICE, 0.4 * a); c.set_line_width(2); c.stroke()
        text(c, f"{tot:,} EUROS", 160, 895, 30, ICE, a, GH, align="l")
        text(c, "CAP 10 MILLION", 920, 895, 24, ORANGE, a * clamp(seg(lt, t10 - 0.3, t10)), BODY, True, align="r", track=2)


def s5(c, lt, d, g):
    space(c, g)
    G = cam((5.2, 52.1, 6200, 540, 1100), (5.2, 52.1, 5600, 540, 1100), seg(lt, 0, d))
    earth(c, G, g, HOT, 0.5, dim=0.35)
    topfade(c, 520)
    hl(c, "META WILL", "APPEAL", ORANGE, lt)
    pop(c, 540, 720, lt, 0.1, lambda a: quote_card(c, 0, 0, a, "META SAYS", "THE RULING IS WRONG"))
    ta = wt(5, "appeal.", d)
    up_arrow(c, 540, 1060, 0.9, clamp(seg(lt, ta - 0.4, ta)), g)
    pop(c, 540, 1190, lt, ta - 0.2, lambda a: badge(c, "APPEAL", 0, 0, a))


WATCH = [("france,", (2.4, 46.6), "FRANCE", 1, 120), ("norway,", (9.0, 61.0), "NORWAY", -1, -110), ("korea,", (127.8, 36.4), "SOUTH KOREA", -1, -100),
         ("pakistan", (72.7, 31.2), "PUNJAB, PAKISTAN", -1, 110)]
US_PTS = [((-99.0, 31.0), "TEXAS", -1, 120), ((-119.5, 37.0), "CALIFORNIA", 1, -110)]


def s6(c, lt, d, g):
    space(c, g)
    tus = wt(6, "us", d)
    v0 = (5.3, 52.0, 2400, 540, 980); v1 = (62, 42, 520, 540, 960); v2 = (-60, 40, 470, 540, 960); v3 = (-96, 36, 900, 540, 1000)
    if lt < tus - 0.6: G = cam(v0, v1, seg(lt, 0, 2.0))
    elif lt < tus + 0.6: G = cam(v1, v2, seg(lt, tus - 0.6, tus + 0.6))
    else: G = cam(v2, v3, seg(lt, tus + 0.6, tus + 1.6))
    hot = dict(HOT)
    for w, ll, nm, side, dy in WATCH:
        if lt > min(wt(6, w, d), wt(6, "korea,", d) + 0.5) - 0.2: hot[{"FRANCE": "FRA", "NORWAY": "NOR", "SOUTH KOREA": "KOR", "PUNJAB, PAKISTAN": "PAK"}[nm]] = SKYB
    if lt > tus - 0.2: hot["USA"] = SKYB
    earth(c, G, g, hot, 1, lift=6)
    for w, ll, nm, side, dy in WATCH:
        t0 = wt(6, w, d) - 0.2
        if nm == "PUNJAB, PAKISTAN": t0 = wt(6, "korea,", d) + 0.05
        if lt > t0:
            fo = 1 - seg(lt, tus - 0.5, tus - 0.1)
            if fo > 0:
                great_arc(c, G, NL, ll, seg(lt, t0, t0 + 0.5), 0.8 * fo, SKYB)
                pin(c, G, *ll, nm, g, eout(seg(lt, t0 + 0.3, t0 + 0.6)) * fo, side=side, col=SKYB, dy=dy)
    pin(c, G, *NL, "", g, 1.0)
    for ll, nm, side, dy in US_PTS:
        pin(c, G, *ll, nm, g, eout(seg(lt, tus + 1.0, tus + 1.4)), side=side, col=SKYB, dy=dy)
    topfade(c, 640)
    hl(c, "NOT JUST", "THE DUTCH", ORANGE, lt)


def s7(c, lt, d, g):
    space(c, g)
    G = cam((5.3, 52.0, 2400, 540, 1000), (-10, 35, 430, 540, 900), seg(lt, 0, 2.2)); orbit(c, G, g, 0.25 * seg(lt, 1.0, 2.0))
    earth(c, G, g, HOT, 1, dim=.85)
    an = 2.6 - lt * 1.0
    gx = G.cx + G.R * 1.3 * math.cos(an); gy = G.cy - G.R * 0.4 * math.sin(an) - 60
    if 140 < gx < 860: glasses(c, gx, gy, 0.3, seg(lt, 0.8, 1.2), g, 0.5)
    topfade(c, 620)
    hl(c, "ARE YOU BEING", "FILMED?", ORANGE, lt)
    pop(c, 540, 1110, lt, 0.6, lambda a: pill(c, "SAVE + SHARE", 0, 0, a))
    glass(c, 240, 1180, 600, 100, clamp(seg(lt, 1.0, 1.3)))
    text(c, "SEND IT TO A FRIEND", 540, 1222, 28, ICE, clamp(seg(lt, 1.0, 1.3)), BODY, True, track=2)
    text(c, "WHO WEARS SMART GLASSES", 540, 1260, 28, ICE, clamp(seg(lt, 1.0, 1.3)), BODY, True, track=2)


def sfx(starts, durs):
    fx = [(s - 0.2, "whoosh", -24) for s in starts[2:]]
    th = starts[1] + wt(1, "stop", durs[1])
    fx += [(th, "stomp", -30), (starts[3] + wt(3, "teach", durs[3]), "crack", -32),
           (starts[4] + wt(4, "costs", durs[4]), "coins_pour", -33), (starts[7] + 0.6, "chest", -28)]
    return fx


EP = {"voice": "wd_glasses_en", "lines": LINES, "tempo": 1.0, "lead": 0.2, "gap": 0.25, "tail": 0.9, "cap": CAP_STYLE,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m01_tense_cinematic.mp3", "music_vol": 0.13, "sfx": sfx,
      "keys": ("netherlands", "meta", "smart", "glasses", "film", "thursday", "amsterdam", "court", "stop", "normal", "recording", "light",
               "camera", "miss", "ai", "teach", "january", "18th", "euros", "million", "wrong", "appeal", "dutch", "france", "norway",
               "south", "korea", "us", "pakistan", "save", "send")}

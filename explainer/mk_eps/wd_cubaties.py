"""World Decoded (GLOBE look): Cuba cuts diplomatic ties with the United States (announced Mon 28 Dec 2026, reported 29 Dec).
Sources dated 29 Dec 2026: The Defense Post, ABC7 New York, Brussels Signal, Khaama Press, UNN, WLT Report (plus AP via NBC Miami,
AFP via Times of Israel, BNO, HNGN, all 28 Dec).
Facts used (each in 2+ of them): Cuba's foreign minister Bruno Rodriguez announced Cuba is severing diplomatic relations with the US
hours after US jets struck a military site in Havana's port; Cuba says one person was hurt; Trump says the site built and tested attack
drones, Cuba denies having offensive weapons (neither verified); Cuba orders US diplomats to leave, a deadline will be set (no date);
Cuba suspends flights that return Cuban migrants from the US; UN chief Guterres called the attack a violation of international law and
urged restraint; the UN Security Council holds an emergency meeting on 29 Dec (requested by Russia and China, Cuba asked too);
history: the US broke relations in January 1961, restored in July 2015 (54 years, Brussels Signal 29 Dec + HNGN 28 Dec + Defense Post
29 Dec for 2015). Geography: Havana is under 200 km from Florida (Key West about 170 km).
Dropped (one source): the 96 hour departure window, FAA airspace closure, 6,000 residents, Switzerland as protecting power."""
import math
from mk import *
from wdg import *
from mk_eps.wd_crimeabridge import topfade, hl as _hl, pop, drone, boom
from mk_eps.wd_aichips import badge, gc, no_sign
from mk_eps.wd_finmissile import quote
from mk_eps.wd_irannavy import stamp
from mk_eps.wd_gpsspoof import plane_top
from mk_eps.wd_unleader import council
from mk_eps.wd_cubastrike import fighter, bomb, shipyard, person

def hl(c, l1, l2, col2, t): _hl(c, l1, l2, col2, t, y=340)


LINES = ["Two neighbours, under 200 kilometres apart, just stopped talking. Cuba has cut diplomatic ties with America.",
         "Diplomatic ties are the official link between governments... embassies, ambassadors, a direct line.",
         "It came hours after US jets struck a military site in Havana's port. Cuba says one person was hurt.",
         "Trump says it built attack drones. Cuba denies having such weapons.",
         "Now Cuba is ordering American diplomats out, with a deadline still to be set.",
         "It also stopped the flights that return Cuban migrants from the US.",
         "The UN chief calls the strike a violation of international law. The Security Council, the UN's top peace body, meets today.",
         "Last time they cut ties, in 1961, the silence lasted 54 years. How long this time?"]

SKYB = hexc("#5AA9FF"); SLATE = hexc("#2C3646"); METAL = hexc("#C9D6E6"); DARKP = hexc("#0B1626")
HAV = (-82.36, 23.13); KW = (-81.78, 24.56); DC = (-77.04, 38.9); MIA = (-80.19, 25.77); NYC = (-73.97, 40.75)
USAC = hexc("#2F5A86")
HOT = {"CUB": ORANGE, "USA": USAC}
FAR = (-74, 18, 760, 540, 900)
LINK = (-80.5, 30.5, 1450, 540, 880)


def wt(i, word, d):
    ws = LINES[i].replace("...", "").split(); lens = [len(w) + 2 for w in ws]; tot = sum(lens); acc = 0
    key = word.strip(".,?!':").lower()
    for w, L in zip(ws, lens):
        if w.strip(".,?!':").lower() == key: return acc / tot * d * 0.94
        acc += L
    return 0.0


# ---------------- props ----------------
def arc_xy(G, a, b, t):
    lo, la = gc(a, b, t); x, y, z = G.p(lo, la); h = 1 + 0.12 * math.sin(math.pi * t)
    return G.cx + (x - G.cx) * h, G.cy + (y - G.cy) * h, z


def tie_line(c, G, g, snap, a=1.0):
    """the glowing Havana to Washington link; snap 0..1 breaks it in the middle"""
    if a <= 0: return
    if snap <= 0:
        great_arc(c, G, HAV, DC, 1.0, a, ICE)
        for k in range(3):   # messages travelling both ways
            u = (g * 0.45 + k / 3) % 1
            for t in (u, 1 - u):
                x, y, z = arc_xy(G, HAV, DC, t)
                if z > 0: glow(c, x, y, 26, ICE, 0.9 * a); c.arc(x, y, 6, 0, 6.2832); c.set_source_rgba(*ICE, a); c.fill()
        return
    k = ease(snap); half = 0.5 - 0.12 * k
    great_arc(c, G, HAV, DC, half, a * (1 - 0.6 * k), ORANGE)
    great_arc(c, G, DC, HAV, half, a * (1 - 0.6 * k), SKYB)
    mx, my, _ = arc_xy(G, HAV, DC, 0.5)
    boom(c, mx, my, snap, a)


def building(c, x, y, s, a, col, g, door=0.0, flag=True):
    """an embassy: steps, four columns, pediment, a flag pole; door 0..1 = closed amount"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    glow(c, 0, -140, 260, col, 0.16 * a)
    c.set_source_rgba(*METAL, a)
    for k in range(2): c.rectangle(-150 + k * 14, -16 - k * 14, 300 - k * 28, 16); c.fill()
    c.set_source_rgba(*hexc("#22344C"), a); c.rectangle(-120, -200, 240, 172); c.fill()
    c.set_source_rgba(*ICE, a)
    for k in range(4): c.rectangle(-110 + k * 64, -200, 22, 172); c.fill()
    c.rectangle(-136, -222, 272, 24); c.fill()
    c.move_to(-146, -222); c.line_to(0, -290); c.line_to(146, -222); c.close_path(); c.set_source_rgba(*col, a); c.fill()
    # door
    c.set_source_rgba(*hexc("#FFD9A0"), a * (1 - door)); c.rectangle(-24, -110, 48, 82); c.fill()
    c.set_source_rgba(*SLATE, a); c.rectangle(-24, -110, 48 * door, 82); c.fill()
    if flag:
        c.set_source_rgba(*METAL, a); c.set_line_width(4); c.move_to(0, -290); c.line_to(0, -380); c.stroke()
        c.move_to(0, -380)
        for i in range(0, 71, 7): c.line_to(i, -380 + 5 * math.sin(i * 0.12 + g * 5))
        for i in range(70, -1, -7): c.line_to(i, -344 + 5 * math.sin(i * 0.12 + g * 5))
        c.close_path(); c.set_source_rgba(*col, a); c.fill()
    c.restore()


def diplomat(c, x, y, s, a, col=ICE, case=True, step=0.0):
    if a <= 0: return
    c.save(); c.translate(x, y + 4 * abs(math.sin(step * 6))); c.scale(s, s)
    person(c, 0, 0, 1.0, a, col)
    if case:
        rrect(c, 30, 0, 40, 30, 5); c.set_source_rgba(*ORANGE, a); c.fill()
        c.set_source_rgba(*ORANGE, a); c.set_line_width(4); c.new_sub_path(); c.arc(50, 0, 9, math.pi, 0); c.stroke()
    c.restore()


def phone(c, x, y, s, a, g, ring=0.0):
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    if ring > 0:
        for k in range(2):
            u = (g * 1.2 + k / 2) % 1; c.new_sub_path(); c.arc(0, -10, 50 + 60 * u, -2.4, -0.7); c.set_source_rgba(*ICE, (1 - u) * a * ring); c.set_line_width(5); c.stroke()
    rrect(c, -60, -10, 120, 60, 14); c.set_source_rgba(*METAL, a); c.fill()
    c.set_source_rgba(*ICE, a); c.set_line_width(18); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(-56, -26); c.curve_to(-30, -48, 30, -48, 56, -26); c.stroke()
    for i in range(3):
        for j in range(2): c.arc(-30 + i * 30, 8 + j * 22, 6, 0, 6.2832); c.set_source_rgba(*SLATE, a); c.fill()
    c.restore()


def year_line(c, lt, t0, t1, y, a, g, gap_k, years_v):
    """1961 ---- 2015 bar: the bar is dark (no ties) and a counter climbs to 54"""
    if a <= 0: return
    x0, x1, x2 = 120, 700, 900
    k = eout(seg(lt, t0, t0 + 0.4)) * a
    text(c, "1961", x0, y + 70, 40, ORANGE, k, GH)
    rrect(c, x0, y - 6, (x1 - x0) * ease(gap_k), 12, 6); c.set_source_rgba(*STEEL, 0.6 * k); c.fill()
    c.set_dash([14, 12]); c.set_source_rgba(*STEEL, 0.5 * k); c.set_line_width(4); c.move_to(x0, y); c.line_to(x0 + (x1 - x0) * ease(gap_k), y); c.stroke(); c.set_dash([])
    for xx, col in ((x0, ORANGE),):
        c.arc(xx, y, 16, 0, 6.2832); c.set_source_rgba(*col, k); c.fill()
    if gap_k >= 1:
        kk = eout(seg(lt, t1, t1 + 0.4)) * a
        c.arc(x1, y, 16, 0, 6.2832); c.set_source_rgba(*SKYB, kk); c.fill()
        text(c, "2015", x1, y + 70, 40, SKYB, kk, GH)
    text(c, f"{years_v} YEARS", (x0 + x1) / 2, y - 40, 54, ICE, k, GH)
    text(c, "NO EMBASSIES", (x0 + x1) / 2, y + 130, 26, STEEL, k, BODY, True, track=3)


# ---------------- scenes ----------------
def s0(c, lt, d, g):
    space(c, g)
    G = cam(FAR, LINK, seg(lt, -0.2, 2.2))
    if G.R < 900: orbit(c, G, g, 0.22 * (1 - seg(lt, 0.3, 1.4)))
    earth(c, G, g, HOT, 1, lift=6 + 4 * seg(lt, 0.4, 1.8))
    tst = wt(0, "stopped", d); t200 = wt(0, "200", d)
    tie_line(c, G, g, seg(lt, tst - 0.1, tst + 0.7))
    hx, hy, hz = G.p(*HAV); kx, ky, kz = G.p(*KW)
    k = ease(seg(lt, t200 - 0.3, t200 + 0.4))
    if k > 0 and hz > 0:
        c.set_dash([10, 8]); c.set_source_rgba(*ORANGE, 0.95); c.set_line_width(5); c.move_to(hx, hy); c.line_to(lerp(hx, kx, k), lerp(hy, ky, k)); c.stroke(); c.set_dash([])
    pin(c, G, *HAV, "HAVANA", g, 1, side=-1, dy=120)
    if lt > 0.6: pin(c, G, *DC, "WASHINGTON", g, clamp(seg(lt, 0.6, 1.0)), side=-1, dy=90, col=SKYB)
    topfade(c, 620)
    hl(c, "CUBA CUTS TIES", "WITH AMERICA", ORANGE, lt + 0.7)
    pop(c, 540, 590, lt, t200 - 0.2, lambda a: badge(c, "UNDER 200 KM APART", 0, 0, a * (1 - seg(lt, tst + 0.6, tst + 0.9)), ORANGE, 30))
    pop(c, 540, 590, lt, tst + 0.8, lambda a: badge(c, "LINE CUT", 0, 0, a, ICE, 34))


def s1(c, lt, d, g):
    space(c, g); horizon(c, g, 0.45, -80 + lt * 0.5, -42)
    te = wt(1, "embassies,", d); ta = wt(1, "ambassadors,", d); tl = wt(1, "direct", d)
    ke = clamp(seg(lt, 0.1, 0.4)); kb = back(seg(lt, 0.1, 0.6))
    if te - 0.3 < lt < te + 0.8:
        for bx in (230, 750): glow(c, bx, 930, 230, ORANGE, 0.35 * math.sin(math.pi * seg(lt, te - 0.3, te + 0.8)))
    building(c, 230, 1060, 0.95 * max(kb, 0.02), ke, ORANGE, g)
    building(c, 750, 1060, 0.95 * max(kb, 0.02), ke, SKYB, g)
    if ke > 0:
        text(c, "CUBA", 230, 1120, 34, ORANGE, ke, GH); text(c, "USA", 750, 1120, 34, SKYB, ke, GH)
    ka = clamp(seg(lt, ta - 0.3, ta + 0.1))
    diplomat(c, 375, 1010, 0.9, ka, ICE); diplomat(c, 605, 1010, 0.9, ka, ICE)
    kl = seg(lt, tl - 0.3, tl + 0.6)
    if kl > 0:
        c.set_source_rgba(*ICE, 0.9); c.set_line_width(5); c.move_to(375, 760); c.curve_to(450, 700 - 40 * ease(kl), 530, 700 - 40 * ease(kl), lerp(375, 605, ease(kl)), 760); c.stroke()
        for k in range(3):
            u = (g * 0.7 + k / 3) % 1; px = lerp(375, 605, u)
            glow(c, px, 735 - 30 * math.sin(u * math.pi), 22, ORANGE, 0.9 * clamp(kl * 2))
    phone(c, 375, 800, 0.8, clamp(seg(lt, tl - 0.3, tl)), g, kl)
    phone(c, 605, 800, 0.8, clamp(seg(lt, tl - 0.3, tl)), g, kl)
    topfade(c, 560)
    hl(c, "DIPLOMATIC TIES", "THE OFFICIAL LINK", ORANGE, lt)
    pop(c, 540, 590, lt, te - 0.2, lambda a: badge(c, "EMBASSIES", 0, 0, a * (1 - seg(lt, ta - 0.4, ta - 0.2)), ORANGE, 30))
    pop(c, 540, 590, lt, ta - 0.2, lambda a: badge(c, "AMBASSADORS", 0, 0, a * (1 - seg(lt, tl - 0.4, tl - 0.2)), ORANGE, 30))
    pop(c, 540, 590, lt, tl - 0.2, lambda a: badge(c, "A DIRECT LINE", 0, 0, a, ORANGE, 30))


def s2(c, lt, d, g):
    space(c, g); horizon(c, g, 0.45, -80 + lt * 0.5, -42)
    tj = wt(2, "jets", d); ts = wt(2, "site", d); tone = wt(2, "one", d)
    hits = [seg(lt, ts + 0.2 + k * 0.25, ts + 0.5 + k * 0.25) for k in range(4)]
    fy = 1 - seg(lt, tone - 0.6, tone - 0.2)
    shipyard(c, 1140, clamp(seg(lt, 0, 0.3)), g, hits)
    for k in range(2):
        jx = -260 + (lt - tj + 0.6 - k * 0.35) * 360; jy = 640 + k * 70 + 6 * math.sin(g * 2 + k)
        fighter(c, jx, jy, 0.85, 1, g)
    for k in range(4):
        tb = ts - 0.5 + k * 0.25; u = lt - tb
        if 0 <= u <= 0.7: bomb(c, 370 + k * 175, lerp(700, 1050, (u / 0.7) ** 2), 1.0, 1)
        boom(c, 370 + k * 175, 1060, seg(lt, tb + 0.7, tb + 1.5))
    topfade(c, 560)
    hl(c, "HOURS AFTER", "US JETS STRUCK", ORANGE, lt)
    pop(c, 540, 590, lt, ts - 0.2, lambda a: badge(c, "HAVANA'S PORT", 0, 0, a, ICE, 30))
    def hurt(a):
        glass(c, -230, -150, 460, 300, a, ORANGE)
        person(c, -110, 20, 1.4, a, ICE)
        text(c, "1", 60, 40, 120, ORANGE, a, GH)
        text(c, "PERSON HURT", 40, 112, 26, ICE, a, BODY, True, track=3)
    pop(c, 540, 860, lt, tone - 0.2, hurt)


def s3(c, lt, d, g):
    space(c, g); horizon(c, g, 0.45, -78 + lt * 0.4, -42)
    td = wt(3, "drones.", d); tden = wt(3, "denies", d)
    topfade(c, 560)
    if lt < tden - 0.3: hl(c, "TRUMP SAYS", "ATTACK DRONES", SKYB, lt)
    else: hl(c, "CUBA SAYS", "NO SUCH WEAPONS", ORANGE, lt - tden + 0.3)
    def left(a):
        glass(c, -190, -180, 380, 360, a, SKYB)
        for k in range(2): drone(c, -60 + k * 120 + 24 * math.sin(g * 1.4 + k * 2), -50 + 18 * math.cos(g * 1.9 + k), 1.4, a, g)
        text(c, "TRUMP", 0, 110, 38, SKYB, a, GH); text(c, "CLAIM", 0, 150, 24, ICE, 0.8 * a, BODY, True, track=3)
    def right(a):
        glass(c, -190, -180, 380, 360, a, ORANGE)
        drone(c, 0, -40, 1.6, a * 0.5, g, STEEL)
        stamp(c, 0, -40, 0.8, a, "DENIED", seg(lt, tden + 0.1, tden + 0.5))
        text(c, "CUBA", 0, 110, 38, ORANGE, a, GH); text(c, "DENIES", 0, 150, 24, ICE, 0.8 * a, BODY, True, track=3)
    pop(c, 290, 860, lt, 0.1, left)
    pop(c, 790, 860, lt, tden - 0.3, right)
    pop(c, 540, 1110, lt, td + 0.4, lambda a: badge(c, "NOT VERIFIED", 0, 0, a, ICE, 28))


def s4(c, lt, d, g):
    space(c, g); horizon(c, g, 0.45, -82 + lt * 0.4, -42)
    to = wt(4, "out,", d); tdl = wt(4, "deadline", d)
    door = seg(lt, to + 0.9, to + 1.3)
    building(c, 300, 1080, 1.0, clamp(seg(lt, 0, 0.3)), SKYB, g, door=door)
    text(c, "US EMBASSY, HAVANA", 300, 1140, 28, ICE, clamp(seg(lt, 0, 0.3)), GH)
    for k in range(3):
        u = clamp(seg(lt, to - 0.7 + k * 0.3, to + 1.6 + k * 0.3))
        if u <= 0: continue
        diplomat(c, lerp(300, 800, u), 1030, 0.7, 1 - seg(u, 0.85, 1), ICE, True, u)
    # plane waiting on the right
    plane_top(c, 820, 920 + 6 * math.sin(g * 2), -0.5 * math.pi * 0 + 0, 2.4, clamp(seg(lt, to - 0.4, to)), ICE)
    topfade(c, 560)
    hl(c, "US DIPLOMATS", "ORDERED OUT", ORANGE, lt)
    def dl(a):
        glass(c, -200, -90, 400, 180, a, ORANGE)
        text(c, "DEADLINE", 0, -20, 30, ICE, a, BODY, True, track=3)
        qa = 0.6 + 0.4 * math.sin(g * 4)
        text(c, "NOT SET YET", 0, 46, 46, ORANGE, a * qa + a * 0.0, GH)
    pop(c, 540, 650, lt, tdl - 0.2, dl)


def s5(c, lt, d, g):
    space(c, g)
    tf = wt(5, "flights", d); tm = wt(5, "migrants", d); ts = wt(5, "stopped", d)
    G = cam((-80.8, 25.6, 3600, 540, 1000), (-81.2, 24.6, 5200, 540, 1000), seg(lt, -0.2, 2.4))
    earth(c, G, g, HOT, 1, lift=6)
    u = clamp(seg(lt, 0.1, 1.6)) * 0.55
    great_arc(c, G, MIA, HAV, 1.0, 0.35, ICE)
    lo, la = gc(MIA, HAV, u); lo2, la2 = gc(MIA, HAV, u + 0.02)
    x, y, z = G.p(lo, la); x2, y2, _ = G.p(lo2, la2)
    ang = math.atan2(y2 - y, x2 - x)
    if z > 0:
        glow(c, x, y, 50, ICE, 0.4); plane_top(c, x, y, ang, 1.5, 1, ICE)
        no_sign(c, x, y, 70, clamp(seg(lt, ts - 0.2, ts + 0.2)) * (0.75 + 0.25 * math.sin(g * 6)))
    pin(c, G, *HAV, "CUBA", g, 1, side=-1, dy=140)
    pin(c, G, *MIA, "MIAMI", g, 1, side=-1, dy=-110, col=SKYB)
    topfade(c, 600)
    hl(c, "RETURN FLIGHTS", "STOPPED", ORANGE, lt)
    pop(c, 540, 590, lt, tm - 0.3, lambda a: badge(c, "CUBAN MIGRANTS SENT BACK", 0, 0, a, ICE, 28))


def s6(c, lt, d, g):
    space(c, g)
    tsc = wt(6, "security", d); tv = wt(6, "violation", d); tt = wt(6, "today.", d); tp = wt(6, "top", d)
    fa = 1 - seg(lt, tsc - 0.5, tsc - 0.1)
    if fa > 0:
        G = cam((-79, 31, 1500, 540, 1000), (-76, 34, 2000, 540, 1000), seg(lt, -0.2, 2.5))
        earth(c, G, g, HOT, fa, dim=fa, lift=6)
        pin(c, G, *NYC, "UN, NEW YORK", g, fa, side=-1, dy=-100, col=ICE)
        pop(c, 540, 1080, lt, tv - 0.4, lambda a: quote(c, 0, 0, 780, "UN CHIEF", "VIOLATION OF", "INTERNATIONAL LAW", a * fa))
    fb = clamp(seg(lt, tsc - 0.3, tsc + 0.1))
    if fb > 0:
        horizon(c, g, 0.45 * fb, -74 + lt * 0.4, -38)
        council(c, g, lt, tsc - 0.2, cx=540, cy=850)
        pop(c, 540, 880, lt, tp - 0.2, lambda a: badge(c, "TOP PEACE BODY", 0, 0, a * (1 - seg(lt, tt - 0.5, tt - 0.3)), SKYB, 30))
        pop(c, 540, 880, lt, tt - 0.3, lambda a: badge(c, "EMERGENCY", 0, 0, a, ORANGE, 34))
    topfade(c, 560)
    if lt < tsc - 0.3: hl(c, "THE UN CHIEF", "\"A VIOLATION\"", ORANGE, lt)
    else: hl(c, "SECURITY COUNCIL", "MEETS TODAY", ORANGE, lt - tsc + 0.3)


def s7(c, lt, d, g):
    space(c, g)
    t61 = wt(7, "1961,", d); t54 = wt(7, "54", d); th = wt(7, "how", d)
    fa = 1 - seg(lt, th - 0.2, th + 0.3)
    if fa > 0:
        horizon(c, g, 0.45 * fa, -80 + lt * 0.4, -42)
        gk = seg(lt, t61 + 0.2, t54 + 0.6)
        yv = int(54 * ease(gk))
        year_line(c, lt, t61 - 0.3, t54 + 0.6, 860, fa, g, gk, yv)
    fb = clamp(seg(lt, th - 0.2, th + 0.3))
    if fb > 0:
        G = cam(LINK, (-74, 22, 470, 540, 960), seg(lt, th, d - 1.0))
        if G.R < 900: orbit(c, G, g, 0.25 * seg(lt, d - 1.6, d - 0.8) * fb)
        earth(c, G, g, HOT, fb, dim=fb, lift=6)
        tie_line(c, G, g, 1.0, fb)
        pin(c, G, *HAV, "", g, fb)
    topfade(c, 600)
    if lt < th - 0.3: hl(c, "LAST TIME", "54 YEARS APART", ORANGE, lt)
    else: hl(c, "HOW LONG", "THIS TIME?", ORANGE, lt - th + 0.3)
    pop(c, 540, 1150, lt, d - 1.4, lambda a: pill(c, "SAVE + SHARE", 0, 0, a))


def sfx(starts, durs):
    fx = [(s - 0.2, "whoosh", -27) for s in starts[1:8]]
    fx += [(starts[0] + wt(0, "stopped", durs[0]), "crack", -33),
           (starts[2] + wt(2, "site", durs[2]) + 0.4, "stomp", -31),
           (starts[3] + wt(3, "denies", durs[3]) + 0.15, "stomp", -32),
           (starts[4] + wt(4, "out,", durs[4]) + 1.2, "stomp", -33),
           (starts[7] + durs[7] - 1.3, "chest", -28)]
    return fx


EP = {"voice": "wd_cubaties_en", "lines": LINES, "tempo": 1.06, "lead": 0.2, "gap": 0.15, "tail": 1.4, "cap": CAP_STYLE,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m06_news_pulse.mp3", "music_vol": 0.11, "sfx": sfx,
      "keys": ("200", "stopped", "talking.", "cuba", "cut", "diplomatic", "ties", "official", "link", "embassies,", "ambassadors,",
               "direct", "line.", "jets", "havana's", "port.", "one", "hurt.", "drones.", "denies", "weapons.", "diplomats",
               "out,", "deadline", "flights", "migrants", "violation", "international", "law.", "security", "council,", "today.",
               "1961,", "54", "years.", "this", "time?")}

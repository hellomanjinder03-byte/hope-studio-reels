"""World Decoded (GLOBE look): US strikes a navy shipyard in Havana, Cuba (28 Dec 2026).
Sources (all 28 Dec 2026): CBS News (updated 2:17 a.m. EST), ABC News (10:00 UTC), Fox News live, Al Jazeera, NV (New Voice of Ukraine,
citing CNN), WHAV national and world summary (AP), Anadolu morning briefing.
Facts used (each in 2+ of them): early Monday 28 Dec (overnight) the US struck Havana; Trump says it destroyed a military facility and naval
shipyard in the Port of Havana; F 35 fighter jets (Hegseth); Trump says 32 guided bombs; Trump says the aim was to eliminate Cuba's offensive
drone and missile program, the site built and tested attack drones for air and sea; Cuba denies having such weapons and calls the reason false;
President Diaz Canel: "limited but completely unjustified", one person injured; Trump says Cuba did not shoot back / no resistance; US officials:
limited, no further strikes planned for now; Trump warns of a much more powerful attack if Cuba makes offensive moves against the US; Russia
calls it unprovoked aggression; Senator Mike Lee asked why no war declaration or authorisation from Congress was sought; Cuba vows to respond
forcefully to any aggression. Geography: Havana is under 200 km from Florida (Key West about 170 km).
Dropped (one source or not needed): 2 a.m. time, four warehouses, warned in advance, FAA airspace notice, market moves, diplomatic ties claim."""
import math, random
from mk import *
from wdg import *
from mk_eps.wd_crimeabridge import topfade, hl as _hl, pop, drone, boom
from mk_eps.wd_starship import counter
from mk_eps.wd_aichips import badge, gc
from mk_eps.wd_finmissile import quote
from mk_eps.wd_irannavy import stamp
from mk_eps.wd_draft3 import capitol
from mk_eps.wd_gpsspoof import plane_top


def hl(c, l1, l2, col2, t): _hl(c, l1, l2, col2, t, y=340)


LINES = ["The US just bombed Cuba's capital... less than 200 kilometres from Florida.",
         "Overnight, fighter jets dropped 32 guided bombs on a navy shipyard in Havana, President Trump says.",
         "He says Cuba built attack drones there... ones that fly, and ones that move by sea.",
         "Cuba denies it. Its president calls the attack unjustified, and says one person was hurt.",
         "Trump says Cuba did not fire back. US officials say no more strikes are planned... for now.",
         "But Trump warns of a much bigger attack if Cuba makes any move against the US.",
         "Russia calls it unprovoked aggression. And a US senator asks why Congress, which decides on war, was not asked.",
         "Cuba vows to answer any new attack. So... one strike, or the start of something bigger?"]

SKYB = hexc("#5AA9FF"); SLATE = hexc("#2C3646"); METAL = hexc("#C9D6E6"); DARKP = hexc("#0B1626")
SEA_T, SEA_B = hexc("#0B2340"), hexc("#040B16")
HAV = (-82.36, 23.13); KW = (-81.78, 24.56); MOS = (37.62, 55.75); DC = (-77.04, 38.9)
FAR = (-76, 20, 780, 540, 900)
CAR = (-81.2, 24.2, 5200, 540, 980)
CAR2 = (-80.5, 25.5, 2600, 540, 960)
ATL = (-38, 42, 500, 540, 780)
JET_FROM = [(-80.2, 27.6), (-83.5, 28.2), (-78.8, 26.6)]


def wt(i, word, d):
    ws = LINES[i].replace("...", "").split(); lens = [len(w) + 2 for w in ws]; tot = sum(lens); acc = 0
    key = word.strip(".,?!':").lower()
    for w, L in zip(ws, lens):
        if w.strip(".,?!':").lower() == key: return acc / tot * d * 0.94
        acc += L
    return 0.0


# ---------------- props ----------------
def fighter(c, x, y, s, a, g, flame=1.0):
    """side view fighter jet, nose right"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    if flame > 0:
        fl = 40 + 14 * math.sin(g * 40)
        glow(c, -150, 2, 50, ORANGE, 0.6 * a * flame)
        c.move_to(-128, -8); c.line_to(-128 - fl, 2); c.line_to(-128, 12); c.close_path(); c.set_source_rgba(*ORANGE, 0.9 * a * flame); c.fill()
    gr = cairo.LinearGradient(0, -20, 0, 20); gr.add_color_stop_rgba(0, *ICE, a); gr.add_color_stop_rgba(1, *lerp3(METAL, SPACE, 0.4), a)
    c.move_to(150, 4); c.curve_to(110, -10, 60, -16, 0, -16); c.line_to(-130, -12); c.line_to(-130, 14); c.line_to(0, 16); c.curve_to(60, 16, 110, 12, 150, 4); c.close_path()
    c.set_source(gr); c.fill()
    c.move_to(-60, -14); c.line_to(-120, -62); c.line_to(-140, -62); c.line_to(-120, -12); c.close_path(); c.set_source_rgba(*METAL, a); c.fill()
    c.move_to(20, 6); c.line_to(-70, 44); c.line_to(-100, 44); c.line_to(-50, 6); c.close_path(); c.set_source_rgba(*lerp3(METAL, SPACE, 0.25), a); c.fill()
    c.move_to(80, -12); c.curve_to(64, -30, 30, -30, 20, -14); c.close_path(); c.set_source_rgba(*SKYB, a); c.fill()
    c.restore()


def bomb(c, x, y, s, a, ang=1.5708):
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    rrect(c, -26, -8, 52, 16, 8); c.set_source_rgba(*METAL, a); c.fill()
    c.move_to(-26, 0); c.line_to(-38, -12); c.line_to(-38, 12); c.close_path(); c.set_source_rgba(*STEEL, a); c.fill()
    c.restore()


def shipyard(c, y, a, g, hits=()):
    """pier with a crane and four sheds side on, waterline at y; hits = list of 0..1 damage per shed"""
    c.set_source_rgba(*SEA_T, a); c.rectangle(0, y, W, 260); c.fill()
    c.set_source_rgba(*SKY, 0.3 * a); c.set_line_width(3)
    for i in range(0, W + 20, 14):
        yy = y + 8 + 4 * math.sin(i * 0.03 + g * 2); (c.move_to if i == 0 else c.line_to)(i, yy)
    c.stroke()
    c.set_source_rgba(*hexc("#3A4658"), a); c.rectangle(60, y - 30, 960, 34); c.fill()
    # crane
    c.set_source_rgba(*ORANGE, a); c.set_line_width(8)
    c.move_to(120, y - 30); c.line_to(120, y - 330); c.stroke()
    sw = 0.06 * math.sin(g * 0.7)
    c.save(); c.translate(120, y - 330); c.rotate(sw)
    c.move_to(-40, 0); c.line_to(220, 0); c.stroke(); c.set_line_width(3); c.move_to(0, -50); c.line_to(220, 0); c.move_to(0, -50); c.line_to(-40, 0); c.stroke()
    c.set_source_rgba(*METAL, a); c.set_line_width(2); c.move_to(200, 0); c.line_to(200, 90 + 10 * math.sin(g)); c.stroke()
    c.restore()
    for k in range(4):
        x = 300 + k * 175; hk = hits[k] if k < len(hits) else 0
        hh = 150 * (1 - 0.45 * ease(hk))
        c.set_source_rgba(*lerp3(hexc("#5B6B80"), hexc("#2A2F38"), ease(hk)), a)
        c.move_to(x, y - 30); c.line_to(x, y - 30 - hh); c.line_to(x + 70, y - 30 - hh - 40 * (1 - ease(hk))); c.line_to(x + 140, y - 30 - hh); c.line_to(x + 140, y - 30); c.close_path(); c.fill()
        c.set_source_rgba(*SPACE, 0.6 * a); c.rectangle(x + 50, y - 90, 40, 60); c.fill()
        if hk > 0:
            for j in range(5):   # smoke
                u = (g * 0.5 + j / 5 + k * 0.13) % 1
                c.new_sub_path(); c.arc(x + 70 + 30 * math.sin(u * 4 + k), y - 30 - hh - 220 * u, 18 + 40 * u, 0, 6.2832)
                c.set_source_rgba(*STEEL, 0.35 * (1 - u) * a * clamp(hk * 2)); c.fill()
            glow(c, x + 70, y - 40 - hh * 0.5, 80, ORANGE, 0.45 * a * (0.7 + 0.3 * math.sin(g * 9 + k)) * clamp(hk * 2))


def sea_drone(c, x, y, s, a, g):
    """small fast boat drone with a wake, waterline at y"""
    if a <= 0: return
    c.save(); c.translate(x, y + 3 * math.sin(g * 3)); c.scale(s, s)
    for k in range(4):
        u = (g * 1.5 + k / 4) % 1
        c.move_to(-60 - 160 * u, 6); c.line_to(-40 - 160 * u, 6); c.set_source_rgba(*ICE, 0.6 * (1 - u) * a); c.set_line_width(4); c.stroke()
    c.move_to(-70, -10); c.line_to(60, -10); c.line_to(90, 4); c.line_to(60, 14); c.line_to(-70, 14); c.close_path(); c.set_source_rgba(*METAL, a); c.fill()
    rrect(c, -30, -30, 50, 22, 6); c.set_source_rgba(*SLATE, a); c.fill()
    glow(c, 6, -36, 18, ORANGE, 0.8 * a * (0.5 + 0.5 * math.sin(g * 6)))
    c.arc(6, -36, 5, 0, 6.2832); c.set_source_rgba(*ORANGE, a); c.fill()
    c.restore()


def person(c, x, y, s, a, col=ICE):
    c.save(); c.translate(x, y); c.scale(s, s); c.set_source_rgba(*col, a)
    c.arc(0, -60, 22, 0, 6.2832); c.fill()
    c.move_to(-36, 30); c.curve_to(-36, -30, 36, -30, 36, 30); c.close_path(); c.fill()
    c.restore()


def arrow_r(c, x0, x1, y, a, col=ICE, k=1.0):
    if a <= 0 or k <= 0: return
    xe = lerp(x0, x1, ease(k))
    c.set_source_rgba(*col, a); c.set_line_width(8); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(x0, y); c.line_to(xe - 20, y); c.stroke()
    c.move_to(xe, y); c.line_to(xe - 30, y - 22); c.line_to(xe - 30, y + 22); c.close_path(); c.fill()


def jets_on_map(c, G, lt, t0, a=1.0, home=False):
    """three jet icons flying from Florida to Havana (or home again)"""
    for k, src in enumerate(JET_FROM):
        u = seg(lt, t0 + k * 0.25, t0 + k * 0.25 + 1.6)
        if home: u = 1 - u
        if u <= 0 and not home: continue
        great_arc(c, G, src, HAV, 1.0, 0.25 * a, ICE)
        lo, la = gc(src, HAV, clamp(u)); lo2, la2 = gc(src, HAV, clamp(u + 0.02))
        x, y, z = G.p(lo, la); x2, y2, _ = G.p(lo2, la2)
        ang = math.atan2(y2 - y, x2 - x) + (math.pi if home else 0)
        if z > 0: glow(c, x, y, 30, ICE, 0.4 * a); plane_top(c, x, y, ang, 0.9, a, ICE)


# ---------------- scenes ----------------
def s0(c, lt, d, g):
    space(c, g)
    G = cam(FAR, CAR, seg(lt, -0.2, 2.6))
    if G.R < 900: orbit(c, G, g, 0.22 * (1 - seg(lt, 0.3, 1.4)))
    earth(c, G, g, {"CUB": ORANGE, "USA": SKYB}, 1, lift=6 + 6 * seg(lt, 0.5, 2))
    t200 = wt(0, "200", d)
    # distance Havana to Key West
    k = ease(seg(lt, t200 - 0.5, t200 + 0.3))
    hx, hy, hz = G.p(*HAV); kx, ky, kz = G.p(*KW)
    if k > 0 and hz > 0:
        c.set_dash([12, 10]); c.set_source_rgba(*ICE, 0.95); c.set_line_width(5); c.move_to(hx, hy); c.line_to(lerp(hx, kx, k), lerp(hy, ky, k)); c.stroke(); c.set_dash([])
        c.arc(kx, ky, 9, 0, 6.2832); c.set_source_rgba(*SKYB, k); c.fill()
        text(c, "FLORIDA", kx + 130, ky - 10, 34, ICE, k, GH)
    jets_on_map(c, G, lt, 0.4)
    for j in range(3):
        bt = 1.9 + j * 0.25
        boom(c, hx + (j - 1) * 22, hy + 6 * j, seg(lt, bt, bt + 0.9) if lt < bt + 0.9 else seg((lt - bt) % 1.4, 0, 0.9))
    if lt > 0.8: pin(c, G, *HAV, "HAVANA", g, clamp(seg(lt, 0.8, 1.2)), side=-1, dy=150)
    topfade(c, 620)
    hl(c, "US STRIKES", "CUBA'S CAPITAL", ORANGE, lt + 0.7)
    pop(c, 540, 590, lt, t200 - 0.2, lambda a: badge(c, "UNDER 200 KM FROM FLORIDA", 0, 0, a, ORANGE, 30))


def s1(c, lt, d, g):
    space(c, g); horizon(c, g, 0.45, -80 + lt * 0.5, -42)
    t32 = wt(1, "32", d); tsy = wt(1, "shipyard", d); ttr = wt(1, "trump", d)
    hits = [seg(lt, t32 + 0.6 + k * 0.25, t32 + 0.9 + k * 0.25) for k in range(4)]
    shipyard(c, 1140, clamp(seg(lt, 0, 0.3)), g, hits)
    # jets cross left to right
    for k in range(2):
        jx = -250 + (lt - 0.1 - k * 0.35) * 330; jy = 620 + k * 70 + 6 * math.sin(g * 2 + k)
        fighter(c, jx, jy, 0.85, 1, g)
    # bombs fall
    for k in range(4):
        tb = t32 - 0.1 + k * 0.25; u = lt - tb
        if 0 <= u <= 0.75:
            bx = 370 + k * 175; by = lerp(690, 1050, (u / 0.75) ** 2)
            bomb(c, bx, by, 1.0, 1)
        boom(c, 370 + k * 175, 1060, seg(lt, tb + 0.75, tb + 1.6))
    topfade(c, 560)
    if lt < tsy - 0.3: hl(c, "FIGHTER JETS", "32 GUIDED BOMBS", ORANGE, lt)
    else: hl(c, "A NAVY SHIPYARD", "IN HAVANA", ORANGE, lt - tsy + 0.3)
    v = int(32 * ease(seg(lt, t32 - 0.2, t32 + 1.2)))
    pop(c, 760, 860, lt, t32 - 0.3, lambda a: counter(c, 0, 0, "BOMBS", str(v), a, ORANGE, w=260))
    pop(c, 280, 860, lt, ttr - 0.3, lambda a: badge(c, "TRUMP SAYS", 0, 0, a, ICE, 28))


def s2(c, lt, d, g):
    space(c, g); horizon(c, g, 0.45, -76 + lt * 0.5, -42)
    tf = wt(2, "fly,", d); ts = wt(2, "sea.", d); tdr = wt(2, "drones", d)
    topfade(c, 560)
    hl(c, "ATTACK DRONES", "HE SAYS", ORANGE, lt)
    def air(a):
        glass(c, -210, -190, 420, 380, a, SKYB)
        for k in range(2):
            drone(c, -60 + k * 120 + 30 * math.sin(g * 1.4 + k * 2), -40 + 20 * math.cos(g * 1.9 + k), 1.6, a, g)
        text(c, "FLY", 0, 150, 40, ICE, a, GH)
    def sea(a):
        glass(c, -210, -190, 420, 380, a, SKYB)
        c.save(); rrect(c, -210, -190, 420, 380, 22); c.clip()
        c.set_source_rgba(*SEA_T, a); c.rectangle(-210, 20, 420, 200); c.fill()
        sea_drone(c, -20 + 60 * math.sin(g * 0.8), 20, 1.2, a, g)
        c.restore()
        text(c, "BY SEA", 0, 150, 40, ICE, a, GH)
    pop(c, 300, 840, lt, 0.3, air)
    pop(c, 780, 840, lt, tf + 0.2, sea)
    pop(c, 540, 590, lt, 0.1, lambda a: badge(c, "TRUMP'S CLAIM", 0, 0, a, ORANGE, 26))


def s3(c, lt, d, g):
    space(c, g); horizon(c, g, 0.45, -82 + lt * 0.4, -42)
    tden = wt(3, "denies", d); tu = wt(3, "unjustified,", d); tone = wt(3, "one", d)
    topfade(c, 560)
    if lt < tu - 0.4: hl(c, "CUBA DENIES IT", "", ORANGE, lt)
    else: hl(c, "CUBA DENIES IT", "\"UNJUSTIFIED\"", ORANGE, lt)
    fq = 1 - seg(lt, tone - 0.6, tone - 0.2)
    drone(c, 540, 640 + 10 * math.sin(g * 2), 3.0, clamp(seg(lt, 0, 0.3)) * fq, g, ICE)
    stamp(c, 540, 630, 1.0, fq, "DENIED", seg(lt, tden - 0.1, tden + 0.3))
    pop(c, 540, 880, lt, tu - 0.5, lambda a: quote(c, 0, 0, 760, "CUBA'S PRESIDENT", "LIMITED BUT", "COMPLETELY UNJUSTIFIED", a * fq))
    def hurt(a):
        glass(c, -230, -150, 460, 300, a, ORANGE)
        person(c, -110, 20, 1.4, a, ICE)
        text(c, "1", 60, 40, 120, ORANGE, a, GH)
        text(c, "PERSON HURT", 40, 112, 26, ICE, a, BODY, True, track=3)
    pop(c, 540, 760, lt, tone - 0.2, hurt)


def s4(c, lt, d, g):
    space(c, g)
    tf = wt(4, "fire", d); to = wt(4, "officials", d); tn = wt(4, "now.", d)
    G = cam((-81.2, 24.2, 5200, 540, 980), (-80.5, 25.0, 2600, 540, 820), seg(lt, -0.2, 2.0))
    earth(c, G, g, {"CUB": ORANGE, "USA": SKYB}, 1, lift=6)
    jets_on_map(c, G, lt, 0.0, 1 - seg(lt, to - 0.4, to), home=True)
    hx, hy, hz = G.p(*HAV)
    if hz > 0:
        rrect(c, hx - 120, hy + 40, 240, 70, 35); c.set_source_rgba(*DARKP, 0.85); c.fill()
        text(c, "NO SHOTS", hx, hy + 88, 30, ICE, 1, GH)
    topfade(c, 600)
    if lt < to - 0.3: hl(c, "CUBA DID NOT", "FIRE BACK", ORANGE, lt)
    else: hl(c, "NO MORE STRIKES", "PLANNED", ORANGE, lt - to + 0.3)
    pop(c, 540, 590, lt, tf - 0.4, lambda a: badge(c, "TRUMP SAYS", 0, 0, a * (1 - seg(lt, to - 0.4, to - 0.1)), ICE, 28))
    pop(c, 540, 590, lt, to - 0.1, lambda a: badge(c, "US OFFICIALS", 0, 0, a * (1 - seg(lt, tn - 0.6, tn - 0.3)), SKYB, 28))
    pop(c, 540, 590, lt, tn - 0.3, lambda a: badge(c, "FOR NOW", 0, 0, a, ORANGE, 44))


def s5(c, lt, d, g):
    space(c, g); horizon(c, g, 0.45, -86 + lt * 0.5, -42)
    tm = wt(5, "move", d); tb = wt(5, "bigger", d)
    topfade(c, 560)
    hl(c, "TRUMP WARNS", "A BIGGER ATTACK", ORANGE, lt)
    def left(a):
        glass(c, -170, -150, 340, 300, a, ORANGE)
        text(c, "CUBA", 0, -60, 36, ORANGE, a, GH)
        text(c, "ANY MOVE", 0, -10, 36, ICE, a, GH)
        text(c, "AGAINST THE US", 0, 34, 24, ICE, 0.85 * a, BODY, True, track=2)
        drone(c, 0, 90, 1.2, a, g, STEEL)
    def right(a):
        glass(c, -170, -150, 340, 300, a, SKYB)
        n = 1 + int(5 * ease(seg(lt, tb - 0.3, tb + 0.8)))
        for k in range(n):
            bomb(c, -100 + (k % 3) * 100, -40 + (k // 3) * 70 + 6 * math.sin(g * 3 + k), 1.6, a)
        text(c, "MUCH BIGGER", 0, 120, 32, SKYB, a, GH)
    pop(c, 280, 860, lt, 0.2, left)
    arrow_r(c, 460, 600, 860, 1, ICE, seg(lt, tm - 0.6, tm))
    pop(c, 800, 860, lt, tb - 0.4, right)
    pop(c, 540, 1110, lt, tb, lambda a: badge(c, "IF CUBA MOVES", 0, 0, a, ORANGE, 28))


def s6(c, lt, d, g):
    space(c, g)
    tr = wt(6, "russia", d); ts = wt(6, "senator", d); tc = wt(6, "congress,", d); tw = wt(6, "war,", d); tna = wt(6, "not", d)
    fa = 1 - seg(lt, ts - 0.5, ts - 0.1)
    if fa > 0:
        G = cam((-80.5, 25.0, 2600, 540, 820), ATL, seg(lt, -0.2, 1.4))
        earth(c, G, g, {"CUB": ORANGE, "RUS": SKYB}, fa, dim=fa, lift=6)
        great_arc(c, G, MOS, HAV, seg(lt, 0.4, 1.6), fa, SKYB)
        pop(c, 540, 1110, lt, 1.0, lambda a: quote(c, 0, 0, 760, "RUSSIA", "UNPROVOKED", "AGGRESSION", a * fa, SKYB))
    fb = clamp(seg(lt, ts - 0.3, ts + 0.1))
    if fb > 0:
        horizon(c, g, 0.45 * fb, -78 + lt * 0.4, -30)
        capitol(c, 540, 1000, 1.3, fb, g)
        pop(c, 540, 600, lt, tc - 0.2, lambda a: badge(c, "CONGRESS DECIDES ON WAR", 0, 0, a, SKYB, 30))
        pop(c, 540, 1110, lt, tna - 0.3, lambda a: badge(c, "WHY WASN'T IT ASKED?", 0, 0, a, ORANGE, 32))
    topfade(c, 560)
    if lt < ts - 0.3: hl(c, "RUSSIA", "\"UNPROVOKED\"", SKYB, lt)
    else: hl(c, "A US SENATOR", "ASKS WHY", ORANGE, lt - ts + 0.3)


def s7(c, lt, d, g):
    space(c, g)
    tq = wt(7, "strike,", d)
    z0 = (-81.2, 23.8, 3000, 540, 900); z1 = (-70, 20, 480, 540, 900)
    G = cam(z0, z1, seg(lt, 1.0, 3.2))
    if G.R < 900: orbit(c, G, g, 0.25 * seg(lt, 2.4, 3.2))
    earth(c, G, g, {"CUB": ORANGE}, 1, lift=8)
    hx, hy, hz = G.p(*HAV)
    if hz > 0:
        for k in range(3):
            u = (g * 0.6 + k / 3) % 1
            c.new_sub_path(); c.arc(hx, hy, 20 + 160 * u * G.R / 3000, 0, 6.2832); c.set_source_rgba(*ORANGE, (1 - u) * 0.6); c.set_line_width(4); c.stroke()
    topfade(c, 600)
    if lt < tq - 0.3: hl(c, "CUBA VOWS", "TO ANSWER", ORANGE, lt)
    else: hl(c, "ONE STRIKE...", "OR THE START?", ORANGE, lt - tq + 0.3)
    pop(c, 540, 1150, lt, d - 1.4, lambda a: pill(c, "SAVE + SHARE", 0, 0, a))


def sfx(starts, durs):
    fx = [(s - 0.2, "whoosh", -27) for s in starts[1:8]]
    fx += [(starts[0] + 1.9, "crack", -34),
           (starts[1] + wt(1, "32", durs[1]) + 0.65, "stomp", -31),
           (starts[3] + wt(3, "denies", durs[3]) - 0.05, "stomp", -32),
           (starts[5] + wt(5, "bigger", durs[5]) - 0.1, "stomp", -32),
           (starts[7] + durs[7] - 1.3, "chest", -28)]
    return fx


EP = {"voice": "wd_cubastrike_en", "lines": LINES, "tempo": 1.1, "lead": 0.2, "gap": 0.15, "tail": 1.4, "cap": CAP_STYLE,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m06_news_pulse.mp3", "music_vol": 0.11, "sfx": sfx,
      "keys": ("us", "bombed", "cuba's", "capital", "florida.", "fighter", "jets", "bombs", "shipyard", "havana,", "drones", "fly,",
               "sea.", "denies", "unjustified,", "hurt.", "fire", "back.", "no", "strikes", "now.", "bigger", "attack", "russia",
               "unprovoked", "aggression.", "congress,", "war,", "cuba", "strike,", "start", "bigger?")}

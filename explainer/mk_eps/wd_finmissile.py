"""World Decoded (GLOBE look): a missile from Russia flew into Finland (NATO) and a Finnish fighter jet shot it down (26 Dec 2026).
Sources published 26 Dec 2026: The Nation (Pakistan, news wire, 2:36 am PKT) "Finland says it shot down Russian cruise missile that violated
its airspace"; HeyDay News (01:56 UTC) "Russian missile was minutes from Finnish depot when shot down". Background checked against Reuters via
Yahoo (Essi Lehto, 25 Dec), Yle News (25 Dec), Nacionale (25 Dec), UNITED24 (25 Dec).
Facts used (each in both 26 Dec sources): shot down on Wednesday 23 Dec; it crossed into Finland from Russia; Finland says it was very / highly
likely a Russian (Kh 101) cruise missile, likely carrying explosives; about half an hour in Finnish airspace (Nation 30 min, HeyDay about 35);
shortly before, St Petersburg regional air traffic control warned Finland an unidentified object was heading its way; it flew toward the
Haapajarvi ammunition depot and a Finnish fighter jet shot it down; President Stubb: no reason so far to think it was aimed at Finland; the
Russian ambassador was summoned; Kremlin (Peskov): it "could have come from anywhere"; NATO backs Finland; Russia uses these missiles on Ukraine;
a Russian missile crashed in Poland in July.
Dropped (one 26 Dec source only): first shootdown since World War Two, 450 kg warhead, the 30 km distance, flying hidden in cloud, the second
airspace violation on Friday evening, the 36 missile Russian strike on Ukraine."""
import math, random
from mk import *
from wdg import *
from mk_eps.wd_crimeabridge import topfade, hl as _hl, pop, boom, rocket
from mk_eps.wd_sulina import fjet
from mk_eps.wd_santa import radar
from mk_eps.wd_pollard import bust
from mk_eps.wd_polandcash import shield
from mk_eps.wd_starship import counter
from mk_eps.wd_aichips import badge, gc


def hl(c, l1, l2, col2, t): _hl(c, l1, l2, col2, t, y=340)


LINES = ["A missile from Russia flew into a NATO country... until a fighter jet shot it down.",
         "On Wednesday it crossed from Russia into Finland, and flew for half an hour.",
         "Finland says it was likely a cruise missile... a flying bomb with wings, carrying explosives.",
         "Just before, air traffic control in Saint Petersburg warned Finland that something was coming.",
         "It was flying toward an ammunition depot when a Finnish jet shot it down.",
         "Finland's president sees no sign it was aimed at Finland. Still, Russia's ambassador was summoned.",
         "The Kremlin, Russia's government, says it could have come from anywhere. NATO, Finland's alliance, backs Finland.",
         "Russia fires these missiles at Ukraine. In July, one crashed in Poland too. Save this, and send it to a friend."]

ENTRY = (30.7, 61.15)      # Lake Ladoga side, just inside Russia
PARIK = (29.5, 61.55)     # Parikkala, where it crossed the border
HIT = (25.95, 63.62)      # shot down near Pyhajarvi
DEPOT = (25.3, 63.75)     # Haapajarvi ammunition depot
SPB = (30.3, 59.94)       # Saint Petersburg
HEL = (24.94, 60.17)
POLc = (19.4, 52.1); UKRc = (31.2, 49.0); MOS = (37.6, 55.75)

FAR = (30, 50, 470, 540, 900)
EUR = (27, 60, 1250, 540, 1000)
FIN = (27.2, 62.6, 3200, 540, 1000)
FIN2 = (28.0, 62.6, 6500, 540, 900)
SLATE = hexc("#2C3646"); SKYB = hexc("#5AA9FF"); METAL = hexc("#C9D6E6")
HOT = {"FIN": ORANGE, "RUS": SLATE}
NATO_EU = ["NOR", "SWE", "DNK", "DEU", "POL", "EST", "LVA", "LTU", "GBR", "FRA", "NLD", "BEL", "CZE", "SVK", "HUN", "ROU", "BGR", "ITA", "ESP", "PRT", "GRC", "TUR", "HRV", "SVN", "ALB", "MNE", "MKD", "ISL", "LUX", "CAN", "USA"]
try:
    from wdx import world as _w
    NATO_EU = [k for k in NATO_EU if k in _w()]
except Exception: pass


def wt(i, word, d):
    """time in a line when a word is spoken (same formula as the captions)"""
    ws = LINES[i].replace("...", "").split(); lens = [len(w) + 2 for w in ws]; tot = sum(lens); acc = 0
    key = word.strip(".,?!").lower()
    for w, L in zip(ws, lens):
        if w.strip(".,?!").lower() == key: return acc / tot * d * 0.94
        acc += L
    return 0.0


# ---------------- props ----------------
def cmissile(c, x, y, s, a, g, ang=0.0, warhead=0.0, flame=1.0, wing=1.0):
    """cruise missile, side view, nose to the right: long body, swept wings, tail fins, small jet engine glow"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    if flame > 0:
        L = 60 + 18 * math.sin(g * 40)
        gr = cairo.LinearGradient(-170, 0, -170 - L, 0); gr.add_color_stop_rgba(0, *ORANGE, 0.9 * a * flame); gr.add_color_stop_rgba(1, *ORANGE, 0)
        c.move_to(-168, -10); c.line_to(-170 - L, 0); c.line_to(-168, 10); c.close_path(); c.set_source(gr); c.fill()
        glow(c, -175, 0, 40, ORANGE, 0.6 * a * flame)
    # tail fins
    c.set_source_rgba(*lerp3(METAL, SPACE, 0.25), a)
    c.move_to(-150, -14); c.line_to(-178, -56); c.line_to(-160, -56); c.line_to(-125, -14); c.close_path(); c.fill()
    c.move_to(-150, 14); c.line_to(-172, 40); c.line_to(-158, 40); c.line_to(-128, 14); c.close_path(); c.fill()
    # body
    gr = cairo.LinearGradient(0, -22, 0, 22); gr.add_color_stop_rgba(0, *ICE, a); gr.add_color_stop_rgba(1, *lerp3(METAL, SPACE, 0.4), a)
    c.move_to(-168, -20); c.line_to(120, -20); c.curve_to(170, -20, 195, -8, 205, 0); c.curve_to(195, 8, 170, 20, 120, 20); c.line_to(-168, 20); c.close_path()
    c.set_source(gr); c.fill()
    # warhead section glows
    if warhead > 0:
        pul = 0.75 + 0.25 * math.sin(g * 7)
        glow(c, 120, 0, 120, ORANGE, 0.5 * a * warhead * pul)
        c.rectangle(70, -20, 70, 40); c.set_source_rgba(*ORANGE, 0.85 * a * warhead); c.fill()
    c.set_source_rgba(*SPACE, 0.35 * a); c.set_line_width(2)
    for xx in (-110, 0, 70, 140): c.move_to(xx, -20); c.line_to(xx, 20); c.stroke()
    # wing (pops out on launch)
    w_ = wing
    c.move_to(-10, 2); c.line_to(-10 - 90 * w_, 34 * w_ + 2); c.line_to(-10 - 60 * w_, 38 * w_ + 2); c.line_to(40, 2); c.close_path()
    c.set_source_rgba(*METAL, a); c.fill()
    c.restore()


def depot(c, x, y, s, a, g, hit=0.0):
    """ammunition depot: three earth covered bunkers with doors, a fence and crates, feet at (x, y)"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    c.rectangle(-300, 0, 600, 14); c.set_source_rgba(*hexc("#2E3A48"), a); c.fill()
    for k, bx in enumerate((-190, 0, 190)):
        c.new_sub_path(); c.arc(bx, 0, 85, math.pi, 0); c.close_path(); c.set_source_rgba(*hexc("#4E6A57"), a); c.fill()
        c.new_sub_path(); c.arc(bx, 0, 85, math.pi, 0); c.set_source_rgba(*ICE, 0.25 * a); c.set_line_width(2); c.stroke()
        rrect(c, bx - 30, -56, 60, 56, 6); c.set_source_rgba(*METAL, a); c.fill()
        c.set_source_rgba(*SLATE, a); c.rectangle(bx - 2, -56, 4, 56); c.fill()
        # warning light
        on = 0.5 + 0.5 * math.sin(g * 5 + k)
        c.arc(bx, -70, 7, 0, 6.2832); c.set_source_rgba(*ORANGE, a * on); c.fill()
    # crates
    for k in range(3):
        rrect(c, 250 - k * 6, -40 - k * 38, 44, 36, 4); c.set_source_rgba(*hexc("#8A6A4A"), a); c.fill()
    c.set_source_rgba(*STEEL, 0.7 * a); c.set_line_width(3)
    for xx in range(-300, 301, 30): c.move_to(xx, 0); c.line_to(xx, -34); c.stroke()
    c.move_to(-300, -30); c.line_to(300, -30); c.stroke()
    c.restore()


def atc_tower(c, x, y, s, a, g, talk=0.0):
    """air traffic control tower with a glass cab and radio waves, feet at (x, y)"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-34, 0); c.line_to(-22, -230); c.line_to(22, -230); c.line_to(34, 0); c.close_path(); c.set_source_rgba(*METAL, a); c.fill()
    c.move_to(-70, -230); c.line_to(70, -230); c.line_to(86, -300); c.line_to(-86, -300); c.close_path(); c.set_source_rgba(*SLATE, a); c.fill()
    for k in range(5):
        c.rectangle(-76 + k * 31, -292, 26, 52); c.set_source_rgba(*SKY, (0.55 + 0.35 * math.sin(g * 2 + k)) * a); c.fill()
    rrect(c, -60, -320, 120, 22, 6); c.set_source_rgba(*METAL, a); c.fill()
    c.set_source_rgba(*ICE, a); c.set_line_width(4); c.move_to(0, -320); c.line_to(0, -370); c.stroke()
    if talk > 0:
        for k in range(3):
            u = (g * 0.9 + k / 3) % 1
            c.new_sub_path(); c.arc(0, -370, 30 + 120 * u, -0.9, 0.3); c.set_source_rgba(*ORANGE, (1 - u) * a * talk); c.set_line_width(5); c.stroke()
    c.restore()


def quote(c, x, y, w, who, l1, l2, a, col=ORANGE):
    glass(c, x - w / 2, y - 110, w, 220, a, col)
    text(c, who, x - w / 2 + 40, y - 46, 26, col, a, BODY, True, align="l", track=2)
    text(c, l1, x - w / 2 + 40, y + 12, 42, ICE, a, GH, align="l")
    if l2: text(c, l2, x - w / 2 + 40, y + 66, 42, ICE, a, GH, align="l")


def path_on(c, G, pts, prog, a, col=ICE, dash=False):
    """draw a route on the globe through ll points up to prog (0..1); returns the head x, y, angle"""
    if a <= 0 or prog <= 0: return None
    n = 40; segs = len(pts) - 1; tot = segs * n; m = max(1, int(tot * clamp(prog))); xy = []
    for j in range(m + 1):
        si = min(segs - 1, j // n); u = (j - si * n) / n
        lo, la = gc(pts[si], pts[si + 1], u); x, y, z = G.p(lo, la); xy.append((x, y))
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    if dash: c.set_dash([14, 14])
    for w_, al in ((14, 0.22), (5, 1.0)):
        c.set_source_rgba(*col, al * a); c.set_line_width(w_)
        for i, (x, y) in enumerate(xy): (c.move_to if i == 0 else c.line_to)(x, y)
        c.stroke()
    c.set_dash([])
    (x0, y0), (x1, y1) = xy[max(0, len(xy) - 3)], xy[-1]
    return x1, y1, math.atan2(y1 - y0, x1 - x0)


def map_missile(c, x, y, ang, a, g, s=0.85):
    if a <= 0: return
    glow(c, x, y, 50, ORANGE, 0.7 * a)
    rocket(c, x, y, ang, s * 1.6, a, ICE, True)


# ---------------- scenes ----------------
def s0(c, lt, d, g):
    space(c, g)
    G = cam(FAR, FIN, seg(lt, 0.0, 2.8))
    if G.R < 900: orbit(c, G, g, 0.22 * (1 - seg(lt, 1.0, 2.0)))
    earth(c, G, g, HOT, 1, lift=6 + 6 * seg(lt, 2, 3))
    ts = wt(0, "shot", d)
    # missile streaks in from Russia along its route, then the jet hits it
    pr = 0.15 + 0.85 * seg(lt, 0.4, ts)
    hd = path_on(c, G, [ENTRY, PARIK, HIT], pr, 1.0) if lt < ts + 0.15 else path_on(c, G, [ENTRY, PARIK, HIT], 1.0, 1 - seg(lt, ts + 0.6, ts + 1.4))
    if hd and lt < ts + 0.1: map_missile(c, hd[0], hd[1], hd[2], 1, g)
    hx, hy, hz = G.p(*HIT)
    if lt > ts - 0.9 and hz > 0:
        u = seg(lt, ts - 0.9, ts + 0.1)
        fjet(c, lerp(hx - 380, hx - 60, eout(u)), lerp(hy - 300, hy - 40, eout(u)), 0.9, 0.68, clamp(seg(lt, ts - 0.9, ts - 0.6)))
    if lt > ts: boom(c, hx, hy, seg(lt, ts, ts + 0.9), 1.0)
    topfade(c, 620)
    hl(c, "MISSILE SHOT DOWN", "OVER FINLAND", ORANGE, lt + 0.7)
    pop(c, 760, 1110, lt, wt(0, "nato", d) - 0.1, lambda a: badge(c, "NATO MEMBER", 0, 0, a, SKYB))


def s1(c, lt, d, g):
    space(c, g)
    G = cam(FIN, FIN2, seg(lt, 0, 2.2))
    earth(c, G, g, HOT, 1, lift=8)
    tc = wt(1, "crossed", d); th = wt(1, "half", d)
    hd = path_on(c, G, [ENTRY, PARIK, HIT], 0.08 + 0.92 * seg(lt, 0.3, d), 1.0)
    if hd: map_missile(c, hd[0], hd[1], hd[2], 1, g)
    bx, by, _ = G.p(*PARIK)
    pop(c, bx - 110, by + 70, lt, tc, lambda a: badge(c, "BORDER", 0, 0, a, ICE, 24))
    topfade(c, 560)
    hl(c, "FROM RUSSIA", "INTO FINLAND", ORANGE, lt)
    pop(c, 720, 700, lt, 0.2, lambda a: counter(c, 0, 0, "WEDNESDAY", "23 DEC", a, ORANGE, w=330))
    m = int(30 * seg(lt, th - 0.4, d + 0.1))
    pop(c, 720, 1110, lt, th - 0.6, lambda a: counter(c, 0, 0, "MINUTES INSIDE", f"{m}", a, ORANGE, w=330))


def s2(c, lt, d, g):
    space(c, g); horizon(c, g, 0.55, 26 + lt * 0.8, 36)
    topfade(c, 520)
    tf = wt(2, "flying", d); tw = wt(2, "wings,", d); te = wt(2, "explosives.", d)
    hl(c, "A FLYING BOMB", "WITH WINGS", ORANGE, lt if lt < tf else lt)
    # missile cruises across, low, wings unfold when "wings" is said
    x = lerp(-200, 520, eout(seg(lt, 0.0, 1.6))) + 14 * math.sin(g * 1.3)
    y = 860 + 10 * math.sin(g * 2.1)
    # speed streaks
    for i in range(9):
        u = (lt * 1.3 + i / 9) % 1
        yy = 640 + i * 52; xx = W - u * (W + 300)
        c.set_source_rgba(*SKY, 0.18 * clamp(seg(lt, 0.2, 0.6))); c.set_line_width(3); c.move_to(xx, yy); c.line_to(xx + 140, yy); c.stroke()
    cmissile(c, x, y, 1.45, clamp(seg(lt, 0, 0.3)), g, 0.0, seg(lt, te - 0.3, te + 0.2), 1.0, 0.25 + 0.75 * eout(seg(lt, tw - 0.4, tw + 0.1)))
    pop(c, 300, 1080, lt, tw - 0.2, lambda a: badge(c, "WINGS LIKE A PLANE", 0, 0, a, ICE, 26))
    pop(c, 720, 640, lt, te - 0.2, lambda a: badge(c, "EXPLOSIVES", 0, 0, a))
    pop(c, 720, 1120, lt, 0.5, lambda a: badge(c, "FINLAND'S VIEW", 0, 0, a, STEEL, 24))


def s3(c, lt, d, g):
    space(c, g)
    G = cam(FIN2, (29.0, 61.3, 4200, 560, 820), seg(lt, 0, 1.8))
    earth(c, G, g, HOT, 1, lift=6)
    tp = wt(3, "petersburg", d); tw = wt(3, "warned", d); tc = wt(3, "coming.", d)
    pin(c, G, *SPB, "ST PETERSBURG", g, eout(seg(lt, tp - 0.4, tp)), side=1, col=SKYB, dy=-200)
    sx, sy, sz = G.p(*SPB); fx, fy, fz = G.p(26.0, 62.3)
    if lt > tw - 0.3 and sz > 0:   # warning call travels from St Petersburg to Finland
        for k in range(3):
            u = (lt * 0.9 + k / 3) % 1
            xx, yy = lerp(sx, fx, u), lerp(sy, fy, u)
            c.new_sub_path(); c.arc(xx, yy, 14 + 10 * u, 0, 6.2832); c.set_source_rgba(*SKYB, (1 - u) * 0.9 * clamp(seg(lt, tw - 0.3, tw))); c.set_line_width(4); c.stroke()
    topfade(c, 560)
    hl(c, "A WARNING", "FROM RUSSIA", ORANGE, lt)
    def tw_panel(a):
        glass(c, -190, -230, 380, 400, a, SKYB)
        atc_tower(c, 0, 150, 0.95, a, g, clamp(seg(lt, tw - 0.2, tw + 0.3)))
    pop(c, 245, 950, lt, 0.3, tw_panel)
    pop(c, 245, 1190, lt, 0.6, lambda a: badge(c, "AIR TRAFFIC CONTROL", 0, 0, a, SKYB, 22))
    pop(c, 740, 1110, lt, tc - 0.6, lambda a: (glass(c, -150, -150, 300, 300, a), radar(c, 0, 0, 120, a, g, seg(lt, tc - 0.3, tc + 0.2), "")))


def s4(c, lt, d, g):
    space(c, g); horizon(c, g, 0.55, 25 + lt * 0.5, 36)
    topfade(c, 520)
    td = wt(4, "depot", d); ts = wt(4, "shot", d)
    if lt < ts: hl(c, "FLYING TOWARD AN", "AMMUNITION DEPOT", ORANGE, lt)
    else: hl(c, "SHOT DOWN", "BY A FINNISH JET", ORANGE, lt - ts)
    depot(c, 610, 1180, 0.85, clamp(seg(lt, max(0, td - 0.8), td - 0.3)), g)
    hit = lt > ts + 0.15
    mx = lerp(-180, 420, seg(lt, 0.0, ts + 0.15)); my = 760 + 30 * seg(lt, 0, ts)
    if not hit: cmissile(c, mx, my, 0.8, 1, g, 0.04)
    # the Finnish jet dives in from top left and fires
    if lt > ts - 1.2:
        u = seg(lt, ts - 1.2, ts - 0.2)
        jx, jy = lerp(-150, 260, eout(u)), lerp(520, 600, eout(u))
        if hit: jx, jy = lerp(260, 1250, seg(lt, ts + 0.15, ts + 1.4)), lerp(600, 470, seg(lt, ts + 0.15, ts + 1.4))
        fjet(c, jx, jy, 1.2, 0.18 if not hit else -0.15, 1)
        if ts - 0.45 < lt < ts + 0.15:   # its missile streaks to the target
            k = seg(lt, ts - 0.45, ts + 0.15)
            x0, y0 = 320, 620; x1, y1 = mx + 60, my
            rocket(c, lerp(x0, x1, k), lerp(y0, y1, k), math.atan2(y1 - y0, x1 - x0), 0.9, 1, ICE, True)
    if hit:
        k = seg(lt, ts + 0.15, ts + 1.3); boom(c, 430, 780, k, 1.0)
        for i in range(10):   # debris falls into the forest, far from the depot
            an = i * 0.63; r = 160 * eout(k)
            c.arc(430 + r * math.cos(an), 780 + r * math.sin(an) * 0.6 + 260 * k * k, 6, 0, 6.2832); c.set_source_rgba(*ORANGE, (1 - k) * 0.9); c.fill()
    if 0 < lt - ts - 0.15 < 0.18: c.set_source_rgba(1, 1, 1, 0.14); c.paint()


def s5(c, lt, d, g):
    space(c, g)
    G = cam((29.0, 61.3, 4200, 560, 820), (25.5, 62.0, 2600, 540, 1080), seg(lt, 0, 1.6))
    earth(c, G, g, HOT, 1, lift=6)
    pin(c, G, *HEL, "HELSINKI", g, eout(seg(lt, 0.4, 0.8)), side=-1, dy=-110)
    tn = wt(5, "no", d); ta = wt(5, "ambassador", d); tsm = wt(5, "summoned.", d)
    topfade(c, 560)
    hl(c, "AIMED AT FINLAND?", "NO SIGN SO FAR", ORANGE, lt)
    def pres(a):
        quote(c, 0, 0, 560, "FINLAND'S PRESIDENT", "NO SIGN IT WAS", "AIMED AT FINLAND", a, ORANGE)
    pop(c, 470, 700, lt, tn - 0.5, pres)
    def amb(a):
        glass(c, -200, -120, 400, 240, a, SKYB)
        bust(c, -110, 10, 1.6, a, STEEL)
        text(c, "RUSSIA'S", 40, -20, 30, STEEL, a, GH, align="l")
        text(c, "AMBASSADOR", 40, 20, 30, ICE, a, GH, align="l")
        pop(c, 120, 70, lt, tsm - 0.1, lambda b: badge(c, "SUMMONED", 0, 0, b, ORANGE, 24))
    pop(c, 560, 1100, lt, ta - 0.3, amb)


def s6(c, lt, d, g):
    space(c, g)
    tk = wt(6, "kremlin,", d); tan = wt(6, "anywhere.", d); tna = wt(6, "nato,", d); tb = wt(6, "backs", d)
    G = cam((25.5, 62.0, 2600, 540, 1080), (20, 53, 900, 540, 1080), seg(lt, tna - 1.0, tna + 0.6))
    hot = {"RUS": SLATE}
    if lt > tna - 0.2:
        k = clamp(seg(lt, tna - 0.2, tna + 0.8))
        for code in NATO_EU: hot[code] = lerp3(SLATE, SKYB, k)
    hot["FIN"] = ORANGE
    earth(c, G, g, hot, 1, lift=6)
    mx, my, mz = G.p(*MOS)
    if False: pin(c, G, *MOS, "MOSCOW", g, eout(seg(lt, tk - 0.3, tk + 0.1)) * (1 - seg(lt, tna - 0.6, tna - 0.2)), side=-1, col=STEEL, dy=-140)
    topfade(c, 560)
    hl(c, "TWO SIDES", "TWO STORIES" if lt < tna else "NATO BACKS FINLAND", ORANGE, lt if lt < tna else lt - tna + 0.6)
    def kq(a):
        quote(c, 0, 0, 620, "THE KREMLIN, RUSSIA'S GOVERNMENT", "COULD HAVE COME", "FROM ANYWHERE", a, STEEL)
    k_out = 1 - seg(lt, tna - 0.3, tna)
    if k_out > 0: pop(c, 470, 1110, lt, tk, lambda a: kq(a * k_out))
    fx, fy, fz = G.p(26, 63)
    def sh(a):
        shield(c, 0, 0, 110, a, g)
        text(c, "NATO", 0, 16, 46, ICE, a, GH)
    if lt > tb - 0.4: pop(c, min(780, fx + 230), max(640, fy - 120), lt, tb - 0.4, sh)


def s7(c, lt, d, g):
    space(c, g)
    tu = wt(7, "ukraine.", d); tj = wt(7, "july,", d); tsv = wt(7, "save", d)
    G = cam((20, 53, 900, 540, 1080), (25, 50, 1150, 540, 1000), seg(lt, 0, 1.6))
    if lt > tsv - 0.4: G = cam((25, 50, 1150, 540, 1000), (25, 45, 470, 540, 860), seg(lt, tsv - 0.4, tsv + 2.0))
    hot = {"RUS": SLATE, "FIN": ORANGE}
    if lt > tu - 0.6: hot["UKR"] = lerp3(SLATE, ICE, 0.75)
    if lt > tj - 0.2: hot["POL"] = SKYB
    earth(c, G, g, hot, 1, lift=6)
    if G.R < 900: orbit(c, G, g, 0.25 * seg(lt, tsv, tsv + 1.0))
    for i in range(4):   # missile tracks from Russia into Ukraine
        t0 = tu - 1.2 + i * 0.25
        if lt > t0 and lt < tsv:
            st = (MOS[0] - 1 + i * 1.5, MOS[1] - 3 - i * 0.8)
            great_arc(c, G, st, (UKRc[0] - 2 + i * 1.6, UKRc[1] + 0.5 - i * 0.6), seg(lt, t0, t0 + 0.8), 0.8 * (1 - seg(lt, tsv - 0.5, tsv)), ORANGE)
    if tj - 0.2 < lt < tsv:
        pin(c, G, *POLc, "POLAND, JULY", g, eout(seg(lt, tj, tj + 0.4)) * (1 - seg(lt, tsv - 0.5, tsv)), side=-1, col=SKYB, dy=-130)
    topfade(c, 600)
    if lt < tsv: hl(c, "NOT THE", "FIRST TIME", ORANGE, lt)
    else: hl(c, "MISSILE OVER", "A NATO COUNTRY", ORANGE, lt - tsv)
    pop(c, 540, 1100, lt, tsv + 0.2, lambda a: pill(c, "SAVE + SHARE", 0, 0, a))


def sfx(starts, durs):
    fx = [(s - 0.2, "whoosh", -26) for s in starts[1:7]]
    fx += [(starts[0] + wt(0, "shot", durs[0]), "crack", -30), (starts[4] + wt(4, "shot", durs[4]) + 0.15, "crack", -28),
           (starts[5] + wt(5, "summoned.", durs[5]), "stomp", -34), (starts[7] + wt(7, "save", durs[7]) + 0.3, "chest", -28)]
    return fx


EP = {"voice": "wd_finmissile_en", "lines": LINES, "tempo": 1.05, "lead": 0.2, "gap": 0.25, "tail": 1.1, "cap": CAP_STYLE,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m01_tense_cinematic.mp3", "music_vol": 0.13, "sfx": sfx,
      "keys": ("missile", "russia", "nato", "finland", "jet", "wednesday", "half", "hour", "cruise", "bomb", "wings", "explosives",
               "saint", "petersburg", "warned", "ammunition", "depot", "president", "no", "sign", "ambassador", "summoned", "kremlin",
               "anywhere", "alliance", "ukraine", "july", "poland", "save", "send")}

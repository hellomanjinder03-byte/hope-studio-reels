"""World Decoded (GLOBE look): the US raises its tariff on Canadian cars to 35%.
Sources dated 1 Jan 2027: AP via PBS NewsHour (09:23 EST), AFP via Free Malaysia Today (07:49 MYT), Outlook India (17:00 IST).
Facts used (each in 2+ of them): tariff on Canadian passenger cars and car parts raised from 25% to 35% by a Trump proclamation
published Thursday 31 Dec 2026; he had threatened 50% (PBS, Outlook); Section 232, a national security law (AFP, Outlook);
cars and parts that qualify under USMCA pay only on their non US content (all three); White House cites Canada's own tariffs
(PBS proclamation quote, Outlook); PM Mark Carney: unjustified, violates US obligations under the deal, Canada will act /
retaliate if it takes effect (all three); takes effect about a week after a Commerce Department notice in the Federal Register,
no date given (PBS, Outlook, AFP).
Dropped (one source only): the 125,000 / 800,000 / 1 million jobs, the CA$56bn surplus, US export figures, Doug Ford's 35% call,
'we'll probably make a deal', the 10% incentive programme."""
import math, random
from mk import *
from wdg import *
from mk_eps.wd_crimeabridge import topfade, hl as _hl, pop, xmark
from mk_eps.wd_aichips import badge, gc
from mk_eps.wd_irannavy import stamp
from mk_eps.wd_powswap import gate
from mk_eps.wd_cubastrike import person
from mk_eps.wd_newyear import tag_at


def hl(c, l1, l2, col2, t): _hl(c, l1, l2, col2, t, y=340)


LINES = ["America just raised its tax on cars from Canada to 35 percent.",
         "That tax is a tariff, paid when goods cross a border. Buyers often end up paying it.",
         "President Trump raised it from 25 percent on New Year's Eve, using a national security law.",
         "He had threatened 50. The White House says Canada charges tariffs of its own.",
         "The catch: cars made under USMCA, the US, Canada and Mexico trade deal, pay it only on parts not made in the US.",
         "Canada's prime minister Mark Carney calls it unjustified and a breach of that deal. Canada will respond if it starts.",
         "The new rate kicks in about a week after an official US notice. No date yet.",
         "Buying a car made in Canada? Save this, and send it to a friend who is."]

USB = hexc("#2F5A86"); SKYB = hexc("#5AA9FF"); MEXC = hexc("#4E7FB0")
HOT = {"CAN": ORANGE, "USA": USB}
FAR = (-62, 30, 600, 540, 980)
NA = (-82, 44.5, 2100, 540, 930)
NA2 = (-81, 43.5, 2400, 540, 930)
WIDE = (-96, 38, 900, 540, 960)
ONT = [(-78.86, 43.9), (-83.0, 42.3), (-80.3, 43.4), (-79.87, 44.15)]
DEST = [(-87.6, 41.9), (-74.0, 40.7), (-83.0, 39.96), (-80.0, 40.44), (-86.2, 39.77), (-77.0, 38.9)]
OTTAWA = (-75.7, 45.4); WASH = (-77.04, 38.9)


def wt(i, word, d):
    ws = LINES[i].split(); lens = [len(w) + 2 for w in ws]; tot = sum(lens); acc = 0
    key = word.strip(".,?!':").lower()
    for w, L in zip(ws, lens):
        if w.strip(".,?!':").lower() == key: return acc / tot * d * 0.94
        acc += L
    return 0.0


# ---------------- props ----------------
def car(c, x, y, s, a, g, body=ICE, move=True, parts=None, glowk=0.0):
    """side view car driving right; parts = dict of part colours for the USMCA scene"""
    if a <= 0: return
    c.save(); c.translate(x, y + (1.5 * math.sin(g * 14) if move else 0)); c.scale(s, s)
    if glowk > 0: glow(c, 0, -40, 260, ORANGE, 0.35 * glowk * a)
    P = parts or {}
    # body
    c.move_to(-170, -10); c.line_to(-170, -50); c.curve_to(-160, -64, -130, -66, -110, -68)
    c.line_to(-70, -112); c.curve_to(-60, -120, 40, -120, 56, -110); c.line_to(100, -70)
    c.curve_to(150, -66, 172, -58, 176, -40); c.line_to(176, -10); c.close_path()
    c.set_source_rgba(*P.get("body", body), a); c.fill()
    # windows
    c.set_source_rgba(*SPACE, 0.75 * a)
    c.move_to(-98, -70); c.line_to(-64, -104); c.line_to(-14, -104); c.line_to(-14, -70); c.close_path(); c.fill()
    c.move_to(-2, -70); c.line_to(-2, -104); c.line_to(48, -104); c.line_to(80, -70); c.close_path(); c.fill()
    # door line + handle
    c.set_source_rgba(*SPACE, 0.4 * a); c.set_line_width(3); c.move_to(-8, -66); c.line_to(-8, -14); c.stroke()
    if "door" in P:
        rrect(c, -96, -62, 86, 48, 6); c.set_source_rgba(*P["door"], a); c.fill()
    if "engine" in P:
        rrect(c, 104, -58, 64, 40, 6); c.set_source_rgba(*P["engine"], a); c.fill()
    if "seat" in P:
        rrect(c, 8, -62, 60, 48, 6); c.set_source_rgba(*P["seat"], a); c.fill()
    # lights
    c.set_source_rgba(*hexc("#FFE2A8"), a); rrect(c, 160, -46, 16, 12, 4); c.fill()
    glow(c, 184, -40, 50, hexc("#FFE2A8"), 0.4 * a)
    c.set_source_rgba(*ORANGE, a); rrect(c, -172, -46, 10, 12, 3); c.fill()
    # wheels
    for wx in (-105, 110):
        c.new_sub_path(); c.arc(wx, -8, 34, 0, 6.2832); c.set_source_rgba(*P.get("wheel", hexc("#1A2330")), a); c.fill()
        c.new_sub_path(); c.arc(wx, -8, 16, 0, 6.2832); c.set_source_rgba(*STEEL, a); c.fill()
        ang = -g * 9 if move else 0
        c.set_source_rgba(*SPACE, a); c.set_line_width(3)
        for k in range(3):
            q = ang + k * 2.094; c.move_to(wx, -8); c.line_to(wx + 15 * math.cos(q), -8 + 15 * math.sin(q)); c.stroke()
    c.restore()


def car_icon(c, x, y, s, a, col=ICE):
    """tiny car for the map"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    glow(c, 0, 0, 30, col, 0.45 * a)
    c.set_source_rgba(*col, a)
    rrect(c, -16, -6, 32, 10, 3); c.fill(); rrect(c, -9, -13, 17, 9, 3); c.fill()
    c.set_source_rgba(*SPACE, a)
    for wx in (-9, 9): c.new_sub_path(); c.arc(wx, 5, 4, 0, 6.2832); c.fill()
    c.restore()


def car_stream(c, G, lt, a, rate=0.28, n=2):
    """cars travelling on great circle arcs from Ontario plants to US cities"""
    if a <= 0: return
    for j, (o, d_) in enumerate(zip(ONT * 2, DEST)):
        great_arc(c, G, o, d_, 1, 0.28 * a, ICE)
        for k in range(n):
            u = (lt * rate + k / n + j * 0.17) % 1
            lo, la = gc(o, d_, u); x, y, z = G.p(lo, la); h = 1 + 0.12 * math.sin(math.pi * u)
            x = G.cx + (x - G.cx) * h; y = G.cy + (y - G.cy) * h
            if z <= 0: continue
            car_icon(c, x, y, 1.7, a * min(1, u * 6, (1 - u) * 6))


def pct_card(c, x, y, a, val, sub, col=ORANGE, w=560, h=200, flash_=0.0):
    if a <= 0: return
    glass(c, x - w / 2, y - h / 2, w, h, a, col)
    if flash_ > 0: glow(c, x, y, 280, col, 0.5 * flash_ * a)
    text(c, val, x, y + 38, 110, col, a, GH)
    if sub: text(c, sub, x, y - h / 2 + 40, 24, ICE, 0.85 * a, BODY, True, track=3)


def tax_tag(c, x, y, s, a, s_="TARIFF", col=ORANGE, rot=0.15):
    """a swing price tag with a hole and string"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    font(c, GH, 34); tw = c.text_extents(s_)[4]
    c.move_to(-tw / 2 - 40, 0); c.line_to(-tw / 2 - 14, -34); c.line_to(tw / 2 + 24, -34); c.line_to(tw / 2 + 24, 34); c.line_to(-tw / 2 - 14, 34); c.close_path()
    c.set_source_rgba(*col, a); c.fill()
    c.new_sub_path(); c.arc(-tw / 2 - 14, 0, 7, 0, 6.2832); c.set_source_rgba(*SPACE, a); c.fill()
    text(c, s_, 6, 12, 34, SPACE, a, GH)
    c.restore()


def price_person(c, x, y, a, price, g, rise=0.0):
    """glass panel: a buyer and a price that goes up"""
    if a <= 0: return
    col = ORANGE if rise > 0.5 else ICE
    glass(c, x - 300, y - 95, 600, 190, a, col)
    person(c, x - 190, y + 40, 1.0, a, SKYB)
    text(c, "BUYER PAYS", x + 60, y - 30, 24, ICE, 0.8 * a, BODY, True, track=3)
    text(c, price, x + 60, y + 50, 64, col, a, GH)
    if rise > 0:
        c.save(); c.translate(x + 230, y + 10 - 10 * math.sin(g * 4)); c.set_source_rgba(*ORANGE, a * rise)
        c.move_to(0, -30); c.line_to(24, 4); c.line_to(-24, 4); c.close_path(); c.fill(); c.rectangle(-8, 4, 16, 24); c.fill(); c.restore()


def road(c, y, a, g, speed=260):
    c.set_source_rgba(*hexc("#141C28"), a); c.rectangle(0, y, W, 70); c.fill()
    c.set_source_rgba(*ICE, 0.5 * a)
    off = (g * speed) % 120
    for k in range(-1, 11): c.rectangle(k * 120 - off, y + 32, 60, 6); c.fill()


def level_bar(c, x, y, w, h, frac, a, ghost=None, marks=(0, 25, 50), col=ORANGE, label=None):
    """horizontal percent bar 0..50% with optional ghost (dashed) level"""
    if a <= 0: return
    glass(c, x - 30, y - 80, w + 60, h + 150, a, ICE)
    rrect(c, x, y, w, h, h / 2); c.set_source_rgba(*STEEL, 0.25 * a); c.fill()
    fw = w * clamp(frac / 50)
    if fw > 4: rrect(c, x, y, fw, h, h / 2); c.set_source_rgba(*col, a); c.fill()
    if ghost is not None and ghost[1] > 0:
        gx = x + w * ghost[0] / 50
        c.set_source_rgba(*ICE, ghost[1] * a); c.set_line_width(4); c.set_dash([10, 8])
        c.move_to(gx, y - 30); c.line_to(gx, y + h + 10); c.stroke(); c.set_dash([])
    for m in marks:
        mx = x + w * m / 50
        text(c, f"{m}%", mx, y + h + 48, 28, ICE, 0.75 * a, BODY, True)
    if label: text(c, label, x + w / 2, y - 36, 24, ICE, 0.85 * a, BODY, True, track=3)


def shield(c, x, y, s, a, g):
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    glow(c, 0, 0, 150, SKYB, 0.3 * a)
    c.move_to(0, -90); c.curve_to(50, -70, 70, -70, 80, -70); c.curve_to(80, 20, 50, 70, 0, 100)
    c.curve_to(-50, 70, -80, 20, -80, -70); c.curve_to(-70, -70, -50, -70, 0, -90); c.close_path()
    c.set_source_rgba(*SKYB, a); c.fill()
    c.set_source_rgba(*SPACE, a); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(-30, 5); c.line_to(-6, 30); c.line_to(36, -26); c.stroke()
    c.restore()


def calpage(c, x, y, a, top, big, rot=-0.04, col=ORANGE):
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot)
    rrect(c, -110, -120, 220, 240, 16); c.set_source_rgba(*ICE, a); c.fill()
    c.set_source_rgba(*col, a); rrect(c, -110, -120, 220, 64, 16); c.fill(); c.rectangle(-110, -80, 220, 24); c.fill()
    text(c, top, 0, -74, 32, SPACE, a, GH)
    text(c, big, 0, 70, 110, SPACE, a, GH)
    c.restore()


def deal_doc(c, x, y, s, a, tear=0.0, title="USMCA"):
    """trade deal paper; tear 0..1 splits it with a jagged crack"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    for side in (-1, 1):
        dx = side * 26 * ease(tear); rot = side * 0.08 * ease(tear)
        c.save(); c.translate(dx, 0); c.rotate(rot)
        c.move_to(0, -180)
        pts = [(0, -180), (14, -120), (-10, -60), (12, 0), (-12, 60), (10, 120), (0, 180)]
        if side < 0:
            c.move_to(-140, -180); [c.line_to(px, py) for px, py in pts]; c.line_to(-140, 180); c.close_path()
        else:
            c.move_to(140, -180); [c.line_to(px, py) for px, py in pts]; c.line_to(140, 180); c.close_path()
        c.set_source_rgba(*ICE, a); c.fill()
        c.restore()
    text(c, title, 0, -118, 42, SPACE, a * (1 - 0.5 * tear), GH)
    c.set_source_rgba(*STEEL, a * (1 - 0.5 * tear))
    for k in range(5): c.rectangle(-100, -70 + k * 34, 200 - (k % 2) * 50, 9); c.fill()
    c.restore()


def notice(c, x, y, s, a, g):
    if a <= 0: return
    c.save(); c.translate(x, y + 6 * math.sin(g * 1.5)); c.rotate(0.05); c.scale(s, s)
    rrect(c, -130, -170, 260, 340, 12); c.set_source_rgba(*ICE, a); c.fill()
    text(c, "OFFICIAL", 0, -116, 30, SPACE, a, GH); text(c, "US NOTICE", 0, -80, 30, SPACE, a, GH)
    c.set_source_rgba(*STEEL, a)
    for k in range(5): c.rectangle(-96, -40 + k * 30, 192 - (k % 3) * 40, 8); c.fill()
    c.new_sub_path(); c.arc(70, 120, 30, 0, 6.2832); c.set_source_rgba(*USB, a); c.fill()
    c.restore()


def week_strip(c, x, y, a, k, lt):
    """seven day boxes filling one by one"""
    if a <= 0: return
    glass(c, x - 380, y - 90, 760, 180, a, ORANGE)
    text(c, "ABOUT A WEEK", x, y - 40, 26, ICE, 0.85 * a, BODY, True, track=3)
    for i in range(7):
        bx = x - 315 + i * 90; on = clamp(k * 7 - i)
        rrect(c, bx, y - 10, 72, 72, 12); c.set_source_rgba(*lerp3(hexc("#24344A"), ORANGE, on), a); c.fill()
        text(c, str(i + 1), bx + 36, y + 38, 32, SPACE if on > 0.5 else ICE, a, GH)


# ---------------- scenes ----------------
def s0(c, lt, d, g):
    space(c, g)
    t35 = wt(0, "35", d)
    G = cam(FAR, NA, seg(lt, -0.3, 2.6))
    if G.R < 1000: orbit(c, G, g, 0.2 * (1 - seg(lt, 0.2, 1.2)))
    earth(c, G, g, HOT, 1, lift=6 + 6 * seg(lt, 0.6, 2.0))
    car_stream(c, G, lt + 1.0, 1.0)
    topfade(c, 620)
    hl(c, "CARS FROM CANADA", "TAXED 35%", ICE, lt + 0.7)
    fl = 1 - seg(lt, t35, t35 + 0.9) if lt > t35 else 0
    pct_card(c, 540, 650, 1, "35%" if lt > t35 else "25%", "US TAX ON CANADIAN CARS", flash_=fl)


def s1(c, lt, d, g):
    space(c, g); horizon(c, g, 0.45, -95 + lt * 0.4, 30)
    tb = wt(1, "border.", d); tbuy = wt(1, "buyers", d)
    road(c, 1090, clamp(seg(lt, 0, 0.3)), g)
    text(c, "CANADA", 200, 1215, 30, ORANGE, clamp(seg(lt, 0, 0.4)), GH)
    text(c, "USA", 760, 1215, 30, SKYB, clamp(seg(lt, 0, 0.4)), GH)
    c.set_source_rgba(*ICE, 0.5 * clamp(seg(lt, 0, 0.4))); c.set_dash([12, 10]); c.set_line_width(4)
    c.move_to(480, 960); c.line_to(480, 1170); c.stroke(); c.set_dash([])
    gate(c, 440, 1090, clamp(seg(lt, 0, 0.4)), 0.6 * seg(lt, tb - 1.2, tb - 0.6))
    cx_ = lerp(140, 700, ease(seg(lt, 0.4, tb + 0.4)))
    car(c, cx_, 1098, 0.85, 1, g)
    tagk = eout(seg(lt, tb - 0.3, tb + 0.2))
    if tagk > 0: tax_tag(c, cx_ + 10, 940 - 30 * (1 - tagk), 1.0, tagk, "TARIFF", ORANGE, 0.1 * math.sin(g * 3))
    topfade(c, 560)
    hl(c, "A TARIFF IS", "A BORDER TAX", ORANGE, lt)
    pop(c, 540, 600, lt, tbuy - 0.4, lambda a: price_person(c, 0, 0, a, "$$$" if lt < tbuy + 0.3 else "$$$$", g, seg(lt, tbuy, tbuy + 0.4)))


def s2(c, lt, d, g):
    space(c, g); horizon(c, g, 0.45, -95 + lt * 0.4, 30)
    t25 = wt(2, "25", d); tn = wt(2, "new", d); ts = wt(2, "national", d)
    v = lerp(25, 35, ease(seg(lt, t25 + 0.3, t25 + 1.4)))
    pop(c, 540, 650, lt, 0.0, lambda a: level_bar(c, -330, 0, 660, 60, v, a, label="TARIFF ON CANADIAN CARS"))
    pop(c, 540, 545, lt, t25 + 0.3, lambda a: text(c, f"{int(round(v))}%", 0, 0, 66, ORANGE, a, GH))
    pop(c, 300, 1000, lt, tn - 0.2, lambda a: calpage(c, 0, 0, a, "DEC", "31"))
    pop(c, 760, 1000, lt, ts - 0.2, lambda a: shield(c, 0, -20, 1.0, a, g))
    pop(c, 760, 1150, lt, ts, lambda a: text(c, "NATIONAL SECURITY LAW", 0, 0, 26, SKYB, a, GH))
    topfade(c, 560)
    hl(c, "25% TO 35%", "ON NEW YEAR'S EVE", ORANGE, lt)


def s3(c, lt, d, g):
    space(c, g)
    tw_ = wt(3, "white", d); to = wt(3, "own.", d)
    G = cam(NA, (-77, 42, 2300, 540, 960), seg(lt, 0, d))
    earth(c, G, g, HOT, 1, lift=8)
    a1 = clamp(seg(lt, 0.2, 0.6)) * (1 - 0.6 * seg(lt, tw_ - 0.3, tw_))
    great_arc(c, G, WASH, OTTAWA, seg(lt, 0.2, 1.2), a1, ICE)
    tag_at(c, G, -85.0, 40.2, "THREAT: 50%", a1 * clamp(seg(lt, 0.9, 1.2)), ICE, SPACE, 30)
    a2 = clamp(seg(lt, tw_, tw_ + 0.4))
    if a2 > 0:
        great_arc(c, G, OTTAWA, (-74.0, 40.7), seg(lt, tw_, tw_ + 1.0), a2, ORANGE)
    pin(c, G, *WASH, "WASHINGTON", g, clamp(seg(lt, 0.1, 0.5)), side=-1, col=SKYB, dy=90)
    pin(c, G, *OTTAWA, "OTTAWA", g, clamp(seg(lt, 0.1, 0.5)), side=1, dy=-110)
    topfade(c, 600)
    hl(c, "HE HAD THREATENED", "50%", ICE, lt)
    pop(c, 540, 600, lt, tw_ + 0.2, lambda a: badge(c, "WHITE HOUSE: CANADA TAXES US GOODS TOO", 0, 0, a, ICE, 26))


def s4(c, lt, d, g):
    space(c, g)
    tu = wt(4, "usmca,", d); tp = wt(4, "pay", d); tn = wt(4, "not", d)
    split = tp - 0.5
    if lt < split:
        G = cam(NA, WIDE, seg(lt, -0.2, 1.4))
        la = clamp(seg(lt, tu - 0.2, tu + 0.5))
        earth(c, G, g, {"CAN": ORANGE, "USA": lerp3(USB, SKYB, la * 0.4), "MEX": lerp3(LANDG, MEXC, la)}, 1, lift=6)
        topfade(c, 600)
        hl(c, "THE CATCH:", "USMCA", ICE, lt)
        pop(c, 540, 600, lt, tu - 0.1, lambda a: badge(c, "THE US + CANADA + MEXICO TRADE DEAL", 0, 0, a, ICE, 26))
    else:
        l2 = lt - split
        horizon(c, g, 0.45, -95 + lt * 0.4, 30)
        road(c, 1110, 1, g, 120)
        hot = seg(lt, tn - 0.2, tn + 0.3)
        P = {"body": lerp3(ICE, SKYB, 1.0), "door": lerp3(SKYB, ORANGE, hot), "engine": lerp3(SKYB, ORANGE, hot),
             "seat": hexc("#3C7FD0"), "wheel": hexc("#1A2330")}
        car(c, 540, 1118, 1.5, clamp(seg(l2, 0, 0.3)), g, parts=P, glowk=hot)
        # legend
        pop(c, 330, 690, l2, 0.2, lambda a: (glass(c, -190, -60, 380, 120, a, SKYB), text(c, "MADE IN THE US", 0, 10, 30, SKYB, a, GH),
                                             text(c, "NO TARIFF", 0, 44, 22, ICE, 0.8 * a, BODY, True, track=3)))
        pop(c, 750, 690, lt, tn - 0.1, lambda a: (glass(c, -190, -60, 380, 120, a, ORANGE), text(c, "NOT MADE IN US", 0, 10, 30, ORANGE, a, GH),
                                                  text(c, "TAXED 35%", 0, 44, 22, ICE, 0.8 * a, BODY, True, track=3)))
        if hot > 0:
            tax_tag(c, 760, 900 + 6 * math.sin(g * 3), 0.9, hot, "35%", ORANGE, 0.2)
        topfade(c, 560)
        hl(c, "TAXED ONLY ON", "PARTS NOT MADE IN THE US", ORANGE, l2)


def s5(c, lt, d, g):
    space(c, g); horizon(c, g, 0.45, -95 + lt * 0.4, 30)
    tun = wt(5, "unjustified", d); tbr = wt(5, "breach", d); tre = wt(5, "respond", d)
    def qcard(a):
        glass(c, -400, -120, 800, 240, a, ORANGE)
        text(c, "MARK CARNEY, CANADA'S PRIME MINISTER", -360, -56, 24, ORANGE, a, BODY, True, align="l", track=2)
        text(c, "\"UNJUSTIFIED\"", -360, 20, 62, ICE, a, GH, align="l")
        text(c, "A BREACH OF THE DEAL", -360, 80, 34, ICE, 0.9 * a * clamp(seg(lt, tbr - 0.2, tbr + 0.2)), GH, align="l")
    pop(c, 520, 660, lt, tun - 0.4, qcard)
    deal_doc(c, 300, 960, 0.62, clamp(seg(lt, 0.1, 0.5)), seg(lt, tbr - 0.1, tbr + 0.5))
    if lt > tre - 0.3:
        stamp(c, 600, 1160, 0.68, 1, "CANADA WILL RESPOND", seg(lt, tre - 0.3, tre + 0.1), ORANGE, -0.1)
    topfade(c, 560)
    hl(c, "CANADA SAYS", "IT BREAKS THE DEAL", ORANGE, lt)


def s6(c, lt, d, g):
    space(c, g); horizon(c, g, 0.45, -95 + lt * 0.4, 30)
    tn = wt(6, "notice.", d); td = wt(6, "date", d); tw_ = wt(6, "week", d)
    notice(c, 540, 760, 1.0, clamp(seg(lt, 0.0, 0.3)), g)
    pop(c, 540, 1080, lt, tw_ - 0.4, lambda a: week_strip(c, 0, 0, a, seg(lt, tw_, tn + 0.3), lt))
    if lt > td - 0.3:
        stamp(c, 540, 760, 1.0, 1, "NO DATE YET", seg(lt, td - 0.3, td + 0.1), ORANGE, -0.15)
    topfade(c, 560)
    hl(c, "WHEN DOES", "IT START?", ORANGE, lt)


def s7(c, lt, d, g):
    space(c, g)
    ts = wt(7, "save", d)
    G = cam(NA2, (-80, 35, 560, 540, 980), seg(lt, 0.3, d + 0.8))
    if G.R < 1000: orbit(c, G, g, 0.22 * seg(lt, d - 1.8, d - 0.8))
    earth(c, G, g, HOT, 1, lift=6)
    car_stream(c, G, lt + 3.0, 1 - seg(lt, d - 1.5, d - 0.5))
    topfade(c, 620)
    if lt < ts - 0.3: hl(c, "BUYING A CAR", "MADE IN CANADA?", ICE, lt)
    else: hl(c, "SEND THIS TO", "A FRIEND WHO IS", ICE, lt - ts + 0.3)
    pop(c, 540, 650, lt, 0.0, lambda a: pct_card(c, 0, 0, a * (1 - seg(lt, ts - 0.4, ts - 0.1)), "35%", "US TAX ON CANADIAN CARS"))
    pop(c, 540, 700, lt, ts - 0.1, lambda a: pill(c, "SAVE + SHARE", 0, 0, a))


def sfx(starts, durs):
    fx = [(s - 0.2, "whoosh", -27) for s in starts[1:8]]
    fx += [(starts[0] + wt(0, "35", durs[0]), "register", -32),
           (starts[1] + wt(1, "border.", durs[1]), "coin", -33),
           (starts[5] + wt(5, "breach", durs[5]), "crack", -34),
           (starts[5] + wt(5, "respond", durs[5]), "stomp", -32),
           (starts[6] + wt(6, "date", durs[6]), "stomp", -34),
           (starts[7] + wt(7, "save", durs[7]), "chest", -28)]
    return fx


EP = {"voice": "wd_cartariff_en", "lines": LINES, "tempo": 1.04, "lead": 0.2, "gap": 0.15, "tail": 1.4, "cap": CAP_STYLE,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m06_news_pulse.mp3", "music_vol": 0.10, "sfx": sfx,
      "keys": ("america", "raised", "canada", "35", "tariff,", "border.", "buyers", "25", "new", "national", "security",
               "threatened", "50.", "tariffs", "catch:", "usmca,", "mexico", "parts", "not", "carney", "unjustified",
               "breach", "respond", "week", "notice.", "date", "save", "send")}

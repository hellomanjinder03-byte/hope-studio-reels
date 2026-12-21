"""World Decoded (GLOBE look): the US base inside Cuba that Cuba cannot end (21 Dec 2026).
News, sources dated 21 Dec: Diario Libre (hundreds of soldiers to Guantanamo in the coming weeks, first for training; Pentagon calls
it routine; Cuba updated its defence plans, open to dialogue), Uncovered Investigates (NBC, CBS, NPR on the troops), La Jornada,
Moncloa. Also Al Jazeera 20 Dec (Cuba ready for dialogue), Fox News 17 Dec.
History (each in 2 or more of NPR, NPR timeline, Wikipedia, VICE, Mental Floss): 45 square miles, leased 1903 as a coaling station, 1934
treaty ends only by mutual consent or if the US leaves, about $4,085 a year, checks not cashed after 1959 (one went through that
year, so the script says "after 1959"), Cuba calls the base illegal. No operation has been ordered: the reel does not claim one."""
import math
from mk import *
from wdg import *
from mk_eps.wd_crimeabridge import topfade, hl as _hl, pop, label_at, calendar, xmark, boom, sea
from mk_eps.wd_unleader import panel
from mk_eps.wd_unleader import seat


def hl(c, l1, l2, col2, t): _hl(c, l1, l2, col2, t, y=302)


LINES = ["America has a military base inside Cuba... and Cuba can't make it leave.",
         "Now, the US is preparing to send hundreds more troops there. The military calls it training.",
         "It's Guantanamo Bay. Forty five square miles, on Cuba's southeast coast.",
         "In 1903, after a war with Spain, America rented it from Cuba to refuel its warships.",
         "The catch came in 1934. The deal only ends if both countries agree... or America leaves.",
         "The rent? About four thousand dollars a year.",
         "America still sends the check. But after 1959, Cuba stopped cashing them. It calls the base illegal.",
         "Now, Cuba says it's ready to talk... and getting ready to defend itself.",
         "Save this, and send it to a friend who loves maps."]

FAR = (-35, 14, 470, 540, 880)
CU1 = (-78.6, 22.3, 3600, 540, 900)
CU2 = (-79, 26.2, 2150, 540, 830)
GTM = (-75.13, 19.93)
USC = hexc("#53759C")
HOT = {"CUB": ORANGE, "USA": USC}
DARKP = hexc("#16263A")


def soft(c, x, y, w, h, r, col, a, edge=ICE, ea=0.6, lw=3):
    rrect(c, x, y, w, h, r); c.set_source_rgba(*col, a); c.fill_preserve()
    c.set_source_rgba(*edge, ea * a); c.set_line_width(lw); c.stroke()


def base(c, x, y, s, a, g):
    """our US base marker: a small fort on a plate with a waving striped flag, feet at (x, y)"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    glow(c, 0, -50, 170, SKY, 0.5 * a)
    c.save(); c.scale(1, .28); c.arc(0, 0, 120, 0, 6.2832); c.restore(); c.set_source_rgba(*SPACE, .55 * a); c.fill()
    soft(c, -92, -62, 184, 62, 6, USC, a)
    for sx in (-1, 1):
        soft(c, sx * 78 - 26, -96, 52, 96, 5, lerp3(USC, SPACE, .25), a)
        for k in range(3): c.rectangle(sx * 78 - 26 + k * 20, -108, 12, 14); c.set_source_rgba(*ICE, .85 * a); c.fill()
        c.rectangle(sx * 78 - 8, -72, 16, 22); c.set_source_rgba(*SPACE, .8 * a); c.fill()
    rrect(c, -20, -44, 40, 44, 14); c.set_source_rgba(*SPACE, .85 * a); c.fill()
    c.set_source_rgba(*ICE, a); c.set_line_width(6); c.move_to(0, -62); c.line_to(0, -220); c.stroke()
    n = 14   # flag strips that wave
    for i in range(n):
        x0 = 3 + i * 8; dy = 6 * math.sin(g * 6 - i * .5) * (i / n)
        for r in range(5):
            c.rectangle(x0, -218 + r * 14 + dy, 8.6, 14); c.set_source_rgba(*((hexc("#D8463F") if r % 2 == 0 else ICE)), a); c.fill()
        if i < 6: c.rectangle(x0, -218 + dy, 8.6, 42); c.set_source_rgba(*hexc("#27447A"), a); c.fill()
    c.restore()


def padlock(c, x, y, s, a, k=1.0, col=ORANGE):
    """padlock, shackle closes as k goes 0 to 1"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s); glow(c, 0, 0, 210, col, .35 * a)
    c.set_line_width(26); c.set_source_rgba(*STEEL, a); up = 46 * (1 - ease(k))
    c.new_sub_path(); c.arc(0, -78 - up, 58, math.pi, 0); c.line_to(58, -40 - up * .2); c.move_to(-58, -78 - up); c.line_to(-58, -40); c.stroke()
    soft(c, -105, -55, 210, 165, 24, col, a, ICE, .9, 5)
    c.arc(0, 14, 18, 0, 6.2832); c.set_source_rgba(*SPACE, a); c.fill(); c.rectangle(-8, 18, 16, 46); c.fill(); c.restore()


def key(c, x, y, s, a, col, rot=0.0):
    """key pointing up, tip at (x, y)"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.set_source_rgba(*col, a)
    rrect(c, -9, 0, 18, 130, 6); c.fill(); c.rectangle(9, 10, 22, 14); c.fill(); c.rectangle(9, 36, 16, 14); c.fill()
    c.set_line_width(20); c.new_sub_path(); c.arc(0, 172, 40, 0, 6.2832); c.stroke(); c.restore()


def check(c, x, y, s, a, rot=0.0, amt="$4,000", write=1.0, no=0.0):
    """a paper check, centre at (x, y)"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rrect(c, -308, -138, 616, 290, 14); c.set_source_rgba(0, 0, 0, .4 * a); c.fill()
    soft(c, -310, -145, 620, 290, 14, hexc("#DCE9F5"), a, USC, 1, 5)
    rrect(c, -294, -129, 588, 258, 8); c.set_source_rgba(*USC, .45 * a); c.set_line_width(2); c.stroke()
    text(c, "PAY TO: CUBA", -270, -74, 34, SPACE, a, GH, align="l")
    text(c, "FROM: UNITED STATES", -270, -30, 24, USC, a, BODY, True, align="l")
    soft(c, 60, -10, 220, 74, 8, ICE, a, USC, 1, 3); text(c, amt, 170, 42, 46, SPACE, a, GH)
    c.set_source_rgba(*USC, .8 * a); c.set_line_width(3); c.move_to(-270, 36); c.line_to(30, 36); c.move_to(-270, 96); c.line_to(-20, 96); c.stroke()
    c.set_source_rgba(*SPACE, a); c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND)   # signature scribble
    for i in range(int(70 * clamp(write)) + 1):
        px = -262 + i * 3.3; py = 84 + 15 * math.sin(i * .55) * math.cos(i * .13)
        (c.move_to if i == 0 else c.line_to)(px, py)
    c.stroke()
    if no > 0:
        c.save(); c.rotate(-.12); z = lerp(1.7, 1, eout(no)); c.scale(z, z)
        rrect(c, -230, -58, 460, 116, 14); c.set_source_rgba(*SPACE, .82 * a * clamp(no * 2)); c.fill_preserve()
        c.set_source_rgba(*ORANGE, a * clamp(no * 2)); c.set_line_width(9); c.stroke(); text(c, "NOT CASHED", 0, 22, 62, ORANGE, a * clamp(no * 2), GH); c.restore()
    c.restore()


def plane(c, x, y, ang, s, a):
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); c.set_source_rgba(*ICE, a)
    rrect(c, -46, -8, 92, 16, 8); c.fill()
    for sy in (-1, 1):
        c.move_to(14, 0); c.line_to(-10, sy * 56); c.line_to(-26, sy * 56); c.line_to(-12, 0); c.close_path(); c.fill()
        c.move_to(-34, 0); c.line_to(-48, sy * 24); c.line_to(-56, sy * 24); c.line_to(-48, 0); c.close_path(); c.fill()
    c.restore()


def soldier(c, x, y, s, a, g, i):
    if a <= 0: return
    st = math.sin(g * 9 + i * 1.7)
    person(c, x, y - 5 * abs(st), s, {"hoodie": False, "top": hexc("#5E7358"), "shirt": hexc("#5E7358"), "hair": "short", "arm_l": .3 * st, "arm_r": -.3 * st, "lean": .02 * st, "smile": 0}, a=a, rim=SKY)
    hx, hy = x, y - 5 * abs(st) - 505 * s   # helmet
    c.save(); c.translate(hx, hy); c.scale(s, s); c.new_sub_path(); c.arc(0, 0, 60, math.pi, 0); c.close_path(); c.set_source_rgba(*hexc("#46583F"), a); c.fill_preserve()
    c.set_source_rgba(*SKY, .6 * a); c.set_line_width(4); c.stroke(); rrect(c, -68, -8, 136, 15, 7); c.set_source_rgba(*hexc("#39492F"), a); c.fill(); c.restore()


def s0(c, lt, d, g):
    space(c, g)
    q = seg(lt, .1, 1.9); G0 = cam(FAR, CU1, q); lon = lerp(FAR[0], CU1[0], eout(q * 1.35)); lat = lerp(FAR[1], CU1[1], eout(q * 1.35))
    G = Globe(lon, lat, G0.R, 540, G0.cy)   # turn to Cuba first, then dive, so Cuba never leaves the frame
    if G.R < 900: orbit(c, G, g, .22 * (1 - seg(lt, 1, 1.6)))
    earth(c, G, g, HOT); topfade(c, 560)
    hl(c, "A US MILITARY BASE", "INSIDE CUBA", ORANGE, lt + .7)
    label_at(c, G, -79.6, 22.35, "CUBA", eout(seg(lt, 1.6, 1.9)), ICE, 54)
    x, y, z = G.p(*GTM); k = back(seg(lt, 1.45, 1.85)); sh = 7 * math.sin(lt * 45) * (1 - seg(lt, 2.6, 3.3)) if lt > 2.6 else 0
    base(c, x + sh, y + 8, .95 * max(k, .02), clamp(seg(lt, 1.45, 1.6)), g)
    boom(c, x, y, seg(lt, 1.75, 2.4))
    if lt > 2.55:
        kk = back(seg(lt, 2.55, 2.95)); padlock(c, 330, 1120, .82 * max(kk, .02), clamp(kk), seg(lt, 2.9, 3.15))
        a = eout(seg(lt, 2.8, 3.1)); text(c, "CUBA CAN'T", 660, 1112, 52, ICE, a, GH); text(c, "END THE DEAL", 660, 1172, 52, ORANGE, a, GH)


def s1(c, lt, d, g):
    space(c, g)
    G = cam(CU1, CU2, seg(lt, 0, 1.0)); earth(c, G, g, HOT); topfade(c, 540)
    if lt < 3.05: hl(c, "THE US PLANS TO SEND", "HUNDREDS MORE", ORANGE, lt)
    else: hl(c, "THE MILITARY CALLS IT", "TRAINING", ORANGE, lt - 3.05)
    x, y, _ = G.p(*GTM); base(c, x, y + 6, .62, 1, g)
    label_at(c, G, -81.5, 31.4, "USA", eout(seg(lt, .5, .8)), ICE, 46)
    for j, src in enumerate(((-84.5, 33.6), (-79.5, 34.6), (-82, 28.6))):
        u = seg(lt, .7 + j * .3, 2.3 + j * .3)
        if u > 0:
            great_arc(c, G, src, GTM, u, .9, SKY)
    for j in range(5):   # transport planes keep crossing to the base
        u = ((lt - .7) * .45 + j / 5) % 1; src = ((-84.5, 33.6), (-79.5, 34.6), (-82, 28.6))[j % 3]
        if lt < .7: continue
        def P(v): xx, yy, _ = G.p(lerp(src[0], GTM[0], v), lerp(src[1], GTM[1], v)); return xx, yy
        (xa, ya), (xb, yb) = P(u), P(min(1, u + .02)); plane(c, xa, ya, math.atan2(yb - ya, xb - xa + 1e-6), .62, math.sin(math.pi * u) ** .5 * eout(seg(lt, .7, 1)))
    # a rank of soldiers marches in along the bottom
    for i in range(6):
        t0 = 1.3 + i * .14; k = eout(seg(lt, t0, t0 + .5)); soldier(c, lerp(-120, 150 + i * 134, k), 1235, .34, clamp(k * 2), g, i)


# simplified local map of the bay (screen units around 0,0)
COAST = [(-620, 210), (-420, 190), (-300, 230), (-180, 205), (-70, 235), (-34, 215)]
BAYW = [(-34, 215), (-60, 120), (-120, 60), (-80, 0), (-150, -70), (-110, -150), (-190, -240), (-120, -330)]
BAYE = [(-20, -340), (40, -260), (0, -190), (90, -130), (50, -50), (120, 20), (70, 90), (50, 170), (62, 222)]
COASTE = [(62, 222), (190, 240), (330, 200), (470, 225), (620, 200)]
FENCE = [(-330, 226), (-340, 60), (-320, -110), (-130, -118), (66, -92), (250, -110), (300, 40), (290, 212)]


def baymap(c, x, y, s, a, g, fence):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.rectangle(-1200, -1200, 2400, 2700); c.set_source_rgba(*OC_LO, a); c.fill()
    c.set_source_rgba(*SKY, .22 * a); c.set_line_width(3)
    for r in range(19):
        for i in range(-16, 17):
            px = i * 62 + 30 * (r % 2) + 14 * math.sin(g * 1.4 + r); py = 275 + r * 42; c.move_to(px, py); c.curve_to(px + 9, py - 8, px + 20, py - 8, px + 29, py); c.stroke()
    def land(dy):
        c.move_to(-900, -700)
        for p in [(-900, 215)] + COAST + BAYW + BAYE + COASTE + [(900, 215), (900, -700)]: c.line_to(p[0], p[1] + dy)
        c.close_path()
    land(16); c.set_source_rgba(*lerp3(ORANGE, SPACE, .6), a); c.fill()
    land(0); c.set_source_rgba(*ORANGE, a); c.fill_preserve(); c.set_source_rgba(*ICE, .85 * a); c.set_line_width(4); c.stroke()
    if fence > 0:   # the base: land inside the fence turns blue
        c.save(); land(0); c.clip()
        c.move_to(*FENCE[0]); [c.line_to(*p) for p in FENCE[1:]]; c.line_to(290, 300); c.line_to(-330, 300); c.close_path()
        c.set_source_rgba(*USC, a * eout(seg(fence, .45, 1))); c.fill()
        c.restore()
        n = 80; pts = []
        for i in range(int(n * fence) + 1):
            q = i / n * (len(FENCE) - 1); j = min(int(q), len(FENCE) - 2); f = q - j
            pts.append((lerp(FENCE[j][0], FENCE[j + 1][0], f), lerp(FENCE[j][1], FENCE[j + 1][1], f)))
        c.set_source_rgba(*ICE, a); c.set_line_width(8); c.set_dash([22, 14], -g * 30)
        for i, p in enumerate(pts): (c.move_to if i == 0 else c.line_to)(*p)
        c.stroke(); c.set_dash([])
    c.restore()


def s2(c, lt, d, g):
    space(c, g)
    k = seg(lt, .75, 1.25)
    if k < 1:
        G = cam((-79, 24, 2600, 540, 850), (-75.13, 19.93, 9000, 540, 850), seg(lt, 0, 1.25)); earth(c, G, g, HOT); pin(c, G, *GTM, "", g)
    if k > 0:
        baymap(c, 520, 800, lerp(.6, 1.12, eout(seg(lt, .75, 1.7))), k, g, seg(lt, 1.2, 2.3))
        a = eout(seg(lt, 2.0, 2.3)); base(c, 740, 985, .72 * max(back(seg(lt, 1.9, 2.3)), .02), a, g)
        text(c, "CUBA", 200, 640, 50, SPACE, eout(seg(lt, 1.2, 1.5)), GH)
        text(c, "US", 268, 850, 56, ICE, a, GH); text(c, "BASE", 268, 906, 56, ICE, a, GH)
        text(c, "BAY", 505, 880, 34, SKY, eout(seg(lt, 1.5, 1.8)), GH)
    topfade(c, 600)
    hl(c, "GUANTANAMO BAY", "45 SQUARE MILES", ORANGE, lt)
    text(c, "SIMPLIFIED MAP", 540, 1215, 24, STEEL, k, BODY, True, track=3)


def warship(c, x, y, s, g):
    """1900s steam warship, side on, waterline at y"""
    c.save(); c.translate(x, y + 5 * math.sin(g * 2)); c.rotate(.012 * math.sin(g * 1.6)); c.scale(s, s)
    for f in (-60, 20, 100):   # smoke
        for k in range(6):
            u = (g * .45 + k / 6 + f * .003) % 1; c.new_sub_path(); c.arc(f - 150 * u, -215 - 150 * u, 14 + 40 * u, 0, 6.2832); c.set_source_rgba(*STEEL, .38 * (1 - u)); c.fill()
    hull = hexc("#A9B8C9")
    for f in (-60, 20, 100): soft(c, f - 16, -210, 32, 110, 5, lerp3(hull, SPACE, .35), 1)
    soft(c, -120, -115, 280, 50, 6, lerp3(hull, SPACE, .12), 1); soft(c, 120, -160, 70, 60, 6, hull, 1)
    c.set_source_rgba(*ICE, 1); c.set_line_width(5)
    for mx in (-150, 205): c.move_to(mx, -65); c.line_to(mx, -265); c.stroke()
    c.set_line_width(12); c.move_to(230, -92); c.line_to(310, -104); c.move_to(-190, -92); c.line_to(-260, -104); c.stroke()
    soft(c, 190, -100, 56, 36, 10, hull, 1); soft(c, -210, -100, 56, 36, 10, hull, 1)
    c.move_to(-330, -66); c.line_to(345, -66); c.line_to(300, 40); c.line_to(-290, 40); c.close_path(); c.set_source_rgba(*hull, 1); c.fill_preserve(); c.set_source_rgba(*ICE, 1); c.set_line_width(4); c.stroke()
    for i in range(9): c.arc(-250 + i * 60, -28, 8, 0, 6.2832); c.set_source_rgba(*SPACE, .8); c.fill()
    c.restore()


def s3(c, lt, d, g):
    space(c, g); horizon(c, g, .55, -76 + 2 * lt, -42)
    hl(c, "1903: RENTED FROM CUBA", "TO REFUEL WARSHIPS" if lt > 3.2 else "AFTER WAR WITH SPAIN", ORANGE, lt if lt < 3.2 else lt - 3.1)
    pop(c, 270, 600, lt, .1, lambda a: (glass(c, -160, -80, 320, 160, a), text(c, "1903", 0, 32, 100, ICE, a, GH)))
    if lt > 2.0:   # the lease: a document with a seal slides in
        k = back(seg(lt, 2.0, 2.45)); c.save(); c.translate(730, 600); c.scale(max(k, .02), max(k, .02)); c.rotate(.05 * math.sin(g * 2))
        soft(c, -120, -100, 240, 200, 10, hexc("#DCE9F5"), 1, USC, 1); text(c, "LEASE", 0, -46, 42, SPACE, 1, GH)
        for i in range(3): c.rectangle(-90, -20 + i * 26, 180 * clamp((lt - 2.3 - i * .2) / .4), 8); c.set_source_rgba(*USC, .7); c.fill()
        c.arc(82, 66, 26, 0, 6.2832); c.set_source_rgba(*ORANGE, 1); c.fill(); c.restore()
    x = lerp(-420, 390, eout(seg(lt, .2, 2.7))); warship(c, x, 1090, .98, g); sea(c, 1110, .97, g)
    # coaling pier + chute: coal drops into the ship once it has docked
    pk = eout(seg(lt, .2, .7))
    soft(c, 770, 1040, 400, 40, 4, hexc("#46566A"), pk)
    for px in (800, 900, 1000): c.rectangle(px, 1080, 20, 120); c.set_source_rgba(*hexc("#46566A"), pk); c.fill()
    c.move_to(790, 1040); c.line_to(880, 905); c.line_to(960, 1040); c.close_path(); c.set_source_rgba(*hexc("#0B0E14"), pk); c.fill_preserve(); c.set_source_rgba(*STEEL, pk); c.set_line_width(4); c.stroke()
    text(c, "COAL", 875, 1068, 26, ICE, pk, GH)
    if lt > 2.7:
        c.set_source_rgba(*STEEL, 1); c.set_line_width(16); c.move_to(870, 890); c.line_to(560, 940); c.stroke()
        for i in range(14):
            u = ((lt - 2.7) * 1.1 + i / 14) % 1
            if u < .7: q = u / .7; px, py = lerp(870, 560, q), lerp(872, 922, q)
            else: q = (u - .7) / .3; px, py = 560 - 14 * q, 922 + 70 * q * q
            c.arc(px, py, 10 + 3 * (i % 3), 0, 6.2832); c.set_source_rgba(*hexc("#0B0E14"), 1); c.fill_preserve(); c.set_source_rgba(*ORANGE, .9); c.set_line_width(3); c.stroke()


def s4(c, lt, d, g):
    space(c, g); horizon(c, g, .6, -78 + 2 * lt, -42)
    if lt < 1.9: hl(c, "THE CATCH", "SIGNED IN 1934", ORANGE, lt)
    else: hl(c, "IT ONLY ENDS IF" if lt < 4.35 else "OR IT ENDS IF", "BOTH AGREE" if lt < 4.35 else "AMERICA LEAVES", ORANGE, lt - 1.9 if lt < 4.35 else lt - 4.25)
    kk = back(seg(lt, .15, .6)); sh = 9 * math.sin(lt * 42) * (1 - seg(lt, 3.35, 3.9)) if lt > 3.35 else 0
    padlock(c, 540 + sh, 730, 1.45 * max(kk, .02), clamp(kk), seg(lt, .7, 1.05), ORANGE)
    if lt < 1.9: boom(c, 540, 730, seg(lt, 1.0, 1.7))
    c.save(); text(c, "1934", 540 + sh, 868, 60, SPACE, eout(seg(lt, .6, .9)), GH); c.restore()
    # two keys are needed: Cuba's goes up, America's stays down
    for i, (nm, col, xx, t0) in enumerate((("CUBA", ORANGE, 300, 2.1), ("USA", SKY, 780, 2.4))):
        a = eout(seg(lt, t0, t0 + .3)); up = 70 * ease(seg(lt, 2.9, 3.35)) if i == 0 else 0
        key(c, xx, 985 - up + 5 * math.sin(g * 3 + i), .8, a, col, 0.12 * math.sin(lt * 9) * (1 - seg(lt, 3.9, 4.2)) if i == 0 and lt > 3.3 else 0)
        text(c, nm, xx, 1222, 42, ICE, a, GH)
    if lt > 2.5: text(c, "2 KEYS", 540, 1060, 54, ICE, eout(seg(lt, 2.5, 2.8)) * (1 - seg(lt, 4.1, 4.3)), GH); text(c, "NEEDED", 540, 1112, 40, STEEL, eout(seg(lt, 2.5, 2.8)) * (1 - seg(lt, 4.1, 4.3)), GH)
    if lt > 4.3:   # the other way out: the base packs up and sails off
        u = seg(lt, 4.3, 5.9); base(c, lerp(500, 590, u), 1130 - 30 * math.sin(u * 3.1), .62, eout(seg(lt, 4.3, 4.6)), g)


def s5(c, lt, d, g):
    space(c, g); horizon(c, g, .7, -78 + 3 * lt, -42)
    hl(c, "THE RENT", "ABOUT $4,000 A YEAR", ORANGE, lt)
    v = int(round(4000 * eout(seg(lt, .35, 1.6)), -1)); k = back(seg(lt, 0, .45))
    check(c, lerp(1300, 540, eout(seg(lt, 0, .45))), 790, 1.28, 1, -.04 + .02 * math.sin(g * 2.4), f"${v:,}", seg(lt, .8, 2.0))
    boom(c, 760, 825, seg(lt, 1.5, 2.2), .6)
    for i in range(12):   # calendar months tick by under the check
        a = eout(seg(lt, .5 + i * .1, .7 + i * .1)); x = 540 + (i - 5.5) * 66
        soft(c, x - 27, 1090, 54, 60, 8, ORANGE if a > .5 else DARKP, a); text(c, "JFMAMJJASOND"[i], x, 1132, 34, SPACE, a, GH)
    text(c, "FOR ONE FULL YEAR", 540, 1205, 30, ICE, eout(seg(lt, 1.2, 1.5)), BODY, True, track=3)


def s6(c, lt, d, g):
    space(c, g); horizon(c, g, .6, -78 + 2 * lt, -42)
    late = lt > 4.75
    # tray that fills with one check after another
    n = 11; done = 0
    for i in range(n):
        t0 = .15 + i * .36; u = seg(lt, t0, t0 + .5)
        if u <= 0: continue
        r = [(-.05, -14), (.04, 12), (-.02, 4), (.06, -8)][i % 4]
        yy = lerp(600, 1040 - i * 24, u * u); xx = lerp(1350 if i % 2 else -270, 540 + r[1], eout(u)); done += u >= 1
        check(c, xx, yy, lerp(.7, .92, u), eout(seg(u, 0, .3)), lerp(.5, r[0], u), "$4,000", 1, seg(lt, 2.9, 3.2) if i == n - 1 else 0)
    soft(c, 215, 1170, 650, 60, 14, DARKP, 1, ORANGE, 1, 4)
    yr = int(lerp(1960, 2026, seg(lt, 1.9, 4.4)))
    if lt > 1.75: text(c, str(yr), 540, 1216, 48, ICE, 1, GH)
    else: text(c, "ONE EVERY YEAR", 540, 1213, 36, ICE, 1, GH)
    if late:
        c.save(); c.translate(540, 575); k = back(seg(lt, 4.8, 5.2)); c.scale(max(k, .02), max(k, .02)); base(c, 0, 90, .85, clamp(k), g); xmark(c, 0, 10, 92, clamp(seg(lt, 5.1, 5.4)), ORANGE, 20); c.restore()
    if late: hl(c, "CUBA CALLS THE BASE", "ILLEGAL", ORANGE, lt - 4.7)
    elif lt > 1.75: hl(c, "AFTER 1959, CUBA", "STOPPED CASHING THEM", ORANGE, lt - 1.7)
    else: hl(c, "THE US STILL", "SENDS THE CHECK", ORANGE, lt)


def s7(c, lt, d, g):
    space(c, g)
    G = cam((-77, 21, 2900, 540, 730), (-79, 22, 3300, 540, 710), seg(lt, 0, 2.5)); earth(c, G, g, HOT); topfade(c, 560)
    hl(c, "CUBA SAYS IT IS", "READY FOR BOTH", ORANGE, lt)
    x, y, _ = G.p(*GTM); base(c, x, y + 6, .6, 1, g)
    def talk(a):
        glass(c, -205, -150, 410, 300, a, SKY); rrect(c, -110, -112, 220, 116, 30); c.set_source_rgba(*SKY, a); c.fill(); c.move_to(-60, 0); c.line_to(-80, 40); c.line_to(-16, 0); c.fill()
        for i in range(3): c.arc(-48 + i * 48, -54 - 10 * max(0, math.sin(g * 7 - i * .9)), 13, 0, 6.2832); c.set_source_rgba(*SPACE, a); c.fill()
        text(c, "TO TALK", 0, 112, 50, ICE, a, GH)
    def guard(a):
        glass(c, -205, -150, 410, 300, a, ORANGE); z = 1 + .05 * math.sin(g * 6); c.save(); c.translate(0, -44); c.scale(z, z)
        c.move_to(0, -76); c.curve_to(26, -56, 52, -52, 72, -52); c.curve_to(72, 10, 44, 50, 0, 74); c.curve_to(-44, 50, -72, 10, -72, -52); c.curve_to(-52, -52, -26, -56, 0, -76); c.close_path()
        c.set_source_rgba(*ORANGE, a); c.fill_preserve(); c.set_source_rgba(*ICE, a); c.set_line_width(6); c.stroke(); c.restore(); text(c, "TO DEFEND", 0, 112, 50, ICE, a, GH)
    pop(c, 285, 1085, lt, .9, talk); pop(c, 710, 1085, lt, 2.1, guard)


def s8(c, lt, d, g):
    space(c, g)
    G = cam((-79, 22, 3000, 540, 800), (-50, 16, 440, 540, 790), seg(lt, 0, d + .7)); orbit(c, G, g, .2 * seg(lt, 1.5, 2.5)); earth(c, G, g, HOT)
    x, y, _ = G.p(*GTM); base(c, x, y + 5, lerp(.75, .5, seg(lt, 0, 3)), 1, g)
    pop(c, 540, 1130, lt, .2, lambda a: pill(c, "SAVE + SHARE", 0, 0, a))
    text(c, "SEND IT TO A FRIEND WHO LOVES MAPS", 540, 1235, 26, ICE, clamp(seg(lt, .3, .6)), BODY, True, track=2)


def sfx(starts, durs):
    fx = [(s - .2, "whoosh", -24) for s in starts[1:]]
    return fx + [(starts[5] + 2.25, "register", -28)]


EP = {"voice": "wd_gitmo_en", "lines": LINES, "tempo": 1.03, "lead": .2, "gap": .25, "tail": .9, "cap": CAP_STYLE,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7, s8], "music": "m01_tense_cinematic.mp3", "music_vol": .15, "sfx": sfx,
      "keys": ("base", "cuba", "leave", "hundreds", "troops", "training", "guantanamo", "bay", "spain", "rented", "refuel", "catch", "both",
               "agree", "leaves", "rent", "thousand", "check", "stopped", "illegal", "talk", "defend")}

"""World Decoded (GLOBE look): Japan approves a record defence plan, 18 Dec 2026 (cabinet of PM Sanae Takaichi).
Sources: The Defense Post (18 Dec), HNGN (19 Dec), Latin Times (18 Dec), PiQ / Reuters wire (18 to 19 Dec), Japan Times / Jiji
(China protests, 20 Dec). Facts: about 66.3 trillion yen (about $411bn) for fiscal 2027 to 2031, about 54% more than the 43 trillion
yen 2022 plan; signed a year earlier than planned; Takaichi cited a "strong sense of crisis"; submarines with vertical launch
missiles, decision on nuclear power by the end of fiscal 2027 (March 2028); target 80,000 drones a year by 2030; new missiles to
intercept hypersonic glide weapons; China named the greatest strategic challenge; China's defence ministry: "neo militarism";
North Korea also criticised it; the three non nuclear principles (not make, not possess, not allow in) are kept."""
import math, random
from mk import *
from wdg import *

LINES = ["Japan just approved four hundred and eleven billion dollars for its military. A record.",
         "Prime Minister Sanae Takaichi's cabinet signed it on Friday, a year early. She says Japan feels a strong sense of crisis.",
         "That's fifty four percent more than the last five year plan.",
         "It buys missile submarines, a goal of eighty thousand drones a year, and missiles to stop hypersonic weapons, which fly over five times the speed of sound.",
         "Japan may even make those submarines nuclear powered. That's the engine, not a bomb.",
         "Why? The plan calls China Japan's biggest challenge ever. China calls it new militarism.",
         "Japan says it still won't make, keep, or allow nuclear weapons.",
         "Save this, and send it to a friend who follows world news."]

FAR = (70, 25, 470)
JP1 = (137.5, 37.0, 1900, 540, 880)
JP2 = (136.5, 36.0, 2300, 540, 900)
REG = (125.0, 36.0, 1150, 540, 900)
TOKYO = (139.69, 35.69)
BEIJING = (116.4, 39.9)
GREYC = hexc("#56616F")
CHNC = hexc("#8A95A6")
RED_JP = hexc("#D7263D")
SEA_T, SEA_B = hexc("#0B2340"), hexc("#040B16")


def topfade(c, h=470, a=1.0):
    gr = cairo.LinearGradient(0, 0, 0, h); gr.add_color_stop_rgba(0, *SPACE, a); gr.add_color_stop_rgba(0.6, *SPACE, a * 0.7); gr.add_color_stop_rgba(1, *SPACE, 0)
    c.set_source(gr); c.rectangle(0, 0, W, h); c.fill()


def hl(c, l1, l2, col2, t, y=250, maxw=880):
    k1, k2 = eout(seg(t, 0.0, 0.45)), eout(seg(t, 0.12, 0.6))
    for s_, sz, yy, col, k in ((l1, 74, y, ICE, k1), (l2, 80, y + 92, col2, k2)):
        if not s_: continue
        font(c, GH, sz); w_ = c.text_extents(s_)[4]; sz = min(sz, sz * maxw / max(1, w_))
        text(c, s_, W / 2, yy + 24 * (1 - k), sz, col, k, GH)


def pop(c, x, y, lt, t0, fn):
    k = back(seg(lt, t0, t0 + 0.45)); a = clamp(seg(lt, t0, t0 + 0.3))
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(max(k, 0.02), max(k, 0.02)); fn(a); c.restore()


def label_at(c, G, lon, lat, s, a, col=ICE, size=34):
    x, y, z = G.p(lon, lat)
    if z > 0 and a > 0: text(c, s, x, y, size, col, a, GH)


def flag_jp(c, x, y, w, a):
    h = w * 0.66
    c.rectangle(x, y, w, h); c.set_source_rgba(*ICE, a); c.fill()
    c.arc(x + w / 2, y + h / 2, h * 0.3, 0, 6.2832); c.set_source_rgba(*RED_JP, a); c.fill()


def xmark(c, x, y, r, a, col=ORANGE, lw=10):
    c.set_source_rgba(*col, a); c.set_line_width(lw); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(x - r, y - r); c.line_to(x + r, y + r); c.move_to(x + r, y - r); c.line_to(x - r, y + r); c.stroke()


def tick(c, x, y, r, a, col=ORANGE, lw=10):
    c.set_source_rgba(*col, a); c.set_line_width(lw); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(x - r, y); c.line_to(x - r * 0.3, y + r * 0.7); c.line_to(x + r, y - r * 0.7); c.stroke()


def sub(c, x, y, s, a, g, core=0.0, hatch=0.0):
    """side on submarine facing right; core>0 lights the reactor engine room, hatch>0 opens missile tubes"""
    if a <= 0: return
    c.save(); c.translate(x, y + 4 * math.sin(g * 1.4)); c.scale(s, s)
    body = hexc("#3B4757")
    rrect(c, -230, -42, 460, 84, 42); c.set_source_rgba(*body, a); c.fill()
    rrect(c, -40, -96, 120, 60, 14); c.fill()                                    # sail
    c.move_to(-230, 0); c.line_to(-290, -40); c.line_to(-290, 40); c.close_path(); c.fill()   # tail fins
    c.set_source_rgba(*ICE, 0.25 * a); c.set_line_width(2); rrect(c, -230, -42, 460, 84, 42); c.stroke()
    for k in range(4):                                                          # missile hatches on the deck
        hx = 110 + k * 26
        c.rectangle(hx, -46 - 10 * hatch, 18, 6); c.set_source_rgba(*(ORANGE if hatch > 0 else STEEL), a); c.fill()
    if core > 0:
        glow(c, -150, 0, 110, ORANGE, 0.55 * a * core)
        rrect(c, -200, -26, 100, 52, 12); c.set_source_rgba(*ORANGE, a * core); c.fill()
        # atom symbol on the engine room
        c.save(); c.translate(-150, 0); c.set_source_rgba(*SPACE, a * core); c.set_line_width(3)
        for r in (0, 1.05, 2.1):
            c.save(); c.rotate(r + g * 0.6); c.scale(1, 0.38); c.new_sub_path(); c.arc(0, 0, 22, 0, 6.2832); c.restore(); c.stroke()
        c.arc(0, 0, 4, 0, 6.2832); c.fill(); c.restore()
    for k in range(5):                                                          # bubbles from the propeller
        u = (g * 0.7 + k / 5) % 1
        c.arc(-300 - 50 * u, -10 + 30 * math.sin(k * 2.1) - 60 * u, 4 + 5 * u, 0, 6.2832); c.set_source_rgba(*SKY, 0.4 * (1 - u) * a); c.fill()
    c.restore()


def sea(c, top, a=1.0, g=0.0):
    vgrad(c, 0, top, W, H - top, SEA_T, SEA_B, a, a)
    c.set_source_rgba(*SKY, 0.35 * a); c.set_line_width(3)
    for k in range(2):
        for i in range(0, W + 60, 12):
            yy = top + k * 14 + 5 * math.sin(i * 0.02 + g * 2 + k)
            (c.move_to if i == 0 else c.line_to)(i, yy)
        c.stroke()


def drone(c, x, y, s, a, g, col=ICE):
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(*col, a); c.set_line_width(4)
    c.move_to(-26, -12); c.line_to(26, 12); c.move_to(26, -12); c.line_to(-26, 12); c.stroke()
    rrect(c, -10, -7, 20, 14, 5); c.fill()
    for dx, dy in ((-26, -12), (26, -12), (-26, 12), (26, 12)):
        w_ = 16 * abs(math.cos(g * 30 + dx))
        c.save(); c.translate(dx, dy - 4); c.scale(max(0.1, w_ / 16), 0.25); c.arc(0, 0, 16, 0, 6.2832); c.restore()
        c.set_source_rgba(*col, 0.6 * a); c.fill(); c.set_source_rgba(*col, a)
    c.restore()


def rocket(c, x, y, ang, s, a, col=ICE, flame=True):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    if flame:
        c.move_to(-30, 0); c.line_to(-70, -6); c.line_to(-70, 6); c.close_path(); c.set_source_rgba(*ORANGE, 0.85 * a); c.fill()
    rrect(c, -30, -7, 56, 14, 7); c.set_source_rgba(*col, a); c.fill()
    c.move_to(26, -7); c.line_to(42, 0); c.line_to(26, 7); c.close_path(); c.fill()
    c.restore()


# ---------- scenes ----------
def s0(c, lt, d, g):
    space(c, g)
    G = cam(FAR, JP1, seg(lt, 0.0, 3.0))
    if G.R < 900: orbit(c, G, g, 0.22 * (1 - seg(lt, 1.4, 2.4)))
    earth(c, G, g, {"JPN": ORANGE}, 0.6 + 0.4 * eout(seg(lt, 1.2, 2.2)))
    topfade(c, 440, 0.85)
    hl(c, "$411 BILLION", "FOR JAPAN'S MILITARY", ORANGE, lt + 0.7)
    if lt > 2.4: pin(c, G, *TOKYO, "TOKYO", g, eout(seg(lt, 2.4, 2.9)), side=1, dy=-110)
    if lt > 2.2: label_at(c, G, 133.5, 40.6, "JAPAN", eout(seg(lt, 2.2, 2.7)), ICE, 46)
    # counter climbs to 411 while the globe lands, then the RECORD stamp hits on "a record"
    if lt > 2.6:
        v = int(411 * eout(seg(lt, 2.6, 3.8)))
        pop(c, 540, 1130, lt, 2.6, lambda a: stat(c, 0, 0, f"${v} BILLION", "FIVE YEARS, 2027 TO 2031", a, ORANGE, 640, 170, 78))
    if lt > d - 1.3:
        k = back(seg(lt, d - 1.3, d - 0.9)); a = clamp(seg(lt, d - 1.3, d - 1.1))
        c.save(); c.translate(760, 1010); c.rotate(-0.14); c.scale(max(k, 0.02), max(k, 0.02))
        rrect(c, -130, -44, 260, 88, 10); c.set_source_rgba(*ICE, a); c.set_line_width(7); c.stroke()
        text(c, "RECORD", 0, 20, 52, ICE, a, GH); c.restore()


def s1(c, lt, d, g):
    space(c, g); horizon(c, g, 0.85, 139, 30)
    hl(c, "SIGNED FRIDAY", "A YEAR EARLY", ORANGE, lt)
    a = eout(seg(lt, 0.2, 0.6))
    c.set_source_rgba(*STEEL, a); c.rectangle(142, 600, 5, 300); c.fill()
    flag_jp(c, 147, 600 + 3 * math.sin(g * 2), 110, a)
    # the plan itself is the hero: a big document that slides in, pages flick, then APPROVED is stamped
    da = eout(seg(lt, 0.3, 0.8))
    if da > 0:
        c.save(); c.translate(480 + 80 * (1 - da), 820 + 6 * math.sin(g * 1.3)); c.rotate(-0.05 + 0.01 * math.sin(g))
        glow(c, 0, 0, 300, SKY, 0.15 * da)
        for k in range(2, 0, -1):
            rrect(c, -170 + k * 10, -210 + k * 10, 340, 420, 10); c.set_source_rgba(*hexc("#B7C2D0"), da * 0.7); c.fill()
        rrect(c, -170, -210, 340, 420, 10); c.set_source_rgba(*hexc("#EDF2F8"), da); c.fill()
        text(c, "DEFENCE PLAN", 0, -150, 34, SPACE, da, GH)
        text(c, "2027 TO 2031", 0, -112, 22, STEEL, da, BODY, True, track=3)
        nl = int(8 * clamp(seg(lt, 0.6, 1.6)))
        for i in range(nl): c.set_source_rgba(*hexc("#B7C2D0"), da); c.rectangle(-130, -70 + i * 30, 260 - 60 * (i % 3 == 2), 4); c.fill()
        st = back(seg(lt, 1.8, 2.2))
        if st > 0:
            c.save(); c.translate(20, 120); c.rotate(-0.22); c.scale(max(st, 0.02), max(st, 0.02))
            rrect(c, -140, -40, 280, 80, 10); c.set_source_rgba(*ORANGE, da); c.set_line_width(7); c.stroke()
            text(c, "APPROVED", 0, 18, 48, ORANGE, da, GH); c.restore()
        c.restore()
    k = eout(seg(lt, 0.8, 1.2)); glass(c, 300, 1080, 480, 104, k, ORANGE)
    text(c, "SANAE TAKAICHI'S CABINET", 540, 1127, 32, ICE, k, GH); text(c, "JAPAN'S PRIME MINISTER AND MINISTERS", 540, 1163, 18, ICE, 0.8 * k, BODY, True, track=2)
    pop(c, 830, 700, lt, 2.4, lambda a: (glass(c, -100, -80, 200, 160, a, STEEL),
        text(c, "DUE", 0, -32, 24, STEEL, a, BODY, True, track=3),
        text(c, "2027" if lt < 3.2 else "2026", 0, 40, 60, ICE if lt < 3.2 else ORANGE, a, GH)))
    t0 = d - 2.6
    if lt > t0:
        k = eout(seg(lt, t0, t0 + 0.4))
        glass(c, 140, 440, 800, 110, k, ORANGE)
        text(c, "\u201cA STRONG SENSE OF CRISIS\u201d", 540, 507, 44, ICE, k, GH)


def s2(c, lt, d, g):
    space(c, g); horizon(c, g, 0.75, 139, 25)
    hl(c, "BIGGER THAN", "THE LAST PLAN", ORANGE, lt)
    base_y = 1150
    for i, (lab, val, h, col, t0) in enumerate((("2022 PLAN", "43", 360, STEEL, 0.1), ("NEW PLAN", "66.3", 555, ORANGE, 0.4))):
        k = ease(seg(lt, t0, t0 + 0.9)); a = clamp(seg(lt, t0, t0 + 0.2))
        x = 290 + i * 300; hh = h * k
        rrect(c, x - 100, base_y - hh, 200, hh, 14); c.set_source_rgba(*col, a); c.fill()
        text(c, f"\u00a5{val}T", x, base_y - hh - 22, 52, ICE, a, GH)
        text(c, lab, x, base_y + 44, 24, ICE, 0.85 * a, BODY, True, track=2)
    text(c, "YEN, TRILLIONS", 540, base_y + 82, 20, STEEL, clamp(seg(lt, 0.6, 0.9)), BODY, True, track=3)
    pop(c, 820, 560, lt, 1.2, lambda a: (glow(c, 0, 0, 160, ORANGE, 0.3 * a), c.arc(0, 0, 105, 0, 6.2832), c.set_source_rgba(*ORANGE, a), c.fill(),
                                         text(c, "+54%", 0, 20, 58, SPACE, a, GH)))


def s3(c, lt, d, g):
    space(c, g)
    hl(c, "WHAT IT", "BUYS", ORANGE, lt)
    tA, tB, tC = 0.0, 2.4, 4.5
    # scoreboard chips under the headline
    for i, (s_, t0) in enumerate((("SUBMARINES", tA + 0.4), ("DRONES", tB), ("INTERCEPTORS", tC))):
        k = eout(seg(lt, t0, t0 + 0.3)); x = 210 + i * 330
        if k <= 0: continue
        font(c, BODY, 22, True); tw = c.text_extents(s_)[4]
        rrect(c, x - tw / 2 - 22, 440, tw + 44, 50, 25); c.set_source_rgba(*hexc("#0E1A2B"), 0.85 * k); c.fill()
        c.set_source_rgba(*ORANGE, k); c.set_line_width(2); rrect(c, x - tw / 2 - 22, 440, tw + 44, 50, 25); c.stroke()
        text(c, s_, x, 473, 22, ICE, k, BODY, True, track=1)
    # A: submarine fires a missile straight up
    if lt < tB + 0.4:
        a = eout(seg(lt, 0.1, 0.5)) * (1 - seg(lt, tB, tB + 0.4))
        sea(c, 820, a, g)
        sub(c, 560, 1010, 1.55, a, g, 0, seg(lt, 0.8, 1.1))
        if lt > 1.1:
            u = seg(lt, 1.1, 2.4); y = 940 - 420 * ease(u)
            rocket(c, 730, y, -math.pi / 2, 1.6, a * (1 - seg(u, 0.85, 1)))
            c.set_source_rgba(*ICE, 0.3 * a); c.set_line_width(6); c.move_to(730, 950); c.line_to(730, y + 70); c.stroke()
        pop(c, 540, 1205, lt, 0.6, lambda k: text(c, "LONG RANGE MISSILES FROM UNDER THE SEA", 0, 0, 26, ICE, k * a, BODY, True, track=2))
    # B: a swarm of drones fills the sky, counter to 80,000
    if tB - 0.2 < lt < tC + 0.4:
        a = eout(seg(lt, tB - 0.2, tB + 0.2)) * (1 - seg(lt, tC, tC + 0.4))
        horizon(c, g, 0.6 * a, 139, 30)
        rnd = random.Random(8)
        for j in range(26):
            x0, y0 = rnd.uniform(-200, 1000), rnd.uniform(560, 900); sp = rnd.uniform(140, 260); t0 = tB + j * 0.05
            if lt < t0: continue
            x = (x0 + sp * (lt - tB)) % 1000 - 40
            drone(c, x, y0 + 10 * math.sin(g * 3 + j), rnd.uniform(1.0, 1.6), a * clamp(seg(lt, t0, t0 + 0.2)), g)
        v = int(80000 * eout(seg(lt, tB + 0.2, tB + 1.4)))
        pop(c, 540, 1130, lt, tB + 0.2, lambda k: stat(c, 0, 0, f"{v:,}", "DRONES A YEAR, GOAL BY 2030", k * a, ORANGE, 640, 170, 84))
    # C: a hypersonic glider streaks in, an interceptor rises and hits it
    if lt > tC - 0.2:
        a = eout(seg(lt, tC - 0.2, tC + 0.2))
        horizon(c, g, 0.6 * a, 139, 30)
        u = seg(lt, tC + 0.2, tC + 2.6)
        hx, hy = 1100 - 900 * u, 600 + 200 * u
        hit = u >= 1
        if not hit:
            for k in range(14):
                c.set_source_rgba(*ORANGE, 0.5 * (1 - k / 14) * a); c.arc(hx + k * 30, hy - k * 6.7, 14 - k * 0.7, 0, 6.2832); c.fill()
            rocket(c, hx, hy, math.pi + 0.22, 1.8, a, ORANGE, False)
            ui = seg(lt, tC + 1.2, tC + 2.6); iy = 1120 - (1120 - 800) * ease(ui); ix = 380 - 180 * ease(ui)
            if ui > 0: rocket(c, ix, iy, -math.pi / 2 - 0.5 * ui, 1.5, a, ICE)
        else:
            k = seg(lt, tC + 2.6, tC + 3.4)
            for r_, al in ((60 + 220 * k, 0.6), (30 + 120 * k, 0.9)):
                c.new_sub_path(); c.arc(200, 800, r_, 0, 6.2832); c.set_source_rgba(*ICE, al * (1 - k) * a); c.set_line_width(6); c.stroke()
            glow(c, 200, 800, 160, ORANGE, 0.7 * (1 - k) * a)
        pop(c, 600, 1130, lt, tC + 0.4, lambda k: (glass(c, -340, -90, 680, 180, k * a, ORANGE),
            text(c, "HYPERSONIC", 0, 6, 64, ORANGE, k * a, GH),
            text(c, "OVER 5 TIMES THE SPEED OF SOUND", 0, 56, 24, ICE, k * a, BODY, True, track=2)))


def s4(c, lt, d, g):
    space(c, g)
    hl(c, "NUCLEAR", "POWERED?", ORANGE, lt)
    sea(c, 560, eout(seg(lt, 0.0, 0.3)), g)
    sub(c, 560, 760, 1.25, eout(seg(lt, 0.1, 0.4)), g, seg(lt, 0.6, 1.1))
    if lt > 1.0:
        k = eout(seg(lt, 1.0, 1.4)); c.set_source_rgba(*ORANGE, k); c.set_line_width(3)
        c.move_to(372, 800); c.line_to(300, 880); c.stroke()
        text(c, "DECIDE BY 2028", 300, 920, 30, ORANGE, k, GH)
    for i, (lab, sub_, ok, t0) in enumerate((("THE ENGINE", "NUCLEAR POWER RUNS THE SUB", True, d - 2.4), ("A BOMB", "NOT NUCLEAR WEAPONS", False, d - 1.5))):
        def card(a, lab=lab, sub_=sub_, ok=ok):
            glass(c, -330, -70, 660, 140, a, ORANGE if ok else STEEL)
            text(c, lab, -40, 8, 52, ICE, a, GH); text(c, sub_, -40, 46, 20, ICE, 0.8 * a, BODY, True, track=2)
            (tick if ok else xmark)(c, 260, 0, 26, a, ORANGE if ok else ICE)
        pop(c, 540, 1020 + i * 155, lt, max(1.3, t0), card)


def s5(c, lt, d, g):
    space(c, g)
    G = cam(JP2, REG, seg(lt, 0.0, 1.6))
    earth(c, G, g, {"JPN": ORANGE, "CHN": CHNC}); topfade(c, 460, 0.9)
    hl(c, "WHY?", "CHINA", ORANGE, lt)
    label_at(c, G, 105, 34, "CHINA", eout(seg(lt, 0.9, 1.3)), SPACE, 48)
    if lt > 1.2: pin(c, G, *BEIJING, "BEIJING", g, eout(seg(lt, 1.2, 1.6)), side=-1, dy=-100)
    if lt > 1.0: pin(c, G, *TOKYO, "TOKYO", g, eout(seg(lt, 1.0, 1.4)), side=1, dy=-100)
    if lt > 1.4:
        great_arc(c, G, TOKYO, BEIJING, seg(lt, 1.4, 2.4), 1.0, ORANGE)
    pop(c, 540, 990, lt, 1.6, lambda a: (glass(c, -380, -70, 760, 140, a, ORANGE),
        text(c, "\u201cGREATEST CHALLENGE EVER\u201d", 0, 8, 46, ICE, a, GH), text(c, "JAPAN'S PLAN, ON CHINA", 0, 46, 20, ORANGE, a, BODY, True, track=3)))
    t0 = d - 2.0
    pop(c, 540, 1140, lt, t0, lambda a: (glass(c, -380, -62, 760, 124, a, STEEL),
        text(c, "\u201cNEO MILITARISM\u201d", 0, 6, 46, ICE, a, GH), text(c, "CHINA'S DEFENCE MINISTRY, ON JAPAN", 0, 42, 20, STEEL, a, BODY, True, track=3)))


def s6(c, lt, d, g):
    space(c, g); horizon(c, g, 0.8, 139, 30)
    hl(c, "STILL NO", "NUCLEAR WEAPONS", ORANGE, lt)
    pop(c, 540, 520, lt, 0.0, lambda a: (glass(c, -330, -40, 660, 80, a, STEEL), text(c, "JAPAN'S 3 NON NUCLEAR RULES", 0, 10, 26, ICE, a, BODY, True, track=2)))
    for i, (w_, t0) in enumerate((("MAKE", 0.5), ("KEEP", 1.1), ("ALLOW IN", 1.7))):
        def card(a, w_=w_, t0=t0):
            glass(c, -330, -64, 660, 128, a, ORANGE)
            text(c, "NO", -220, 20, 56, ORANGE, a, GH); text(c, w_, 40, 20, 56, ICE, a, GH)
            xmark(c, 270, 0, 22 * clamp(seg(lt, t0 + 0.2, t0 + 0.5)) + 0.01, a, ORANGE, 9)
        pop(c, 540, 700 + i * 160, lt, t0, card)


def s7(c, lt, d, g):
    space(c, g)
    G = cam(JP1, (150, 25, 500), seg(lt, 0, d + 0.9)); orbit(c, G, g, 0.2 * seg(lt, 1, 2)); earth(c, G, g, {"JPN": ORANGE}, 0.9)
    pop(c, 540, 1110, lt, 0.2, lambda a: pill(c, "SAVE + SHARE", 0, 0, a))
    text(c, "SEND IT TO A FRIEND WHO FOLLOWS WORLD NEWS", 540, 1215, 26, ICE, clamp(seg(lt, 0.3, 0.6)), BODY, True, track=2)


def sfx(starts, durs):
    return [(s - 0.2, "whoosh", -24) for s in starts[1:]]


EP = {"voice": "wd_japan_en", "lines": LINES, "tempo": 1.1, "lead": 0.2, "gap": 0.25, "tail": 0.9, "cap": CAP_STYLE,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m01_tense_cinematic.mp3", "music_vol": 0.15, "sfx": sfx,
      "keys": ("japan", "japan's", "military", "record", "takaichi's", "friday", "crisis", "percent", "submarines", "drones",
               "hypersonic", "nuclear", "engine", "bomb", "china", "china's", "militarism", "weapons")}

"""Why the Strait of Hormuz matters. Evergreen. Sources: straits.live 2 Jan 2027 (between Iran and Oman, close to a fifth of world oil),
Iraqi News 2 Jan 2027 (about one fifth of world oil consumption), Wikipedia 2026 Hormuz crisis (over 20% of oil trade). Status now: left out, reports conflict."""
from mk_eps.wd_safe import *
LINES = ["This narrow strip of water can change fuel prices everywhere.",
         "It is the Strait of Hormuz... a sea lane between Iran and Oman.",
         "In normal times, close to a fifth of the world's oil sails through it.",
         "That oil goes on to power cars, planes and factories around the world.",
         "So when ships slow down here, oil gets harder to move... and the whole world feels it.",
         "Save this, and send it to a friend who drives."]
wt = wtf(LINES); HOT = {"IRN": SLATE, "OMN": hexc("#2F5A86")}; STR = (56.5, 26.0, 5600, 540, 900)


def water(c, G, a, g):
    for w, al in ((60, 0.18), (34, 0.3)):
        c.set_source_rgba(*ORANGE, al * a * (0.8 + 0.2 * math.sin(g * 4))); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
        for j, p in enumerate(LANE[1:6]): (c.move_to if j == 0 else c.line_to)(*G.p(*p)[:2])
        c.stroke()


def s0(c, lt, d, g):
    space(c, g); G = cam((45, 20, 520, 540, 900), STR, seg(lt, -0.3, 2.8))
    if G.R < 900: orbit(c, G, g, 0.2)
    earth(c, G, g, HOT, 1, lift=6); water(c, G, clamp(seg(G.R, 900, 3000)), g); rings_on(c, *G.p(56.5, 26.4)[:2], g, 1, 130)
    lane_ships(c, G, lt + 3, clamp(seg(G.R, 1500, 3500)), n=8, rate=0.06)
    topfade(c, 620); hl(c, "THIS STRIP OF WATER", "MOVES FUEL PRICES", ORANGE, lt + 0.7)


def s1(c, lt, d, g):
    space(c, g); G = cam(STR, (56.3, 25.8, 4300, 540, 880), seg(lt, 0, d)); earth(c, G, g, HOT, 1, lift=8)
    ti, to = wt(1, "iran", d), wt(1, "oman", d)
    water(c, G, 1, g); lane_line(c, G, 1); lane_ships(c, G, lt + 6, 1, n=8, rate=0.06)
    tag_at(c, G, 56.2, 28.2, "IRAN", clamp(seg(lt, ti - 0.2, ti + 0.1)), ICE, SPACE, 40)
    tag_at(c, G, 57.0, 23.4, "OMAN", clamp(seg(lt, to - 0.2, to + 0.1)), ICE, SPACE, 40)
    topfade(c, 560); hl(c, "THE STRAIT", "OF HORMUZ", ORANGE, lt)
    pop(c, 540, 590, lt, wt(1, "sea", d) - 0.1, lambda a: badge(c, "STRAIT = A NARROW SEA LANE", 0, 0, a, ICE, 32))


def s2(c, lt, d, g):
    space(c, g); horizon(c, g, 0.5, 56 + lt * 0.5, -22); tf = wt(2, "fifth", d)
    for i in range(5):
        k = back(seg(lt, 0.1 + i * 0.1, 0.5 + i * 0.1)); hot = i == 2; lift = 60 * eout(seg(lt, tf, tf + 0.4)) * hot
        a = clamp(seg(lt, 0.1 + i * 0.1, 0.4 + i * 0.1)) * (1 if hot else 1 - 0.65 * seg(lt, tf, tf + 0.4))
        if hot: glow(c, 200 + i * 165, 860 - lift, 200, ORANGE, 0.5 * seg(lt, tf, tf + 0.4))
        barrel(c, 200 + i * 165, 860 - lift + 8 * math.sin(g * 2.2 + i), max(0.02, k) * (1 + 0.15 * (lift / 60)), a, g)
    topfade(c, 560); hl(c, "CLOSE TO 1 IN 5", "BARRELS OF OIL", ORANGE, lt)
    pop(c, 500, 1110, lt, tf + 0.2, lambda a: badge(c, "SAILS THROUGH THIS STRAIT", 0, 0, a, ORANGE, 36))
    pop(c, 500, 1185, lt, 0.2, lambda a: badge(c, "IN NORMAL TIMES", 0, 0, a, ICE, 28))


def s3(c, lt, d, g):
    space(c, g); horizon(c, g, 0.5, 56 + lt * 0.8, -22); tc, tp, tf = wt(3, "cars", d), wt(3, "planes", d), wt(3, "factories", d)
    bob = lambda k: 7 * math.sin(g * 1.8 + k)
    for yy, t, lab in ((650, tc, "CARS"), (845, tp, "PLANES"), (1060, tf, "FACTORIES")):
        k = clamp(seg(lt, t - 0.2, t + 0.1)); glass(c, 120, yy - 92, 790, 180, 0.35 + 0.65 * k, ORANGE if k else STEEL)
        text(c, lab, 870, yy + 18, 48, ICE, 0.3 + 0.7 * k, GH, align="r")
    car(c, 300, 685, 0.95, 0.35 + 0.65 * seg(lt, tc - 0.2, tc + 0.1), g); airliner(c, 320, 845 + bob(1), 0.95, 0.35 + 0.65 * seg(lt, tp - 0.2, tp + 0.1), g, ORANGE)
    factory(c, 290, 1088, 0.85, 0.35 + 0.65 * seg(lt, tf - 0.2, tf + 0.1), g)
    topfade(c, 530); hl(c, "WHAT THE OIL", "POWERS", ORANGE, lt)


def s4(c, lt, d, g):
    th, tw = wt(4, "harder", d), wt(4, "world", d)
    space(c, g)
    if lt < tw - 0.3:
        sea(c, g, 1000); v = 1 - 0.8 * ease(seg(lt, 0.3, th))
        for i in range(3): cship(c, (-60 + i * 400 + 90 * (lt if lt < 0.3 else 0.3 + (lt - 0.3) * max(0.25, v))) , 985, 1.0, "tanker", 1, g)
        topfade(c, 560); hl(c, "WHEN SHIPS", "SLOW DOWN HERE", ORANGE, lt)
        pop(c, 540, 700, lt, th - 0.2, lambda a: badge(c, "OIL IS HARDER TO MOVE", 0, 0, a, ICE, 38))
    else:
        t = lt - tw + 0.3; G = cam((56, 26, 620, 540, 860), (40 + 8 * t, 20, 480, 540, 860), seg(t, 0, 1.8)); orbit(c, G, g, 0.2); earth(c, G, g, {}, 1)
        x, y, _ = G.p(56.5, 26.4); glow(c, x, y, 60, ORANGE, 0.9)
        for j in range(4):
            u = (t * 0.55 + j / 4) % 1; c.save(); c.new_sub_path(); c.arc(G.cx, G.cy, G.R, 0, 6.2832); c.clip(); c.new_sub_path(); c.arc(x, y, 20 + 800 * u, 0, 6.2832); c.set_source_rgba(*ORANGE, (1 - u) * 0.8); c.set_line_width(9); c.stroke(); c.restore()
        topfade(c, 560); hl(c, "THE WHOLE WORLD", "FEELS IT", ORANGE, t)


def s5(c, lt, d, g): end_scene(c, lt, d, g, HOT, "SEND THIS TO", "A FRIEND WHO DRIVES", 0.3, STR, lambda c, G, lt, g: rings_on(c, *G.p(56.5, 26.4)[:2], g, 1, 130))


EP = dict(BASE_EP, voice="wd_hormuzwhy_en", lines=LINES, scenes=[s0, s1, s2, s3, s4, s5],
          keys=("water", "fuel", "prices", "hormuz", "iran", "oman.", "fifth", "oil", "cars,", "planes", "factories", "slow", "world", "save", "send"))

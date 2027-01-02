"""Why oil jumped. Sources: Al Jazeera 2 Jan 2027 (Brent settled $90.33 on Thu 31 Dec, up 7.1%), straits.live 2 Jan ($90.26, +7.04%),
Mehr citing Reuters (up $6.01, 7.1%, to $90.33). Last trading day of 2026. No forecast."""
from mk_eps.wd_safe import *
LINES = ["Oil jumped about seven percent in one day. Here is why.",
         "On the last day of 2026, Brent, the world's main oil price, closed at about ninety dollars a barrel.",
         "Oil is bought and sold all over the world. When traders fear supply could be cut, they pay more now, to be safe.",
         "Dearer oil can then raise the cost of fuel, flights, and even food, because food has to travel too.",
         "And when the fear fades, the price can fall again.",
         "Save this, and send it to someone who asks why prices move."]
wt = wtf(LINES)


def arrow(c, x, y, h, a, col, up=True, w=90):
    """fat arrow growing from y; up or down"""
    if h < 20 or a <= 0: return
    s = -1 if up else 1
    c.move_to(x - w / 2, y); c.line_to(x - w / 2, y + s * (h - 90)); c.line_to(x - w, y + s * (h - 90)); c.line_to(x, y + s * h); c.line_to(x + w, y + s * (h - 90)); c.line_to(x + w / 2, y + s * (h - 90)); c.line_to(x + w / 2, y); c.close_path()
    c.set_source_rgba(*col, a); c.fill()


def s0(c, lt, d, g):
    space(c, g); horizon(c, g, 0.55, 50 + lt * 0.8, -22); k = eout(seg(lt, -0.3, 1.6))
    arrow(c, 720, 1130, 120 + 430 * k + 10 * math.sin(g * 4), 1, ORANGE); glow(c, 720, 850, 260, ORANGE, 0.25)
    barrel(c, 320, 930 - 50 * k + 10 * math.sin(g * 2.5), 1.75, 1, g)
    topfade(c, 620); hl(c, "OIL JUMPED 7%", "IN ONE DAY", ORANGE, lt + 0.7)
    text(c, f"+{7 * k:.0f}%", 720, 1210, 78, ORANGE, 1, GH)


def s1(c, lt, d, g):
    space(c, g); horizon(c, g, 0.5, 50 + lt * 0.5, -22); tb, tn = wt(1, "brent", d), wt(1, "ninety", d)
    pop(c, 250, 720, lt, 0.0, lambda a: calpage(c, 0, 0, a, "DEC", "31", rot=-0.05 + 0.02 * math.sin(g * 2)))
    barrel(c, 250, 1030 + 7 * math.sin(g * 2), 1.15, clamp(seg(lt, 0.2, 0.5)), g)
    v = 84.3 + 6 * ease(seg(lt, tb + 0.4, tn + 0.6)); k = (v - 84.3) / 6
    glass(c, 440, 590, 460, 560, 1, ORANGE); text(c, "BRENT", 670, 660, 46, ICE, 1, GH); text(c, "MAIN WORLD OIL PRICE", 670, 702, 25, STEEL, 1, BODY, True)
    text(c, f"${v:.0f}", 670, 850, 130, ORANGE, 1, GH); text(c, "A BARREL", 670, 905, 30, ICE, 1, BODY, True, track=2)
    rrect(c, 490, 970, 360, 46, 23); c.set_source_rgba(*STEEL, 0.35); c.fill(); rrect(c, 490, 970, 120 + 240 * k, 46, 23); c.set_source_rgba(*ORANGE, 1); c.fill()
    text(c, "$84 THE DAY BEFORE", 670, 1085, 28, ICE, 0.9, BODY, True)
    topfade(c, 540); hl(c, "LAST DAY OF 2026", "ABOUT $90 A BARREL", ORANGE, lt)


def s2(c, lt, d, g):
    tf, tp = wt(2, "fear", d), wt(2, "pay", d)
    space(c, g)
    if lt < tf - 0.5:
        G = cam((20, 20, 480, 540, 860), (70, 20, 520, 540, 860), seg(lt, 0, tf)); orbit(c, G, g, 0.2); earth(c, G, g, {})
        for i, (p, q) in enumerate([((50, 27), (116, 30)), ((50, 27), (78, 20)), ((50, 27), (4, 50)), ((50, 27), (30, 0)), ((50, 27), (100, 5))]): great_arc(c, G, p, q, seg(lt, 0.1 + i * 0.2, 0.9 + i * 0.2), 0.8, ORANGE)
        topfade(c, 560); hl(c, "OIL IS TRADED", "ALL OVER THE WORLD", ORANGE, lt); return
    t = lt - tf + 0.5; horizon(c, g, 0.5, 50 + lt * 0.5, -22)
    for i in range(3): person(c, 220 + i * 290, 1140 + 6 * math.sin(g * 3 + i * 2), 0.72, {"top": [hexc("#3A4658"), hexc("#2F5A86"), hexc("#4A5568")][i], "smile": -0.3}, a=clamp(seg(t, 0.05 * i, 0.3 + 0.05 * i)), rim=ORANGE)
    barrel(c, 510, 590 + 6 * math.sin(g * 2), 0.62, clamp(seg(t, 0, 0.3)) * (0.75 + 0.25 * math.sin(g * 6)) * (1 - seg(lt, tp - 0.3, tp)), g)
    topfade(c, 540)
    if lt < tp - 0.2: hl(c, "TRADERS FEAR", "LESS SUPPLY", ORANGE, t)
    else:
        hl(c, "SO THEY", "PAY MORE NOW", ORANGE, lt - tp + 0.2)
        for i in range(3): pop(c, 220 + i * 290, 640, lt, tp + i * 0.25, lambda a, i=i: badge(c, "$" * (i + 1), 0, 0, a, ORANGE, 44))


def s3(c, lt, d, g):
    space(c, g); horizon(c, g, 0.5, 50 + lt * 0.5, -22); T = [wt(3, w, d) for w in ("fuel", "flights", "food")]
    for yy, t, lab in ((650, T[0], "FUEL"), (845, T[1], "FLIGHTS"), (1040, T[2], "FOOD")):
        k = clamp(seg(lt, t - 0.2, t + 0.1)); glass(c, 120, yy - 88, 790, 172, 0.35 + 0.65 * k, ORANGE if k else STEEL); text(c, lab, 740, yy + 18, 50, ICE, 0.3 + 0.7 * k, GH, align="r")
        if k > 0: arrow(c, 830, yy + 52 + 5 * math.sin(g * 5), 40 + 66 * eout(seg(lt, t, t + 0.5)) + 10, k, ORANGE, w=30) if False else text(c, "+", 832, yy + 32, 92, ORANGE, k, GH)
    f = lambda i: 0.35 + 0.65 * seg(lt, T[i] - 0.2, T[i] + 0.1)
    car(c, 290, 685, 0.9, f(0), g); airliner(c, 285, 845 + 6 * math.sin(g * 2), 0.74, f(1), g, ORANGE)
    # food: bread, apple, milk
    a = f(2); y = 1040 + 4 * math.sin(g * 2.4)
    c.set_source_rgba(*hexc("#D9A45B"), a); rrect(c, 170, y - 20, 100, 60, 26); c.fill()
    c.new_sub_path(); c.arc(320, y + 8, 32, 0, 6.2832); c.set_source_rgba(*hexc("#E2574C"), a); c.fill(); c.set_source_rgba(*GREEN, a); c.rectangle(318, y - 40, 6, 18); c.fill()
    c.set_source_rgba(*ICE, a); rrect(c, 380, y - 36, 50, 78, 8); c.fill(); c.move_to(380, y - 32); c.line_to(405, y - 58); c.line_to(430, y - 32); c.close_path(); c.fill()
    topfade(c, 530); hl(c, "DEARER OIL CAN RAISE", "ALL OF THIS", ORANGE, lt)


def s4(c, lt, d, g):
    space(c, g); horizon(c, g, 0.55, 50 + lt * 0.8, -22); tf = wt(4, "fall", d); k = eout(seg(lt, tf - 0.5, tf + 0.5))
    barrel(c, 320, 800 + 140 * k + 8 * math.sin(g * 2.5), 1.6, 1, g); arrow(c, 720, 640, 120 + 400 * k + 8 * math.sin(g * 4), 1, SKYB, up=False)
    topfade(c, 540); hl(c, "WHEN FEAR FADES", "PRICES CAN FALL", SKYB, lt)


def s5(c, lt, d, g): end_scene(c, lt, d, g, {}, "WHY DO PRICES MOVE?", "NOW YOU KNOW", 0.3, (50, 24, 900, 540, 860), lambda c, G, lt, g: rings_on(c, *G.p(50, 27)[:2], g, 1, 150))


EP = dict(BASE_EP, voice="wd_oilwhy_en", lines=LINES, scenes=[s0, s1, s2, s3, s4, s5],
          keys=("oil", "seven", "percent", "brent,", "ninety", "dollars", "traders", "fear", "supply", "more", "fuel,", "flights,", "food,", "fall", "save", "send"))

"""World Decoded (GLOBE look): Russia and Ukraine swap about 1,400 prisoners of war (700 each) in Belarus on 30 and 31 Dec 2026,
called the biggest exchange of the war, before a New Year's Eve truce.
Sources dated 30 Dec 2026: AP via WHAV (Dec. 30 National & World News Summary), TLDR Daily News (citing NBC, Bloomberg, Times of Israel),
The Express Gazette (citing Daily Mail). Background: Kyiv Post 29 Dec.
Facts used (each in 2+ of them): about 1,400 POWs, about 700 from each side; handover in Belarus on Wednesday 30 and Thursday 31 Dec;
the largest exchange of the war (AP, Express Gazette); Trump announced it on Truth Social and said he believes Putin wants peace;
a holiday truce starts on New Year's Eve (4 pm ET 30 Dec = midnight Moscow time); another truce planned 6 to 8 Jan (Orthodox Christmas);
hours before, Russia struck energy, heating and water infrastructure, more than 420,000 households lost power; Zelensky said the strikes
undercut diplomacy; Russia's defence ministry said it hit military and energy targets.
Dropped: the 350 / 1,000 released figures (conflicting), the trapped miners (rescued vs trapped differs), earlier December stages (one source today)."""
import math, random
from mk import *
from wdg import *
from mk_eps.wd_crimeabridge import topfade, hl as _hl, pop
from mk_eps.wd_aichips import badge, gc
from mk_eps.wd_finmissile import quote
from mk_eps.wd_polandcash import bolt_in
from mk_eps.wd_newyear import clockface, calpage, fireworks_loop, tag_at
from mk_eps.wd_ustroops import soldier
from mk_eps.wd_starship import counter


def hl(c, l1, l2, col2, t): _hl(c, l1, l2, col2, t, y=340)


LINES = ["Why are fourteen hundred captured soldiers going home this New Year?",
         "Russia and Ukraine are swapping prisoners of war, soldiers captured by the other side. Seven hundred each.",
         "The handover happens in Belarus, a neighbour of both, on Wednesday and Thursday. It's called the biggest swap of the war.",
         "President Trump announced it, and says he believes Putin wants peace.",
         "Then a truce, a pause in fighting, begins on New Year's Eve.",
         "But just hours before, Russia struck power, heating and water. More than four hundred and twenty thousand homes lost electricity.",
         "Zelensky says the strikes undercut diplomacy. Russia says it hit military and energy targets.",
         "Another truce is planned for Orthodox Christmas, January sixth to eighth. Send this to someone hoping for peace."]

SKYB = hexc("#5AA9FF"); SLATE = hexc("#2C3646"); METAL = hexc("#C9D6E6"); RUSL = hexc("#9AA8BC")
KYIV = (30.52, 50.45); MOSCOW = (37.62, 55.75); SWAP = (28.6, 52.4)
HOT = {"UKR": ORANGE, "RUS": SLATE, "BLR": SKYB}
FAR = (8, 38, 520, 540, 900)
EUR = (32, 51.5, 2100, 540, 1000)
BLRZ = (30.5, 52.6, 2700, 540, 1010)


def wt(i, word, d):
    ws = LINES[i].replace("...", "").split(); lens = [len(w) + 2 for w in ws]; tot = sum(lens); acc = 0
    key = word.strip(".,?!':").lower()
    for w, L in zip(ws, lens):
        if w.strip(".,?!':").lower() == key: return acc / tot * d * 0.94
        acc += L
    return 0.0


# ---------------- props ----------------
def walker(c, x, y, s, a, g, col, left=False):
    """a soldier walking; left=True faces and walks left"""
    if a <= 0: return
    if left:
        c.save(); c.translate(x, y); c.scale(-1, 1); soldier(c, 0, 0, s, a, g, 1.0, col); c.restore()
    else:
        soldier(c, x, y, s, a, g, 1.0, col)


def streams(c, G, lt, a, n=7, rate=0.35):
    """dots of people moving both ways between home and the swap point (orange to Ukraine, steel to Russia)"""
    if a <= 0: return
    for src, col in ((KYIV, ORANGE), (MOSCOW, RUSL)):
        great_arc(c, G, src, SWAP, 1.0, 0.25 * a, col)
        for k in range(n):
            u = (lt * rate + k / n) % 1
            lo, la = gc(SWAP, src, u); x, y, z = G.p(lo, la)
            if z > 0:
                c.new_sub_path(); c.arc(x, y, 7, 0, 6.2832); c.set_source_rgba(*ICE, a * (1 - abs(u - 0.5) * 0.6)); c.fill()
                glow(c, x, y, 18, col, 0.7 * a)


def gate(c, x, y, a, lift):
    """border post with a striped barrier arm that lifts"""
    if a <= 0: return
    c.set_source_rgba(*METAL, a); c.rectangle(x - 14, y - 170, 28, 170); c.fill()
    c.save(); c.translate(x, y - 150); c.rotate(-1.35 * ease(lift))
    for k in range(8):
        c.rectangle(10 + k * 34, -10, 34, 20); c.set_source_rgba(*(ORANGE if k % 2 == 0 else ICE), a); c.fill()
    c.restore()
    glow(c, x, y - 170, 30, ORANGE, 0.6 * a)


def dove(c, x, y, s, a, g):
    """a simple white dove with flapping wings, flying right"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    glow(c, 0, 0, 120, ICE, 0.18 * a)
    c.set_source_rgba(*ICE, a)
    c.save(); c.scale(1, 0.55); c.new_sub_path(); c.arc(0, 0, 60, 0, 6.2832); c.restore(); c.fill()
    c.new_sub_path(); c.arc(56, -22, 22, 0, 6.2832); c.fill()
    c.move_to(76, -24); c.line_to(98, -16); c.line_to(76, -12); c.close_path(); c.set_source_rgba(*ORANGE, a); c.fill()
    c.set_source_rgba(*ICE, a)
    c.move_to(-56, -6); c.line_to(-110, -34); c.line_to(-104, 10); c.close_path(); c.fill()
    f = math.sin(g * 7)
    c.move_to(-20, -10); c.curve_to(-30, -70 - 50 * f, 30, -110 * f - 20, 40, -100 * f - 10); c.curve_to(20, -40, 10, -20, 20, -6); c.close_path(); c.fill()
    c.arc(60, -26, 4, 0, 6.2832); c.set_source_rgba(*SPACE, a); c.fill()
    # olive twig
    c.set_source_rgba(*hexc("#8FCB7A"), a); c.set_line_width(4); c.move_to(92, -14); c.line_to(120, 4); c.stroke()
    for k in range(3):
        c.save(); c.translate(100 + k * 8, -8 + k * 5); c.rotate(0.6); c.scale(1, 0.45); c.new_sub_path(); c.arc(0, 0, 9, 0, 6.2832); c.restore(); c.fill()
    c.restore()


def post_card(c, x, y, a, lt):
    """a social media post card whose lines type in"""
    if a <= 0: return
    glass(c, x - 330, y - 150, 660, 300, a, SKYB)
    c.new_sub_path(); c.arc(x - 260, y - 80, 34, 0, 6.2832); c.set_source_rgba(*STEEL, a); c.fill()
    text(c, "ANNOUNCEMENT", x - 205, y - 70, 30, ICE, a, GH, align="l")
    for k, w in enumerate((520, 460, 300)):
        p = clamp(seg(lt, 0.2 + k * 0.35, 0.6 + k * 0.35))
        rrect(c, x - 290, y - 10 + k * 42, w * p, 20, 10); c.set_source_rgba(*ICE, 0.55 * a); c.fill()


def city(c, x, y, s, a, g, light, hits=0.0):
    """a city block skyline; light 1 = windows on, 0 = blackout"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    blds = [(-260, 90, 150), (-165, 70, 230), (-90, 80, 170), (-5, 70, 260), (70, 90, 190), (165, 90, 230)]
    for i, (bx, bw, bh) in enumerate(blds):
        c.rectangle(bx, -bh, bw - 10, bh); c.set_source_rgba(*lerp3(METAL, SLATE, 0.45 * (1 - light)), a); c.fill()
        for wy in range(-bh + 18, -14, 30):
            for wx in range(bx + 10, bx + bw - 22, 24):
                fl = 0.75 + 0.25 * math.sin(g * 2 + wx * 0.3 + wy)
                on = light * fl
                c.rectangle(wx, wy, 12, 14); c.set_source_rgba(*(hexc("#FFD27A") if on > 0.05 else SLATE), (0.25 + 0.75 * on) * a); c.fill()
    # pylon + wires
    c.set_source_rgba(*METAL, a); c.set_line_width(5)
    c.move_to(-340, 0); c.line_to(-310, -260); c.line_to(-280, 0); c.stroke(); c.move_to(-350, -220); c.line_to(-270, -220); c.stroke()
    c.set_source_rgba(*(hexc("#FFD27A") if light > 0.5 else STEEL), a * 0.9); c.set_line_width(3)
    c.move_to(-310, -220); c.curve_to(-280, -180, -240, -170, -200, -150); c.stroke()
    c.restore()


def icon_tile(c, x, y, a, g, kind, label):
    if a <= 0: return
    glass(c, x - 120, y - 100, 240, 200, a, ORANGE)
    c.save(); c.translate(x, y - 20); c.set_source_rgba(*ORANGE, a)
    if kind == "power":
        c.move_to(10, -50); c.line_to(-26, 6); c.line_to(-2, 6); c.line_to(-14, 50); c.line_to(26, -8); c.line_to(2, -8); c.close_path(); c.fill()
    elif kind == "heat":
        f = 4 * math.sin(g * 8)
        c.move_to(0, -52 - f); c.curve_to(36, -10, 34, 40, 0, 44); c.curve_to(-34, 40, -36, -10, 0, -52 - f); c.fill()
        c.set_source_rgba(*hexc("#FFD27A"), a); c.move_to(0, -6); c.curve_to(16, 12, 14, 34, 0, 36); c.curve_to(-14, 34, -16, 12, 0, -6); c.fill()
    else:
        c.set_source_rgba(*SKYB, a); c.move_to(0, -50); c.curve_to(30, -6, 36, 16, 36, 22); c.arc(0, 22, 36, 0, math.pi); c.curve_to(-36, 16, -30, -6, 0, -50); c.fill()
    c.restore()
    text(c, label, x, y + 72, 26, ICE, a, BODY, True, track=3)


def xover(c, x, y, r, k, a):
    if k <= 0 or a <= 0: return
    c.set_source_rgba(*ORANGE, a); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND)
    k1 = clamp(k * 2); k2 = clamp(k * 2 - 1)
    c.move_to(x - r, y - r); c.line_to(x - r + 2 * r * k1, y - r + 2 * r * k1); c.stroke()
    if k2 > 0: c.move_to(x + r, y - r); c.line_to(x + r - 2 * r * k2, y - r + 2 * r * k2); c.stroke()


# ---------------- scenes ----------------
def s0(c, lt, d, g):
    space(c, g)
    G = cam(FAR, EUR, seg(lt, -0.2, 2.2))
    if G.R < 900: orbit(c, G, g, 0.22 * (1 - seg(lt, 0.2, 1.2)))
    earth(c, G, g, HOT, 1, lift=6 + 6 * seg(lt, 0.6, 2.0))
    streams(c, G, lt, 1.0)
    pin(c, G, *SWAP, "", g, 1, col=SKYB)
    tag_at(c, G, *KYIV, "UKRAINE", clamp(seg(lt, 1.2, 1.6)), ORANGE, SPACE, 26, dx=-20, dy=110)
    tag_at(c, G, *MOSCOW, "RUSSIA", clamp(seg(lt, 1.4, 1.8)), METAL, SPACE, 26, dx=60, dy=90)
    topfade(c, 620)
    hl(c, "1,400 SOLDIERS", "GOING HOME", ORANGE, lt + 0.7)


def s1(c, lt, d, g):
    space(c, g); horizon(c, g, 0.45, 34 + lt * 0.5, -28)
    tc = wt(1, "captured", d); ts = wt(1, "seven", d)
    c.save(); c.translate(540, 1150); c.scale(1.5, 1.5); gate(c, 0, 0, clamp(seg(lt, 0, 0.3)), seg(lt, 0.3, 1.0)); c.restore()
    ka = clamp(seg(lt, 0.1, 0.5))
    for k in range(5):   # orange lane walks left (home to Ukraine), steel lane walks right (home to Russia)
        x1 = (lt * 120 + k * 230) % 1150 - 40
        walker(c, x1, 980, 1.2, ka * 0.9, g + k * 1.7, RUSL)
    for k in range(5):
        x1 = (lt * 120 + k * 230) % 1150 - 40
        walker(c, 1080 - x1, 1150, 1.55, ka, g + k, ORANGE, left=True)
    topfade(c, 560)
    if lt < ts - 0.3: hl(c, "PRISONERS", "OF WAR", ORANGE, lt)
    else: hl(c, "700 FOR 700", "THE SWAP", ORANGE, lt - ts + 0.3)
    fa = 1 - seg(lt, ts - 0.5, ts - 0.2)
    pop(c, 540, 620, lt, tc - 0.3, lambda a: badge(c, "CAPTURED BY THE OTHER SIDE", 0, 0, a * fa, ICE, 30))
    v = int(700 * ease(seg(lt, ts - 0.2, ts + 1.0)))
    pop(c, 300, 660, lt, ts - 0.2, lambda a: counter(c, 0, 0, "TO UKRAINE", v, a, ORANGE, 320))
    pop(c, 740, 660, lt, ts - 0.1, lambda a: counter(c, 0, 0, "TO RUSSIA", v, a, RUSL, 320))


def s2(c, lt, d, g):
    space(c, g)
    G = cam(EUR, BLRZ, seg(lt, 0, 2.2))
    earth(c, G, g, HOT, 1, lift=8)
    tn = wt(2, "neighbour", d); tw = wt(2, "wednesday", d); tb = wt(2, "biggest", d)
    great_arc(c, G, KYIV, SWAP, seg(lt, 0.3, 1.5), 1, ORANGE)
    great_arc(c, G, MOSCOW, SWAP, seg(lt, 0.5, 1.7), 1, RUSL)
    pin(c, G, *SWAP, "BELARUS", g, clamp(seg(lt, 0, 0.4)), side=-1, dy=140, col=SKYB)
    kb = clamp(seg(lt, tn - 0.3, tn + 0.2))
    tag_at(c, G, 31.5, 49.2, "BORDERS UKRAINE", kb, ORANGE, SPACE, 24)
    tag_at(c, G, 34.5, 54.6, "BORDERS RUSSIA", kb, METAL, SPACE, 24)
    topfade(c, 560)
    hl(c, "THE HANDOVER", "IN BELARUS", SKYB, lt)
    fc = 1 - seg(lt, tb - 0.4, tb - 0.1)
    pop(c, 400, 690, lt, tw - 0.3, lambda a: calpage(c, 0, 0, 0.62, a * fc, "WED", 30, "DEC"))
    pop(c, 640, 690, lt, tw + 0.3, lambda a: calpage(c, 0, 0, 0.62, a * fc, "THU", 31, "DEC"))
    pop(c, 540, 640, lt, tb - 0.1, lambda a: badge(c, "BIGGEST SWAP OF THE WAR", 0, 0, a, ORANGE, 34))


def s3(c, lt, d, g):
    space(c, g); horizon(c, g, 0.45, -40 + lt * 0.5, -20)
    tp = wt(3, "putin", d)
    pop(c, 540, 750, lt, 0.0, lambda a: post_card(c, 0, 0, a, lt))
    u = clamp(seg(lt, 0.3, d + 0.2))
    dove(c, lerp(-120, 1200, u), 560 + 40 * math.sin(u * 6), 0.8, clamp(seg(lt, 0.3, 0.5)), g)
    topfade(c, 520)
    hl(c, "TRUMP", "ANNOUNCED IT", SKYB, lt)
    pop(c, 520, 1110, lt, tp - 0.5, lambda a: quote(c, 0, 0, 780, "TRUMP SAYS", "HE BELIEVES PUTIN", "WANTS PEACE", a, SKYB))


def s4(c, lt, d, g):
    space(c, g)
    G = cam((31, 49.5, 2000, 540, 1060), (31.5, 49.2, 2300, 540, 1060), seg(lt, 0, d))
    earth(c, G, g, {"UKR": ORANGE, "RUS": SLATE}, 1, lift=8)
    tp = wt(4, "pause", d); te = wt(4, "eve.", d)
    if lt > te - 0.4:
        sp = [(G.p(30.5, 50.4)[0], G.p(30.5, 50.4)[1], ICE), (G.p(36.2, 49.9)[0], G.p(36.2, 49.9)[1], ORANGE), (G.p(24, 49.8)[0], G.p(24, 49.8)[1], SKYB)]
        fireworks_loop(c, sp, lt, clamp(seg(lt, te - 0.4, te)), period=1.4, r=90)
    hh = 11 + int(ease(seg(lt, 0.1, te)) >= 1); mm = 0 if hh == 12 else 59.9 * ease(seg(lt, 0.1, te))
    pop(c, 300, 720, lt, 0.0, lambda a: clockface(c, 0, 0, 110, a, hh % 12 if hh != 12 else 12, mm, ORANGE, "MIDNIGHT"))
    pop(c, 770, 720, lt, 0.2, lambda a: calpage(c, 0, 0, 0.75, a, "THU", 31, "DEC"))
    topfade(c, 560)
    hl(c, "A TRUCE", "ON NEW YEAR'S EVE", ORANGE, lt)
    pop(c, 540, 1080, lt, tp - 0.3, lambda a: badge(c, "TRUCE = A PAUSE IN FIGHTING", 0, 0, a, ICE, 32))


def s5(c, lt, d, g):
    space(c, g); horizon(c, g, 0.4, 34 + lt * 0.4, -26)
    tst = wt(5, "struck", d); tpw = wt(5, "power,", d); th = wt(5, "heating", d); tw = wt(5, "water.", d); tf = wt(5, "four", d)
    light = 1 - ease(seg(lt, tst + 0.2, tw + 0.4))
    city(c, 560, 1150, 1.25, 1, g, light)
    if tst - 0.2 < lt < tw + 0.6:
        rr = random.Random(6)
        for k in range(6):
            sx = rr.choice((60, 1020)); u = (lt * 0.9 + k / 6) % 1
            bolt_in(c, sx, rr.uniform(500, 700), rr.uniform(330, 780), rr.uniform(900, 1050), u, 1)
    fi = 1 - seg(lt, tf - 0.5, tf - 0.2)
    pop(c, 260, 700, lt, tpw - 0.2, lambda a: (icon_tile(c, 0, 0, a * fi, g, "power", "POWER"), xover(c, 0, -20, 50, seg(lt, tw + 0.2, tw + 0.6), a * fi)))
    pop(c, 540, 700, lt, th - 0.2, lambda a: (icon_tile(c, 0, 0, a * fi, g, "heat", "HEATING"), xover(c, 0, -20, 50, seg(lt, tw + 0.3, tw + 0.7), a * fi)))
    pop(c, 820, 700, lt, tw - 0.2, lambda a: (icon_tile(c, 0, 0, a * fi, g, "water", "WATER"), xover(c, 0, -20, 50, seg(lt, tw + 0.4, tw + 0.8), a * fi)))
    v = int(420000 * ease(seg(lt, tf - 0.2, tf + 1.4)))
    pop(c, 540, 690, lt, tf - 0.2, lambda a: stat(c, 0, 0, f"{v:,}+", "HOMES LOST POWER", a, ORANGE, 600, 190))
    topfade(c, 560)
    hl(c, "HOURS BEFORE", "RUSSIA STRUCK", ORANGE, lt)


def s6(c, lt, d, g):
    space(c, g)
    G = cam((33, 50.5, 1150, 540, 830), (35, 51, 1250, 540, 830), seg(lt, 0, d))
    earth(c, G, g, {"UKR": ORANGE, "RUS": SLATE}, 0.9, dim=0.75, lift=6)
    tr = wt(6, "russia", d)
    topfade(c, 560)
    hl(c, "TWO SIDES", "TWO STORIES", ORANGE, lt)
    pop(c, 540, 630, lt, 0.1, lambda a: quote(c, 0, 0, 800, "ZELENSKY SAYS", "THE STRIKES UNDERCUT", "DIPLOMACY", a, ORANGE))
    pop(c, 540, 1120, lt, tr - 0.3, lambda a: quote(c, 0, 0, 800, "RUSSIA SAYS", "IT HIT MILITARY AND", "ENERGY TARGETS", a, RUSL))


def s7(c, lt, d, g):
    space(c, g)
    to = wt(7, "orthodox", d); tj = wt(7, "january", d); ts = wt(7, "send", d)
    fa = 1 - seg(lt, ts - 0.3, ts + 0.2)
    if fa > 0:
        horizon(c, g, 0.45 * fa, 30 + lt * 0.4, -26)
        for k, (day, dw) in enumerate(((6, "WED"), (7, "THU"), (8, "FRI"))):
            pop(c, 300 + k * 240, 780, lt, 0.2 + k * 0.25, lambda a, day=day, dw=dw: calpage(c, 0, 0, 0.7, a * fa, dw, day, "JAN", col=SKYB))
        pop(c, 540, 1060, lt, to - 0.3, lambda a: badge(c, "ORTHODOX CHRISTMAS", 0, 0, a * fa, ORANGE, 34))
    fb = clamp(seg(lt, ts - 0.3, ts + 0.2))
    if fb > 0:
        G = cam(EUR, (20, 42, 470, 540, 900), seg(lt, ts - 0.2, d - 0.8))
        if G.R < 900: orbit(c, G, g, 0.25 * seg(lt, d - 1.6, d - 0.6) * fb)
        earth(c, G, g, HOT, fb, dim=fb, lift=6)
        streams(c, G, lt, fb, n=5)
    topfade(c, 600)
    if lt < ts - 0.3: hl(c, "NEXT TRUCE", "6 TO 8 JANUARY", SKYB, lt)
    else: hl(c, "SEND THIS TO SOMEONE", "HOPING FOR PEACE", ORANGE, lt - ts + 0.3)
    pop(c, 540, 1130, lt, d - 1.5, lambda a: pill(c, "SAVE + SHARE", 0, 0, a))


def sfx(starts, durs):
    fx = [(s - 0.2, "whoosh", -27) for s in starts[1:8]]
    fx += [(starts[1] + wt(1, "seven", durs[1]), "coin", -33),
           (starts[2] + wt(2, "biggest", durs[2]), "stomp", -32),
           (starts[5] + wt(5, "struck", durs[5]) + 0.1, "thunder", -30),
           (starts[7] + durs[7] - 1.3, "chest", -28)]
    return fx


EP = {"voice": "wd_powswap_en", "lines": LINES, "tempo": 1.1, "lead": 0.2, "gap": 0.15, "tail": 1.4, "cap": CAP_STYLE,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m05_ambient_piano.mp3", "music_vol": 0.11, "sfx": sfx,
      "keys": ("fourteen", "hundred", "soldiers", "home", "new", "year?", "prisoners", "war,", "captured", "seven", "each.",
               "belarus,", "neighbour", "biggest", "swap", "trump", "peace.", "truce,", "pause", "eve.", "struck", "power,",
               "heating", "water.", "twenty", "thousand", "electricity.", "zelensky", "diplomacy.", "military", "energy",
               "orthodox", "christmas,", "sixth", "eighth.", "send", "peace.")}

"""World Decoded (GLOBE look): America's population clock starts 2027 running backward.
Sources dated 1 Jan 2027 (UTC): JBizNews (Census Bureau projection, published 04:05 UTC), The Daily Letter (02:53 UTC),
News Minimalist (00:02 UTC); plus the Census Bureau release CB26-TPS.77 (31 Dec 2026) and BSC News (31 Dec).
Facts used (each in 2+ of the 1 Jan sources): US population 342,471,583 at midnight ET on 1 Jan 2027 (about 342.5 million);
up 371,408 (0.1%) on a year ago; in January a birth every 9.1 s, a death every 9.2 s, net international migration a loss
of one person every 133.7 s, so the total falls by one person every 153.9 s (about 154); the bureau expects growth to resume
later in 2027; world population 8,231,717,996, up about 67 million (0.82%) on New Year's Day 2026.
Derived: 86,400 / 153.9 = about 560 a day (matches News Minimalist and BSC).
Dropped: world births and deaths per second (only one 1 Jan source), month by month path (one source), any immigration policy talk."""
import math, random
from mk import *
from wdg import *
from mk_eps.wd_crimeabridge import topfade, hl as _hl, pop
from mk_eps.wd_aichips import badge, gc
from mk_eps.wd_irannavy import scales
from mk_eps.wd_cubaties import building
from mk_eps.wd_cubastrike import person
from mk_eps.wd_newyear import tag_at


def hl(c, l1, l2, col2, t): _hl(c, l1, l2, col2, t, y=340)


LINES = ["America's population clock is running backward: one person fewer every 154 seconds.",
         "That clock is a live estimate by the US Census Bureau, the government office that counts Americans.",
         "At midnight it showed 342.5 million people, only 0.1 percent more than a year ago.",
         "In January a baby is born every 9.1 seconds, and someone dies every 9.2. Almost a tie.",
         "The tiebreaker is net migration: people moving in minus people moving out. Right now more are leaving.",
         "So the total shrinks by about 560 people a day.",
         "Meanwhile the world keeps growing: 8.23 billion people, about 67 million more than a year ago.",
         "Officials expect US growth to return later this year. Send this to a friend who'd never guess."]

SKYB = hexc("#5AA9FF")
HOT = {"USA": ORANGE}
POP = 342471583; POP0 = POP - 371408; WORLD = 8231717996
FAR = (-45, 28, 620, 540, 960)
USA = (-98, 39, 1350, 540, 990)
USAW = (-75, 30, 700, 540, 980)
EARTH = (-60, 22, 470, 540, 980)
CITIES = [(-74, 40.7), (-118.2, 34.0), (-87.6, 41.9), (-95.4, 29.8), (-112, 33.4), (-75.2, 40), (-98.5, 29.4), (-117.2, 32.7),
          (-96.8, 32.8), (-122.4, 37.8), (-122.3, 47.6), (-104.9, 39.7), (-84.4, 33.7), (-80.2, 25.8), (-71.1, 42.4), (-77, 38.9),
          (-83, 42.3), (-93.3, 45), (-90.2, 38.6), (-86.8, 36.2), (-81.7, 41.5), (-115.1, 36.2), (-122.7, 45.5), (-80.8, 35.2)]
INS = [(-3.7, 40.4), (-99.1, 19.4), (77.2, 28.6), (121.5, 14.6), (-46.6, -23.5), (116.4, 39.9)]
OUTS = [(-0.1, 51.5), (-79.4, 43.7), (-58.4, -34.6), (139.7, 35.7), (-74.1, 4.7), (2.35, 48.9), (-66.9, 10.5), (151.2, -33.9)]
HOME = (-96, 38)


def wt(i, word, d):
    ws = LINES[i].split(); lens = [len(w) + 2 for w in ws]; tot = sum(lens); acc = 0
    key = word.strip(".,?!':").lower()
    for w, L in zip(ws, lens):
        if w.strip(".,?!':").lower() == key: return acc / tot * d * 0.94
        acc += L
    return 0.0


# ---------------- props ----------------
def rev_arrow(c, x, y, r, a, g, fwd=False, col=ORANGE):
    """circular arrow that keeps turning: backward (counterclockwise) or forward"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate((1 if fwd else -1) * g * 2.2)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*col, a); c.set_line_width(r * 0.22)
    c.new_sub_path(); c.arc(0, 0, r, 0.5, 5.6); c.stroke()
    if fwd:
        ex, ey = r * math.cos(5.6), r * math.sin(5.6)
        c.move_to(ex + r * 0.42, ey - r * 0.05); c.line_to(ex - r * 0.1, ey - r * 0.42); c.line_to(ex - r * 0.2, ey + r * 0.3)
    else:
        ex, ey = r * math.cos(0.5), r * math.sin(0.5)
        c.move_to(ex + r * 0.42, ey + r * 0.05); c.line_to(ex - r * 0.1, ey + r * 0.42); c.line_to(ex - r * 0.2, ey - r * 0.3)
    c.close_path(); c.fill()
    c.restore()


def popclock(c, x, y, v, a, g, label="US POPULATION CLOCK", fwd=False, flash=0.0, col=ORANGE, w=780):
    """glass population clock: label, big number with commas, a turning arrow"""
    if a <= 0: return
    glass(c, x - w / 2, y - 110, w, 220, a, col)
    text(c, label, x + 40, y - 56, 24, ICE, 0.85 * a, BODY, True, track=3)
    rev_arrow(c, x - w / 2 + 70, y - 64, 22, a, g, fwd, col)
    s = f"{int(v):,}"
    font(c, GH, 86); sz = min(86, 86 * (w - 70) / max(1, c.text_extents(s)[4]))
    if flash > 0: glow(c, x, y + 30, 300, col, 0.5 * flash * a)
    text(c, s, x, y + 62, sz, lerp3(ICE, col, flash) if flash > 0 else ICE, a, GH)


def ring_timer(c, x, y, r, k, a, label, col=ORANGE):
    """a timer ring that fills, with a label inside"""
    if a <= 0: return
    c.new_sub_path(); c.arc(x, y, r, 0, 6.2832); c.set_source_rgba(*hexc("#0E1A2B"), 0.8 * a); c.fill()
    c.new_sub_path(); c.arc(x, y, r, 0, 6.2832); c.set_source_rgba(*STEEL, 0.35 * a); c.set_line_width(14); c.stroke()
    c.new_sub_path(); c.arc(x, y, r, -math.pi / 2, -math.pi / 2 + 6.2832 * clamp(k)); c.set_source_rgba(*col, a); c.stroke()
    l1, l2 = label
    text(c, l1, x, y + 8, 50, ICE, a, GH)
    text(c, l2, x, y + 44, 22, ICE, 0.8 * a, BODY, True, track=3)


def baby(c, x, y, s, a, g, col=ICE):
    """swaddled baby icon"""
    if a <= 0: return
    c.save(); c.translate(x, y + 3 * math.sin(g * 3)); c.scale(s, s); c.rotate(-0.25)
    glow(c, 0, 0, 90, SKYB, 0.35 * a)
    c.save(); c.scale(1, 0.55); c.new_sub_path(); c.arc(8, 0, 56, 0, 6.2832); c.restore(); c.set_source_rgba(*SKYB, a); c.fill()
    c.new_sub_path(); c.arc(-44, -4, 26, 0, 6.2832); c.set_source_rgba(*hexc("#F2C9A8"), a); c.fill()
    c.set_source_rgba(*col, 0.8 * a); c.set_line_width(3)
    for k in range(3): c.move_to(-6 + k * 20, -28); c.line_to(6 + k * 20, 28); c.stroke()
    c.restore()


def stopwatch(c, x, y, r, a, g, period, label, col=ORANGE):
    if a <= 0: return
    c.set_source_rgba(*ICE, a); rrect(c, x - 12, y - r - 26, 24, 18, 4); c.fill()
    c.new_sub_path(); c.arc(x, y, r, 0, 6.2832); c.set_source_rgba(*hexc("#0E1A2B"), 0.9 * a); c.fill_preserve()
    c.set_source_rgba(*ICE, 0.8 * a); c.set_line_width(5); c.stroke()
    ang = (g % period) / period * 6.2832
    c.set_source_rgba(*col, a); c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(x, y); c.line_to(x + r * 0.8 * math.sin(ang), y - r * 0.8 * math.cos(ang)); c.stroke()
    c.new_sub_path(); c.arc(x, y, 6, 0, 6.2832); c.fill()
    text(c, label, x, y + r + 50, 40, col, a, GH)


def lights(c, G, a, g):
    for k, ll in enumerate(CITIES):
        x, y, z = G.p(*ll)
        if z <= 0: continue
        glow(c, x, y, 26, hexc("#FFE2A8"), (0.5 + 0.3 * math.sin(g * 2 + k)) * a)
        c.new_sub_path(); c.arc(x, y, 3, 0, 6.2832); c.set_source_rgba(1, 0.95, 0.8, a); c.fill()


def movers(c, G, a, b, lt, rate, n, col, a_):
    """dots travelling along a great circle arc from a to b"""
    for k in range(n):
        u = (lt * rate + k / n) % 1
        lo, la = gc(a, b, u); x, y, z = G.p(lo, la); h = 1 + 0.12 * math.sin(math.pi * u)
        x = G.cx + (x - G.cx) * h; y = G.cy + (y - G.cy) * h
        if z <= 0: continue
        f = a_ * min(1, u * 6, (1 - u) * 6)
        glow(c, x, y, 20, col, 0.7 * f); c.new_sub_path(); c.arc(x, y, 6, 0, 6.2832); c.set_source_rgba(*col, f); c.fill()


def bars(c, x, y, a, kin, kout):
    """IN vs OUT bars, OUT a little longer"""
    if a <= 0: return
    glass(c, x - 360, y - 100, 720, 200, a, ICE)
    for row, (lab, k, col, L) in enumerate((("IN", kin, SKYB, 430), ("OUT", kout, ICE, 520))):
        yy = y - 40 + row * 80
        text(c, lab, x - 300, yy + 14, 34, col, a, GH, align="l")
        rrect(c, x - 180, yy - 16, L * ease(k), 32, 16); c.set_source_rgba(*col, a); c.fill()


def dot_grid(c, x, y, cols, rows, gap, gone, a, g):
    """560 people as dots; `gone` of them fade out one by one"""
    n = cols * rows
    for i in range(n):
        r_, q = divmod(i, cols)
        dx, dy = x + q * gap, y + r_ * gap
        k = clamp(gone - i)
        al = a * (1 - 0.85 * k)
        col = lerp3(ICE, ORANGE, k)
        c.new_sub_path(); c.arc(dx, dy - 3, 4.5, 0, 6.2832); c.set_source_rgba(*col, al); c.fill()
        c.new_sub_path(); c.arc(dx, dy + 6, 6.5, math.pi, 0); c.fill()


def sparkles(c, G, lt, a, g, n=26):
    rnd = random.Random(7)
    for k in range(n):
        lo, la = rnd.uniform(-180, 180), rnd.uniform(-45, 60); ph = rnd.uniform(0, 1)
        u = (lt * 0.7 + ph) % 1
        x, y, z = G.p(lo, la)
        if z <= 0.1: continue
        glow(c, x, y, 24 + 20 * u, SKY, (1 - u) * 0.8 * a)
        c.new_sub_path(); c.arc(x, y, 4, 0, 6.2832); c.set_source_rgba(*ICE, (1 - u) * a); c.fill()


# ---------------- scenes ----------------
def s0(c, lt, d, g):
    space(c, g)
    tf = wt(0, "fewer", d)
    G = cam(FAR, USA, seg(lt, -0.2, 2.4))
    if G.R < 900: orbit(c, G, g, 0.22 * (1 - seg(lt, 0.2, 1.2)))
    earth(c, G, g, HOT, 1, lift=6 + 6 * seg(lt, 0.6, 2.0))
    lights(c, G, clamp(seg(lt, 1.0, 1.8)), g)
    topfade(c, 620)
    hl(c, "AMERICA'S POPULATION", "CLOCK RUNS BACKWARD", ORANGE, lt + 0.7)
    drop = 1 if lt > tf + 0.2 else 0
    fl = 1 - seg(lt, tf + 0.2, tf + 1.2) if lt > tf + 0.2 else 0
    popclock(c, 540, 640, POP - drop, 1, g, flash=fl)
    pop(c, 540, 1150, lt, tf - 0.3, lambda a: badge(c, "ONE FEWER EVERY 154 SECONDS", 0, 0, a, ICE, 32))


def s1(c, lt, d, g):
    space(c, g); horizon(c, g, 0.5, -95 + lt * 0.4, 30)
    tc = wt(1, "census", d); tco = wt(1, "counts", d)
    building(c, 300, 1150, 1.05, clamp(seg(lt, 0.0, 0.4)), ORANGE, g)
    text(c, "CENSUS", 300, 1120 - 218, 30, SPACE, clamp(seg(lt, 0.2, 0.6)), GH)
    # people walk in and get counted
    n = 0
    for k in range(6):
        u = (lt * 0.28 + k / 6) % 1
        px = lerp(930, 420, u); al = clamp(seg(lt, 0.3, 0.8)) * min(1, u * 5, (1 - u) * 6)
        person(c, px, 1110, 0.7, al, ICE if u < 0.5 else SKYB)
    pop(c, 640, 650, lt, 0.2, lambda a: popclock(c, 0, 0, POP - 1, a, g, "LIVE ESTIMATE", w=560))
    topfade(c, 560)
    hl(c, "US CENSUS BUREAU", "COUNTS AMERICANS", ORANGE, lt)
    pop(c, 660, 880, lt, tco - 0.3, lambda a: badge(c, "THE GOVERNMENT'S COUNTERS", 0, 0, a, ICE, 28))


def s2(c, lt, d, g):
    space(c, g)
    tm = wt(2, "342.5", d); tp = wt(2, "0.1", d)
    G = cam(USA, (-96, 38, 1500, 540, 1000), seg(lt, 0, d))
    earth(c, G, g, HOT, 1, lift=8)
    lights(c, G, 1, g)
    topfade(c, 600)
    hl(c, "342.5 MILLION", "UP JUST 0.1%", ORANGE, lt)
    v = lerp(POP0, POP, ease(seg(lt, tm - 0.6, tm + 1.0)))
    yr = "1 JAN 2026" if lt < tm - 0.1 else "1 JAN 2027"
    popclock(c, 540, 650, v, clamp(seg(lt, 0, 0.3)), g, f"US POPULATION   {yr}", w=800)
    pop(c, 540, 1150, lt, tp - 0.2, lambda a: badge(c, "+371,408 IN A YEAR", 0, 0, a, ICE, 34))


def s3(c, lt, d, g):
    space(c, g); horizon(c, g, 0.45, -95 + lt * 0.4, 30)
    tb = wt(3, "born", d); td = wt(3, "dies", d); tt = wt(3, "tie.", d)
    pop(c, 300, 760, lt, 0.0, lambda a: (glass(c, -170, -170, 340, 420, a, SKYB), text(c, "BORN", 0, -110, 34, SKYB, a, GH),
                                               baby(c, 0, -20, 0.9, a, g), stopwatch(c, 0, 120, 44, a, g, 9.1, "9.1 S", SKYB)))
    def died(a):
        glass(c, -170, -170, 340, 420, a, ORANGE); text(c, "DIED", 0, -110, 34, ORANGE, a, GH)
        f = 0.35 + 0.65 * (0.5 + 0.5 * math.cos(g * 1.2))
        person(c, 0, 10, 0.85, a * f, STEEL); stopwatch(c, 0, 120, 44, a, g, 9.2, "9.2 S", ORANGE)
    pop(c, 760, 760, lt, 0.35, died)
    tilt = 0.25 * math.sin(g * 2.0) * (1 - seg(lt, tt - 0.4, tt + 0.4)) + 0.05
    scales(c, 530, 1130, 0.55, clamp(seg(lt, tt - 0.6, tt - 0.2)), tilt)
    topfade(c, 560)
    hl(c, "BIRTHS VS DEATHS", "ALMOST A TIE", ORANGE, lt)


def s4(c, lt, d, g):
    space(c, g)
    tn = wt(4, "migration:", d); ti = wt(4, "in", d); to = wt(4, "out.", d); tl = wt(4, "leaving.", d)
    G = cam(USA, USAW, seg(lt, 0, 1.6))
    earth(c, G, g, HOT, 1, lift=6)
    ain = clamp(seg(lt, 0.6, 1.2)); aout = clamp(seg(lt, to - 0.8, to - 0.3))
    for p in INS:
        great_arc(c, G, p, HOME, 1, 0.35 * ain, SKYB)
        movers(c, G, p, HOME, lt, 0.33, 2, SKYB, ain)
    for p in OUTS:
        great_arc(c, G, HOME, p, 1, 0.35 * aout, ICE)
        movers(c, G, HOME, p, lt, 0.33, 2, ICE, aout)
    topfade(c, 600)
    hl(c, "NET MIGRATION", "IN MINUS OUT", ORANGE, lt)
    pop(c, 540, 590, lt, tn, lambda a: badge(c, "PEOPLE MOVING IN, MINUS MOVING OUT", 0, 0, a * (1 - seg(lt, tl - 0.8, tl - 0.5)), ICE, 26))
    pop(c, 540, 1140, lt, ti - 0.3, lambda a: bars(c, 0, 0, a, seg(lt, ti - 0.1, ti + 0.6), seg(lt, to - 0.3, to + 0.4) * (0.9 + 0.1 * seg(lt, tl - 0.4, tl + 0.3))))
    pop(c, 540, 590, lt, tl - 0.4, lambda a: badge(c, "RIGHT NOW MORE ARE LEAVING", 0, 0, a, ORANGE, 30))


def s5(c, lt, d, g):
    space(c, g); horizon(c, g, 0.45, -95 + lt * 0.4, 30)
    t5 = wt(5, "560", d)
    glass(c, 130, 600, 800, 470, clamp(seg(lt, 0, 0.3)), ORANGE)
    gone = 560 * ease(seg(lt, 0.3, d + 0.1))
    dot_grid(c, 180, 660, 35, 16, 20.5, gone, clamp(seg(lt, 0, 0.3)), g)
    text(c, f"{int(gone)} FEWER", 530, 1045, 40, ORANGE, clamp(seg(lt, 0.3, 0.6)), GH)
    topfade(c, 560)
    hl(c, "ABOUT 560 FEWER", "PEOPLE A DAY", ORANGE, lt)
    pop(c, 540, 1170, lt, t5, lambda a: badge(c, "ONE EVERY 154 SECONDS, ALL DAY", 0, 0, a, ICE, 28))


def s6(c, lt, d, g):
    space(c, g)
    t8 = wt(6, "8.23", d); t67 = wt(6, "67", d)
    G = cam(USAW, EARTH, seg(lt, 0, 1.8))
    orbit(c, G, g, 0.22 * seg(lt, 0.8, 1.6))
    earth(c, G, g, {}, 1)
    sparkles(c, G, lt, clamp(seg(lt, 0.6, 1.2)), g)
    topfade(c, 600)
    hl(c, "THE WORLD", "KEEPS GROWING", SKYB, lt)
    pop(c, 540, 650, lt, t8 - 0.5, lambda a: popclock(c, 0, 0, WORLD + 2.2 * max(0, lt - t8), a, g, "WORLD POPULATION", fwd=True, col=SKYB))
    pop(c, 540, 1160, lt, t67 - 0.2, lambda a: badge(c, "+67 MILLION IN A YEAR", 0, 0, a, SKYB, 34))


def s7(c, lt, d, g):
    space(c, g)
    tr = wt(7, "return", d); ts = wt(7, "send", d)
    G = cam((-96, 38, 1300, 540, 1000), (-80, 25, 470, 540, 980), seg(lt, 0.2, d + 0.6))
    if G.R < 900: orbit(c, G, g, 0.25 * seg(lt, d - 1.8, d - 0.8))
    earth(c, G, g, HOT, 1, lift=6)
    lights(c, G, 1 - seg(lt, 1.0, 2.5), g)
    topfade(c, 620)
    if lt < ts - 0.3: hl(c, "GROWTH EXPECTED", "LATER THIS YEAR", ORANGE, lt)
    else: hl(c, "SEND THIS TO A FRIEND", "WHO'D NEVER GUESS", ORANGE, lt - ts + 0.3)
    fwd = lt > tr
    fl = 1 - seg(lt, tr, tr + 1.0) if fwd else 0
    popclock(c, 540, 650, POP - 1, 1 - seg(lt, ts - 0.3, ts), g, "US POPULATION CLOCK", fwd=fwd, flash=fl)
    pop(c, 540, 1130, lt, d - 1.6, lambda a: pill(c, "SAVE + SHARE", 0, 0, a))


def sfx(starts, durs):
    fx = [(s - 0.2, "whoosh", -27) for s in starts[1:8]]
    fx += [(starts[0] + wt(0, "fewer", durs[0]) + 0.2, "crack", -34),
           (starts[2] + wt(2, "342.5", durs[2]) + 0.4, "register", -31),
           (starts[3] + wt(3, "tie.", durs[3]), "stomp", -32),
           (starts[5] + 0.5, "coins_pour", -36),
           (starts[7] + wt(7, "return", durs[7]), "coin", -32),
           (starts[7] + durs[7] - 1.3, "chest", -28)]
    return fx


EP = {"voice": "wd_uspop_en", "lines": LINES, "tempo": 1.12, "lead": 0.2, "gap": 0.15, "tail": 1.4, "cap": CAP_STYLE,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m06_news_pulse.mp3", "music_vol": 0.10, "sfx": sfx,
      "keys": ("america's", "population", "clock", "backward:", "fewer", "154", "census", "bureau,", "counts", "342.5", "million",
               "0.1", "baby", "born", "9.1", "dies", "9.2.", "tie.", "tiebreaker", "net", "migration:", "out.", "leaving.",
               "shrinks", "560", "world", "growing:", "8.23", "billion", "67", "growth", "return", "send")}

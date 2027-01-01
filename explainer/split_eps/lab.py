"""Can labs make gold? (remake of @things__explained DgCprr-AmEX, 25,934 shares / 10,835 likes, 429K views, English
original, 163 s voiced cartoon). Same structure: the shock claim (gold is being made in labs), the labs one by one
(a fusion startup, CERN), the science (mercury 80 protons, gold 79, one proton apart), the lab diamond comparison,
the 'will it crash gold?' question. Our honest twist (scout CHECK): CERN ALICE (May 2025) measured about 86 billion
gold nuclei over 2015 to 2018 = about 29 trillionths of a gram, each gone in a split second; Marathon Fusion (2025)
is a preprint plan for future fusion plants, not a working plant; the unverified Bangalore patent claim is dropped.
No price call. Brian calm. Own look: dark stage, periodic tiles, a collider ring, a blueprint, a diamond press."""
import math
import cairocffi as cairo
from split import text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import save_box
from split_eps.kit30 import stage, counter
from split_eps.goldtest import bar
from arena import stamp
from split_eps.scripts0101 import LAB

CAP = {"en": LAB["cap"]}
R = (120, 600, 960, 1240)
BLUE = (0.35, 0.62, 1.0)
LEADC = (0.55, 0.60, 0.70)
MERC = (0.75, 0.80, 0.88)


def speck(c, x, y, k, T):
    """a magnifier over a single tiny dot"""
    if k <= 0: return
    s = eob(k); c.save(); c.translate(x, y); c.scale(s, s)
    c.arc(0, 0, 150, 0, 2 * math.pi); c.set_source_rgba(.05, .06, .09, 1); c.fill_preserve()
    c.set_source_rgba(*WHITE, .9); c.set_line_width(10); c.stroke()
    c.set_line_width(22); c.set_line_cap(1); c.move_to(105, 105); c.line_to(200, 200); c.stroke()
    r = 3 + 1.2 * math.sin(T * 6)
    c.arc(0, 0, r, 0, 2 * math.pi); c.set_source_rgba(*GOLD, 1); c.fill()
    c.arc(0, 0, r + 10 + 6 * math.sin(T * 4), 0, 2 * math.pi); c.set_source_rgba(*GOLD, .35); c.set_line_width(2); c.stroke()
    c.restore()


def tile(c, sym, name, num, x, y, k, col, glow=0.0, T=0):
    if k <= 0: return
    s = eob(k); c.save(); c.translate(x, y); c.scale(s, s)
    if glow > 0:
        g = cairo.RadialGradient(0, 0, 0, 0, 0, 200); g.add_color_stop_rgba(0, *GOLD, .45 * glow); g.add_color_stop_rgba(1, *GOLD, 0)
        c.set_source(g); c.paint()
    rr(c, -105, -120, 210, 240, 18); c.set_source_rgba(*col, .95); c.fill()
    text(c, str(num), -80, -80, 34, INK, 1, "anton", "l")
    text(c, sym, 0, 40, 100, INK, 1, "anton")
    text(c, name, 0, 95, 26, INK, .85, "bold")
    c.restore()


def b0(x):
    c, T = x.c, x.T
    stage(c, R)
    bar(c, 330, 900, 2.2, None, 1, T * .4)
    speck(c, 700, 880, clamp(.5 + x.k(0, .1)), T)
    pill(c, "ALL LAB GOLD EVER", 700, 1100, clamp(.4 + x.k(x.ws("together"), .1)), GOLD, INK, 30, 12)
    pill(c, "THE GOLD YOU KNOW", 330, 1100, clamp(.3 + x.k(0, .1)), (0.12, 0.13, 0.18), WHITE, 26, 12, False)


def b1(x):
    c, T = x.c, x.T
    stage(c, R)
    kl = clamp(.4 + x.k(0, .1)); km = x.k(x.ws("mercury"), .1); kg = x.k(x.ws("Knock"), .12)
    tile(c, "Pb", "LEAD", 82, 250, 820, kl, LEADC)
    tile(c, "Hg", "MERCURY", 80, 540, 820, km, MERC)
    tile(c, "Au", "GOLD", 79, 830, 820, clamp(.5 + x.k(x.ws("Gold"), .1)), GOLD, glow=kg)
    # protons knocked off the lead and mercury tiles
    for j, (sx, n) in enumerate(((250, 3), (540, 1))):
        for i in range(n):
            u = clamp((x.f - x.ws("Knock")) * 2.2 - i * .12)
            if u <= 0: continue
            px = sx + (90 + 50 * i) * eout(u) * (1 if i % 2 else -1); py = 700 - 80 * eout(u)
            c.arc(px, py, 18, 0, 2 * math.pi); c.set_source_rgba(*DN, 1 - .6 * u); c.fill()
            text(c, "+", px, py + 10, 30, WHITE, 1 - .6 * u, "anton")
    v = 82 - 3 * eout(clamp((x.f - x.ws("Knock")) * 2))
    counter(c, f"PROTONS: {int(round(v))}", 540, 1150, 60, GOLD if v < 79.5 else WHITE, clamp(.4 + x.k(x.ws("protons"), .1)))


def b2(x):
    c, T = x.c, x.T
    stage(c, R)
    cx, cy, rad = 540, 900, 260
    c.set_source_rgba(*BLUE, .8); c.set_line_width(14); c.arc(cx, cy, rad, 0, 2 * math.pi); c.stroke()
    c.set_source_rgba(*BLUE, .25); c.set_line_width(40); c.arc(cx, cy, rad, 0, 2 * math.pi); c.stroke()
    sp = 1.2 + 6 * eout(clamp(x.f * 2))
    for d in (1, -1):
        a = d * T * sp
        for t in range(6):   # a short trail behind each lead atom
            aa = a - d * t * .08
            c.arc(cx + rad * math.cos(aa), cy + rad * math.sin(aa), 22 - t * 3, 0, 2 * math.pi); c.set_source_rgba(*LEADC, 1 - t * .15); c.fill()
    fl = .5 + .5 * math.sin(T * sp * 2)
    if x.f > .35:
        g = cairo.RadialGradient(cx + rad, cy, 0, cx + rad, cy, 120); g.add_color_stop_rgba(0, *GOLD, .6 * fl); g.add_color_stop_rgba(1, *GOLD, 0)
        c.set_source(g); c.paint()
    text(c, "Pb", cx, cy + 30, 90, LEADC, 1, "anton")
    pill(c, "CERN 2025", cx, cy - 330, clamp(.4 + x.k(0, .1)), BLUE, INK, 32, 12)
    pill(c, "ALMOST LIGHT SPEED", cx, 1190, x.k(x.ws("speed"), .1), GOLD, INK, 28, 12)


def b3(x):
    c, T = x.c, x.T
    stage(c, R)
    n = 86e9 * eout(clamp(x.f * 2.2))
    counter(c, f"{n / 1e9:.0f} BILLION GOLD ATOMS", 540, 700, 56, GOLD, clamp(.4 + x.k(0, .1)))
    kg = x.k(x.ws("trillionths"), .1)
    if kg > 0:
        counter(c, "= 0.000 000 000 029 GRAM", 540, 800, 52, WHITE, kg)
    # atoms that pop into view and vanish at once
    for i in range(26):
        ph = (T * 1.7 + i * .37) % 1
        px = 200 + (i * 97) % 680; py = 900 + (i * 53) % 280
        a = max(0, 1 - ph * 4)
        c.arc(px, py, 10 + 14 * ph, 0, 2 * math.pi); c.set_source_rgba(*GOLD, a); c.fill()
    stamp(c, "GONE IN A SPLIT SECOND", 540, 1170, x.k(x.ws("split"), .1), DN, 44)


def b4(x):
    c, T = x.c, x.T
    stage(c, R, col=BLUE)
    k = clamp(.4 + x.k(0, .1))
    # a blueprint of a plant that draws itself
    rr(c, 170, 640, 740, 420, 14); c.set_source_rgba(.08, .22, .45, .95 * k); c.fill()
    c.set_source_rgba(1, 1, 1, .12); c.set_line_width(1)
    for gx in range(190, 900, 40):
        c.move_to(gx, 650); c.line_to(gx, 1050); c.stroke()
    u = eout(clamp(x.f * 1.6))
    c.set_source_rgba(1, 1, 1, .9); c.set_line_width(4); c.set_dash([14, 10], (T * 30) % 24)
    c.arc(420, 860, 130, 0, 2 * math.pi * u); c.stroke()
    c.rectangle(600, 760, 240 * u, 200); c.stroke(); c.set_dash([])
    text(c, "FUSION PLANT", 420, 870, 30, WHITE, u, "anton")
    text(c, "Hg", 650, 880, 60, MERC, clamp(u * 2 - .5), "anton")
    text(c, "Au", 790, 880, 60, GOLD, clamp(u * 2 - 1), "anton")
    c.set_source_rgba(*GOLD, clamp(u * 2 - 1)); c.set_line_width(5); c.move_to(695, 860); c.line_to(735, 860); c.stroke(); c.move_to(750, 860); c.line_to(730, 846); c.line_to(730, 874); c.close_path(); c.fill()
    pill(c, "A PLAN ON PAPER", 540, 1110, x.k(x.ws("paper"), .1), WHITE, INK, 30, 12)
    stamp(c, "NOT BUILT YET", 540, 990, x.k(x.ws("exists"), .1), DN, 60)


def b5(x):
    c, T = x.c, x.T
    stage(c, R)
    # left: diamond machine
    kd = clamp(.4 + x.k(0, .1))
    rr(c, 180, 760, 300, 300, 20); c.set_source_rgba(.25, .28, .35, kd); c.fill()
    rr(c, 220, 800, 220, 180, 12); c.set_source_rgba(.05, .06, .09, kd); c.fill()
    s = .4 + .6 * eout(clamp(x.f * 2))
    c.save(); c.translate(330, 890); c.scale(s, s); c.rotate(.1 * math.sin(T * 2))
    c.move_to(-50, -20); c.line_to(50, -20); c.line_to(0, 60); c.close_path(); c.move_to(-50, -20); c.line_to(-25, -50); c.line_to(25, -50); c.line_to(50, -20); c.close_path()
    c.set_source_rgba(.7, .9, 1, kd); c.fill(); c.restore()
    pill(c, "LAB DIAMOND: WEEKS", 330, 1110, kd, (0.7, 0.9, 1.0), INK, 26, 10)
    # right: a star
    ks = x.k(x.ws("star"), .1)
    if ks > 0:
        r0 = 110 + 8 * math.sin(T * 3)
        g = cairo.RadialGradient(750, 900, 0, 750, 900, r0 * 1.8); g.add_color_stop_rgba(0, 1, .95, .6, ks); g.add_color_stop_rgba(.5, 1, .6, .1, .8 * ks); g.add_color_stop_rgba(1, 1, .4, 0, 0)
        c.set_source(g); c.arc(750, 900, r0 * 1.8, 0, 2 * math.pi); c.fill()
        for i in range(12):
            a = i * math.pi / 6 + T * .5
            c.set_source_rgba(1, .8, .3, .7 * ks); c.set_line_width(4); c.move_to(750 + 130 * math.cos(a), 900 + 130 * math.sin(a)); c.line_to(750 + 175 * math.cos(a), 900 + 175 * math.sin(a)); c.stroke()
        pill(c, "GOLD: A STAR", 750, 1110, ks, GOLD, INK, 26, 10)


def b6(x):
    c, T = x.c, x.T
    stage(c, R)
    bar(c, 540, 700, 2.0, None, 1, T * .5)
    pill(c, "LAB GOLD: LESS THAN DUST", 540, 860, clamp(.5 + x.k(0, .1)), (0.12, 0.13, 0.18), WHITE, 30, 14, False)
    save_box(c, clamp(.2 + x.k(x.ws("Save"), .1)), 1060)


EP = {"voice": {"en": "lab_en"}, "cap": CAP, "hook": {"en": ["LABS HAVE MADE REAL GOLD", "ALL OF IT: LESS THAN A SPECK OF DUST"]},
      "foot": {"en": "CERN ALICE 2025; Marathon Fusion 2025 preprint. Education only, not financial advice."},
      "tempo": {"en": 1.1}, "gap": 0.22, "icons": False, "music": "m05_ambient_piano.mp3",
      "layout": ["gold"] * 7, "beats": [b0, b1, b2, b3, b4, b5, b6], "alive": True,
      "glow": {"en": ((0.9, 0.65, 0.15), (0.35, 0.62, 1.0))}}

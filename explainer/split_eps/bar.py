"""How a gold bar is made, the 'but... so...' chain (remake of @solomoonwisdom DgXGRbtszm8, 6,292 shares / 163,579
likes, 2.93M views, English original, 80 s 3D voice over). Same structure: spray paint a brick, one scratch shows
the brick; so you dig for ore; but the specks are tiny, so a crusher; but the gold is lost in dust, so a shaking
table; but it is only gold sand, so a furnace; but silver and copper are still in it, so an electric refinery to
99.99%; then a mold and a serial number; one bar is worth over a million dollars. Fixed vs the original (scout
CHECK): 'a car's weight of rock for one ring' becomes 'a tonne of rock can hold just a few grams' (typical ore is a
few grams per tonne); a 400 oz bank bar is about 12.4 kg. Acid test beat cut for time. Our look: dark stage, drawn
machines, a purity meter that climbs beat by beat. Brian calm. No price call."""
import math, random
import cairocffi as cairo
from split import text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import save_box
from split_eps.kit30 import stage, counter
from split_eps.goldtest import bar
from arena import stamp
from split_eps.scripts0101 import BAR

CAP = {"en": BAR["cap"]}
R = (120, 600, 960, 1240)
ROCK = (0.42, 0.33, 0.27)
BRICK = (0.72, 0.30, 0.20)
FIRE = (1.0, 0.45, 0.10)
PUR = ["0%", "0.0005%", "0.0005%", "80%", "90%", "99.99%", "99.99%"]


def purity(c, b, k, T):
    """the purity meter at the top of the stage"""
    if b < 1 or k <= 0: return
    vals = [0, .02, .05, .35, .8, 1, 1]
    v = vals[b - 1] + (vals[b] - vals[b - 1]) * eout(k)
    rr(c, 180, 630, 720, 34, 17); c.set_source_rgba(1, 1, 1, .12); c.fill()
    rr(c, 180, 630, max(34, 720 * v), 34, 17); c.set_source_rgba(*GOLD, .95); c.fill()
    text(c, "PURITY " + PUR[b], 540, 705, 30, GOLD, 1, "anton")


def b0(x):
    c, T = x.c, x.T
    stage(c, R)
    sc = x.k(x.ws("scratch"), .25)
    c.save(); c.translate(540, 920); c.scale(3.2, 3.2)
    # the brick underneath
    c.move_to(-70, 30); c.line_to(70, 30); c.line_to(52, -18); c.line_to(-52, -18); c.close_path(); c.set_source_rgba(*BRICK, 1); c.fill()
    c.restore()
    # gold paint on top, a scratch strip removes it
    c.save(); c.rectangle(0, 0, 1080, 1920)
    if sc > 0:
        c.move_to(360, 780); c.line_to(360 + 380 * eout(sc), 780 + 260 * eout(sc)); c.line_to(320 + 380 * eout(sc), 860 + 260 * eout(sc)); c.line_to(300, 860); c.close_path()
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.clip()
    bar(c, 540, 920, 3.2, None, 1, T * .5)
    c.restore()
    if sc > 0:   # the blade
        bx, by = 360 + 380 * eout(sc), 800 + 260 * eout(sc)
        c.set_source_rgba(.85, .88, .92, 1); c.move_to(bx, by); c.line_to(bx + 90, by - 40); c.line_to(bx + 100, by - 20); c.close_path(); c.fill()
    stamp(c, "JUST A BRICK", 540, 1170, x.k(x.ws("brick", 1), .1), DN, 56)
    pill(c, "SPRAY PAINT", 540, 700, clamp(.4 + x.k(0, .1)), (0.12, 0.13, 0.18), WHITE, 28, 12, False)


def b1(x):
    c, T = x.c, x.T
    stage(c, R); purity(c, 1, clamp(.3 + x.f), T)
    rr(c, 180, 760, 720, 360, 20); c.set_source_rgba(*ROCK, 1); c.fill()
    rnd = random.Random(3)
    for i in range(40):   # rock texture
        px, py = rnd.uniform(200, 880), rnd.uniform(780, 1100)
        c.arc(px, py, rnd.uniform(8, 30), 0, 2 * math.pi); c.set_source_rgba(.3, .24, .2, .6); c.fill()
    for i in range(9):    # tiny gold specks that twinkle
        px, py = rnd.uniform(220, 860), rnd.uniform(800, 1080)
        tw = .5 + .5 * math.sin(T * 5 + i)
        c.arc(px, py, 3 + 3 * tw, 0, 2 * math.pi); c.set_source_rgba(*GOLD, .6 + .4 * tw); c.fill()
    kt = x.k(x.ws("tonne"), .1)
    counter(c, "1 TONNE OF ROCK = A FEW GRAMS", 540, 1180, 44, WHITE, kt)


def crusher(c, T, k):
    for cx in (440, 640):
        c.save(); c.translate(cx, 870); c.rotate(T * 4 * (1 if cx < 500 else -1))
        c.arc(0, 0, 95, 0, 2 * math.pi); c.set_source_rgba(.55, .58, .64, k); c.fill()
        for i in range(8):
            a = i * math.pi / 4; c.set_source_rgba(.3, .32, .36, k); c.set_line_width(10)
            c.move_to(60 * math.cos(a), 60 * math.sin(a)); c.line_to(95 * math.cos(a), 95 * math.sin(a)); c.stroke()
        c.restore()


def b2(x):
    c, T = x.c, x.T
    stage(c, R); purity(c, 2, clamp(.3 + x.f), T)
    crusher(c, T, 1)
    for i in range(6):   # rocks falling in
        u = (T * .8 + i / 6) % 1
        rr(c, 520 + 30 * math.sin(i * 3), 700 + 120 * u, 44, 40, 8); c.set_source_rgba(*ROCK, 1 - u); c.fill()
    for i in range(60):  # powder stream
        u = (T * 1.3 + i / 60) % 1
        px = 540 + 60 * math.sin(i * 7.1) * u; py = 990 + 170 * u
        c.arc(px, py, 3, 0, 2 * math.pi); c.set_source_rgba(.75, .72, .68, .9 - .6 * u); c.fill()
    pill(c, "FINER THAN FLOUR", 540, 1190, x.k(x.ws("flour"), .1), WHITE, INK, 30, 12)


def b3(x):
    c, T = x.c, x.T
    stage(c, R); purity(c, 3, x.k(x.ws("sinks"), .3), T)
    sh = 10 * math.sin(T * 30)
    c.save(); c.translate(540 + sh, 930); c.rotate(.12)
    rr(c, -330, -20, 660, 40, 8); c.set_source_rgba(.2, .6, .55, 1); c.fill()
    for i in range(12):
        c.set_source_rgba(1, 1, 1, .2); c.set_line_width(3); c.move_to(-300 + i * 55, -20); c.line_to(-300 + i * 55, 20); c.stroke()
    c.restore()
    for i in range(24):   # dirt slides off to the right, gold stays
        u = (T * .5 + i / 24) % 1
        gold = i % 4 == 0
        px = 260 + (420 if not gold else 120) * u + sh
        py = 895 + (px - 540) * .12 - 14
        if not gold and px > 800: py += (px - 800) * 2
        c.arc(px, py, 9, 0, 2 * math.pi); c.set_source_rgba(*((GOLD) if gold else (.55, .5, .45)), 1); c.fill()
    # water from above
    for i in range(14):
        u = (T * 2 + i / 14) % 1
        c.set_source_rgba(.4, .7, 1, .6); c.set_line_width(4); c.move_to(300 + i * 30, 760 + 100 * u); c.line_to(300 + i * 30, 780 + 100 * u); c.stroke()
    pill(c, "HEAVY GOLD SINKS", 360, 1110, x.k(x.ws("sinks"), .1), GOLD, INK, 28, 12)
    pill(c, "DIRT WASHES AWAY", 700, 1180, x.k(x.ws("dirt"), .1), (.55, .5, .45), INK, 28, 12)


def b4(x):
    c, T = x.c, x.T
    stage(c, R); purity(c, 4, clamp(.3 + x.f), T)
    fl = .8 + .2 * math.sin(T * 8)
    g = cairo.RadialGradient(540, 1000, 0, 540, 1000, 260); g.add_color_stop_rgba(0, *FIRE, .6 * fl); g.add_color_stop_rgba(1, *FIRE, 0)
    c.set_source(g); c.paint()
    c.move_to(380, 820); c.line_to(700, 820); c.line_to(660, 1080); c.line_to(420, 1080); c.close_path(); c.set_source_rgba(.3, .3, .34, 1); c.fill()
    c.rectangle(400, 850, 280, 90); c.set_source_rgba(1, .7, .2, fl); c.fill()
    kw = x.k(x.ws("floats"), .15)
    c.rectangle(400, 850 - 20 * kw, 280, 24 * kw); c.set_source_rgba(.4, .38, .35, kw); c.fill()
    for i in range(5):   # flames under the pot
        h = 40 + 20 * math.sin(T * 12 + i)
        c.move_to(420 + i * 55, 1120); c.line_to(440 + i * 55, 1120 - h); c.line_to(460 + i * 55, 1120); c.close_path(); c.set_source_rgba(*FIRE, .9); c.fill()
    tmp = 1000 * eout(clamp(x.f * 2.5)) + 60 * clamp(x.f * 2.5 - 1)
    counter(c, f"{int(tmp):,} C", 800, 800, 46, FIRE, clamp(.4 + x.k(0, .1)))
    pill(c, "SILVER AND COPPER STILL IN", 540, 1190, x.k(x.ws("silver"), .1), (.8, .8, .85), INK, 28, 12)


def b5(x):
    c, T = x.c, x.T
    stage(c, R); purity(c, 5, x.k(x.ws("pure"), .25), T)
    km = x.k(x.ws("mold"), .12)
    if km <= 0:   # the refinery tank with electrodes and bubbles
        c.rectangle(300, 780, 480, 340); c.set_source_rgba(.3, .6, 1, .25); c.fill()
        c.set_source_rgba(1, 1, 1, .6); c.set_line_width(4); c.rectangle(300, 780, 480, 340); c.stroke()
        for ex, col in ((400, GOLD), (680, (.7, .7, .75))):
            c.rectangle(ex - 25, 740, 50, 330); c.set_source_rgba(*col, 1); c.fill()
        c.set_source_rgba(1, .9, .3, .8 + .2 * math.sin(T * 20)); c.set_line_width(5)
        c.move_to(400, 740); c.line_to(400, 700); c.line_to(680, 700); c.line_to(680, 740); c.stroke()
        text(c, "+", 540, 690, 40, GOLD, 1, "anton")
        for i in range(16):
            u = (T * .9 + i / 16) % 1
            c.arc(440 + (i * 37) % 200, 1100 - 300 * u, 6, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, .7 * (1 - u)); c.stroke()
        pill(c, "ELECTRIC REFINERY", 540, 1190, clamp(.4 + x.k(0, .1)), (0.3, 0.6, 1.0), INK, 28, 12)
    else:
        rr(c, 330, 860, 420, 170, 16); c.set_source_rgba(.25, .27, .32, 1); c.fill()
        lv = eout(clamp(km * 1.5))
        c.rectangle(350, 1010 - 130 * lv, 380, 130 * lv); c.set_source_rgba(1, .72, .2, 1); c.fill()
        ks = x.k(x.ws("mold") + .14, .08)
        if ks > 0:
            bar(c, 540, 950, 2.6, None, 1, T * .5)
            stamp(c, "No. 0101 2027", 540, 1170, ks, GOLD, 50, -.04)


def b6(x):
    c, T = x.c, x.T
    stage(c, R)
    bar(c, 540, 730, 2.4, None, 1, T * .5)
    counter(c, "ABOUT 12 KG", 540, 880, 48, WHITE, clamp(.4 + x.k(x.ws("kilos"), .1)))
    v = 1_000_000 * eout(clamp((x.f - x.ws("worth")) * 3))
    counter(c, f"OVER ${v:,.0f}", 540, 960, 58, GOLD, x.k(x.ws("worth"), .1))
    save_box(c, x.k(x.ws("Save"), .1), 1110)


EP = {"voice": {"en": "bar_en"}, "cap": CAP, "hook": {"en": ["ONE GOLD BAR STARTS AS", "TONNES OF ROCK"]},
      "foot": {"en": "Typical numbers, they vary by mine. Education only, not financial advice."},
      "tempo": {"en": 1.08}, "gap": 0.22, "icons": False, "music": "m03_upbeat_tech.mp3",
      "layout": ["gold"] * 7, "beats": [b0, b1, b2, b3, b4, b5, b6], "alive": True,
      "glow": {"en": ((0.9, 0.65, 0.15), (1.0, 0.45, 0.10))}}

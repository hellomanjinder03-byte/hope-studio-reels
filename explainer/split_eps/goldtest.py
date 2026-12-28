"""Is your gold bar real? The glass of water test (remake of @voltrex_44 Damp0noufsk, 31,559 shares / 237K likes,
3.0M views, English original, 95 s, 3D voice over). Same structure: the doubt (gold plated copper?), weigh the bar
(1,000 g), cup of water on the scale and tare, hang the bar under water touching nothing, the scale reads 51.8 g = the
bar's volume 51.8 cm3, density 1,000 / 51.8 = 19.3 vs pure gold 19.32, lighter metals read far lower. Our own look:
dark stage, a drawn scale with a green display that counts live, a glass cup, a copper bar twice the size.
Fixed vs the original (scout CHECK): no '19.305 / 19.32 = 99.92% pure' maths (density ratio is not purity), and the
honest beat that tungsten (19.25 g/cm3) passes, so buy with assay papers. Copper 8.96 g/cm3: 1,000 / 8.96 = 111.6 cm3.
Brian calm."""
import math
import cairocffi as cairo
from split import text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import save_box
from split_eps.scripts28 import GOLDTEST

CAP = {"en": GOLDTEST["cap"]}
COPPER = (0.80, 0.45, 0.25)
WATER = (0.35, 0.65, 1.0)
SX, PY = 540, 1080      # scale centre, platform top


def scale(c, reading, k=1.0, x=SX, tare=0.0, label=None):
    if k <= 0: return
    c.save(); c.translate(x, 0)
    c.move_to(-250, PY + 20); c.line_to(250, PY + 20); c.line_to(280, PY + 140); c.line_to(-280, PY + 140); c.close_path()
    g = cairo.LinearGradient(0, PY + 20, 0, PY + 140); g.add_color_stop_rgba(0, .92, .92, .95, k); g.add_color_stop_rgba(1, .70, .71, .76, k)
    c.set_source(g); c.fill()
    c.save(); c.translate(0, PY + 6); c.scale(1, .16); c.arc(0, 0, 230, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(.25, .45, .85, k); c.fill()
    rr(c, -150, PY + 52, 300, 74, 10); c.set_source_rgba(.05, .05, .06, k); c.fill()
    rr(c, -138, PY + 60, 276, 58, 6); c.set_source_rgba(.32, .86, .35, k); c.fill()
    text(c, reading, 0, PY + 106, 48, (.05, .12, .05), k, "anton")
    rr(c, 168, PY + 64, 70, 46, 10); c.set_source_rgba(*((.95, .8, .2) if tare > 0 else (.2, .2, .24)), k); c.fill()
    text(c, "TARE", 203, PY + 95, 20, INK if tare > 0 else WHITE, k, "bold")
    c.restore()
    if label: pill(c, label, x, PY + 190, k, (0.12, 0.13, 0.18), WHITE, 26, 12, False)


def cup(c, x, level, k=1.0, top=790):
    """glass cup standing on the platform; level = water top y"""
    if k <= 0: return
    w = 240
    c.rectangle(x - w / 2 + 6, level, w - 12, PY - level - 4); c.set_source_rgba(*WATER, .35 * k); c.fill()
    c.set_source_rgba(*WATER, .9 * k); c.set_line_width(3); c.move_to(x - w / 2 + 6, level); c.line_to(x + w / 2 - 6, level); c.stroke()
    c.set_source_rgba(1, 1, 1, .55 * k); c.set_line_width(5)
    c.move_to(x - w / 2, top); c.line_to(x - w / 2 + 4, PY); c.line_to(x + w / 2 - 4, PY); c.line_to(x + w / 2, top); c.stroke()


def bar(c, x, y, s=1.0, col=None, k=1.0, shine=0.0):
    """gold (or copper) bar centred at x, y; s scales it"""
    if k <= 0: return
    col = col or (0.95, 0.72, 0.2)
    c.save(); c.translate(x, y); c.scale(s * eob(k), s * eob(k))
    c.move_to(-70, 30); c.line_to(70, 30); c.line_to(52, -18); c.line_to(-52, -18); c.close_path()
    g = cairo.LinearGradient(-70, -18, 70, 30); g.add_color_stop_rgba(0, *[min(1, v + .2) for v in col], 1); g.add_color_stop_rgba(1, *[v * .7 for v in col], 1)
    c.set_source(g); c.fill()
    c.move_to(-52, -18); c.line_to(52, -18); c.line_to(42, -34); c.line_to(-42, -34); c.close_path()
    c.set_source_rgba(*[min(1, v + .3) for v in col], 1); c.fill()
    if shine > 0:
        c.move_to(-70, 30); c.line_to(70, 30); c.line_to(52, -18); c.line_to(42, -34); c.line_to(-42, -34); c.line_to(-52, -18); c.close_path(); c.clip()
        sx = -80 + 160 * (shine % 1)
        c.move_to(sx, -34); c.line_to(sx + 14, -34); c.line_to(sx + 30, 30); c.line_to(sx + 16, 30); c.close_path()
        c.set_source_rgba(1, 1, 1, .35); c.fill()
    c.restore()


def string(c, x, y0, y1, k=1.0):
    if k <= 0: return
    c.set_source_rgba(1, 1, 1, .8 * k); c.set_line_width(2.5); c.move_to(x, y0); c.line_to(x, y1); c.stroke()


def num(v, d=1):
    return f"{v:,.{d}f}" if d else f"{int(round(v)):,}"


def b0(x):
    c = x.c
    flip = .5 + .5 * math.sin(x.T * 3)   # the bar flickers between gold and copper: which one is it?
    col = tuple(GOLDC * (1 - flip) + cp * flip for GOLDC, cp in zip((0.95, 0.72, 0.2), COPPER))
    bar(c, 540, 700, 2.2, col, clamp(x.T * 3), x.T * .6)
    pill(c, "GOLD?", 330, 860, clamp(x.T * 2), GOLD, INK, 32, 14)
    pill(c, "COPPER INSIDE?", 750, 860, clamp(x.T * 2 - .3), COPPER, INK, 32, 14)
    kw = x.k(x.ws("glass"), .2)
    scale(c, "0.0 g", clamp(.3 + x.f * 2)); cup(c, 540, 940, kw)


def b1(x):
    c = x.c; kt = x.k(x.ws("cup"), .15); ktare = x.k(x.ws("tare"), .1)
    if kt <= 0:   # bar on the scale, counting up to 1,000 g
        kw = clamp((x.f - .02) / .18)
        bar(c, SX, PY - 30, 1.5, None, 1, x.T * .5)
        scale(c, f"{num(1000 * eout(kw), 0)} g", 1, label="WEIGHT = 1,000 g" if kw > .95 else None)
    else:          # bar lifts off, cup goes on, then tare
        bar(c, SX + 320 * ease(kt), PY - 30 - 260 * ease(kt), 1.5, None, 1, x.T * .5)
        cup(c, SX, 940, kt)
        rd = "0.0 g" if ktare > 0 else f"{num(412 * eout(kt), 1)} g"
        scale(c, rd, 1, tare=ktare)
        if ktare > 0:   # finger press flash on the tare button
            c.arc(SX + 203, PY + 87, 50 * eout(ktare), 0, 2 * math.pi); c.set_source_rgba(.95, .8, .2, .4 * (1 - ktare)); c.fill()
            pill(c, "TARE = ZERO BUTTON", SX, 680, ktare, GOLD, INK, 30, 14)


def hang(x, kd, rd, extra=None):
    c = x.c; y = 570 + 420 * ease(kd); lvl = 940 - 22 * clamp((y - 870) / 120)
    cup(c, SX, lvl)
    string(c, SX, 470, y - 34); bar(c, SX, y, 1.2, None, 1, x.T * .4)
    scale(c, rd, 1)
    return lvl


def b2(x):
    c = x.c; kd = clamp(x.f / .45); kr = x.k(x.ws("reads"), .3)
    hang(x, kd, f"{num(51.8 * eout(kr), 1)} g")
    if x.k(x.ws("touching"), .1) > 0 and kr <= 0:
        pill(c, "NOT TOUCHING BOTTOM OR SIDES", SX, 680, x.k(x.ws("touching"), .1), (0.12, 0.13, 0.18), WHITE, 26, 12, False)
    if kr > 0: pill(c, "51.8 g", SX + 250, 930, kr, (0.32, 0.86, 0.35), INK, 34, 14)


def b3(x):
    c = x.c; lvl = hang(x, 1, "51.8 g"); kp = x.k(x.ws("pushed"), .3); kv = x.k(x.ws("volume"), .2)
    if kp > 0:   # the water the bar pushed up, highlighted
        c.rectangle(SX - 114, lvl, 228, 22); c.set_source_rgba(*WATER, .5 + .3 * math.sin(x.T * 6)); c.fill()
        pill(c, "WATER PUSHED ASIDE = 51.8 g", SX, 610, kp, WATER, INK, 28, 12)
    if kv > 0:
        pill(c, "BAR VOLUME = 51.8 CUBIC CM", SX, 690, kv, GOLD, INK, 30, 14)


def eq_card(c, k, y, s, col=WHITE, size=60):
    if k <= 0: return
    dx = 60 * (1 - eout(k))
    rr(c, 120 + dx, y - 62, 840, 110, 22); c.set_source_rgba(.07, .08, .12, .96 * k); c.fill_preserve()
    c.set_source_rgba(*col, .7 * k); c.set_line_width(3); c.stroke()
    text(c, s, 540 + dx, y + 18, size, col, k, "anton", maxw=780)


def b4(x):
    c = x.c; k1 = x.k(0, .06); k2 = x.k(x.ws("19.3"), .2); k3 = x.k(x.ws("Pure"), .2)
    bar(c, 540, 560, 1.3, None, 1, x.T * .5)
    text(c, "DENSITY = WEIGHT / VOLUME", 540, 690, 34, MUTED, k1, "bold")
    eq_card(c, k1, 800, "1,000 / 51.8 = " + (f"{19.3 * eout(k2):.1f}" if k2 > 0 else "?"), WHITE)
    eq_card(c, k3, 950, "PURE GOLD = 19.32", GOLD)
    if k3 > .5:
        s = eob(clamp(k3 * 2 - 1)); c.save(); c.translate(540, 1110); c.scale(s, s)
        c.arc(0, 0, 56, 0, 2 * math.pi); c.set_source_rgba(*UP, 1); c.fill()
        c.set_source_rgba(*INK, 1); c.set_line_width(10); c.move_to(-24, 2); c.line_to(-6, 22); c.line_to(28, -20); c.stroke(); c.restore()
        text(c, "MATCHES GOLD", 540, 1215, 32, UP, k3, "anton")


def b5(x):
    c = x.c; kg = x.k(0, .06); kc = x.k(x.ws("twice"), .3); kr = x.k(x.ws("read"), .3)
    bar(c, 300, 760, 1.2, None, kg, x.T * .5)
    text(c, "GOLD, 1,000 g", 300, 880, 30, GOLD, kg, "anton")
    bar(c, 740, 760 - 20 * eout(kc), 1.2 + 1.2 * eout(kc), COPPER, clamp(kg + kc), 0)
    text(c, "COPPER, 1,000 g", 740, 960, 30, COPPER, clamp(kg + kc), "anton")
    if kc > 0: pill(c, "2X BIGGER", 740, 600, kc, COPPER, INK, 28, 12)
    for xx, v, kk, col in ((300, 51.8, kg, (0.32, 0.86, 0.35)), (740, 112 * eout(kr), kr, (0.95, 0.6, 0.3))):
        if kk <= 0: continue
        rr(c, xx - 130, 1000, 260, 90, 12); c.set_source_rgba(.05, .05, .06, 1); c.fill()
        rr(c, xx - 118, 1012, 236, 66, 8); c.set_source_rgba(*col, kk); c.fill()
        text(c, f"{v:.1f} g" if xx == 300 else f"{v:.0f} g", xx, 1065, 46, (.05, .12, .05), 1, "anton")
    text(c, "SCALE READS", 520, 1140, 26, MUTED, kg, "bold")


def b6(x):
    c = x.c; kt = x.k(0, .06); kp = x.k(x.ws("pass"), .2); ka = x.k(x.ws("assay"), .25)
    pill(c, "WHERE IT FAILS", 540, 470, kt, DN, WHITE, 32, 14)
    bar(c, 300, 680, 1.3, None, kt * (1 - ka), x.T * .5); text(c, "GOLD 19.32", 300, 790, 30, GOLD, kt * (1 - ka), "anton")
    bar(c, 740, 680, 1.3, (0.55, 0.57, 0.62), kt * (1 - ka), 0); text(c, "TUNGSTEN 19.25", 740, 790, 30, WHITE, kt * (1 - ka), "anton")
    if kp > 0 and ka < 1: pill(c, "ALMOST THE SAME: IT CAN PASS", 540, 880, kp * (1 - ka), DN, WHITE, 28, 12)
    if ka > 0:   # an assay certificate slides up
        y = 1050 - 330 * eout(ka); c.save(); c.translate(540, y); c.rotate(-.03)
        rr(c, -220, -150, 440, 300, 14); c.set_source_rgba(.96, .93, .84, 1); c.fill()
        text(c, "ASSAY CERTIFICATE", 0, -90, 34, INK, 1, "anton")
        for i in range(4):
            c.rectangle(-170, -50 + i * 34, 340 - 60 * (i % 2), 10); c.set_source_rgba(.4, .4, .45, .6); c.fill()
        c.arc(140, 100, 36, 0, 2 * math.pi); c.set_source_rgba(*DN, .85); c.fill()
        text(c, "999.9", -60, 110, 40, INK, 1, "anton"); c.restore()
        pill(c, "LAB PURITY CERTIFICATE", 540, 1120, ka, GOLD, INK, 28, 12)


def b7(x):
    c = x.c
    bar(c, 540, 640, 2.0, None, 1, x.T * .5)
    pill(c, "WEIGH, TARE, DIP, DIVIDE", 540, 820, x.k(0, .06), (0.12, 0.13, 0.18), WHITE, 30, 14, False)
    save_box(c, x.k(x.ws("Save"), .1), 1010)


EP = {"voice": {"en": "goldtest_en"}, "cap": CAP, "hook": {"en": ["REAL GOLD OR PLATED COPPER?", "A GLASS OF WATER TELLS YOU"]},
      "foot": {"en": "Example numbers. Education only, not financial advice."},
      "tempo": {"en": 1.12}, "gap": 0.22, "icons": False, "music": "m05_ambient_piano.mp3",
      "layout": ["gold"] * 8, "beats": [b0, b1, b2, b3, b4, b5, b6, b7], "alive": True,
      "glow": {"en": ((0.9, 0.65, 0.15), (0.35, 0.65, 1.0))}}

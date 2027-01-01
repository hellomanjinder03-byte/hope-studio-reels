"""XAU HINDI: 24 carat ki jewellery koi kyun nahi banwata? (remake of @learnerbytes_ DLc4UMhJh2p, 40,012 shares /
253,695 likes, 10.66M views, 41 s Hindi voice over stock clips). Same structure: the question (24K is the purest and
dearest, so why no jewellery?), 99.9% pure = no other metal, and that is its weakness; so soft it bends, dents or
breaks with a little pressure; so jewellery uses 22K or 18K with a little other metal mixed in, to make it strong.
Ours opens on the send line + the correction (24K is the weakest for jewellery), adds the numbers (22K = 91.6%,
18K = 75%, BIS grades), the same knock test on a 24K and a 22K bangle, and one money line (resale pays for the gold
content). Not karat_hi (which karat for what use), hallmark_hi (the stamp) or jeweller_hi (the bill). Bunty voice."""
import math
import cairocffi as cairo
from split import text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.hikit import SAFF, TEAL, CARD, PAPER, bar_gold
from split_eps.kit import save_box
from split_eps.kit30 import counter, tile
from arena import stamp
from split_eps.scripts0101 import K24

CAP = {"hi": K24["cap"]}
COPPER = (0.85, 0.45, 0.25)
SILVER = (0.80, 0.82, 0.88)


def card(c, y0=560, y1=1260):
    rr(c, 110, y0, 860, y1 - y0, 24); c.set_source_rgba(*CARD, .92); c.fill_preserve(); c.set_source_rgba(*SAFF, .35); c.set_line_width(2.5); c.stroke()


def bangle(c, x, y, r, squash, lab, k=1.0, col=GOLD, stone=None):
    """a bangle seen from the front; squash 0 = round, 1 = bent into a flat oval"""
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(eob(k) * (1 + .25 * squash), eob(k) * (1 - .45 * squash))
    c.set_line_width(30); c.set_source_rgba(*col, 1); c.arc(0, 0, r, 0, 2 * math.pi); c.stroke()
    c.set_line_width(8); c.set_source_rgba(1, .95, .7, .6); c.arc(0, 0, r - 6, math.pi * 1.1, math.pi * 1.6); c.stroke()
    if stone is not None:
        sx, sy = 0 + stone, -r
        c.arc(sx, sy, 20, 0, 2 * math.pi); c.set_source_rgba(.75, .92, 1, 1); c.fill()
    c.restore()
    text(c, lab, x, y + 18, 56, col, k, "anton")


def fist(c, x, y, k):
    """a simple knocking block (a door edge) that swings in"""
    if k <= 0: return
    rr(c, x - 40, y - 140, 80, 280, 12); c.set_source_rgba(.5, .35, .2, k); c.fill()
    c.arc(x + 20, y, 14, 0, 2 * math.pi); c.set_source_rgba(.85, .75, .3, k); c.fill()


def pbar(c, y, lab, v, k, col, T):
    """a purity bar: label, fill to v (0..1), the percent at the end"""
    if k <= 0: return
    text(c, lab, 190, y + 14, 44, col, k, "anton", "l")
    rr(c, 320, y - 28, 520, 56, 28); c.set_source_rgba(1, 1, 1, .12 * k); c.fill()
    w = 520 * v * eout(k)
    rr(c, 320, y - 28, max(56, w), 56, 28); c.set_source_rgba(*col, .95); c.fill()
    text(c, f"{100 * v * eout(k):.1f}%", 320 + max(56, w) - 20, y + 14, 34, INK, k, "anton", "r")


def b0(x):
    c, T = x.c, x.T
    card(c)
    bangle(c, 360, 880, 150, .7 * eout(x.k(x.ws("jewellery", 1), .15)), "24K", 1)
    bangle(c, 760, 880, 120, 0, "22K", clamp(.4 + x.k(0, .1)), (0.95, 0.75, 0.3))
    pill(c, "SABSE PURE", 360, 1090, clamp(.5 + x.k(0, .1)), GOLD, INK, 30, 12)
    stamp(c, "SABSE KAMZOR", 620, 1195, x.k(x.ws("jewellery", 1), .1), DN, 52)


def b1(x):
    c, T = x.c, x.T
    card(c)
    pbar(c, 760, "24K", .999, clamp(.5 + x.k(x.ws("matlab"), .2)), GOLD, T)
    for i in range(14):   # pure gold atoms, all the same colour
        a = i * 2 * math.pi / 14 + T * .4
        c.arc(540 + 170 * math.cos(a), 1000 + 110 * math.sin(a), 22, 0, 2 * math.pi); c.set_source_rgba(*GOLD, 1); c.fill()
    text(c, "Au", 540, 1020, 64, GOLD, 1, "anton")
    pill(c, "KOI DOOSRA METAL NAHI", 540, 1180, x.k(x.ws("doosra"), .1), PAPER, INK, 30, 12)


def b2(x):
    c, T = x.c, x.T
    card(c)
    kh = x.k(x.ws("dabaav"), .12)
    bangle(c, 360, 880, 150, .9 * eout(kh), "24K", 1)
    fist(c, 120 + 40 * eout(kh), 880, clamp(.3 + kh))
    kr = x.k(x.ws("Ring"), .15)
    # a ring that flattens between two fingers
    c.save(); c.translate(760, 900); c.scale(1 + .5 * eout(kr), 1 - .6 * eout(kr))
    c.set_line_width(20); c.set_source_rgba(*GOLD, 1); c.arc(0, 0, 70, 0, 2 * math.pi); c.stroke(); c.restore()
    for side in (-1, 1):
        rr(c, 720, 900 + side * (150 - 50 * eout(kr)) - 30, 80, 60, 30); c.set_source_rgba(.9, .72, .55, clamp(.3 + kr)); c.fill()
    stamp(c, "MUD GAYA", 360, 1150, x.k(x.ws("mud"), .1), DN, 48)
    stamp(c, "CHAPTI", 760, 1150, kr, DN, 48)


def b3(x):
    c, T = x.c, x.T
    card(c)
    # a melting pot: gold with a little copper and silver dropping in
    c.move_to(400, 700); c.line_to(680, 700); c.line_to(640, 860); c.line_to(440, 860); c.close_path(); c.set_source_rgba(.3, .3, .34, 1); c.fill()
    c.rectangle(415, 720, 250, 60); c.set_source_rgba(*GOLD, .95); c.fill()
    for i, col in enumerate((COPPER, SILVER, COPPER)):
        u = (T * .9 + i / 3) % 1
        c.arc(480 + i * 60, 600 + 120 * u, 16, 0, 2 * math.pi); c.set_source_rgba(*col, 1 - u * .6); c.fill()
    pbar(c, 960, "22K", .916, clamp(.25 + x.k(x.ws("22"), .2)), (0.95, 0.75, 0.3), T)
    pbar(c, 1090, "18K", .75, clamp(.2 + x.k(x.ws("18"), .2)), (0.90, 0.62, 0.35), T)
    pill(c, "+ COPPER + SILVER", 540, 1190, x.k(x.ws("copper"), .1), COPPER, INK, 28, 12)


def b4(x):
    c, T = x.c, x.T
    card(c)
    kh = x.k(x.ws("jhatka"), .12)
    bangle(c, 360, 860, 130, 0, "22K", 1, (0.95, 0.75, 0.3), stone=8 * math.sin(T * 3) * 0)
    fist(c, 150 + 40 * eout(kh), 860, clamp(.3 + kh))
    stamp(c, "TIKA RAHA", 360, 1100, x.k(x.ws("jhel"), .1), UP, 46)
    # strength meter
    text(c, "MAZBOOTI", 760, 720, 34, WHITE, 1, "anton")
    v = .25 + .65 * eout(clamp(x.f * 1.6))
    rr(c, 720, 760, 80, 380, 20); c.set_source_rgba(1, 1, 1, .12); c.fill()
    rr(c, 720, 760 + 380 * (1 - v), 80, 380 * v, 20); c.set_source_rgba(*TEAL, .95); c.fill()
    # sona meter, a little lower
    text(c, "SONA", 880, 720, 30, GOLD, 1, "anton")
    rr(c, 860, 760, 40, 380, 14); c.set_source_rgba(1, 1, 1, .12); c.fill()
    w = .999 - .083 * eout(clamp(x.f * 1.6))
    rr(c, 860, 760 + 380 * (1 - w), 40, 380 * w, 14); c.set_source_rgba(*GOLD, .95); c.fill()


def b5(x):
    c, T = x.c, x.T
    card(c)
    k1 = clamp(.4 + x.k(0, .1)); k2 = x.k(x.ws("jewellery"), .1)
    rr(c, 150, 660, 370, 360, 20); c.set_source_rgba(.12, .13, .18, k1); c.fill()
    text(c, "24K", 335, 730, 56, GOLD, k1, "anton")
    bar_gold(c, 335, 830, 1.4, k1)
    c.save(); c.translate(335, 940); c.scale(1, .35); c.arc(0, 0, 60, 0, 2 * math.pi); c.set_source_rgba(*GOLD, k1); c.fill(); c.restore()
    text(c, "SIKKE, BISCUIT", 335, 1000, 30, WHITE, k1, "anton")
    rr(c, 560, 660, 370, 360, 20); c.set_source_rgba(.12, .13, .18, k2); c.fill()
    text(c, "22K / 18K", 745, 730, 52, (0.95, 0.75, 0.3), k2, "anton")
    if k2 > 0:
        c.set_line_width(18); c.set_source_rgba(.95, .75, .3, k2); c.arc(745, 870, 70 + 4 * math.sin(T * 3), 0, 2 * math.pi); c.stroke()
    text(c, "JEWELLERY", 745, 1000, 30, WHITE, k2, "anton")
    pill(c, "DAAM = SONE KI MATRA", 540, 1150, x.k(x.ws("Bechte"), .1), SAFF, INK, 32, 12)


def b6(x):
    c, T = x.c, x.T
    card(c)
    bangle(c, 360, 830, 110, .5, "24K", 1)
    bangle(c, 720, 830, 110, 0, "22K", 1, (0.95, 0.75, 0.3))
    save_box(c, clamp(.2 + x.k(x.ws("Save"), .1)), 1110)


EP = {"voice": {"hi": "k24_hi"}, "cap": CAP, "icons": False, "tempo": {"hi": 1.05}, "gap": 0.22,
      "hook": {"hi": ["24 CARAT JEWELLERY SABSE ACHHI?", "NAHI: SABSE KAMZOR"]},
      "foot": {"hi": "BIS grades: 22K = 916, 18K = 750. Sirf education ke liye, financial advice nahi."},
      "glow": {"hi": ((1.0, 0.56, 0.16), (0.85, 0.45, 0.25))}, "music": "m02_lofi_focus.mp3",
      "layout": ["gold"] * 7, "beats": [b0, b1, b2, b3, b4, b5, b6], "alive": True}

"""XAU English: 1 tola is not 10 grams, it's 11.66 (remake of @goldgalleryslalah Ddgv0QSIozG, 323,509 shares / 288,327
likes, 9.67M views, Hindi shopkeeper to camera, the proven xauhi winner tola_hi told for Dubai buyers). Same structure:
the belief (1 tola = 10 g), the truth (11.66 g), the rate quoted 3 ways, the gap, ask the shop. Our own look (not
tola_hi's balance scale): two digital scales on a souk blue stage, the Dubai 10 tola bar (116.64 g) as the local proof,
a receipt with 2 checks. Fact checked: tola = 11.6638 g; the 10 tola (TT) bar = 116.64 g. Example rate only
(400 dirhams a gram), no live price. Brian calm."""
import math
import cairocffi as cairo
from split import text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import save_box
from split_eps.hikit import bar_gold
from arena import stamp
from split_eps.scripts0102 import TOLAEN

CAP = {"en": TOLAEN["cap"]}
BLUE = (0.25, 0.55, 1.0)
DEEP = (0.06, 0.09, 0.18)
CREAM = (0.96, 0.93, 0.84)


def card(c, y0=560, y1=1260):
    rr(c, 110, y0, 840, y1 - y0, 24); c.set_source_rgba(*DEEP, .92); c.fill_preserve(); c.set_source_rgba(*BLUE, .4); c.set_line_width(2.5); c.stroke()


def dscale(c, x, y, reading, k=1.0, col=BLUE, w=300):
    """a flat digital scale (y = top of the platform) with a live blue readout"""
    if k <= 0: return
    c.save(); c.translate(x, y); s = eob(k); c.scale(s, s)
    rr(c, -w / 2, 0, w, 26, 8); c.set_source_rgba(.85, .86, .9, 1); c.fill()
    rr(c, -w / 2 + 10, 26, w - 20, 90, 14); c.set_source_rgba(.18, .19, .24, 1); c.fill()
    rr(c, -110, 44, 220, 56, 8); c.set_source_rgba(.03, .05, .1, 1); c.fill()
    text(c, reading, 0, 88, 40, col, 1, "anton")
    c.restore()


def tola_weight(c, x, y, k=1.0, s=1.0):
    """a shiny 1 TOLA block standing on y"""
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(s * eob(k), s * eob(k))
    rr(c, -70, -100, 140, 100, 16)
    g = cairo.LinearGradient(-70, -100, 70, 0); g.add_color_stop_rgba(0, 1, .88, .45, 1); g.add_color_stop_rgba(1, .75, .5, .1, 1)
    c.set_source(g); c.fill()
    text(c, "1 TOLA", 0, -38, 34, INK, 1, "anton"); c.restore()


def coins(c, x, y, n, T):
    """a stack of n (float) 1 gram coins on y"""
    for i in range(int(n + .999)):
        kk = clamp(n - i)
        yy = y - 10 - i * 12 - 70 * (1 - eout(kk))
        c.save(); c.translate(x + 6 * math.sin(i * 1.7), yy); c.scale(1, .32)
        c.arc(0, 0, 46, 0, 2 * math.pi); c.set_source_rgba(*GOLD, kk); c.fill_preserve()
        c.set_source_rgba(.6, .4, .05, kk); c.set_line_width(6); c.stroke(); c.restore()


def big_bar(c, x, y, s, shine, k=1.0, label="10 TOLA"):
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(s * eob(k), s * eob(k))
    rr(c, -120, -60, 240, 120, 14)
    g = cairo.LinearGradient(-120, -60, 120, 60); g.add_color_stop_rgba(0, 1, .9, .5, 1); g.add_color_stop_rgba(.5, .95, .72, .2, 1); g.add_color_stop_rgba(1, .7, .46, .08, 1)
    c.set_source(g); c.fill()
    rr(c, -100, -44, 200, 88, 10); c.set_source_rgba(.6, .4, .05, .5); c.set_line_width(3); c.stroke()
    text(c, label, 0, -6, 40, INK, 1, "anton"); text(c, "999.9", 0, 30, 24, INK, .8, "bold")
    sx = -140 + 280 * (shine % 1)
    c.move_to(sx, -60); c.line_to(sx + 24, -60); c.line_to(sx + 54, 60); c.line_to(sx + 30, 60); c.close_path()
    c.set_source_rgba(1, 1, 1, .3); c.fill()
    c.restore()


def b0(x):
    c, T = x.c, x.T
    card(c)
    kt = x.k(x.ws("11.66"), .3)
    v = 10 + 1.66 * eout(kt)
    tola_weight(c, 540, 860, 1, 1.5 + .03 * math.sin(T * 3))
    dscale(c, 540, 862, f"{v:.2f} g", 1, GOLD if kt > .5 else BLUE, 420)
    stamp(c, "NOT 10 GRAMS", 540, 640, clamp(.3 + x.k(x.ws("not"), .1)), DN, 56)
    pill(c, "1 TOLA = 11.66 g", 540, 1120, kt, GOLD, INK, 40, 16)


def b1(x):
    c, T = x.c, x.T
    card(c)
    tola_weight(c, 300, 930, 1, 1.1)
    dscale(c, 300, 932, "11.66 g", 1, BLUE, 300)
    n = 10 * clamp(.1 + x.f * 1.8)
    coins(c, 740, 930, n, T)
    ke = x.k(x.ws("1.66"), .15)
    if ke > 0: bar_gold(c, 800, 900 - 180 * (1 - eout(ke)), .55, min(1, ke * 2))
    dscale(c, 740, 932, f"{min(10, n) + 1.66 * eout(ke):.2f} g", 1, UP if ke > .9 else BLUE, 300)
    pill(c, "+ 1.66 g", 740, 680, ke, GOLD, INK, 34, 14)
    stamp(c, "BALANCED", 540, 1170, clamp((ke - .9) * 10), UP, 50)


def b2(x):
    c, T = x.c, x.T
    card(c)
    kb = x.k(x.ws("10", 0), .12)
    big_bar(c, 540, 780, 1.6, T * .4, clamp(.3 + kb))
    kw = x.k(x.ws("116.64"), .35)
    dscale(c, 540, 900, f"{116.64 * eout(kw):.2f} g" if kw > 0 else "0.00 g", 1, GOLD if kw > .9 else BLUE, 460)
    kn = x.k(x.ws("100"), .1)
    if kn > 0:
        text(c, "100 g", 540, 1130, 64, MUTED, kn, "anton")
        c.set_source_rgba(*DN, kn); c.set_line_width(9); c.move_to(440, 1110); c.line_to(440 + 200 * eout(kn), 1095); c.stroke()
    pill(c, "DUBAI 10 TOLA BAR", 540, 620, clamp(.3 + kb), BLUE, WHITE, 32, 14, False)


def tag(c, x, y, s, k, col, T, i):
    if k <= 0: return
    sw = .06 * math.sin(T * 2.5 + i)
    c.save(); c.translate(x, y); c.rotate(sw); c.scale(eob(k), eob(k))
    c.set_source_rgba(*WHITE, .6); c.set_line_width(3); c.move_to(0, -120); c.line_to(0, -60); c.stroke()
    rr(c, -120, -60, 240, 130, 18); c.set_source_rgba(*col, 1); c.fill()
    c.arc(0, -40, 9, 0, 2 * math.pi); c.set_source_rgba(*DEEP, 1); c.fill()
    text(c, "PRICE PER", 0, -2, 24, INK, .8, "bold"); text(c, s, 0, 48, 46, INK, 1, "anton")
    c.restore()


def b3(x):
    c, T = x.c, x.T
    card(c)
    for i, (s, w) in enumerate((("GRAM", "gram"), ("10 GRAMS", "grams"), ("TOLA", "tola"))):
        k = clamp(.4 + x.k(x.ws(w), .12)) if i == 0 else x.k(x.ws(w), .12)
        tag(c, 250 + i * 290, 800, s, k, CREAM if i < 2 else GOLD, T, i)
    ke = x.k(x.ws("400"), .2)
    if ke > 0:
        rr(c, 190, 1000, 700, 150, 24); c.set_source_rgba(.03, .05, .1, ke); c.fill_preserve(); c.set_source_rgba(*BLUE, ke); c.set_line_width(3); c.stroke()
        text(c, "EXAMPLE RATE", 540, 1045, 26, MUTED, ke, "bold")
        text(c, f"{int(400 * eout(ke))} AED / GRAM", 540, 1120, 58, GOLD, ke, "anton")


def b4(x):
    c, T = x.c, x.T
    card(c)
    text(c, "SAME GOLD, EXAMPLE RATE 400 AED A GRAM", 540, 640, 28, MUTED, 1, "bold")
    rows = [("1 GRAM", 400, None), ("10 GRAMS", 4000, "4,000"), ("1 TOLA", 4665, "4,665")]
    base = 1150
    for i, (lab, v, w) in enumerate(rows):
        k = 1.0 if i == 0 else x.k(x.ws(w), .2)
        bx = 260 + i * 280; h = 380 * (v / 4665) * eout(k)
        rr(c, bx - 95, base - max(10, h), 190, max(10, h), 14)
        c.set_source_rgba(*((.55, .58, .7) if i == 0 else (CREAM if i == 1 else GOLD)), .95 if k > 0 else .25); c.fill()
        if k > 0: text(c, f"{int(v * eout(k)):,}", bx, base - max(10, h) - 18, 44, WHITE, 1, "anton")
        text(c, lab, bx, base + 46, 30, WHITE, 1, "anton")
    kg = x.k(x.ws("665"), .2)
    if kg > 0:
        y0, y1 = base - 380 * 4000 / 4665, base - 380
        c.set_source_rgba(*DN, kg); c.set_line_width(6); c.move_to(700, y0); c.line_to(700, y0 + (y1 - y0) * eout(kg)); c.stroke()
        pill(c, f"GAP {int(665 * eout(kg))} AED", 330, 720, kg, DN, WHITE, 34, 14)


def b5(x):
    c, T = x.c, x.T
    card(c)
    dy = 40 * (1 - eout(clamp(.3 + x.k(0, .1))))
    c.save(); c.translate(540, 900 + dy); c.rotate(-.02)
    rr(c, -330, -300, 660, 600, 16); c.set_source_rgba(*CREAM, 1); c.fill()
    for i in range(18):   # torn bottom edge
        c.move_to(-330 + i * 36.6, 300); c.line_to(-330 + i * 36.6 + 18, 318); c.line_to(-330 + (i + 1) * 36.6, 300)
    c.fill()
    text(c, "GOLD RECEIPT", 0, -230, 44, INK, 1, "anton")
    c.set_source_rgba(.3, .3, .35, .5); c.set_line_width(2); c.move_to(-280, -200); c.line_to(280, -200); c.stroke()
    rows = [("RATE PER GRAM, 10 g OR TOLA?", "rate"), ("WEIGHT IN GRAMS: 11.66 g", "receipt")]
    for i, (s, w) in enumerate(rows):
        k = x.k(x.ws(w), .12); y = -110 + i * 150
        c.arc(-240, y, 30, 0, 2 * math.pi); c.set_source_rgba(*(UP if k > 0 else (.7, .7, .72)), 1); c.fill()
        if k > 0:
            c.set_source_rgba(*INK, 1); c.set_line_width(7)
            c.move_to(-254, y); c.line_to(-244, y + 12 * eout(k)); c.line_to(-224, y - 12 * eout(k)); c.stroke()
        text(c, s, -190, y + 12, 34, INK, clamp(.3 + k), "anton", "l", maxw=480)
    text(c, "ASK BEFORE YOU PAY", 0, 230, 34, DN, clamp(.3 + x.k(x.ws("pay"), .1)), "anton")
    c.restore()
    px = 540 + 260 * math.sin(T * 1.6)   # a pen moving over the receipt
    c.set_source_rgba(*BLUE, 1); c.set_line_width(10); c.set_line_cap(1); c.move_to(px, 1120); c.line_to(px + 50, 1060); c.stroke()


def b6(x):
    c, T = x.c, x.T
    card(c)
    big_bar(c, 540, 1080, 1.3, T * .4, 1, "116.64 g")
    pill(c, "1 TOLA = 11.66 g", 540, 1210, 1, BLUE, WHITE, 30, 12, False)
    save_box(c, clamp(.25 + x.k(x.ws("Save"), .1)), 760)


EP = {"voice": {"en": "tolaen_en"}, "cap": CAP, "icons": False, "tempo": {"en": 1.08}, "gap": 0.22,
      "hook": {"en": ["1 TOLA = 10 GRAMS?", "NO: 11.66 GRAMS"]},
      "foot": {"en": "1 tola = 11.6638 g. Example rate, not a live price. Education only, not financial advice."},
      "glow": {"en": ((0.95, 0.7, 0.2), (0.25, 0.55, 1.0))}, "music": "m05_ambient_piano.mp3",
      "layout": ["gold"] * 7, "beats": [b0, b1, b2, b3, b4, b5, b6], "alive": True}

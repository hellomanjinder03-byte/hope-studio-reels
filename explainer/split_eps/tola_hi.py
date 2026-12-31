"""XAU HINDI: 1 tola mein 10 gram nahi, 11.66 gram (remake of @goldgalleryslalah Ddgv0QSIozG, 323,509 shares / 288,327
likes, 9.67M views, 84 s shopkeeper to camera). Same structure: 'if you think 1 tola is 10 gram, watch this'; people
are told 1 tola = 10 g, it is not, 1 tola = 11.664 g; the market quotes per 1 g, per 10 g or per tola, so the 10 g rate
must be lower than the tola rate; mixing them up confuses customers; ask the shop which weight the rate is for. Ours:
no talking head, a balance scale with a 1 TOLA weight against ten 1 g coins that only balances when 1.66 g more drops
in, then the same example rate three ways with the gap counted up, then a 3 line check. Fact checked: the Indian tola
= 180 grains troy = 11.6638 g. Example rate only (10,000 a gram), no live price. Bunty voice, saffron and teal look."""
import math
from split import text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.hikit import SAFF, TEAL, CARD, PAPER, header, bar_gold, fmt
from split_eps.kit import save_box
from split_eps.kit30 import counter, guy, plan_row
from arena import stamp, bubble
from split_eps.scripts31 import TOLA

CAP = {"hi": TOLA["cap"]}


def card(c, y0=560, y1=1260):
    rr(c, 110, y0, 840, y1 - y0, 24); c.set_source_rgba(*CARD, .92); c.fill_preserve(); c.set_source_rgba(*SAFF, .35); c.set_line_width(2.5); c.stroke()


def scale(c, cx, cy, tilt, coins, extra, T, label_k=1.0):
    """balance: left pan holds the 1 TOLA weight, right pan holds `coins` (0..10) 1 g coins and an `extra` piece (0..1)"""
    c.set_source_rgba(*WHITE, .9); c.set_line_width(10); c.set_line_cap(1)
    c.move_to(cx, cy); c.line_to(cx, cy + 330); c.stroke()
    rr(c, cx - 90, cy + 320, 180, 24, 10); c.fill()
    c.save(); c.translate(cx, cy); c.rotate(tilt)
    c.set_source_rgba(*GOLD, 1); c.set_line_width(10); c.move_to(-260, 0); c.line_to(260, 0); c.stroke()
    c.arc(0, 0, 16, 0, 2 * math.pi); c.fill()
    ends = [(-260 * math.cos(0), 0), (260, 0)]
    c.restore()
    for side in (-1, 1):
        ex = cx + side * 260 * math.cos(tilt); ey = cy + side * 260 * math.sin(tilt)
        c.set_source_rgba(*WHITE, .6); c.set_line_width(3)
        c.move_to(ex, ey); c.line_to(ex - 90, ey + 140); c.move_to(ex, ey); c.line_to(ex + 90, ey + 140); c.stroke()
        c.save(); c.translate(ex, ey + 140); c.scale(1, .3); c.arc(0, 0, 100, 0, math.pi); c.restore()
        c.set_source_rgba(.75, .75, .8, 1); c.fill()
        if side < 0:   # the tola weight
            rr(c, ex - 60, ey + 50, 120, 90, 16); c.set_source_rgba(*SAFF, 1); c.fill()
            text(c, "1 TOLA", ex, ey + 108, 32, INK, 1, "anton")
        else:
            for i in range(int(coins + .999)):
                kk = clamp(coins - i)
                yy = ey + 128 - i * 11 - 60 * (1 - eout(kk))
                c.save(); c.translate(ex - 30 + (i % 2) * 14, yy); c.scale(1, .35)
                c.arc(0, 0, 40, 0, 2 * math.pi); c.set_source_rgba(*GOLD, kk); c.fill_preserve()
                c.set_source_rgba(.6, .4, .05, kk); c.set_line_width(5); c.stroke(); c.restore()
            if extra > 0:
                bar_gold(c, ex + 55, ey + 120 - 80 * (1 - eout(extra)), .45, min(1, extra * 2))
    return cx + 260 * math.cos(tilt), cy + 260 * math.sin(tilt)


def b0(x):
    c, T = x.c, x.T
    card(c)
    scale(c, 540, 760, -.18 + .02 * math.sin(T * 3), 10, 0, T)
    pill(c, "10 x 1 GRAM", 800, 700, 1, GOLD, INK, 26, 12)
    v = 10 + 1.664 * eout(clamp(x.k(x.ws("Nahi"), .4)))
    counter(c, f"1 TOLA = {v:.2f} GRAM", 540, 1205, 56, GOLD if v > 10.5 else WHITE, 1)
    stamp(c, "10 GRAM NAHI", 300, 700, x.k(x.ws("Nahi"), .1), DN, 46)


def b1(x):
    c, T = x.c, x.T
    card(c)
    coins = 10 * clamp(.15 + x.f * 1.6)
    ke = x.k(x.ws("1.66"), .15)
    tilt = -.18 * (1 - eout(ke)) + .015 * math.sin(T * 3)
    scale(c, 540, 760, tilt, coins, ke, T)
    counter(c, f"{min(10, int(coins))} GRAM", 800, 680, 44, WHITE, 1)
    pill(c, "+ 1.66 GRAM", 790, 1100, ke, SAFF, INK, 30, 12)
    stamp(c, "BALANCE", 540, 1215, clamp((x.f - x.ws("1.66")) * 3 - .3), UP, 50)


def b2(x):
    c, T = x.c, x.T
    card(c)
    header(c, "RATE KIS WEIGHT KA?", clamp(.4 + x.k(0, .1)), T, SAFF, 650)
    tags = [("PER 1 GRAM", "1"), ("PER 10 GRAM", "10"), ("PER 1 TOLA", "tole")]
    for i, (s, w) in enumerate(tags):
        k = clamp(.4 + x.k(x.ws(w), .12)) if i == 0 else x.k(x.ws(w), .12)
        if k <= 0: continue
        y = 790 + i * 140; sw = 8 * math.sin(T * 3 + i)
        c.save(); c.translate(540 + sw, y); c.scale(eob(k), eob(k))
        rr(c, -260, -50, 520, 100, 50); c.set_source_rgba(*(PAPER if i < 2 else SAFF), .97); c.fill()
        c.arc(-215, 0, 14, 0, 2 * math.pi); c.set_source_rgba(*CARD, 1); c.fill()
        text(c, s, 20, 18, 46, INK, 1, "anton"); c.restore()


def b3(x):
    c, T = x.c, x.T
    card(c)
    text(c, "EXAMPLE RATE", 540, 650, 34, MUTED, 1, "anton")
    rows = [("1 GRAM", 10000, "10,000"), ("10 GRAM", 100000, "lakh"), ("1 TOLA", 116640, "1,16,640")]
    base = 1150
    for i, (lab, v, w) in enumerate(rows):
        k = clamp(.4 + x.k(x.ws(w), .2)) if i == 0 else x.k(x.ws(w), .2)
        bx = 250 + i * 290; h = 360 * (v / 116640) * eout(k)
        rr(c, bx - 95, base - max(8, h), 190, max(8, h), 14); c.set_source_rgba(*((.6, .6, .65) if i == 0 else (PAPER if i == 1 else SAFF)), .95 if k > 0 else .3); c.fill()
        if k > 0: text(c, fmt(v * eout(k)), bx, base - max(8, h) - 18, 40, WHITE, 1, "anton")
        text(c, lab, bx, base + 46, 32, WHITE, 1, "anton")
    kf = x.k(x.ws("Farak"), .15)
    if kf > 0:
        y0, y1 = base - 360 * 100000 / 116640, base - 360
        c.set_source_rgba(*DN, kf); c.set_line_width(5); c.move_to(720, y0); c.line_to(720, y1); c.stroke()
        pill(c, f"FARAK {fmt(16640 * eout(kf))}", 450, 700, kf, DN, WHITE, 32, 12)


def b4(x):
    c, T = x.c, x.T
    card(c)
    guy(c, 300, 1010, SAFF, 1, .75, T, arms=.4)
    rr(c, 160, 940, 760, 120, 12); c.set_source_rgba(.45, .30, .15, 1); c.fill()   # shop counter in front of him
    bubble(c, "10 GRAM = 1 TOLA", 360, 720, clamp(.4 + x.k(0, .1)), PAPER, INK, 34)
    stamp(c, "GALAT", 420, 830, x.k(x.ws("confusion"), .12), DN, 70)
    guy(c, 760, 1220, TEAL, 1, .7, T, sad=x.k(x.ws("ghaata"), .1) > 0)
    kg = x.k(x.ws("ghaata"), .15)
    for i in range(5):   # coins falling out of the customer's pocket
        kk = clamp(kg * 5 - i)
        if kk <= 0: continue
        c.arc(800 + 18 * math.sin(i * 2), 1090 + 120 * ((T * .9 + i * .2) % 1), 12, 0, 2 * math.pi); c.set_source_rgba(*GOLD, kk); c.fill()
    pill(c, "GHAATA", 760, 960, kg, DN, WHITE, 28, 12)


def b5(x):
    c, T = x.c, x.T
    card(c)
    pill(c, "BILL SE PEHLE POOCHHO", 540, 650, clamp(.4 + x.k(0, .1)), SAFF, INK, 32, 14)
    rows = [("RATE PER GRAM, 10 GRAM YA TOLA?", "rate"), ("WEIGHT GRAM MEIN LIKHWAO", "weight")]
    for i, (s, w) in enumerate(rows):
        kw = x.k(x.ws(w), .1)
        plan_row(c, i, s, clamp(.4 + kw) if i == 0 else kw, x.k(x.ws(w), .3) * clamp(x.f * 3 - .5 - i), 790, 140, 780, 150, SAFF)
    px = 300 + 300 * math.sin(T * 2)
    c.set_source_rgba(*WHITE, .8); c.set_line_width(6); c.arc(px, 1150, 34, 0, 2 * math.pi); c.stroke()
    c.move_to(px + 24, 1174); c.line_to(px + 60, 1206); c.stroke()


def b6(x):
    c, T = x.c, x.T
    card(c)
    scale(c, 540, 900, .012 * math.sin(T * 3), 10, 1, T)
    pill(c, "1 TOLA = 11.66 GRAM", 540, 1215, 1, GOLD, INK, 30, 12)
    save_box(c, clamp(.2 + x.k(x.ws("Save"), .1)), 700)


EP = {"voice": {"hi": "tola_hi"}, "cap": CAP, "icons": False, "tempo": {"hi": 1.05}, "gap": 0.22,
      "hook": {"hi": ["1 TOLA = 10 GRAM?", "NAHI: 11.66 GRAM"]},
      "foot": {"hi": "1 tola = 11.6638 gram. Example rate, live rate nahi. Sirf education ke liye, financial advice nahi."},
      "glow": {"hi": ((1.0, 0.56, 0.16), (0.16, 0.78, 0.74))}, "music": "m02_lofi_focus.mp3",
      "layout": ["gold"] * 7, "beats": [b0, b1, b2, b3, b4, b5, b6], "alive": True}

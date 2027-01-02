"""XAU HINDI: purana sona exchange karna tax free nahi (remake of @roshnideshmukhh DemjwWmxWA8, 90,793 shares, 2.54M
views, English talking head; same story as @diya.bafnaa DclmncKNHX8, 73,056 shares, Hindi skit). Same structure: never
exchange without knowing this; old gold bought cheap, sold high = capital gain, 12.5% tax, GST on the new piece too;
instead remaking (melt your own gold, no sale, no capital gains, only making charge GST); keep the bill; inherited gold
with no bill = 1 April 2001 value as cost. LEARNINGS 2 Jan: then vs now family price + correction + rupee cost. Ours:
Mummy's 2006 haar (about Rs 8,400 per 10 g that year) vs an example rate of 14,000 a gram today; gain 1,31,600; 12.5%
plus 4% cess = about 17,100. Fact checked: LTCG on gold held over 24 months 12.5% without indexation (Finance Act 2024,
2026 rules pages). Bunty voice, saffron and teal look, furnace scene."""
import math
from split import text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.hikit import SAFF, TEAL, CARD, PAPER, fmt, bar_gold, money_bar
from split_eps.kit import save_box
from arena import stamp
from split_eps.scripts0102 import EXCH

CAP = {"hi": EXCH["cap"]}


def card(c, y0=560, y1=1260):
    rr(c, 110, y0, 840, y1 - y0, 24); c.set_source_rgba(*CARD, .92); c.fill_preserve(); c.set_source_rgba(*SAFF, .35); c.set_line_width(2.5); c.stroke()


def haar(c, x, y, s, k=1.0, T=0, melt=0.0):
    """a necklace: a curve of gold beads with a pendant; melt 0..1 drips it into a blob"""
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(s * eob(k), s * eob(k))
    n = 15
    for i in range(n):
        u = i / (n - 1); a = math.pi * (.1 + .8 * u)
        bx = 150 * math.cos(a); by = 110 * math.sin(a) * (1 - melt) + 120 * melt * (1 - abs(u - .5) * 2)
        r = 14 * (1 - .5 * melt)
        c.arc(bx * (1 - .7 * melt), by, r, 0, 2 * math.pi); c.set_source_rgba(*GOLD, 1); c.fill()
    if melt < .8:
        c.save(); c.translate(0, 130 * (1 - melt) + 120 * melt); c.rotate(.1 * math.sin(T * 2))
        c.move_to(0, -10); c.line_to(32, 30); c.line_to(0, 74); c.line_to(-32, 30); c.close_path()
        c.set_source_rgba(1, .82, .35, 1 - melt); c.fill()
        c.arc(0, 30, 11, 0, 2 * math.pi); c.set_source_rgba(.85, .15, .2, 1 - melt); c.fill(); c.restore()
    c.restore()


def b0(x):
    c, T = x.c, x.T
    card(c)
    haar(c, 540, 740, 1.6, 1, T)
    ke = clamp(.3 + x.k(x.ws("exchange"), .15))
    pill(c, "PURANA SONA  >  NAYA GEHNA", 540, 1060, ke, SAFF, INK, 34, 14)
    stamp(c, "TAX FREE? NAHI", 540, 1180, x.k(x.ws("nahi"), .1), DN, 56)


def b1(x):
    c, T = x.c, x.T
    card(c)
    k1 = clamp(.4 + x.k(x.ws("2006"), .15)); k2 = x.k(x.ws("1,40,000"), .3)
    haar(c, 300, 660, .7, 1, T); haar(c, 760, 660, .7, clamp(.3 + k2), T)
    text(c, "2006", 300, 860, 44, MUTED, 1, "anton"); text(c, "AAJ (EXAMPLE)", 760, 860, 38, MUTED, 1, "anton")
    base = 1180
    money_bar(c, 300, base, 160, 40, (.6, .6, .66), "10 GRAM", 8400 * eout(k1), k1)
    money_bar(c, 760, base, 160, 260, SAFF, "10 GRAM", 140000 * eout(k2), k2)


def b2(x):
    c, T = x.c, x.T
    card(c)
    ks = x.k(x.ws("sale"), .12); kg = x.k(x.ws("1,31,600"), .35)
    haar(c, 300, 700, .8, 1, T)
    # arrow from the haar to the shop
    c.set_source_rgba(*WHITE, .8); c.set_line_width(8); c.move_to(450, 760); c.line_to(600 + 30 * math.sin(T * 4), 760); c.stroke()
    rr(c, 630, 640, 240, 200, 18); c.set_source_rgba(.45, .3, .15, 1); c.fill()
    text(c, "JEWELLER", 750, 750, 34, WHITE, 1, "anton")
    stamp(c, "SALE", 540, 900, ks, DN, 70)
    if kg > 0:
        rr(c, 200, 1000, 680, 190, 24); c.set_source_rgba(.03, .04, .07, kg); c.fill_preserve(); c.set_source_rgba(*SAFF, kg); c.set_line_width(3); c.stroke()
        text(c, "MUNAFA = CAPITAL GAIN", 540, 1055, 30, MUTED, kg, "bold")
        text(c, "Rs " + fmt(131600 * eout(kg)), 540, 1150, 76, SAFF, kg, "anton")


def b3(x):
    c, T = x.c, x.T
    card(c)
    kt = clamp(.3 + x.k(x.ws("12.5%"), .2)); kr = x.k(x.ws("17,000"), .3); kg = x.k(x.ws("GST"), .15)
    # a pie: the gain with a 12.5% slice cut out
    cx, cy, r = 360, 820, 160
    c.move_to(cx, cy); c.arc(cx, cy, r, 0, 2 * math.pi); c.set_source_rgba(*SAFF, .9); c.fill()
    a0 = -math.pi / 2; a1 = a0 + 2 * math.pi * .125 * eout(kt)
    off = 30 * eout(kt); mx = math.cos((a0 + a1) / 2) * off; my = math.sin((a0 + a1) / 2) * off
    c.move_to(cx + mx, cy + my); c.arc(cx + mx, cy + my, r, a0, a1); c.close_path(); c.set_source_rgba(*DN, 1); c.fill()
    text(c, "12.5%", 650, 780, 80, DN, kt, "anton")
    text(c, "TAX + CESS", 650, 840, 32, MUTED, kt, "bold")
    text(c, "Rs " + fmt(17000 * eout(kr)), 650, 940, 64, WHITE, kr, "anton")
    for i in range(6):   # coins leaving the pie
        kk = clamp(kr * 6 - i)
        if kk <= 0: continue
        yy = 1000 + 150 * ((T * .8 + i * .17) % 1)
        c.arc(300 + 40 * i, yy, 14, 0, 2 * math.pi); c.set_source_rgba(*GOLD, kk * .9); c.fill()
    pill(c, "+ NAYE GEHNE PE GST ALAG", 540, 1200, kg, DN, WHITE, 30, 12)


def b4(x):
    c, T = x.c, x.T
    card(c)
    km = x.k(x.ws("pighlaakar"), .4); kn = x.k(x.ws("design"), .3); kz = x.k(x.ws("nahi"), .15)
    pill(c, "REMAKING", 540, 620, clamp(.4 + x.k(0, .1)), TEAL, INK, 40, 16)
    # furnace
    rr(c, 390, 860, 300, 220, 30); c.set_source_rgba(.25, .25, .3, 1); c.fill()
    for i in range(5):
        fx = 430 + i * 55; fh = 40 + 20 * math.sin(T * 9 + i)
        c.move_to(fx - 18, 1080); c.line_to(fx, 1080 - fh); c.line_to(fx + 18, 1080); c.close_path()
        c.set_source_rgba(1, .5 + .1 * i, .1, .9); c.fill()
    if kn <= 0:
        haar(c, 540, 700 + 120 * eout(km), .8, 1, T, eout(km))
    else:   # a new design rises out: a bangle
        y = 900 - 200 * eout(kn)
        c.set_source_rgba(*GOLD, 1); c.set_line_width(22); c.save(); c.translate(540, y); c.scale(1, .55); c.arc(0, 0, 110, 0, 2 * math.pi); c.restore(); c.stroke()
        pill(c, "SONA AAPKA HI", 800, y, kn, GOLD, INK, 28, 12)
    text(c, "MELT", 540, 1000, 40, WHITE, 1, "anton")
    if kz > 0:
        rr(c, 160, 1120, 760, 110, 20); c.set_source_rgba(.03, .06, .06, kz); c.fill_preserve(); c.set_source_rgba(*TEAL, kz); c.set_line_width(3); c.stroke()
        text(c, "CAPITAL GAIN TAX 0, SIRF MAKING PE GST", 540, 1190, 36, TEAL, kz, "anton", maxw=720)


def b5(x):
    c, T = x.c, x.T
    card(c)
    dy = 40 * (1 - eout(clamp(.3 + x.k(0, .1))))
    c.save(); c.translate(540, 820 + dy); c.rotate(-.02)
    rr(c, -300, -200, 600, 380, 14); c.set_source_rgba(*PAPER, 1); c.fill()
    text(c, "PURANA BILL", 0, -130, 50, INK, 1, "anton")
    for i in range(4):
        c.rectangle(-240, -70 + i * 50, 480 - 90 * (i % 2), 12); c.set_source_rgba(.4, .4, .45, .55); c.fill()
    c.arc(200, 120, 44, 0, 2 * math.pi); c.set_source_rgba(*TEAL, .9); c.fill()
    text(c, "OK", 200, 136, 40, INK, 1, "anton")
    c.restore()
    kv = x.k(x.ws("Virasat"), .15)
    if kv > 0:
        rr(c, 160, 1070, 760, 150, 20); c.set_source_rgba(.03, .04, .07, kv); c.fill_preserve(); c.set_source_rgba(*SAFF, kv); c.set_line_width(3); c.stroke()
        text(c, "VIRASAT, BINA BILL:", 540, 1125, 32, MUTED, kv, "bold")
        text(c, "1 APRIL 2001 KI KEEMAT = COST", 540, 1190, 44, SAFF, kv, "anton", maxw=720)


def b6(x):
    c, T = x.c, x.T
    card(c)
    haar(c, 540, 1000, .9, 1, T)
    pill(c, "EXCHANGE SE PEHLE SOCHO", 540, 1220, 1, SAFF, INK, 30, 12)
    save_box(c, clamp(.25 + x.k(x.ws("Save"), .1)), 740)


EP = {"voice": {"hi": "exch_hi"}, "cap": CAP, "icons": False, "tempo": {"hi": 1.14}, "gap": 0.22,
      "hook": {"hi": ["PURANA SONA EXCHANGE = TAX FREE?", "NAHI: 12.5% TAX"]},
      "foot": {"hi": "Example rate. Tax niyam badal sakte hain, CA se poochho. Sirf education ke liye, financial advice nahi."},
      "glow": {"hi": ((1.0, 0.56, 0.16), (0.16, 0.78, 0.74))}, "music": "m07_indian_fusion.mp3",
      "layout": ["gold"] * 7, "beats": [b0, b1, b2, b3, b4, b5, b6], "alive": True}

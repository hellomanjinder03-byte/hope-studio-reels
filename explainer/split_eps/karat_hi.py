"""XAU HINDI: 22 carat har cheez ke liye mat kharido (remake of @roshnideshmukhh DeMiIiBN0CX, 114,828 shares / 95K
likes, 6.3M views, an Indian jeweller talking, English with Hindi flavour, 65 s). Same structure: the myth (22K = pure,
18K = low quality, half the story), 22K = 91.6% gold, 18K = 75% + copper, silver, zinc, the mix makes 18K harder (stones
stay, prongs don't bend, fewer scratches), 22K softer and heavier for traditional designs, verdict: bridal and gifts 22K,
daily wear, diamonds and modern 18K. Ours: two drawn rings on the dark Hindi stage, purity bars that fill live, a prong
test, a jeweller's scale. Added: the BIS hallmark numbers (916, 750) and the honest resale line (you are paid for the
gold content only). Investment is left out on purpose (coins and bars, not jewellery). Bunty voice (lesson)."""
import math
from split import text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.hikit import SAFF, TEAL, CARD, header
from split_eps.kit import save_box
from split_eps.scripts28 import KARAT

CAP = {"hi": KARAT["cap"]}
G22 = (1.0, 0.76, 0.18)        # deep yellow 22K
G18 = (0.93, 0.80, 0.52)       # paler 18K
COP, SIL, ZN = (0.80, 0.45, 0.25), (0.78, 0.80, 0.85), (0.55, 0.60, 0.66)
LX, RX = 300, 780


def ring(c, x, y, col, k=1.0, s=1.0, stone=False, prong_bend=0.0, drop=0.0, T=0):
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(s * eob(k), s * eob(k))
    c.save(); c.scale(1, .42); c.arc(0, 0, 110, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(*col, 1); c.set_line_width(26); c.stroke()
    c.save(); c.scale(1, .42); c.arc(0, -8, 98, math.pi * 1.1, math.pi * 1.9); c.restore()
    c.set_source_rgba(1, 1, 1, .35); c.set_line_width(5); c.stroke()
    if stone:   # setting on top: two prongs and a diamond
        for sgn in (-1, 1):
            bend = prong_bend * sgn * 26
            c.move_to(sgn * 22, -40); c.curve_to(sgn * 26, -70, sgn * 30 + bend, -90, sgn * 22 + bend * 1.6, -104)
            c.set_source_rgba(*col, 1); c.set_line_width(9); c.stroke()
        dy = 260 * ease(drop); rot = drop * 2.5
        c.save(); c.translate(0, -88 + dy); c.rotate(rot)
        c.move_to(-30, 0); c.line_to(0, -26); c.line_to(30, 0); c.line_to(0, 34); c.close_path()
        c.set_source_rgba(.8, .95, 1, 1); c.fill()
        c.move_to(-30, 0); c.line_to(30, 0); c.set_source_rgba(1, 1, 1, .8); c.set_line_width(2); c.stroke(); c.restore()
    c.restore()


def tag(c, s, x, y, k, col):
    pill(c, s, x, y, k, col, INK, 34, 16)


def b0(x):
    c = x.c; k = clamp(x.T * 2.5)
    ring(c, LX, 700, G22, k, 1, False, T=x.T); ring(c, RX, 700, G18, clamp(k - .2), 1, True, T=x.T)
    tag(c, "22 CARAT", LX, 860, k, G22); tag(c, "18 CARAT", RX, 860, clamp(k - .2), G18)
    ko = x.k(x.ws("Roz"), .15)
    pill(c, "HAR GEHNA?", LX, 960, k * (1 - ko * .5), (0.12, 0.13, 0.18), WHITE, 28, 12, False)
    pill(c, "ROZ PEHENNE KE LIYE", RX, 960, ko, TEAL, INK, 28, 12)
    if ko > 0:   # a soft glow behind the 18K ring
        c.arc(RX, 700, 150 + 8 * math.sin(x.T * 4), 0, 2 * math.pi); c.set_source_rgba(*TEAL, .12 * ko); c.fill()


def purity(c, x, pct, k, mix=0.0, label=""):
    top, bot, w = 560, 1150, 200; H = bot - top
    rr(c, x - w / 2, top, w, H, 18); c.set_source_rgba(.08, .09, .13, .95); c.fill_preserve()
    c.set_source_rgba(1, 1, 1, .25); c.set_line_width(3); c.stroke()
    g = H * pct / 100 * eout(k)
    rr(c, x - w / 2 + 8, bot - g, w - 16, g, 12); c.set_source_rgba(*(G22 if pct > 80 else G18), 1); c.fill()
    text(c, f"{pct * eout(k):.1f}%", x, bot - g / 2 + 20, 56, INK, clamp(k * 2), "anton")
    rest = H * (1 - pct / 100) - 8
    if mix > 0 and rest > 20:
        for i, (col, nm) in enumerate(((COP, "COPPER"), (SIL, "SILVER"), (ZN, "ZINC"))):
            kk = clamp(mix * 3 - i); hh = rest / 3
            if kk <= 0: continue
            y0 = top + 8 + i * hh
            rr(c, x - w / 2 + 8 + 40 * (1 - eout(kk)), y0, w - 16, hh - 4, 8); c.set_source_rgba(*col, kk); c.fill()
            text(c, nm, x, y0 + hh / 2 + 9, 22, INK, kk, "bold")
    text(c, label, x, top - 24, 40, WHITE, 1, "anton")


def b1(x):
    c = x.c; k1 = x.k(.02, .25); k2 = x.k(x.ws("18"), .25); km = x.k(x.ws("copper"), .25); kh = x.k(x.ws("Hallmark"), .2)
    purity(c, LX, 91.6, k1, 0, "22K"); purity(c, RX, 75.0, k2, km, "18K")
    for xx, s in ((LX, "22K916"), (RX, "18K750")):
        if kh > 0:   # hallmark stamp under each bar
            c.save(); c.translate(xx, 1215); c.rotate(-.05); c.scale(eob(kh), eob(kh))
            rr(c, -120, -36, 240, 72, 10); c.set_source_rgba(*SAFF, 1); c.set_line_width(5); c.stroke()
            text(c, s, 0, 18, 46, SAFF, 1, "anton"); c.restore()
    pill(c, "HALLMARK", 540, 1215, kh, SAFF, INK, 24, 10)


def rod(c, x, bend, col, k):
    """a thin rod standing up from a base, bending under a weight"""
    if k <= 0: return
    c.set_source_rgba(*col, k); c.set_line_width(26); c.set_line_cap(1)
    c.move_to(x, 1100); c.curve_to(x, 950, x + 140 * bend, 900, x + 220 * bend, 860 + 120 * bend); c.stroke()
    wx, wy = x + 220 * bend, 860 + 120 * bend - 50
    rr(c, wx - 55, wy - 50, 110, 80, 12); c.set_source_rgba(.4, .42, .5, k); c.fill()
    text(c, "5 kg", wx, wy + 4, 30, WHITE, k, "anton")
    rr(c, x - 90, 1100, 180, 34, 10); c.set_source_rgba(.25, .26, .32, k); c.fill()


def b2(x):
    c = x.c; kn = x.k(x.ws("naram"), .5); ks = x.k(x.ws("sakht"), .2)
    rod(c, LX, .9 * eout(kn) + .03 * math.sin(x.T * 3), G22, 1); rod(c, RX, .03 * math.sin(x.T * 3), G18, 1)
    tag(c, "SHUDDH SONA", LX, 640, 1, G22); tag(c, "18K MIX", RX, 640, 1, G18)
    pill(c, "NARAM: MUD GAYA", LX, 1200, kn, DN, WHITE, 28, 12)
    pill(c, "SAKHT: SEEDHA", RX, 1200, ks, TEAL, INK, 28, 12)


def b3(x):
    c = x.c; kp = x.k(x.ws("prong"), .3); ks = x.k(x.ws("scratch"), .25)
    pb = eout(clamp((x.f - .25) / .3)); drop = clamp((x.f - .45) / .3)
    ring(c, LX, 840, G22, 1, 1.4, True, pb, drop, x.T); ring(c, RX, 840, G18, 1, 1.4, True, .04 * math.sin(x.T * 3), 0, x.T)
    tag(c, "22K", LX, 590, 1, G22); tag(c, "18K", RX, 590, 1, G18)
    pill(c, "PRONG = STONE PAKADNE WALE KAANTE", 540, 470, kp, SAFF, INK, 28, 12)
    if drop > .9: pill(c, "STONE GIRA", LX, 1140, 1, DN, WHITE, 26, 10)
    pill(c, "STONE TIKA", RX, 1140, clamp(drop * 2), TEAL, INK, 26, 10)
    if ks > 0:   # scratch marks on the soft ring
        c.set_source_rgba(1, 1, 1, .75); c.set_line_width(3)
        for i in range(5):
            kk = clamp(ks * 5 - i)
            c.move_to(LX - 90 + i * 30, 850 + 6 * (i % 2)); c.line_to(LX - 90 + i * 30 + 40 * kk, 836 + 6 * (i % 2)); c.stroke()
        pill(c, "SCRATCH ZYADA", LX, 1220, ks, DN, WHITE, 26, 10)
        pill(c, "SCRATCH KAM", RX, 1220, ks, TEAL, INK, 26, 10)


def necklace(c, x, y, k, T):
    if k <= 0: return
    c.set_source_rgba(*G22, k); c.set_line_width(10)
    c.save(); c.translate(x, y); c.scale(1, .8); c.arc(0, -60, 200, math.pi * .15, math.pi * .85); c.restore(); c.stroke()
    for i in range(9):
        a = math.pi * (.2 + i * .075); px, py = x + 200 * math.cos(a), y - 48 + 160 * math.sin(a)
        r = (16 if i == 4 else 11) * eob(clamp(k * 9 - i)) * (1 + .1 * math.sin(T * 5 + i))
        c.arc(px, py + 22, r, 0, 2 * math.pi); c.set_source_rgba(*G22, 1); c.fill()
        c.arc(px, py + 22, r * .45, 0, 2 * math.pi); c.set_source_rgba(*DN, .9); c.fill()


def b4(x):
    c = x.c; k = x.k(0, .08); kb = x.k(x.ws("bhaari"), .3); kt = x.k(x.ws("Traditional"), .3)
    header(c, "22 CARAT", k, x.T, G22, 470)
    necklace(c, 540, 800, clamp(.3 + x.f * 2), x.T)
    tilt = .12 * eout(kb)   # a balance tips toward the heavier 22K
    c.save(); c.translate(540, 1080); c.rotate(-tilt)
    c.set_source_rgba(*WHITE, .9); c.set_line_width(6); c.move_to(-220, 0); c.line_to(220, 0); c.stroke()
    rr(c, -280, 0, 120, 40, 8); c.set_source_rgba(*G22, 1); c.fill(); text(c, "22K", -220, 30, 28, INK, 1, "anton")
    rr(c, 160, 0, 120, 40, 8); c.set_source_rgba(*G18, 1); c.fill(); text(c, "18K", 220, 30, 28, INK, 1, "anton")
    c.restore(); c.move_to(540, 1080); c.line_to(540, 1180); c.set_source_rgba(*WHITE, .9); c.stroke()
    pill(c, "NARAM + BHAARI", 300, 1240, kb, G22, INK, 26, 10)
    pill(c, "TRADITIONAL DESIGN", 780, 1240, kt, SAFF, INK, 26, 10)


def card(c, x, title, rows, col, k, ks):
    if k <= 0: return
    dy = 50 * (1 - eout(k))
    rr(c, x - 175, 520 + dy, 350, 600, 26); c.set_source_rgba(*CARD, .97 * k); c.fill_preserve()
    c.set_source_rgba(*col, .8 * k); c.set_line_width(4); c.stroke()
    text(c, title, x, 600 + dy, 60, col, k, "anton")
    for i, s in enumerate(rows):
        kk = clamp(ks[i])
        if kk <= 0: continue
        text(c, s, x + 30 * (1 - eout(kk)), 720 + i * 110 + dy, 38, WHITE, kk, "anton", maxw=320)


def b5(x):
    c = x.c; k1 = x.k(0, .1); k2 = x.k(x.ws("Roz"), .1)
    card(c, 290, "22K", ["SHAADI KA SET", "GIFT"], G22, k1, [x.k(x.ws("Shaadi"), .1), x.k(x.ws("gift"), .1)])
    card(c, 765, "18K", ["ROZ PEHENNA", "DIAMOND", "MODERN DESIGN"], G18, k2,
         [x.k(x.ws("Roz"), .1), x.k(x.ws("diamond"), .1), x.k(x.ws("modern"), .1)])
    ring(c, 290, 1060, G22, k1, .5, T=x.T); ring(c, 765, 1060, G18, k2, .5, True, T=x.T)


def b6(x):
    c = x.c; k = x.k(0, .08); kw = x.k(x.ws("asli"), .3); kr = x.k(x.ws("resale"), .2)
    header(c, "BECHTE WAQT", k, x.T, SAFF, 470)
    for xx, g, col, lab in ((LX, 9.16, G22, "10 g, 22K"), (RX, 7.5, G18, "10 g, 18K")):
        ring(c, xx, 650, col, k, .7, T=x.T)
        text(c, lab, xx, 760, 34, WHITE, k, "anton")
        h = 300 * g / 10 * eout(kw)
        rr(c, xx - 90, 1150 - 300, 180, 300, 14); c.set_source_rgba(.08, .09, .13, .95); c.fill()
        rr(c, xx - 82, 1150 - h, 164, h, 10); c.set_source_rgba(*GOLD, 1); c.fill()
        text(c, f"{g * eout(kw):.2f} g", xx, 1150 - h / 2 + 18, 44, INK, clamp(kw * 2), "anton")
        text(c, "ASLI SONA", xx, 1200, 26, GOLD, kw, "bold")
    pill(c, "18K KA RESALE KAM", 540, 1260, kr, DN, WHITE, 28, 12)


def b7(x):
    c = x.c
    ring(c, LX, 650, G22, 1, .8, T=x.T); ring(c, RX, 650, G18, 1, .8, True, T=x.T)
    tag(c, "SHAADI: 22K", LX, 790, 1, G22); tag(c, "ROZ: 18K", RX, 790, 1, G18)
    save_box(c, x.k(x.ws("Save"), .1), 1020)


EP = {"voice": {"hi": "karat_hi"}, "cap": CAP, "icons": False, "tempo": {"hi": 1.12}, "gap": 0.22,
      "hook": {"hi": ["22 CARAT HAR GEHNE KE LIYE NAHI", "ROZ PEHENNE KE LIYE 18 CARAT"]},
      "foot": {"hi": "Sirf education ke liye, financial advice nahi."},
      "glow": {"hi": ((1.0, 0.56, 0.16), (0.16, 0.78, 0.74))}, "music": "m07_indian_fusion.mp3",
      "layout": ["gold"] * 8, "beats": [b0, b1, b2, b3, b4, b5, b6, b7], "alive": True}

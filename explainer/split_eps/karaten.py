"""XAU English: higher karat is not always better (remake of @roshnideshmukhh DeMiIiBN0CX, 114,828 shares / 94,782
likes, 6.3M views, jeweller talking head; the proven xauhi winner karat_hi told for Dubai buyers). Same structure: the
belief (higher = better), the percentages, the mix makes it harder, stones and prongs hold in 18K, the verdict per use,
plus the resale line (you are paid for the gold inside). Our own look (not karat_hi): emerald and gold stage, four
ring tubes filling, a mixing crucible with a hardness gauge, a bend test, three use cards. Dubai sells 24K, 22K, 21K
and 18K (21K = 87.5%). Brian calm."""
import math
import cairocffi as cairo
from split import text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import save_box
from arena import stamp
from split_eps.scripts0102 import KARATEN

CAP = {"en": KARATEN["cap"]}
EMER = (0.15, 0.80, 0.55)
DEEP = (0.05, 0.12, 0.11)
COPPER = (0.85, 0.48, 0.28)
SILVER = (0.80, 0.82, 0.88)
KS = [("24K", 99.9), ("22K", 91.6), ("21K", 87.5), ("18K", 75.0)]


def card(c, y0=560, y1=1260):
    rr(c, 110, y0, 840, y1 - y0, 24); c.set_source_rgba(*DEEP, .92); c.fill_preserve(); c.set_source_rgba(*EMER, .4); c.set_line_width(2.5); c.stroke()


def ring(c, x, y, r, k=1.0, squash=0.0, gem=0.0, col=GOLD, scratch=0.0, T=0):
    """a ring seen from the front; squash bends it into an oval; gem = a diamond on top (0 = fallen off)"""
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(eob(k) * (1 + .35 * squash), eob(k) * (1 - .35 * squash))
    c.set_line_width(r * .28); c.set_source_rgba(*col, 1); c.arc(0, 0, r, 0, 2 * math.pi); c.stroke()
    c.set_line_width(r * .08); c.set_source_rgba(1, 1, 1, .35); c.arc(0, 0, r * 1.04, math.pi * 1.1, math.pi * 1.5); c.stroke()
    if scratch > 0:
        c.set_source_rgba(.35, .22, .05, .9); c.set_line_width(3)
        for i in range(int(6 * scratch)):
            a = .4 + i * .35; c.move_to((r - 8) * math.cos(a), (r - 8) * math.sin(a)); c.line_to((r + 8) * math.cos(a + .08), (r + 8) * math.sin(a + .08)); c.stroke()
    c.restore()
    if gem > 0:
        gy = y - r * (1 - .35 * squash) - r * .3
        c.save(); c.translate(x, gy); c.scale(eob(min(1, gem)), eob(min(1, gem)))
        c.move_to(-r * .35, 0); c.line_to(0, -r * .4); c.line_to(r * .35, 0); c.line_to(0, r * .45); c.close_path()
        c.set_source_rgba(.75, .92, 1, 1); c.fill()
        c.move_to(-r * .35, 0); c.line_to(r * .35, 0); c.set_source_rgba(1, 1, 1, .8); c.set_line_width(2); c.stroke(); c.restore()


def tube(c, x, lab, pct, k, T, y0=720, h=420):
    """a purity tube that fills to pct"""
    rr(c, x - 60, y0, 120, h, 30); c.set_source_rgba(.1, .16, .15, 1); c.fill_preserve(); c.set_source_rgba(*EMER, .5); c.set_line_width(3); c.stroke()
    fh = (h - 16) * pct / 100 * eout(k)
    if fh > 0:
        rr(c, x - 52, y0 + h - 8 - fh, 104, fh, 24)
        g = cairo.LinearGradient(x - 52, 0, x + 52, 0); g.add_color_stop_rgba(0, .75, .5, .1, 1); g.add_color_stop_rgba(.5, 1, .85, .4, 1); g.add_color_stop_rgba(1, .75, .5, .1, 1)
        c.set_source(g); c.fill()
        wy = y0 + h - 8 - fh; c.set_source_rgba(1, 1, 1, .35); c.set_line_width(3)
        c.move_to(x - 48, wy + 4 * math.sin(T * 4 + x)); c.line_to(x + 48, wy + 4 * math.sin(T * 4 + x + 1)); c.stroke()
    text(c, lab, x, y0 - 24, 44, WHITE, 1, "anton")
    if k > 0: text(c, f"{pct * eout(k):.1f}%", x, y0 + h + 52, 36, GOLD, min(1, k * 2), "anton")


def b0(x):
    c, T = x.c, x.T
    card(c)
    for i, (lab, _) in enumerate(KS):
        xx = 240 + i * 200; kk = clamp(.4 + x.f * 4 - i * .4)
        ring(c, xx, 800 + 8 * math.sin(T * 2 + i), 56, kk)
        text(c, lab, xx, 920, 40, GOLD if i == 0 else WHITE, kk, "anton")
    kw = x.k(x.ws("daily"), .25)
    if kw > 0:   # the 24K ring takes a knock and bends
        ring(c, 540, 1080, 70, 1, .6 * eout(kw) + .05 * math.sin(T * 8) * kw, 0, GOLD, kw, T)
        pill(c, "24K, DAILY WEAR", 540, 1200, kw, DN, WHITE, 28, 12)
    stamp(c, "BEST?", 760, 1060, clamp(x.k(x.ws("better"), .1)) * (1 - kw), GOLD, 60)


def b1(x):
    c, T = x.c, x.T
    card(c)
    words = ["Twenty", "Twenty", "Twenty", "eighteen"]
    ws = [x.ws("24K"), x.ws("22K"), x.ws("21K"), x.ws("18K")]
    for i, (lab, p) in enumerate(KS):
        k = clamp(.3 + x.k(ws[i], .15)) if i == 0 else x.k(ws[i], .15)
        tube(c, 240 + i * 200, lab, p, k, T)
    pill(c, "HOW MUCH IS REAL GOLD", 540, 630, clamp(.4 + x.k(0, .1)), EMER, INK, 30, 14)


def b2(x):
    c, T = x.c, x.T
    card(c)
    # crucible with three streams pouring in
    kc = x.k(x.ws("copper"), .2); ks = x.k(x.ws("silver"), .2); kh = x.k(x.ws("harder"), .3)
    for i, (col, k, xx, lab) in enumerate(((GOLD, 1.0, 340, "GOLD"), (COPPER, kc, 540, "COPPER"), (SILVER, ks, 740, "SILVER"))):
        if k <= 0: continue
        rr(c, xx - 70, 640, 140, 60, 14); c.set_source_rgba(*col, k); c.fill()
        text(c, lab, xx, 682, 26, INK, k, "anton")
        c.set_source_rgba(*col, .9 * k); c.set_line_width(12)
        c.move_to(xx, 700); c.curve_to(xx, 760, 540, 760, 540, 830 + 6 * math.sin(T * 9 + i)); c.stroke()
    c.move_to(380, 830); c.line_to(700, 830); c.line_to(660, 990); c.line_to(420, 990); c.close_path()
    c.set_source_rgba(.25, .28, .3, 1); c.fill()
    mix = tuple(GOLD[j] * (1 - .25 * kc) + COPPER[j] * .25 * kc for j in range(3))
    rr(c, 400, 845, 280, 40, 12); c.set_source_rgba(*mix, 1); c.fill()
    # hardness gauge
    v = .15 + .75 * eout(kh)
    rr(c, 200, 1080, 680, 50, 25); c.set_source_rgba(.1, .16, .15, 1); c.fill()
    rr(c, 206, 1086, 668 * v, 38, 19); c.set_source_rgba(*EMER, 1); c.fill()
    text(c, "HARDNESS", 540, 1180, 34, WHITE, 1, "anton")
    text(c, "SOFT", 230, 1065, 24, MUTED, 1, "bold", "l"); text(c, "HARD", 850, 1065, 24, MUTED, 1, "bold", "r")


def b3(x):
    c, T = x.c, x.T
    card(c)
    kb = x.k(x.ws("bends"), .25); kh = x.k(x.ws("holds"), .2); kd = x.k(x.ws("diamond"), .2)
    ks = x.k(x.ws("scratches"), .3)
    ring(c, 320, 880, 100, 1, .55 * eout(kb) + .03 * math.sin(T * 10) * kb, 1 - eout(kb) if kb < 1 else 0, GOLD, ks, T)
    if kb > .5:   # the diamond falls out of the bent 24K ring
        c.save(); c.translate(320 + 60 * (kb - .5), 760 + 400 * (kb - .5) ** 2 * 4); c.rotate(T * 4)
        c.move_to(-20, 0); c.line_to(0, -22); c.line_to(20, 0); c.line_to(0, 24); c.close_path(); c.set_source_rgba(.75, .92, 1, 1); c.fill(); c.restore()
    ring(c, 760, 880, 100, 1, 0, 1, (0.93, 0.75, 0.35))
    text(c, "24K", 320, 1060, 52, GOLD, 1, "anton"); text(c, "18K", 760, 1060, 52, (0.93, 0.75, 0.35), 1, "anton")
    pill(c, "BENDS", 320, 1150, kb, DN, WHITE, 30, 12)
    pill(c, "HOLDS SHAPE", 760, 1150, kh, UP, INK, 30, 12)
    pill(c, "STONE STAYS", 760, 690, kd, EMER, INK, 26, 12)


def b4(x):
    c, T = x.c, x.T
    card(c)
    cards = [("24K", "COINS + BARS", "coins"), ("22K", "WEDDING SETS", "Wedding"), ("18K", "DAILY + DIAMONDS", "Daily")]
    for i, (k_, s, w) in enumerate(cards):
        k = clamp(.3 + x.k(x.ws(w), .12)) if i == 0 else x.k(x.ws(w), .12)
        if k <= 0: continue
        y = 700 + i * 180; dx = 80 * (1 - eout(k))
        rr(c, 160 + dx, y - 70, 760, 140, 22); c.set_source_rgba(.08, .2, .17, k); c.fill_preserve(); c.set_source_rgba(*EMER, k); c.set_line_width(3); c.stroke()
        rr(c, 180 + dx, y - 52, 180, 104, 16); c.set_source_rgba(*GOLD, k); c.fill()
        text(c, k_, 270 + dx, y + 22, 60, INK, k, "anton")
        text(c, s, 400 + dx, y + 18, 46, WHITE, k, "anton", "l", maxw=500)
        ring(c, 860 + dx, y, 24, k, 0, 1 if i == 2 else 0, GOLD)


def b5(x):
    c, T = x.c, x.T
    card(c)
    text(c, "SAME 10 g PIECE, GOLD INSIDE", 540, 620, 32, MUTED, 1, "bold")
    base = 1130
    for i, (lab, g, w) in enumerate((("22K", 9.16, "22K"), ("18K", 7.5, "18K"))):
        k = clamp(.4 + x.f * 3) if i == 0 else x.k(x.ws("18K"), .2)
        k = max(k, clamp(.4 + x.f * 3) * (i == 0))
        bx = 380 + i * 320; h = 330 * g / 10 * eout(k)
        for j in range(int(h // 40) + 1):   # stacked little gold bars
            yy = base - 40 * (j + 1)
            if base - yy > h: break
            rr(c, bx - 90, yy, 180, 34, 8); c.set_source_rgba(*GOLD, .95); c.fill()
        text(c, f"{g * eout(k):.2f} g", bx, base - h - 24, 50, WHITE, min(1, k * 2), "anton")
        text(c, lab, bx, base + 50, 42, GOLD, 1, "anton")
    pill(c, "PAID FOR THE GOLD INSIDE", 540, 690, x.k(x.ws("paid"), .12), EMER, INK, 30, 12)


def b6(x):
    c, T = x.c, x.T
    card(c)
    for i, (lab, _) in enumerate(KS):
        ring(c, 240 + i * 200, 1060 + 6 * math.sin(T * 2 + i), 44, 1, 0, 1 if lab == "18K" else 0)
        text(c, lab, 240 + i * 200, 1160, 34, WHITE, 1, "anton")
    save_box(c, clamp(.25 + x.k(x.ws("Save"), .1)), 760)


EP = {"voice": {"en": "karaten_en"}, "cap": CAP, "icons": False, "tempo": {"en": 1.1}, "gap": 0.22,
      "hook": {"en": ["HIGHER KARAT = BETTER?", "NOT FOR DAILY WEAR"]},
      "foot": {"en": "Purity by karat: 24K 99.9%, 22K 91.6%, 21K 87.5%, 18K 75%. Education only, not financial advice."},
      "glow": {"en": ((0.95, 0.7, 0.2), (0.15, 0.8, 0.55))}, "music": "m02_lofi_focus.mp3",
      "layout": ["gold"] * 7, "beats": [b0, b1, b2, b3, b4, b5, b6], "alive": True}

"""Short selling explained with a borrowed gold coin (remake of @humphreytalks DTGGaxVEUKF, 28,791 shares / 303K likes,
4.9M views, English original, 52 s two person skit: a friend lends him an iPhone 17 for a year, he sells it the same
day for $1,200, buys one back for $800 after the iPhone 18 comes out, returns it, keeps $400: 'that's shorting').
Same structure: payoff first, the loan, sell now, buy back cheaper, keep the gap, then the definition. Ours: a gold
coin and a month, two invented stick figures above a live price line, plus the honest second run the original skips
(price rises, he loses, no ceiling = why a sell needs a stop loss) and one line that on a gold chart the sell button
does this (CFD or futures, nobody hands over a bar: scout CHECK). Example prices, not gold's real price. Brian calm."""
import math
from split import text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import save_box
from split_eps.scripts28 import SHORTSELL

CAP = {"en": SHORTSELL["cap"]}
FX, HX, MX, FY = 210, 540, 850, 800      # friend, him, market x; feet y
BLUE = (0.35, 0.62, 1.0)
P = (130, 960, 910, 1250)                # price panel
LO, HI_ = 600, 1500                      # price axis


def py(v): return P[3] - 20 - (v - LO) / (HI_ - LO) * (P[3] - P[1] - 40)
def px(u): return P[0] + 30 + u * (P[2] - P[0] - 60)


def fig(c, x, col, label, T, arm=0.0, bob=0.0, sad=0.0):
    y = FY + 4 * math.sin(T * 3 + bob)
    c.set_source_rgba(*col, 1); c.set_line_width(10); c.set_line_cap(1)
    c.arc(x, y - 230, 36, 0, 2 * math.pi); c.fill()
    c.move_to(x, y - 190); c.line_to(x, y - 80); c.stroke()
    c.move_to(x, y - 80); c.line_to(x - 34, y); c.move_to(x, y - 80); c.line_to(x + 34, y); c.stroke()
    a = -0.6 + 1.5 * arm   # right arm raises to hold or hand over
    c.move_to(x, y - 165); c.line_to(x + 70 * math.cos(a), y - 165 - 70 * math.sin(a)); c.stroke()
    c.move_to(x, y - 165); c.line_to(x - 50, y - 110 - 20 * sad); c.stroke()
    pill(c, label, x, y + 50, 1, (0.12, 0.13, 0.18), col, 24, 12, False)


def coin(c, x, y, k=1.0, s=1.0):
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(s * eob(k), s * eob(k))
    c.arc(0, 0, 34, 0, 2 * math.pi); c.set_source_rgba(1, .82, .3, 1); c.fill()
    c.arc(0, 0, 26, 0, 2 * math.pi); c.set_source_rgba(.8, .55, .1, 1); c.set_line_width(4); c.stroke()
    text(c, "Au", 0, 10, 26, INK, 1, "anton"); c.restore()


def market(c, k=1.0):
    if k <= 0: return
    rr(c, MX - 90, FY - 260, 180, 200, 18); c.set_source_rgba(.08, .09, .13, .95 * k); c.fill_preserve()
    c.set_source_rgba(*GOLD, .6 * k); c.set_line_width(3); c.stroke()
    text(c, "MARKET", MX, FY - 215, 28, GOLD, k, "anton")
    for i in range(3):
        c.rectangle(MX - 60 + i * 45, FY - 120 - 30 * (i % 2), 30, 50 + 30 * (i % 2)); c.set_source_rgba(*UP if i != 1 else DN, .7 * k); c.fill()


def cash(c, v, k=1.0, col=WHITE, label="HIS CASH"):
    if k <= 0: return
    rr(c, HX - 130, 430, 260, 110, 20); c.set_source_rgba(.07, .08, .12, .96 * k); c.fill_preserve()
    c.set_source_rgba(*col, .7 * k); c.set_line_width(3); c.stroke()
    text(c, label, HX, 468, 22, MUTED, k, "bold")
    text(c, v, HX, 524, 50, col, k, "anton")


def cal(c, day, k=1.0, flip=0.0):
    if k <= 0: return
    c.save(); c.translate(FX, 445); c.scale(1, abs(math.cos(flip * math.pi)) if flip else 1)
    rr(c, -80, -60, 160, 120, 14); c.set_source_rgba(.95, .93, .88, k); c.fill()
    c.rectangle(-80, -60, 160, 34); c.set_source_rgba(*DN, k); c.fill()
    text(c, day, 0, 40, 40, INK, k, "anton"); c.restore()


def panel(c, k=1.0):
    rr(c, P[0], P[1], P[2] - P[0], P[3] - P[1], 22); c.set_source_rgba(.05, .06, .09, .88 * k); c.fill_preserve()
    c.set_source_rgba(*GOLD, .35 * k); c.set_line_width(2.5); c.stroke()
    text(c, "COIN PRICE", P[0] + 24, P[1] + 34, 22, MUTED, k, "bold", "l")


def line(c, pts, k, col=WHITE):
    """pts = [(u, price)], drawn up to k, returns the head"""
    if k <= 0: return None
    n = len(pts) - 1; u = k * n; end = pts[0]
    c.set_source_rgba(*col, 1); c.set_line_width(5); c.set_line_join(1); c.set_line_cap(1)
    c.move_to(px(pts[0][0]), py(pts[0][1]))
    for j in range(1, n + 1):
        f = clamp(u - (j - 1))
        if f <= 0: break
        a, b = pts[j - 1], pts[j]; end = (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
        c.line_to(px(end[0]), py(end[1]))
    c.stroke(); c.arc(px(end[0]), py(end[1]), 9, 0, 2 * math.pi); c.fill()
    return end


DOWN = [(0, 1000), (.15, 1040), (.3, 960), (.45, 990), (.6, 900), (.75, 870), (.9, 820), (1, 800)]
UPR = [(0, 1000), (.15, 960), (.3, 1050), (.45, 1020), (.6, 1150), (.75, 1120), (.9, 1250), (1, 1300)]


def mark(c, u, v, s, col, k, below=False):
    if k <= 0: return
    c.arc(px(u), py(v), 13 * eob(k), 0, 2 * math.pi); c.set_source_rgba(*col, 1); c.fill()
    pill(c, s, px(u) + (90 if u < .5 else -90), py(v) + (46 if below else -34), k, col, INK if col != DN else WHITE, 24, 10)


def b0(x):
    c = x.c; panel(c); k = clamp(.3 + x.T / 2.2)
    line(c, DOWN, k)
    mark(c, 0, 1000, "SOLD $1,000", DN, clamp(x.T * 3)); mark(c, 1, 800, "BOUGHT BACK $800", UP, clamp(k * 2 - 1), True)
    fig(c, HX, WHITE, "HIM", x.T, .6 + .2 * math.sin(x.T * 4)); coin(c, HX + 60, FY - 230, 1)
    s = eob(x.k(x.ws("made"), .1)) * (1 + .04 * math.sin(x.T * 6))
    if s > 0:
        c.save(); c.translate(820, 470); c.scale(s, s); rr(c, -150, -55, 300, 110, 22); c.set_source_rgba(*UP, 1); c.fill()
        text(c, "+$200", 0, 30, 76, INK, 1, "anton"); c.restore()
    pill(c, "SHORTING", 820, 590, x.k(x.ws("shorting"), .1), GOLD, INK, 32, 14)


def b1(x):
    c = x.c; panel(c); kl = x.k(x.ws("lends"), .25); ks = x.k(x.ws("sells"), .25)
    fig(c, FX, BLUE, "FRIEND", x.T, .7 * (1 - kl) + .2, 1); fig(c, HX, WHITE, "HIM", x.T, .3 + .5 * kl)
    market(c, clamp(.3 + x.f * 2)); cal(c, "DAY 1", clamp(.4 + x.f * 3))
    if ks <= 0:
        cx = FX + 60 + (HX + 60 - FX - 60) * ease(kl); coin(c, cx, FY - 230 - 60 * math.sin(math.pi * kl), 1)
    else:
        cx = HX + 60 + (MX - HX - 60) * ease(ks); coin(c, cx, FY - 230 - 80 * math.sin(math.pi * ks), 1 - clamp(ks * 1.5 - 1) * .0)
    cash(c, f"${int(1000 * eout(ks)):,}", 1, UP if ks > 0 else WHITE)
    pill(c, "BORROWED, OWES 1 COIN", FX + 40, FY + 110, kl, BLUE, INK, 24, 10)
    line(c, DOWN, .02); mark(c, 0, 1000, "SELL $1,000", DN, ks)


def b2(x):
    c = x.c; panel(c); kd = x.k(x.ws("dropped"), .35); kb = x.k(x.ws("buys"), .25); kr = x.k(x.ws("returns"), .25); kk = x.k(x.ws("keeps"), .2)
    cal(c, "DAY 30" if x.f > .12 else "DAY 1", 1, clamp(x.f / .24) if x.f < .24 else 0)
    fig(c, FX, BLUE, "FRIEND", x.T, .2 + .6 * kr, 1); fig(c, HX, WHITE, "HIM", x.T, .3 + .5 * kb)
    market(c)
    line(c, DOWN, clamp(.05 + x.f / .45)); mark(c, 0, 1000, "SELL $1,000", DN, 1)
    mark(c, 1, 800, "BUY BACK $800", UP, kb, True)
    if kb > 0 and kr <= 0:
        cx = MX + (HX + 60 - MX) * ease(kb); coin(c, cx, FY - 230 - 80 * math.sin(math.pi * kb))
    elif kr > 0:
        cx = HX + 60 + (FX + 60 - HX - 60) * ease(kr); coin(c, cx, FY - 230 - 60 * math.sin(math.pi * kr))
    v = 1000 - 800 * eout(kb)
    cash(c, f"${int(v):,}", 1, UP if kk > 0 else WHITE, "HE KEEPS" if kk > 0 else "HIS CASH")


def b3(x):
    c = x.c; panel(c); line(c, DOWN, 1); mark(c, 0, 1000, "SELL $1,000", DN, 1); mark(c, 1, 800, "BUY BACK $800", UP, 1, True)
    pill(c, "SHORTING =", 540, 380, x.k(0, .05), GOLD, INK, 34, 14)
    for i, (s, w) in enumerate((("1  BORROW", "borrow"), ("2  SELL FIRST", "sell"), ("3  BUY BACK LATER", "buy"))):
        k = x.k(x.ws(w), .12)
        if k <= 0: continue
        y = 470 + i * 110; dx = 60 * (1 - eout(k))
        rr(c, 200 + dx, y - 44, 680, 88, 18); c.set_source_rgba(.07, .08, .12, .96 * k); c.fill_preserve()
        c.set_source_rgba(*GOLD, .7 * k); c.set_line_width(3); c.stroke()
        text(c, s, 240 + dx, y + 16, 46, GOLD if i else WHITE, k, "anton", "l")
    kb = x.k(x.ws("button"), .2)
    if kb > 0:   # a SELL button gets pressed
        s = eob(kb) * (1 - .08 * clamp(math.sin((x.f - x.ws("button")) * 40)) * (x.f < x.ws("button") + .08))
        c.save(); c.translate(540, 840); c.scale(s, s); rr(c, -150, -46, 300, 92, 20); c.set_source_rgba(*DN, 1); c.fill()
        text(c, "SELL", 0, 22, 56, WHITE, 1, "anton"); c.restore()


def b4(x):
    c = x.c; panel(c); kc = x.k(x.ws("climbs"), .4); kl = x.k(x.ws("loses"), .2)
    fig(c, HX, WHITE, "HIM", x.T, .3, 0, kl); fig(c, FX, BLUE, "FRIEND", x.T, .2, 1); market(c)
    pill(c, "RUN IT AGAIN", 820, 470, x.k(0, .06), (0.12, 0.13, 0.18), WHITE, 28, 12, False)
    line(c, UPR, clamp(.05 + kc * .95), DN if kc > .3 else WHITE); mark(c, 0, 1000, "SELL $1,000", DN, 1, True)
    mark(c, 1, 1300, "BUY BACK $1,300", DN, kl)
    if kl > 0: cash(c, f"LOSS ${int(300 * eout(kl))}", 1, DN, "HE OWES A COIN")
    else: cash(c, "$1,000", 1, WHITE)
    if kl > 0: coin(c, FX + 60, FY - 300 + 10 * math.sin(x.T * 5), 1, .8); pill(c, "STILL OWES", FX, FY - 370, kl, BLUE, INK, 22, 10)


def b5(x):
    c = x.c; panel(c); kn = x.k(x.ws("ceiling"), .3); ks = x.k(x.ws("stop"), .25)
    fig(c, HX, WHITE, "HIM", x.T, .3, 0, 1)
    if ks <= 0: cash(c, "LOSS $300", 1, DN, "AND RISING")
    if ks <= 0: line(c, UPR, 1, DN)
    else:
        line(c, [(.542, 1100), (.7, 1160), (.85, 1240), (1, 1300)], 1, (.35, .36, .42))
        line(c, UPR[:4] + [(.542, 1100)], 1, DN); mark(c, .542, 1100, "CLOSED AT $1,100", GOLD, ks, True)
    mark(c, 0, 1000, "SELL $1,000", DN, 1, True)
    if kn > 0 and ks <= 0:   # an arrow shoots off the top: no ceiling
        y0 = py(1300); y1 = y0 - 420 * eout(kn)
        c.set_source_rgba(*DN, 1); c.set_line_width(8); c.move_to(px(1), y0); c.line_to(px(1), y1); c.stroke()
        c.move_to(px(1) - 26, y1 + 30); c.line_to(px(1), y1); c.line_to(px(1) + 26, y1 + 30); c.stroke()
        pill(c, "NO CEILING", 820, 470, kn, DN, WHITE, 36, 16)
        pill(c, "NO LIMIT ON THE LOSS", 770, 690, kn, (0.12, 0.13, 0.18), WHITE, 30, 14, False)
    if ks > 0:
        yy = py(1100); c.set_source_rgba(*DN, ks); c.set_line_width(5); c.set_dash([14, 10])
        c.move_to(px(0), yy); c.line_to(px(0) + (px(1) - px(0)) * eout(ks), yy); c.stroke(); c.set_dash([])
        text(c, "STOP LOSS $1,100", px(.03), yy - 40, 28, DN, ks, "anton", "l")
        pill(c, "STOP LOSS = AUTOMATIC EXIT", 540, 470, ks, GOLD, INK, 34, 16)
        pill(c, "LOSS CAPPED AT $100", 540, 900, x.k(x.ws("automatic"), .15), (0.12, 0.13, 0.18), WHITE, 30, 14, False)


def b6(x):
    c = x.c; panel(c, .6); line(c, DOWN, 1); mark(c, 1, 800, "BUY BACK $800", UP, 1, True)
    coin(c, 540, 520, 1, 1.6 + .05 * math.sin(x.T * 4))
    pill(c, "PRICE DOWN CAN PAY TOO", 540, 660, x.k(0, .06), (0.12, 0.13, 0.18), WHITE, 30, 14, False)
    save_box(c, x.k(x.ws("Save"), .1), 820)


EP = {"voice": {"en": "shortsell_en"}, "cap": CAP, "hook": {"en": ["HE SOLD A COIN HE DIDN'T OWN", "AND MADE $200"]},
      "foot": {"en": "Example prices, not live data. Education only, not financial advice."},
      "tempo": {"en": 1.05}, "gap": 0.25, "icons": False, "music": "m03_upbeat_tech.mp3",
      "layout": ["gold"] * 7, "beats": [b0, b1, b2, b3, b4, b5, b6], "alive": True}

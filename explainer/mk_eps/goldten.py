"""WHAT IF gold hit $10,000 an ounce? Facts checked 29 Dec 2026 02:45 Dubai.
Gold today: Motley Fool 28 Dec 2026, gold closed $3,607.90 (down 1.06%); Yahoo Finance 28 Dec 2026, Feb futures $3,598.70 at 9:52 ET -> "about $3,600".
10,000 / 3,600 = 2.78 -> "almost three times". $10,000 of jewelry x 2.78 = $27,778 -> "almost 28,000".
2000 price about $285 (LBMA Jan 2000 average, same as gold2000). 3,600 / 285 = 12.6 -> "more than 12 times".
(12.6)^(1/26) = 1.1025 -> "about 10% a year". ln(2.78) / ln(1.1025) = 10.5 years -> "about ten and a half years" (about mid 2037).
2011 peak about $1,895 to Dec 2015 about $1,050 = down 45% -> "almost half" (gold2000 checks). Projection is a what if, not a forecast."""
import math, random
from mk import *
from mk_eps.trillion import cam, room
from mk_eps.gold2000 import gbar, ozcoin, chart as gchart, price
from mk_eps.millioneach import pill, backdrop
from mk_eps.btchalf import pop

LINES = ["What if gold hit 10,000 dollars an ounce?",
         "Today, one ounce costs about 3,600 dollars. So that's almost three times more.",
         "Gold jewelry worth 10,000 dollars today... would suddenly be worth almost 28,000.",
         "Sounds crazy? In 2000, an ounce cost about 285 dollars. It's up more than 12 times since.",
         "That's about 10 percent a year. Keep that pace, and gold hits 10,000 in about ten and a half years.",
         "But gold never moves in a straight line. From 2011 to 2015, it fell almost half.",
         "And gold usually climbs when people lose trust in money. So 10,000 dollar gold means a much scarier world.",
         "Gold or cash? Comment below, and send this to your gold loving friend."]

NOW = 3600.0


def blink(g, o=0): return 1.0 if (g + o) % 2.6 < 0.1 else 0


def pricecard(c, x, y, val, sub, col, a=1.0, w=440, h=170, size=96):
    c.save(); c.translate(x, y); card(c, -w / 2, -h / 2, w, h, val, sub, col, a, size); c.restore()


# ---------------- scenes ----------------
def s0(c, lt, d, g):
    # HOOK (2 s): a 1 oz coin slams down, the price counter races 3,600 -> 10,000, bars rain, punch + flash on 10,000
    tH = 1.25
    z = punch(lt, (0.2, 0.7, tH), 0.07); sx, sy = shake(lt, tH, tH + 0.4, 12)
    c.save(); apply_punch(c, z, 540, 950, sx, sy)
    c.save(); cam(c, lt, d, 1.0, 1.1, 540, 1000)
    room(c, g)
    spotlight(c, 540, 0, 1290, 160, 600, g, 0.22 + 0.12 * clamp(seg(lt, tH, tH + 0.2)))
    # pedestal with the coin
    rrect(c, 400, 1110, 280, 180, 14); c.set_source_rgb(*hexc("#22202C")); c.fill()
    c.set_source_rgba(*GOLD, 0.35); c.rectangle(400, 1110, 280, 4); c.fill()
    u = seg(lt, 0.0, 0.2); ozcoin(c, 540, 1040 - 600 * (1 - u * u), 2.2, 1, spin=lt * 9 if lt < 0.2 else 0.15 * math.sin(lt * 5))
    glow(c, 540, 1040, 260, GOLD, 0.25 * clamp(seg(lt, 0.2, 0.4)))
    c.restore()
    rain(c, lt, tH, 14, 9, "coin", speed=900)
    c.restore()
    headline(c, "WHAT IF GOLD HIT", "$10,000?", GOLD, lt)
    v = lerp(NOW, 10000, ease(seg(lt, 0.45, tH)))
    a = clamp(seg(lt, 0.2, 0.4))
    tag(c, "1 OUNCE", 540, 560, SAGE, a)
    text(c, "${:,.0f}".format(round(v / 10) * 10), 540, 720, 150, GOLD if v >= 9999 else PAPER, a)
    rings(c, 540, 1040, lt, tH, tH + 0.8)
    flash(c, lt, tH, GOLD, 0.3)


def stack(c, x, base, n, s=1.4, a=1.0):
    """coins stacked side on, n can be fractional (the top coin is cut)"""
    full = int(n)
    for i in range(full): ozcoin(c, x, base - i * 34 * s, s, a)
    f = n - full
    if f > 0.02:
        c.save(); c.rectangle(x - 60 * s, base - full * 34 * s - 40 * s + 80 * s * (1 - f), 120 * s, 200 * s); c.clip()
        ozcoin(c, x, base - full * 34 * s, s, a); c.restore()


def s1(c, lt, d, g):
    backdrop(c, g)
    floor(c, 1200)
    # two columns: TODAY (one coin = 3,600) vs WHAT IF (2.8 coins worth)
    k1 = eout(seg(lt, 0.1, 0.5))
    pricecard(c, 290, 470, "$3,600", "TODAY · 1 OUNCE", PAPER, k1, 420, 170, 92)
    stack(c, 290, 1120, 1, 2.6, k1)
    k2 = eout(seg(lt, 1.6, 2.0))
    n = lerp(1, 10000 / NOW, ease(seg(lt, 2.0, 3.6)))
    if k2 > 0:
        pricecard(c, 790, 470, "$10,000", "WHAT IF · 1 OUNCE", GOLD, k2, 420, 170, 92)
        stack(c, 790, 1120, n, 2.6, k2)
        # ruler that measures the height
        c.set_source_rgba(*GOLD, 0.5 * k2); c.set_line_width(3)
        top = 1120 - (n - 1) * 34 * 2.6 - 100
        c.move_to(905, 1180); c.line_to(905, top); c.stroke()
    def dr(c, a):
        rrect(c, -280, -62, 560, 124, 62); c.set_source_rgba(*GOLD, a); c.fill(); text(c, "ALMOST 3 TIMES", 0, 26, 66, BASE, a)
    pop(c, lt, 3.3, 540, 760, dr, 0.45)
    tag(c, f"{n:.2f} TIMES", 790, 640, GOLD, clamp(seg(lt, 2.0, 2.3)) * (1 - clamp(seg(lt, 3.2, 3.4))))


def bangle(c, x, y, r, a=1.0, spin=0.0, glowa=0.2):
    glow(c, x, y, r * 1.8, GOLD, glowa * a)
    c.save(); c.translate(x, y); c.scale(1, 0.42 + 0.06 * math.sin(spin))
    c.set_line_width(r * 0.26); c.arc(0, 0, r, 0, 6.2832); c.set_source_rgba(*BRONZE, a); c.stroke()
    c.set_line_width(r * 0.16); c.arc(0, -r * 0.04, r, 0, 6.2832); c.set_source_rgba(*GOLD, a); c.stroke()
    c.set_line_width(3); c.set_source_rgba(*hexc("#F7E2A8"), 0.8 * a); c.arc(0, -r * 0.06, r, math.pi * 1.1 + spin * 0.3, math.pi * 1.5 + spin * 0.3); c.stroke()
    c.restore()


def s2(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.07, 540, 950)
    room(c, g, 0.6)
    spotlight(c, 680, 0, 1290, 140, 560, g, 0.24)
    # velvet tray with bangles and a chain
    rrect(c, 430, 1060, 500, 70, 16); c.set_source_rgb(*WINE); c.fill()
    c.set_source_rgba(*PAPER, 0.08); c.rectangle(430, 1060, 500, 4); c.fill()
    for i in range(4):
        k = back(seg(lt, 0.15 + i * 0.22, 0.5 + i * 0.22))
        if k > 0: bangle(c, 520 + i * 105, 1050 - 18 * (1 - min(k, 1)), 58 * max(0.02, k), 1, g * 2 + i)
    person(c, 260, 1290, 1.15, {"arm_r": -0.9 + 0.2 * math.sin(lt * 3), "fore_r": 1.0, "arm_l": 0.2, "look": 0.7,
                                 "smile": 0.3 + 0.7 * ease(seg(lt, 2.4, 3.0)), "blink": blink(g)})
    c.restore()
    v = lerp(10000, 10000 * 10000 / NOW, ease(seg(lt, 1.8, 3.6)))
    k = eout(seg(lt, 0.2, 0.6))
    tag(c, "YOUR JEWELRY" if lt < 1.8 else "AT $10,000 GOLD", 540, 400, PAPER if lt < 1.8 else GOLD, k)
    text(c, "${:,.0f}".format(round(v / 100) * 100), 540, 600, 150, GOLD if lt > 1.8 else PAPER, k)
    if lt > 3.6:
        kk = eout(seg(lt, 3.6, 4.0)); tag(c, "ALMOST $28,000", 540, 720, LIME, kk)


def s3(c, lt, d, g):
    backdrop(c, g)
    upto = lerp(2000.0, 2026.97, ease(seg(lt, 0.3, d - 1.0)))
    tag(c, f"GOLD PRICE · {int(upto)}", 540, 300, PAPER)
    labels = [(2000.0, "$285", PAPER, -40), (2026.9, "$3,600", GOLD, -40)]
    gchart(c, upto, 1.0, 110, 970, 1180, 600, 5000, labels=labels)
    def dr(c, a):
        card(c, -250, -85, 500, 170, "12 TIMES", "MORE, SINCE 2000", GOLD, a, 100)
    pop(c, lt, d - 1.3, 540, 460, dr, 0.45)


PROJ_END = 2026.97 + 10.5


def s4(c, lt, d, g):
    backdrop(c, g)
    x0, x1, yb, yt, pmax = 110, 970, 1180, 600, 10500
    def P(yr, p): return x0 + (x1 - x0) * (yr - 2000) / (PROJ_END + 0.5 - 2000), yb - (yb - yt) * p / pmax
    c.set_source_rgba(*PAPER, 0.08); c.set_line_width(2)
    for k in range(6):
        yy = yb - (yb - yt) * k / 5; c.move_to(x0, yy); c.line_to(x1, yy); c.stroke()
    for yr in (2000, 2020, 2037):
        text(c, str(yr), P(yr, 0)[0], yb + 46, 26, SAGE, 1, BODY, True)
    # the real line, squeezed into the new scale
    c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    yr = 2000.0; prev = P(yr, price(yr))
    while yr < 2026.97:
        ny = min(2026.97, yr + 0.12); cur = P(ny, price(ny))
        c.set_source_rgba(*(GOLD if price(ny) >= price(yr) else RED), 0.9); c.move_to(*prev); c.line_to(*cur); c.stroke(); prev = cur; yr = ny
    # dashed what if path at 10.25% a year
    k = ease(seg(lt, 1.0, d - 0.6)); end = lerp(2026.97, PROJ_END, k)
    c.set_dash([14, 12], -g * 40); c.set_source_rgba(*GOLD, 0.95); c.set_line_width(6)
    c.move_to(*P(2026.97, NOW)); yy = 2026.97
    while yy < end:
        yy = min(end, yy + 0.1); c.line_to(*P(yy, NOW * 1.1025 ** (yy - 2026.97)))
    c.stroke(); c.set_dash([])
    v = min(10000.0, NOW * 1.1025 ** (end - 2026.97))
    hx, hy = P(end, v); glow(c, hx, hy, 50, GOLD, 0.7); c.arc(hx, hy, 11, 0, 6.2832); c.set_source_rgba(*PAPER, 1); c.fill()
    c.set_dash([6, 10]); c.set_source_rgba(*GOLD, 0.35); c.set_line_width(2); c.move_to(x0, P(0, 10000)[1]); c.line_to(x1, P(0, 10000)[1]); c.stroke(); c.set_dash([])
    text(c, "$10,000", x0 + 10, P(0, 10000)[1] - 14, 30, GOLD, 0.8, BODY, True, align="l")
    ka = eout(seg(lt, 0.1, 0.5))
    pricecard(c, 540, 380, "10% A YEAR", "ABOUT, SINCE 2000", GOLD, ka, 560, 170, 92)
    text(c, "${:,.0f}".format(round(v / 10) * 10) if k > 0 else "", hx - 20, hy - 34, 44, GOLD, clamp(k * 5), align="r")
    if k > 0:
        tag(c, f"YEAR {int(end)}", 540, 560, PAPER if v < 9999 else GOLD)
    if lt > d - 0.9:
        tag(c, "WHAT IF, NOT A FORECAST", 540, 1290, SAGE, eout(seg(lt, d - 0.9, d - 0.6)))


def s5(c, lt, d, g):
    backdrop(c, g, 0.3)
    upto = lerp(2009.5, 2016.3, ease(seg(lt, 0.2, d - 0.8)))
    labels = [(2011.67, "$1,900", GOLD, -40), (2015.95, "$1,050", RED, 70)]
    gchart(c, upto, 1.0, 110, 970, 1180, 600, 5000, labels=labels)
    tag(c, f"GOLD PRICE · {int(upto)}", 540, 300, PAPER)
    if upto > 2011.67:
        drop = clamp(1 - min(price(y_) for y_ in [2011.67 + i * 0.05 for i in range(int((min(upto, 2015.95) - 2011.67) / 0.05) + 1)] + [min(upto, 2015.95)]) / 1895)
        a = eout(seg(upto, 2011.67, 2012.3))
        card(c, 310, 385, 460, 170, f"−{max(0, round(drop * 100))}%", "2011 TO 2015", RED, a, 100)
    if lt > d * 0.62: flash(c, lt, d * 0.62, RED, 0.18)


def s6(c, lt, d, g):
    backdrop(c, g, 0.25)
    glow(c, 540, 900, 700, WINE, 0.18 + 0.06 * math.sin(g * 2))
    # seesaw: TRUST IN MONEY sinks, GOLD rises
    tilt = 0.32 * ease(seg(lt, 0.4, 2.2)) + 0.02 * math.sin(g * 2)
    c.save(); c.translate(540, 1060)
    c.move_to(-50, 140); c.line_to(50, 140); c.line_to(0, 30); c.close_path(); c.set_source_rgb(*BRONZE); c.fill()
    c.rotate(tilt)
    rrect(c, -420, 0, 840, 26, 10); c.set_source_rgb(*hexc("#5A4330")); c.fill()
    # left: cash stack (trust in money) going DOWN after rotation (positive tilt = right side down) -> put gold on left
    for i in range(3): gbar(c, -300, -20 - i * 62, 0.8)
    for i in range(5): bill(c, 300, -20 - i * 22, 0.05 * math.sin(i), 1.2)
    c.restore()
    k = eout(seg(lt, 0.4, 0.8))
    tag(c, "GOLD", 255, 860 - 260 * ease(seg(lt, 0.4, 2.2)) * 0.45, GOLD, k)
    tag(c, "TRUST IN MONEY", 810, 980 + 120 * ease(seg(lt, 0.4, 2.2)) * 0.5, RED, k)
    # the scary world headlines pop in on "much scarier world"
    t0 = d * 0.55
    for i, (s_, col) in enumerate([("PRICES RISING", RED), ("MONEY PRINTING", RED), ("WAR FEARS", RED)]):
        def dr(c, a, s_=s_, col=col):
            font(c, BODY, 34, True); tw = c.text_extents(s_)[4]
            rrect(c, -tw / 2 - 30, -40, tw + 60, 72, 14); c.set_source_rgba(*NIGHT, 0.95 * a); c.fill_preserve(); c.set_source_rgba(*col, a); c.set_line_width(3); c.stroke()
            text(c, s_, 0, 10, 34, PAPER, a, BODY, True, track=2)
        pop(c, lt, t0 + i * 0.45, [330, 750, 540][i], [420, 520, 620][i], dr, 0.4)
    headline(c, None, "GOLD LOVES FEAR", GOLD, lt, y=200) if lt < t0 else None


def s7(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.06, 1.0, 540, 1000)
    room(c, g)
    spotlight(c, 540, 0, 1290, 160, 560, g, 0.2)
    # gold on the left, cash on the right, the guy in the middle choosing
    for i in range(4): gbar(c, 200, 1190 - i * 60, 0.9)
    for i in range(8): bill(c, 850, 1190 - i * 22, 0.05 * math.sin(i + g), 1.3)
    sway = math.sin(g * 2.2)
    person(c, 540, 1290, 1.3, {"arm_r": -0.9 - 0.4 * max(0, sway), "fore_r": 0.6, "arm_l": 0.9 + 0.4 * max(0, -sway), "fore_l": -0.6,
                                "look": 0.8 * sway, "smile": 0.6, "blink": blink(g)})
    c.restore()
    headline(c, "GOLD", "OR CASH?", GOLD, lt)
    pill(c, "COMMENT + SHARE", lt, 1.4, 1110, GOLD, 620)


def sfx(starts, durs):
    out = [(s - 0.22, "whoosh", -24) for s in starts[1:]]
    out += [(starts[1] + 2.0, "coin", -28), (starts[2] + 2.0, "register", -24), (starts[5] + durs[5] * 0.6, "crash", -26)]
    return out


EP = {"voice": "goldten2", "lines": LINES, "tempo": 1.05, "lead": 0.25, "gap": 0.2, "tail": 1.2,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m06_news_pulse.mp3", "music_vol": 0.16, "sfx": sfx,
      "keys": ("gold", "10,000", "ounce", "jewelry", "crazy", "pace", "half", "trust", "scarier", "cash")}

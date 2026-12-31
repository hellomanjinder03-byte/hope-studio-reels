"""WHAT IF you were the worst investor ever and only bought at the top, right before every crash (and never sold)?
Our own character, made for 2 Jan 2027. S&P 500 PRICE index only (no dividends), closes:
BUYS   24 Mar 2000 1,527.46 (record close before the dot com crash) | 9 Oct 2007 1,565.15 (record before 2008)
       19 Feb 2020 3,386.15 (record before COVID) | 3 Jan 2022 4,796.56 (record before the 2022 bear market)
LOWS   9 Oct 2002 776.76 (-49.1%, 'almost in half') | 9 Mar 2009 676.53 (-56.8%, 'more than half')
       23 Mar 2020 2,237.40 (-33.9%) | 12 Oct 2022 3,577.03 (-25.4%, 'a quarter')
TODAY  31 Dec 2026 close 7,265.61 (AP via Yahoo Finance 2:06 PM PST, NY Post via Yahoo 1:54 PM PST, both 31 Dec 2026).
$10,000 x 7,265.61 / buy level: 2000 $47,567 | 2007 $46,421 | 2020 $21,457 | 2022 $15,148 = $130,592 from $40,000 (3.26x).
The chart path between these points is an illustration (shape only, no labels)."""
import math, random
from mk import *
from mk_eps.fedhikes import pill, stamp, pop

LINES = ["What if you were the worst investor ever, and you only bought at the top, right before every crash?",
         "March 2000. You put in 10,000 dollars. The dot com crash cuts it almost in half.",
         "October 2007. Another 10,000. Then 2008 hits, and stocks fall more than half.",
         "February 2020. 10,000 more. Weeks later, a virus shuts the world down.",
         "January 2022. Your last 10,000, at the top again. Stocks drop a quarter that year.",
         "40,000 dollars, every dollar at the worst moment. But you did one thing right. You never sold.",
         "Today it's worth about 130,000 dollars. More than three times your money, without even counting dividends.",
         "Time beat timing. Would you have held on? Comment HOLD or SELL."]

TODAY = 7265.61
P = [(2000.0, 1469), (2000.23, 1527.46), (2000.7, 1450), (2001.7, 1040), (2002.78, 776.76), (2003.5, 990), (2004.9, 1180),
     (2006.0, 1268), (2007.0, 1418), (2007.77, 1565.15), (2008.7, 1100), (2008.9, 880), (2009.18, 676.53), (2010, 1115),
     (2011.5, 1250), (2011.75, 1100), (2013, 1426), (2014, 1848), (2015.5, 2080), (2016.1, 1860), (2018, 2674),
     (2018.97, 2350), (2020.0, 3231), (2020.13, 3386.15), (2020.22, 2237.40), (2021.0, 3756), (2022.0, 4796.56),
     (2022.78, 3577.03), (2024.0, 4770), (2025.0, 5882), (2026.0, 6845), (2026.25, 6366), (2026.6, 7870),
     (2026.88, 6910), (2027.0, TODAY)]
BUYS = [(2000.23, 1527.46, 776.76, 2002.78, "MARCH 2000", "DOT COM CRASH", "−49%"),
        (2007.77, 1565.15, 676.53, 2009.18, "OCTOBER 2007", "2008 CRASH", "−57%"),
        (2020.13, 3386.15, 2237.40, 2020.22, "FEBRUARY 2020", "COVID CRASH", "−34%"),
        (2022.0, 4796.56, 3577.03, 2022.78, "JANUARY 2022", "2022 DROP", "−25%")]
X0, X1, YB, YH = 90, 920, 1170, 600


def val(yr):
    yr = clamp(yr, 2000.0, 2027.0)
    for (a, va), (b, vb) in zip(P, P[1:]):
        if a <= yr <= b:
            k = (yr - a) / (b - a)
            v = math.exp(lerp(math.log(va), math.log(vb), k))
            return v * (1 + math.sin(math.pi * k) * (0.018 * math.sin(yr * 23) + 0.008 * math.sin(yr * 61)))
    return TODAY


def xy(yr, v=None):
    v = val(yr) if v is None else v
    return lerp(X0, X1, (yr - 2000) / 27), YB - math.log(v / 500) / math.log(18) * YH


def cam(c, lt, d, z0=1.0, z1=1.07, cx=540, cy=900):
    k = ease(lt / max(d, 0.1)); z = lerp(z0, z1, k); c.translate(cx, cy); c.scale(z, z); c.translate(-cx, -cy)


def bg(c, g, dim=0.55):
    vgrad(c, 0, 0, W, H, hexc("#141420"), BASE)
    window(c, 60, 470, 960, 760, g, dim)
    c.set_source_rgba(*BASE, 0.62); c.paint()
    spotlight(c, 540, 0, 1250, 200, 900, g, 0.07, PAPER)
    floor(c, 1250)


def axes(c, a=1.0, years=True):
    c.set_source_rgba(*PAPER, 0.08 * a); c.set_line_width(2)
    for lv in (1000, 2000, 4000, 8000):
        _, y = xy(2000, lv); c.move_to(X0, y); c.line_to(X1, y); c.stroke()
    for yr in ((2000, 2010, 2020) if years else ()):
        x, _ = xy(yr); text(c, str(yr), x + 30, YB + 38, 26, SAGE, 0.7 * a, BODY, True)
    if years: text(c, "S&P 500", X0, 560, 26, SAGE, 0.8 * a, BODY, True, align="l", track=2)


def line(c, y0, y1, a=1.0, red_from=None, green_from=None, w=7):
    """draw the index path from year y0 to y1; segments after red_from in RED (the crash), after green_from in LIME"""
    if y1 <= y0: return
    n = max(2, int((y1 - y0) * 40))
    pts = [(y0 + (y1 - y0) * i / n) for i in range(n + 1)]
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    # soft fill under the line
    c.move_to(*xy(pts[0]))
    for yr in pts[1:]: c.line_to(*xy(yr))
    c.line_to(xy(pts[-1])[0], YB); c.line_to(xy(pts[0])[0], YB); c.close_path()
    gr = cairo.LinearGradient(0, YB - YH, 0, YB); gr.add_color_stop_rgba(0, *GOLD, 0.16 * a); gr.add_color_stop_rgba(1, *GOLD, 0); c.set_source(gr); c.fill()
    for yr, nx in zip(pts, pts[1:]):
        col = PAPER
        if red_from is not None and yr >= red_from: col = RED
        if green_from is not None and yr >= green_from: col = LIME
        c.set_source_rgba(*col, 0.95 * a); c.set_line_width(w); c.move_to(*xy(yr)); c.line_to(*xy(nx)); c.stroke()
    hx, hy = xy(y1); glow(c, hx, hy, w * 5.5, GOLD, 0.6 * a); c.arc(hx, hy, w * 1.3, 0, 6.2832); c.set_source_rgba(*PAPER, a); c.fill()


def bag(c, x, y, s, a=1.0, label="$10K", col=GOLD):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.save(); c.scale(1, 0.25); glow(c, 0, 210, 70, (0, 0, 0), 0.5 * a); c.restore()
    c.move_to(-26, -78); c.curve_to(-70, -40, -78, 40, -40, 52); c.line_to(40, 52); c.curve_to(78, 40, 70, -40, 26, -78); c.close_path()
    gr = cairo.LinearGradient(-60, 0, 60, 0); gr.add_color_stop_rgba(0, *BRONZE, a); gr.add_color_stop_rgba(0.6, *col, a); gr.add_color_stop_rgba(1, *lerp3(col, PAPER, 0.3), a)
    c.set_source(gr); c.fill()
    c.move_to(-30, -84); c.line_to(30, -84); c.line_to(18, -70); c.line_to(-18, -70); c.close_path(); c.set_source_rgba(*BRONZE, a); c.fill()
    c.set_source_rgba(*WINE, a); c.set_line_width(6); c.move_to(-24, -70); c.line_to(24, -70); c.stroke()
    text(c, label, 0, 22, 40, BASE, a)
    c.restore()


def rider(c, yr, g, s=0.30, P_=None, dy=0):
    x, y = xy(yr)
    person(c, x, y + dy, s, P_ or {"arm_r": 0.9 + 0.2 * math.sin(g * 5), "fore_r": 0.4, "arm_l": -0.9, "fore_l": -0.4,
                                    "blink": 1.0 if (g % 2.5) < 0.1 else 0, "smile": 0.6})


def score(c, put, worth, col, a=1.0):
    """persistent scoreboard in the empty lower right of the chart"""
    rrect(c, 560, 990, 340, 160, 22); c.set_source_rgba(*NIGHT, 0.92 * a); c.fill_preserve(); c.set_source_rgba(*col, 0.7 * a); c.set_line_width(3); c.stroke()
    text(c, "PUT IN", 590, 1035, 24, SAGE, a, BODY, True, align="l", track=2)
    text(c, "${:,.0f}".format(put), 870, 1040, 40, PAPER, a, align="r")
    text(c, "WORTH", 590, 1110, 24, SAGE, a, BODY, True, align="l", track=2)
    text(c, "${:,.0f}".format(worth), 870, 1118, 52, col, a, align="r")


# ---------------- scenes ----------------
def s0(c, lt, d, g):
    # HOOK: the line races 2000 -> 2022; a bag slams onto every peak, then each crash shakes the frame red
    span = (0.15, d - 0.2)
    yr = lerp(2000.0, 2022.78, ease(seg(lt, *span)) * 0.15 + seg(lt, *span) * 0.85)
    tb = [span[0] + (b[0] - 2000) / 22.78 * (span[1] - span[0]) for b in BUYS]
    tc = [span[0] + (b[3] - 2000) / 22.78 * (span[1] - span[0]) for b in BUYS]
    z = punch(lt, tb, 0.06); sx, sy = (0, 0)
    for t_ in tc:
        dx, dy = shake(lt, t_, t_ + 0.35, 12); sx += dx; sy += dy
    c.save(); apply_punch(c, z, 540, 900, sx, sy)
    bg(c, g, 0.7); axes(c)
    reds = [b[0] for b in BUYS if yr > b[0]]
    line(c, 2000.0, yr, 1.0, red_from=None)
    for b in BUYS:   # crash legs drawn red on top
        if yr > b[0]: line(c, b[0], min(yr, b[3]), 1.0, red_from=b[0], w=9)
    for i, b in enumerate(BUYS):
        if lt > tb[i] - 0.25:
            k = eout(seg(lt, tb[i] - 0.25, tb[i])); x, y = xy(b[0], b[1])
            bag(c, x, lerp(y - 400, y - 62, k), 0.62, clamp(k * 3), col=GOLD if yr < b[3] else lerp3(GOLD, RED, 0.5))
    rider(c, yr, g, 0.26, {"arm_r": 2.2, "fore_r": 0.6, "arm_l": -2.2, "fore_l": -0.6, "smile": 0.9} if any(abs(yr - b[0]) < 0.6 for b in BUYS) else None)
    c.restore()
    for t_ in tc: flash(c, lt, t_, RED, 0.22)
    for i, t_ in enumerate(tc):
        if lt > t_:
            xl, yl_ = xy(BUYS[i][3], BUYS[i][2]); stamp(c, lt, t_, clamp(xl + [0, 0, -40, 70][i], 120, 880), yl_ + [70, 70, 75, -95][i], BUYS[i][6], RED, -0.12 + 0.08 * i, 40)
    headline(c, "THE WORST INVESTOR", "EVER?", RED, lt)


def buy_scene(i):
    yb, vb, vl, yl, when, crash, pct = BUYS[i]
    prev_end = BUYS[i - 1][3] if i > 0 else 2000.0

    def sc(c, lt, d, g):
        tdrop, tcrash0, tcrash1 = 1.0, 2.3, d - 0.6
        bg(c, g)
        yr_up = lerp(prev_end, yb, ease(seg(lt, 0.0, tdrop)))
        yr_dn = lerp(yb, yl, ease(seg(lt, tcrash0, tcrash1)))
        hx, hy = xy(yr_dn if lt > tcrash0 else yr_up)
        fx = lerp(xy(prev_end)[0], xy((yb + yl) / 2)[0], ease(seg(lt, 0, tdrop + 0.4))); fy = lerp(hy, (xy(yb, vb)[1] + xy(yl, vl)[1]) / 2, 0.7)
        Z = lerp(2.0, 2.4, ease(lt / d)); c.save(); c.translate(430, 800); c.scale(Z, Z); c.translate(-fx, -fy)
        axes(c, 0.6, False)
        line(c, 2000.0, yr_up, 1.0, w=3.5)
        for b in BUYS[:i]:
            line(c, b[0], b[3], 0.9, red_from=b[0], w=4); x, y = xy(b[0], b[1]); bag(c, x, y - 18, 0.16, 0.7, "", lerp3(GOLD, RED, 0.5))
        if lt > tcrash0: line(c, yb, yr_dn, 1.0, red_from=yb, w=5)
        x, y = xy(yb, vb)
        if lt > tdrop - 0.35:
            k = eout(seg(lt, tdrop - 0.35, tdrop)); sq = 1 + 0.15 * math.sin(math.pi * seg(lt, tdrop, tdrop + 0.25))
            c.save(); c.translate(x, lerp(y - 260, y - 30, k)); c.scale(1.0 / sq if lt > tdrop else 1, sq if lt > tdrop else 1)
            bag(c, 0, 0, 0.36, clamp(k * 3), "$10K", lerp3(GOLD, RED, 0.6 * seg(lt, tcrash0, tcrash1))); c.restore()
        head = yr_dn if lt > tcrash0 else yr_up
        fall = seg(lt, tcrash0, tcrash1)
        rider(c, head, g, 0.13, {"arm_r": lerp(0.9, 2.6, fall), "fore_r": 0.4, "arm_l": lerp(-0.9, -2.6, fall), "fore_l": -0.4,
                                  "smile": lerp(0.7, -0.6, fall), "lean": 0.25 * fall * math.sin(g * 8), "blink": 1.0 if (g % 2.5) < 0.1 else 0})
        c.restore()
        # scoreboard: money put in so far and what it is worth right now
        put = 10000 * (i + (1 if lt > tdrop else 0))
        worth_prev = sum(10000 * val(min(BUYS[j][3] + 0.001 + 0 * lt, BUYS[j][3])) / BUYS[j][1] for j in range(i))
        cur_v = val(yr_dn) if lt > tcrash0 else vb
        worth = worth_prev + (10000 * cur_v / vb if lt > tdrop else 0)
        ka = clamp(seg(lt, 0.2, 0.5))
        score(c, put, worth, RED if lt > tcrash0 + 0.3 else GOLD, ka)
        headline(c, when, crash if lt > tcrash0 - 0.2 else "YOU BUY THE TOP", RED if lt > tcrash0 - 0.2 else GOLD, lt if lt < tcrash0 - 0.2 else lt - tcrash0 + 0.2, y=290)
        if lt > tcrash1 - 0.2:
            stamp(c, lt, tcrash1 - 0.2, 760, 860, pct, RED, -0.1, 80)
        flash(c, lt, tcrash0, RED, 0.15)
    return sc


def jar(c, x, y, fill, col, a=1.0, label="", w=170, h=300):
    """glass jar, fill 0..1"""
    c.save(); c.translate(x, y)
    glow(c, 0, -h / 2, w, col, 0.12 * a * fill)
    rrect(c, -w / 2, -h, w, h, 30); c.set_source_rgba(*PAPER, 0.05 * a); c.fill()
    fh = (h - 16) * clamp(fill)
    if fh > 2:
        c.save(); rrect(c, -w / 2 + 8, -h + 8, w - 16, h - 16, 24); c.clip()
        vgrad(c, -w / 2, -8 - fh, w, fh, lerp3(col, PAPER, 0.25), col, a, a)
        for k in range(6):   # coin edges inside
            c.set_source_rgba(*BASE, 0.18 * a); c.rectangle(-w / 2 + 8, -8 - fh + 10 + k * 30, w - 16, 3); c.fill()
        c.restore()
    rrect(c, -w / 2, -h, w, h, 30); c.set_source_rgba(*PAPER, 0.5 * a); c.set_line_width(4); c.stroke()
    rrect(c, -w / 2 - 10, -h - 26, w + 20, 30, 10); c.set_source_rgba(*BRONZE, a); c.fill()
    if label: text(c, label, 0, 50, 34, SAGE, a, BODY, True)
    c.restore()


JX = [180, 420, 660, 900]


def s5(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.05, 540, 950)
    bg(c, g, 0.4)
    c.restore()
    headline(c, "$40,000", "ALL AT THE TOP", RED, lt)
    for i in range(4):
        t0 = 0.15 + i * 0.35; a = clamp(seg(lt, t0, t0 + 0.3)); k = back(seg(lt, t0, t0 + 0.45))
        if a <= 0: continue
        drop = [0.509, 0.432, 0.661, 0.746][i]
        f = lerp(0.62, 0.62 * drop, ease(seg(lt, t0 + 0.4, t0 + 1.2)))
        c.save(); c.translate(0, 120 * (1 - k)); jar(c, JX[i] - 40 * (i == 3), 1060, f, RED, a, BUYS[i][4].split()[1]); c.restore()
        text(c, BUYS[i][6], JX[i] - 40 * (i == 3), 720, 52, RED, a)
    # padlocks slam on every jar on "you never sold"
    tl = d * 0.62
    for i in range(4):
        t_ = tl + i * 0.22
        if lt > t_:
            k = eout(seg(lt, t_, t_ + 0.2)); x = JX[i] - 40 * (i == 3); y = lerp(560, 905, k)
            c.save(); c.translate(x, y)
            c.set_source_rgba(*GOLD, 1); c.set_line_width(12); c.new_sub_path(); c.arc(0, -40, 34, math.pi, 2 * math.pi); c.stroke()
            rrect(c, -48, -42, 96, 80, 14); c.fill()
            c.arc(0, -6, 9, 0, 6.2832); c.set_source_rgba(*BASE, 1); c.fill(); c.restore()
    if lt > tl + 0.9:
        stamp(c, lt, tl + 0.9, 540, 1200, "NEVER SOLD", GOLD, -0.06, 64)
    for i in range(4): flash(c, lt, tl + i * 0.22, GOLD, 0.06)


FIN = [10000 * TODAY / b[1] for b in BUYS]


def s6(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.04, 540, 950)
    bg(c, g, 0.5)
    c.restore()
    grow = ease(seg(lt, 0.3, 2.6))
    total = sum(lerp(10000 * [0.509, 0.432, 0.661, 0.746][i], FIN[i], grow) for i in range(4))
    k = eout(seg(lt, 0, 0.4))
    text(c, "TODAY", 540, 300, 44, SAGE, k, BODY, True, track=6)
    text(c, "${:,.0f}".format(total), 540, 430, 140, GOLD if grow > 0.98 else PAPER, k)
    for i in range(4):
        x = JX[i] - 40 * (i == 3); dr = [0.509, 0.432, 0.661, 0.746][i]
        f = lerp(0.62 * dr, min(0.98, 0.62 * FIN[i] / 10000 / 3.3), grow)
        hh = 250 + 180 * grow * (FIN[i] / FIN[0])
        jar(c, x, 1160, f, lerp3(RED, LIME, grow), 1.0, BUYS[i][4].split()[1], h=hh)
        v = lerp(10000 * dr, FIN[i], grow)
        text(c, "${:,.0f}".format(v), x, 1160 - hh - 50, 40, LIME if grow > 0.5 else RED, k)
    if lt > 2.8:
        a = pop(c, lt, 2.8, 540, 555, 0.8); card(c, -300, -100, 600, 200, "3.3 TIMES YOUR MONEY", "PRICE ONLY · NO DIVIDENDS" if lt > d - 2.6 else "", GOLD, a, 54); c.restore()
    rain(c, lt, 2.6, 18, 5, "bill", dur=1.6)


def s7(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.06, 1.0, 540, 1000)
    vgrad(c, 0, 0, W, H, lerp3(NIGHT, NAVY, 0.25), BASE)
    window(c, 120, 330, 840, 760, g, 0.9); floor(c, 1290)
    spotlight(c, 540, 0, 1290, 160, 560, g, 0.2)
    person(c, 540, 1290, 1.35, {"arm_r": -0.2 + 0.15 * math.sin(g * 3), "fore_r": 0.3, "arm_l": 0.15, "fore_l": -0.2,
                                 "look": 0.3 * math.sin(g * 1.3), "blink": 1.0 if (g % 2.7) < 0.12 else 0, "smile": 0.8})
    c.restore()
    headline(c, "TIME BEAT", "TIMING", GOLD, lt)
    if lt > 0.9:
        a = pop(c, lt, 0.9, 280, 640, 0.75 * (1 + 0.04 * math.sin(lt * 8))); pill(c, "HOLD", 0, 0, LIME, a, 300); c.restore()
    if lt > 1.3:
        a = pop(c, lt, 1.3, 800, 640, 0.75); pill(c, "SELL", 0, 0, RED, a, 300); c.restore()
    if lt > 2.0:
        a = pop(c, lt, 2.0, 540, 1110, 1.0); pill(c, "COMMENT + SHARE", 0, 0, GOLD, a, 600, size=58); c.restore()


def sfx(starts, durs):
    out = [(s - 0.22, "whoosh", -24) for s in starts[1:]]
    for i in range(1, 5): out += [(starts[i] + 1.0, "coin", -20), (starts[i] + 2.3, "crash", -26)]
    out += [(starts[5] + durs[5] * 0.62 + k * 0.22, "stomp", -28) for k in range(4)]
    out += [(starts[6] + 2.6, "register", -22)]
    return out


EP = {"voice": "worsttimer2", "lines": LINES, "tempo": 1.1, "lead": 0.25, "gap": 0.15, "tail": 1.1,
      "scenes": [s0, buy_scene(0), buy_scene(1), buy_scene(2), buy_scene(3), s5, s6, s7], "music": "m01_tense_cinematic.mp3",
      "music_vol": 0.15, "sfx": sfx,
      "keys": ("worst", "top", "crash", "half", "virus", "quarter", "never", "sold", "today", "three", "timing", "hold", "sell")}

"""WHAT IF you missed just the 10 best days in 20 years of investing? Made 2 Jan 2027 for 3 Jan 09:00.
Numbers (S&P 500 via the SPY fund, dividends reinvested, 12 Oct 2006 to 12 Oct 2026, The Motley Fool via Yahoo Finance, 17 Oct 2026):
$10,000 fully invested about $82,300 (about 11% a year) | missed the 10 best days about $35,700 (57% less) | missed 20 about $21,500 |
missed 40 about $9,900 (below the $10,000 put in) | 7 of the 10 best days came within two weeks of one of the 10 worst |
best day 13 Oct 2008 +14.5%. Cross check: J.P. Morgan Guide to Retirement 2026 (Jan 2006 to Dec 2025): $80,619 vs $35,866,
6 of the 10 best within two weeks of a worst (Finance Forward, 12 Dec 2026). The chart path in s2 is an illustration (shape only)."""
import math, random
from mk import *
from mk_eps.fedhikes import pill, stamp, pop

LINES = ["What if missing just ten days... cost you more than half your money?",
         "Put 10,000 dollars in the S and P 500 in October 2006.",
         "Never touch it. Twenty years later, about 82,300 dollars.",
         "Miss only the ten best days, and you end with 35,700.",
         "Miss twenty: 21,500. Miss forty, and you have less than you put in.",
         "The trap? Most of the best days came right next to the worst ones.",
         "The best of all was October 2008, in the middle of the crash. Up 14.5 percent in one day.",
         "Would you have held on? Comment HOLD or SELL, and send this to a friend who panics."]

# ---------- the 20 year day grid: 72 columns x 70 rows = 5,040 trading days ----------
COLS, ROWS = 72, 70
_r = random.Random(11)
BEST = sorted(_r.sample(range(200, 5000), 10))
WORST = [b - _r.choice([3, 5, 6, 8]) if i < 7 else _r.randrange(300, 4900) for i, b in enumerate(BEST)]   # 7 of 10 right next to a best day
MORE = sorted(_r.sample([i for i in range(100, 5000) if i not in BEST], 30))          # best days 11 to 40


def cam(c, lt, d, z0=1.0, z1=1.07, cx=540, cy=900):
    k = ease(lt / max(d, 0.1)); z = lerp(z0, z1, k); c.translate(cx, cy); c.scale(z, z); c.translate(-cx, -cy)


def bg(c, g, dim=0.5):
    vgrad(c, 0, 0, W, H, hexc("#141420"), BASE)
    window(c, 60, 430, 960, 820, g, dim)
    c.set_source_rgba(*BASE, 0.6); c.paint()
    spotlight(c, 540, 0, 1250, 200, 900, g, 0.08, PAPER)
    floor(c, 1250)


def daygrid(c, x0, y0, cell, a, g, pulled=0, hot=1.0, worst=0.0, fly=(0, 0), more=0, reveal=1.0):
    """every trading day of 20 years as a tiny square. BEST days glow gold; 'pulled' of them are gone (dark holes)."""
    gap = max(1.0, cell * 0.22)
    n_show = int(5040 * reveal)
    c.set_source_rgba(*SAGE, 0.32 * a)
    for i in range(n_show):
        if i in BEST or i in MORE[:more]: continue
        q, r = i % COLS, i // COLS
        c.rectangle(x0 + q * cell, y0 + r * cell, cell - gap, cell - gap)
    c.fill()
    for i in MORE[:more]:
        q, r = i % COLS, i // COLS
        c.set_source_rgba(*RED, 0.35 * a); c.rectangle(x0 + q * cell, y0 + r * cell, cell - gap, cell - gap); c.fill()
    if worst > 0:
        for i in WORST:
            q, r = i % COLS, i // COLS
            glow(c, x0 + q * cell + cell / 2, y0 + r * cell + cell / 2, cell * 2.6, RED, 0.5 * worst * a)
            c.set_source_rgba(*RED, worst * a); c.rectangle(x0 + q * cell - cell * 0.3, y0 + r * cell - cell * 0.3, cell * 1.6, cell * 1.6); c.fill()
    for j, i in enumerate(BEST):
        if i >= n_show: continue
        q, r = i % COLS, i // COLS; x, y = x0 + q * cell, y0 + r * cell
        if j < pulled:
            c.set_source_rgba(*RED, 0.8 * a); c.set_line_width(2); c.rectangle(x - cell * 0.3, y - cell * 0.3, cell * 1.6, cell * 1.6); c.stroke()
            continue
        pu = 0.75 + 0.25 * math.sin(g * 6 + j)
        glow(c, x + cell / 2, y + cell / 2, cell * 3.2, GOLD, 0.55 * hot * pu * a)
        c.set_source_rgba(*GOLD, a); c.rectangle(x - cell * 0.3, y - cell * 0.3, cell * 1.6, cell * 1.6); c.fill()


def cellxy(i, x0, y0, cell):
    return x0 + (i % COLS) * cell + cell / 2, y0 + (i // COLS) * cell + cell / 2


def tower(c, x, base, val, col, a=1.0, w=190, top=82300, hmax=520, label=None, sub=None, shown=None):
    h = hmax * val / top
    glow(c, x, base - h / 2, w, col, 0.10 * a)
    rrect(c, x - w / 2, base - h, w, h, 14); c.set_source_rgba(*col, 0.88 * a); c.fill()
    for k in range(int(h // 34)):
        c.set_source_rgba(*BASE, 0.18 * a); c.rectangle(x - w / 2 + 10, base - h + 18 + k * 34, w - 20, 3); c.fill()
    if shown is not False: text(c, "${:,.0f}".format(val if shown is None else shown), x, base - h - 26, 54, col, a)
    if label: text(c, label, x, base + 48, 28, SAGE, a, BODY, True, track=2)
    if sub: text(c, sub, x, base + 84, 24, SAGE, 0.8 * a, BODY, True, track=1)


def bag(c, x, y, s, a=1.0, label="$10K"):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-26, -78); c.curve_to(-70, -40, -78, 40, -40, 52); c.line_to(40, 52); c.curve_to(78, 40, 70, -40, 26, -78); c.close_path()
    gr = cairo.LinearGradient(-60, 0, 60, 0); gr.add_color_stop_rgba(0, *BRONZE, a); gr.add_color_stop_rgba(0.6, *GOLD, a); gr.add_color_stop_rgba(1, *lerp3(GOLD, PAPER, 0.3), a)
    c.set_source(gr); c.fill()
    c.move_to(-30, -84); c.line_to(30, -84); c.line_to(18, -70); c.line_to(-18, -70); c.close_path(); c.set_source_rgba(*BRONZE, a); c.fill()
    c.set_source_rgba(*WINE, a); c.set_line_width(6); c.move_to(-24, -70); c.line_to(24, -70); c.stroke()
    text(c, label, 0, 22, 40, BASE, a)
    c.restore()


def calpage(c, x, y, s, top, big, a=1.0, col=RED, sub=None):
    c.save(); c.translate(x, y); c.scale(s, s)
    glow(c, 0, 0, 220, col, 0.12 * a)
    rrect(c, -120, -130, 240, 260, 20); c.set_source_rgba(*PAPER, a); c.fill()
    c.save(); rrect(c, -120, -130, 240, 260, 20); c.clip(); c.set_source_rgba(*col, a); c.rectangle(-120, -130, 240, 72); c.fill(); c.restore()
    text(c, top, 0, -80, 40, PAPER, a, BODY, True, track=4)
    text(c, big, 0, 70, 120, BASE, a)
    if sub: text(c, sub, 0, 112, 28, SAGE, a, BODY, True, track=2)
    for k in (-60, 60): c.arc(k, -130, 10, 0, 6.2832); c.set_source_rgba(*BRONZE, a); c.fill()
    c.restore()


# ---------------- scenes ----------------
GX, GY, GC = 90, 560, 12.5     # grid origin + cell for the big view (900 x 875)


def s0(c, lt, d, g):
    # HOOK: 5,040 days fill in -> 10 gold days pulse -> they are yanked out one every 0.12 s -> the money tower drops, red flash
    tp = 1.35; tdrop = tp + 10 * 0.12
    z = punch(lt, (0.35, tdrop), 0.07); sx, sy = shake(lt, tdrop, tdrop + 0.45, 12)
    c.save(); apply_punch(c, z, 540, 900, sx, sy)
    c.save(); cam(c, lt, d, 1.0, 1.06, 540, 900)
    bg(c, g, 0.6)
    pulled = int(clamp((lt - tp) / 0.12, 0, 10))
    daygrid(c, 270, 710, 7.5, 1.0, g, pulled, 1.0, reveal=ease(seg(lt, 0.0, 0.5)))
    for j in range(pulled):   # the yanked gold squares fly up and out of frame
        u = lt - (tp + j * 0.12); x, y = cellxy(BEST[j], 270, 710, 7.5)
        if u < 0.7: c.set_source_rgba(*GOLD, clamp(1 - u / 0.7)); c.rectangle(x + 900 * u * (0.3 + 0.07 * j) - 8, y - 1400 * u - 8, 16, 16); c.fill()
    c.restore()
    c.restore()
    tag(c, "20 YEARS · 5,040 TRADING DAYS", 540, 675, SAGE, clamp(seg(lt, 0.3, 0.6)))
    # money counter on top of the grid: falls when the days are gone
    v = 82300 if lt < tdrop else 35700
    a = clamp(seg(lt, 0.5, 0.8))
    if a > 0:
        c.save(); c.translate(540, 530); sc = max(0.02, back(seg(lt, 0.5, 0.95))); c.scale(sc, sc)
        card(c, -260, -85, 520, 170, "${:,.0f}".format(v), "MISSED 10 DAYS" if lt > tdrop else "STAYED IN", RED if lt > tdrop else GOLD, a, 100)
        c.restore()
    headline(c, "WHAT IF YOU MISSED", "JUST 10 DAYS?", GOLD, lt)
    flash(c, lt, tdrop, RED, 0.22)


def s1(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.07, 540, 1000)
    vgrad(c, 0, 0, W, H, lerp3(NIGHT, NAVY, 0.25), BASE)
    window(c, 120, 330, 840, 760, g, 0.8); floor(c, 1290)
    spotlight(c, 380, 0, 1290, 150, 520, g, 0.2)
    drop = ease(seg(lt, 1.6, 2.2))
    person(c, 330, 1290, 1.2, {"arm_r": lerp(-1.4, -1.9, drop) + 0.08 * math.sin(g * 4), "fore_r": lerp(-0.2, 0.3, drop), "arm_l": 0.15, "fore_l": -0.2,
                                "look": 0.6, "blink": 1.0 if (g % 2.6) < 0.1 else 0, "smile": 0.5 + 0.3 * drop})
    # the jar with the fund label, the bag drops in on "S and P 500"
    jx, jy = 760, 1290
    rrect(c, jx - 150, jy - 420, 300, 420, 40); c.set_source_rgba(*PAPER, 0.06); c.fill()
    fill = 0.05 + 0.18 * ease(seg(lt, 2.2, 2.8))
    vgrad(c, jx - 138, jy - 12 - 400 * fill, 276, 400 * fill, lerp3(GOLD, PAPER, 0.2), GOLD, 1, 1)
    rrect(c, jx - 150, jy - 420, 300, 420, 40); c.set_source_rgba(*PAPER, 0.5); c.set_line_width(5); c.stroke()
    rrect(c, jx - 165, jy - 456, 330, 40, 12); c.set_source_rgba(*BRONZE, 1); c.fill()
    text(c, "S&P 500", jx, jy - 200, 64, PAPER, 0.9)
    text(c, "500 BIG US COMPANIES", jx, jy - 150, 22, SAGE, 0.9, BODY, True, track=1)
    bx = lerp(440, jx, ease(seg(lt, 1.6, 2.3))); by = lerp(820, jy - 120, ease(seg(lt, 1.6, 2.3))) - 160 * math.sin(math.pi * seg(lt, 1.6, 2.3))
    if lt < 2.5: bag(c, bx, by, 0.9, clamp(seg(lt, 0.3, 0.6)) * (1 - seg(lt, 2.3, 2.5)))
    c.restore()
    if lt > 2.3:
        for k in range(5): coin(c, 760 + (k - 2) * 50, 900 - 300 * (1 - eout(seg(lt, 2.3 + k * 0.08, 2.6 + k * 0.08))), lt * 6 + k, 0.8, clamp(seg(lt, 2.3 + k * 0.08, 2.4 + k * 0.08)) * (1 - seg(lt, 2.8, 3.0)))
    headline(c, "$10,000", "INTO THE S&P 500", GOLD, lt, y=260)
    a = pop(c, lt, d - 1.7, 800, 500, 0.62); calpage(c, 0, 0, 1, "OCT", "2006", a, NAVY); c.restore()
    tag(c, "DIVIDENDS REINVESTED", 760, 640, SAGE, clamp(seg(lt, 3.0, 3.3)))


P = [(2006.8, 10000), (2007.8, 11500), (2008.5, 9000), (2009.2, 5600), (2010.2, 8600), (2011.6, 8400), (2013.0, 13000), (2015.0, 17500),
     (2016.1, 16000), (2018.0, 24500), (2018.97, 21500), (2020.1, 31500), (2020.22, 21800), (2021.95, 45500), (2022.8, 34500), (2024.0, 47000),
     (2025.0, 59000), (2025.3, 52000), (2026.0, 70000), (2026.8, 82300)]
CX0, CX1, CYB, CYH = 110, 930, 1150, 560


def pval(yr):
    yr = clamp(yr, P[0][0], P[-1][0])
    for (a_, va), (b_, vb) in zip(P, P[1:]):
        if a_ <= yr <= b_:
            k = (yr - a_) / (b_ - a_); v = math.exp(lerp(math.log(va), math.log(vb), k))
            return v * (1 + math.sin(math.pi * k) * 0.02 * math.sin(yr * 37))
    return P[-1][1]


def pxy(yr): return lerp(CX0, CX1, (yr - 2006.8) / 20), CYB - math.log(pval(yr) / 5000) / math.log(17.5) * CYH


def chart(c, yr1, a=1.0, w=7):
    n = max(2, int((yr1 - 2006.8) * 30)); pts = [2006.8 + (yr1 - 2006.8) * i / n for i in range(n + 1)]
    c.move_to(*pxy(pts[0]))
    for yr in pts[1:]: c.line_to(*pxy(yr))
    c.line_to(pxy(pts[-1])[0], CYB); c.line_to(CX0, CYB); c.close_path()
    gr = cairo.LinearGradient(0, CYB - CYH, 0, CYB); gr.add_color_stop_rgba(0, *LIME, 0.2 * a); gr.add_color_stop_rgba(1, *LIME, 0); c.set_source(gr); c.fill()
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.move_to(*pxy(pts[0]))
    for yr in pts[1:]: c.line_to(*pxy(yr))
    c.set_source_rgba(*LIME, a); c.set_line_width(w); c.stroke()
    hx, hy = pxy(yr1); glow(c, hx, hy, 40, GOLD, 0.6 * a); c.arc(hx, hy, 10, 0, 6.2832); c.set_source_rgba(*PAPER, a); c.fill()
    return hx, hy


def _t82(lt, d):
    # time the line reaches 2026.75 (ease inverse, found numerically)
    for i in range(200):
        t = 0.3 + (d - 0.8) * i / 199
        if lerp(2006.8, 2026.8, ease(seg(t, 0.3, d - 1.0))) > 2026.75: return t
    return d - 0.5


def s2(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.05, 540, 900)
    bg(c, g, 0.45)
    c.set_source_rgba(*PAPER, 0.07); c.set_line_width(2)
    for k in range(4): y = CYB - k * CYH / 3; c.move_to(CX0, y); c.line_to(CX1, y); c.stroke()
    yr = lerp(2006.8, 2026.8, ease(seg(lt, 0.3, d - 1.0)))
    hx, hy = chart(c, yr)
    person(c, hx, hy - 4, 0.2, {"arm_r": 0.9 + 0.2 * math.sin(g * 5), "fore_r": 0.4, "arm_l": -0.9, "fore_l": -0.4, "smile": 0.7, "blink": 1.0 if (g % 2.5) < 0.1 else 0})
    text(c, "2006", CX0 + 40, CYB + 44, 28, SAGE, 0.8, BODY, True)
    c.restore()
    # padlock on "never touch it"
    k = eout(seg(lt, 0.0, 0.3)); a = k
    c.save(); c.translate(160, lerp(380, 470, k))
    c.set_source_rgba(*GOLD, a); c.set_line_width(12); c.new_sub_path(); c.arc(0, -40, 32, math.pi, 2 * math.pi); c.stroke()
    rrect(c, -46, -42, 92, 78, 14); c.fill(); c.arc(0, -6, 9, 0, 6.2832); c.set_source_rgba(*BASE, a); c.fill(); c.restore()
    text(c, "NEVER TOUCHED", 230, 450, 34, GOLD, a, BODY, True, align="l", track=3)
    text(c, str(int(yr)), 900, 455, 72, PAPER, 1, align="r")
    done = yr > 2026.75
    if not done: text(c, "$10,000", 540, 330, 120, PAPER, 1)
    else:
        a = pop(c, lt, lt - (yr - 2026.75) * 0 if False else _t82(lt, d), 540, 300, 1.0); text(c, "$82,300", 0, 30, 130, GOLD, a); c.restore()
    if lt > d - 1.3:
        stamp(c, lt, d - 1.3, 520, 560, "ABOUT 11% A YEAR", LIME, -0.05, 48)


def s3(c, lt, d, g):
    # the ten best days are pulled out one by one (counter), the tower shrinks from 82,300 to 35,700
    c.save(); cam(c, lt, d, 1.0, 1.04, 540, 900)
    bg(c, g, 0.4)
    c.restore()
    tp = 0.6; step = (d - 1.6) / 10
    pulled = int(clamp((lt - tp) / step + 1, 0, 10)) if lt > tp else 0
    daygrid(c, 324, 440, 6.0, 0.9, g, pulled)
    for j in range(pulled):
        u = lt - (tp + j * step); x, y = cellxy(BEST[j], 324, 440, 6.0)
        tx, ty = 760, 1100
        if u < 0.5:
            k = ease(u / 0.5); c.set_source_rgba(*GOLD, 1 - k * 0.6); c.rectangle(lerp(x, tx, k) - 8, lerp(y, ty, k) - 8 - 200 * math.sin(math.pi * k), 16, 16); c.fill()
    text(c, f"{pulled}", 260, 1080, 160, RED if pulled else PAPER, 1)
    text(c, "BEST DAYS MISSED", 260, 1130, 30, SAGE, 1, BODY, True, track=2)
    v = lerp(82300, 35700, pulled / 10)
    tower(c, 760, 1200, v, lerp3(LIME, RED, pulled / 10), 1, top=82300, hmax=300, shown=82300 if pulled == 0 else (False if pulled < 10 else 35700))
    headline(c, "MISS THE", "10 BEST DAYS", RED, lt, y=260)
    if pulled == 10: stamp(c, lt, tp + 9 * step + 0.3, 760, 930, "57% LESS", RED, -0.1, 64)


def s4(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.05, 540, 950)
    bg(c, g, 0.4)
    c.restore()
    headline(c, "THE MORE YOU MISS", "THE LESS YOU KEEP", RED, lt, y=260)
    cols = [(0, 82300, LIME, 0.2), (10, 35700, lerp3(RED, GOLD, 0.4), 0.45), (20, 21500, RED, 0.9), (40, 9900, RED, d * 0.55)]
    base = 1150; top = 82300; hm = 520
    # dashed line at what you put in
    yb = base - hm * 10000 / top
    c.set_dash([16, 12]); c.set_source_rgba(*GOLD, 0.9); c.set_line_width(4); c.move_to(80, yb); c.line_to(1000, yb); c.stroke(); c.set_dash([])
    tag(c, "DASHED LINE = THE $10,000 YOU PUT IN", 540, 490, GOLD, clamp(seg(lt, 0.3, 0.6)))
    for i, (n, v, col, t0) in enumerate(cols):
        x = 180 + i * 240; k = ease(seg(lt, t0, t0 + 0.6)); a = clamp(seg(lt, t0, t0 + 0.25))
        if a <= 0: continue
        h = hm * v / top * k
        rrect(c, x - 90, base - h, 180, max(h, 4), 14); c.set_source_rgba(*col, 0.9 * a); c.fill()
        text(c, "${:,.0f}".format(v), x, base - h - 24, 44, col, a * clamp(seg(lt, t0 + 0.5, t0 + 0.7)))
        text(c, "ALL DAYS" if n == 0 else f"MISS {n}", x, base + 52, 32, PAPER if n else LIME, a, BODY, True, track=1)
    if lt > d * 0.55 + 0.8:
        stamp(c, lt, d * 0.55 + 0.8, 700, 800, "LESS THAN YOU PUT IN", RED, -0.05, 44)


def s5(c, lt, d, g):
    # the trap: every gold day has a red day right beside it on the grid; a zoomed pair shows the big drop then the big jump
    c.save(); cam(c, lt, d, 1.0, 1.05, 540, 900)
    bg(c, g, 0.4)
    c.restore()
    headline(c, "THE TRAP", None, RED, lt, y=260)
    w_ = ease(seg(lt, 0.6, 1.2))
    daygrid(c, 324, 370, 6.0, 0.75, g, 0, 1.0, w_)
    # zoom card: two candles side by side, a seller jumps out between them
    a = pop(c, lt, 1.4, 540, 1050, 1.0)
    rrect(c, -400, -160, 800, 320, 30); c.set_source_rgba(*NIGHT, 0.95 * a); c.fill_preserve(); c.set_source_rgba(*PAPER, 0.25 * a); c.set_line_width(2); c.stroke()
    kr = ease(seg(lt, 1.7, 2.2)); kg = ease(seg(lt, 2.4, 2.9))
    rrect(c, -260, -80, 110, max(2, 170 * kr), 10); c.set_source_rgba(*RED, a); c.fill()
    c.set_source_rgba(*RED, a); c.set_line_width(5); c.move_to(-205, -100); c.line_to(-205, -80 + 190 * kr); c.stroke()
    text(c, "WORST DAY", -205, 140, 28, RED, a * clamp(kr * 2), BODY, True, track=2)
    rrect(c, 150, 90 - 170 * kg, 110, max(2, 170 * kg), 10); c.set_source_rgba(*LIME, a); c.fill()
    c.set_source_rgba(*LIME, a); c.set_line_width(5); c.move_to(205, 110); c.line_to(205, 90 - 190 * kg); c.stroke()
    text(c, "BEST DAY", 205, -120, 28, LIME, a * clamp(kg * 2), BODY, True, track=2)
    if lt > 2.1:   # the panic seller runs out between the two days
        u = seg(lt, 2.1, 3.3); ka = clamp(seg(lt, 2.1, 2.3))
        person(c, lerp(0, -60, u), 120 - 40 * abs(math.sin(g * 9)), 0.34, {"arm_r": 0.9 * math.sin(g * 14), "arm_l": -0.9 * math.sin(g * 14), "fore_r": 0.5, "fore_l": -0.5,
                                                   "smile": -0.6, "look": -0.8}, ka)
        text(c, "SOLD", 0, -90, 34, RED, ka, track=2)
    c.restore()
    tag(c, "7 OF THE 10 BEST DAYS: WITHIN 2 WEEKS OF A WORST DAY", 540, 845, PAPER, clamp(seg(lt, 2.6, 3.0)))


def s6(c, lt, d, g):
    tsl = 0.4; tbest = d * 0.6
    z = punch(lt, (tsl, tbest), 0.06); sx, sy = shake(lt, 1.8, 2.6, 8)
    c.save(); apply_punch(c, z, 540, 900, sx, sy)
    c.save(); cam(c, lt, d, 1.0, 1.06, 540, 900)
    bg(c, g, 0.35)
    # crash line in the background
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    pts = [(0, 700), (140, 720), (260, 800), (360, 760), (460, 900), (560, 1000)]
    kc = ease(seg(lt, 1.2, tbest))
    n = 1 + int(kc * (len(pts) - 1)) if kc < 1 else len(pts)
    c.move_to(*pts[0])
    for p_ in pts[1:n]: c.line_to(*p_)
    c.set_source_rgba(*RED, 0.9); c.set_line_width(9); c.stroke()
    if lt > tbest:
        ku = eout(seg(lt, tbest, tbest + 0.4)); c.move_to(560, 1000); c.line_to(560 + 140 * ku, 1000 - 330 * ku)
        c.set_source_rgba(*LIME, 1); c.set_line_width(12); c.stroke()
        glow(c, 560 + 140 * ku, 1000 - 330 * ku, 60, LIME, 0.6)
    c.restore()
    c.restore()
    a = pop(c, lt, tsl, 540, 470, 0.95); calpage(c, 0, 0, 1, "OCT 2008", "13", a, RED, "MONDAY"); c.restore()
    if lt > 1.6: stamp(c, lt, 1.6, 300, 1180, "IN THE CRASH", RED, -0.1, 48)
    if lt > tbest:
        a = pop(c, lt, tbest, 760, 1130, 0.9); card(c, -230, -95, 460, 190, "+14.5%", "ONE DAY", LIME, a, 110); c.restore()
    if lt > tbest: rain(c, lt, tbest + 0.1, 14, 9, "coin", dur=1.4, y_end=1300)
    flash(c, lt, tbest, LIME, 0.15)


def s7(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.06, 1.0, 540, 1000)
    vgrad(c, 0, 0, W, H, lerp3(NIGHT, NAVY, 0.25), BASE)
    window(c, 120, 330, 840, 760, g, 0.9); floor(c, 1290)
    spotlight(c, 540, 0, 1290, 160, 560, g, 0.2)
    person(c, 540, 1290, 1.35, {"arm_r": -0.2 + 0.15 * math.sin(g * 3), "fore_r": 0.3, "arm_l": 0.15, "fore_l": -0.2,
                                 "look": 0.3 * math.sin(g * 1.3), "blink": 1.0 if (g % 2.7) < 0.12 else 0, "smile": 0.8, "phone": True})
    c.restore()
    headline(c, "WOULD YOU", "HOLD ON?", GOLD, lt)
    if lt > 0.9:
        a = pop(c, lt, 0.9, 280, 640, 0.75 * (1 + 0.04 * math.sin(lt * 8))); pill(c, "HOLD", 0, 0, LIME, a, 300); c.restore()
    if lt > 1.3:
        a = pop(c, lt, 1.3, 800, 640, 0.75 * (1 + 0.04 * math.sin(lt * 8 + 1))); pill(c, "SELL", 0, 0, RED, a, 300); c.restore()
    if lt > 2.2:
        a = pop(c, lt, 2.2, 540, 1110, 1.0); pill(c, "COMMENT + SHARE", 0, 0, GOLD, a, 600, size=58); c.restore()


def sfx(starts, durs):
    out = [(s - 0.22, "whoosh", -24) for s in starts[1:]]
    out += [(starts[0] + 1.35 + 1.2, "crash", -26), (starts[1] + 2.3, "coin", -20), (starts[2] + 0.05, "stomp", -28),
            (starts[2] + durs[2] - 1.3, "register", -24), (starts[6] + 0.4, "stomp", -28), (starts[6] + durs[6] * 0.6, "register", -22)]
    step = (durs[3] - 1.6) / 10
    out += [(starts[3] + 0.6 + k * step, "coin", -30) for k in range(10)]
    return out


EP = {"voice": "bestdays", "lines": LINES, "tempo": 1.05, "lead": 0.25, "gap": 0.2, "tail": 1.2,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m01_tense_cinematic.mp3", "music_vol": 0.15, "sfx": sfx,
      "keys": ("ten", "best", "half", "touch", "miss", "trap", "worst", "crash", "hold", "sell")}

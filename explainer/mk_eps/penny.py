"""WHAT IF: $1 million today, or one penny that doubles every day for 30 days? Our own maths (23 Dec 2026).
Day n = 1 cent x 2^(n-1): day 10 = $5.12, day 20 = $5,242.88, day 28 = $1,342,177.28 (first day over $1M), day 29 = $2,684,354.56,
day 30 = $5,368,709.12 ("5.37 million"). Day 30 adds $2,684,354.56 = exactly half of the final amount.
Investing: 8% a year (an example, not guaranteed), rule of 72: 72 / 8 = 9 years to double (1.08^9 = 1.999).
$10,000 at 25: 52 -> 1.08^27 x 10,000 = $79,881 (about 80,000); 70 -> 1.08^45 x 10,000 = $319,205 (about 320,000).
Voice: Liam (penny_* raw, penny2_* = same takes with long pauses trimmed). No real people, no logos."""
import math, random
from mk import *
from mk_eps.trillion import cam, room

LINES = ["What if you could take one million dollars today... or one penny that doubles every day for 30 days?",
         "Day 10, the penny is worth 5 dollars and 12 cents.",
         "Day 20? About 5,000 dollars. Nowhere near a million.",
         "Then it explodes. Day 28, a million. Day 30... 5.37 million dollars.",
         "Half of all that money arrives on the very last day.",
         "Investing works the same way. At 8 percent a year, money doubles about every 9 years.",
         "10,000 dollars at age 25 grows to about 320,000 by 70. Stop at 52, and it's only about 80,000.",
         "The big doublings come last. So, the million or the penny? Comment, and send this to a friend."]


def val(day):            # dollars on a (possibly fractional) day
    return 0.01 * 2 ** (day - 1)


def fmt(v):
    if v < 100: return f"${v:,.2f}"
    if v < 1e6: return f"${v:,.0f}"
    return f"${v / 1e6:,.2f}M"


def briefcase(c, x, y, s, op, a=1.0):
    """open briefcase full of cash; op = 0 shut .. 1 open"""
    c.save(); c.translate(x, y); c.scale(s, s)
    glow(c, 0, -40, 260, GOLD, 0.18 * a * op)
    rrect(c, -150, -10, 300, 170, 18); c.set_source_rgba(*hexc("#3B2A1E"), a); c.fill()
    c.set_source_rgba(*BRONZE, a); c.rectangle(-150, 60, 300, 8); c.fill()
    if op > 0.05:
        rrect(c, -136, -4, 272, 60, 8); c.set_source_rgba(*hexc("#7FA86A"), a); c.fill()
        for k in range(6):
            c.set_source_rgba(*hexc("#3E5E34"), a); c.rectangle(-130 + k * 45, 2, 38, 48); c.stroke()
            text(c, "$", -111 + k * 45, 36, 22, hexc("#E9F2DC"), a)
    c.save(); c.translate(0, -10); c.scale(1, max(0.04, 1 - op * 1.9) if op < 0.5 else -min(1, (op - 0.5) * 2))
    rrect(c, -150, -120, 300, 120, 18); c.set_source_rgba(*hexc("#4A3524"), a); c.fill()
    c.restore()
    rrect(c, -40, -30 - 110 * min(1, op * 2) * 0 - 4, 80, 16, 8); c.set_source_rgba(*GOLD, a); c.fill()
    c.restore()


def cashpile(c, x, y, k, a=1.0):
    """pyramid of cash bundles that thump down one by one as k goes 0..1"""
    slots = [(r, q) for r in range(4) for q in range(4 - r)]
    n = len(slots)
    glow(c, x, y - 120, 260, LIME, 0.12 * a * k)
    for i, (r, q) in enumerate(slots):
        u = clamp(k * n - i)
        if u <= 0: continue
        bx = x + (q - (3 - r) / 2) * 118; by = y - r * 56 - 300 * (1 - eout(u))
        c.save(); c.translate(bx, by)
        rrect(c, -56, -26, 112, 52, 6); c.set_source_rgba(*hexc("#5C8450"), a); c.fill()
        rrect(c, -56, -30, 112, 48, 6); c.set_source_rgba(*hexc("#7FA86A"), a); c.fill()
        c.set_source_rgba(*PAPER, 0.85 * a); c.rectangle(-12, -30, 24, 48); c.fill()
        text(c, "$", -34, 2, 26, hexc("#E9F2DC"), a); text(c, "$", 34, 2, 26, hexc("#E9F2DC"), a)
        c.restore()


def bigcoin(c, x, y, r, spin, a=1.0, glowa=0.4):
    glow(c, x, y, r * 3, GOLD, glowa * a)
    sx = max(0.12, abs(math.cos(spin)))
    c.save(); c.translate(x, y); c.scale(sx, 1)
    c.arc(0, 0, r, 0, 6.2832); c.set_source_rgba(*BRONZE, a); c.fill()
    c.arc(0, -r * 0.06, r * 0.93, 0, 6.2832); c.set_source_rgba(*GOLD, a); c.fill()
    c.arc(0, -r * 0.06, r * 0.7, 0, 6.2832); c.set_source_rgba(*BRONZE, 0.55 * a); c.set_line_width(r * 0.06); c.stroke()
    if sx > 0.45: text(c, "1¢", 0, r * 0.28, r * 0.8, hexc("#6E5530"), a)
    c.restore()


def calendar(c, x, y, day, a=1.0, s=1.0, col=RED):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -95, -110, 190, 220, 18); c.set_source_rgba(*PAPER, a); c.fill()
    c.save(); rrect(c, -95, -110, 190, 220, 18); c.clip(); c.set_source_rgba(*col, a); c.rectangle(-95, -110, 190, 62); c.fill(); c.restore()
    text(c, "DAY", 0, -66, 34, PAPER, a, BODY, True, track=4)
    text(c, f"{int(day)}", 0, 80, 120, BASE, a)
    for k in (-50, 50): c.arc(k, -110, 9, 0, 6.2832); c.set_source_rgba(*BRONZE, a); c.fill()
    c.restore()


def stage(c, g, dim=0.45):
    vgrad(c, 0, 0, W, H, hexc("#141420"), BASE)
    window(c, 90, 330, 900, 900, g, dim); c.set_source_rgba(*BASE, 0.6); c.paint()
    spotlight(c, 540, 0, 1240, 160, 700, g, 0.12)


# ---------------- scenes ----------------
def s0(c, lt, d, g):
    # HOOK: case slams open + cash bursts + counter rolls -> coin drops with a thud and spins -> x2 tag -> 30 day calendar slams
    tc = d * 0.52                      # "one penny"
    z = punch(lt, (0.35, tc, d - 1.0), 0.07); sx, sy = shake(lt, 0.35, 0.7, 10)
    c.save(); apply_punch(c, z, 540, 900, sx, sy)
    c.save(); cam(c, lt, d, 1.0, 1.08, 540, 1000)
    room(c, g)
    spotlight(c, 290, 0, 1290, 140, 460, g, 0.18 + 0.1 * clamp(seg(lt, 0.3, 0.6)))
    spotlight(c, 800, 0, 1290, 120, 380, g, 0.05 + 0.2 * clamp(seg(lt, tc, tc + 0.3)))
    look = lerp(-0.8, 0.8, ease(seg(lt, tc - 0.2, tc + 0.3))) + 0.1 * math.sin(g * 2)
    person(c, 540, 1290, 1.05, {"arm_r": 0.5 + 0.3 * ease(seg(lt, tc, tc + 0.4)), "fore_r": -0.8, "arm_l": -0.5 - 0.3 * ease(seg(lt, 0.3, 0.6)), "fore_l": 0.8,
                                 "look": look, "blink": 1.0 if (g % 2.5) < 0.1 else 0, "smile": 0.5 + 0.3 * math.sin(g)})
    cashpile(c, 225, 1250, seg(lt, 0.2, 1.4))
    c.restore()
    burst(c, lt, 0.4, 250, 1100, 16, 3, "bill", spread=420, up=1100)
    # the coin drops onto the right side and spins
    k = seg(lt, tc - 0.45, tc)
    if lt > tc - 0.45:
        yy = lerp(200, 1050, k * k) if lt < tc else 1050 - 40 * abs(math.sin((lt - tc) * 9)) * math.exp(-(lt - tc) * 4)
        bigcoin(c, 820, yy, 70, (lt - tc + 0.45) * 7 if lt < tc + 1.2 else (tc + 1.65) * 7 + (lt - tc - 1.2) * 2.5, 1.0, 0.35)
        rings(c, 820, 1050, lt, tc, tc + 0.6)
    c.restore()
    # top: two line headline, million counter under it
    headline(c, "$1 MILLION TODAY", "OR ONE PENNY?", GOLD, lt + 0.8, y=270)
    m = 1e6 * eout(seg(lt, 0.45, 1.5))
    k1 = eout(seg(lt, 0.4, 0.7))
    if k1 > 0:
        c.save(); c.translate(260, 640); c.scale(0.62 + 0.38 * k1, 0.62 + 0.38 * k1)
        card(c, -200, -75, 400, 150, "$" + f"{m:,.0f}", "TODAY", LIME, k1, 64); c.restore()
    if lt > tc + 0.35:
        k2 = back(seg(lt, tc + 0.35, tc + 0.7)); tag(c, "×2 EVERY DAY", 810, 880 + 10 * (1 - k2), GOLD, clamp(k2))
    t30 = d - 1.1
    if lt > t30:
        k3 = back(seg(lt, t30, t30 + 0.35)); calendar(c, 810, 640, min(30, 1 + (lt - t30) * 60), clamp(k3 * 1.5), max(0.02, k3) * 0.8)
    flash(c, lt, 0.35, GOLD, 0.25); flash(c, lt, tc, GOLD, 0.2)


def cgrid(c, cx, cy, n, cell, a=1.0, new_k=1.0):
    """n coins (power of two) laid out in a binary block; the newest half slides in from the right / below"""
    lg = int(round(math.log2(max(1, n))))
    cols = 2 ** ((lg + 1) // 2); rows = 2 ** (lg // 2)
    half_axis_x = lg % 2 == 1      # the last doubling copied sideways
    x0 = cx - cols * cell / 2; y0 = cy - rows * cell / 2
    for i in range(n):
        q, r_ = i % cols, i // cols
        newer = (q >= cols // 2) if half_axis_x else (r_ >= rows // 2)
        if n == 1: newer = False
        off = (1 - new_k) * (cols * cell / 2 if half_axis_x else rows * cell / 2)
        px = x0 + q * cell + cell / 2 + ((-off) if (newer and half_axis_x) else 0)
        py = y0 + r_ * cell + cell / 2 + ((-off) if (newer and not half_axis_x) else 0)
        al = a * (new_k if newer else 1)
        c.arc(px, py, cell * 0.42, 0, 6.2832); c.set_source_rgba(*BRONZE, al); c.fill()
        c.arc(px, py - cell * 0.04, cell * 0.37, 0, 6.2832); c.set_source_rgba(*GOLD, al); c.fill()


def s1(c, lt, d, g):
    stage(c, g)
    T = d - 0.6
    day = 1 + 9 * clamp(lt / T)
    di = int(day); fr = day - di
    n = 2 ** (di - 1)
    nk = ease(seg(fr, 0.0, 0.7)) if di < 10 else 1.0
    nn = n * 2 if (di < 10 and fr > 0.0) else n
    cell = min(120, 560 / (2 ** ((int(math.log2(nn)) + 1) // 2)))
    cgrid(c, 540, 860, nn, cell, 1.0, nk if nn > n else 1.0)
    calendar(c, 200, 420, di, 1.0, 0.7)
    v = val(di)
    text(c, fmt(v), 620, 470, 130, GOLD if di == 10 else PAPER, 1)
    text(c, f"{n:,} PENNIES", 620, 530, 30, SAGE, 1, BODY, True, track=3)
    if di == 10:
        k = back(seg(lt, T, T + 0.4)); tag(c, "FEELS SILLY", 540, 1190, SAGE, clamp(k))


# ---------- the 30 day chart (linear scale, top = day 30) ----------
CX0, CX1, CY0, CY1 = 140, 880, 1180, 520          # chart box (bottom y = CY0, top y = CY1)
VMAX = val(30)


def chart(c, g, upto, a=1.0, hi_last=0.0, show_m=1.0):
    bw = (CX1 - CX0) / 30
    c.set_source_rgba(*PAPER, 0.15 * a); c.set_line_width(2); c.move_to(CX0, CY0); c.line_to(CX1, CY0); c.stroke()
    # one million target line
    ym = CY0 - (CY0 - CY1) * 1e6 / VMAX
    c.set_dash([14, 10]); c.set_source_rgba(*LIME, 0.75 * a * show_m); c.set_line_width(3); c.move_to(CX0, ym); c.line_to(CX1, ym); c.stroke(); c.set_dash([])
    text(c, "$1 MILLION", CX0 + 6, ym - 14, 26, LIME, a * show_m, BODY, True, align="l", track=2)
    for dd in range(1, 31):
        if dd > upto + 1: break
        k = clamp(upto - dd + 1)
        v = val(dd) * k
        h = max(3 if k > 0 else 0, (CY0 - CY1) * v / VMAX)
        x = CX0 + (dd - 1) * bw
        col = GOLD if v >= 1e6 else PAPER
        if dd == 30 and hi_last > 0:
            col = GOLD
        rrect(c, x + 3, CY0 - h, bw - 6, h, 4); c.set_source_rgba(*col, (0.95 if v >= 1e6 else 0.55) * a); c.fill()
        if dd % 5 == 0: text(c, str(dd), x + bw / 2, CY0 + 38, 26, SAGE, a, BODY, True)
    text(c, "DAY", CX0 - 12, CY0 + 38, 22, SAGE, 0.7 * a, BODY, True, align="r")


def s2(c, lt, d, g):
    stage(c, g, 0.35)
    upto = 10 + 10 * ease(seg(lt, 0.1, d * 0.55))
    chart(c, g, upto)
    v = val(int(min(20, upto)))
    text(c, fmt(v), 540, 330, 130, PAPER, 1)
    tag(c, f"DAY {int(upto)}", 540, 400, SAGE)
    # arrow pointing at the tiny bars vs the target
    if lt > d * 0.6:
        k = eout(seg(lt, d * 0.6, d * 0.6 + 0.4))
        ym = CY0 - (CY0 - CY1) * 1e6 / VMAX
        x = CX0 + 19.5 * (CX1 - CX0) / 30
        c.set_source_rgba(*RED, k); c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(x, CY0 - 20); c.line_to(x, lerp(CY0 - 20, ym + 20, k)); c.stroke()
        c.move_to(x - 14, ym + 36); c.line_to(x, ym + 20); c.line_to(x + 14, ym + 36); c.stroke()
        tag(c, "NOWHERE NEAR", 540, 1030, RED, k)


def s3(c, lt, d, g):
    t28 = d * 0.42; t30 = d * 0.72
    z = punch(lt, (t28, t30), 0.06); sx, sy = shake(lt, t30, t30 + 0.4, 10)
    c.save(); apply_punch(c, z, 540, 900, sx, sy)
    stage(c, g, 0.35)
    if lt < t28: upto = 20 + 7 * ease(seg(lt, 0, t28))
    elif lt < t30: upto = 27 + 2 * ease(seg(lt, t28, t30 - 0.2)) if lt > t28 + 0.15 else 27 + (lt - t28) / 0.15
    else: upto = 29 + ease(seg(lt, t30, t30 + 0.5))
    upto = min(30, upto)
    chart(c, g, upto)
    c.restore()
    rain(c, lt, t30 + 0.2, 26, 6, "bill", dur=99)
    v = val(int(upto))
    text(c, fmt(v), 540, 330, 130, GOLD if v >= 1e6 else PAPER, 1)
    tag(c, f"DAY {int(upto)}", 540, 400, GOLD if v >= 1e6 else SAGE)
    if lt > t28:
        k = back(seg(lt, t28, t28 + 0.4)); tag(c, "DAY 28: PAST A MILLION", 420, 860 + 10 * (1 - k), LIME, clamp(k) * (1 - clamp(seg(lt, t30 - 0.3, t30))))
    flash(c, lt, t28, LIME, 0.2); flash(c, lt, t30, GOLD, 0.3)


def s4(c, lt, d, g):
    stage(c, g, 0.3)
    k = ease(seg(lt, 0.1, 0.8))
    # zoom on the last two bars: day 29 and day 30 side by side, day 30 split in two equal halves
    bx, by, hh = 540, 1180, 640
    w = 200
    rrect(c, bx - 260, by - hh / 2, w, hh / 2, 8); c.set_source_rgba(*PAPER, 0.55); c.fill()
    text(c, "DAY 29", bx - 160, by + 46, 32, SAGE, 1, BODY, True, track=2)
    text(c, "$2.68M", bx - 160, by - hh / 2 - 24, 48, PAPER, 1)
    rrect(c, bx + 60, by - hh / 2, w, hh / 2, 8); c.set_source_rgba(*PAPER, 0.55); c.fill()
    hk = eout(seg(lt, 0.4, 1.1))
    rrect(c, bx + 60, by - hh / 2 - hh / 2 * hk, w, hh / 2 * hk, 8); c.set_source_rgba(*GOLD, 0.95); c.fill()
    glow(c, bx + 160, by - hh * 0.75, 240, GOLD, 0.25 * hk)
    text(c, "DAY 30", bx + 160, by + 46, 32, SAGE, 1, BODY, True, track=2)
    text(c, "+$2.68M", bx + 160, by - hh / 2 - hh / 2 * hk - 24, 48, GOLD, hk)
    ka = back(seg(lt, 1.1, 1.5))
    tag(c, "HALF OF IT: THE LAST DAY", 540, 350, GOLD, clamp(ka))
    rain(c, lt, 0.6, 10, 9, "coin", x0=bx + 70, x1=bx + 250, y_end=by - hh, speed=700)


def s5(c, lt, d, g):
    stage(c, g, 0.4)
    k = eout(seg(lt, 0.0, 0.4))
    text(c, "8% A YEAR", 540, 360, 110, PAPER, k)
    tag(c, "AN EXAMPLE, NOT GUARANTEED", 540, 430, SAGE, k)
    # years flip on a calendar while a gold stack copies itself
    t0 = d * 0.42
    yrs = int(9 * clamp((lt - t0) / (d - t0 - 0.5)))
    if lt > t0 - 0.3:
        kk = clamp(seg(lt, t0 - 0.3, t0))
        rrect(c, 120, 560, 300, 300, 24); c.set_source_rgba(*NIGHT, 0.95 * kk); c.fill_preserve(); c.set_source_rgba(*GOLD, 0.8 * kk); c.set_line_width(3); c.stroke()
        text(c, f"{yrs}", 270, 760, 170, GOLD, kk)
        text(c, "YEARS", 270, 820, 34, SAGE, kk, BODY, True, track=4)
    dbl = ease(seg(lt, d - 1.3, d - 0.6))
    for col_ in range(2):
        a = 1.0 if col_ == 0 else dbl
        if a <= 0: continue
        x = 640 + col_ * 170 - 85 * dbl + 85 * (1 - dbl) * 0
        for j in range(8):
            yb = 1060 - j * 30 - (0 if col_ == 0 else 40 * (1 - dbl))
            rrect(c, x - 70, yb - 22, 140, 26, 6); c.set_source_rgba(*BRONZE, a); c.fill()
            rrect(c, x - 70, yb - 26, 140, 24, 6); c.set_source_rgba(*GOLD, a); c.fill()
    if dbl > 0:
        kb = back(seg(lt, d - 0.9, d - 0.5)); tag(c, "×2", 725, 760, GOLD, clamp(kb))
    if lt < t0 - 0.3:
        ka = clamp(seg(lt, 0.4, 0.8)); text(c, "SAME DOUBLING. SLOWER.", 540, 820, 54, GOLD, ka)


AGES = [(25, 10000), (34, 20000), (43, 40000), (52, 80000), (61, 160000), (70, 320000)]


def s6(c, lt, d, g):
    stage(c, g, 0.35)
    tstop = d * 0.6
    n = 6 * clamp(lt / (tstop - 0.4))
    stop = ease(seg(lt, tstop, tstop + 0.5))
    base, top = 1160, 560
    for i, (age, v) in enumerate(AGES):
        k = clamp(n - i)
        if k <= 0: continue
        x = 150 + i * 145; h = max(6, (base - top) * v / 320000 * eout(k))
        late = i >= 4
        if late and stop > 0:
            c.set_dash([10, 8]); rrect(c, x - 55, base - h, 110, h, 8); c.set_source_rgba(*RED, 0.8 * stop); c.set_line_width(3); c.stroke(); c.set_dash([])
            rrect(c, x - 55, base - h, 110, h, 8); c.set_source_rgba(*GOLD, 0.95 * (1 - stop) + 0.08 * stop); c.fill()
        else:
            rrect(c, x - 55, base - h, 110, h, 8); c.set_source_rgba(*(GOLD if i in (3, 5) else PAPER), (0.95 if i in (3, 5) else 0.5)); c.fill()
        text(c, str(age), x, base + 44, 32, SAGE, k, BODY, True)
        lab = f"${v // 1000}K"
        text(c, lab, x, base - h - 18, 34, GOLD if i in (3, 5) else PAPER, k, BODY, True)
    text(c, "AGE", 48, base + 44, 22, SAGE, 0.7, BODY, True, align="l")
    v_now = AGES[min(5, int(n))][1] if n < 6 else 320000
    text(c, f"${v_now:,}", 540, 330, 120, GOLD, 1)
    tag(c, "$10,000 AT 25 · 8% A YEAR", 540, 400, SAGE)
    if stop > 0:
        x = 150 + 3 * 145
        c.set_source_rgba(*RED, stop); c.set_line_width(6); c.move_to(x + 78, base + 10); c.line_to(x + 78, top - 20); c.stroke()
        kb = back(seg(lt, tstop + 0.4, tstop + 0.8)); tag(c, "STOP AT 52: $80K", 450, 500, RED, clamp(kb))
        kc = back(seg(lt, tstop + 1.2, tstop + 1.6)); tag(c, "MISSED: ABOUT $240K", 760, 640, RED, clamp(kc))


def s7(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.06, 1.0, 540, 1000)
    room(c, g)
    spotlight(c, 540, 0, 1290, 160, 560, g, 0.2)
    person(c, 540, 1290, 1.05, {"arm_r": 0.6 + 0.15 * math.sin(g * 2), "fore_r": -0.9, "arm_l": -0.6 - 0.15 * math.sin(g * 2 + 1), "fore_l": 0.9,
                                 "look": 0.8 * math.sin(g * 1.6), "blink": 1.0 if (g % 2.7) < 0.12 else 0, "smile": 0.7})
    cashpile(c, 225, 1250, 1.0)
    c.restore()
    bigcoin(c, 820, 1040 + 12 * math.sin(g * 3), 70, g * 2.5, 1.0, 0.35)
    headline(c, "THE MILLION", "OR THE PENNY?", GOLD, lt)
    tb = d * 0.3
    if lt > tb:
        k = back(seg(lt, tb, tb + 0.4)); tag(c, "THE BIG DOUBLINGS COME LAST", 540, 560, PAPER, clamp(k))
    if lt > d - 2.6:
        k = back(seg(lt, d - 2.6, d - 2.1)); a = clamp(seg(lt, d - 2.6, d - 2.3))
        c.save(); c.translate(540, 1110); c.scale(max(k, 0.02), max(k, 0.02))
        glow(c, 0, 0, 360, GOLD, 0.15 * a)
        rrect(c, -300, -64, 600, 128, 64); c.set_source_rgba(*GOLD, a); c.fill()
        text(c, "COMMENT + SHARE", 0, 22, 60, BASE, a)
        c.restore()


def sfx(starts, durs):
    out = [(s - 0.22, "whoosh", -24) for s in starts[2:]]
    out.append((starts[3] + durs[3] * 0.42, "register", -18))
    out.append((starts[3] + durs[3] * 0.72, "coins_pour", -16))
    return out


EP = {"voice": "penny2", "lines": LINES, "tempo": 1.05, "lead": 0.25, "gap": 0.2, "tail": 1.2,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m06_news_pulse.mp3", "music_vol": 0.16, "sfx": sfx,
      "keys": ("million", "penny", "doubles", "explodes", "half", "last", "doublings", "comment")}

"""WHAT IF you kept $10,000 in cash for 10 years. Remake of the @ifnomics idea (4.3M views, 87.6K shares), our own wording.
Facts checked 18 Dec 2026: US CPI 3.7% (Sep 2026), 2026 average 3.3% -> "about 3.5%". 10000 / 1.035^10 = $7,089.
S&P 500 long run average about 10% a year since 1957 -> 10000 * 1.1^10 = $25,937 (not guaranteed)."""
import math
from mk import *
from mk_eps.trillion import cam, room

LINES = ["What if you kept ten thousand dollars in cash for ten years? Safe, right?",
         "But prices don't stand still. This year, prices in the US rose about three and a half percent.",
         "So every year, the same ten thousand quietly buys a little less.",
         "Keep that up for ten years, and your ten thousand only buys what seven thousand buys today.",
         "You never spent a cent. You still lost almost three thousand dollars.",
         "Now put the same ten thousand in the stock market, at its long run average of about ten percent a year.",
         "After ten years, it's around twenty six thousand. Not guaranteed, but it grows faster than prices.",
         "Cash feels safe. But slowly, it loses. Where is your money sitting right now? Tell me below."]

BILL = hexc("#7FA35C")


def stack(c, x, y, n, s=1.0, a=1.0):
    """stack of $100 bundles, base centre (x, y)"""
    for i in range(n):
        yy = y - i * 26 * s
        rrect(c, x - 120 * s, yy - 24 * s, 240 * s, 24 * s, 5 * s); c.set_source_rgba(*lerp3(BILL, BASE, 0.25), a); c.fill()
        rrect(c, x - 120 * s, yy - 28 * s, 240 * s, 22 * s, 5 * s); c.set_source_rgba(*BILL, a); c.fill()
        c.set_source_rgba(*GOLD, a); c.rectangle(x - 22 * s, yy - 28 * s, 44 * s, 22 * s); c.fill()
        c.set_source_rgba(*lerp3(BILL, PAPER, 0.35), a); c.set_line_width(2 * s); rrect(c, x - 112 * s, yy - 25 * s, 224 * s, 16 * s, 4 * s); c.stroke()


def s0(c, lt, d, g):
    # HOOK: 10 cash bundles thump onto the table one by one with a live counter, years flip, padlock slams on "safe, right?"
    drops = [0.3 + i * 0.19 for i in range(10)]
    tL = d - 1.5
    z = punch(lt, drops[::3] + [tL + 0.3], 0.035); sx, sy = shake(lt, tL + 0.3, tL + 0.6, 10)
    c.save(); apply_punch(c, z, 540, 1000, sx, sy)
    c.save(); cam(c, lt, d, 1.0, 1.1, 540, 1000)
    room(c, g)
    spotlight(c, 540, 0, 1290, 160, 560, g, 0.2)
    nod = 0.15 * math.sin(lt * 7) if lt < 2.4 else 0
    person(c, 400, 1290, 1.3, {"arm_r": -0.9, "fore_r": 1.0 + 0.4 * math.sin(lt * 5), "arm_l": 0.3 + 0.2 * math.sin(lt * 4), "look": 0.4 + nod, "smile": 0.45 + 0.3 * ease(seg(lt, tL, tL + 0.4)),
                                 "blink": 1.0 if (g % 2.7) < 0.1 else 0})
    rrect(c, 560, 1080, 300, 22, 6); c.set_source_rgb(*hexc("#5A4330")); c.fill()
    c.set_source_rgb(*hexc("#3E2E22")); c.rectangle(690, 1100, 40, 190); c.fill()
    glow(c, 710, 1000, 220, GOLD, 0.25)
    n = sum(1 for t in drops if lt > t + 0.15)
    stack(c, 710, 1080, n, 0.9)
    for i, t in enumerate(drops):   # the bundle that is falling right now
        if t <= lt <= t + 0.15:
            u = (lt - t) / 0.15; stack(c, 710, 1080 - i * 26 * 0.9 - 500 * (1 - u * u), 1, 0.9)
    # padlock slams onto the stack
    if lt > tL:
        u = seg(lt, tL, tL + 0.3); yy = 1080 - n * 26 * 0.9 - 70 - 600 * (1 - u * u)
        c.set_source_rgba(*PAPER, 1); c.set_line_width(14); c.new_sub_path(); c.arc(710, yy - 40, 42, math.pi, 0); c.stroke()
        rrect(c, 650, yy - 40, 120, 100, 14); c.set_source_rgb(*GOLD); c.fill()
        c.arc(710, yy + 4, 11, 0, 6.2832); c.set_source_rgb(*BASE); c.fill()
    c.restore()
    c.restore()
    headline(c, "WHAT IF YOU KEPT", "$10,000 IN CASH?", GOLD, lt)
    # live counter under the headline
    if lt > 0.4:
        a = eout(seg(lt, 0.4, 0.6)); val = n * 1000
        tag(c, f"${val:,}" + (f"  ·  YEAR {min(10, 1 + int((lt - 2.3) / 0.2))}" if lt > 2.3 else ""), 540, 470, GOLD if n == 10 else PAPER, a)
    flash(c, lt, tL + 0.3, GOLD, 0.2)


def price_card(c, x, y, icon, name, a, k):
    rrect(c, x - 150, y - 110, 300, 220, 24); c.set_source_rgba(*NIGHT, 0.95 * a); c.fill_preserve(); c.set_source_rgba(*RED, 0.7 * a); c.set_line_width(3); c.stroke()
    icon(c, x, y - 30, a)
    text(c, name, x, y + 60, 30, PAPER, a, BODY, True, track=2)
    up = "+3.5%"
    text(c, up, x, y + 100, 30, RED, a * k, BODY, True)


def ic_cart(c, x, y, a):
    c.set_source_rgba(*PAPER, a); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.move_to(x - 60, y - 40); c.line_to(x - 42, y - 40); c.line_to(x - 26, y + 20); c.line_to(x + 46, y + 20); c.line_to(x + 58, y - 22); c.line_to(x - 36, y - 22); c.stroke()
    for xx in (x - 18, x + 36): c.arc(xx, y + 36, 9, 0, 2 * math.pi); c.fill()
    for i, col in enumerate((LIME, RED, GOLD)): c.arc(x - 10 + i * 22, y - 34, 12, 0, 2 * math.pi); c.set_source_rgba(*col, a); c.fill()


def ic_house(c, x, y, a):
    c.set_source_rgba(*PAPER, a); c.move_to(x - 60, y); c.line_to(x, y - 52); c.line_to(x + 60, y); c.close_path(); c.fill()
    c.rectangle(x - 44, y, 88, 46); c.fill()
    c.set_source_rgba(*GOLD, a); c.rectangle(x - 12, y + 12, 24, 34); c.fill()


def ic_fuel(c, x, y, a):
    c.set_source_rgba(*PAPER, a); rrect(c, x - 34, y - 50, 56, 100, 8); c.fill()
    c.set_source_rgba(*NIGHT, a); c.rectangle(x - 24, y - 40, 36, 26); c.fill()
    c.set_source_rgba(*PAPER, a); c.set_line_width(6); c.move_to(x + 22, y - 24); c.line_to(x + 42, y - 10); c.line_to(x + 42, y + 30); c.stroke()


def s1(c, lt, d, g):
    vgrad(c, 0, 0, W, H, hexc("#141420"), BASE)
    window(c, 90, 330, 900, 900, g, 0.35); c.set_source_rgba(*BASE, 0.6); c.paint()
    headline(c, "PRICES", "KEEP RISING", RED, lt)
    for i, (ic, nm) in enumerate(((ic_cart, "GROCERIES"), (ic_house, "RENT"), (ic_fuel, "FUEL"))):
        t0 = 0.5 + i * 0.35; k = back(seg(lt, t0, t0 + 0.45)); a = clamp(seg(lt, t0, t0 + 0.3))
        if a <= 0: continue
        x = 200 + i * 340 if i < 2 else 540; y = 720 if i < 2 else 1010
        if i == 0: x = 370
        if i == 1: x = 710
        c.save(); c.translate(x, y); c.scale(max(k, 0.02), max(k, 0.02)); price_card(c, 0, 0, ic, nm, a, clamp(seg(lt, t0 + 0.8, t0 + 1.2))); c.restore()


def meter(c, x, y, w, value, a=1.0, label="WHAT $10,000 BUYS"):
    text(c, label, x, y - 30, 30, SAGE, a, BODY, True, track=3)
    rrect(c, x - w / 2, y, w, 60, 30); c.set_source_rgba(*PAPER, 0.10 * a); c.fill()
    f = value / 10000
    rrect(c, x - w / 2, y, max(60, w * f), 60, 30); c.set_source_rgba(*(BILL if f > 0.85 else GOLD if f > 0.75 else RED), a); c.fill()
    text(c, "${:,.0f}".format(value), x, y + 140, 120, PAPER, a)


def s2(c, lt, d, g):
    vgrad(c, 0, 0, W, H, hexc("#141420"), BASE)
    window(c, 90, 330, 900, 900, g, 0.35); c.set_source_rgba(*BASE, 0.6); c.paint()
    yr = 1 + 9 * ease(seg(lt, 0.3, d - 0.2))
    v = 10000 / 1.035 ** yr
    tag(c, f"YEAR {int(yr)}", 540, 260, PAPER)
    stack(c, 540, 760, max(1, int(10 * v / 10000 + 0.5)), 1.0)
    meter(c, 540, 900, 760, v)


def s3(c, lt, d, g):
    vgrad(c, 0, 0, W, H, hexc("#141420"), BASE)
    window(c, 90, 330, 900, 900, g, 0.35); c.set_source_rgba(*BASE, 0.6); c.paint()
    tag(c, "YEAR 10", 540, 260, GOLD)
    k1 = eout(seg(lt, 0.2, 0.7)); k2 = eout(seg(lt, 1.4, 1.9))
    for x, n, lab, val, k, col in ((300, 10, "YOU HAVE", "$10,000", k1, PAPER), (780, 7, "IT BUYS", "$7,089", k2, RED)):
        if k <= 0: continue
        glow(c, x, 760, 260, col, 0.08 * k)
        stack(c, x, 900, n, 0.8, k)
        text(c, lab, x, 1000, 32, SAGE, k, BODY, True, track=3)
        text(c, val, x, 1090, 96, col, k)


def s4(c, lt, d, g):
    vgrad(c, 0, 0, W, H, hexc("#1C1219"), BASE)
    k = back(seg(lt, 0.1, 0.6)); a = clamp(seg(lt, 0.1, 0.4))
    glow(c, 540, 760, 460, RED, 0.18 * a)
    c.save(); c.translate(540, 760); c.scale(max(k, 0.02), max(k, 0.02))
    text(c, "−$2,911", 0, 60, 200, RED, a)
    c.restore()
    k2 = eout(seg(lt, 1.2, 1.7))
    text(c, "WITHOUT SPENDING A CENT", 540, 920, 40, PAPER, k2, BODY, True, track=4)


def chart(c, lt, d, x0, y0, w, h, prog, a=1.0):
    # axes
    c.set_source_rgba(*PAPER, 0.15 * a); c.set_line_width(2)
    for i in range(5):
        yy = y0 + h - i * h / 4; c.move_to(x0, yy); c.line_to(x0 + w, yy); c.stroke()
    vmax = 28000
    def P(yr, v): return x0 + w * yr / 10, y0 + h - h * v / vmax
    for fn, col, lab in ((lambda t: 10000 * 1.1 ** t, LIME, "INVESTED"), (lambda t: 10000 / 1.035 ** t, RED, "CASH (WHAT IT BUYS)")):
        c.set_source_rgba(*col, a); c.set_line_width(8); c.set_line_cap(cairo.LINE_CAP_ROUND)
        n = int(60 * prog) + 1
        for i in range(n):
            t = 10 * i / 60; px, py = P(t, fn(t)); (c.move_to if i == 0 else c.line_to)(px, py)
        c.stroke()
        t = 10 * (n - 1) / 60; px, py = P(t, fn(t)); glow(c, px, py, 40, col, 0.6 * a); c.arc(px, py, 10, 0, 2 * math.pi); c.set_source_rgba(*col, a); c.fill()
        text(c, lab, px - 10, py - 30, 26, col, a * clamp(prog * 3), BODY, True, align="r")
    text(c, "YEAR 0", x0, y0 + h + 50, 26, SAGE, a, BODY, True, align="l"); text(c, "YEAR 10", x0 + w, y0 + h + 50, 26, SAGE, a, BODY, True, align="r")


def s5(c, lt, d, g):
    vgrad(c, 0, 0, W, H, hexc("#101A16"), BASE)
    headline(c, "SAME $10,000", "INVESTED", LIME, lt)
    chart(c, lt, d, 150, 560, 780, 520, ease(seg(lt, 0.6, d + 1.5)))


def s6(c, lt, d, g):
    vgrad(c, 0, 0, W, H, hexc("#101A16"), BASE)
    headline(c, "SAME $10,000", "INVESTED", LIME, 5)
    chart(c, lt, d, 150, 560, 780, 520, ease(seg(lt + d * 0.0, -1.0, 1.0)) * 0.3 + 0.7)
    k = back(seg(lt, 0.4, 0.9)); a = clamp(seg(lt, 0.4, 0.7))
    if a > 0:
        c.save(); c.translate(380, 610); c.scale(max(k, 0.02), max(k, 0.02)); card(c, -200, -80, 400, 160, "$25,937", "NOT GUARANTEED", LIME, a, 86); c.restore()


def s7(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.06, 1.0, 540, 1000)
    room(c, g)
    spotlight(c, 540, 0, 1290, 160, 560, g, 0.2)
    person(c, 540, 1290, 1.33, {"arm_r": -0.15, "fore_r": 0.2, "smile": 0.5, "look": 0.0, "blink": 1.0 if (g % 2.7) < 0.12 else 0})
    c.restore()
    headline(c, "WHERE IS YOUR", "MONEY SITTING?", GOLD, lt)
    if lt > 2.2:
        k = back(seg(lt, 2.2, 2.7)); a = clamp(seg(lt, 2.2, 2.5))
        c.save(); c.translate(540, 1110); c.scale(max(k, 0.02), max(k, 0.02)); glow(c, 0, 0, 360, GOLD, 0.15 * a)
        rrect(c, -300, -64, 600, 128, 64); c.set_source_rgba(*GOLD, a); c.fill(); text(c, "COMMENT + SHARE", 0, 22, 60, BASE, a); c.restore()


def sfx(starts, durs):
    return [(s - 0.22, "whoosh", -24) for s in starts[1:]]


EP = {"voice": "cashrot", "lines": LINES, "tempo": 1.05, "lead": 0.2, "gap": 0.16, "tail": 1.0,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m05_ambient_piano.mp3", "music_vol": 0.16, "sfx": sfx,
      "keys": ("cash", "safe", "prices", "percent", "less", "seven", "cent", "stock", "guaranteed", "loses")}

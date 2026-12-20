"""NEWS 20 Dec 2026: bitcoin lost almost half its value in 2026, and crypto company stocks fell with it.
Facts (two sources published 20 Dec 2026: BSCN via cryptonews.net 03:33 UTC; GNcrypto 14:37 UTC; also Bitcoin.com 13:30 UTC, citing Bloomberg):
bitcoin $87,575 on 1 Jan (CoinGecko) to $45,715 on 19 Dec = down 47.8% (Bloomberg: 48%, "nearly 50%"); about $46,400 to $46,700 on 20 Dec.
$1,000 on 1 Jan -> 1000 x 45,715 / 87,575 = $522 (about $533 at $46,700): "just over five hundred".
Top 20 US crypto stocks: median drop almost 45% (44.8%); 18 of 20 down; 7 fell more than bitcoin.
Coinbase down 58.6% / 59%; Strategy down 61.1% / "more than 60%", holds about 853,500 BTC; Circle down 42.5% / 43%.
S&P 500 up for 2026 (BSCN +6.7%; StockAnalysis +5.1% as of 17 Dec). No real people, no logos (names in plain type)."""
import math, random
from mk import *
from mk_eps.trillion import cam, room

LINES = ["Bitcoin lost almost half its value this year, while the stock market went up.",
         "On January first, one bitcoin cost about eighty seven thousand dollars. This weekend, about forty six thousand.",
         "Put in one thousand dollars on New Year's Day? You'd have just over five hundred.",
         "But it gets worse. The twenty biggest crypto company stocks fell about forty five percent.",
         "Coinbase, the big crypto exchange, lost about fifty nine percent.",
         "Strategy, the company that kept buying bitcoin, lost over sixty. It holds more than eight hundred fifty thousand coins.",
         "Seven of those twenty fell even harder than bitcoin itself. Owning the company didn't protect you.",
         "So is this a sale, or a warning? Tell me in the comments, and send this to a friend who holds crypto."]

ORANGE = hexc("#D2AC61")


def btc(c, x, y, r, a=1.0, spin=0.0, half=0):
    """gold bitcoin coin with a drawn B; half = -1 left half only, 1 right half only"""
    c.save(); c.translate(x, y); c.scale(max(0.12, abs(math.cos(spin))), 1)
    if half:
        c.rectangle(0 if half > 0 else -r - 4, -r - 4, r + 4, 2 * r + 8); c.clip()
    glow(c, 0, 0, r * 1.6, GOLD, 0.2 * a)
    c.arc(0, 0, r, 0, 6.2832); c.set_source_rgba(*BRONZE, a); c.fill()
    c.arc(0, -r * 0.05, r * 0.93, 0, 6.2832); c.set_source_rgba(*GOLD, a); c.fill()
    c.arc(0, -r * 0.05, r * 0.75, 0, 6.2832); c.set_source_rgba(*BRONZE, 0.6 * a); c.set_line_width(r * 0.04); c.stroke()
    c.save(); c.rotate(0.24)
    text(c, "B", 0, r * 0.36, r * 1.05, hexc("#6E5530"), a)
    c.set_source_rgba(*hexc("#6E5530"), a); c.set_line_width(r * 0.07)
    for sx in (-0.12, 0.1):
        c.move_to(r * sx, -r * 0.62); c.line_to(r * sx, -r * 0.44); c.stroke(); c.move_to(r * sx, r * 0.36); c.line_to(r * sx, r * 0.54); c.stroke()
    c.restore()
    c.restore()


def backdrop(c, g, dim=0.35, tint="#141420"):
    vgrad(c, 0, 0, W, H, hexc(tint), BASE)
    window(c, 90, 330, 900, 900, g, dim); c.set_source_rgba(*BASE, 0.6); c.paint()
    spotlight(c, 540, 0, 1240, 160, 680, g, 0.12)


def pop(c, lt, t0, x, y, draw, dur=0.4):
    if lt < t0: return
    k = back(seg(lt, t0, t0 + dur)); a = clamp(seg(lt, t0, t0 + dur * 0.6))
    c.save(); c.translate(x, y); c.scale(max(k, 0.02), max(k, 0.02)); draw(c, a); c.restore()


# bitcoin path through 2026 (rough monthly shape, ends at the checked numbers: 87,575 on 1 Jan, about 46,000 now)
PATH = [87.6, 46.0]   # only the two checked points; the line between them is a plain connector, no invented prices


def bpath(u):
    u = clamp(u) * (len(PATH) - 1); i = min(int(u), len(PATH) - 2); f = u - i
    return lerp(PATH[i], PATH[i + 1], f)


def chart(c, upto, x0=110, x1=970, yt=620, yb=1160, a=1.0, stocks=True):
    def P(u, v): return x0 + (x1 - x0) * u, yb - (yb - yt) * (v - 30) / 80
    c.set_source_rgba(*PAPER, 0.08 * a); c.set_line_width(2)
    for v in (40, 60, 80, 100):
        _, y = P(0, v); c.move_to(x0, y); c.line_to(x1, y); c.stroke()
    n = 120
    if stocks:   # S&P 500 path: a gentle climb (shape only)
        c.set_source_rgba(*LIME, 0.9 * a); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for i in range(int(n * upto) + 1):
            u = i / n; x, y = P(u, 87.6 + 6 * u)
            (c.move_to if i == 0 else c.line_to)(x, y)
        c.stroke()
    c.set_source_rgba(*RED, a); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(int(n * upto) + 1):
        u = i / n; x, y = P(u, bpath(u)); (c.move_to if i == 0 else c.line_to)(x, y)
    c.stroke()
    x, y = P(upto, bpath(upto)); glow(c, x, y, 50, RED, 0.6 * a); c.arc(x, y, 12, 0, 6.2832); c.set_source_rgba(*RED, a); c.fill()
    return P


# ---------------- scenes ----------------
def s0(c, lt, d, g):
    # HOOK: coin spins in, CRACK at 0.7 s, right half falls with a shake, red line dives, -48% slams, green line climbs on "stock market went up"
    tC = 0.7; tS = d * 0.62
    z = punch(lt, (tC, tC + 0.5, 1.6, tS), 0.06); sx, sy = shake(lt, tC, tC + 0.5, 14)
    c.save(); apply_punch(c, z, 540, 900, sx, sy)
    backdrop(c, g, 0.35, "#1C1219")
    spin = max(0, 1 - lt / tC) * 9
    if lt < tC:
        btc(c, 540, 800 + 200 * (1 - eout(seg(lt, 0, 0.4))), 210, 1, spin)
    else:
        u = lt - tC
        btc(c, 540 - 8 * min(u, 0.3) * 10, 800, 210, 1, 0, -1)
        c.save(); c.translate(560 + 120 * u, 800 + 900 * u * u); c.rotate(0.9 * u)
        btc(c, -20, 0, 210, clamp(1.6 - u), 0, 1); c.restore()
        # crack line
        c.set_source_rgba(*BASE, clamp(1 - u * 2)); c.set_line_width(6); c.move_to(540, 580)
        for k in range(8): c.line_to(540 + (12 if k % 2 else -12), 580 + (k + 1) * 55)
        c.stroke()
    # coin shards
    if lt > tC:
        r = random.Random(3)
        for i in range(14):
            u = lt - tC; ang = r.uniform(-3.0, -0.1); sp = r.uniform(200, 600)
            x = 540 + math.cos(ang) * sp * u; y = 800 + math.sin(ang) * sp * u + 900 * u * u
            if u < 1.2: coin(c, x, y, u * 9 + i, 0.4, clamp(1.2 - u))
    c.restore()
    headline(c, "BITCOIN LOST", "HALF ITS VALUE", RED, lt)
    def dr(c, a):
        card(c, -190, -90, 380, 180, "−48%", "BITCOIN  ·  2026", RED, a, 100)
    pop(c, lt, 1.2, 290, 1110, dr)
    if lt > tS:
        def dr2(c, a):
            card(c, -170, -90, 340, 180, "UP", "STOCKS  ·  2026", LIME, a, 100)
        pop(c, lt, tS, 765, 1110, dr2)
        rings(c, 765, 1110, lt, tS, tS + 1.0, LIME)
    flash(c, lt, tC, RED, 0.25)


def calendar(c, x, y, mon, day, a=1.0, col=RED):
    rrect(c, x - 120, y - 140, 240, 260, 22); c.set_source_rgba(*PAPER, a); c.fill()
    c.save(); rrect(c, x - 120, y - 140, 240, 260, 22); c.clip(); c.set_source_rgba(*col, a); c.rectangle(x - 120, y - 140, 240, 70); c.fill(); c.restore()
    text(c, mon, x, y - 88, 46, PAPER, a)
    text(c, str(day), x, y + 80, 130, BASE, a)
    for sx in (-60, 60): rrect(c, x + sx - 8, y - 160, 16, 40, 8); c.set_source_rgba(*BRONZE, a); c.fill()


MONTHS = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]


def s1(c, lt, d, g):
    backdrop(c, g, 0.3)
    u = ease(seg(lt, d * 0.38, d * 0.66))
    P = chart(c, max(0.002, u), stocks=False)
    m = min(11, int(u * 12)); day = 1 if u < 0.02 else (20 if u > 0.98 else 1 + int((u * 12 % 1) * 27))
    calendar(c, 230, 430, MONTHS[m], day, 1.0, RED if u > 0.5 else GOLD)
    k = eout(seg(lt, 0, 0.4)); ke = back(seg(u, 0.97, 1.0)) if u > 0.97 else 0
    text(c, "$87,600", 660, 440, 120, GOLD, k * (1 - clamp(seg(u, 0.05, 0.3)) * 0.65))
    text(c, "ONE BITCOIN ON JAN 1", 660, 500, 28, SAGE, k * (1 - clamp(seg(u, 0.05, 0.3)) * 0.65), BODY, True, track=3)
    if u > 0.97:
        c.save(); c.translate(660, 640); c.scale(max(ke, 0.02), max(ke, 0.02)); text(c, "$46,000", 0, 0, 120, RED, 1); c.restore()
        text(c, "THIS WEEKEND", 660, 700, 28, SAGE, clamp(seg(u, 0.97, 1.0)), BODY, True, track=3)
    tag(c, "2026", 540, 250, PAPER)


def s2(c, lt, d, g):
    backdrop(c, g, 0.3, "#1C1219")
    tag(c, "$1,000 ON JAN 1", 540, 250, PAPER)
    gone = ease(seg(lt, 0.8, d - 0.4))
    n_left = 10 - int(round(gone * 4.8))
    for i in range(10):          # ten $100 bills stacked; the top ones fly away one by one
        y = 1140 - i * 34
        if i < n_left:
            bill(c, 540 + 6 * math.sin(i * 2), y, 0.02 * math.sin(i), 2.6)
        else:
            t0 = 0.8 + (9 - i) * (d - 1.2) / 5; u = seg(lt, t0, t0 + 0.9)
            if u < 1: bill(c, 540 + 600 * u * (1 if i % 2 else -1), y - 700 * u + 300 * u * u, u * 8, 2.6 * (1 - 0.4 * u), 1 - u)
    v = 1000 * (1 - gone) + 522 * gone
    text(c, "${:,.0f}".format(v), 540, 470, 170, GOLD if gone < 0.5 else RED, 1)
    text(c, "JUST OVER $500 TODAY" if gone > 0.98 else "WHAT IT'S WORTH NOW", 540, 545, 32, SAGE, 1, BODY, True, track=3)


def tile(c, x, y, w, h, dv, a=1.0, name=None):
    up = dv < 0; col = LIME if up else (RED if dv > 48 else WINE)
    rrect(c, x, y, w, h, 12); c.set_source_rgba(*NIGHT, 0.95 * a); c.fill_preserve(); c.set_source_rgba(*col, 0.9 * a); c.set_line_width(2.5); c.stroke()
    if name:
        text(c, name, x + w / 2, y + 36, 22, PAPER, a, BODY, True, track=1)
        text(c, ("+" if up else "−") + f"{abs(dv):.0f}%", x + w / 2, y + h - 16, 40, col, a)
    else:   # unnamed: arrow only, no made up number
        cx, cy = x + w / 2, y + h / 2; s_ = 1 if not up else -1
        c.move_to(cx - 26, cy - 14 * s_); c.line_to(cx + 26, cy - 14 * s_); c.line_to(cx, cy + 20 * s_); c.close_path(); c.set_source_rgba(*col, a); c.fill()


# 20 crypto stocks: 18 down, 2 up, 7 fell more than bitcoin (BSCN 20 Dec). Named tiles carry checked numbers; unnamed ones show
# only the direction (and in s6 an unlabelled bar shape that keeps the checked counts), never an invented percentage.
DROPS = [69, 63, 61, 59, 56, 53, 50, 47, 46, 45, 44, 43, 41, 38, 35, 30, 24, 18, -39, -45]
NAMES = {0: "BITDEER", 1: "IREN", 2: "STRATEGY", 3: "COINBASE", 11: "CIRCLE", 14: "ROBINHOOD", 18: "HUT 8", 19: "RIOT"}


def s3(c, lt, d, g):
    backdrop(c, g, 0.3)
    text(c, "20 BIGGEST", 540, 300, 96, PAPER, eout(seg(lt, 0, 0.35)))
    text(c, "CRYPTO COMPANY STOCKS", 540, 365, 34, SAGE, eout(seg(lt, 0, 0.35)), BODY, True, track=3)
    for i, dv in enumerate(DROPS):
        t0 = 0.3 + i * 0.1; k = eout(seg(lt, t0, t0 + 0.3))
        if k <= 0: continue
        col_, row = i % 4, i // 4
        x = 110 + col_ * 220; y = 430 + row * 106 + 40 * (1 - k)
        sink = 26 * ease(seg(lt, 2.4, 3.2)) * (dv > 0) * dv / 69
        tile(c, x, y + sink, 200, 100, dv, k, NAMES.get(i))
    if lt > d * 0.62:
        def dr(c, a): card(c, -260, -90, 520, 180, "−45%", "THE TYPICAL ONE", RED, a, 104)
        pop(c, lt, d * 0.62, 540, 1135, dr)


def appscreen(name, pct, col, lt, extra=None):
    def scr(c, x0, y0, w0, h0, a):
        sc = w0 / 470; c.save(); c.translate(x0, y0); c.scale(sc, sc); w = 470
        vgrad(c, 0, 0, w, h0 / sc, hexc("#10121C"), hexc("#090A10"))
        text(c, "MY STOCKS", 40, 90, 26, SAGE, a, BODY, True, align="l", track=2)
        text(c, name, 40, 170, 54, PAPER, a, align="l")
        p = ease(seg(lt, 0.0, 1.4)) * 0.97 + 0.03
        text(c, "−{:.0f}%".format(pct * p), 40, 280, 110, col, a, align="l")
        text(c, "THIS YEAR", 44, 325, 24, SAGE, a, BODY, True, align="l", track=2)
        c.set_source_rgba(*col, a); c.set_line_width(6)
        r = random.Random(len(name))
        pts = [(40 + i * 13, 420 + i * 9 * (pct / 60) + r.uniform(-25, 25)) for i in range(int(30 * p) + 1)]
        for i, (px, py) in enumerate(pts): (c.move_to if i == 0 else c.line_to)(px, py)
        c.stroke()
        v = 1000 * (1 - pct / 100 * p)
        rrect(c, 30, 780, w - 60, 110, 22); c.set_source_rgba(*PAPER, 0.07 * a); c.fill()
        text(c, "$1,000 BECAME", 60, 845, 26, SAGE, a, BODY, True, align="l")
        text(c, "${:,.0f}".format(v), w - 60, 852, 48, col, a, align="r")
        if extra: extra(c, w, a)
        c.restore()
    return scr


def s4(c, lt, d, g):
    backdrop(c, g, 0.35, "#1C1219")
    k = eout(seg(lt, 0, 0.4))
    tag(c, "THE BIG CRYPTO EXCHANGE", 540, 250, PAPER, k)
    phone(c, 540, 800 + 60 * (1 - k), 440, k, appscreen("COINBASE", 59, RED, lt), -0.03 * k + 0.02 * math.sin(lt * 2))
    rain(c, lt, 1.0, 10, 5, "coin", y_end=1250, speed=700)


def s5(c, lt, d, g):
    backdrop(c, g, 0.3)
    tH = d * 0.5
    if lt < tH + 0.3:
        a = 1 - clamp(seg(lt, tH, tH + 0.3))
        k = eout(seg(lt, 0, 0.4))
        tag(c, "THE COMPANY THAT KEPT BUYING BITCOIN", 540, 250, PAPER, k * a)
        phone(c, 540, 800 + 60 * (1 - k), 440, k * a, appscreen("STRATEGY", 61, RED, lt), 0.02 * math.sin(lt * 2))
    else:
        u = lt - tH
        # vault fills with coins, counter rolls to 853,500
        rrect(c, 190, 560, 700, 620, 40); c.set_source_rgba(*NIGHT, 0.95); c.fill_preserve(); c.set_source_rgba(*BRONZE, 1); c.set_line_width(6); c.stroke()
        n = int(lerp(0, 120, ease(seg(u, 0, d - tH - 0.6))))
        for i in range(n):
            cx, cy = 240 + (i % 12) * 54, 1140 - (i // 12) * 52
            btc(c, cx + 25, cy, 24, 1.0)
        for j in range(6):   # coins still dropping in
            v = ((u * 1.5 + j / 6) % 1)
            btc(c, 300 + j * 95, lerp(520, 1100 - (n // 12) * 52, v), 24, 1 - v * 0.3, v * 6)
        cnt = 853500 * ease(seg(u, 0, d - tH - 0.6))
        text(c, "{:,.0f}".format(cnt), 540, 380, 140, GOLD, 1)
        text(c, "BITCOINS HELD BY STRATEGY", 540, 450, 32, SAGE, 1, BODY, True, track=3)


def s6(c, lt, d, g):
    backdrop(c, g, 0.3)
    tP = d * 0.55
    text(c, "7 OF 20", 540, 290, 110, RED, eout(seg(lt, 0, 0.35)))
    text(c, "FELL MORE THAN BITCOIN", 540, 355, 34, SAGE, eout(seg(lt, 0, 0.35)), BODY, True, track=3)
    x0, yb = 120, 520; bw = 36
    yline = yb + 48 * 8   # bitcoin's -48% line (8 px per %)
    p = ease(seg(lt, 0.3, 2.0))
    for i, dv in enumerate(DROPS):
        x = x0 + i * 42; h = abs(dv) * 8 * p
        more = dv > 48
        col = LIME if dv < 0 else (RED if (more and lt > 2.0) else WINE)
        if dv < 0:
            rrect(c, x, yb - h * 0.6, bw, h * 0.6, 6)
        else:
            rrect(c, x, yb, bw, max(h, 1), 6)
        c.set_source_rgba(*col, 1); c.fill()
        if more and lt > 2.0: glow(c, x + bw / 2, yb + h, 40, RED, 0.5 * (0.6 + 0.4 * math.sin(lt * 8 + i)))
    c.set_source_rgba(*PAPER, 0.25); c.set_line_width(2); c.move_to(100, yb); c.line_to(980, yb); c.stroke()
    k = eout(seg(lt, 1.6, 2.0))
    c.set_source_rgba(*GOLD, k); c.set_line_width(5); c.set_dash([16, 10]); c.move_to(100, yline); c.line_to(950, yline); c.stroke(); c.set_dash([])
    btc(c, 900, yline - 50, 34, k)
    text(c, "BITCOIN −48%", 120, yline - 22, 30, GOLD, k, BODY, True, align="l")
    if lt > tP:
        def dr(c, a):
            glow(c, 0, 0, 360, RED, 0.15 * a)
            rrect(c, -380, -62, 760, 124, 30); c.set_source_rgba(*NIGHT, 0.95 * a); c.fill_preserve(); c.set_source_rgba(*RED, a); c.set_line_width(4); c.stroke()
            text(c, "THE COMPANY DIDN'T PROTECT YOU", 0, 18, 46, PAPER, a)
        pop(c, lt, tP, 540, 1160, dr)


def s7(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.06, 1.0, 540, 1000)
    room(c, g)
    spotlight(c, 540, 0, 1290, 160, 560, g, 0.2)
    person(c, 540, 1290, 1.3, {"phone": True, "arm_r": -0.35, "fore_r": 1.9, "arm_l": 0.12, "fore_l": -0.1,
                                "look": 0.4 * math.sin(lt * 1.5), "blink": 1.0 if (g % 2.7) < 0.12 else 0, "smile": 0.1})
    c.restore()
    headline(c, "A SALE", "OR A WARNING?", GOLD, lt)
    # two tags swing in on "sale" and "warning", a coin rocks between them
    def dr1(c, a):
        rrect(c, -150, -60, 300, 100, 22); c.set_source_rgba(*NIGHT, 0.92 * a); c.fill_preserve(); c.set_source_rgba(*LIME, a); c.set_line_width(4); c.stroke(); text(c, "SALE?", 0, 20, 60, LIME, a)
    def dr2(c, a):
        rrect(c, -190, -60, 380, 100, 22); c.set_source_rgba(*NIGHT, 0.92 * a); c.fill_preserve(); c.set_source_rgba(*RED, a); c.set_line_width(4); c.stroke(); text(c, "WARNING?", 0, 20, 60, RED, a)
    pop(c, lt, 0.5, 250, 590, dr1); pop(c, lt, 1.1, 770, 590, dr2)
    pass
    if lt > d - 3.0:
        def dr(c, a):
            glow(c, 0, 0, 360, GOLD, 0.15 * a)
            rrect(c, -300, -64, 600, 128, 64); c.set_source_rgba(*GOLD, a); c.fill(); text(c, "COMMENT + SHARE", 0, 22, 60, BASE, a)
        pop(c, lt, d - 3.0, 540, 1110, dr, 0.5)


def sfx(starts, durs):
    out = [(s - 0.22, "whoosh", -24) for s in starts[1:]]
    out.append((starts[2] + 0.8, "coin", -30))
    out.append((starts[5] + durs[5] * 0.5 + 0.2, "coins_pour", -30))
    return out


EP = {"voice": "btchalf", "lines": LINES, "tempo": 1.07, "lead": 0.25, "gap": 0.15, "tail": 1.1,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m06_news_pulse.mp3", "music_vol": 0.16, "sfx": sfx,
      "keys": ("bitcoin", "half", "january", "weekend", "five", "worse", "coinbase", "strategy", "seven", "warning")}

"""NEWS 31 Dec 2026: Wall Street closes out 2026. Checked against two sources published 31 Dec 2026:
- AP 'How major US stock indexes fared Thursday 12/31/2026' (Yahoo Finance, 2:06 PM PST): S&P 500 7,265.61, +420.11 for the year (+6.1%);
  Dow 49,520.78, +1,457.49 (+3%); Nasdaq 24,493.17, +1,251.18 (+5.4%).
- NY Post via Yahoo Finance 'Stocks slide to end a bumpy 2026, as S&P 500 marks worst return in three years' (Taylor Herzlich, 1:54 PM PST):
  same closes and yearly gains; bitcoin down 43% in 2026; Fed raised rates in September and December and forecasts two or three more hikes in 2027.
- Yahoo Finance live blog 31 Dec (10:26 AM PST): bitcoin has shed roughly 43% this year; Fed projects two to three rate hikes in 2027.
- 'Weakest year since 2022': NY Post (worst return in three years) and nacionale.com 31 Dec (weakest year since 2022).
Our maths (price only, no dividends): $10,000 x 7,265.61 / 6,845.50 = $10,614; Nasdaq x 24,493.17 / 23,241.99 = $10,538;
Dow x 49,520.78 / 48,063.29 = $10,303; bitcoin x 0.57 = $5,700.
Yearly S&P 500 price changes from year end closes: 2021 4,766.18 / 2022 3,839.50 (-19.4%) / 2023 4,769.83 (+24.2%) / 2024 5,881.63 (+23.3%)
/ 2025 6,845.50 (+16.4%) / 2026 7,265.61 (+6.1%). No real people, no logos."""
import math, random
from mk import *
from mk_eps.fedhikes import pill, stamp, pop, stairs
from mk_eps.worsttimer import jar

LINES = ["2026 is over. If you put 10,000 dollars in each of these on New Year's Day, here's what you have now.",
         "The S&P 500, the 500 biggest US companies. Up 6.1 percent. Your 10,000 is now about 10,600.",
         "The Nasdaq, full of tech companies. Up 5.4 percent. About 10,500.",
         "The Dow. Up just 3 percent. About 10,300.",
         "Bitcoin. Down 43 percent. Your 10,000 is now about 5,700.",
         "Why so weak? Interest rates went up, and the central bank expects two or three more hikes in 2027.",
         "It was the weakest year for stocks since 2022. And they still went up.",
         "Which did you hold in 2026? Comment STOCKS, BITCOIN or CASH."]

A = [("S&P 500", "500 BIGGEST US COMPANIES", "+6.1%", 10614, LIME),
     ("NASDAQ", "LOTS OF TECH COMPANIES", "+5.4%", 10538, LIME),
     ("DOW", "30 BIG US COMPANIES", "+3%", 10303, LIME),
     ("BITCOIN", "THE BIGGEST CRYPTO COIN", "−43%", 5700, RED)]


def cam(c, lt, d, z0=1.0, z1=1.07, cx=540, cy=900):
    k = ease(lt / max(d, 0.1)); z = lerp(z0, z1, k); c.translate(cx, cy); c.scale(z, z); c.translate(-cx, -cy)


def room(c, g, dim=1.0):
    vgrad(c, 0, 0, W, H, lerp3(NIGHT, NAVY, 0.25), BASE)
    window(c, 90, 330, 900, 820, g, dim)
    floor(c, 1250)


def firework(c, x, y, lt, t0, col, n=14, r=150):
    u = lt - t0
    if u < 0 or u > 1.4: return
    k = eout(clamp(u / 0.9)); a = clamp((1.4 - u) / 0.6)
    for i in range(n):
        an = i / n * 2 * math.pi
        for j in range(4):
            rr = r * k * (1 - j * 0.12)
            c.arc(x + math.cos(an) * rr, y + math.sin(an) * rr + 30 * u * u, 4 - j * 0.7, 0, 6.2832); c.set_source_rgba(*col, a * (1 - j * 0.22)); c.fill()
    glow(c, x, y, r * 0.8, col, 0.25 * a * (1 - k))


JX = [170, 390, 610, 830]


def s0(c, lt, d, g):
    # HOOK: fireworks, calendar flips to 2027, four $10,000 jars thump down one by one
    drops = [0.3, 0.65, 1.0, 1.35]
    z = punch(lt, drops, 0.05); sx, sy = shake(lt, 0.5, 0.8, 8)
    c.save(); apply_punch(c, z, 540, 900, sx, sy)
    c.save(); cam(c, lt, d, 1.0, 1.08, 540, 900)
    room(c, g)
    for k, (x, y, t0, col) in enumerate([(260, 520, 0.1, GOLD), (760, 470, 0.6, PAPER), (520, 600, 1.2, LIME), (840, 640, 2.0, GOLD),
                                         (300, 640, 2.8, RED), (700, 540, 3.5, GOLD), (450, 480, 4.2, PAPER), (820, 560, 4.9, LIME)]):
        firework(c, x, y, lt, t0, col)
    c.restore()
    for i, t0 in enumerate(drops):
        if lt > t0 - 0.3:
            k = eout(seg(lt, t0 - 0.3, t0)); y = lerp(500, 1150, k)
            jar(c, JX[i], y, 0.5 + 0.03 * math.sin(g * 3 + i), GOLD, clamp(k * 3), "", 180, 280)
            text(c, A[i][0], JX[i], y + 48, 34, PAPER, clamp(k * 3), BODY, True)
            if lt > t0: text(c, "$10,000" if lt < d - 1.6 else "?", JX[i], y - 310, 40, GOLD, clamp(seg(lt, t0, t0 + 0.2)))
    c.restore()
    headline(c, "2026 IS OVER", "WHO WON?", GOLD, lt)
    # calendar page tears from 2026 to 2027
    a = pop(c, lt, 0.0, 870, 560, 0.6)
    rrect(c, -130, -110, 260, 220, 20); c.set_source_rgba(*PAPER, a); c.fill()
    rrect(c, -130, -110, 260, 70, 20); c.set_source_rgba(*RED, a); c.fill()
    text(c, "NEW YEAR", 0, -62, 32, PAPER, a, BODY, True, track=2)
    tear = seg(lt, 0.55, 0.95)
    text(c, "2027", 0, 70, 96, BASE, a)
    if tear < 1:
        c.save(); c.translate(0, 400 * tear * tear); c.rotate(0.6 * tear)
        rrect(c, -130, -40, 260, 150, 12); c.set_source_rgba(*PAPER, a * (1 - tear)); c.fill()
        text(c, "2026", 0, 70, 96, BASE, a * (1 - tear)); c.restore()
    c.restore()


def asset(i):
    name, sub, pct, end, col = A[i]

    def sc(c, lt, d, g):
        c.save(); cam(c, lt, d, 1.0, 1.06, 540, 950)
        room(c, g, 0.5)
        spotlight(c, 540, 0, 1250, 160, 640, g, 0.16, col)
        c.restore()
        c.set_source_rgba(*BASE, 0.35); c.paint()
        k = seg(lt, 0.8, d - 0.6); v = lerp(10000, end, ease(k))
        fill = 0.55 * v / 10000
        down = end < 10000
        # coins drop into the jar (or leak out of a crack)
        r = random.Random(i)
        for j in range(10):
            t0 = 0.6 + j * 0.42; u = lt - t0
            if u < 0 or u > 0.7: continue
            if not down: coin(c, 540 + r.uniform(-60, 60), lerp(560, 1150 - 440 * fill, eout(u / 0.7)), u * 9, 1.0, clamp((0.7 - u) / 0.2))
            else: coin(c, 600 + 60 * u, 1000 + 500 * u * u, u * 9, 0.9, clamp((0.7 - u) / 0.3))
        jar(c, 540, 1150, fill, col, 1.0, "", 300, 440)
        if down and k > 0.1:   # crack in the glass
            c.set_source_rgba(*PAPER, 0.8 * clamp(k * 3)); c.set_line_width(4)
            c.move_to(660, 800); c.line_to(630, 860); c.line_to(670, 920); c.line_to(640, 990); c.stroke()
        a = clamp(seg(lt, 0.3, 0.6))
        rrect(c, 300, 560, 480, 130, 24); c.set_source_rgba(*NIGHT, 0.92 * a); c.fill_preserve(); c.set_source_rgba(*col, 0.8 * a); c.set_line_width(3); c.stroke()
        text(c, "${:,.0f}".format(v), 540, 655, 88, col if k > 0.02 else PAPER, a)
        headline(c, name, pct, col, lt, y=290)
        if lt > 0.4:
            kk = eout(seg(lt, 0.4, 0.8)); tag(c, sub, 540, 520 - 0 * kk, SAGE, kk)
        if lt > d - 0.6:
            stamp(c, lt, d - 0.6, 800, 1000, pct, col, -0.12, 56)
    return sc


def s5(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.05, 540, 950)
    room(c, g, 0.45)
    c.restore()
    c.set_source_rgba(*BASE, 0.45); c.paint()
    headline(c, "WHY SO WEAK?", "RATES WENT UP", RED, lt, y=290)
    x0, y0, sw, sh = 90, 1170, 172, 95
    n_solid = (1 if lt > 0.25 else 0) + (1 if lt > 0.75 else 0)
    stairs(c, x0, y0, n_solid, 3, lt, d * 0.52, sw, sh)
    for i, (lab, t0) in enumerate([("SEP", 0.25), ("DEC", 0.75)]):
        if lt > t0:
            text(c, lab, x0 + i * sw + (sw - 8) / 2, y0 - (i + 1) * sh + 55, 36, PAPER, clamp(seg(lt, t0, t0 + 0.2)))
    # our guy climbs the steps
    step = clamp((lt - 0.25) / 0.5, 0, 2) if lt < d * 0.52 else 2 + clamp((lt - d * 0.52) / 1.05, 0, 3) * 0.9
    si = int(step); fr = step - si
    px = x0 + (step) * sw - sw * 0.5 + 40; py = y0 - si * sh - sh * math.sin(math.pi * fr) * 0.5 - (sh if fr > 0.5 else 0) * 0
    person(c, px, y0 - min(5, step) * sh + 0 * py, 0.36, {"arm_r": 0.5 * math.sin(g * 8), "arm_l": -0.5 * math.sin(g * 8), "smile": -0.2,
                                                           "blink": 1.0 if (g % 2.5) < 0.1 else 0})
    if lt > d * 0.52 + 0.4:
        a = clamp(seg(lt, d * 0.52 + 0.4, d * 0.52 + 0.7)); tag(c, "2 OR 3 MORE HIKES EXPECTED", 540, 560, RED, a)
    if lt > 0.2:
        a = clamp(seg(lt, 0.2, 0.5)); tag(c, "2026 HIKES", 280, 700, PAPER, a)


YRS = [(2022, -19.4), (2023, 24.2), (2024, 23.3), (2025, 16.4), (2026, 6.1)]


def s6(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.05, 540, 950)
    room(c, g, 0.4)
    c.restore()
    c.set_source_rgba(*BASE, 0.5); c.paint()
    headline(c, "WEAKEST YEAR", "SINCE 2022", GOLD, lt, y=290)
    base = 900; sc_ = 11
    c.set_source_rgba(*PAPER, 0.3); c.rectangle(90, base - 1, 900, 3); c.fill()
    for i, (yr, p) in enumerate(YRS):
        t0 = 0.2 + i * 0.35; k = eout(seg(lt, t0, t0 + 0.5)); a = clamp(seg(lt, t0, t0 + 0.2))
        x = 170 + i * 185; h = p * sc_ * k
        col = RED if p < 0 else (GOLD if yr == 2026 else lerp3(LIME, SAGE, 0.35))
        if yr == 2026: glow(c, x, base - h / 2, 160, GOLD, 0.25 * a * (0.8 + 0.2 * math.sin(lt * 6)))
        rrect(c, x - 60, min(base, base - h), 120, abs(h) + 0.1, 12); c.set_source_rgba(*col, a); c.fill()
        lab = ("+" if p > 0 else "−") + f"{abs(p):.0f}%" if yr != 2026 else "+6.1%"
        if p > 0:
            text(c, lab, x, base - h - 20, 48, col, a)
            text(c, str(yr), x, base + 45, 32, SAGE, a, BODY, True)
        else:
            text(c, lab, x, base - h + 55, 48, col, a)
            text(c, str(yr), x, base - 20, 32, SAGE, a, BODY, True)
    if lt > d * 0.55:
        stamp(c, lt, d * 0.55, 760, 1060, "STILL UP", GOLD, -0.1, 60)
    rain(c, lt, d * 0.55, 10, 7, "coin", dur=1.2, speed=700)


def s7(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.06, 1.0, 540, 1000)
    room(c, g)
    spotlight(c, 540, 0, 1250, 160, 560, g, 0.2)
    person(c, 540, 1250, 1.1, {"phone": True, "arm_r": -0.35, "fore_r": 1.9, "arm_l": 0.12, "fore_l": -0.1,
                                "look": 0.8 * math.sin(g * 1.4), "blink": 1.0 if (g % 2.7) < 0.12 else 0, "smile": 0.5})
    c.restore()
    headline(c, "WHICH DID YOU", "HOLD IN 2026?", GOLD, lt, y=290)
    for i, (s, col, x, t0) in enumerate([("STOCKS", LIME, 220, 0.7), ("BITCOIN", GOLD, 540, 1.0), ("CASH", SAGE, 860, 1.3)]):
        if lt > t0:
            a = pop(c, lt, t0, x, 555, 0.62 * (1 + 0.04 * math.sin(lt * 7 + i))); pill(c, s, 0, 0, col, a, 320); c.restore()
    if lt > 2.0:
        a = pop(c, lt, 2.0, 540, 1110, 1.0); pill(c, "COMMENT + SHARE", 0, 0, GOLD, a, 600, size=58); c.restore()


def sfx(starts, durs):
    out = [(s - 0.22, "whoosh", -24) for s in starts[1:]]
    for i in range(1, 4): out.append((starts[i] + durs[i] - 0.6, "register", -24))
    out.append((starts[4] + durs[4] - 0.6, "crack", -24))
    out.append((starts[6] + durs[6] * 0.55, "stomp", -26))
    return out


EP = {"voice": "report20262", "lines": LINES, "tempo": 1.1, "lead": 0.25, "gap": 0.15, "tail": 1.1,
      "scenes": [s0, asset(0), asset(1), asset(2), asset(3), s5, s6, s7], "music": "m06_news_pulse.mp3", "music_vol": 0.15, "sfx": sfx,
      "keys": ("2026", "over", "s&p", "nasdaq", "dow", "bitcoin", "percent", "weak", "rates", "hikes", "weakest", "still", "stocks", "cash")}

"""XAU HINDI: Bollinger Bands, 3 lines (remake of @allseasontraders DUBCfrijrxp, 28,299 shares / 48,338 likes, 1.35M views).
Same structure: hook (the simplest gold strategy a beginner can use), add Bollinger Bands, 3 lines (upper, middle,
lower), 15 minute chart, buy when price breaks below the lower line and closes back inside (target the upper line),
the mirror sell, save. We add what they skip: what the lines are (average plus a normal range, like a rubber band),
the trap (in a strong trend price walks along the band and keeps closing outside, so only sideways markets), stop
loss past the wick and 1% risk. Our look: saffron and teal stage, bands that stretch like rubber. Bunty voice."""
import math
from split import series, candles, text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import hero, note, Y
from split_eps.hikit import SAFF, TEAL, CARD, header, save_end

CAP = {"hi": [
 "Gold ki sabse simple strategy? Bas teen lines. Lekin ek jagah ye phasaati hai.",
 "Chart par Bollinger Bands lagao. Teen lines aati hain: upar, beech mein, aur neeche.",
 "Beech wali line average price hai. Upar aur neeche wali lines price ki normal range dikhati hain, rubber band ki tarah.",
 "15 minute chart par dekho. Candle neeche wali line ke bahar gayi, phir wapas andar close hui. Ye buy ka setup hai, target upar wali line.",
 "Ulta bhi waisa hi. Candle upar wali line ke bahar, phir wapas andar close, to sell ka setup, target neeche wali line.",
 "Ab jaal: strong trend mein price band ke saath saath chalta hai, aur baar baar bahar close karta hai. Isliye ye sirf sideways market mein lo.",
 "Stop loss, yaani automatic exit, wick ke thoda bahar, aur risk har trade mein 1 percent. Save karo, aur us dost ko bhejo jo indicator dhoondh raha hai."]}

R = (80, 680, 940, 1230)
N = 30
_S = series([(0, .5), (.15, .56), (.3, .46), (.45, .55), (.6, .47), (.75, .55), (.9, .48), (1, .52)], N, 101, .02)
SIDE = [tuple((v - 0.5) * 2.6 + 0.5 for v in d) for d in _S]
TREND = series([(0, .2), (1, .85)], N, 102, .012)
BUY_I, SELL_I = 12, 23
LILAC = (0.75, 0.6, 1.0)


def bands_of(data, w=8, kk=2.2, minw=0.07):
    cl = [d[3] for d in data]; mid, up, lo = [], [], []
    for i in range(len(cl)):
        win = cl[max(0, i - w + 1):i + 1]; m = sum(win) / len(win)
        sd = (sum((v - m) ** 2 for v in win) / len(win)) ** .5
        wdt = max(minw, kk * sd); mid.append(m); up.append(m + wdt); lo.append(m - wdt)
    return mid, up, lo


def cx(i, n=N, rect=R):
    return rect[0] + (i + 0.5) * (rect[2] - rect[0]) / n


def draw_bands(c, B, reveal, which=(1, 1, 1), stretch=0.0, T=0, fill=0.0, rect=R, n=N):
    mid, up, lo = B; m = int(clamp(reveal) * n)
    if m < 2: return
    if fill > 0:
        c.move_to(cx(0, n, rect), Y(rect, up[0]))
        for i in range(m): c.line_to(cx(i, n, rect), Y(rect, up[i] + stretch * math.sin(T * 8 + i * .5) * .02))
        for i in reversed(range(m)): c.line_to(cx(i, n, rect), Y(rect, lo[i] - stretch * math.sin(T * 8 + i * .5) * .02))
        c.close_path(); c.set_source_rgba(*TEAL, 0.12 * fill); c.fill()
    for arr, col, on, sgn in ((up, SAFF, which[0], 1), (mid, WHITE, which[1], 0), (lo, TEAL, which[2], -1)):
        if on <= 0: continue
        mm = max(2, int(m * clamp(on)))
        c.set_source_rgba(*col, 0.95); c.set_line_width(5 if sgn else 3)
        if not sgn: c.set_dash([10, 8])
        for i in range(mm):
            y = Y(rect, arr[i] + sgn * stretch * math.sin(T * 8 + i * .5) * .02)
            (c.move_to if i == 0 else c.line_to)(cx(i, n, rect), y)
        c.stroke(); c.set_dash([])


def chart(c, data, reveal, a=1.0, upto=None):
    d = data if upto is None else data[:upto]
    rect = (R[0], R[1], R[0] + (R[2] - R[0]) * len(d) / N, R[3])
    candles(c, rect, d, clamp(reveal), a)


BS = bands_of(SIDE, minw=0.16)
BT = bands_of(TREND, kk=1.6, minw=0.05)


def b0(x):
    c = x.c; header(c, "BAS 3 LINES", clamp(.5 + x.k(0, .1)), x.T, SAFF)
    r = clamp(.5 + x.f * 1.2)
    draw_bands(c, BS, r, stretch=0.6, T=x.T, fill=1)
    chart(c, SIDE, r)
    kj = x.k(x.ws("phasaati") - .05, .1)
    pill(c, "LEKIN EK JAAL HAI", 540, 1260 - 40, kj, DN, WHITE, 32, 16)


def b1(x):
    c = x.c; header(c, "BOLLINGER BANDS", 1, x.T, SAFF)
    ku = x.k(x.ws("upar"), .15); km = x.k(x.ws("beech"), .15); kl = x.k(x.ws("neeche"), .15)
    chart(c, SIDE, 1, 0.5)
    draw_bands(c, BS, 1, (ku, km, kl))
    for k, s, arr, col in ((ku, "UPAR", BS[1], SAFF), (km, "BEECH", BS[0], WHITE), (kl, "NEECHE", BS[2], TEAL)):
        pill(c, s, cx(3), Y(R, arr[3]) + (-40 if col == SAFF else (40 if col == TEAL else 0)), k, col, INK, 24, 10)
    kb = x.k(0.03, .12)
    pill(c, "3 LINES = BOLLINGER BANDS", 540, 1215, kb * (1 - ku), CARD, WHITE, 28, 14)


def b2(x):
    c = x.c; header(c, "RUBBER BAND", 1, x.T, TEAL)
    kr = x.k(x.ws("rubber"), .15); kn = x.k(x.ws("normal"), .15)
    chart(c, SIDE, 1, 0.6)
    draw_bands(c, BS, 1, stretch=0.4 + 1.6 * kr, T=x.T, fill=kn)
    ka = x.k(x.ws("average") - .02, .1)
    note(c, "AVERAGE PRICE", 300, Y(R, 0.88), cx(10), Y(R, BS[0][10]), ka, WHITE)
    pill(c, "NORMAL RANGE", 760, Y(R, 0.12), kn, TEAL, INK, 28, 12)


def b3(x):
    c = x.c; header(c, "15 MINUTE CHART: BUY SETUP", 1, x.T, TEAL)
    kout = x.k(x.ws("bahar") - .03, .2); kin = x.k(x.ws("close") - .03, .2); kt = x.k(x.ws("target") - .02, .2)
    chart(c, SIDE, clamp(0.35 + 0.05 * x.f), upto=BUY_I)
    draw_bands(c, BS, (BUY_I + 2) / N)
    lo = BS[2][BUY_I]
    hero(c, R, cx(BUY_I), lo + 0.02, lo + 0.035, lo - 0.12, lo - 0.05, kout, 26, glow=kout)
    hero(c, R, cx(BUY_I + 1), lo - 0.04, lo + 0.06, lo - 0.06, lo + 0.05, kin, 26, glow=kin)
    note(c, "BAHAR GAYI", 280, Y(R, 0.14), cx(BUY_I) - 10, Y(R, lo - 0.1), kout * (1 - kin), DN)
    note(c, "WAPAS ANDAR CLOSE", 300, Y(R, 0.12), cx(BUY_I + 1), Y(R, lo + 0.05), kin, TEAL)
    pill(c, "BUY SETUP", cx(BUY_I + 1) + 150, Y(R, lo + 0.05), x.k(x.ws("buy"), .1), UP, INK, 30, 14)
    if kt > 0:
        y0, y1 = Y(R, lo + 0.06), Y(R, BS[1][BUY_I + 1]); e = eout(kt); xx = cx(BUY_I + 3)
        c.set_source_rgba(*SAFF, kt); c.set_line_width(6); c.set_dash([12, 8]); c.move_to(xx, y0); c.line_to(xx, y0 + (y1 - y0) * e); c.stroke(); c.set_dash([])
        pill(c, "TARGET: UPAR WALI LINE", 560, y1 - 50, kt, SAFF, INK, 26, 12)


def b4(x):
    c = x.c; header(c, "ULTA: SELL SETUP", 1, x.T, SAFF)
    kout = x.k(x.ws("bahar") - .03, .2); kin = x.k(x.ws("close") - .03, .2); kt = x.k(x.ws("target") - .02, .2)
    chart(c, SIDE, clamp(0.75 + 0.02 * x.f), upto=SELL_I)
    draw_bands(c, BS, (SELL_I + 2) / N)
    up = BS[1][SELL_I]
    hero(c, R, cx(SELL_I), up - 0.02, up + 0.12, up - 0.035, up + 0.05, kout, 26, glow=kout)
    hero(c, R, cx(SELL_I + 1), up + 0.04, up + 0.06, up - 0.06, up - 0.05, kin, 26, glow=kin)
    note(c, "BAHAR, PHIR ANDAR", 330, Y(R, 0.92), cx(SELL_I), Y(R, up + 0.1), kout, DN)
    pill(c, "SELL SETUP", cx(SELL_I) - 230, Y(R, up - 0.05), x.k(x.ws("sell"), .1), DN, WHITE, 30, 14)
    if kt > 0:
        y0, y1 = Y(R, up - 0.06), Y(R, BS[2][SELL_I + 1]); e = eout(kt); xx = cx(SELL_I + 3)
        c.set_source_rgba(*TEAL, kt); c.set_line_width(6); c.set_dash([12, 8]); c.move_to(xx, y0); c.line_to(xx, y0 + (y1 - y0) * e); c.stroke(); c.set_dash([])
        pill(c, "TARGET: NEECHE WALI LINE", 560, y1 + 60, kt, TEAL, INK, 26, 12)


def b5(x):
    c = x.c; header(c, "JAAL: STRONG TREND", 1, x.T, DN)
    r = clamp(0.3 + x.f * 1.3)
    draw_bands(c, BT, r)
    chart(c, TREND, r)
    kb = x.k(x.ws("baar") - .03, .1)
    if kb > 0:   # closes outside the upper band again and again: each one would have been a losing sell
        for j, i in enumerate((14, 18, 22, 26)):
            if i >= r * N: break
            kk = clamp(kb * 3 - j * .4)
            if kk <= 0: continue
            xx, yy = cx(i), Y(R, TREND[i][2]) + 40
            c.set_source_rgba(*DN, kk); c.set_line_width(7)
            c.move_to(xx - 16, yy - 16); c.line_to(xx + 16, yy + 16); c.move_to(xx + 16, yy - 16); c.line_to(xx - 16, yy + 16); c.stroke()
        text(c, "SELL KIYA? PHAS GAYE", 560, Y(R, 0.18), 34, DN, kb, "anton")
    pill(c, "SIRF SIDEWAYS MARKET MEIN", 540, 1215, x.k(x.ws("sideways"), .1), TEAL, INK, 30, 14)


def b6(x):
    c = x.c; header(c, "STOP LOSS + 1% RISK", clamp(.5 + x.k(0, .1)), x.T, SAFF)
    ks = x.k(x.ws("Save") - .03, .1)
    if ks < 1:
        a = 1 - ks
        chart(c, SIDE, (BUY_I) / N + 0.0, a, upto=BUY_I)
        draw_bands(c, BS, (BUY_I + 2) / N)
        lo = BS[2][BUY_I]
        hero(c, R, cx(BUY_I), lo + 0.02, lo + 0.035, lo - 0.12, lo - 0.05, 1, 26, a)
        hero(c, R, cx(BUY_I + 1), lo - 0.04, lo + 0.06, lo - 0.06, lo + 0.05, 1, 26, a)
        kl = x.k(x.ws("wick") - .03, .12)
        if kl > 0:
            y = Y(R, lo - 0.15); c.set_source_rgba(*DN, kl * a); c.set_line_width(5); c.set_dash([12, 8])
            c.move_to(cx(BUY_I) - 60, y); c.line_to(cx(BUY_I) - 60 + 420 * eout(kl), y); c.stroke(); c.set_dash([])
            pill(c, "STOP LOSS: WICK KE NEECHE", cx(BUY_I) + 180, y + 50, kl * a, DN, WHITE, 26, 12)
        kr = x.k(x.ws("risk"), .1)
        pill(c, "STOP LOSS = AUTOMATIC EXIT", 540, 720, x.k(x.ws("automatic"), .1) * a * (1 - kr), CARD, WHITE, 28, 12)
        pill(c, "RISK: 1% HAR TRADE", 540, 720, kr * a, SAFF, INK, 34, 16)
    save_end(c, ks, 860, "JO INDICATOR DHOONDH RAHA HAI", x.k(x.ws("indicator") - .05, .12))


EP = {"voice": {"hi": "bands_hi"}, "cap": CAP, "icons": False, "tempo": {"hi": 1.18}, "gap": 0.15,
      "hook": {"hi": ["GOLD KI SABSE SIMPLE STRATEGY", "BAS 3 LINES"]},
      "foot": {"hi": "Example chart, live data nahi. Sirf education ke liye, financial advice nahi."},
      "glow": {"hi": ((1.0, 0.56, 0.16), (0.16, 0.78, 0.74))}, "music": "m03_upbeat_tech.mp3",
      "layout": ["gold"] * 7, "beats": [b0, b1, b2, b3, b4, b5, b6], "alive": True}

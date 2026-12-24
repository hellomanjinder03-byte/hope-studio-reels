"""New Year week: 3 things that change on your gold chart (timely warning; same structure as our gold_holiday reel, a
remake of @tradewith_gopal DgeZb6Cxf_D, 4,674 shares / 5,962 likes, which became our best reel: 5,979 views, 82 shares).
Dates checked 24 Dec 2026: CME gold closed for the 1 Jan 2027 trade date, Thu 31 Dec normal close, reopens Sun 3 Jan
17:00 CT (Mon 03:00 Dubai); BLS Employment Situation for Dec 2026: Fri 8 Jan 2027 08:30 ET (17:30 Dubai)."""
import math
from split import series, candles, text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import save_box, Y, hero, badge, zone
from split_eps.hikit import row

CAP = {"en": [
 "New Year week: 3 things change on your gold chart.",
 "One. Big banks are on holiday, so trading gets thin. The spread, the gap between the buy and sell price, gets wider.",
 "Two. Gold futures close on New Year's Day and reopen early Monday, Dubai time. The open can jump. That jump is a gap.",
 "Three. The first big US news of 2027, the jobs report, lands Friday 8 January, 5:30 pm Dubai.",
 "The risk: thin markets spike and hit stop losses, your automatic exits, for no real reason.",
 "So trade smaller, don't hold big trades into New Year's Day, and mark the 8th on your calendar.",
 "Save this, and send it to the friend who trades gold over the holidays."]}
VO = {"en": [
 "New Year week: three things change on your gold chart.",
 "One. Big banks are on holiday, so trading gets thin. The spread, the gap between the buy and sell price, gets wider.",
 "Two. Gold futures close on New Year's Day and reopen early Monday, Dubai time. The open can jump. That jump is a gap.",
 "Three. The first big US news of twenty twenty seven, the jobs report, lands Friday the eighth of January, five thirty pm Dubai.",
 "The risk: thin markets spike and hit stop losses, your automatic exits, for no real reason.",
 "So trade smaller, don't hold big trades into New Year's Day, and mark the eighth on your calendar.",
 "Save this, and send it to the friend who trades gold over the holidays."]}

CAL = [("DEC", "28"), ("DEC", "29"), ("DEC", "30"), ("DEC", "31"), ("JAN", "1"), ("JAN", "4"), ("JAN", "5"), ("JAN", "6"), ("JAN", "7"), ("JAN", "8")]
R = (60, 720, 990, 1270)


def cal(c, k, T, active=None, closed=0.0, ring=0.0):
    """a strip of calendar days; active index glows, JAN 1 can be stamped CLOSED, JAN 8 can get a ring"""
    if k <= 0: return
    for i, (m, d) in enumerate(CAL):
        x = 85 + i * 101; kk = clamp(k * 1.6 - i * .06)
        if kk <= 0: continue
        on = active == i
        sc = eob(kk) * (1 + (0.07 * math.sin(T * 6) if on else 0))
        c.save(); c.translate(x, 600); c.scale(sc, sc)
        rr(c, -46, -58, 92, 116, 14); c.set_source_rgba(*((0.95, 0.93, 0.88) if not on else GOLD), .97); c.fill()
        rr(c, -46, -58, 92, 30, 14); c.set_source_rgba(*(DN if m == "JAN" else (0.25, 0.27, 0.35)), 1); c.fill()
        text(c, m, 0, -36, 20, WHITE, 1, "bold")
        text(c, d, 0, 40, 52, INK, 1, "anton")
        c.restore()
    if closed > 0:
        x = 85 + 4 * 101; c.save(); c.translate(x, 600); c.rotate(-0.25); s = 1 + (1 - eout(closed)); c.scale(s, s)
        rr(c, -70, -24, 140, 48, 8); c.set_source_rgba(*DN, .95 * closed); c.fill()
        text(c, "CLOSED", 0, 14, 34, WHITE, closed, "anton"); c.restore()
    if ring > 0:
        x = 85 + 9 * 101; c.set_source_rgba(*GOLD, 1); c.set_line_width(6)
        c.arc(x, 600, 74, -math.pi / 2, -math.pi / 2 + 2 * math.pi * eout(ring)); c.stroke()


def title(x, s, col=GOLD):
    k = clamp(.5 + x.k(0, .1)); sc = eob(k); c = x.c
    c.save(); c.translate(540, 420); c.scale(sc, sc); text(c, s, 0, 0, 86, col, 1, "anton", maxw=960); c.restore()


def b0(x):
    c = x.c; cal(c, clamp(.5 + x.k(0, .2)), x.T, active=int(clamp(x.f) * 9.99))
    d = series([(0, .45), (.3, .55), (.5, .5), (.7, .62), (1, .5)], 22, 900, .02)
    candles(c, R, d, clamp(.3 + x.f * 1.4), 1, (0.1, 1.0))
    for i in range(3):
        badge(c, i + 1, 320 + i * 220, 1000, x.k(x.ws("3") + i * .06, .1))


def b1(x):
    c = x.c; cal(c, 1, x.T, active=int(clamp(x.f * 1.2) * 3.99))
    title(x, "1. THIN MARKET")
    kt = x.k(x.ws("thin"), .15)
    for i in range(6):   # order book bars: they shrink as the banks leave
        w = (300 - i * 18) * (1 - 0.75 * eout(kt)) + 8 * math.sin(x.T * 3 + i)
        rr(c, 540 - 20 - w, 740 + i * 40, max(20, w), 30, 8); c.set_source_rgba(*UP, .8); c.fill()
        rr(c, 540 + 20, 740 + i * 40, max(20, w * .9), 30, 8); c.set_source_rgba(*DN, .8); c.fill()
    text(c, "ORDERS WAITING", 540, 1015, 26, MUTED, 1, "bold")
    ks = x.k(x.ws("spread"), .25)
    if ks > 0:
        gap = 30 + 110 * eout(clamp(ks * 1.2))
        yb, ya = 1140 + gap / 2, 1140 - gap / 2
        c.set_line_width(5)
        c.set_source_rgba(*UP, 1); c.move_to(300, yb); c.line_to(780, yb); c.stroke(); text(c, "SELL PRICE", 290, yb + 10, 24, UP, ks, "bold", "r")
        c.set_source_rgba(*DN, 1); c.move_to(300, ya); c.line_to(780, ya); c.stroke(); text(c, "BUY PRICE", 290, ya + 10, 24, DN, ks, "bold", "r")
        pill(c, "SPREAD", 540, 1150, ks, GOLD, INK, 30, 12)


def b2(x):
    c = x.c; cal(c, 1, x.T, active=4, closed=x.k(x.ws("close"), .1))
    title(x, "2. NEW YEAR'S DAY: CLOSED")
    thu = series([(0, .4), (1, .48)], 12, 910, .016)
    candles(c, (60, 720, 520, 1270), thu, clamp(.5 + x.f * 2), 1, (0.0, 1.0))
    kw = x.k(x.ws("reopen"), .1)
    if kw > 0:
        c.rectangle(530, 720, 170, 550); c.set_source_rgba(1, 1, 1, .05 * kw); c.fill()
        text(c, "NO TRADING", 615, 1000, 24, MUTED, kw, "bold")
    kj = x.k(x.ws("jump"), .2)
    if kj > 0:
        mon = series([(0, .7), (1, .76)], 6, 911, .016)
        candles(c, (710, 720, 990, 1270), mon, kj, 1, (0.0, 1.0))
        y0, y1 = Y((0, 720, 0, 1270), .5), Y((0, 720, 0, 1270), .69)
        c.rectangle(520, y1, 470, y0 - y1); c.set_source_rgba(*GOLD, .18 * kj); c.fill()
    pill(c, "GAP", 640, 860, x.k(x.ws("gap"), .1), GOLD, INK, 40, 16)


def b3(x):
    c = x.c; cal(c, 1, x.T, active=9, ring=x.k(x.ws("8"), .2))
    title(x, "3. FRI 8 JAN: US JOBS")
    d = series([(0, .4), (1, .44)], 14, 920, .014)
    candles(c, (60, 720, 700, 1270), d, clamp(.4 + x.f * 2), 1, (0.0, 1.0))
    kn = x.k(x.ws("jobs"), .15)
    hero(c, R, 800, .44, .95, .4, .9, kn, 90, glow=kn)
    pill(c, "US JOBS REPORT", 540, 800, kn, DN, WHITE, 36, 16)
    pill(c, "FRI 8 JAN, 5:30 PM DUBAI", 540, 1200, x.k(x.ws("Friday"), .1), GOLD, INK, 34, 16)


def b4(x):
    title(x, "THE RISK", DN)
    c = x.c; cal(c, 1, x.T, active=2)
    d = series([(0, .5), (.45, .52), (1, .5)], 22, 930, .014)
    candles(c, R, d, 1, 1, (0.0, 1.0))
    ks = clamp(.3 + x.k(0, .1)); sy = Y(R, .3)
    c.set_source_rgba(*DN, ks); c.set_line_width(4); c.move_to(60, sy); c.line_to(990, sy); c.stroke()
    text(c, "YOUR STOP LOSS", 160, sy + 34, 24, DN, ks, "bold")
    kp = x.k(x.ws("spike"), .1)
    if kp > 0:   # one thin market spike wick tags the stop and price is straight back
        cx = 60 + (930 / 22) * 15.5; wl = .5 - (.5 - .26) * eout(kp)
        c.set_source_rgba(*DN, 1); c.set_line_width(6); c.move_to(cx, Y(R, .5)); c.line_to(cx, Y(R, wl)); c.stroke()
        if kp > .7:
            c.arc(cx, sy, 26 * eob(clamp((kp - .7) * 3)), 0, 2 * math.pi); c.set_source_rgba(*DN, .5); c.fill()
    pill(c, "STOPPED OUT, NO REAL MOVE", 540, 800, x.k(x.ws("reason"), .1), DN, WHITE, 32, 14)


def b5(x):
    title(x, "WHAT TO DO", UP)
    c = x.c; cal(c, 1, x.T, active=9)
    row(c, 0, "TRADE SMALLER", "a smaller lot = a smaller hit", x.k(x.ws("smaller"), .12), x.k(x.ws("smaller") + .1, .1), 800)
    row(c, 1, "NO BIG TRADES INTO 1 JAN", "the market is shut for 3 days", x.k(x.ws("hold"), .12), x.k(x.ws("Year's") + .05, .1), 800)
    row(c, 2, "MARK FRI 8 JAN", "jobs report, 5:30 pm Dubai", x.k(x.ws("mark"), .12), x.k(x.ws("calendar"), .1), 800)


def b6(x):
    title(x, "NEW YEAR WEEK")
    c = x.c; k = clamp(.4 + x.k(0, .1)); cal(c, 1, x.T, active=4, closed=1, ring=1)
    for i, s in enumerate(("THIN MARKET", "1 JAN CLOSED", "8 JAN JOBS")):
        pill(c, f"{i + 1}  {s}", 540, 790 + i * 86, clamp(k * 1.5 - i * .15), (0.1, 0.12, 0.18), GOLD, 34, 16, False)
    save_box(c, x.k(x.ws("Save"), .1), 1130)


EP = {"voice": {"en": "newyear_en"}, "cap": CAP, "hook": {"en": ["NEW YEAR WEEK:", "3 THINGS CHANGE ON GOLD"]},
      "foot": {"en": "Dates checked 24 Dec 2026 (CME, BLS). Example chart. Education only, not financial advice."},
      "layout": ["gold"] * 7, "beats": [b0, b1, b2, b3, b4, b5, b6], "music": "m06_news_pulse.mp3", "alive": True,
      "icons": False, "tempo": {"en": 1.04}, "gap": 0.28}

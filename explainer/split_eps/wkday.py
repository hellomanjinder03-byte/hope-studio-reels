"""Gold by weekday (remake of @thetraderkaushik DOI0RXTDGyq, 61,325 shares / 103,542 likes, 2.24M views).
Their wordless 55 s hand drawn list (Mon range, Tue breakouts, Wed trend, Thu reversal, Fri fake breakouts and traps)
kept as the same 5 day structure on our live gold chart: a day strip on top, each day plays its typical shape and gets a
one word stamp, plus a where it fails beat (news breaks the pattern) and a recap card 'save this before Monday'."""
import math
from split import series, candles, text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import zone, save_box, Y, hero, note

CAP = {"en": [
 "Gold often has a different mood on each weekday.",
 "Monday is often quiet. Big traders are just back, so price drifts sideways.",
 "Tuesday often brings the breakout: price leaves Monday's range and picks a side.",
 "Wednesday, that trend often keeps going. Trade with it, not against it.",
 "Thursday, moves often turn. That's a reversal: price changes direction.",
 "Friday brings fake breakouts. Price pokes past a level, hits the stop losses, the automatic exits, then snaps back.",
 "Where it fails: big news like a jobs report breaks the pattern. It's a habit, not a rule.",
 "Save this before Monday, and share it with the friend who trades gold every day."]}
VO = {"en": CAP["en"]}

DAYS = ["MON", "TUE", "WED", "THU", "FRI"]
WORD = ["RANGE", "BREAKOUT", "TREND", "REVERSAL", "TRAP"]
WCOL = [MUTED, UP, UP, GOLD, DN]
PATHS = [
    [(0, .5), (.2, .57), (.4, .45), (.6, .56), (.8, .46), (1, .52)],
    [(0, .45), (.35, .52), (.45, .44), (.55, .5), (1, .86)],
    [(0, .28), (.3, .45), (.45, .4), (.7, .64), (.8, .6), (1, .84)],
    [(0, .3), (.5, .82), (1, .32)],
    [(0, .4), (.45, .66), (.55, .78), (.65, .6), (1, .36)],
]
DATA = [series(p, 26, 300 + i, .016) for i, p in enumerate(PATHS)]


def strip(c, active, k, T, words=False):
    """the MON to FRI day chips above the chart"""
    if k <= 0: return
    for i, d in enumerate(DAYS):
        x = 160 + i * 190; on = i == active
        sc = eob(clamp(k * 1.4 - i * .08)) * (1 + (0.06 * math.sin(T * 6) if on else 0))
        if sc <= 0: continue
        c.save(); c.translate(x, 600); c.scale(sc, sc)
        rr(c, -80, -42, 160, 84, 18)
        c.set_source_rgba(*(GOLD if on else (0.12, 0.13, 0.18)), .97); c.fill_preserve()
        c.set_source_rgba(*(GOLD if on else (0.3, 0.3, 0.36)), 1); c.set_line_width(3); c.stroke()
        text(c, d, 0, 16, 44, INK if on else WHITE, 1, "anton")
        c.restore()
        if words:
            text(c, WORD[i], x, 680, 22, WCOL[i], clamp(k * 2 - i * .2), "bold", maxw=170)


R0 = (60, 720, 990, 1270)


def stamp(c, s, col, k, x=540, y=800):
    if k <= 0: return
    sc = 1 + 1.2 * (1 - eout(k)); c.save(); c.translate(x, y); c.rotate(-0.08); c.scale(sc, sc)
    font_sz = 74; from split import font
    font(c, font_sz, "anton"); w = c.text_extents(s)[4]
    rr(c, -w / 2 - 28, -64, w + 56, 92, 14); c.set_source_rgba(.02, .02, .05, .85 * k); c.fill_preserve()
    c.set_source_rgba(*col, k); c.set_line_width(6); c.stroke()
    text(c, s, 0, 12, font_sz, col, k, "anton"); c.restore()


FULL = ["MONDAY", "TUESDAY", "WEDNESDAY", "THURSDAY", "FRIDAY"]
nz = lambda v: (v - .15) / .85


def day(x, i, kst):
    c = x.c
    strip(c, i, 1, x.T)
    kt = clamp(.5 + x.k(0, .1)); sc = eob(kt)
    c.save(); c.translate(540, 440); c.scale(sc, sc)
    text(c, FULL[i], 0, 0, 120, GOLD, 1, "anton"); c.restore()
    text(c, "GOLD BY WEEKDAY", 540, 290, 34, MUTED, kt, "bold")
    candles(c, R0, DATA[i], clamp(0.3 + x.f * 1.1), 1, (0.15, 1.0))
    stamp(c, WORD[i], WCOL[i] if WCOL[i] != MUTED else WHITE, kst, 540, 1180)


def b0(x):
    c = x.c; strip(c, -1, clamp(.5 + x.k(0, .2)), x.T, words=True)
    for i in range(5):   # five mini charts, one per day, all playing at once
        x0 = 75 + i * 190; r = (x0, 760, x0 + 170, 1150)
        rr(c, x0 - 6, 740, 182, 430, 14); c.set_source_rgba(1, 1, 1, .04); c.fill()
        candles(c, r, DATA[i][::2], clamp(.3 + x.f * 1.6 - i * .12), 1, (0.2, 0.95))
    k = x.k(x.ws("mood"), .1)
    pill(c, "ONE WEEK, FIVE MOODS", 540, 1230, k, GOLD, INK, 34, 16)


def b1(x):
    c = x.c; day(x, 0, x.k(x.ws("sideways"), .12))
    zone(c, (60, 720, 990, 1270), nz(.43), nz(.6), MUTED, x.k(x.ws("drifts"), .25), "MONDAY'S RANGE")
    pill(c, "BIG TRADERS JUST BACK", 540, 780, x.k(x.ws("Big"), .1), (0.12, 0.13, 0.18), WHITE, 28, 14, False)


def b2(x):
    c = x.c; r = R0
    zone(c, (60, 720, 990, 1270), nz(.42), nz(.54), MUTED, 1, "MONDAY'S RANGE", 0.0)
    day(x, 1, x.k(x.ws("breakout"), .12))
    if x.k(x.ws("picks"), .1) > 0:
        pill(c, "PICKS A SIDE", 760, 760, x.k(x.ws("picks"), .1), UP, INK, 30, 14)


def b3(x):
    c = x.c; day(x, 2, x.k(x.ws("trend"), .12))
    k = x.k(x.ws("keeps"), .4)
    if k > 0:   # trend line under the rising lows
        c.set_source_rgba(*UP, .9); c.set_line_width(6)
        x0, y0 = 90, Y(R0, (0.22 - .15) / .85); x1 = 90 + 860 * eout(k); y1 = y0 + (Y(R0, (0.78 - .15) / .85) - y0) * eout(k)
        c.move_to(x0, y0); c.line_to(x1, y1); c.stroke()
    pill(c, "WITH IT, NOT AGAINST IT", 540, 770, x.k(x.ws("Trade"), .1), UP, INK, 30, 14)


def b4(x):
    c = x.c; day(x, 3, x.k(x.ws("reversal"), .12))
    k = x.k(x.ws("turn"), .2)
    if k > 0:
        c.set_source_rgba(*GOLD, .95); c.set_line_width(7)
        c.arc(530, Y(R0, (0.86 - .15) / .85) + 20, 70, -math.pi / 2, -math.pi / 2 + 2 * math.pi * eout(k)); c.stroke()
    pill(c, "PRICE CHANGES DIRECTION", 540, 1250, x.k(x.ws("price"), .1), GOLD, INK, 30, 14)


def b5(x):
    c = x.c; lv = Y(R0, (0.7 - .15) / .85)
    kl = clamp(.4 + x.k(0, .15))
    c.set_source_rgba(*WHITE, .8 * kl); c.set_line_width(4); c.set_dash([14, 8]); c.move_to(60, lv); c.line_to(60 + 930 * eout(kl), lv); c.stroke(); c.set_dash([])
    text(c, "LEVEL", 120, lv - 14, 24, WHITE, kl, "bold")
    ks = x.k(x.ws("stop"), .1)
    pop = x.k(x.ws("snaps"), .05)
    for j in range(7):   # stop losses sitting above the level, they pop when price pokes through
        sx = 420 + j * 34; sy = lv - 40 - (j % 2) * 26
        if ks > 0 and pop <= 0:
            c.arc(sx, sy, 11 * eob(clamp(ks * 2 - j * .1)), 0, 2 * math.pi); c.set_source_rgba(*DN, .95); c.fill()
        elif pop > 0:
            c.arc(sx, sy - 40 * pop, 11 * (1 - pop) + 1, 0, 2 * math.pi); c.set_source_rgba(*DN, .6 * (1 - pop)); c.fill()
    if ks > 0:
        text(c, "STOP LOSSES", 520, lv - 110, 24, DN, ks, "bold")
    day(x, 4, x.k(x.ws("fake"), .12))


def title(c, s, k, col=GOLD, size=96):
    sc = eob(k); c.save(); c.translate(540, 440); c.scale(sc, sc); text(c, s, 0, 0, size, col, 1, "anton", maxw=960); c.restore()


def b6(x):
    c = x.c; strip(c, -1, 1, x.T); title(c, "WHERE IT FAILS", clamp(.5 + x.k(0, .1)), DN)
    d = series([(0, .45), (.5, .52), (1, .48)], 16, 377, .016)
    candles(c, (60, 720, 640, 1270), d, clamp(.3 + x.f * 2), 1, (0.15, 1.0))
    kn = x.k(x.ws("jobs"), .12)
    hero(c, (60, 720, 990, 1270), 760, .5, .97, .45, .93, kn, 90, glow=kn)
    pill(c, "NEWS DAY", 760, 760, kn, DN, WHITE, 32, 16)
    pill(c, "A HABIT, NOT A RULE", 540, 1200, x.k(x.ws("habit"), .1), GOLD, INK, 36, 18)


def b7(x):
    c = x.c; ka = clamp(.4 + x.k(0, .15)); title(c, "SAVE BEFORE MONDAY", ka, GOLD, 84)
    for i in range(5):
        k = clamp(ka * 1.6 - i * .14); y = 640 + i * 92
        if k <= 0: continue
        dx = 80 * (1 - eout(k))
        rr(c, 170 + dx, y - 38, 740, 76, 18); c.set_source_rgba(.08, .09, .13, .96 * k); c.fill()
        text(c, DAYS[i], 250 + dx, y + 16, 44, GOLD, k, "anton")
        text(c, WORD[i], 640 + dx, y + 16, 44, WCOL[i] if WCOL[i] != MUTED else WHITE, k, "anton")
    save_box(c, x.k(x.ws("Save"), .1), 1170, "SAVE + SHARE")


EP = {"voice": {"en": "wkday_en"}, "cap": CAP, "hook": {"en": ["GOLD HAS A MOOD", "FOR EVERY WEEKDAY"]},
      "foot": {"en": "Example charts of common habits, not live data. Education only, not financial advice."},
      "layout": ["gold"] * 8, "beats": [b0, b1, b2, b3, b4, b5, b6, b7], "music": "m02_lofi_focus.mp3", "alive": True,
      "icons": False}

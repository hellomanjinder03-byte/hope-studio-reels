"""London box + two EMA cross, target = next pivot (remake of @fyipruthviraj DL2UYBtyshc, 20,183 shares / 29,356 likes,
836K views, Marathi original). Same structure: 5 minute gold chart, only the London session box, EMA 22 and EMA 55,
pivot points as targets; fast crosses above slow in the box = buy setup to the next pivot up, below = sell setup to the
next pivot down, no cross = skip the day. Ours: the box lights up with its Dubai hours (LuxAlgo style London session
07:00 to 16:00 UTC = 11:00 to 20:00 Dubai all year), the two lines race and cross with a spark, the pivot ladder slides
in, and we ADD what the original leaves out: the stop past the last swing, 1% risk, and the sideways day where
crossovers fake out. No 'people charge 1 lakh' claims. English, Brian calm."""
import math
from split import series, candles, text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import Y, save_box

CAP = {"en": [
 "Two lines cross inside the London box: trade. No cross: no trade.",
 "Five minute gold chart. Shade only the London hours, about eleven to eight, Dubai time.",
 "Add two EMAs, average price lines. Twenty two is fast, fifty five is slow.",
 "Fast crosses above slow inside the box? Buyers took over. That's the buy setup.",
 "Target: the next pivot above, a level built from yesterday's high, low and close.",
 "Crosses below? The mirror sell, down to the pivot below. No cross? Skip the day.",
 "Add what it leaves out: a stop past the last swing, and risk one percent of your account. Sideways days fake crosses.",
 "Save this before London opens, and share it with a friend who trades gold."]}

R = (70, 700, 930, 1220)
N = 40
B0, B1 = 10, 37                      # London box, candle index range
R1, P, S1 = .84, .55, .2             # pivot ladder (example values)
BLUE = (0.35, 0.62, 1.0)
PINK = (1.0, 0.45, 0.7)

UPDAY = series([(0, .5), (.25, .43), (.42, .36), (.5, .42), (.62, .55), (.8, .72), (1, .86)], N, 501, .013)
DNDAY = [(1 - o, 1 - l, 1 - h, 1 - c) for o, h, l, c in series([(0, .5), (.25, .43), (.42, .36), (.5, .42), (.62, .55), (.8, .72), (1, .86)], N, 502, .013)]
FLAT = series([(0, .4), (.5, .5), (1, .58)], N, 503, .01)
CHOP = series([(0, .5), (.15, .6), (.3, .42), (.45, .62), (.6, .4), (.75, .6), (.9, .44), (1, .55)], N, 504, .012)


def ema(data, n, seed_v=None):
    a = 2 / (n + 1); v = seed_v if seed_v is not None else data[0][3]; out = []
    for o, h, l, c in data:
        v = v + a * (c - v); out.append(v)
    return out


def cx(i): return R[0] + (i + .5) * (R[2] - R[0]) / N


def line(c, vals, col, rev, k=1.0, w=6):
    n = int(rev * N)
    if n < 2 or k <= 0: return
    c.set_source_rgba(*col, k); c.set_line_width(w); c.set_line_cap(1)
    c.move_to(cx(0), Y(R, vals[0]))
    for i in range(1, n): c.line_to(cx(i), Y(R, vals[i]))
    c.stroke()


def lbox(c, k, T, hours=True):
    if k <= 0: return
    xa, xb = cx(B0) - 12, cx(B1) + 12; w = (xb - xa) * eout(k)
    c.rectangle(xa, R[1] - 10, w, R[3] - R[1] + 10); c.set_source_rgba(*BLUE, .10 + .03 * math.sin(T * 3)); c.fill()
    c.set_source_rgba(*BLUE, .7 * k); c.set_line_width(3); c.rectangle(xa, R[1] - 10, w, R[3] - R[1] + 10); c.stroke()
    text(c, "LONDON", xa + 16, R[1] + 30, 30, BLUE, k, "anton", "l")
    if hours: text(c, "11:00 to 20:00 DUBAI", xa + 16, R[1] + 62, 22, WHITE, k, "bold", "l")


def ladder(c, k, which=("R1", "P", "S1")):
    for i, (nm, v) in enumerate((("R1", R1), ("P", P), ("S1", S1))):
        if nm not in which: continue
        kk = clamp(k * 1.6 - i * .2)
        if kk <= 0: continue
        y = Y(R, v); x0 = R[2] - (R[2] - R[0]) * eout(kk)
        c.set_source_rgba(*GOLD, .85 * kk); c.set_line_width(3); c.set_dash([12, 8]); c.move_to(x0, y); c.line_to(R[2], y); c.stroke(); c.set_dash([])
        text(c, "PIVOT " + nm, R[2] - 10, y - 12, 24, GOLD, kk, "bold", "r")


def chart(x, data, rev, kl=1.0, kbox=1.0, show_lines=True):
    c = x.c
    lbox(c, kbox, x.T)
    candles(c, R, data, rev, .9, (0.0, 1.0))
    if show_lines:
        f, s = ema(data, 5), ema(data, 12)
        line(c, s, PINK, rev, kl); line(c, f, BLUE, rev, kl)
        return f, s
    return None, None


def cross_idx(f, s, down=False):
    for i in range(B0, B1):
        if (not down and f[i - 1] <= s[i - 1] and f[i] > s[i]) or (down and f[i - 1] >= s[i - 1] and f[i] < s[i]):
            return i
    return None


def spark(c, i, v, k, col):
    if k <= 0: return
    x0, y0 = cx(i), Y(R, v)
    c.set_source_rgba(*col, 1 - k * .6); c.set_line_width(5)
    for j in range(8):
        a = j * math.pi / 4; r0 = 18 + 50 * eout(k)
        c.move_to(x0 + r0 * .5 * math.cos(a), y0 + r0 * .5 * math.sin(a)); c.line_to(x0 + r0 * math.cos(a), y0 + r0 * math.sin(a)); c.stroke()
    c.arc(x0, y0, 14, 0, 2 * math.pi); c.set_source_rgba(*GOLD, 1); c.fill()


def legend(c, k):
    if k <= 0: return
    for i, (s, col) in enumerate((("EMA 22 FAST", BLUE), ("EMA 55 SLOW", PINK))):
        x0 = 210 + i * 380
        c.set_source_rgba(*col, k); c.set_line_width(8); c.move_to(x0 - 70, 640); c.line_to(x0 - 20, 640); c.stroke()
        text(c, s, x0, 650, 30, col, k, "anton", "l")


def b0(x):
    c = x.c; rev = clamp(.45 + x.f * .8)
    f, s = chart(x, UPDAY, rev)
    i = cross_idx(f, s)
    if i and rev * N > i: spark(c, i, f[i], clamp(rev * N - i) * .7, UP)
    pill(c, "CROSS = TRADE", 540, 640, x.k(x.ws("trade"), .1), UP, INK, 34, 16)
    pill(c, "NO CROSS = NO TRADE", 540, 1180, x.k(x.ws("No"), .1), (0.12, 0.13, 0.18), WHITE, 32, 16, False)


def b1(x):
    c = x.c; rev = clamp(.3 + x.f * 1.4)
    chart(x, UPDAY, rev, 0, x.k(x.ws("London"), .3), False)
    pill(c, "5 MINUTE CHART", 540, 640, clamp(.5 + x.k(0, .1)), GOLD, INK, 34, 16)
    kc = x.k(x.ws("eleven"), .15)
    if kc > 0:   # a little clock that spins from 11 to 8
        cx0, cy0 = 880, 1100; ang = -math.pi / 2 + (11 + 9 * eout(clamp(kc * 1.2))) / 12 * 2 * math.pi
        c.arc(cx0, cy0, 60, 0, 2 * math.pi); c.set_source_rgba(.05, .06, .1, .95); c.fill_preserve(); c.set_source_rgba(*BLUE, kc); c.set_line_width(4); c.stroke()
        c.set_source_rgba(*WHITE, kc); c.set_line_width(5); c.move_to(cx0, cy0); c.line_to(cx0 + 44 * math.cos(ang), cy0 + 44 * math.sin(ang)); c.stroke()


def b2(x):
    c = x.c; kf = x.k(x.ws("Twenty"), .3); ks = x.k(x.ws("fifty"), .3)
    lbox(c, 1, x.T); candles(c, R, UPDAY, 1, .55, (0.0, 1.0))
    f, s = ema(UPDAY, 5), ema(UPDAY, 12)
    line(c, f, BLUE, kf); line(c, s, PINK, ks)
    legend(c, x.k(x.ws("EMAs"), .1))
    pill(c, "EMA = AVERAGE PRICE LINE", 540, 1180, x.k(x.ws("average"), .1), GOLD, INK, 30, 14)


def b3(x):
    c = x.c; f, s = chart(x, UPDAY, 1, 1); legend(c, 1)
    i = cross_idx(f, s); kc = x.k(x.ws("crosses"), .25)
    if i:
        spark(c, i, f[i], kc, UP)
        kb = x.k(x.ws("buy"), .12)
        if kb > 0:
            pill(c, "BUY SETUP", cx(i) + 40, Y(R, f[i]) + 90, kb, UP, INK, 32, 16)
    pill(c, "BUYERS TOOK OVER", 540, 1180, x.k(x.ws("Buyers"), .1), UP, INK, 30, 14)


def b4(x):
    c = x.c; f, s = chart(x, UPDAY, 1, 1); legend(c, 1)
    ladder(c, x.k(x.ws("pivot"), .3))
    i = cross_idx(f, s)
    kt = x.k(x.ws("Target"), .2)
    if i and kt > 0:   # arrow from the cross up to pivot R1
        x0, y0 = cx(i) + 20, Y(R, f[i]); y1 = Y(R, R1) + 14
        c.set_source_rgba(*UP, 1); c.set_line_width(8); c.move_to(x0, y0); c.line_to(x0, y0 + (y1 - y0) * eout(kt)); c.stroke()
        c.move_to(x0 - 22, y1 + 26); c.line_to(x0, y1); c.line_to(x0 + 22, y1 + 26); c.stroke() if kt >= 1 else c.new_path()
    pill(c, "YESTERDAY HIGH + LOW + CLOSE", 540, 1180, x.k(x.ws("yesterday"), .1), GOLD, INK, 28, 14)


def b5(x):
    c = x.c; sw = x.ws("No")
    if x.f < sw:
        rev = clamp(.35 + x.f / sw * .9)
        f, s = chart(x, DNDAY, rev, 1); ladder(c, 1, ("S1",))
        i = cross_idx(f, s, True)
        if i and rev * N > i:
            spark(c, i, f[i], clamp(rev * N - i) * .6, DN)
            pill(c, "SELL SETUP", cx(i) + 40, Y(R, f[i]) - 70, clamp(rev * N - i - 1), DN, WHITE, 30, 14)
        pill(c, "MIRROR: CROSS BELOW", 540, 640, clamp(.5 + x.k(0, .1)), DN, WHITE, 32, 16)
    else:
        rev = clamp(.3 + (x.f - sw) / (1 - sw) * 1.5)
        f, s = ema(FLAT, 5), ema(FLAT, 12)
        lbox(c, 1, x.T); candles(c, R, FLAT, rev, .9, (0.0, 1.0)); line(c, s, PINK, rev); line(c, f, BLUE, rev)
        ks = x.k(x.ws("Skip"), .1)
        if ks > 0:
            sc = 1 + 1.2 * (1 - eout(ks)); c.save(); c.translate(540, 900); c.rotate(-.08); c.scale(sc, sc)
            rr(c, -230, -64, 460, 100, 14); c.set_source_rgba(.02, .02, .05, .85 * ks); c.fill_preserve(); c.set_source_rgba(*WHITE, ks); c.set_line_width(6); c.stroke()
            text(c, "SKIP THE DAY", 0, 12, 68, WHITE, ks, "anton"); c.restore()
        pill(c, "NO CROSS = NO TRADE", 540, 640, clamp(.6 + x.k(sw, .1)), (0.12, 0.13, 0.18), WHITE, 32, 16, False)


def b6(x):
    c = x.c; sw = x.ws("Sideways")
    if x.f < sw:
        f, s = chart(x, UPDAY, 1, 1)
        ks = x.k(x.ws("stop"), .2)
        if ks > 0:
            ys = Y(R, .31); x0 = cx(16)
            c.set_source_rgba(*DN, 1); c.set_line_width(6); c.move_to(x0, ys); c.line_to(x0 + (R[2] - x0) * eout(ks), ys); c.stroke()
            pill(c, "STOP PAST THE LAST SWING", 600, ys + 54, ks, DN, WHITE, 28, 14)
        pill(c, "RISK 1% OF YOUR ACCOUNT", 540, 640, x.k(x.ws("risk"), .1), GOLD, INK, 32, 16)
    else:
        rev = clamp(.35 + (x.f - sw) / (1 - sw) * 1.4)
        f, s = chart(x, CHOP, rev, 1)
        for i in range(B0, int(rev * N)):
            if (f[i - 1] - s[i - 1]) * (f[i] - s[i]) < 0:
                spark(c, i, f[i], .5, GOLD)
        pill(c, "SIDEWAYS = FAKE CROSSES", 540, 640, x.k(sw, .1), DN, WHITE, 32, 16)


def b7(x):
    c = x.c; ka = clamp(.4 + x.k(0, .15))
    rows = [("1", "LONDON BOX ONLY", BLUE), ("2", "EMA 22 x EMA 55", WHITE), ("3", "TARGET = NEXT PIVOT", GOLD), ("4", "NO CROSS = NO TRADE", MUTED)]
    for i, (n, s, col) in enumerate(rows):
        k = clamp(ka * 1.6 - i * .15); y = 640 + i * 96
        if k <= 0: continue
        dx = 80 * (1 - eout(k))
        rr(c, 150 + dx, y - 40, 780, 80, 18); c.set_source_rgba(.08, .09, .13, .96 * k); c.fill()
        text(c, n, 210 + dx, y + 16, 46, GOLD, k, "anton")
        text(c, s, 270 + dx, y + 16, 44, col, k, "anton", "l", maxw=620)
    save_box(c, x.k(x.ws("Save"), .1), 1140, "SAVE + SHARE")


EP = {"voice": {"en": "londonbox_en"}, "cap": CAP, "hook": {"en": ["2 LINES CROSS = TRADE", "NO CROSS = NO TRADE"]},
      "foot": {"en": "Example chart and pivot values, not live data. Education only, not financial advice."},
      "layout": ["gold"] * 8, "beats": [b0, b1, b2, b3, b4, b5, b6, b7], "music": "m08_deep_house_min.mp3", "alive": True,
      "icons": False, "tempo": {"en": 1.07}}

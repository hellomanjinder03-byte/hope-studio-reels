"""Never trade the first candle, trade the opening range retest (remake of @shellsignals Dfx_g74IOVI, 11,090 shares /
54.9K likes, 1.29M views, English original, 37.5 s). Same structure: hook 'never trade the first candle', at the open
big orders flood in, price spikes, grabs the stops and reverses, whoever jumped in is trapped; instead let the first
15 minute candle close, mark its high and low (the opening range), wait for a breakout and a retest, the retest holds =
entry, stop on the other side, 'this one rule keeps you out of the open's fake moves', save it.
Ours adds a time map beat (LEARNINGS 26 Dec: time maps win on xau): gold's two big opens in Dubai time, winter hours:
London 08:00 GMT = 12:00 Dubai, New York stock open 09:30 EST = 18:30 Dubai (both one hour earlier from late March).
And the honest fail case: price chops inside the range, no retest, no trade. No profit numbers. Brian calm."""
import math
from split import series, candles, text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import zone, note, save_box, Y

CAP = {"en": [
 "Never trade the first candle of the open. Here's what to do instead.",
 "Gold's two big opens, Dubai time: London at noon, New York at 6:30 pm.",
 "At the open, big orders flood in. Price spikes, takes out the stop losses, the automatic exits, and reverses.",
 "Bought that spike? You're trapped before the candle even closes.",
 "Instead, let the first 15 minute candle close. Mark its high and low: the opening range.",
 "Wait for a breakout, then a retest of the edge. Retest holds? That's your entry.",
 "Stop loss on the other side of the range. If price just chops inside, no retest, no trade.",
 "Save this for the next open, and send it to a gold trader."]}

R = (70, 680, 930, 1230)
N = 22
PRE = series([(0, .47), (.5, .5), (1, .48)], 10, 901, .012)
FIRST = (.50, .68, .38, .42)
RNG_HI, RNG_LO = FIRST[1], FIRST[2]
AFTER = [(.42, .50, .40, .48), (.48, .58, .46, .56), (.56, .64, .53, .62), (.62, .76, .60, .74), (.74, .79, .70, .72),
         (.72, .73, .675, .70), (.70, .80, .69, .79), (.79, .86, .77, .85), (.85, .92, .83, .90)]
DATA = PRE + [FIRST] + AFTER
IO = 10                    # the open candle
IR = IO + 6                # the retest candle
CHOP = PRE + [FIRST] + [(.42, .58, .41, .56), (.56, .70, .53, .55), (.55, .57, .40, .45), (.45, .62, .43, .60),
                        (.60, .71, .58, .59), (.59, .61, .37, .44), (.44, .55, .42, .52)]
BLUE = (0.35, 0.62, 1.0)


LO_, HI_ = .30, .95
def sv(v): return (v - LO_) / (HI_ - LO_)
def Yv(v): return Y(R, sv(v))


def cx(i): return R[0] + (i + .5) * (R[2] - R[0]) / N


def draw(c, data, upto, a=1.0):
    candles(c, (R[0], R[1], R[0] + (R[2] - R[0]) * len(data) / N, R[3]), data, clamp(upto / len(data)), a, (LO_, HI_))


def openline(c, k, T):
    if k <= 0: return
    x = cx(IO) - 22
    c.set_dash([8, 8]); c.set_source_rgba(*WHITE, .5 * k); c.set_line_width(3)
    c.move_to(x, R[1] + 30); c.line_to(x, R[3]); c.stroke(); c.set_dash([])
    text(c, "OPEN", x, R[3] + 4, 22, MUTED, k, "bold")


def stops(c, k, eaten, T):
    """stop loss dots resting above the pre open highs; eaten 0..1 pops them from the bottom up"""
    for i in range(7):
        x = cx(3 + i * 0.9); v = .56 + .015 * (i % 3)
        ki = clamp(k * 1.5 - i * .08)
        if ki <= 0: continue
        e = clamp(eaten * 7 - i)
        r = 9 + 3 * math.sin(T * 6 + i)
        if e < 1:
            c.arc(x, Yv(v), r * (1 - e), 0, 2 * math.pi); c.set_source_rgba(*DN, ki * (1 - e)); c.fill()
        else:
            c.set_source_rgba(*GOLD, max(0, 1 - (e - 1))); c.set_line_width(3)
            for j in range(6):
                a = j * math.pi / 3; c.move_to(x + 8 * math.cos(a), Yv(v) + 8 * math.sin(a)); c.line_to(x + 20 * math.cos(a), Yv(v) + 20 * math.sin(a)); c.stroke()
    if k > 0 and eaten < .3:
        text(c, "STOP LOSSES", cx(6), Yv(.62), 24, DN, k, "bold")


def rangebox(c, k, T, label=True, x1=None):
    if k <= 0: return
    xa = cx(IO) - 22; xb = (x1 or R[2]); w = (xb - xa) * eout(k)
    ya, yb = Yv(RNG_HI), Yv(RNG_LO)
    c.rectangle(xa, ya, w, yb - ya); c.set_source_rgba(*BLUE, .10 + .04 * math.sin(T * 3)); c.fill()
    c.set_dash([12, 8]); c.set_source_rgba(*BLUE, .9 * k); c.set_line_width(3)
    c.move_to(xa, ya); c.line_to(xa + w, ya); c.move_to(xa, yb); c.line_to(xa + w, yb); c.stroke(); c.set_dash([])
    if label:
        text(c, "HIGH", xa + w - 10, ya - 12, 22, BLUE, k, "bold", "r")
        text(c, "LOW", xa + w - 10, yb + 28, 22, BLUE, k, "bold", "r")
        text(c, "OPENING RANGE", R[2] - 20, (ya + yb) / 2 + 12, 30, WHITE, k * .9, "anton", "r")


def xmark(c, x, y, k, s=1.0):
    if k <= 0: return
    c.set_source_rgba(*DN, k); c.set_line_width(10 * s); c.set_line_cap(1); L = 46 * s * eout(k)
    c.move_to(x - L, y - L); c.line_to(x + L, y + L); c.move_to(x + L, y - L); c.line_to(x - L, y + L); c.stroke()


def b0(x):   # the payoff on frame 1: the first candle crossed out, the retest entry glowing
    c = x.c; up = IO + 1 + clamp(.2 + x.f * 1.2) * len(AFTER)
    openline(c, 1, x.T); rangebox(c, 1, x.T, False)
    draw(c, DATA, up)
    xmark(c, cx(IO), Yv(.55), clamp(.6 + x.k(0, .1)), 1.0)
    ke = clamp((up - IR - .5))
    if ke > 0:
        c.arc(cx(IR), Yv(.675), 22 + 4 * math.sin(x.T * 8), 0, 2 * math.pi); c.set_source_rgba(*UP, ke); c.set_line_width(5); c.stroke()
        pill(c, "TRADE THE RETEST", cx(IR) - 40, Yv(.5) + 40, ke, UP, INK, 28, 14)


def b1(x):   # time map: gold's two big opens in Dubai time
    c = x.c; X0, X1, y = 110, 970, 860
    pill(c, "DUBAI TIME, WINTER", 540, 640, clamp(.5 + x.k(0, .1)), (0.12, 0.13, 0.18), WHITE, 30, 14, False)
    rr(c, X0, y - 18, X1 - X0, 36, 18); c.set_source_rgba(.1, .11, .16, .95); c.fill()
    hx = lambda h: X0 + h / 24 * (X1 - X0)
    for h in range(0, 25, 6):
        text(c, f"{h:02d}:00", hx(h), y + 64, 22, MUTED, 1, "bold")
    ph = 24 * clamp(.1 + x.f * 1.0)
    c.rectangle(X0 + 18, y - 18, max(0, hx(ph) - X0 - 18), 36); c.set_source_rgba(*GOLD, .25); c.fill()
    for nm, h, col, w, yy in (("LONDON", 12, BLUE, "london", 760), ("NEW YORK", 18.5, UP, "York", 1010)):
        k = x.k(x.ws(w), .12)
        if k <= 0: continue
        xx = hx(h); pul = 1 + .25 * math.sin(x.T * 6)
        c.arc(xx, y, 22 * eob(k) * pul, 0, 2 * math.pi); c.set_source_rgba(*col, .9); c.fill()
        c.set_source_rgba(*col, k); c.set_line_width(3); c.move_to(xx, y + (-24 if yy < y else 24)); c.line_to(xx, yy + (30 if yy < y else -50)); c.stroke()
        tm = "12:00" if h == 12 else "18:30"
        text(c, nm + " OPEN", xx, yy - 6, 36, col, k, "anton")
        text(c, tm, xx, yy + 50 if yy < y else yy + 50, 54, WHITE, k, "anton")
    kp = clamp(ph / 24)
    c.arc(hx(ph), y, 10, 0, 2 * math.pi); c.set_source_rgba(*WHITE, 1); c.fill()


def b2(x):
    c = x.c; kf = x.k(x.ws("spikes"), .35)
    openline(c, 1, x.T)
    u1 = min(1, kf / .6); u2 = clamp((kf - .6) / .4)
    cl = .50 + .16 * u1 - .24 * u2
    data = PRE + [(.50, .50 + .18 * u1, min(.49, cl - .01, .50 - .12 * u2), cl)]
    draw(c, data, IO + (1 if kf > 0 else 0))
    stops(c, 1, clamp(x.k(x.ws("takes"), .3)), x.T)
    ko = x.k(x.ws("orders"), .15)
    for i in range(6):   # big orders flying in toward the open
        kk = clamp(ko * 1.6 - i * .1)
        if kk <= 0 or kf > .9: continue
        xx = 980 - (980 - cx(IO)) * eout(kk); yy = Yv(.3 + .07 * i)
        rr(c, xx - 26, yy - 10, 52, 20, 6); c.set_source_rgba(*(UP if i % 2 else GOLD), .9 * (1 - kf)); c.fill()
    pill(c, "BIG ORDERS FLOOD IN", 540, 640, ko, GOLD, INK, 30, 14)
    kr = x.k(x.ws("reverses"), .1)
    if kr > 0: pill(c, "...AND REVERSES", cx(IO) + 160, Yv(.36), kr, DN, WHITE, 30, 14)


def b3(x):
    c = x.c; openline(c, 1, x.T); draw(c, DATA, IO + 1); stops(c, 1, 1, x.T)
    yb = Yv(.64); kb = x.k(0, .1)
    if kb > 0:
        c.set_source_rgba(*UP, kb); c.set_line_width(3); c.move_to(cx(IO), yb); c.line_to(cx(IO) + 160, yb); c.stroke()
        c.arc(cx(IO), yb, 10, 0, 2 * math.pi); c.fill()
        text(c, "YOU BUY", cx(IO) + 170, yb + 9, 26, UP, kb, "bold", "l")
    kt = x.k(x.ws("trapped"), .2)
    if kt > 0:
        c.rectangle(cx(IO) + 22, yb, 200 * eout(kt), Yv(.42) - yb); c.set_source_rgba(*DN, .3 + .1 * math.sin(x.T * 8)); c.fill()
        pill(c, "TRAPPED", cx(IO) + 260, Yv(.52), kt, DN, WHITE, 40, 18)
    pill(c, "BOUGHT THE SPIKE?", 540, 640, clamp(.5 + kb), (0.12, 0.13, 0.18), WHITE, 32, 14, False)


def b4(x):
    c = x.c; openline(c, 1, x.T); draw(c, DATA, IO + 1, .9)
    kc = x.k(x.ws("close"), .15)
    if kc > 0:   # the 15 minute frame around the first candle
        c.set_source_rgba(*WHITE, kc); c.set_line_width(4)
        rr(c, cx(IO) - 30, Yv(RNG_HI) - 14, 60, Yv(RNG_LO) - Yv(RNG_HI) + 28, 8); c.stroke()
        text(c, "15M", cx(IO), Yv(RNG_HI) - 26, 24, WHITE, kc, "bold")
    rangebox(c, x.k(x.ws("high"), .3), x.T, True)
    pill(c, "LET THE FIRST CANDLE CLOSE", 540, 640, clamp(.4 + x.k(0, .1)), BLUE, INK, 30, 14)


def b5(x):
    c = x.c; up = IO + 1 + clamp(.05 + x.f * 1.25) * (IR - IO + 2)
    openline(c, .6, x.T); rangebox(c, 1, x.T, False); draw(c, DATA, up)
    kb = x.k(x.ws("breakout"), .1); kr = x.k(x.ws("retest"), .1); kh = x.k(x.ws("holds"), .1)
    if kb > 0: pill(c, "BREAKOUT", cx(IO + 4), Yv(.86), kb, BLUE, INK, 26, 12)
    if kr > 0 and up > IR:
        c.arc(cx(IR), Yv(.675), 24 + 4 * math.sin(x.T * 8), 0, 2 * math.pi); c.set_source_rgba(*GOLD, kr); c.set_line_width(5); c.stroke()
        pill(c, "RETEST", cx(IR) + 10, Yv(.58), kr, GOLD, INK, 26, 12)
    if kh > 0: pill(c, "HOLDS = ENTRY", 540, 640, kh, UP, INK, 34, 16)


def b6(x):
    c = x.c; sw = x.ws("If")
    if x.f < sw:
        openline(c, .6, x.T); rangebox(c, 1, x.T, False); draw(c, DATA, IR + 1 + x.f / sw * 3)
        ks = x.k(x.ws("Stop"), .2)
        zone(c, R, sv(RNG_LO - .04), sv(.675), DN, ks, None, (cx(IR) - 20 - R[0]) / (R[2] - R[0]), 0, x.T)
        pill(c, "STOP: OTHER SIDE OF THE RANGE", 540, 640, ks, DN, WHITE, 30, 14)
    else:
        k = clamp((x.f - sw) / (1 - sw) * 1.4)
        openline(c, .6, x.T); rangebox(c, 1, x.T, False); draw(c, CHOP, IO + 1 + k * 7)
        xmark(c, 700, Yv(.2), x.k(x.ws("no"), .1), .8)
        pill(c, "CHOPS INSIDE = NO TRADE", 540, 640, x.k(sw, .1), DN, WHITE, 30, 14)


def b7(x):
    c = x.c; ka = clamp(.4 + x.k(0, .15))
    rows = [("1", "SKIP THE FIRST CANDLE", DN), ("2", "MARK THE 15M HIGH + LOW", BLUE), ("3", "BREAKOUT, THEN RETEST", GOLD), ("4", "STOP: OTHER SIDE", WHITE)]
    for i, (n, s, col) in enumerate(rows):
        k = clamp(ka * 1.6 - i * .15); y = 660 + i * 100
        if k <= 0: continue
        dx = 80 * (1 - eout(k))
        rr(c, 150 + dx, y - 42, 780, 84, 18); c.set_source_rgba(.08, .09, .13, .96 * k); c.fill()
        text(c, n, 210 + dx, y + 17, 48, GOLD, k, "anton")
        text(c, s, 270 + dx, y + 16, 44, col, k, "anton", "l", maxw=620)
    text(c, "LONDON 12:00 + NEW YORK 18:30 DUBAI", 540, 1080, 30, MUTED, ka, "bold")
    save_box(c, x.k(x.ws("Save"), .1), 1170)


EP = {"voice": {"en": "firstcandle_en"}, "cap": CAP, "hook": {"en": ["NEVER TRADE", "THE FIRST CANDLE"]},
      "foot": {"en": "Example chart, winter hours. Education only, not financial advice."},
      "layout": ["gold"] * 8, "beats": [b0, b1, b2, b3, b4, b5, b6, b7], "music": "m06_news_pulse.mp3", "alive": True,
      "icons": False, "tempo": {"en": 1.05}}

"""VWAP + 9 EMA: hold winners, cut losers (remake of @ryanbands_ DBSXJGIItlr, 9,034 shares / 55.5K likes, 2.30M views,
85.7 s talking head over a TradingView screen). Same structure: line 1 VWAP, line 2 the 9 EMA, above VWAP only longs
with the EMA as the floor, below only shorts with the EMA as the ceiling, exit on a close back through the EMA, 'lets
you hold winners and cut losers', he admits it needs other tools. Ours: a gold 5 minute style chart that draws both
lines live from the candles (VWAP from typical price x tick volume, EMA 9 computed), a trend up day, a trend down day,
the exit candle, and the honest sideways day where the lines tangle; tick volume caveat; his career hype dropped."""
import math
from split import text, pill, rr, clamp, ease, eout, eob, series, candles, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import save_box
from split_eps.kit30 import stage, counter, ema, poly, BLUE
from arena import stamp
from split_eps.scripts30 import VWAP

CAP = {"en": VWAP["cap"]}
R = (120, 610, 930, 1250)
VW = (0.92, 0.92, 0.98)


def build(path, n, seed, noise=.016):
    d = [tuple((v - .12) / .76 for v in q) for q in series(path, n, seed, noise)]
    vol = [1 + .8 * abs(math.sin(i * 1.7 + seed)) + (2 if i < 4 else 0) for i in range(n)]
    tp = [(h + l + c) / 3 for o, h, l, c in d]
    cum, cv, vw = 0, 0, []
    for p, v in zip(tp, vol):
        cum += p * v; cv += v; vw.append(cum / cv)
    return d, vol, vw, ema([c for o, h, l, c in d], 9)


UPD = build([(0, .30), (.15, .34), (.3, .45), (.45, .50), (.6, .62), (.75, .70), (.88, .78), (1, .70)], 40, 3)
DND = build([(0, .72), (.15, .68), (.3, .56), (.5, .48), (.7, .36), (.85, .28), (1, .24)], 40, 5)
CHP = build([(0, .5), (.1, .58), (.2, .44), (.3, .57), (.4, .45), (.5, .58), (.6, .44), (.7, .56), (.8, .45), (.9, .57), (1, .5)], 40, 9, .02)
EXIT_I = 37   # in UPD the candle that closes back under the EMA


def chart(c, D, k, kv=1.0, ke=1.0, vols=0.0, a=1.0):
    d, vol, vw, em = D
    stage(c, R)
    candles(c, R, d, k, a, (0, 1))
    if vols > 0:
        n = len(d); cw = (R[2] - R[0]) / n
        for i in range(int(k * n)):
            h = 70 * vol[i] / 3.8 * eout(vols)
            c.rectangle(R[0] + i * cw + cw * .2, R[3] - h, cw * .6, h); c.set_source_rgba(.6, .6, .7, .35); c.fill()
    poly(c, R, vw, min(k, kv), VW, 6)
    poly(c, R, em, min(k, ke), GOLD, 5)


def tag_end(c, D, which, k, s, col, dy=0):
    d, vol, vw, em = D; n = len(d); cw = (R[2] - R[0]) / n
    v = (vw if which == "v" else em)[int(min(n - 1, max(0, k * n - 1)))]
    yy = R[3] - v * (R[3] - R[1])
    pill(c, s, min(800, R[0] + k * (R[2] - R[0]) - 40), yy + dy, 1, col, INK, 24, 10)


def b0(x):
    c, T = x.c, x.T
    k = clamp(.45 + T / 5)
    chart(c, UPD, k)
    d = UPD[0]; n = len(d); cw = (R[2] - R[0]) / n
    i0 = 14; ye = R[3] - d[i0][3] * (R[3] - R[1])
    if k * n > i0:
        prof = (d[int(k * n) - 1][3] - d[i0][3]) * 400
        c.set_source_rgba(*UP, .18); c.rectangle(R[0] + i0 * cw, ye - max(0, prof / 400 * (R[3] - R[1])), (k * n - i0) * cw, max(0, prof / 400 * (R[3] - R[1]))); c.fill()
        pill(c, "HOLDING THE WINNER", 420, 700, 1, UP, INK, 32, 14)


def b1(x):
    c, T = x.c, x.T
    kv = clamp(.1 + x.f * 1.3)
    chart(c, UPD, 1, kv, 0, x.k(x.ws("volume"), .2), .55)
    pill(c, "VWAP", 260, 680, 1, VW, INK, 34, 14)
    pill(c, "DAY'S AVERAGE PRICE", 680, 1030, x.k(x.ws("average", 1), .12), (.12, .13, .18), WHITE, 26, 12, False)
    pill(c, "WEIGHTED BY VOLUME", 680, 1100, x.k(x.ws("weighted"), .12), (.12, .13, .18), WHITE, 26, 12, False)


def b2(x):
    c, T = x.c, x.T
    chart(c, UPD, 1, 1, clamp(.1 + x.f * 1.3), 0, .6)
    pill(c, "9 EMA", 260, 680, 1, GOLD, INK, 34, 14)
    pill(c, "AVERAGE OF LAST 9 CANDLES", 680, 1030, x.k(x.ws("average"), .12), (.12, .13, .18), GOLD, 26, 12, False)
    pill(c, "HUGS PRICE", 680, 1100, x.k(x.ws("hugs"), .12), (.12, .13, .18), GOLD, 26, 12, False)


def b3(x):
    c, T = x.c, x.T
    k = clamp(.3 + x.f * .9) * (EXIT_I / 40)
    chart(c, UPD, k)
    pill(c, "ABOVE VWAP = BUYS ONLY", 420, 680, clamp(.3 + x.k(0, .1)), UP, INK, 30, 12)
    kf = x.k(x.ws("floor"), .12)
    if kf > 0:
        tag_end(c, UPD, "e", k, "FLOOR", GOLD, 40)
    pill(c, "HOLD", 760, 1180, x.k(x.ws("stay"), .1), UP, INK, 30, 12)


def b4(x):
    c, T = x.c, x.T
    k = clamp(.35 + x.f * .8)
    chart(c, DND, k)
    pill(c, "BELOW VWAP = SELLS ONLY", 480, 1200, clamp(.3 + x.k(0, .1)), DN, WHITE, 30, 12)
    if x.k(x.ws("ceiling"), .12) > 0:
        tag_end(c, DND, "e", k, "CEILING", GOLD, -40)


def b5(x):
    c, T = x.c, x.T
    k = (EXIT_I + 3 * clamp((x.f - .05) / .35)) / 40
    chart(c, UPD, k)
    d = UPD[0]; cw = (R[2] - R[0]) / 40
    kx = x.k(x.ws("closes"), .1)
    if kx > 0:
        cx = R[0] + (EXIT_I + 1.5) * cw; cy = R[3] - d[EXIT_I + 1][3] * (R[3] - R[1])
        c.set_source_rgba(*DN, kx); c.set_line_width(6); c.arc(cx, cy, 46, 0, 2 * math.pi * eout(kx)); c.stroke()
        stamp(c, "EXIT", 680, 760, x.k(x.ws("Exit"), .1) if x.ws("Exit") < x.ws("closes") else kx, GOLD, 70)
    pill(c, "WINNER RUNS", 330, 1120, x.k(x.ws("runs"), .1), UP, INK, 28, 12)
    pill(c, "LOSER CUT", 330, 1190, x.k(x.ws("cut"), .1), DN, WHITE, 28, 12)


def b6(x):
    c, T = x.c, x.T
    k = clamp(.3 + x.f * .9)
    chart(c, CHP, k)
    d, vol, vw, em = CHP; n = len(d)
    crosses = sum(1 for i in range(1, int(k * n)) if (em[i] - vw[i]) * (em[i - 1] - vw[i - 1]) < 0) + sum(
        1 for i in range(1, int(k * n)) if (d[i][3] - em[i]) * (d[i - 1][3] - em[i - 1]) < 0)
    pill(c, "WHERE IT FAILS: SIDEWAYS DAY", 480, 680, clamp(.3 + x.k(0, .1)), DN, WHITE, 28, 12)
    counter(c, f"CROSSES {crosses}", 480, 790, 52, WHITE, 1)
    stamp(c, "NO TREND, NO TRADE", 520, 1150, x.k(x.ws("trend"), .1), GOLD, 54)


def b7(x):
    c, T = x.c, x.T
    chart(c, UPD, 1, 1, 1, .4 + .2 * math.sin(T * 3), .4)
    pill(c, "SPOT GOLD = TICK VOLUME", 540, 690, clamp(.3 + x.k(0, .1)), GOLD, INK, 30, 12)
    pill(c, "A GUIDE, NOT A SIGNAL", 540, 770, x.k(x.ws("guide"), .1), WHITE, INK, 28, 12)
    save_box(c, x.k(x.ws("Save"), .1), 960)


EP = {"voice": {"en": "vwap_en"}, "cap": CAP, "hook": {"en": ["HOLD WINNERS, CUT LOSERS", "WITH 2 LINES ON YOUR CHART"]},
      "foot": {"en": "Example chart, not live data. Education only, not financial advice."},
      "tempo": {"en": 1.09}, "gap": 0.22, "icons": False, "music": "m02_lofi_focus.mp3",
      "layout": ["gold"] * 8, "beats": [b0, b1, b2, b3, b4, b5, b6, b7], "alive": True}

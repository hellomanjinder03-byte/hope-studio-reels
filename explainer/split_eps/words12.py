"""12 gold trading words to know before your first trade (remake of @trading_with_gs DeX-j9ovQAf, 65,827 shares /
79,960 likes, 2.7M views, Hindi original, 95 s: '50 trading terms, if you don't know them how will you be a trader?',
a teacher ticks terms off a big board one by one, one plain meaning each). The Hindi page used the same reference on
20 and 22 Dec (terms_hi, terms2_hi); this is the English page's own build, cut to the 12 words a beginner meets first
(the LEARNINGS 28 Dec next idea): a 12 tile board ticks off at the top while a live gold chart acts out each word below.
Example chart, not live data. Brian calm."""
import math
from split import text, pill, rr, clamp, ease, eout, eob, series, candles, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import save_box
from split_eps.scripts28 import WORDS12

CAP = {"en": WORDS12["cap"]}
TILES = ["BULL", "BEAR", "SUPPORT", "RESISTANCE", "BREAKOUT", "RETEST", "VOLATILITY", "SPREAD", "LOT",
         "STOP LOSS", "TAKE PROFIT", "RISK REWARD"]
BEAT = [1, 1, 2, 2, 3, 3, 4, 4, 5, 6, 6, 7]          # beat that explains each tile
CUE = ["Bull", "Bear", "Support", "Resistance", "Breakout", "Retest", "Volatility", "Spread", "lot", "Stop", "Take", "Risk"]
BLUE = (0.35, 0.62, 1.0)
R = (130, 800, 910, 1240)                            # demo panel


def tx(u): return R[0] + u * (R[2] - R[0])
def ty(v): return R[3] - v * (R[3] - R[1])


def done_k(x, i):
    """0..1 how far tile i is explained at this moment"""
    if x.b > BEAT[i]: return 1.0
    if x.b < BEAT[i]: return 0.0
    return x.k(x.ws(CUE[i]), .08)


def board(x):
    c = x.c; n = sum(1 for i in range(12) if done_k(x, i) >= 1)
    for i, s in enumerate(TILES):
        col, row = i % 4, i // 4
        cx, cy = 212 + 205 * col, 455 + 100 * row
        ki = clamp(x.T * 3 - i * .12) if x.b == 0 else 1
        if ki <= 0: continue
        dk = done_k(x, i); on = x.b == BEAT[i] and dk > 0
        s_ = eob(ki) * (1 + (.06 * math.sin(x.T * 7) if on else 0))
        c.save(); c.translate(cx, cy); c.scale(s_, s_)
        rr(c, -96, -40, 192, 80, 16)
        c.set_source_rgba(*((.16, .13, .05) if on else (.07, .08, .12)), .97); c.fill_preserve()
        c.set_source_rgba(*(GOLD if dk > 0 else (.3, .31, .38)), 1); c.set_line_width(4 if on else 2.5); c.stroke()
        text(c, s, 0, 11, 30, GOLD if on else (WHITE if dk >= 1 else MUTED), 1, "anton", maxw=172)
        if dk >= 1 and not on:   # tick in the corner
            c.set_source_rgba(*UP, 1); c.set_line_width(5); c.move_to(62, -26); c.line_to(72, -16); c.line_to(88, -36); c.stroke()
        c.restore()
    if x.b > 0:
        pill(c, f"{n} / 12", 540, 752, 1, (0.12, 0.13, 0.18), GOLD, 30, 14, False)


def frame_panel(c, k=1.0):
    rr(c, R[0] - 20, R[1] - 20, R[2] - R[0] + 40, R[3] - R[1] + 40, 24); c.set_source_rgba(.05, .06, .09, .85 * k); c.fill_preserve()
    c.set_source_rgba(*GOLD, .35 * k); c.set_line_width(2.5); c.stroke()


def hline(c, v, col, k, label=None, u0=0.0, u1=1.0, dash=True, lab_u=0.03, below=False):
    if k <= 0: return
    c.set_source_rgba(*col, .95 * k); c.set_line_width(4)
    if dash: c.set_dash([14, 10])
    c.move_to(tx(u0), ty(v)); c.line_to(tx(u0 + (u1 - u0) * eout(k)), ty(v)); c.stroke(); c.set_dash([])
    if label: text(c, label, tx(lab_u), ty(v) + (40 if below else -14), 28, col, k, "anton", "l")


def path(c, pts, k, col=WHITE, w=6):
    """polyline through panel coords (u, v), drawn up to k"""
    if k <= 0 or len(pts) < 2: return None
    n = len(pts) - 1; u = k * n
    c.set_source_rgba(*col, 1); c.set_line_width(w); c.set_line_cap(1); c.set_line_join(1)
    c.move_to(tx(pts[0][0]), ty(pts[0][1])); end = pts[0]
    for j in range(1, n + 1):
        f = clamp(u - (j - 1))
        if f <= 0: break
        a, b = pts[j - 1], pts[j]; end = (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
        c.line_to(tx(end[0]), ty(end[1]))
    c.stroke()
    c.arc(tx(end[0]), ty(end[1]), 10, 0, 2 * math.pi); c.set_source_rgba(*col, 1); c.fill()
    return end


HOOKD = series([(0, .2), (.3, .5), (.45, .38), (.7, .7), (.85, .6), (1, .85)], 34, 3)
BULL = series([(0, .1), (.5, .45), (1, .8)], 14, 5, .03)
BEAR = series([(0, .85), (.5, .5), (1, .15)], 14, 6, .03)
RANGE = [(0, .5), (.1, .26), (.22, .72), (.36, .27), (.5, .73), (.64, .26), (.78, .72), (.9, .3), (1, .55)]
BRK = [(0, .2), (.15, .45), (.25, .35), (.38, .55), (.5, .85), (.66, .6), (.76, .63), (1, .92)]


def b0(x):
    c = x.c; board(x); frame_panel(c)
    candles(c, R, HOOKD, clamp(.25 + x.T / 3.5), 1, (0, 1))
    pill(c, "BEFORE YOUR FIRST TRADE", 540, 1180, x.k(x.ws("before"), .1), GOLD, INK, 30, 14)


def b1(x):
    c = x.c; board(x); frame_panel(c)
    kb, kr = x.k(x.ws("Bull"), .5), x.k(x.ws("Bear"), .5)
    L, Rr = (R[0], R[1] + 60, 500, R[3]), (560, R[1] + 60, R[2], R[3])
    candles(c, L, BULL, clamp(.15 + kb), 1, (0, 1)); candles(c, Rr, BEAR, kr, 1, (0, 1))
    pill(c, "BULL: CLIMBING", 315, R[1] + 20, kb, UP, INK, 28, 12)
    pill(c, "BEAR: FALLING", 735, R[1] + 20, kr, DN, WHITE, 28, 12)


def b2(x):
    c = x.c; board(x); frame_panel(c)
    ks, kr = x.k(x.ws("Support"), .25), x.k(x.ws("Resistance"), .25)
    path(c, RANGE, clamp(.2 + x.f * 1.1))
    hline(c, .26, UP, ks, "SUPPORT = FLOOR, BUYERS", below=True)
    hline(c, .72, DN, kr, "RESISTANCE = CEILING, SELLERS")
    for u, v, col, kk in ((.1, .26, UP, ks), (.36, .27, UP, ks), (.64, .26, UP, ks), (.22, .72, DN, kr), (.5, .73, DN, kr), (.78, .72, DN, kr)):
        if kk > 0:
            c.arc(tx(u), ty(v), (14 + 4 * math.sin(x.T * 6)) * eob(kk), 0, 2 * math.pi); c.set_source_rgba(*col, .5); c.fill()


def b3(x):
    c = x.c; board(x); frame_panel(c)
    kb, kr = x.k(x.ws("Breakout"), .2), x.k(x.ws("Retest"), .2)
    hline(c, .6, GOLD, clamp(.5 + x.f * 2), "LEVEL", lab_u=.03)
    path(c, BRK, clamp(.25 + x.f * 1.05))
    if kb > 0: pill(c, "BREAKOUT", tx(.42), ty(.92), kb, UP, INK, 28, 12)
    if kr > 0:
        c.set_source_rgba(*GOLD, 1); c.set_line_width(5)
        c.arc(tx(.71), ty(.61), 40 * eout(kr), 0, 2 * math.pi); c.stroke()
        pill(c, "RETEST", tx(.71), ty(.38), kr, GOLD, INK, 28, 12)


def b4(x):
    c = x.c; board(x); frame_panel(c)
    kv, ks = x.k(x.ws("Volatility"), .3), x.k(x.ws("Spread"), .3)
    if kv > 0:   # a line whose swings grow: calm, then wild
        c.set_source_rgba(*WHITE, 1); c.set_line_width(5); c.set_line_join(1)
        N = int(120 * kv)
        for i in range(N + 1):
            u = i / 120; amp = .03 + .2 * u * u
            v = .74 + amp * math.sin(u * 40 + x.T * 3) * (1 if i % 2 else .7)
            (c.move_to if i == 0 else c.line_to)(tx(u), ty(v))
        c.stroke()
        pill(c, "CALM", tx(.12), ty(.98), kv, (0.12, 0.13, 0.18), WHITE, 24, 10, False)
        pill(c, "FAST SWINGS", tx(.8), ty(.98), kv, GOLD, INK, 24, 10)
    if ks > 0:   # bid and ask moving together, the gap is the spread
        base = .26 + .04 * math.sin(x.T * 2)
        for v, col, lab in ((base + .07, UP, "BUY PRICE"), (base - .07, DN, "SELL PRICE")):
            hline(c, v, col, ks, None, dash=False)
            text(c, lab, tx(.03), ty(v) - 10, 24, col, ks, "bold", "l")
        xm = tx(.78); c.set_source_rgba(*GOLD, ks); c.set_line_width(4)
        c.move_to(xm, ty(base + .07)); c.line_to(xm, ty(base - .07)); c.stroke()
        pill(c, "SPREAD = BROKER'S CUT", tx(.62), ty(base - .2), ks, GOLD, INK, 26, 12)


def b5(x):
    c = x.c; board(x); frame_panel(c)
    kl = x.k(x.ws("lot"), .2); km = clamp((x.f - x.ws("moves")) / .45)
    if kl > 0:   # a small gold coin = 0.01 lot
        s = eob(kl); c.save(); c.translate(300, 960); c.scale(s, s)
        c.arc(0, 0, 80, 0, 2 * math.pi); c.set_source_rgba(1, .82, .3, 1); c.fill()
        c.arc(0, 0, 64, 0, 2 * math.pi); c.set_source_rgba(.8, .55, .1, 1); c.set_line_width(5); c.stroke()
        text(c, "0.01", 0, 14, 44, INK, 1, "anton"); c.restore()
        text(c, "LOT = TRADE SIZE", 300, 1090, 30, WHITE, kl, "anton")
    mv = int(round(12 * km))
    if km > 0:
        for i, (lab, col, y) in enumerate((("GOLD MOVES", WHITE, 900), ("YOUR P&L", UP, 1050))):
            rr(c, 520, y - 60, 340, 120, 20); c.set_source_rgba(.08, .09, .13, .97); c.fill_preserve()
            c.set_source_rgba(*col, .7); c.set_line_width(3); c.stroke()
            text(c, lab, 690, y - 22, 24, MUTED, 1, "bold")
            text(c, f"+${mv}", 690, y + 40, 56, col, 1, "anton")
        pill(c, "$1 PER $1", 690, 1185, km, GOLD, INK, 28, 12)


def b6(x):
    c = x.c; board(x); frame_panel(c)
    ks, kt = x.k(x.ws("Stop"), .25), x.k(x.ws("Take"), .25)
    hline(c, .45, WHITE, 1, "ENTRY", dash=False)
    hline(c, .2, DN, ks, "STOP LOSS: EXIT IF WRONG", below=True)
    hline(c, .82, UP, kt, "TAKE PROFIT: EXIT AT TARGET")
    end = path(c, [(.0, .3), (.12, .45), (.22, .38), (.35, .5), (.5, .42), (.66, .62), (.8, .72), (.92, .82)], clamp(.15 + x.f * 1.05))
    if end and end[1] >= .81:
        pill(c, "CLOSED AUTOMATICALLY", tx(.6), ty(.6), 1, UP, INK, 24, 10)


def b7(x):
    c = x.c; board(x); frame_panel(c)
    k1 = x.k(.04, .25); k2 = x.k(x.ws("make"), .25); k3 = x.k(x.ws("that's"), .2)
    xb = tx(.25); w = 300; e = ty(.42); u = 120
    if k1 > 0:
        rr(c, xb, e, w, u * eout(k1), 8); c.set_source_rgba(*DN, .55); c.fill()
        text(c, f"RISK ${int(10 * eout(k1))}", xb + w / 2, e + 75, 34, WHITE, k1, "anton")
    if k2 > 0:
        h = 2 * u * eout(k2); rr(c, xb, e - h, w, h, 8); c.set_source_rgba(*UP, .55); c.fill()
        text(c, f"REWARD ${int(20 * eout(k2))}", xb + w / 2, e - h / 2 + 14, 34, WHITE, k2, "anton")
    c.set_source_rgba(*WHITE, 1); c.set_line_width(4); c.move_to(xb - 20, e); c.line_to(xb + w + 20, e); c.stroke()
    if k3 > 0:
        s = eob(k3) * (1 + .04 * math.sin(x.T * 6)); c.save(); c.translate(tx(.84), ty(.5)); c.scale(s, s)
        rr(c, -110, -60, 220, 120, 22); c.set_source_rgba(*GOLD, 1); c.fill()
        text(c, "1 : 2", 0, 24, 70, INK, 1, "anton"); c.restore()


def b8(x):
    c = x.c; board(x); frame_panel(c, .6)
    candles(c, R, HOOKD, 1, .35, (0, 1))
    pill(c, "WORDS ALONE ARE NOT A STRATEGY", 540, 880, x.k(0, .1) * (1 - x.k(x.ws("Save"), .1)), (0.12, 0.13, 0.18), WHITE, 30, 14, False)
    pill(c, "NOW YOU CAN READ A CHART", 540, 960, x.k(x.ws("read"), .1) * (1 - x.k(x.ws("Save"), .1)), GOLD, INK, 30, 14)
    save_box(c, x.k(x.ws("Save"), .1), 1010)


EP = {"voice": {"en": "words12_en"}, "cap": CAP, "hook": {"en": ["12 GOLD TRADING WORDS", "LEARN THEM BEFORE YOUR FIRST TRADE"]},
      "foot": {"en": "Example chart, not live data. Education only, not financial advice."},
      "tempo": {"en": 1.12}, "gap": 0.22, "icons": False, "music": "m02_lofi_focus.mp3",
      "layout": ["gold"] * 9, "beats": [b0, b1, b2, b3, b4, b5, b6, b7, b8], "alive": True}

"""Mother candle + baby candle (remake of @threestocks Dc-VR2cKp7G, 16,303 shares / 31,959 likes, 603K views, Hindi
original). Same structure: 30 minute gold chart, price makes a new high with one big candle (the mother), the next
candle stays inside it (the baby, an inside bar), price breaks the baby's low = the sell entry, stop at the mother's
high, a fixed reward to risk target, the mirror buy when the high breaks. Ours: a 2:1 target (not 1:3), 1% risk and
the sideways day where both sides break, and NO 'always works' or 'a lot of money' claims. Brian calm."""
import math
from split import series, candles, text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import zone, note, save_box, badge, Y

CAP = {"en": [
 "One big candle, a baby candle inside it, and a clean trade plan.",
 "30 minute gold chart. Price pushes to a new high with one big candle: the mother.",
 "The next candle stays inside it: the baby, an inside bar. The market is pausing.",
 "Don't enter yet. Wait for price to break out of the baby candle.",
 "It breaks the baby's low. That's the sell trigger. Stop loss, the automatic exit, goes above the mother's high.",
 "Target: twice what you risk. Risk $10, aim for $20.",
 "Breaks the high instead? That's the buy version. In a sideways range it fakes out, so risk 1%.",
 "Save this, and share it with a friend who trades gold."]}

R = (70, 680, 930, 1230)
N = 17
CTX = series([(0, .2), (.4, .33), (.6, .29), (1, .5)], 8, 811, .016)
MOM = (.52, .81, .50, .78)
BABY = (.73, .76, .665, .70)
BRK = (.70, .71, .585, .595)
FALL = series([(0, .57), (.4, .48), (.7, .42), (1, .36)], 6, 812, .012)
DATA = CTX + [MOM, BABY, BRK] + FALL
IM, IB, IK = 8, 9, 10
ENTRY, STOP = .665, .82
TGT = ENTRY - 2 * (STOP - ENTRY)          # 2R below
UPBRK = (.71, .86, .705, .85)
UPRUN = series([(0, .86), (1, .95)], 4, 813, .01)
CHOP = CTX + [MOM, BABY, (.70, .71, .64, .645), (.645, .78, .64, .77), (.77, .775, .62, .63), (.63, .74, .62, .72)]


def cx(i): return R[0] + (i + .5) * (R[2] - R[0]) / N


def draw(c, data, upto, a=1.0):
    """data candles up to index (float: the last one grows)"""
    candles(c, (R[0], R[1], R[0] + (R[2] - R[0]) * len(data) / N, R[3]), data, clamp(upto / len(data)), a)


def momlabels(c, km, kb, a=1.0):
    if km > 0: note(c, "MOTHER", cx(IM) - 250, Y(R, .88), cx(IM) - 18, Y(R, .70), km * a, GOLD)
    if kb > 0: note(c, "BABY", cx(IB) + 120, Y(R, .92), cx(IB) + 10, Y(R, .74), kb * a, (0.62, 0.8, 1.0))


def mbox(c, k, T, col=GOLD):
    """dashed box around the mother's full range, stretching over the baby"""
    if k <= 0: return
    x0 = cx(IM) - 22; x1 = cx(IB) + 22; y0, y1 = Y(R, MOM[1]), Y(R, MOM[2])
    c.set_dash([10, 7]); c.set_source_rgba(*col, (.6 + .4 * math.sin(T * 5)) * k); c.set_line_width(4)
    c.rectangle(x0, y0, (x1 - x0) * eout(k), y1 - y0); c.stroke(); c.set_dash([])


def hline(c, v, col, k, s, right=True, dash=True, x0=None):
    if k <= 0: return
    y = Y(R, v); xa = x0 if x0 is not None else cx(IB) - 10; xb = xa + (R[2] - xa) * eout(k)
    c.set_source_rgba(*col, .95); c.set_line_width(4)
    if dash: c.set_dash([12, 8])
    c.move_to(xa, y); c.line_to(xb, y); c.stroke(); c.set_dash([])
    if s: pill(c, s, R[2] - 150 if right else xa + 120, y - 26, k, col, INK if col != DN else WHITE, 22, 10, False)


def zlabels(c, k, a, b):
    if a: pill(c, a, R[2] - 110, Y(R, (ENTRY + STOP) / 2) + 8, k, DN, WHITE, 24, 12, False)
    if b: pill(c, b, R[2] - 130, Y(R, TGT) + 40, k, UP, INK, 24, 12, False)


def b0(x):   # the whole plan on frame 1: box, stop, target, and the drop
    c = x.c; up = IK + 1 + clamp(x.f * 1.2) * len(FALL)
    fx = (cx(IK) - 30 - R[0]) / (R[2] - R[0]); kz = clamp(.6 + x.f)
    zone(c, R, ENTRY, STOP, DN, kz, None, fx, 1, x.T); zone(c, R, TGT, ENTRY, UP, kz, None, fx, 1, x.T)
    zlabels(c, kz, "STOP", "TARGET 2x")
    draw(c, DATA, up); mbox(c, 1, x.T)
    momlabels(c, 1, 1)
    pill(c, "MOTHER + BABY", 540, 625, x.k(0, .08), GOLD, INK, 36, 18)


def b1(x):
    c = x.c; up = min(8.0, 3 + clamp(x.f * 1.8) * 5); kbig = x.k(x.ws("big"), .3)
    draw(c, DATA, up + (kbig if up >= 8 else 0))
    km = x.k(x.ws("mother"), .1)
    momlabels(c, km, 0)
    pill(c, "30 MINUTE CHART", 540, 625, clamp(.5 + x.k(0, .08)), (0.12, 0.13, 0.18), WHITE, 32, 16, False)
    kn = x.k(x.ws("high"), .1)
    if kn > 0: hline(c, MOM[1], GOLD, kn, "NEW HIGH", True, True, cx(IM) - 10)


def b2(x):
    c = x.c; kb = x.k(x.ws("next"), .3)
    draw(c, DATA, IM + 1 + kb)
    mbox(c, x.k(x.ws("inside"), .25), x.T)
    momlabels(c, 1, x.k(x.ws("baby"), .1))
    pill(c, "BABY = INSIDE BAR", 540, 625, x.k(x.ws("inside", 1), .1), (0.62, 0.8, 1.0), INK, 32, 16)
    kp = x.k(x.ws("pausing"), .1)
    if kp > 0: text(c, "MARKET IS PAUSING", cx(IB) - 160, Y(R, .2), 34, WHITE, kp, "anton")


def b3(x):
    c = x.c; draw(c, DATA, IB + 1); mbox(c, 1, x.T); momlabels(c, .5, .5)
    hline(c, BABY[1], UP, x.k(x.ws("Wait"), .2), "BREAK UP?", True)
    hline(c, BABY[2], DN, x.k(x.ws("Wait"), .2), "BREAK DOWN?", True)
    kd = x.k(0, .08)
    if kd > 0:   # a pulsing hand, no entry yet
        s = 1 + .06 * math.sin(x.T * 8)
        c.save(); c.translate(300, Y(R, .2)); c.scale(s * eob(kd), s * eob(kd))
        rr(c, -170, -46, 340, 92, 46); c.set_source_rgba(*DN, .95); c.fill()
        text(c, "DON'T ENTER YET", 0, 14, 40, WHITE, 1, "anton"); c.restore()


def b4(x):
    c = x.c; kk = x.k(x.ws("breaks"), .2)
    draw(c, DATA, IK + kk); mbox(c, 1, x.T, (0.5, 0.5, 0.55)); momlabels(c, .4, .4)
    hline(c, BABY[2], DN, 1, None)
    kt = x.k(x.ws("trigger"), .1)
    if kt > 0:
        c.arc(cx(IK), Y(R, ENTRY), 16 + 30 * eout(kt) * (1 - kt) + 6, 0, 2 * math.pi); c.set_source_rgba(*GOLD, 1); c.fill()
        pill(c, "SELL TRIGGER", cx(IK) + 170, Y(R, ENTRY) + 60, kt, DN, WHITE, 30, 14)
    ks = x.k(x.ws("above"), .25)
    hline(c, STOP, DN, ks, "STOP ABOVE MOTHER HIGH", True, False, cx(IM) - 20)
    pill(c, "STOP LOSS = AUTOMATIC EXIT", 540, 625, x.k(x.ws("automatic"), .1), DN, WHITE, 30, 14)


def b5(x):
    c = x.c; up = IK + 1 + clamp(x.f * 1.3) * len(FALL)
    fx = (cx(IK) - 30 - R[0]) / (R[2] - R[0]); kt = x.k(x.ws("twice"), .25)
    zone(c, R, ENTRY, STOP, DN, 1, None, fx, 0, x.T); zone(c, R, TGT, ENTRY, UP, kt, None, fx, 1, x.T)
    zlabels(c, 1, "RISK $10", None); zlabels(c, kt, None, "TARGET $20")
    draw(c, DATA, up)
    kc = x.k(x.ws("aim"), .3)
    pill(c, "2 x RISK", 540, 625, x.k(x.ws("twice"), .1), UP, INK, 34, 16)
    if kc > 0: text(c, f"+${int(20 * eout(kc))}", 250, Y(R, .78), 90, UP, kc, "anton")


def b6(x):
    c = x.c; sw = x.ws("sideways")
    if x.f < sw:
        kk = clamp(x.f / sw * 1.4)
        draw(c, DATA[:IK] + [UPBRK] + UPRUN, IK + kk * 5); mbox(c, 1, x.T)
        hline(c, MOM[2] - .01, DN, kk, "STOP UNDER MOTHER LOW", True, False, cx(IM) - 20)
        pill(c, "MIRROR: BREAK UP = BUY SETUP", 540, 625, clamp(.4 + x.k(0, .1)), UP, INK, 30, 14)
    else:
        kk = clamp((x.f - sw) / (1 - sw) * 1.6)
        draw(c, CHOP, IK + kk * 4); mbox(c, 1, x.T)
        hline(c, BABY[1], UP, 1, None); hline(c, BABY[2], DN, 1, None)
        for i, d in enumerate(CHOP[IK:], IK):
            if kk * 4 > i - IK + .5:
                c.arc(cx(i), Y(R, d[1] if d[3] > d[0] else d[2]), 12, 0, 2 * math.pi); c.set_source_rgba(*GOLD, .9); c.fill()
        pill(c, "SIDEWAYS = FAKE BREAKS", 540, 625, x.k(sw, .1), DN, WHITE, 30, 14)
        pill(c, "RISK 1% PER TRADE", 540, Y(R, .1), x.k(x.ws("risk"), .1), GOLD, INK, 32, 16)


def b7(x):
    c = x.c; ka = clamp(.4 + x.k(0, .15))
    rows = [("1", "BIG MOTHER, BABY INSIDE", GOLD), ("2", "WAIT FOR THE BREAK", WHITE), ("3", "STOP PAST THE MOTHER", DN), ("4", "TARGET 2x RISK, RISK 1%", UP)]
    for i, (n, s, col) in enumerate(rows):
        k = clamp(ka * 1.6 - i * .15); y = 660 + i * 100
        if k <= 0: continue
        dx = 80 * (1 - eout(k))
        rr(c, 150 + dx, y - 42, 780, 84, 18); c.set_source_rgba(.08, .09, .13, .96 * k); c.fill()
        text(c, n, 210 + dx, y + 17, 48, GOLD, k, "anton")
        text(c, s, 270 + dx, y + 16, 44, col, k, "anton", "l", maxw=620)
    save_box(c, x.k(x.ws("Save"), .1), 1150)


EP = {"voice": {"en": "mothercandle_en"}, "cap": CAP, "hook": {"en": ["MOTHER CANDLE + BABY CANDLE", "ONE CLEAN TRADE PLAN"]},
      "foot": {"en": "Example chart, not live data. Education only, not financial advice."},
      "layout": ["gold"] * 8, "beats": [b0, b1, b2, b3, b4, b5, b6, b7], "music": "m02_lofi_focus.mp3", "alive": True,
      "icons": False, "tempo": {"en": 1.03}}

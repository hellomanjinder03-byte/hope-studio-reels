"""He doubled his lot when gold fell (English take on @tradingstation_academy DhKrBxLPV0P, 55,691 shares / 220,657
likes, 3.2M views; the Hindi page built it as avgdown_hi with a different look). Same beats as their skit: buy, price
drops, he adds more at a worse price, luck saves him, then the warning. Our look: a lot counter of gold bars over a full
width chart, then a split screen LUCKY DAY vs NORMAL DAY, margin call stamp, the rule and a save card.
Example numbers: 1 lot = 100 oz, so every $1 move is $100 a lot; example account $5,000."""
import math
from split import series, candles, text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK, font
from split_eps.kit import save_box, Y
from split_eps.hikit import bar_gold

CAP = {"en": [
 "Gold fell, so he doubled down instead of getting out.",
 "He bought 1 lot at 100. Price dropped to 95.",
 "Instead of exiting, he bought 2 more. That's averaging down: adding to a losing trade.",
 "On a lucky day, gold bounces back, and he feels like a genius.",
 "But on a normal day it keeps falling. 3 lots now lose 3 times as fast.",
 "At 85, his broker closes it all. That's a margin call: not enough money left to hold.",
 "The rule: your stop loss, the automatic exit, decides when you're wrong. Never add to a loser.",
 "Save this before your next trade, and send it to the friend who never cuts a loss."]}
VO = {"en": [
 "Gold fell, so he doubled down instead of getting out.",
 "He bought one lot at a hundred. Price dropped to ninety five.",
 "Instead of exiting, he bought two more. That's averaging down: adding to a losing trade.",
 "On a lucky day, gold bounces back, and he feels like a genius.",
 "But on a normal day it keeps falling. Three lots now lose three times as fast.",
 "At eighty five, his broker closes it all. That's a margin call: not enough money left to hold.",
 "The rule: your stop loss, the automatic exit, decides when you're wrong. Never add to a loser.",
 "Save this before your next trade, and send it to the friend who never cuts a loss."]}

LO, HI = 80.0, 106.0
V = lambda p: (p - LO) / (HI - LO)
Pp = lambda v, d: d if v is None else LO + v * (HI - LO)
S1 = series([(0, V(101)), (.3, V(102.5)), (1, V(95))], 9, 71, .012)
S2 = series([(0, V(95)), (.5, V(93.5)), (1, V(95))], 4, 72, .012)
LUCK = series([(0, V(95)), (.3, V(94)), (1, V(103))], 9, 73, .014)
NORM = series([(0, V(95)), (.4, V(91)), (1, V(85))], 9, 74, .014)
PURP = (0.62, 0.45, 1.0)


def run(c, r, parts, reveal, nslot, a=1.0):
    """candle arrays drawn one after another in rect r; the last one grows with reveal; returns last close and x"""
    cw = (r[2] - r[0]) / nslot; xx = r[0]; last = None
    for j, d in enumerate(parts):
        k = 1.0 if j < len(parts) - 1 else reveal
        candles(c, (xx, r[1], xx + cw * len(d), r[3]), d, k, a)
        n = max(1, math.ceil(len(d) * k))
        if k > 0: last = d[min(len(d), n) - 1][3]
        xx += cw * len(d)
    return last, xx


def hline(c, r, p, col, k, label, right=False, dash=True):
    if k <= 0: return
    y = Y(r, V(p)); x1 = r[0] + (r[2] - r[0]) * eout(k)
    c.set_source_rgba(*col, .9); c.set_line_width(3)
    if dash: c.set_dash([10, 7])
    c.move_to(r[0], y); c.line_to(x1, y); c.stroke(); c.set_dash([])
    pill(c, label, (r[2] - 110) if right else (r[0] + 110), y - 22, k, col, INK, 22, 10, False)


def lots(c, n, T, k=1.0, x0=150, y=520):
    """lot counter: one gold bar per lot, plus the count"""
    if k <= 0: return
    text(c, "LOTS", x0, y + 14, 30, MUTED, k, "bold")
    for i in range(3):
        on = clamp(n - i)
        if on > 0:
            s = eob(on) * 0.75; bar_gold(c, x0 + 120 + i * 100, y + 4 - 3 * math.sin(T * 4 + i), s, k)
        else:
            rr(c, x0 + 80 + i * 100, y - 14, 80, 34, 8); c.set_source_rgba(1, 1, 1, .08 * k); c.fill()
    text(c, str(int(round(n))), x0 + 440, y + 26, 64, GOLD, k, "anton")


def pnl(c, v, k=1.0, x=840, y=520, T=0):
    if k <= 0: return
    col = UP if v >= 0 else DN; sh = 3 * math.sin(T * 30) if v < -2500 else 0
    text(c, "P / L", x, y - 30, 24, MUTED, k, "bold")
    text(c, ("+$" if v >= 0 else "-$") + f"{abs(int(v)):,}", x + sh, y + 30, 56, col, k, "anton")


def pl_at(price, n):
    """P/L in dollars: 1 lot at 100, then 2 at 95 (100 oz a lot)"""
    v = (price - 100) * 100
    if n > 1: v += (price - 95) * 100 * (n - 1)
    return v


R = (60, 640, 990, 1270)


def title(x, s, col=WHITE):
    k = clamp(.5 + x.k(0, .1)); sc = eob(k); c = x.c
    c.save(); c.translate(540, 400); c.scale(sc, sc); text(c, s, 0, 0, 84, col, 1, "anton", maxw=960); c.restore()


def b0(x):
    c = x.c; k = clamp(.5 + x.f * 1.2)
    last, xx = run(c, R, [S1, S2], k, 26)
    n = 1 + 2 * x.k(x.ws("doubled"), .1)
    hline(c, R, 100, (0.16, 0.78, 0.74), 1, "1 LOT @ 100")
    if n > 1.1: hline(c, R, 95, PURP, clamp(n - 1), "+2 LOTS @ 95")
    lots(c, n, x.T); pnl(c, pl_at(Pp(last, 95), int(n)), 1, T=x.T)


def b1(x):
    title(x, "THE TRADE", GOLD)
    c = x.c; k = clamp(.15 + x.f * 1.1)
    last, xx = run(c, R, [S1], k, 26)
    hline(c, R, 100, (0.16, 0.78, 0.74), x.k(x.ws("bought"), .2), "1 LOT @ 100")
    lots(c, 1, x.T); pnl(c, pl_at(Pp(last, 100), 1), 1, T=x.T)
    if x.k(x.ws("95"), .1) > 0:
        pill(c, "95", xx + 30, Y(R, V(95)) + 50, x.k(x.ws("95"), .1), DN, WHITE, 30, 12)


def b2(x):
    title(x, "HE ADDS MORE", PURP)
    c = x.c; k = clamp(.2 + x.f * 1.3)
    last, xx = run(c, R, [S1, S2], k, 26)
    hline(c, R, 100, (0.16, 0.78, 0.74), 1, "1 LOT @ 100")
    ka = x.k(x.ws("bought"), .12); n = 1 + 2 * ka
    hline(c, R, 95, PURP, ka, "+2 LOTS @ 95")
    lots(c, n, x.T); pnl(c, pl_at(Pp(last, 95), int(round(n))), 1, T=x.T)
    pill(c, "AVERAGING DOWN", 540, 700, x.k(x.ws("averaging"), .1), PURP, INK, 36, 16)
    text(c, "= adding to a losing trade", 540, 770, 30, WHITE, x.k(x.ws("adding"), .1), "bold")


def side(c, r, data, reveal, title, col, a=1.0):
    pill(c, title, (r[0] + r[2]) / 2, 600, 1, col, INK, 28, 12, False)
    return run(c, r, [S2[-2:], data], reveal, 11, a)


def b3(x):
    title(x, "TWO ENDINGS", WHITE)
    c = x.c; lots(c, 3, x.T)
    kl = clamp(.1 + x.f * 1.2)
    last, xx = side(c, x.gold_r, LUCK, kl, "LUCKY DAY", UP)
    hline(c, x.gold_r, 96.7, GOLD, 1, "AVG 96.7")
    if x.s > 0.3:
        side(c, x.dxy_r, NORM, 0.0, "NORMAL DAY", DN, .4)
        text(c, "?", (x.dxy_r[0] + x.dxy_r[2]) / 2, 980, 160, MUTED, .5 + .2 * math.sin(x.T * 4), "anton")
    pnl(c, pl_at(Pp(last, 95), 3), 1, T=x.T)
    kg = x.k(x.ws("genius"), .1)
    pill(c, "GENIUS?", (x.gold_r[0] + x.gold_r[2]) / 2, 740, kg, UP, INK, 40, 16)


def b4(x):
    title(x, "TWO ENDINGS", WHITE)
    c = x.c; lots(c, 3, x.T)
    side(c, x.gold_r, LUCK, 1, "LUCKY DAY", UP, .35)
    kn = clamp(.1 + x.f * 1.15)
    last, xx = side(c, x.dxy_r, NORM, kn, "NORMAL DAY", DN)
    hline(c, x.dxy_r, 96.7, GOLD, 1, "AVG 96.7", True)
    pnl(c, pl_at(Pp(last, 95), 3), 1, T=x.T)
    kx = x.k(x.ws("3", 1), .1)
    pill(c, "3x FASTER LOSS", (x.dxy_r[0] + x.dxy_r[2]) / 2 - 40, 1130, kx, DN, WHITE, 30, 12)


def b5(x):
    title(x, "THE NORMAL DAY", DN)
    c = x.c; r = R
    last, xx = run(c, r, [S1, S2, NORM], 1, 26)
    hline(c, r, 85, DN, clamp(.4 + x.k(0, .1)), "85", True)
    km = x.k(x.ws("closes"), .08)
    n = 3 * (1 - km)
    lots(c, n, x.T); pnl(c, pl_at(85, 3), 1, T=x.T)
    if km > 0:
        c.set_source_rgba(*DN, .18 * (0.5 + 0.5 * math.sin(x.T * 10))); c.rectangle(0, 560, 1080, 720); c.fill()
        sc = 1 + 1.4 * (1 - eout(km)); c.save(); c.translate(540, 900); c.rotate(-0.1); c.scale(sc, sc)
        rr(c, -330, -80, 660, 130, 18); c.set_source_rgba(.05, .02, .03, .92); c.fill_preserve(); c.set_source_rgba(*DN, 1); c.set_line_width(7); c.stroke()
        text(c, "MARGIN CALL", 0, 30, 92, DN, 1, "anton"); c.restore()
    ka = x.k(x.ws("money"), .2)
    text(c, "ACCOUNT  $5,000  >  $1,500", 540, 1060, 36, WHITE, ka, "anton")


def b6(x):
    title(x, "THE RULE", GOLD)
    c = x.c; r = R; k = clamp(.2 + x.f * 1.3)
    last, xx = run(c, r, [S1], k, 26)
    hline(c, r, 100, (0.16, 0.78, 0.74), 1, "1 LOT @ 100")
    ks = x.k(x.ws("stop"), .15)
    hline(c, r, 97, DN, ks, "STOP LOSS 97", True, dash=False)
    if ks > 0 and last is not None and last < V(97):
        pill(c, "OUT. SMALL LOSS", 540, 700, ks, DN, WHITE, 34, 14)
    lots(c, 1, x.T); pnl(c, max(-300, pl_at(Pp(last, 100), 1)), 1, T=x.T)
    kr = x.k(x.ws("Never"), .1)
    pill(c, "NEVER ADD TO A LOSER", 540, 1190, kr, GOLD, INK, 44, 20)


def b7(x):
    title(x, "BEFORE YOUR NEXT TRADE", GOLD)
    c = x.c; k = clamp(.4 + x.k(0, .1))
    sc = eob(k); c.save(); c.translate(540, 760); c.scale(sc, sc)
    rr(c, -420, -110, 840, 220, 26); c.set_source_rgba(.06, .06, .1, .96); c.fill_preserve(); c.set_source_rgba(*DN, .9); c.set_line_width(4); c.stroke()
    text(c, "NEVER ADD TO A LOSER", 0, -10, 70, WHITE, 1, "anton")
    text(c, "The stop loss decides, not hope", 0, 60, 34, GOLD, 1, "bold")
    c.restore()
    save_box(c, x.k(x.ws("Save"), .1), 1110)


EP = {"voice": {"en": "dbl_en"}, "cap": CAP, "hook": {"en": ["HE DOUBLED DOWN", "WHEN GOLD FELL"]},
      "foot": {"en": "Example numbers (1 lot = 100 oz), not live data. Education only, not financial advice."},
      "layout": ["gold", "gold", "gold", "split", "split", "gold", "gold", "gold"],
      "beats": [b0, b1, b2, b3, b4, b5, b6, b7], "music": "m01_tense_cinematic.mp3", "alive": True, "icons": False,
      "glow": {"en": ((0.9, 0.25, 0.25), (0.9, 0.65, 0.15))}}

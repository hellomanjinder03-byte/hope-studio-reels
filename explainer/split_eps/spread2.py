"""Spread, motion rebuild (owner 19 Dec). Red 1 second after entry: bid/ask, spread = broker fee, 0.1 lot = $10/$1."""
import math
from split import series, candles, text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import save_box, Y

CAP = {"en": [
 "One second after he clicked buy, he was three dollars down, and gold didn't even move.",
 "Your broker shows two prices. You buy at the higher one, the ask. You sell at the lower one, the bid.",
 "The gap between them is the spread. Here, thirty cents. It's the broker's fee, paid the moment you enter.",
 "At point one lot, every dollar gold moves is ten dollars. So thirty cents costs three dollars, instantly.",
 "His target was one dollar away, ten dollars profit. The spread already ate almost a third.",
 "So check the spread before you click, and avoid big news minutes, when it gets wider. Save this, and share it with a trader friend."]}


def ticket(c, k, T, jit=True, hi_buy=0.0, hi_sell=0.0, y=900):
    """the broker ticket: SELL bid / BUY ask, prices flicker by a cent"""
    if k <= 0: return
    s = eob(k); c.save(); c.translate(540, y); c.scale(s, s)
    j = (int(T * 6) % 3) * 0.01 if jit else 0
    for i, (lab, px, col, hl) in enumerate((("SELL", 4000.00 + j, DN, hi_sell), ("BUY", 4000.30 + j, UP, hi_buy))):
        xx = -190 + i * 380
        rr(c, xx - 175, -110, 350, 220, 26); c.set_source_rgba(*col, .85 + .15 * hl); c.fill()
        if hl > 0:
            c.set_source_rgba(1, 1, 1, .9 * hl); c.set_line_width(6); rr(c, xx - 183, -118, 366, 236, 30); c.stroke()
        text(c, lab, xx, -50, 40, WHITE, 1, "anton"); text(c, f"{px:,.2f}", xx, 40, 64, WHITE, 1, "anton")
        text(c, "BID" if i == 0 else "ASK", xx, 92, 26, WHITE, .8, "bold")
    c.restore()


def b0(x):
    c = x.c
    ticket(c, clamp(0.4 + x.k(0, .1)), x.T, hi_buy=x.k(.05, .06), y=760)
    kp = x.k(.18, .1)
    if kp > 0:   # a P/L meter flipping red straight away
        v = -3 * eout(kp)
        rr(c, 270, 960, 540, 150, 24); c.set_source_rgba(.08, .09, .13, .95); c.fill()
        text(c, "OPEN P/L", 540, 1005, 28, MUTED, 1, "bold"); text(c, f"-${abs(v):.2f}", 540, 1085, 80, DN, 1, "anton")
    kg = x.k(x.ws("didn't"), .1)
    pill(c, "GOLD DIDN'T MOVE", 540, 1210, kg, (0.10, 0.12, 0.18), WHITE, 30, 14, False)


def b1(x):
    c = x.c
    pill(c, "2 PRICES", 540, 575, x.k(.02), GOLD, INK, 40, 20)
    ticket(c, clamp(0.4 + x.k(0, .1)), x.T, hi_buy=x.k(x.ws("higher"), .08), hi_sell=x.k(x.ws("lower"), .08))
    kb = x.k(x.ws("higher"), .1); ks = x.k(x.ws("lower"), .1)
    pill(c, "YOU BUY HIGHER", 730, 1120, kb, UP, INK, 28, 14)
    pill(c, "YOU SELL LOWER", 350, 1200, ks, DN, WHITE, 28, 14)


def b2(x):
    c = x.c
    pill(c, "THE SPREAD", 540, 575, x.k(.02), GOLD, INK, 40, 20)
    # price ladder with the gap opening up
    kg = x.k(x.ws("gap"), .2); gap = 260 * eout(kg)
    yb = 960 + gap / 2; ya = 960 - gap / 2
    for y_, lab, col in ((ya, "ASK 4,000.30", UP), (yb, "BID 4,000.00", DN)):
        c.set_source_rgba(*col, 1); c.set_line_width(5); c.move_to(160, y_); c.line_to(920, y_); c.stroke()
        text(c, lab, 300, y_ - 14, 32, col, 1, "anton")
    if kg > 0:
        c.rectangle(160, ya, 760, gap); c.set_source_rgba(*GOLD, .18 * kg); c.fill()
        text(c, "$0.30", 760, 980, 80, GOLD, kg, "anton")
    kf = x.k(x.ws("fee"), .1)
    pill(c, "BROKER'S FEE", 540, 1240, kf, GOLD, INK, 32, 16)


def b3(x):
    c = x.c
    pill(c, "0.1 LOT = $10 PER $1", 540, 575, x.k(.02), GOLD, INK, 36, 18)
    kk = x.k(x.ws("thirty"), .2)
    text(c, "$0.30", 300, 900, 90, GOLD, clamp(0.4 + x.k(0, .1)), "anton")
    text(c, "x 10", 540, 900, 70, WHITE, x.k(x.ws("thirty"), .1), "anton")
    if kk > 0:
        s = 1 + .1 * math.sin(x.T * 8) * (1 - kk)
        c.save(); c.translate(800, 880); c.scale(s, s); text(c, f"-${3 * eout(kk):.2f}", 0, 20, 100, DN, 1, "anton"); c.restore()
    pill(c, "INSTANTLY", 540, 1120, x.k(x.ws("instantly"), .1), DN, WHITE, 36, 18)


def b4(x):
    c = x.c
    pill(c, "HIS $1 TARGET", 540, 575, x.k(.02), GOLD, INK, 40, 20)
    # target bar = $10, spread eats 30% of it
    k = clamp(0.4 + x.k(0, .2)); w = 760 * eout(k)
    rr(c, 160, 860, w, 110, 18); c.set_source_rgba(*UP, 1); c.fill()
    text(c, "TARGET +$10", 160 + w / 2, 930, 40, INK, k, "anton")
    ke = x.k(x.ws("ate"), .3); we = 760 * .3 * eout(ke)
    if ke > 0:
        rr(c, 160, 860, we, 110, 18); c.set_source_rgba(*DN, 1); c.fill()
        text(c, "-$3", 160 + we / 2, 935, 44, WHITE, ke, "anton")
        text(c, "30% GONE BEFORE IT STARTS", 540, 1060, 40, DN, ke, "anton")


def b5(x):
    c = x.c; ks = x.k(x.ws("save") - .02); a = 1 - .7 * ks
    ticket(c, a, x.T, y=820)
    kn = x.k(x.ws("news"), .15)
    if kn > 0:
        w = 20 + 160 * eout(kn) * (0.8 + .2 * math.sin(x.T * 9))
        c.set_source_rgba(*DN, a); c.set_line_width(5); c.move_to(540 - w, 1060); c.line_to(540 + w, 1060); c.stroke()
        text(c, "NEWS = WIDER SPREAD", 540, 1120, 36, DN, a * kn, "anton")
    pill(c, "CHECK THE SPREAD FIRST", 540, 575, x.k(.02) * a, GOLD, INK, 36, 18)
    save_box(c, ks)


EP = {"voice": {"en": "spread2_en"}, "cap": CAP, "hook": {"en": ["RED 1 SECOND AFTER BUYING?", "GOLD DIDN'T EVEN MOVE"]},
      "foot": {"en": "Example prices, not live data. Education only, not financial advice."},
      "layout": ["gold"] * 6, "beats": [b0, b1, b2, b3, b4, b5], "music": "m02_lofi_focus.mp3", "alive": True}

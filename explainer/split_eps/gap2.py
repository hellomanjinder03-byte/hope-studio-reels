"""Monday gap, motion rebuild (owner 19 Dec). Planned -$5, real -$15 at 0.01 lot."""
import math
from split import series, candles, text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import save_box, Y

CAP = {"en": [
 "He planned to lose five dollars. He lost fifteen. Gold jumped right over his stop.",
 "Gold closes on Friday night and opens on Monday. A gap is when Monday opens at a different price, with no trades in between.",
 "Friday's close, four thousand. His stop, five dollars lower. Monday opens at three thousand nine hundred and eighty five.",
 "A stop loss is an order, not a wall. It closes at the first price available, and that price was ten dollars worse.",
 "At point zero one lot, a five dollar plan became a fifteen dollar loss. Three times his plan.",
 "Holding over the weekend? Use a smaller lot, or close before Friday's end. Save this, and share it with a trader friend."]}

FRI = series([(0, .55), (.5, .7), (1, .72)], 16, 81, .012)
MON = series([(0, .32), (1, .22)], 6, 82, .012)
# value scale: .72 = 4,000 ; .62 = 3,995 ; .42 = 3,985  (20 units per $1... .02 per $1)
def lv(p): return 0.72 + (p - 4000) * 0.02


def chart(x, kmon, a=1.0, wk=0.0):
    c = x.c; r = x.gold_r; x0, y0, x1, y1 = r
    candles(c, (x0, y0, x0 + (x1 - x0) * .48, y1), FRI, clamp(0.4 + x.f), a)
    if wk > 0:
        xa = x0 + (x1 - x0) * .5; xb = x0 + (x1 - x0) * .64
        c.rectangle(xa, y0, (xb - xa) * eout(wk), y1 - y0); c.set_source_rgba(1, 1, 1, .06 * a); c.fill()
        text(c, "WEEKEND", (xa + xb) / 2, y0 + 60, 26, MUTED, wk * a, "bold"); text(c, "NO TRADES", (xa + xb) / 2, y0 + 95, 22, MUTED, wk * a, "bold")
    if kmon > 0:
        candles(c, (x0 + (x1 - x0) * .66, y0, x1, y1), [(lv(3985) + .02, lv(3985) + .03, lv(3985) - .02, lv(3985))] + MON[1:], kmon, a)


def stopline(x, k, a=1.0):
    c = x.c; r = x.gold_r
    if k <= 0: return
    y = Y(r, lv(3995)); c.set_dash([12, 8]); c.set_source_rgba(*DN, k * a); c.set_line_width(4); c.move_to(r[0], y); c.line_to(r[0] + (r[2] - r[0]) * eout(k), y); c.stroke(); c.set_dash([])
    text(c, "STOP 3,995", r[0] + (r[2] - r[0]) * .84, y - 16, 28, DN, k * a, "anton")


def b0(x):
    c = x.c; kj = x.k(x.ws("jumped"), .15)
    chart(x, kj, wk=x.k(0, .1)); stopline(x, clamp(0.5 + x.k(0, .1)))
    text(c, "PLANNED -$5", 300, 700, 50, WHITE, clamp(0.4 + x.k(0, .1)), "anton")
    kl = x.k(x.ws("fifteen"), .1)
    if kl > 0:
        s = eob(kl); c.save(); c.translate(780, 700); c.scale(s, s); text(c, "REAL -$15", 0, 0, 56, DN, 1, "anton"); c.restore()


def b1(x):
    c = x.c; pill(c, "WHAT IS A GAP?", 540, 575, x.k(.02), GOLD, INK, 40, 20)
    chart(x, x.k(x.ws("monday"), .15), wk=x.k(x.ws("friday"), .15))
    kg = x.k(x.ws("gap"), .15)
    if kg > 0:
        r = x.gold_r; xx = r[0] + (r[2] - r[0]) * .65
        c.set_source_rgba(*GOLD, kg); c.set_line_width(5); c.move_to(xx, Y(r, .72)); c.line_to(xx, Y(r, lv(3985))); c.stroke()
        pill(c, "THE GAP", xx, Y(r, .55), kg, GOLD, INK, 30, 14)


def b2(x):
    c = x.c; r = x.gold_r
    chart(x, x.k(x.ws("monday"), .15), wk=1)
    pill(c, "FRIDAY CLOSE 4,000", 300, 660, x.k(.03), (0.10, 0.12, 0.18), WHITE, 28, 14, False)
    stopline(x, x.k(x.ws("stop"), .15))
    km = x.k(x.ws("monday"), .1)
    pill(c, "MONDAY OPEN 3,985", 760, 1220, km, DN, WHITE, 30, 14)


def b3(x):
    c = x.c; r = x.gold_r
    chart(x, 1, wk=1); stopline(x, 1)
    pill(c, "AN ORDER, NOT A WALL", 540, 575, x.k(x.ws("order"), .1), GOLD, INK, 36, 18)
    kf = x.k(x.ws("first"), .15)
    if kf > 0:
        xx = r[0] + (r[2] - r[0]) * .69; y1 = Y(r, lv(3995)); y2 = Y(r, lv(3985))
        c.set_source_rgba(*DN, kf); c.set_line_width(6); c.move_to(xx, y1); c.line_to(xx, y1 + (y2 - y1) * eout(kf)); c.stroke()
        c.arc(xx, y2, 14 * eout(kf), 0, 6.3); c.fill()
        pill(c, "CLOSED AT 3,985", xx + 40, y2 + 70, x.k(x.ws("first") + .1, .1), DN, WHITE, 28, 14)
    kw = x.k(x.ws("worse"), .1)
    pill(c, "$10 WORSE", 760, 700, kw, DN, WHITE, 34, 16)


def b4(x):
    c = x.c
    pill(c, "0.01 LOT = $1 PER $1", 540, 575, x.k(.02), GOLD, INK, 36, 18)
    for i, (lab, v, col) in enumerate((("PLAN", 5, WHITE), ("REAL", 15, DN))):
        k = clamp(0.3 + x.k(i * .25, .25)); xx = 330 + i * 420; h = 22 * v * eout(k)
        rr(c, xx - 90, 700, 180, h, 14); c.set_source_rgba(*col, 1); c.fill()
        text(c, lab, xx, 670, 34, col, k, "bold")
        text(c, f"-${v * eout(k):.0f}", xx, 700 + h + 70, 70, col, k, "anton")
    kt = x.k(x.ws("three"), .1)
    if kt > 0:
        s = eob(kt); c.save(); c.translate(760, 1250); c.scale(s, s); text(c, "3x THE PLAN", 0, 0, 50, DN, 1, "anton"); c.restore()


def b5(x):
    c = x.c; ks = x.k(x.ws("save") - .02); a = 1 - .7 * ks
    chart(x, 1, a * .5, wk=1)
    pill(c, "WEEKEND RULE", 540, 575, x.k(.02) * a, GOLD, INK, 40, 20)
    pill(c, "SMALLER LOT", 330, 800, x.k(x.ws("smaller"), .1) * a, UP, INK, 34, 16)
    pill(c, "OR CLOSE ON FRIDAY", 720, 900, x.k(x.ws("close"), .1) * a, UP, INK, 34, 16)
    save_box(c, ks, 1050)


EP = {"voice": {"en": "gap2_en"}, "cap": CAP, "hook": {"en": ["PLANNED TO LOSE $5", "LOST $15 ON MONDAY"]},
      "foot": {"en": "Example prices, not live data. Education only, not financial advice."},
      "layout": ["gold"] * 6, "beats": [b0, b1, b2, b3, b4, b5], "music": "m02_lofi_focus.mp3", "alive": True}

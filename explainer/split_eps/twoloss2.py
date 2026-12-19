"""The 2 loss rule, motion rebuild (owner 19 Dec: old card version boring and 80 s). Under 40 s, chart always moving."""
import math, random
from split import series, candles, text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import zone, save_box, Y, badge

CAP = {"en": [
 "He lost sixty dollars today. Two normal losses cost twenty. One angry trade cost forty.",
 "That angry trade is revenge trading. A bigger lot right after a loss, just to win it back.",
 "Trade one, a normal ten dollar loss. Trade two, another ten.",
 "Then anger took over. Four times the lot. Minus forty.",
 "So use the two loss rule. Two losses in one day? Close the chart. Come back tomorrow.",
 "Same day with the rule: minus twenty, not sixty. Save this, and share it with a trader friend."]}

DAY = series([(0, .55), (.2, .62), (.33, .48), (.45, .6), (.6, .45), (.72, .66), (1, .25)], 36, 61, .014)


def bal(c, v, k, col=None, y=700, size=110):
    if k <= 0: return
    col = col or (DN if v < 0 else WHITE)
    s = f"-${abs(v):,.0f}" if v < 0 else f"${v:,.0f}"
    text(c, s, 540, y + 40, size, col, k, "anton")
    text(c, "TODAY", 540, y - 50, 26, MUTED, k, "bold")


def shake(c, T, t0, t1, amp=10):
    if t0 <= T <= t1:
        k = 1 - (T - t0) / (t1 - t0); c.translate(amp * k * math.sin(T * 90), amp * k * math.cos(T * 70))


def trade(c, r, x0f, x1f, ent, stop, k, lot, big=False):
    """entry line + stop line + lot tag, then the loss tag"""
    if k <= 0: return
    x0, y0, x1, y1 = r; xa = x0 + (x1 - x0) * x0f; xb = x0 + (x1 - x0) * x1f
    w = (xb - xa) * eout(k)
    c.set_source_rgba(*GOLD, .9); c.set_line_width(4 if big else 3); c.move_to(xa, Y(r, ent)); c.line_to(xa + w, Y(r, ent)); c.stroke()
    c.set_dash([10, 6]); c.set_source_rgba(*DN, .9); c.move_to(xa, Y(r, stop)); c.line_to(xa + w, Y(r, stop)); c.stroke(); c.set_dash([])
    c.rectangle(xa, Y(r, ent), w, Y(r, stop) - Y(r, ent)); c.set_source_rgba(*DN, .14); c.fill()
    pill(c, f"LOT {lot}", xa + 90, Y(r, ent) - 34, k, (0.10, 0.12, 0.18), GOLD if not big else DN, 26 if not big else 34, 12, False)


def b0(x):
    c = x.c; r = x.gold_r
    candles(c, r, DAY, clamp(0.35 + x.f))
    v = -60 * eout(clamp(0.3 + x.f / 0.25))
    bal(c, v, x.k(0, .05))
    k2 = x.k(x.ws("normal"), .1); k4 = x.k(x.ws("angry"), .1)
    pill(c, "2 NORMAL LOSSES  -$20", 540, 1130, k2, (0.10, 0.12, 0.18), WHITE, 30, 14, False)
    pill(c, "1 ANGRY TRADE  -$40", 540, 1210, k4, DN, WHITE, 34, 16)


def b1(x):
    c = x.c; r = x.gold_r
    candles(c, r, DAY, 0.5, 0.45)
    pill(c, "REVENGE TRADING", 540, 575, x.k(.02), DN, WHITE, 40, 20)
    # the lot block swelling up
    kb = x.k(x.ws("bigger"), .3); s = 1 + 3 * eout(kb) + 0.08 * math.sin(x.T * 8) * kb
    c.save(); c.translate(540, 930); c.scale(s, s)
    rr(c, -45, -30, 90, 60, 10); c.set_source_rgba(*(DN if kb > .5 else GOLD), 1); c.fill()
    text(c, "0.08" if kb > .5 else "0.02", 0, 12, 30, INK, 1, "anton"); c.restore()
    text(c, "LOT SIZE", 540, 760, 28, MUTED, x.k(.05), "bold")
    kw = x.k(x.ws("win"), .1)
    pill(c, "JUST TO WIN IT BACK", 540, 1210, kw, (0.10, 0.12, 0.18), WHITE, 30, 14, False)


def b2(x):
    c = x.c; r = x.gold_r
    p = series([(0, .6), (.25, .66), (.45, .5), (.55, .62), (.75, .66), (1, .5)], 26, 62, .012)
    candles(c, r, p, clamp(0.15 + x.f))
    k1 = x.k(.03, .15); k2 = x.k(x.ws("two"), .15)
    trade(c, r, 0.08, 0.45, .62, .52, k1, "0.02")
    trade(c, r, 0.55, 0.95, .64, .54, k2, "0.02")
    l1 = x.k(x.ws("ten"), .1); l2 = x.k(x.ws("another"), .1)
    if l1 > 0: text(c, "-$10", r[0] + (r[2] - r[0]) * 0.27, Y(r, .44), 64, DN, l1, "anton")
    if l2 > 0: text(c, "-$10", r[0] + (r[2] - r[0]) * 0.75, Y(r, .46), 64, DN, l2, "anton")
    badge(c, 1, 110, 650, k1); badge(c, 2, 240, 650, k2)


def b3(x):
    c = x.c; r = x.gold_r; ta = x.ws("minus")
    c.save(); shake(c, x.f, ta, ta + .12, 14)
    p = series([(0, .62), (.3, .66), (1, .2)], 18, 63, .014)
    candles(c, r, p, clamp(0.1 + x.f * 1.2))
    trade(c, r, 0.08, 0.95, .64, .44, x.k(x.ws("four"), .15), "0.08", True)
    kl = x.k(ta, .08)
    if kl > 0:
        s = eob(kl); c.save(); c.translate(540, 1060); c.scale(s, s); text(c, "-$40", 0, 40, 150, DN, 1, "anton"); c.restore()
    c.restore()
    badge(c, 3, 110, 650, x.k(0, .1))
    pill(c, "ANGER TOOK OVER", 540, 575, x.k(.03), DN, WHITE, 38, 18)
    if kl > 0 and x.f < ta + .05:
        c.set_source_rgba(*DN, .25 * (1 - (x.f - ta) / .05)); c.paint()


def b4(x):
    c = x.c; r = x.gold_r
    candles(c, r, DAY, 0.62, 0.8)
    pill(c, "THE 2 LOSS RULE", 540, 575, x.k(.02), GOLD, INK, 40, 20)
    kc = x.k(x.ws("close"), .25)
    if kc > 0:   # shutter slides down over the chart
        x0, y0, x1, y1 = r; h = (y1 - y0 + 40) * eout(kc)
        c.rectangle(0, y0 + 30, 1080, h); c.set_source_rgba(.05, .05, .08, .96); c.fill()
        for i in range(int(h // 40)):
            c.rectangle(0, y0 + 30 + i * 40, 1080, 3); c.set_source_rgba(1, 1, 1, .06); c.fill()
        kl = x.k(x.ws("close") + .12, .1)
        if kl > 0:
            s = eob(kl); c.save(); c.translate(540, 900); c.scale(s, s)
            c.set_source_rgba(*GOLD, 1); c.set_line_width(16); c.new_sub_path(); c.arc(0, -60, 55, math.pi, 0); c.stroke()
            rr(c, -85, -60, 170, 140, 18); c.fill(); c.arc(0, 0, 16, 0, 6.3); c.set_source_rgba(*INK, 1); c.fill(); c.restore()
            text(c, "CHART CLOSED", 540, 1080, 44, WHITE, kl, "anton")
        kt = x.k(x.ws("tomorrow"), .1)
        pill(c, "COME BACK TOMORROW", 540, 1180, kt, UP, INK, 32, 16)
    else:
        for i in range(2):
            kk = x.k(x.ws("two") + i * .04, .08)
            if kk > 0:
                s = eob(kk); c.save(); c.translate(420 + i * 240, 900); c.scale(s, s)
                c.arc(0, 0, 80, 0, 6.3); c.set_source_rgba(*DN, 1); c.fill(); text(c, "L", 0, 30, 90, WHITE, 1, "anton"); c.restore()


def b5(x):
    c = x.c; ks = x.k(x.ws("save") - .02); a = 1 - .7 * ks
    for i, (lab, v, col) in enumerate((("NO RULE", 60, DN), ("2 LOSS RULE", 20, UP))):
        k = clamp(0.2 + x.k(i * .12, .25))
        xx = 330 + i * 420; h = 420 * v / 60 * eout(k)
        rr(c, xx - 90, 700, 180, h, 14); c.set_source_rgba(*col, a); c.fill()
        text(c, lab, xx, 670, 32, col, a * clamp(k * 3), "bold")
        if k > 0: text(c, f"-${v * eout(k):.0f}", xx, 700 + h + 70, 70, col, a, "anton")
    kk = x.k(x.ws("not") + .02, .1)
    pill(c, "$40 KEPT", 540, 575, kk * a, UP, INK, 40, 20)
    save_box(c, ks)


EP = {
    "voice": {"en": "twoloss2_en"},
    "cap": CAP,
    "hook": {"en": ["HE LOST $60 TODAY", "ONE ANGRY TRADE DID IT"]},
    "foot": {"en": "Example numbers, not live data. Education only, not financial advice."},
    "layout": ["gold"] * 6,
    "beats": [b0, b1, b2, b3, b4, b5],
    "music": "m02_lofi_focus.mp3",
    "alive": True,
}

"""Win rate myth, motion rebuild (owner 19 Dec). 9 of 10 wins and still -$60; trader B 4 of 10 and +$60."""
import math
from split import series, candles, text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import save_box, Y

CAP = {"en": [
 "He won nine out of ten trades, and still lost sixty dollars this week.",
 "Win rate is just how many trades end in profit. Nine out of ten is ninety percent.",
 "But every win was tiny. He grabbed ten dollars the moment he saw green. Nine wins, ninety dollars.",
 "Then one loss, with no stop loss. He held and hoped. Minus one hundred and fifty.",
 "Trader B wins only four out of ten. But each win makes thirty, and every loss is capped at ten. Plus sixty.",
 "So compare your average win with your average loss, and always use a stop. Save this, and share it with a trader friend."]}


def dots(c, res, k_of, y=1000, r=34, gap=88):
    x0 = 540 - gap * (len(res) - 1) / 2
    for i, w in enumerate(res):
        k = k_of(i)
        if k <= 0: continue
        s = eob(k); c.save(); c.translate(x0 + i * gap, y); c.scale(s, s)
        c.arc(0, 0, r, 0, 6.3); c.set_source_rgba(*(UP if w else DN), 1); c.fill()
        c.set_source_rgba(*INK, 1); c.set_line_width(7); c.set_line_cap(1)
        if w: c.move_to(-13, 0); c.line_to(-3, 11); c.line_to(15, -11)
        else: c.move_to(-11, -11); c.line_to(11, 11); c.move_to(11, -11); c.line_to(-11, 11)
        c.stroke(); c.restore()


def money(c, v, y, k, size=120, x=540, back=False):
    if k <= 0: return
    s = (f"+${v:,.0f}" if v > 0 else f"-${abs(v):,.0f}") if abs(v) >= 0.5 else "$0"
    if back:
        rr(c, x - size * 1.5, y - size * 0.85, size * 3, size * 1.1, 20); c.set_source_rgba(.03, .03, .05, .85 * k); c.fill()
    text(c, s, x, y, size, UP if v > 0 else DN if v < 0 else WHITE, k, "anton")


A = [1] * 9 + [0]


def b0(x):
    c = x.c
    dots(c, A, lambda i: clamp(0.3 + x.k(i * .035, .06)), 760)
    text(c, "90% WIN RATE", 540, 900, 64, UP, 1, "anton")
    v = -60 * eout(x.k(x.ws("still") - .05, .25)) if x.ws("still") > 0 else 0
    kk = x.k(x.ws("still") - .05, .25)
    if kk > 0:
        c.save(); c.translate(540, 1110); s = 1 + .08 * math.sin(x.T * 7) * kk; c.scale(s, s); money(c, v, 0, 1, 150, x=0); c.restore()
        text(c, "THIS WEEK", 540, 1190, 28, MUTED, kk, "bold")


def b1(x):
    c = x.c
    pill(c, "WIN RATE", 540, 575, x.k(.02), GOLD, INK, 40, 20)
    dots(c, A, lambda i: clamp(0.3 + x.k(i * .045, .08)), 800)
    n = sum(1 for i in range(9) if x.k(i * .045, .08) > .3)
    text(c, f"{n} OF 10", 540, 960, 60, WHITE, x.k(.1), "anton")
    kp = x.k(x.ws("ninety"), .15)
    if kp > 0:   # ring gauge to 90%
        c.set_source_rgba(1, 1, 1, .12); c.set_line_width(26); c.arc(540, 1120, 90, 0, 6.3); c.stroke()
        c.set_source_rgba(*UP, 1); c.arc(540, 1120, 90, -math.pi / 2, -math.pi / 2 + 2 * math.pi * .9 * eout(kp)); c.stroke()
        text(c, f"{90 * eout(kp):.0f}%", 540, 1140, 56, UP, 1, "anton")


def b2(x):
    c = x.c; r = x.gold_r
    pill(c, "TINY WINS", 540, 575, x.k(.02), UP, INK, 40, 20)
    p = series([(0, .3), (1, .7)], 18, 71, .012)
    candles(c, r, p, clamp(0.2 + x.f), .45)
    n = 0
    for i in range(9):
        k = x.k(x.ws("grabbed") + i * .045, .06)
        if k <= 0: continue
        n += 1
        xx = 160 + (i % 9) * 95; yy = 1150 - 40 * eout(k)
        c.arc(xx, yy, 34, 0, 6.3); c.set_source_rgba(*GOLD, k); c.fill(); text(c, "+10", xx, yy + 10, 26, INK, k, "anton")
    money(c, 10 * n, 800, x.k(x.ws("grabbed"), .05), 130)


def b3(x):
    c = x.c; r = x.gold_r
    pill(c, "NO STOP LOSS", 540, 575, x.k(.02), DN, WHITE, 40, 20)
    p = series([(0, .82), (.2, .8), (1, .1)], 20, 72, .016)
    sh = x.k(x.ws("minus"), .12)
    c.save()
    if 0 < sh < 1: c.translate(12 * (1 - sh) * math.sin(x.T * 90), 0)
    candles(c, r, p, clamp(0.15 + x.f * 1.1))
    c.set_dash([12, 8]); c.set_source_rgba(1, 1, 1, .25); c.set_line_width(3); c.move_to(r[0], Y(r, .7)); c.line_to(r[2], Y(r, .7)); c.stroke(); c.set_dash([])
    text(c, "NO STOP HERE", r[0] + 150, Y(r, .7) - 14, 24, MUTED, x.k(.05), "bold")
    c.restore()
    kh = x.k(x.ws("hoped"), .1)
    pill(c, "HOLD AND HOPE", 540, 660, kh * (1 - sh), (0.10, 0.12, 0.18), WHITE, 30, 14, False)
    if sh > 0:
        money(c, -150 * eout(sh), 1040, 1, 150, back=True)
        text(c, "+$90  -$150  =  -$60", 540, 1180, 44, WHITE, x.k(x.ws("minus") + .1, .1), "anton")


B = [1, 0, 0, 1, 0, 1, 0, 0, 1, 0]


def b4(x):
    c = x.c
    pill(c, "TRADER B", 540, 575, x.k(.02), GOLD, INK, 40, 20)
    tot = 0
    for i, w in enumerate(B):
        k = x.k(.08 + i * .05, .08)
        if k <= 0: continue
        tot += 30 if w else -10
        xx = 145 + i * 88; h = (200 if w else 66) * eout(k)
        if w: rr(c, xx - 30, 980 - h, 60, h, 8); c.set_source_rgba(*UP, 1); c.fill(); text(c, "+30", xx, 980 - h - 14, 24, UP, k, "bold")
        else: rr(c, xx - 30, 980, 60, h, 8); c.set_source_rgba(*DN, 1); c.fill(); text(c, "-10", xx, 980 + h + 30, 24, DN, k, "bold")
    c.set_source_rgba(1, 1, 1, .3); c.set_line_width(2); c.move_to(90, 980); c.line_to(990, 980); c.stroke()
    kc = x.k(x.ws("capped"), .1)
    if kc > 0:
        c.set_dash([10, 6]); c.set_source_rgba(*DN, kc); c.set_line_width(3); c.move_to(90, 1046); c.line_to(990, 1046); c.stroke(); c.set_dash([])
        text(c, "STOP", 960, 1076, 22, DN, kc, "bold")
    text(c, "40% WIN RATE", 540, 700, 50, WHITE, x.k(.05), "anton")
    money(c, tot, 1220, x.k(.1), 100)


def b5(x):
    c = x.c; ks = x.k(x.ws("save") - .02); a = 1 - .7 * ks
    for i, (lab, wr, aw, al, res) in enumerate((("TRADER A", "90% WINS", "$10", "$150", -60), ("TRADER B", "40% WINS", "$30", "$10", 60))):
        k = clamp(0.25 + x.k(i * .1, .2)); xx = 290 + i * 500
        rr(c, xx - 220, 640, 440, 520, 24); c.set_source_rgba(.08, .09, .13, .95 * a * k); c.fill()
        text(c, lab, xx, 700, 40, GOLD, a * k, "anton"); text(c, wr, xx, 760, 30, WHITE, a * k, "bold")
        ka = x.k(x.ws("average"), .1)
        text(c, f"AVG WIN {aw}", xx, 860, 36, UP, a * ka, "anton"); text(c, f"AVG LOSS {al}", xx, 920, 36, DN, a * ka, "anton")
        text(c, (f"+${res}" if res > 0 else f"-${-res}"), xx, 1080, 90, UP if res > 0 else DN, a * k, "anton")
    pill(c, "ALWAYS USE A STOP", 540, 575, x.k(x.ws("always"), .1) * a, GOLD, INK, 36, 18)
    save_box(c, ks)


EP = {
    "voice": {"en": "winrate2_en"},
    "cap": CAP,
    "hook": {"en": ["9 WINS OUT OF 10", "AND HE STILL LOST $60"]},
    "foot": {"en": "Example numbers, not live data. Education only, not financial advice."},
    "layout": ["gold"] * 6,
    "beats": [b0, b1, b2, b3, b4, b5],
    "music": "m02_lofi_focus.mp3",
    "alive": True,
}

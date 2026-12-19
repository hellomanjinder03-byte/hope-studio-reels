"""Gold trading roadmap, motion rebuild (owner 19 Dec). 6 steps on a path that draws itself."""
import math
from split import series, candles, text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import save_box, Y, badge

CAP = {"en": [
 "Most beginners jump straight to strategies. Here's the whole gold trading path, in six steps.",
 "Step one, learn three words. Lot, how much gold you trade. Pip, the smallest price step. Spread, the broker's cut.",
 "Step two, risk first. Never risk more than one percent. On a thousand dollar account, that's ten.",
 "Step three, mark the key levels, where price turned before.",
 "Step four, master one setup. Just one, with exact rules.",
 "Step five, thirty demo trades. Step six, go live at point zero one lot, and grow slowly."]}

PTS = [(150, 1220), (330, 1090), (540, 1180), (720, 1010), (880, 1110), (960, 980)]


def path(c, upto, a=1.0, T=0):
    """zigzag road with 6 stops; upto = how many stops are lit (float)"""
    c.set_line_cap(1); c.set_source_rgba(1, 1, 1, .12 * a); c.set_line_width(14)
    for i, p in enumerate(PTS): (c.move_to if i == 0 else c.line_to)(*p)
    c.stroke()
    n = clamp(upto / 5, 0, 1) * 5
    c.set_source_rgba(*GOLD, a); c.set_line_width(14)
    c.move_to(*PTS[0])
    for i in range(1, 6):
        u = clamp(n - (i - 1))
        if u <= 0: break
        x0, y0 = PTS[i - 1]; x1, y1 = PTS[i]; c.line_to(x0 + (x1 - x0) * u, y0 + (y1 - y0) * u)
    c.stroke()
    for i, (px, py) in enumerate(PTS):
        on = upto >= i - 0.01
        c.arc(px, py, 40, 0, 6.3); c.set_source_rgba(*(GOLD if on else (.2, .22, .28)), a); c.fill()
        text(c, str(i + 1), px, py + 16, 44, INK if on else MUTED, a, "anton")
    i = int(min(5, max(0, upto)))
    px, py = PTS[i]; c.arc(px, py, 52 + 6 * math.sin(T * 6), 0, 6.3); c.set_source_rgba(*GOLD, .5 * a); c.set_line_width(4); c.stroke()


def b0(x):
    c = x.c; path(c, 5 * eout(clamp(0.15 + x.f * 1.1)), 1, x.T)
    pill(c, "MOST SKIP STRAIGHT TO STRATEGY", 540, 700, x.k(.02), DN, WHITE, 30, 14)


def card(c, k, lines, y=700):
    if k <= 0: return
    s = eob(k); c.save(); c.translate(540, y); c.scale(s, s)
    h = 80 + 70 * len(lines); rr(c, -400, -60, 800, h, 24); c.set_source_rgba(.08, .09, .13, .96); c.fill_preserve(); c.set_source_rgba(*GOLD, .5); c.set_line_width(2); c.stroke()
    for i, (a_, b_, col) in enumerate(lines):
        text(c, a_, -360, 10 + i * 70, 40, col, 1, "anton", "l"); text(c, b_, 360, 10 + i * 70, 30, WHITE, 1, "bold", "r")
    c.restore()


def b1(x):
    c = x.c; path(c, 0, 1, x.T); pill(c, "STEP 1: 3 WORDS", 540, 575, x.k(.02), GOLD, INK, 38, 18)
    rows = []
    for w, d, key in (("LOT", "how much gold", "lot"), ("PIP", "smallest price step", "pip"), ("SPREAD", "the broker's cut", "spread")):
        if x.k(x.ws(key), .05) > 0: rows.append((w, d, GOLD))
    card(c, clamp(0.4 + x.k(0, .1)), rows or [("LOT", "", GOLD)])


def b2(x):
    c = x.c; path(c, 1 * eout(clamp(x.f * 4)), 1, x.T); pill(c, "STEP 2: RISK FIRST", 540, 575, x.k(.02), GOLD, INK, 38, 18)
    k = clamp(0.4 + x.k(0, .1))
    card(c, k, [("ACCOUNT", "$1,000", WHITE), ("MAX RISK", "1%", GOLD)])
    kk = x.k(x.ws("ten"), .1)
    if kk > 0:
        s = eob(kk); c.save(); c.translate(540, 960); c.scale(s, s); text(c, "= $10 MAX LOSS", 0, 0, 70, DN, 1, "anton"); c.restore()


def b3(x):
    c = x.c; r = x.gold_r; pill(c, "STEP 3: KEY LEVELS", 540, 575, x.k(.02), GOLD, INK, 38, 18)
    p = series([(0, .3), (.2, .7), (.4, .32), (.6, .7), (.8, .33), (1, .6)], 30, 96, .012)
    candles(c, r, p, clamp(0.3 + x.f))
    for v, col, lab, w in ((.71, DN, "RESISTANCE", "key"), (.31, UP, "SUPPORT", "turned")):
        k = x.k(x.ws(w), .15)
        if k > 0:
            c.set_source_rgba(*col, k); c.set_line_width(5); c.move_to(r[0], Y(r, v)); c.line_to(r[0] + (r[2] - r[0]) * eout(k), Y(r, v)); c.stroke()
            text(c, lab, r[2] - 130, Y(r, v) - 14, 28, col, k, "anton")


def b4(x):
    c = x.c; path(c, 2 + eout(clamp(x.f * 3)), 1, x.T); pill(c, "STEP 4: ONE SETUP", 540, 575, x.k(.02), GOLD, INK, 38, 18)
    for i, s_ in enumerate(("BREAKOUT", "PULLBACK", "REVERSAL", "FVG", "NEWS")):
        k = clamp(0.4 + x.k(i * .05, .1)); keep = i == 1
        kx = x.k(x.ws("one") + .05, .15) if not keep else 0
        yy = 700 + i * 52 + 25 * kx; a = k * (1 - kx)
        if keep: pill(c, s_ + "  (EXACT RULES)" if x.k(x.ws("exact"), .05) > 0 else s_, 540, yy, k, GOLD, INK, 32, 14)
        else: pill(c, s_, 540, yy, a, (0.15, 0.16, 0.2), MUTED, 28, 12, False)


def b5(x):
    c = x.c; ks = 0
    path(c, 3 + 2 * eout(clamp(x.f * 1.5)), 1, x.T)
    pill(c, "STEP 5: 30 DEMO TRADES", 540, 575, x.k(.02), GOLD, INK, 34, 16)
    n = int(30 * eout(clamp(x.f / .4)))
    text(c, f"{n} / 30", 300, 760, 64, WHITE, clamp(0.4 + x.k(0, .1)), "anton")
    kl = x.k(x.ws("six"), .1)
    if kl > 0: pill(c, "STEP 6: LIVE 0.01 LOT", 700, 760, kl, UP, INK, 32, 16)


def b6(x):
    c = x.c; ks = x.k(.12); a = 1 - .7 * ks
    path(c, 5, a, x.T)
    save_box(c, ks, 760)


EP = {"voice": {"en": "roadmap2_en"}, "cap": CAP,
      "hook": {"en": ["THE WHOLE GOLD TRADING PATH", "6 STEPS MOST PEOPLE SKIP"]},
      "foot": {"en": "Education only, not financial advice. Demo first, always."},
      "layout": ["gold", "gold", "gold", "gold", "gold", "gold", "gold"], "beats": [b0, b1, b2, b3, b4, b5, b6], "music": "m02_lofi_focus.mp3", "alive": True}
EP["cap"] = {"en": CAP["en"] + ["Save this roadmap, and share it with a friend who's just starting."]}

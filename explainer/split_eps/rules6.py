"""6 rules hidden in the word TRADER (remake of @ikkatrader_official DgRo7SHT33W, 11,051 shares / 28,967 likes, 350K views)."""
import math
from split import series, candles, text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import save_box, Y

CAP = {"en": [
 "Want to be a trader? The word itself hides six rules most people ignore.",
 "T, time your patience. Don't enter on every candle. Wait for your setup.",
 "R, research before risk. Know the trend, the key levels, your stop and your target first.",
 "A, analyse with a clear mind. Ignore the fear of missing out, random tips and news noise.",
 "D, discipline. Price near your stop? Never move it further away. Follow the plan.",
 "E, emotions in check. Most traders hold losers and cut winners early. Make trading boring.",
 "R, rewards follow consistency. Small wins, repeated, build real growth. Save this, and share it with a trader friend."]}

WORD = "TRADER"


def letters(c, active, x, k_in=1.0, y=710):
    for i, ch in enumerate(WORD):
        k = clamp(k_in * 6 - i) if k_in < 1 else 1
        if k <= 0: continue
        on = i == active; done = active > i
        s = (1.25 + 0.05 * math.sin(x.T * 6)) if on else 1.0
        yy = y - 60 * (1 - eob(k))
        c.save(); c.translate(150 + i * 156, yy); c.scale(s, s)
        rr(c, -62, -70, 124, 140, 20); c.set_source_rgba(*(GOLD if on else (UP if done else (.15, .16, .2))), 1); c.fill()
        text(c, ch, 0, 34, 96, INK if (on or done) else MUTED, 1, "anton"); c.restore()


def b0(x):
    c = x.c; letters(c, -1, x, clamp(0.3 + x.f * 1.5))
    k = x.k(x.ws("six"), .1)
    if k > 0:
        s = eob(k); c.save(); c.translate(540, 950); c.scale(s, s); text(c, "6 RULES", 0, 30, 140, GOLD, 1, "anton"); c.restore()
    pill(c, "MOST PEOPLE IGNORE", 540, 1120, x.k(x.ws("ignore"), .1), DN, WHITE, 32, 16)


def b1(x):
    c = x.c; r = x.gold_r; letters(c, 0, x); pill(c, "TIME YOUR PATIENCE", 540, 575, x.k(.02), GOLD, INK, 36, 18)
    x0, y0, x1, y1 = r; rr_ = (x0, 820, x1, y1)
    p = series([(0, .4), (.5, .6), (1, .5)], 26, 101, .03)
    candles(c, rr_, p, clamp(0.3 + x.f), .5)
    ks = x.k(x.ws("setup"), .1)
    if ks > 0:
        xx = x0 + (x1 - x0) * .9; c.arc(xx, 1040, 70 + 6 * math.sin(x.T * 8), 0, 6.3); c.set_source_rgba(*UP, ks); c.set_line_width(6); c.stroke()
        pill(c, "YOUR SETUP", xx - 120, 900, ks, UP, INK, 28, 14)
    # little clock
    a = x.T * 2; c.set_source_rgba(*WHITE, .8); c.set_line_width(5); c.arc(170, 880, 40, 0, 6.3); c.stroke()
    c.move_to(170, 880); c.line_to(170 + 30 * math.sin(a), 880 - 30 * math.cos(a)); c.stroke()


def b2(x):
    c = x.c; letters(c, 1, x); pill(c, "RESEARCH BEFORE RISK", 540, 575, x.k(.02), GOLD, INK, 36, 18)
    for i, (w, key) in enumerate((("TREND", "trend"), ("KEY LEVELS", "levels"), ("STOP", "stop"), ("TARGET", "target"))):
        k = clamp(0.35 + x.k(i * .05, .1)); kt = x.k(x.ws(key), .08); y = 860 + i * 95
        rr(c, 260, y - 40, 560, 80, 16); c.set_source_rgba(.08, .09, .13, .95 * k); c.fill()
        text(c, w, 330, y + 14, 40, WHITE, k, "anton", "l")
        c.arc(760, y, 26, 0, 6.3); c.set_source_rgba(*(UP if kt > 0 else (.25, .26, .3)), k); c.fill()
        if kt > 0:
            c.set_source_rgba(*INK, 1); c.set_line_width(6); c.move_to(748, y); c.line_to(758, y + 10); c.line_to(774, y - 10); c.stroke()


def b3(x):
    c = x.c; letters(c, 2, x); pill(c, "ANALYSE WITH A CLEAR MIND", 540, 575, x.k(.02), GOLD, INK, 34, 16)
    for i, (w, key, px, py) in enumerate((("FOMO", "fear", 300, 900), ("TIPS", "tips", 760, 960), ("NEWS", "news", 480, 1130))):
        k = clamp(0.3 + x.k(x.ws(key) - .15, .1)); kx = x.k(x.ws(key) + .05, .1)
        py += 10 * math.sin(x.T * 3 + i)
        s = eob(k); c.save(); c.translate(px, py); c.scale(s, s)
        c.arc(0, 0, 95, 0, 6.3); c.set_source_rgba(.25, .1, .12, .95); c.fill(); text(c, w, 0, 16, 46, DN, 1, "anton")
        if kx > 0:
            c.set_source_rgba(*WHITE, kx); c.set_line_width(10); c.move_to(-70, -70); c.line_to(-70 + 140 * eout(kx), -70 + 140 * eout(kx)); c.stroke()
        c.restore()


def b4(x):
    c = x.c; r = x.gold_r; letters(c, 3, x); pill(c, "DISCIPLINE", 540, 575, x.k(.02), GOLD, INK, 40, 20)
    x0, y0, x1, y1 = r; rr_ = (x0, 800, x1, y1)
    p = series([(0, .8), (1, .38)], 16, 102, .015)
    candles(c, (x0, 800, x0 + (x1 - x0) * .75, y1), p, clamp(0.3 + x.f))
    ys = Y(rr_, .3); kd = x.k(x.ws("never"), .25)
    drag = 70 * math.sin(math.pi * kd) if kd < 1 else 0
    c.set_dash([12, 8]); c.set_source_rgba(*DN, 1); c.set_line_width(5); c.move_to(x0, ys + drag); c.line_to(x1, ys + drag); c.stroke(); c.set_dash([])
    text(c, "STOP", x1 - 70, ys + drag - 14, 30, DN, 1, "anton")
    if kd > 0:
        text(c, "NEVER MOVE IT", 540, 1240, 54, DN, kd, "anton")


def b5(x):
    c = x.c; letters(c, 4, x); pill(c, "EMOTIONS IN CHECK", 540, 575, x.k(.02), GOLD, INK, 36, 18)
    kl = clamp(0.3 + x.k(x.ws("hold"), .3)); kw = x.k(x.ws("cut"), .2)
    h = 300 * eout(kl); rr(c, 250, 820, 200, h, 14); c.set_source_rgba(*DN, 1); c.fill(); text(c, "LOSS HELD", 350, 800, 32, DN, 1, "anton")
    h2 = 300 * (1 - .8 * eout(kw)); rr(c, 630, 1120 - h2, 200, h2, 14); c.set_source_rgba(*UP, 1); c.fill(); text(c, "WIN CUT", 730, 1100 - h2, 32, UP, 1, "anton")
    kb = x.k(x.ws("boring"), .1)
    pill(c, "MAKE IT BORING", 540, 1220, kb, GOLD, INK, 36, 18)


def b6(x):
    c = x.c; ks = x.k(x.ws("save") - .02); a = 1 - .7 * ks
    letters(c, 5, x)
    n = int(12 * eout(clamp(0.2 + x.f / .6)))
    for i in range(n):
        h = 40 + i * 22; xx = 170 + i * 64
        rr(c, xx - 24, 1220 - h, 48, h, 8); c.set_source_rgba(*UP, a); c.fill()
    pill(c, "SMALL WINS, REPEATED", 540, 575, x.k(.02) * a, GOLD, INK, 36, 18)
    save_box(c, ks, 960)


EP = {"voice": {"en": "rules6_en"}, "cap": CAP, "hook": {"en": ["6 RULES HIDDEN IN", "THE WORD TRADER"]},
      "foot": {"en": "Education only, not financial advice."},
      "layout": ["gold"] * 7, "beats": [b0, b1, b2, b3, b4, b5, b6], "music": "m02_lofi_focus.mp3", "alive": True}

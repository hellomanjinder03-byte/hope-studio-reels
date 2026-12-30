"""Fear and greed run the market (remake of @0x100x DDxGqDmSXU6, 8,499 shares / 69K likes, 988K views, 32 s voice over
neon cards). Same structure: a shrinking balance and 'most traders lose to their own emotions', markets run on fear
and greed, prices climb and the crowd cheers, prices drop and the crowd panics, break the pattern with a plan (know
your targets, know your risk), take profit into euphoria, mindset, save. Ours: a gold line chart with a little crowd
under it and a FEAR / GREED dial above; the crowd buys near the top and sells near the bottom; then a written plan card
(entry, stop loss, target) and the same chart replayed with our calm trader; no 'buy the dip' advice. Brian calm."""
import math
from split import text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import save_box
from split_eps.kit30 import stage, counter, meter, plan_row, guy, chart_line
from arena import stamp
from split_eps.scripts30 import FEAR

CAP = {"en": FEAR["cap"]}
R = (140, 640, 910, 880)          # chart band (crowd stands under it)
PTS = [(0, .25), (.12, .35), (.25, .5), (.38, .72), (.48, .9), (.55, .82), (.65, .6), (.75, .35), (.85, .15), (.93, .22), (1, .4)]
TOP_U, BOT_U = .48, .85


def frame_chart(c, k, col=None):
    stage(c, (R[0], R[1], R[2], 1250))
    return chart_line(c, R, PTS, k, col or GOLD)


def crowd(c, T, mood, kx=1.0, n=6, dial=True):
    """mood: 1 greed (arms up, jumping), 0 fear (sad, shrinking)"""
    if dial: meter(c, 540, 995, mood, 1, T=T)
    for i in range(n):
        jump = 18 * abs(math.sin(T * 7 + i)) * clamp(mood * 2 - 1)
        guy(c, 200 + i * 120, 1215 - jump, UP if mood > .5 else DN, kx, .62 + .08 * mood, T + i, arms=mood * 1.0, sad=mood < .5)


def b0(x):
    c, T = x.c, x.T
    k = clamp(.5 + T / 4)
    frame_chart(c, k)
    bal = 10000 - 6200 * clamp((k - .55) / .45)
    counter(c, f"BALANCE ${bal:,.0f}", 540, 1040, 60, DN if bal < 9000 else WHITE, 1)
    guy(c, 540, 1225, DN, 1, .7, T, arms=.9, sad=True)


def b1(x):
    c, T = x.c, x.T
    k = clamp(.15 + x.f * .9) * TOP_U / 1.0 + 0.001
    u = clamp(.15 + x.f * .9) * TOP_U
    ex, ey = frame_chart(c, u + .001, UP)
    mood = clamp(.5 + x.f)
    crowd(c, T, mood)
    pill(c, "GREED", ex, ey - 50, x.k(x.ws("greed"), .1), UP, INK, 28, 12)
    kb = x.k(x.ws("late"), .1)
    for i in range(3):
        pill(c, "BUY", ex - 120 + i * 70, ey + 60 + 30 * i, clamp(kb * 3 - i), UP, INK, 24, 10)


def b2(x):
    c, T = x.c, x.T
    u = TOP_U + (BOT_U - TOP_U) * clamp(.1 + x.f * 1.0)
    ex, ey = frame_chart(c, u, DN)
    crowd(c, T, clamp(.6 - x.f * 1.2))
    pill(c, "FEAR", ex, ey + 70, x.k(x.ws("Fear"), .1), DN, WHITE, 28, 12)
    ks = x.k(x.ws("sells"), .1)
    for i in range(3):
        pill(c, "SELL", ex - 120 + i * 70, ey - 60 - 30 * i, clamp(ks * 3 - i), DN, WHITE, 24, 10)


def b3(x):
    c, T = x.c, x.T
    frame_chart(c, BOT_U, (.7, .7, .75))
    x0, y0, x1, y1 = R
    tx, ty = x0 + .48 * (x1 - x0), y1 - .9 * (y1 - y0); bx, by = x0 + .85 * (x1 - x0), y1 - .15 * (y1 - y0)
    stamp(c, "BUY HIGH", tx - 60, ty + 30, x.k(x.ws("Buy"), .1), UP, 46)
    stamp(c, "SELL LOW", bx - 80, by - 40, x.k(x.ws("sell"), .1), DN, 46)
    pill(c, "MOOD, NOT A PLAN", 540, 960, x.k(x.ws("mood"), .1), GOLD, INK, 34, 14)
    crowd(c, T, .2 + .15 * math.sin(T * 2), dial=False)


def b4(x):
    c, T = x.c, x.T
    stage(c, (R[0], R[1], R[2], 1250))
    rr(c, 170, 620, 740, 600, 22); c.set_source_rgba(.12, .11, .08, .9); c.fill()
    text(c, "MY PLAN", 540, 690, 54, GOLD, 1, "anton")
    rows = [("ENTRY LEVEL", "entry"), ("STOP LOSS = AUTO EXIT", "stop"), ("TARGET", "target")]
    for i, (s, w) in enumerate(rows):
        kw = x.k(x.ws(w), .1)
        plan_row(c, i, s, clamp(.7 + kw), kw, 800, 190, 700, 125)
    # pen writing
    px = 300 + 400 * ((T * .7) % 1); c.set_source_rgba(*GOLD, 1); c.set_line_width(8); c.move_to(px, 1180); c.line_to(px + 40, 1130); c.stroke()


def b5(x):
    c, T = x.c, x.T
    u = clamp(.1 + x.f * 1.0) * TOP_U * 1.02
    ex, ey = frame_chart(c, max(.01, u), UP)
    x0, y0, x1, y1 = R
    for lvl, s, col in ((.35, "ENTRY", WHITE), (.25, "STOP", DN), (.82, "TARGET", UP)):
        yy = y1 - lvl * (y1 - y0)
        c.set_source_rgba(*col, .9); c.set_line_width(3); c.set_dash([10, 8]); c.move_to(x0, yy); c.line_to(x1, yy); c.stroke(); c.set_dash([])
        text(c, s, x1 - 10, yy - 10, 22, col, 1, "bold", "r")
    crowd(c, T, .95, n=5, dial=False)
    guy(c, 860, 1215, GOLD, 1, .7, T, arms=.1)
    pill(c, "CALM", 860, 1010, 1, GOLD, INK, 24, 10)
    kp = x.k(x.ws("profit"), .1)
    stamp(c, "PROFIT TAKEN", 500, 960, kp, UP, 50)
    pill(c, "STOP KEEPS PANIC SMALL", 480, 1045, x.k(x.ws("stop"), .1), DN, WHITE, 26, 12)


def b6(x):
    c, T = x.c, x.T
    frame_chart(c, 1, (.6, .6, .65))
    meter(c, 540, 1180, .5 + .4 * math.sin(T * 2.5), 1)
    pill(c, "WON'T WIN EVERY TRADE", 540, 690, clamp(.3 + x.k(0, .1)), WHITE, INK, 30, 12)
    save_box(c, x.k(x.ws("Save"), .1), 860)


EP = {"voice": {"en": "fear_en"}, "cap": CAP, "hook": {"en": ["FEAR AND GREED", "EMPTY MOST TRADING ACCOUNTS"]},
      "foot": {"en": "Example chart, not live data. Education only, not financial advice."},
      "gap": 0.24, "icons": False, "music": "m01_tense_cinematic.mp3",
      "layout": ["gold"] * 7, "beats": [b0, b1, b2, b3, b4, b5, b6], "alive": True}

"""5 worst habits a trader can have (remake of @tori.trades DFXzd8ENlSX, 6,969 shares / 36,424 likes, 638K views, 60 s
talking head over B roll). Same structure and order: a count of 5 habits, 1 revenge trading (stop right now), 2
micromanaging the open trade (you see things that were never in the plan), 3 going in way too heavy, 4 talking about
open positions (people talk you out of a good trade), 5 overtrading (drained by the end). Ours: no face, a numbered
cheat sheet on our black gold stage; each habit is a short scene that plays out with a red X, then the fix card.
Lot maths: 0.05 lot = 5 oz, so a 10 dollar move = 50 dollars; 0.50 lot = 500 dollars. Brian calm."""
import math
from split import text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import save_box, badge
from split_eps.kit30 import stage, counter, plan_row, guy, chart_line, tile
from arena import stamp, bubble
from split_eps.scripts31 import HABITS

CAP = {"en": HABITS["cap"]}
NAMES = ["REVENGE", "STARING", "TOO HEAVY", "TALKING", "OVERTRADING"]
BOX = (110, 600, 970, 1250)


def strip(c, n_done, cur, T):
    """5 small tiles along the top of the stage: done ones crossed, the current one glowing"""
    for i in range(5):
        x = 170 + i * 150; col = GOLD if i == cur else (.35, .35, .4)
        rr(c, x - 62, 618, 124, 52, 12); c.set_source_rgba(*col, .95 if i == cur else .6); c.fill()
        text(c, str(i + 1), x, 655, 34, INK, 1, "anton")
        if i < n_done:
            c.set_source_rgba(*DN, 1); c.set_line_width(6)
            c.move_to(x - 30, 628); c.line_to(x + 30, 662); c.move_to(x + 30, 628); c.line_to(x - 30, 662); c.stroke()


def head(c, i, x):
    badge(c, i + 1, 190, 750, clamp(.4 + x.k(0, .08)))
    text(c, NAMES[i], 270, 772, 60, WHITE, clamp(.4 + x.k(0, .08)), "anton", "l")


def b0(x):
    c, T = x.c, x.T
    stage(c, BOX)
    for i, s in enumerate(NAMES):
        k = clamp(.5 + T * 1.6 - i * .35)
        if k <= 0: continue
        tx, ty = (130 + i * 275, 660) if i < 3 else (265 + (i - 3) * 275, 820)
        sc = eob(k); c.save(); c.translate(tx + 130, ty + 55); c.scale(sc, sc)
        rr(c, -130, -55, 260, 110, 14); c.set_source_rgba(*(GOLD if i % 2 == 0 else (.95, .92, .84)), .95); c.fill()
        text(c, s, 0, 16, 44, INK, 1, "anton", maxw=230); c.restore()
    bal = 10000 - 4600 * clamp(T / 3.5)
    counter(c, f"BALANCE ${bal:,.0f}", 540, 1100, 64, DN if bal < 9000 else WHITE, 1)
    pill(c, "HOW MANY DO YOU HAVE?", 540, 1205, x.k(x.ws("Count"), .1), WHITE, INK, 28, 12)


def b1(x):
    c, T = x.c, x.T
    stage(c, BOX); strip(c, 0, 0, T); head(c, 0, x)
    R = (150, 830, 700, 1130)
    P = [(0, .7), (.2, .45), (.35, .5), (.55, .3), (.75, .32), (1, .1)]
    chart_line(c, R, P, clamp(.2 + x.f * 1.1), DN)
    loss = 200 + 450 * clamp((x.f - .25) / .45)
    counter(c, f"LOSS ${loss:,.0f}", 820, 880, 48, DN, 1)
    kb = x.k(x.ws("jump"), .1)
    for i in range(3):
        pill(c, "BUY", 760 + (i % 2) * 90, 980 + i * 50, clamp(kb * 3 - i), UP, INK, 24, 10)
    guy(c, 820, 1225, DN, 1, .6, T, arms=.8 * (1 - x.k(x.ws("Stop"), .1)), sad=True)
    stamp(c, "STOP", 430, 1000, x.k(x.ws("Stop"), .1), DN, 90)
    pill(c, "CLOSE THE CHART", 430, 1200, x.k(x.ws("close"), .1), GOLD, INK, 28, 12)


def b2(x):
    c, T = x.c, x.T
    stage(c, BOX); strip(c, 1, 1, T); head(c, 1, x)
    R = (150, 900, 930, 1120)
    # a jittery 1 minute chart: the trade is fine, he sees danger anyway
    pts = [(i / 40, .5 + .12 * math.sin(i * 1.7 + T * 3) * (i % 3 == 0) + .06 * math.sin(i * .9 + T * 5) + .004 * i) for i in range(41)]
    chart_line(c, R, pts, clamp(.3 + x.f), GOLD, 4)
    kp = 1 - .85 * clamp((x.f - .15) / .5)
    rr(c, 660, 700, 250, 110, 16); c.set_source_rgba(.95, .92, .84, kp); c.fill()
    text(c, "MY PLAN", 785, 745, 30, INK, kp, "anton"); text(c, "stop + target set", 785, 790, 24, INK, kp, "bold")
    # big eye staring
    ex, ey = 300, 1180; r = 46
    c.save(); c.translate(ex, ey); c.scale(1, .55); c.arc(0, 0, r * 1.6, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, .95); c.fill(); c.restore()
    c.arc(ex + 14 * math.sin(T * 6), ey, 20, 0, 2 * math.pi); c.set_source_rgba(*INK, 1); c.fill()
    stamp(c, "CLOSED EARLY", 640, 1200, x.k(x.ws("early"), .1), DN, 56)
    pill(c, "NOT IN THE PLAN", 760, 860, x.k(x.ws("never"), .1), WHITE, INK, 26, 12)


def b3(x):
    c, T = x.c, x.T
    stage(c, BOX); strip(c, 2, 2, T); head(c, 2, x)
    ku = clamp(.2 + x.k(x.ws("Ten"), .3))
    lot = .05 + .45 * eout(ku)
    counter(c, f"LOT {lot:.2f}", 300, 900, 72, GOLD if lot < .1 else DN, 1)
    # dial
    c.save(); c.translate(720, 900); c.set_source_rgba(.3, .3, .35, 1); c.set_line_width(18)
    c.arc(0, 0, 90, math.pi * .8, math.pi * 2.2); c.stroke()
    c.set_source_rgba(*(DN if ku > .5 else GOLD), 1); c.arc(0, 0, 90, math.pi * .8, math.pi * (.8 + 1.4 * ku)); c.stroke()
    a = math.pi * (.8 + 1.4 * ku); c.set_source_rgba(*WHITE, 1); c.set_line_width(8); c.move_to(0, 0); c.line_to(70 * math.cos(a), 70 * math.sin(a)); c.stroke()
    c.restore()
    text(c, "SAME $10 MOVE AGAINST YOU", 540, 1040, 32, WHITE, clamp(.4 + x.k(x.ws("same"), .1)), "anton")
    km = x.k(x.ws("costs"), .2)
    for i, (lab, v, col) in enumerate((("0.05 LOT", 50, GOLD), ("0.50 LOT", 500, DN))):
        kk = clamp(.3 + km) if i == 0 else km
        if kk <= 0: continue
        y = 1100 + i * 70; w = 520 * (v / 500) * eout(kk)
        text(c, lab, 160, y + 40, 30, col, 1, "anton", "l")
        rr(c, 330, y + 10, max(8, w), 40, 10); c.set_source_rgba(*col, .9); c.fill()
        text(c, f"${v * eout(kk):,.0f}", 340 + max(8, w), y + 42, 32, WHITE, 1, "anton", "l")


def b4(x):
    c, T = x.c, x.T
    stage(c, BOX); strip(c, 3, 3, T); head(c, 3, x)
    R = (150, 860, 640, 1130)
    P = [(0, .2), (.3, .35), (.5, .45), (.7, .62), (1, .88)]
    ex, ey = chart_line(c, R, P, clamp(.3 + x.f), UP)
    ty = R[3] - .85 * (R[3] - R[1])
    c.set_source_rgba(*UP, .8); c.set_line_width(3); c.set_dash([10, 8]); c.move_to(150, ty); c.line_to(640, ty); c.stroke(); c.set_dash([])
    text(c, "TARGET", 640, ty - 10, 22, UP, 1, "bold", "r")
    # phone with the chat bubble
    px, py = 790, 1010
    rr(c, px - 95, py - 150, 190, 320, 26); c.set_source_rgba(.12, .13, .18, 1); c.fill()
    rr(c, px - 82, py - 130, 164, 270, 16); c.set_source_rgba(.95, .95, .97, 1); c.fill()
    kb = x.k(x.ws("Someone"), .1)
    bubble(c, "close it bro!", px - 5, py - 40 + 6 * math.sin(T * 4), kb, (.2, .6, 1.0), WHITE, 24)
    kc = x.k(x.ws("do", 1), .1)
    stamp(c, "CLOSED", 400, 1210, kc, DN, 56)
    if kc > 0:
        c.set_source_rgba(*GOLD, 1); c.arc(R[0] + .5 * (R[2] - R[0]), R[3] - .45 * (R[3] - R[1]), 12, 0, 2 * math.pi); c.fill()
        pill(c, "OUT HERE", 395, 900, kc, GOLD, INK, 22, 10)


def b5(x):
    c, T = x.c, x.T
    stage(c, BOX); strip(c, 4, 4, T); head(c, 4, x)
    n = 1 + int(13 * clamp(x.f / .55))
    counter(c, f"TRADE #{n}", 330, 920, 80, WHITE if n < 10 else DN, 1)
    en = 1 - (n - 1) / 13
    text(c, "ENERGY", 640, 880, 28, MUTED, 1, "anton", "l")
    rr(c, 640, 900, 270, 40, 10); c.set_source_rgba(.25, .25, .3, 1); c.fill()
    rr(c, 640, 900, max(8, 270 * en), 40, 10); c.set_source_rgba(*(UP if en > .5 else DN), 1); c.fill()
    bal = 10000 - 2900 * (1 - en)
    counter(c, f"BALANCE ${bal:,.0f}", 540, 1060, 56, DN if bal < 9000 else WHITE, 1)
    guy(c, 540 + 6 * math.sin(T * 8) * (n < 14), 1225, DN if n > 9 else GOLD, 1, .6, T, arms=.4 if n < 14 else 0, sad=n > 9)
    stamp(c, "DRAINED", 790, 1200, x.k(x.ws("account"), .1), DN, 50)


def b6(x):
    c, T = x.c, x.T
    stage(c, BOX); strip(c, 5, -1, T)
    rows = [("PLAN IT", "plan"), ("PLACE IT", "place"), ("WALK AWAY", "walk")]
    for i, (s, w) in enumerate(rows):
        kw = x.k(x.ws(w), .1)
        plan_row(c, i, s, clamp(.5 + kw) if i == 0 else kw, kw, 960, 190, 700, 105)
    save_box(c, x.k(x.ws("Save"), .1), 800)
    px = 300 + 400 * ((T * .7) % 1); c.set_source_rgba(*GOLD, .9); c.set_line_width(6); c.move_to(px, 1235); c.line_to(px + 30, 1205); c.stroke()


EP = {"voice": {"en": "habits_en"}, "cap": CAP, "hook": {"en": ["5 HABITS THAT DRAIN", "A TRADING ACCOUNT"]},
      "foot": {"en": "Example numbers, not live data. Education only, not financial advice."},
      "gap": 0.24, "icons": False, "music": "m03_upbeat_tech.mp3",
      "layout": ["gold"] * 7, "beats": [b0, b1, b2, b3, b4, b5, b6], "alive": True}

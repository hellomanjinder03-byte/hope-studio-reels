"""Stop breaking your own trading rules: 4 locks (remake of @agora.circle DdoVlJWyCAD, 19,153 shares / 56K likes,
707K views, Hindi original, 48 s, a talking head with keywords on screen). Same structure and promise: 'if you keep
breaking your own rules, this is for you'; 1) one win = chart closed, one loss = chart closed, two break evens = done;
2) risk fixed before the trade never raised during it, daily loss limit ends the day; 3) only setups in the pre market
plan, no 'maybe'; 4) journal the perfect version of the trade and compare, the gap is the next improvement; 'save this
and write your rule sheet today'. Ours, fully animated: each rule is a lock that physically shuts something (a shutter
on the chart, a dial that can't turn, a door that bounces a 'maybe' setup, two lines with the gap glowing), plus our
honest beat (rules don't make trades win, they limit the bad day) and example rules, not a system. Brian calm."""
import math
from split import text, pill, rr, clamp, ease, eout, eob, series, candles, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import save_box
from split_eps.scripts29 import RULELOCK

CAP = {"en": RULELOCK["cap"]}
PAPER = (0.95, 0.92, 0.84)
BLUE = (0.35, 0.62, 1.0)
RULES = ["1 RESULT A DAY", "RISK NEVER GOES UP", "ONLY PLANNED SETUPS", "JOURNAL THE GAP"]


def lock(c, x, y, k, shut=1.0, s=1.0, col=GOLD):
    """a padlock; shut 0 = shackle open, 1 = closed"""
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(s * eob(k), s * eob(k))
    lift = 18 * (1 - eout(shut))
    c.set_source_rgba(*col, 1); c.set_line_width(9)
    c.arc(0, -22 - lift, 22, math.pi, 0); c.stroke()
    c.move_to(-22, -22 - lift); c.line_to(-22, -6 - lift * (1 - shut)); c.stroke()
    c.move_to(22, -22 - lift); c.line_to(22, -4); c.stroke()
    rr(c, -34, -8, 68, 54, 10); c.fill()
    c.arc(0, 14, 7, 0, 2 * math.pi); c.set_source_rgba(*INK, 1); c.fill()
    c.restore()


def header(c, n, k, T, shut):
    if k <= 0: return
    pill(c, f"LOCK {n}", 540, 470, k, GOLD, INK, 44, 22)
    lock(c, 395, 466, k, shut, .75)


def monitor(c, x, y, w, h, data, reveal, k, T, shutter=0.0, label="", lcol=WHITE, res=""):
    if k <= 0: return
    c.save(); c.translate(0, 40 * (1 - eout(k)))
    rr(c, x - w / 2, y - h / 2, w, h, 16); c.set_source_rgba(.06, .07, .1, .97); c.fill_preserve()
    c.set_source_rgba(1, 1, 1, .3); c.set_line_width(3); c.stroke()
    candles(c, (x - w / 2 + 16, y - h / 2 + 20, x + w / 2 - 16, y + h / 2 - 20), data, reveal, 1, (0, 1))
    if res:
        text(c, res, x, y - h / 2 + 52, 38, lcol, 1, "anton")
    if shutter > 0:   # a metal shutter rolls down over the screen
        hh = (h - 8) * eout(shutter)
        rr(c, x - w / 2 + 4, y - h / 2 + 4, w - 8, hh, 12); c.set_source_rgba(.32, .33, .38, 1); c.fill()
        c.set_source_rgba(.22, .23, .27, 1); c.set_line_width(3)
        for i in range(int(hh // 22)):
            yy = y - h / 2 + 4 + 22 * (i + 1); c.move_to(x - w / 2 + 10, yy); c.line_to(x + w / 2 - 10, yy); c.stroke()
        if shutter > .7:
            lock(c, x, y + h / 2 - 60, clamp((shutter - .7) / .3), 1, .7)
    rr(c, x - 30, y + h / 2, 60, 30, 4); c.set_source_rgba(.2, .21, .26, 1); c.fill()
    text(c, label, x, y + h / 2 + 76, 32, lcol, 1, "anton")
    c.restore()


WIN = series([(0, .3), (.5, .45), (1, .8)], 12, 2, .03)
LOSS = series([(0, .7), (.5, .55), (1, .2)], 12, 3, .03)
FLAT = series([(0, .5), (.3, .6), (.6, .42), (1, .5)], 12, 4, .03)


def sheet(c, k, T, locks, ticks=(0, 0, 0, 0), scrib=0.0, y0=640):
    if k <= 0: return
    dy = 60 * (1 - eout(k))
    c.save(); c.translate(0, dy)
    rr(c, 170, y0, 740, 520, 18); c.set_source_rgba(*PAPER, 1); c.fill()
    text(c, "MY RULE SHEET", 540, y0 + 70, 50, INK, 1, "anton")
    for i, s in enumerate(RULES):
        yy = y0 + 150 + i * 92
        text(c, s, 230, yy + 14, 40, INK, 1, "anton", "l")
        if scrib > 0:   # red scribbles: rules being broken
            kk = clamp(scrib * 4 - i)
            if kk > 0:
                c.set_source_rgba(*DN, .9); c.set_line_width(6); c.move_to(222, yy)
                for q in range(int(14 * kk)):
                    c.line_to(230 + q * 36, yy + (10 if q % 2 else -10) + 2 * math.sin(T * 9 + q))
                c.stroke()
        lock(c, 830, yy + 6, clamp(locks * 4 - i), 1, .62)
        if ticks[i] > 0:
            c.set_source_rgba(*UP, 1); c.set_line_width(9)
            c.move_to(760, yy); c.line_to(775, yy + 16 * eout(ticks[i])); c.line_to(800, yy - 18 * eout(ticks[i])); c.stroke()
    c.restore()


def b0(x):
    c = x.c; kl = x.k(x.ws("locks"), .3)
    sheet(c, clamp(.6 + x.T * 2), x.T, kl, scrib=clamp(.2 + x.T / 2.5) * (1 - kl))


def b1(x):
    c = x.c; T = x.T
    header(c, 1, x.k(0, .08), T, x.k(.1, .2))
    kw, kl, kb, kd = x.k(x.ws("win"), .08), x.k(x.ws("loss"), .08), x.k(x.ws("break"), .08), x.k(x.ws("done"), .1)
    sw = clamp((x.f - x.ws("closed")) / .1); sl = clamp((x.f - x.ws("closed", 1)) / .1)
    monitor(c, 300, 720, 340, 250, WIN, clamp(.4 + kw * 2), 1, T, sw, "1 WIN", UP, "+1R" if kw > .3 else "")
    monitor(c, 780, 720, 340, 250, LOSS, clamp(.4 + kl * 2), kl if kl > 0 else .001 * 0, T, sl, "1 LOSS", DN, "LOSS 1R" if kl > .3 else "")
    monitor(c, 540, 1060, 420, 230, FLAT, clamp(.3 + kb * 2), kb, T, kd, "2 BREAK EVEN = DONE", GOLD, "0.00   0.00" if kb > .3 else "")
    pill(c, "WIN OR LOSS: CHART CLOSED", 540, 560, sw, (0.12, 0.13, 0.18), WHITE, 26, 12, False)


def dial(c, x, y, k, T, push):
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(eob(k), eob(k))
    c.arc(0, 0, 170, math.pi, 2 * math.pi); c.set_source_rgba(.1, .11, .16, 1); c.set_line_width(40); c.stroke()
    c.arc(0, 0, 170, math.pi, math.pi * 1.22); c.set_source_rgba(*UP, 1); c.stroke()
    c.arc(0, 0, 170, math.pi * 1.22, 2 * math.pi); c.set_source_rgba(*DN, .55); c.stroke()
    for i, s in enumerate(["0.5%", "1%", "2%", "5%"]):
        a = math.pi * (1.06 + i * .3); text(c, s, 230 * math.cos(a), 230 * math.sin(a) + 12, 30, WHITE, 1, "anton")
    wob = .07 * push * abs(math.sin(T * 9))          # someone pushes the needle up, it snaps back
    a = math.pi * 1.2 + wob
    c.set_source_rgba(*GOLD, 1); c.set_line_width(10); c.set_line_cap(1)
    c.move_to(0, 0); c.line_to(150 * math.cos(a), 150 * math.sin(a)); c.stroke()
    c.arc(0, 0, 22, 0, 2 * math.pi); c.fill()
    c.restore()
    lock(c, x, y + 50, k, 1, .8)


def b2(x):
    c = x.c; T = x.T
    header(c, 2, x.k(0, .08), T, x.k(.1, .2))
    kr = x.k(x.ws("risk"), .15); kp = x.k(x.ws("never"), .1); kd = x.k(x.ws("daily"), .1)
    dial(c, 540, 820, clamp(.4 + kr), T, kp * (1 - kd))
    pill(c, "SET BEFORE THE TRADE", 540, 905, kr, (0.12, 0.13, 0.18), GOLD, 26, 12, False)
    if kd > 0:   # daily loss bar fills to the limit
        fill = clamp((x.f - x.ws("daily")) / .35)
        rr(c, 170, 1010, 740, 70, 16); c.set_source_rgba(.1, .11, .16, 1); c.fill()
        rr(c, 176, 1016, 728 * eout(fill), 58, 12); c.set_source_rgba(*DN, .9); c.fill()
        c.set_source_rgba(*WHITE, 1); c.set_line_width(5); c.move_to(904, 995); c.line_to(904, 1095); c.stroke()
        text(c, "DAILY LOSS LIMIT", 540, 990, 30, WHITE, kd, "anton")
        text(c, f"LOSS {fill * 3:.1f}%", 540, 1058, 40, WHITE, kd, "anton")
        ko = x.k(x.ws("over"), .1)
        if ko > 0:
            c.save(); c.translate(540, 1170); c.rotate(-.06); c.scale(eob(ko), eob(ko))
            rr(c, -180, -46, 360, 92, 12); c.set_source_rgba(*DN, 1); c.set_line_width(7); c.stroke()
            text(c, "DAY OVER", 0, 24, 66, DN, 1, "anton"); c.restore()


def b3(x):
    c = x.c; T = x.T
    header(c, 3, x.k(0, .08), T, x.k(.1, .2))
    kp = clamp(.4 + x.k(x.ws("plan"), .15))
    rr(c, 150, 600, 360, 520, 18); c.set_source_rgba(*PAPER, kp); c.fill()
    text(c, "MORNING PLAN", 330, 660, 38, INK, kp, "anton")
    for i, s in enumerate(["BUY AT 2,000 ZONE", "SELL AT 2,050 ZONE"]):
        text(c, s, 330, 760 + i * 90, 28, INK, kp, "anton", maxw=320)
        c.set_source_rgba(*UP, kp); c.set_line_width(6); c.move_to(190, 760 + i * 90 + 30); c.line_to(470, 760 + i * 90 + 30); c.stroke()
    text(c, "example plan", 330, 1080, 24, (0.45, 0.4, 0.3), kp, "bold")
    # the door and a 'maybe' setup that tries to get in, then bounces back
    rr(c, 620, 640, 260, 460, 14); c.set_source_rgba(.2, .14, .08, 1); c.fill()
    c.arc(845, 880, 10, 0, 2 * math.pi); c.set_source_rgba(*GOLD, 1); c.fill()
    lock(c, 750, 900, 1, 1, .9)
    km = x.k(x.ws("maybe"), .1)
    tm = clamp((x.f - .12) / .3); bounce = x.k(x.ws("No"), .12)
    cx = 1000 - 260 * eout(tm) + 330 * eout(bounce) if tm > 0 else 1100
    if cx < 1060:
        c.save(); c.translate(cx, 700 + 10 * math.sin(T * 7)); c.rotate(.15 * bounce)
        rr(c, -120, -46, 240, 92, 16); c.set_source_rgba(*DN, .95); c.fill()
        text(c, "MAYBE?", 0, 18, 46, WHITE, 1, "anton"); c.restore()
    if bounce > 0:
        c.save(); c.translate(750, 1180); c.rotate(-.05); c.scale(eob(bounce), eob(bounce))
        rr(c, -200, -44, 400, 88, 12); c.set_source_rgba(*DN, 1); c.set_line_width(7); c.stroke()
        text(c, "NOT IN PLAN", 0, 22, 60, DN, 1, "anton"); c.restore()


def lines_panel(c, x, kp, kd, T, gap_glow=0.0):
    R = (150, 640, 930, 1180)
    rr(c, R[0] - 20, R[1] - 20, R[2] - R[0] + 40, R[3] - R[1] + 40, 24); c.set_source_rgba(.05, .06, .09, .9); c.fill()
    X = lambda u: R[0] + u * (R[2] - R[0]); Y = lambda v: R[3] - v * (R[3] - R[1])
    perfect = [(0, .3), (.2, .35), (.35, .32), (.55, .6), (.75, .72), (1, .85)]
    mine = [(0, .3), (.2, .35), (.35, .32), (.45, .45), (.55, .38), (.65, .5), (.75, .44), (1, .5)]
    def draw(pts, k, col, dash):
        if k <= 0: return
        n = len(pts) - 1; u = k * n
        c.set_source_rgba(*col, 1); c.set_line_width(7); c.set_line_cap(1); c.set_line_join(1)
        if dash: c.set_dash([16, 10])
        c.move_to(X(pts[0][0]), Y(pts[0][1]))
        for j in range(1, n + 1):
            f = clamp(u - (j - 1))
            if f <= 0: break
            a, b = pts[j - 1], pts[j]; c.line_to(X(a[0] + (b[0] - a[0]) * f), Y(a[1] + (b[1] - a[1]) * f))
        c.stroke(); c.set_dash([])
    if gap_glow > 0:   # shade the gap between the two at the end
        c.move_to(X(.55), Y(.6)); c.line_to(X(.75), Y(.72)); c.line_to(X(1), Y(.85)); c.line_to(X(1), Y(.5)); c.line_to(X(.75), Y(.44)); c.line_to(X(.55), Y(.38)); c.close_path()
        c.set_source_rgba(*GOLD, (.25 + .15 * math.sin(T * 6)) * gap_glow); c.fill()
    draw(perfect, kp, GOLD, True); draw(mine, kd, WHITE, False)
    pill(c, "PERFECT VERSION", X(.25), Y(.75), kp, GOLD, INK, 26, 12)
    pill(c, "WHAT I REALLY DID", X(.72), Y(.25), kd, WHITE, INK, 26, 12)
    return X, Y


def b4(x):
    c = x.c; T = x.T
    header(c, 4, x.k(0, .08), T, x.k(.1, .2))
    kj = x.k(x.ws("journal"), .1)
    pill(c, "NOT JUST PROFIT AND LOSS", 540, 570, kj, (0.12, 0.13, 0.18), WHITE, 26, 12, False)
    lines_panel(c, x, clamp((x.f - x.ws("perfect")) / .3), clamp((x.f - x.ws("really")) / .25), T)


def b5(x):
    c = x.c; T = x.T; kn = x.k(x.ws("Rules"), .1)
    if kn < 1:
        X, Y = lines_panel(c, x, 1, 1, T, 1 - kn)
        pill(c, "THE GAP = YOUR NEXT FIX", 540, 560, x.k(0, .1) * (1 - kn), GOLD, INK, 32, 14)
    if kn > 0:   # honest beat: one bad day with locks vs without
        R = (150, 640, 930, 1180); c.save(); c.translate(0, 0)
        rr(c, R[0] - 20, R[1] - 20, R[2] - R[0] + 40, R[3] - R[1] + 40, 24); c.set_source_rgba(.05, .06, .09, .95 * kn); c.fill()
        X = lambda u: R[0] + u * (R[2] - R[0]); Y = lambda v: R[3] - v * (R[3] - R[1])
        kk = clamp((x.f - x.ws("Rules")) / .45)
        for pts, col, lab, ly in (([(0, .7), (.4, .72), (.5, .62), (.6, .64), (1, .7)], UP, "WITH LOCKS: SMALL DIP", .82),
                                  ([(0, .7), (.4, .72), (.5, .45), (.6, .2), (.75, .03), (1, .03)], DN, "NO LOCKS: ACCOUNT EMPTY", .15)):
            n = len(pts) - 1; u = kk * n
            c.set_source_rgba(*col, 1); c.set_line_width(7); c.move_to(X(pts[0][0]), Y(pts[0][1]))
            for j in range(1, n + 1):
                f = clamp(u - (j - 1))
                if f <= 0: break
                a, b = pts[j - 1], pts[j]; c.line_to(X(a[0] + (b[0] - a[0]) * f), Y(a[1] + (b[1] - a[1]) * f))
            c.stroke()
            pill(c, lab, X(.62), Y(ly), clamp(kk * 2 - .6), col, INK if col == UP else WHITE, 26, 12)
        pill(c, "ONE BAD DAY", X(.5), Y(.97), kn, (0.12, 0.13, 0.18), WHITE, 26, 12, False)
        pill(c, "RULES DON'T MAKE EVERY TRADE WIN", 540, 560, kn, (0.12, 0.13, 0.18), GOLD, 26, 12, False)
        c.restore()


def b6(x):
    c = x.c; T = x.T; kw = x.k(x.ws("write"), .1); ks = x.k(x.ws("send"), .1)
    sheet(c, 1, T, 1, tuple(clamp((x.f - .05 - i * .06) / .06) for i in range(4)), y0=530)
    pill(c, "EXAMPLE RULES: WRITE YOUR OWN", 540, 1100, kw, (0.12, 0.13, 0.18), WHITE, 26, 12, False)
    save_box(c, ks, 1215)


EP = {"voice": {"en": "rulelock_en"}, "cap": CAP, "hook": {"en": ["KEEP BREAKING YOUR OWN RULES?", "PUT THESE 4 LOCKS ON THEM"]},
      "foot": {"en": "Illustration, not live data. Education only, not financial advice."},
      "tempo": {"en": 1.06}, "gap": 0.24, "icons": False, "music": "m01_tense_cinematic.mp3",
      "layout": ["gold"] * 7, "beats": [b0, b1, b2, b3, b4, b5, b6], "alive": True}

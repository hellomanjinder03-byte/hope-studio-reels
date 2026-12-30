"""Your brain wants to be right, the market pays probability (remake of @pjtradesnq Dd4YvdDlfHw, 11,254 shares /
34.5K likes, 643K views, a 73 s podcast clip with captions). Same structure: the brain seeks certainty (survival
wiring), school grades teach that every mistake is a failure, we carry that into trading and it blows us up, trading
is probability, retrain the brain. Ours: no faces, a test paper with a red F that lands on a losing gold trade, the
quit or double up fork, then 10 trade tiles (risk 1 to make 2) that flip 4 red and 6 green while a counter runs to
plus 8 units; honest line: example numbers, a plan can still lose, judge 20 trades. Brian calm."""
import math, random
from split import text, pill, rr, clamp, ease, eout, eob, series, candles, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import save_box
from split_eps.kit30 import stage, counter, tile, guy, CARD
from arena import stamp
from split_eps.scripts30 import PROB

CAP = {"en": PROB["cap"]}
R = (120, 600, 930, 1250)
DATA = series([(0, .55), (.3, .62), (.55, .58), (.7, .64), (1, .30)], 26, 11, .02)
RES = [0, 1, 1, 0, 1, 1, 0, 1, 0, 1]   # 1 = win (+2), 0 = loss (1 unit), 4 losses and 6 wins


def paper(c, x, y, k, rot=-.04, f=0.0, T=0, sc=.78):
    if k <= 0: return
    c.save(); c.translate(x, y + 60 * (1 - eout(k))); c.rotate(rot); c.scale(sc, sc)
    rr(c, -230, -280, 460, 560, 16); c.set_source_rgba(.95, .93, .86, k); c.fill()
    text(c, "TEST", -190, -220, 34, INK, k, "anton", "l")
    for i in range(6):
        yy = -150 + i * 64
        c.set_source_rgba(.6, .6, .65, k); c.set_line_width(4); c.move_to(-150, yy); c.line_to(130, yy); c.stroke()
        ok = i != 3; col = UP if ok else DN
        c.set_source_rgba(*col, k); c.set_line_width(7)
        if ok:
            c.move_to(-200, yy - 4); c.line_to(-188, yy + 8); c.line_to(-168, yy - 18)
        else:
            c.move_to(-200, yy - 18); c.line_to(-172, yy + 8); c.move_to(-172, yy - 18); c.line_to(-200, yy + 8)
        c.stroke()
    c.restore()
    stamp(c, "F", x + 90 * sc, y - 120 * sc, f, DN, 130, -.15)


def b0(x):
    c, T = x.c, x.T
    stage(c, R)
    kc = clamp(.35 + T / 2.5)
    candles(c, (R[0] + 20, R[1] + 40, 520, R[3] - 40), DATA, kc, 1, (.2, .75))
    pill(c, "TRADE 1: LOSS", 320, R[1] + 60, clamp(kc * 3 - 2), DN, WHITE, 28, 12)
    paper(c, 720, 900, 1, .05, clamp(.4 + x.k(x.ws("failing"), .1)), T)
    kn = x.k(x.ws("isn't"), .12)
    if kn > 0:
        stamp(c, "1 OF 20", 720, 1170, kn, GOLD, 70, .05)


def b1(x):
    c, T = x.c, x.T
    stage(c, R)
    s = 1 + .03 * math.sin(T * 3)
    pill(c, "YOUR BRAIN", 540, 1060, 1, (.95, .62, .72), INK, 30, 12)
    c.save(); c.translate(540, 880); c.scale(s * .85, s * .85)
    c.arc(0, 0, 210, 0, 2 * math.pi); c.set_source_rgba(.95, .6, .7, .22); c.fill()   # the brain
    c.set_source_rgba(.95, .62, .72, .9); c.set_line_width(8)
    for i in range(5):
        c.arc(-120 + i * 60, -20 + 30 * math.sin(i), 70, math.pi * 1.1, math.pi * 1.9); c.stroke()
    c.move_to(0, -190); c.line_to(0, 190); c.stroke()
    c.restore()
    kc = x.k(x.ws("certainty"), .12)
    pill(c, "WANTS CERTAINTY", 540, 690, kc, GOLD, INK, 36, 16)
    kr = x.k(x.ws("right"), .12)
    pill(c, "BEING RIGHT = SAFE", 540, 1190, kr, UP, INK, 32, 14)
    for i in range(8):   # little thought sparks orbiting
        a = T * 1.6 + i * math.pi / 4
        c.arc(540 + 260 * math.cos(a), 900 + 230 * math.sin(a), 7, 0, 2 * math.pi); c.set_source_rgba(*GOLD, .6); c.fill()


def b2(x):
    c, T = x.c, x.T
    stage(c, R)
    paper(c, 380, 930, 1, -.04, x.k(x.ws("F"), .12), T)
    km = x.k(x.ws("mistake"), .12)
    pill(c, "MISTAKE", 740, 820, km, DN, WHITE, 34, 14)
    text(c, "=", 740, 920, 70, WHITE, km, "anton")
    pill(c, "FAILURE?", 740, 1010, x.k(x.ws("failure"), .12), DN, WHITE, 34, 14)


def b3(x):
    c, T = x.c, x.T
    stage(c, R)
    candles(c, (R[0] + 20, R[1] + 30, 910, 860), DATA, 1, .9, (.2, .75))
    kq = x.k(x.ws("quit"), .15); kd = x.k(x.ws("double"), .15)
    guy(c, 540, 1220, GOLD, 1, .9, T, arms=.5, sad=True)
    # fork: left quit, right double
    guy(c, 260 - 120 * kq, 1220, (.5, .5, .55), kq, .8, T, walk=1, sad=True)
    pill(c, "QUITS", 260, 940, kq, (.4, .4, .45), WHITE, 32, 14)
    pill(c, "DOUBLES SIZE", 740, 940, kd, DN, WHITE, 32, 14)
    lot = .10 + .10 * eout(clamp(kd * 1.5))
    counter(c, f"LOT {lot:.2f}", 740, 1080, 64, DN, kd)


def b4(x):
    c, T = x.c, x.T
    stage(c, R)
    pill(c, "TRADING = PROBABILITY", 540, 660, clamp(.3 + x.k(0, .1)), GOLD, INK, 36, 16)
    kt = clamp(.15 + x.f * 1.6)
    for i in range(10):
        r_, q = divmod(i, 5)
        tile(c, 170 + q * 150, 760 + r_ * 200, 130, 160, (.85, .85, .9), f"#{i + 1}", clamp(kt * 10 - i), "RISK 1")
    kr = x.k(x.ws("two"), .12)
    pill(c, "RISK 1 UNIT, AIM FOR 2", 540, 1200, kr, WHITE, INK, 32, 14)


def b5(x):
    c, T = x.c, x.T
    stage(c, R)
    tot = 0
    for i in range(10):
        r_, q = divmod(i, 5)
        kf = clamp((x.f - .05 - i * .045) / .05)
        win = RES[i]
        col = (.85, .85, .9) if kf <= 0 else (UP if win else DN)
        tile(c, 170 + q * 150, 640 + r_ * 200, 130, 160, col, ("+2" if win else "1") if kf > 0 else f"#{i + 1}", 1,
             ("WIN" if win else "LOSS") if kf > 0 else "RISK 1")
        if kf >= 1: tot += 2 if win else -1
    w = sum(1 for i in range(10) if clamp((x.f - .05 - i * .045) / .05) >= 1 and RES[i])
    l = sum(1 for i in range(10) if clamp((x.f - .05 - i * .045) / .05) >= 1 and not RES[i])
    text(c, f"WINS {w}   LOSSES {l}", 540, 1080, 40, WHITE, 1, "anton")
    km = x.k(x.ws("twelve"), .1)
    text(c, "12 MINUS 4", 540, 1150, 44, GOLD, km, "anton")
    counter(c, f"+{max(0, tot)} UNITS" if tot >= 0 else f"{tot} UNITS".replace("-", "MINUS "), 540, 1240, 70, UP, x.k(x.ws("Plus"), .1))


def b6(x):
    c, T = x.c, x.T
    stage(c, R)
    pill(c, "EXAMPLE NUMBERS", 540, 650, clamp(.3 + x.k(0, .1)), WHITE, INK, 32, 14)
    rnd = random.Random(3)
    kt = clamp(.1 + x.f * 1.4)
    for i in range(20):
        r_, q = divmod(i, 5)
        win = rnd.random() < .55
        tile(c, 200 + q * 140, 730 + r_ * 115, 115, 95, UP if win else DN, "W" if win else "L", clamp(kt * 20 - i))
    pill(c, "PLANS CAN STILL LOSE", 540, 1230, x.k(x.ws("lose"), .12), DN, WHITE, 30, 12)


def b7(x):
    c, T = x.c, x.T
    stage(c, R)
    pill(c, "1 LOSS = 1 FLIP OF THE COIN", 540, 700, clamp(.3 + x.k(0, .1)), GOLD, INK, 34, 14)
    a = T * 4
    c.save(); c.translate(540, 1090); c.scale(max(.08, abs(math.cos(a))), 1)
    c.arc(0, 0, 90, 0, 2 * math.pi); c.set_source_rgba(*GOLD, 1); c.fill()
    text(c, "W" if math.cos(a) > 0 else "L", 0, 30, 90, INK, 1, "anton"); c.restore()
    save_box(c, x.k(x.ws("Save"), .1), 880)


EP = {"voice": {"en": "prob_en"}, "cap": CAP, "hook": {"en": ["ONE LOSS IS NOT AN F", "THE MARKET PAYS PROBABILITY"]},
      "foot": {"en": "Example numbers, not results. Education only, not financial advice."},
      "gap": 0.24, "icons": False, "music": "m05_ambient_piano.mp3",
      "layout": ["gold"] * 8, "beats": [b0, b1, b2, b3, b4, b5, b6, b7], "alive": True}

"""3 charts, 3 jobs (remake of @sachintrw DfPc-XIsbjU, 24,133 shares / 43,170 likes, 1.2M views; same idea proven by
@raventraders De4i1x4MN0l, 17,714 shares). Same structure: hook (3 candles = direction becomes clear), step 1 daily
(yesterday's high and low, sweep of the low, close back inside = buys only), step 2 one hour (last candle's range, poke
under the low, fast rejection), step 3 five minute (push up, last red candle = order block, entry on the return, stop
under it, targets), recap. Our own look: the camera dives from the daily candle into the hour candles inside it, then
into the five minute candles, a 3 step strip at the top, an honest 'charts disagree = no trade' beat."""
import math
from split import text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import badge, save_box

CAP = {"en": [
 "Three charts, three jobs, and you stop guessing gold's direction.",
 "One, the daily chart gives direction. Mark yesterday's high and low.",
 "Price dips under that low, hits the stop losses, the automatic exits, then closes back inside. Sellers trapped, so buys only.",
 "Two, the one hour chart gives the setup. Price pokes under the last candle's low and is rejected fast.",
 "Three, the five minute chart gives the entry. The last red candle before the push is the order block, where big buyers came in.",
 "Enter when price comes back to it, stop loss under it, target the one hour high.",
 "If the charts disagree, no trade. Any setup can still lose.",
 "Day for direction, hour for setup, five minutes for entry. Save this, and share it with the friend who trades one chart."]}

R = (110, 660, 930, 1250)          # chart stage under the step strip
BLUE = (0.35, 0.6, 1.0)
RD = (110, 660, 700, 1250)
RH = (110, 660, 760, 1250)        # daily candles sit left, their level labels on the right


def YY(v, r=R):
    return r[3] - v * (r[3] - r[1])


def draw(c, data, reveal, r=R, a=1.0, wf=0.62, hl=None):
    """candles from (o, h, l, c) in 0..1 of the rect; reveal = how many are drawn (float, grows the last one)"""
    n = len(data); cw = (r[2] - r[0]) / n; pts = []
    for i, (o, h, l, cl) in enumerate(data):
        k = clamp(reveal - i)
        if k <= 0: break
        cx = r[0] + (i + .5) * cw; col = UP if cl >= o else DN
        c2 = o + (cl - o) * eout(k); hk = eout(clamp(k * 1.4 - .4))
        top, bot = max(o, c2), min(o, c2)
        hh = top + (max(h, top) - top) * hk; ll = bot - (bot - min(l, bot)) * hk
        al = a * (1 if hl is None or i == hl else .45)
        c.set_source_rgba(*col, al); c.set_line_width(max(3, cw * .1))
        c.move_to(cx, YY(hh, r)); c.line_to(cx, YY(ll, r)); c.stroke()
        rr(c, cx - cw * wf / 2, YY(top, r), cw * wf, max(4, YY(bot, r) - YY(top, r)), min(8, cw * .1)); c.fill()
        pts.append(cx)
    return pts, cw


def hline(c, v, k, col, label, r=R, x0=None, right=True, dash=True, xe=None, lx=None):
    if k <= 0: return
    x0 = r[0] if x0 is None else x0; xe = r[2] if xe is None else xe; x1 = x0 + (xe - x0) * eout(k); y = YY(v, r)
    c.set_source_rgba(*col, .95); c.set_line_width(4)
    if dash: c.set_dash([14, 9])
    c.move_to(x0, y); c.line_to(x1, y); c.stroke(); c.set_dash([])
    if label:
        pill(c, label, lx if lx else ((r[2] - 150) if right else (r[0] + 150)), y - 34, k, col, INK if col != DN else WHITE, 22 if lx else 24, 10 if lx else 12, False)


def ring(c, x, y, rad, k, col=GOLD, T=0):
    if k <= 0: return
    c.set_source_rgba(*col, 1); c.set_line_width(6)
    c.arc(x, y, (rad + 4 * math.sin(T * 7)) * eob(k), 0, 2 * math.pi); c.stroke()


STEPS = [("1D", "DIRECTION"), ("1H", "SETUP"), ("5M", "ENTRY")]


def strip(x, active, kin=1.0, done=()):
    """the 3 step strip at the top of the stage"""
    c = x.c
    for i, (tf, job) in enumerate(STEPS):
        k = clamp(kin * 3 - i) if kin < 1 else 1
        if k <= 0: continue
        cx = 220 + i * 320; on = i == active
        s = eob(k) * (1 + (.05 * math.sin(x.T * 5) if on else 0))
        c.save(); c.translate(cx, 590); c.scale(s, s)
        rr(c, -140, -40, 280, 80, 20)
        c.set_source_rgba(*(GOLD if on else ((.10, .30, .22) if i in done else (.10, .11, .16))), 1); c.fill()
        text(c, tf, -78, 16, 44, INK if on else WHITE, 1, "anton")
        text(c, job, 40, 12, 26, INK if on else (UP if i in done else MUTED), 1, "bold")
        c.restore()


# data ------------------------------------------------------------------------------------------------------------
DAILY = [(.55, .62, .44, .47), (.47, .52, .36, .40), (.40, .50, .37, .48), (.48, .55, .42, .44), (.44, .47, .30, .34),
         (.34, .45, .31, .43), (.43, .58, .40, .55)]      # last one = yesterday
TODAY = (.52, .70, .14, .60)                              # wick under yesterday's low, closes back inside
PDH, PDL = .58, .40
HOUR = [(.80, .84, .66, .70), (.70, .74, .55, .58), (.58, .63, .46, .50), (.50, .56, .40, .52), (.52, .58, .44, .46)]
HPOKE = (.46, .52, .18, .48)                              # pokes under the last candle's low, long wick, rejected
M5 = [(.62, .65, .55, .57), (.57, .60, .50, .52), (.52, .55, .45, .47), (.47, .50, .40, .42), (.42, .45, .36, .38),
      (.38, .40, .30, .32)]                               # the last red candle = order block
PUSH = [(.32, .48, .31, .46), (.46, .60, .44, .58), (.58, .72, .56, .70), (.70, .78, .62, .66), (.66, .68, .55, .58),
        (.58, .60, .44, .46), (.46, .48, .34, .40)]        # push up, then back into the zone
OB = (.30, .40)


def b0(x):
    c = x.c; strip(x, int(clamp(x.f * 1.2) * 2.99), clamp(.35 + x.f * 2))
    # three mini charts: big daily candles, hour candles, many five minute candles, all drawing live
    for i, (n, seed) in enumerate(((5, 1), (10, 2), (22, 3))):
        r = (90 + i * 310, 720, 90 + i * 310 + 280, 1180)
        k = clamp(.4 + x.f * 1.4 - i * .15)
        if k <= 0: continue
        rr(c, r[0] - 6, r[1] - 50, 292, r[3] - r[1] + 70, 18); c.set_source_rgba(.06, .07, .11, .95); c.fill()
        data = []
        v = .5
        for j in range(n):
            d = .18 * math.sin(j * 1.7 + seed) * (1.2 if i == 0 else .7) / (1 + i)
            o = v; v = min(.9, max(.1, v + d)); data.append((o, max(o, v) + .05, min(o, v) - .05, v))
        draw(c, data, n * k, r)
        text(c, ("1 DAY", "1 HOUR", "5 MIN")[i], (r[0] + r[2]) / 2, r[1] - 14, 30, GOLD, k, "anton")
        if i < 2:
            arrx = r[2] + 16; c.set_source_rgba(*GOLD, k); c.move_to(arrx, 950); c.line_to(arrx + 18, 935); c.line_to(arrx + 18, 965); c.close_path(); c.fill()


def daily_core(x, kin, today_k=0.0, a=1.0):
    c = x.c
    draw(c, DAILY + [TODAY], len(DAILY) * kin + today_k, RD, a=a)


def b1(x):
    c = x.c; strip(x, 0); badge(c, 1, 110, 470, x.k(0, .1))
    daily_core(x, clamp(.6 + x.f * 2))
    n = len(DAILY) + 1; cw = (RD[2] - RD[0]) / n; yx = RD[0] + (len(DAILY) - .5) * cw
    kh = x.k(x.ws("high") - .04, .15); kl = x.k(x.ws("low") - .04, .15)
    hline(c, PDH, kh, GOLD, "YESTERDAY HIGH", x0=yx - cw * .4, xe=940, lx=830)
    hline(c, PDL, kl, BLUE, "YESTERDAY LOW", x0=yx - cw * .4, xe=940, lx=830)
    if kh > 0:
        c.set_source_rgba(*GOLD, .25 + .15 * math.sin(x.T * 5)); rr(c, yx - cw * .45, YY(.60), cw * .9, YY(.38) - YY(.60), 10); c.fill()


def b2(x):
    c = x.c; strip(x, 0); badge(c, 1, 110, 470, 1)
    n = len(DAILY) + 1; cw = (RD[2] - RD[0]) / n; tx = RD[0] + (n - .5) * cw; yx = RD[0] + (len(DAILY) - .5) * cw
    hline(c, PDH, 1, GOLD, "YESTERDAY HIGH", x0=yx - cw * .4, xe=940, lx=830); hline(c, PDL, 1, BLUE, "YESTERDAY LOW", x0=yx - cw * .4, xe=940, lx=830)
    kd = x.k(x.ws("dips") - .05, .2); kc = x.k(x.ws("closes"), .2)
    # today's candle: falls under the low first, then closes back inside
    o = TODAY[0]
    low_now = o - (o - TODAY[2]) * eout(kd)
    cl = low_now + (TODAY[3] - low_now) * eout(kc) if kc > 0 else low_now + .02
    data = DAILY + [(o, max(o, cl) + .02 * kc + (.08 * kc), low_now, cl)]
    draw(c, data, len(data), RD)
    ks = x.k(x.ws("hits") - .02, .1)
    if ks > 0:   # the stops under the low pop like sparks
        for i in range(9):
            ang = i * .7 + 1; rd = 30 + 90 * eout(clamp(ks * 1.2 - i * .04))
            c.arc(tx + rd * math.cos(ang) * .9, YY(.18) + rd * math.sin(ang) * .5, 9, 0, 2 * math.pi); c.set_source_rgba(*DN, clamp(1.4 - ks)); c.fill()
        pill(c, "STOP LOSSES HIT", tx - 260, YY(.10), ks, DN, WHITE, 26, 12)
    ring(c, tx, YY(.16), 46, x.k(x.ws("hits"), .1) * (1 - x.k(x.ws("Sellers"), .1)), DN, x.T)
    kt = x.k(x.ws("Sellers") - .02, .1); kb = x.k(x.ws("buys") - .03, .1)
    if kt > 0: pill(c, "SELLERS TRAPPED", 540, 700, kt * (1 - kb), DN, WHITE, 34, 16)
    if kb > 0:
        pill(c, "BUYS ONLY", 540, 700, kb, UP, INK, 40, 18)
        from split import arrow
        arrow(c, tx, YY(.86) + 10 * math.sin(x.T * 6), True, kb, .9)


def b3(x):
    c = x.c; strip(x, 1, done=(0,)); badge(c, 2, 110, 470, x.k(0, .1))
    z = x.k(0, .16)
    if z < 1:   # dive: a box around today's daily candle grows to fill the stage
        n = len(DAILY) + 1; cw = (RD[2] - RD[0]) / n; tx = RD[0] + (n - .5) * cw
        daily_core(x, 1, 1, 1 - z)
        bx0 = tx - cw * .6 + (R[0] - (tx - cw * .6)) * ease(z); bx1 = tx + cw * .6 + (R[2] - (tx + cw * .6)) * ease(z)
        by0 = YY(.72) + (R[1] - YY(.72)) * ease(z); by1 = YY(.12) + (R[3] - YY(.12)) * ease(z)
        c.set_source_rgba(*GOLD, 1); c.set_line_width(5); c.rectangle(bx0, by0, bx1 - bx0, by1 - by0); c.stroke()
        return
    kd = clamp(.3 + (x.f - .16) * 5) * len(HOUR)
    kp = x.k(x.ws("pokes") - .03, .22)
    data = HOUR + ([(HPOKE[0], HPOKE[1], HPOKE[0] - (HPOKE[0] - HPOKE[2]) * eout(kp), HPOKE[0] - .02 + (HPOKE[3] - HPOKE[0] + .02) * x.k(x.ws("rejected"), .15))] if kp > 0 else [])
    draw(c, data, min(len(data), kd + (1 if kp > 0 else 0)), RH, wf=.55)
    n = len(HOUR) + 1; cw = (RH[2] - RH[0]) / n; lx = RH[0] + (len(HOUR) - .5) * cw
    kr = x.k(x.ws("last") - .04, .15)
    hline(c, .58, kr, GOLD, "RANGE HIGH", x0=lx - cw * .4, xe=940, lx=850); hline(c, .44, kr, BLUE, "RANGE LOW", x0=lx - cw * .4, xe=940, lx=850)
    kj = x.k(x.ws("rejected") - .02, .1)
    ring(c, RH[0] + (n - .5) * cw, YY(.22), 44, kj, UP, x.T)
    pill(c, "REJECTED FAST", 540, 700, kj, UP, INK, 34, 16)
    if kj > 0:
        from split import arrow
        arrow(c, RH[0] + (n - .5) * cw + 90, YY(.35) - 20 * eout(kj), True, kj, .6)


def m5_data(x, kpush):
    return M5 + PUSH[:3]


def b4(x):
    c = x.c; strip(x, 2, done=(0, 1)); badge(c, 3, 110, 470, x.k(0, .1))
    z = x.k(0, .14)
    if z < 1:
        draw(c, HOUR + [HPOKE], len(HOUR) + 1, RH, a=1 - z, wf=.55)
        n = len(HOUR) + 1; cw = (RH[2] - RH[0]) / n; tx = RH[0] + (n - .5) * cw
        bx0 = tx - cw * .6 + (R[0] - (tx - cw * .6)) * ease(z); bx1 = tx + cw * .6 + (R[2] - (tx + cw * .6)) * ease(z)
        by0 = YY(.55) + (R[1] - YY(.55)) * ease(z); by1 = YY(.15) + (R[3] - YY(.15)) * ease(z)
        c.set_source_rgba(*GOLD, 1); c.set_line_width(5); c.rectangle(bx0, by0, bx1 - bx0, by1 - by0); c.stroke()
        return
    n_all = len(M5) + len(PUSH)
    kd = clamp((x.f - .14) * 6) * len(M5)
    kp = x.k(x.ws("push") - .02, .25) * 3
    data = M5 + PUSH[:3]
    rr_ = (R[0], R[1], R[0] + (R[2] - R[0]) * len(data) / n_all, R[3])
    pts, cw = draw(c, data, kd + kp, rr_, hl=len(M5) - 1 if x.k(x.ws("last"), .1) > 0 and kp <= 0 else None)
    ox = R[0] + (len(M5) - .5) * cw
    kr = x.k(x.ws("last") - .03, .1)
    if kr > 0 and kp <= 0:
        ring(c, ox, YY(.35), 50, kr, DN, x.T); pill(c, "LAST RED CANDLE", ox - 120, YY(.18), kr, DN, WHITE, 26, 12)
    if kp > 0: pill(c, "PUSH UP", ox + 230, YY(.80), clamp(kp), UP, INK, 26, 12)
    ko = x.k(x.ws("order") - .03, .15)
    if ko > 0:
        x0 = ox - cw * .4; w = (R[2] - x0) * eout(ko)
        c.set_source_rgba(*BLUE, .22 + .08 * math.sin(x.T * 6)); c.rectangle(x0, YY(OB[1]), w, YY(OB[0]) - YY(OB[1])); c.fill()
        c.set_source_rgba(*BLUE, 1); c.set_line_width(3); c.rectangle(x0, YY(OB[1]), w, YY(OB[0]) - YY(OB[1])); c.stroke()
        pill(c, "ORDER BLOCK", 540, 700, ko, BLUE, INK, 34, 16)
    kb = x.k(x.ws("big") - .02, .1)
    if kb > 0:
        for i in range(5):   # buyers arriving into the zone
            yy = YY(.35) + 8 * math.sin(x.T * 6 + i); xx = ox + 60 + i * 70 + 10 * math.sin(x.T * 3 + i)
            c.arc(xx, yy, 13 * eob(clamp(kb * 2 - i * .2)), 0, 2 * math.pi); c.set_source_rgba(*UP, 1); c.fill()
        text(c, "BIG BUYERS", ox + 200, YY(.22), 28, UP, kb, "anton")


def b5(x):
    c = x.c; strip(x, 2, done=(0, 1)); badge(c, 3, 110, 470, 1)
    n_all = len(M5) + len(PUSH); cw = (R[2] - R[0]) / n_all
    kd = len(M5) + 3 + clamp(x.f * 2.2) * 4
    draw(c, M5 + PUSH, kd)
    ox = R[0] + (len(M5) - .5) * cw; x0 = ox - cw * .4
    c.set_source_rgba(*BLUE, .22); c.rectangle(x0, YY(OB[1]), R[2] - x0, YY(OB[0]) - YY(OB[1])); c.fill()
    ex = R[0] + (n_all - .5) * cw
    ke = x.k(x.ws("Enter") + .25, .1)
    if ke > 0:
        c.arc(ex, YY(.40), 14 * eob(ke), 0, 2 * math.pi); c.set_source_rgba(*WHITE, 1); c.fill()
        pill(c, "ENTRY", ex - 110, YY(.40) + 6, ke, WHITE, INK, 26, 12, False)
    ks = x.k(x.ws("stop") - .03, .15); kt = x.k(x.ws("target") - .03, .15)
    hline(c, .26, ks, DN, "STOP LOSS", right=False, x0=x0)
    hline(c, .82, kt, UP, "1H HIGH TARGET", x0=x0)
    if kt > 0:
        c.set_source_rgba(*UP, .12 * kt); c.rectangle(ex + 30, YY(.82), R[2] - ex - 30, YY(.40) - YY(.82)); c.fill()
        c.set_source_rgba(*DN, .14 * kt); c.rectangle(ex + 30, YY(.40), R[2] - ex - 30, YY(.26) - YY(.40)); c.fill()


def b6(x):
    c = x.c
    for i, (tf, job) in enumerate(STEPS):
        cx = 220 + i * 320; dis = i == 2 and x.k(x.ws("disagree") - .03, .1) > 0
        k = clamp(.6 + x.f * 4 - i * .3)
        s = eob(k); c.save(); c.translate(cx, 820); c.scale(s, s)
        rr(c, -140, -110, 280, 220, 24); c.set_source_rgba(.07, .08, .12, .96); c.fill_preserve()
        col = DN if dis else UP; c.set_source_rgba(*col, 1); c.set_line_width(4); c.stroke()
        text(c, tf, 0, -20, 64, WHITE, 1, "anton"); text(c, job, 0, 30, 26, MUTED, 1, "bold")
        from split import arrow
        arrow(c, 0, 82 + 4 * math.sin(x.T * 5 + i), not dis, 1, .45)
        c.restore()
    kn = x.k(x.ws("no") - .02, .1)
    if kn > 0:
        c.save(); c.translate(540, 1080); c.rotate(-.06); sc = eob(kn) * (1 + .03 * math.sin(x.T * 6)); c.scale(sc, sc)
        rr(c, -250, -62, 500, 124, 18); c.set_source_rgba(*DN, .95); c.fill()
        text(c, "NO TRADE", 0, 28, 84, WHITE, 1, "anton"); c.restore()
    pill(c, "ANY SETUP CAN STILL LOSE", 540, 1215, x.k(x.ws("Any") - .03, .1), GOLD, INK, 30, 14)
    pill(c, "WHEN THEY DISAGREE", 540, 640, x.k(x.ws("disagree") - .03, .1), DN, WHITE, 30, 14)


def b7(x):
    c = x.c
    rows = [("1D", "DIRECTION", "Day"), ("1H", "SETUP", "hour"), ("5M", "ENTRY", "five")]
    ksv = x.k(x.ws("Save") - .02, .1)
    for i, (tf, job, w) in enumerate(rows):
        k = x.k(x.ws(w) - .04, .12) if i else max(x.k(x.ws(w) - .04, .12), clamp(.5 + x.k(0, .1)))
        if k <= 0: continue
        y = 700 + i * 140 - 40 * ksv; dx = 80 * (1 - eout(k))
        rr(c, 170 + dx, y - 55, 740, 110, 22); c.set_source_rgba(.07, .08, .12, .96 * k); c.fill_preserve()
        c.set_source_rgba(*GOLD, k); c.set_line_width(3); c.stroke()
        text(c, tf, 260 + dx, y + 24, 66, GOLD, k, "anton")
        text(c, "=", 380 + dx, y + 20, 50, WHITE, k, "anton")
        text(c, job, 440 + dx, y + 22, 60, WHITE, k, "anton", "l")
        c.arc(860 + dx, y, 12 + 3 * math.sin(x.T * 6 + i), 0, 2 * math.pi); c.set_source_rgba(*UP, k); c.fill()
    save_box(c, ksv, 1130)


EP = {"voice": {"en": "tf3_en"}, "cap": CAP, "tempo": {"en": 1.08}, "gap": 0.2,
      "hook": {"en": ["3 CHARTS, 3 JOBS", "STOP GUESSING GOLD'S DIRECTION"]},
      "foot": {"en": "Example chart, not live data. Education only, not financial advice."},
      "layout": ["gold"] * 8, "beats": [b0, b1, b2, b3, b4, b5, b6, b7], "music": "m05_ambient_piano.mp3", "alive": True}

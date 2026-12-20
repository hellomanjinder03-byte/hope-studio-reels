"""3 step entry on 3 charts (remake of the structure of @ikkatrader_official DgkE8dnzdbc, 800 shares / 1,822 likes):
hook (3 charts, 3 steps) -> step 1 on the 1 hour chart: sweep of the last low and a close back inside -> the stops
got hit, the untouched high is the target -> step 2 on 15 min: the same sweep again -> step 3 on 5 min: the last
opposite candle before the jump = order block -> entry on the return, stop past the sweep -> where it fails ->
save + share. EN = a buy example (sweep of a low). HI = its own build: a SELL example (sweep of a high), flipped
chart, cooler red palette, different seeds (owner rule 18 Dec: no shared visuals between pages)."""
import math
from split import series, candles, text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import hero as _hero, badge, zone, note, save_box, Y

CAP = {"en": [
 "Three charts, three steps. That's one clean gold entry.",
 "Step one, the one hour chart. Price dips under the last low, then closes back inside. That's a sweep.",
 "The stop losses under that low just got hit. The high nobody has touched yet is your target.",
 "Step two, the fifteen minute chart. Wait for the same sweep again.",
 "Step three, the five minute chart. The last red candle before the jump is your order block.",
 "Enter when price comes back to it. Your stop goes just below the sweep.",
 "Where it fails: a close below the sweep low means the idea is dead. Get out.",
 "Save this, and share it with a friend who trades gold."],
 "hi": [
 "Teen chart, teen step. Bas itni si hai ek clean gold entry.",
 "Pehla step, one hour chart. Price pichle high ke upar gaya, aur wapas andar close hua. Yahi hai sweep.",
 "Us high ke upar wale stop loss hit ho gaye. Jis low ko abhi tak kisi ne nahi chhua, wahi target hai.",
 "Doosra step, fifteen minute chart. Wahi sweep dobara dhoondho.",
 "Teesra step, five minute chart. Girne se pehle ki aakhri green candle, yahi order block hai.",
 "Price wapas wahan aaye, to entry. Stop loss sweep ke theek upar.",
 "Kab fail hota hai? Sweep high ke upar close hua, to idea khatam. Bahar niklo.",
 "Ise save karo, aur gold trader dost ke saath share karo."]}

LAB = {"en": dict(hook="3 CHARTS  ·  3 STEPS", tf1="1 HOUR CHART", tf2="15 MIN CHART", tf3="5 MIN CHART",
                  last="LAST LOW", sweep="SWEEP", back="CLOSED BACK INSIDE", stops="STOP LOSSES HIT",
                  target="TARGET: UNTOUCHED HIGH", again="SWEEP AGAIN", ob="ORDER BLOCK", entry="ENTRY", stop="STOP",
                  fails="WHERE IT FAILS", dead="CLOSE BELOW = IDEA DEAD", recap=["1H  SWEEP + CLOSE INSIDE",
                  "15M  SAME SWEEP AGAIN", "5M  ENTER AT ORDER BLOCK"],
                  w=dict(dips="dips", closes="closes", sweep="sweep", hit="hit", target="target", same="same",
                         red="red", high="high", order="order", enter="Enter", stop="stop", close="close", dead="dead")),
       "hi": dict(hook="3 CHART  ·  3 STEP", tf1="1 HOUR CHART", tf2="15 MIN CHART", tf3="5 MIN CHART",
                  last="PICHLA HIGH", sweep="SWEEP", back="WAPAS ANDAR CLOSE", stops="STOP LOSS HIT",
                  target="TARGET: ANCHHUA LOW", again="SWEEP DOBARA", ob="ORDER BLOCK", entry="ENTRY", stop="STOP",
                  fails="KAB FAIL HOTA HAI", dead="UPAR CLOSE = IDEA KHATAM", recap=["1H  SWEEP + ANDAR CLOSE",
                  "15M  WAHI SWEEP DOBARA", "5M  ORDER BLOCK PE ENTRY"],
                  w=dict(dips="upar", closes="close", sweep="sweep", hit="hit", target="target", same="Wahi",
                         red="green", high="Jis", order="order", enter="entry", stop="Stop", close="close", dead="khatam"))}


def V(x, v):
    """the Hindi build is the mirror image (a sell setup)"""
    return v if x.lang == "en" else 1 - v


def P(x, path):
    return [(u, V(x, y)) for u, y in path]


def hero(x, cx, o, h, l, cl, k=1.0, w=110, glow=0.0):
    if x.lang == "en":
        _hero(x.c, x.gold_r, cx, o, h, l, cl, k, w, glow=glow)
    else:
        _hero(x.c, x.gold_r, cx, 1 - o, 1 - l, 1 - h, 1 - cl, k, w, glow=glow)


def ws(x, key):
    return x.ws(LAB[x.lang]["w"][key])


def hline(x, v, k, col, label, dash=True, side="r", x0f=0.0):
    if k <= 0: return
    c = x.c; r = x.gold_r; y = Y(r, V(x, v)); xa = r[0] + (r[2] - r[0]) * x0f
    xe = xa + (r[2] - xa) * eout(k)
    c.set_source_rgba(*col, .95 * k); c.set_line_width(4)
    if dash: c.set_dash([14, 9])
    c.move_to(xa, y); c.line_to(xe, y); c.stroke(); c.set_dash([])
    if label:
        dy = -16 if (V(x, v) >= 0.5) == True else 38
        text(c, label, r[2] - 10 if side == "r" else xa + 10, y + dy, 26, col, k, "bold", "r" if side == "r" else "l")


def tf(x, n, s):
    badge(x.c, n, 120, 575, x.k(0, .1))
    pill(x.c, s, 560, 575, x.k(.03, .1), GOLD, INK, 38, 18)


def stops(x, v, k_show, k_hit, xs):
    """little stop loss dots pooled past the level; they flash and vanish when hit"""
    c = x.c; r = x.gold_r
    if k_show <= 0: return
    for i, fx in enumerate(xs):
        cx = r[0] + (r[2] - r[0]) * fx; cy = Y(r, V(x, v - 0.035 - 0.02 * (i % 2)))
        a = k_show * (1 - clamp(k_hit * 1.4 - i * 0.08))
        if a <= 0:
            continue
        c.arc(cx, cy, 11 + 6 * clamp(k_hit * 3 - i * 0.2), 0, 2 * math.pi); c.set_source_rgba(*DN, a); c.fill()


S1 = [(0, .8), (.2, .6), (.42, .68), (.72, .36), (1, .46)]      # 1H path into the last low (.30)


def chart1(x, k=1.0, seed=51):
    r = x.gold_r; x0, y0, x1, y1 = r
    seed = seed if x.lang == "en" else seed + 40
    candles(x.c, (x0, y0, x0 + (x1 - x0) * .62, y1), series(P(x, S1), 16, seed, .012), k)


def b0(x):
    c = x.c; r = x.gold_r; x0, y0, x1, y1 = r
    path = P(x, [(0, .62), (.3, .38), (.5, .5), (.65, .3), (.72, .22), (.8, .4), (1, .78)])
    candles(c, r, series(path, 26, 7 if x.lang == "en" else 9, .012), clamp(0.45 + x.f * 1.2))
    for i in range(3):
        badge(c, i + 1, 300 + i * 240, 700, x.k(0.08 + i * 0.12, .1))
    pill(c, LAB[x.lang]["hook"], 540, 575, clamp(0.5 + x.k(0, .1)), GOLD, INK, 40, 20)


def b1(x):
    c = x.c; r = x.gold_r; x0, _, x1, _ = r
    tf(x, 1, LAB[x.lang]["tf1"])
    chart1(x, clamp(0.35 + x.k(0, .4)))
    hline(x, .34, x.k(.12, .2), WHITE, LAB[x.lang]["last"], x0f=0.05)
    kd = x.k(ws(x, "dips") - .02, .25)
    hero(x, x0 + (x1 - x0) * .72, .38, .42, .16, .40, kd, 90, glow=x.k(ws(x, "sweep"), .2))
    note(c, LAB[x.lang]["sweep"], x0 + (x1 - x0) * .55, Y(r, V(x, .08)), x0 + (x1 - x0) * .72, Y(r, V(x, .17)), x.k(ws(x, "sweep"), .12), GOLD)
    note(c, LAB[x.lang]["back"], x0 + (x1 - x0) * .62, Y(r, V(x, .58)), x0 + (x1 - x0) * .72, Y(r, V(x, .40)), x.k(ws(x, "closes") + .03, .12))


def b2(x):
    c = x.c; r = x.gold_r; x0, _, x1, _ = r
    tf(x, 1, LAB[x.lang]["tf1"])
    chart1(x)
    hline(x, .34, 1, WHITE, None, x0f=0.05)
    stops(x, .34, x.k(0, .12), x.k(ws(x, "hit"), .25), [.66, .7, .74, .78, .82])
    hero(x, x0 + (x1 - x0) * .72, .38, .42, .16, .40, 1, 90)
    pill(c, LAB[x.lang]["stops"], 540, 640, x.k(ws(x, "hit"), .1), DN, WHITE, 30, 14)
    hline(x, .82, x.k(ws(x, "high") - .02, .2), UP if x.lang == "en" else DN, LAB[x.lang]["target"])
    kt = x.k(ws(x, "high") + .05, .3)
    if kt > 0:   # arrow from the sweep to the target
        xa = x0 + (x1 - x0) * .86; ya = Y(r, V(x, .46)); yb = ya + (Y(r, V(x, .79)) - ya) * eout(kt)
        c.set_source_rgba(*GOLD, 1); c.set_line_width(10); c.move_to(xa, ya); c.line_to(xa, yb); c.stroke()
        d = -1 if x.lang == "en" else 1
        c.move_to(xa - 22, yb - 22 * d); c.line_to(xa, yb); c.line_to(xa + 22, yb - 22 * d); c.stroke()


def b3(x):
    c = x.c; r = x.gold_r; x0, y0, x1, y1 = r
    tf(x, 2, LAB[x.lang]["tf2"])
    path = P(x, [(0, .7), (.3, .5), (.5, .6), (.85, .34), (1, .36)])
    candles(c, (x0, y0, x0 + (x1 - x0) * .64, y1), series(path, 18, 61 if x.lang == "en" else 66, .011), clamp(0.3 + x.k(0, .45)))
    hline(x, .32, x.k(.2, .2), WHITE, LAB[x.lang]["last"], x0f=0.05)
    k = x.k(ws(x, "same"), .25)
    hero(x, x0 + (x1 - x0) * .74, .35, .38, .2, .37, k, 80, glow=k)
    stops(x, .32, x.k(.25, .1), k, [.7, .74, .78])
    pill(c, LAB[x.lang]["again"], 540, Y(r, V(x, .1)) + 10, x.k(ws(x, "same") + .1, .1), GOLD, INK, 34, 16)


OB_X = .46


def chart3(x, kdrop, kob, kjump):
    c = x.c; r = x.gold_r; x0, y0, x1, y1 = r
    path = P(x, [(0, .62), (.5, .42), (1, .3)])
    candles(c, (x0, y0, x0 + (x1 - x0) * .4, y1), series(path, 10, 71 if x.lang == "en" else 77, .01), kdrop)
    hero(x, x0 + (x1 - x0) * OB_X, .36, .37, .24, .27, kob, 70)            # the last opposite candle
    for i, (o, h, l, cl) in enumerate(((.27, .45, .26, .43), (.43, .6, .42, .58), (.58, .74, .56, .72))):
        hero(x, x0 + (x1 - x0) * (OB_X + .09 * (i + 1)), o, h, l, cl, clamp(kjump * 3 - i), 70)


def b4(x):
    c = x.c; r = x.gold_r
    tf(x, 3, LAB[x.lang]["tf3"])
    chart3(x, clamp(0.4 + x.k(0, .3)), x.k(ws(x, "red") - .05, .15), x.k(ws(x, "red") + .08, .25))
    ko = x.k(ws(x, "order"), .15)
    zone(c, r, *(sorted((V(x, .24), V(x, .37)))), GOLD, ko, None, OB_X - .05, 1, x.T)
    pill(c, LAB[x.lang]["ob"], 300, Y(r, V(x, .12)), ko, GOLD, INK, 32, 16)


def b5(x):
    c = x.c; r = x.gold_r; x0, y0, x1, y1 = r
    tf(x, 3, LAB[x.lang]["tf3"])
    chart3(x, 1, 1, 1)
    zone(c, r, *(sorted((V(x, .24), V(x, .37)))), GOLD, 1, None, OB_X - .05, 0, x.T)
    kr = x.k(.05, .35)
    candles(c, (x0 + (x1 - x0) * .78, y0, x1, y1), series(P(x, [(0, .7), (1, .38)]), 5, 81, .01), kr)
    hline(x, .37, x.k(ws(x, "enter"), .15), GOLD, LAB[x.lang]["entry"], dash=False, x0f=.4)
    hline(x, .2, x.k(ws(x, "stop"), .15), DN, LAB[x.lang]["stop"], dash=False, x0f=.4, side="l")
    pill(c, LAB[x.lang]["ob"], 230, Y(r, V(x, .12)), 1, GOLD, INK, 32, 16)


def b6(x):
    c = x.c; r = x.gold_r; x0, y0, x1, y1 = r
    pill(c, LAB[x.lang]["fails"], 540, 575, x.k(.02, .1), (0.2, 0.21, 0.25), WHITE, 36, 18)
    chart3(x, 1, 1, 1)
    candles(c, (x0 + (x1 - x0) * .78, y0, x1, y1), series(P(x, [(0, .7), (1, .38)]), 5, 81, .01), 1)
    hline(x, .2, 1, DN, LAB[x.lang]["stop"], dash=False, x0f=.4, side="l")
    kc = x.k(ws(x, "close") - .04, .3)
    hero(x, x1 - 40, .37, .38, .08, .1, kc, 60, glow=kc)
    pill(c, LAB[x.lang]["dead"], 540, 1245, x.k(ws(x, "dead") - .05, .12), DN, WHITE, 32, 16)


def b7(x):
    c = x.c; ks = x.k(.03)
    save_box(c, ks, 760)
    for i, s in enumerate(LAB[x.lang]["recap"]):
        k = x.k(.15 + i * .1, .1)
        if k <= 0: continue
        rr(c, 170, 900 + i * 100 - 40, 740, 72, 16); c.set_source_rgba(.08, .09, .13, .95 * k); c.fill()
        badge(c, i + 1, 220, 896 + i * 100, k)
        text(c, s, 290, 912 + i * 100, 32, WHITE, k, "bold", "l")


def safe(fn):
    """keep the chart left of Instagram's right hand buttons (x 950+): the panel ends at x 930"""
    def w(x):
        r = x.gold_r; x.gold_r = (r[0], r[1], min(r[2], 930), r[3]); fn(x)
    return w


EP = {"voice": {"en": "steps3_en", "hi": "steps3_hi"}, "cap": CAP,
      "hook": {"en": ["3 CHARTS. 3 STEPS.", "ONE CLEAN ENTRY"], "hi": ["3 CHART. 3 STEP.", "EK CLEAN ENTRY"]},
      "foot": {"en": "Example chart, not live data. Education only, not financial advice.",
               "hi": "Example chart, live data nahi. Sirf education, financial advice nahi."},
      "glow": {"hi": ((0.85, 0.25, 0.25), (0.35, 0.3, 0.9))},
      "layout": ["gold"] * 8, "beats": [safe(b) for b in (b0, b1, b2, b3, b4, b5, b6, b7)], "alive": True}

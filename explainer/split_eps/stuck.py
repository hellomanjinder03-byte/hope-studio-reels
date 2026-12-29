"""Don't ask where price is going, ask who is stuck (remake of @cache.capital DhRyixhC1QK, 10,236 shares / 40K likes,
951K views, 43 s, calm English voice over a clean dark chart whose volume profile is built out of tiny people).
Same structure: every candle leaves traders behind, stack them by price = volume profile, wide vs thin, price leaves:
buyers win, sellers trapped, the return (both buy, it bounces), the break (buyers' exit is a sell, the thin zone has
nobody to catch it), 'not a prediction, context'. Ours: gold chart on the left, the profile on the right made of little
traders (green buyers, red sellers) who flip and fall; added the tick volume caveat for spot gold. Brian calm."""
import math, random
from split import text, pill, rr, clamp, ease, eout, eob, series, candles, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import save_box
from split_eps.scripts29 import STUCK

CAP = {"en": STUCK["cap"]}
R = (100, 620, 640, 1250)
PX, PW = 690, 240                     # profile base x and max width (ends at 930)
NB = 30
BASE = [(0, .32), (.07, .43), (.14, .31), (.21, .42), (.28, .31), (.35, .41), (.42, .33), (.56, .80), (.62, .72), (.70, .86), (.80, .47)]
PB = BASE + [(.86, .37), (.92, .50), (1, .64)]
PK = BASE + [(.86, .37), (.90, .30), (.96, .10), (1, .07)]
DB, DK = series(PB, 46, 4, .014), series(PK, 46, 4, .014)
NA = 33                               # candles drawn before the return
BLUE = (0.35, 0.62, 1.0)


def Yv(v): return R[3] - v * (R[3] - R[1])
def X(u): return R[0] + u * (R[2] - R[0])


# a designed profile: a big node where price ranged, a small one at the top, an older node near the bottom,
# and a thin gap between (the shape the original shows)
VOL = []
for j in range(NB):
    v = (j + .5) / NB
    VOL.append(18 * math.exp(-((v - .37) / .075) ** 2) + 7 * math.exp(-((v - .79) / .05) ** 2)
               + 11 * math.exp(-((v - .06) / .04) ** 2) + (1.2 if .45 < v < .9 else .3))
MX = max(VOL)
CNT = [max(1 if VOL[j] > 0 else 0, int(round(18 * VOL[j] / MX))) for j in range(NB)]
WIDE = [j for j in range(NB) if .28 <= (j + .5) / NB <= .46]
rnd = random.Random(7)
SIDE = [[rnd.random() < .5 for _ in range(20)] for _ in range(NB)]   # True = buyer


def chart_bg(c):
    rr(c, R[0] - 20, R[1] - 20, 950 - R[0] + 40, R[3] - R[1] + 40, 24); c.set_source_rgba(.05, .06, .09, .85); c.fill_preserve()
    c.set_source_rgba(*GOLD, .35); c.set_line_width(2.5); c.stroke()
    c.set_source_rgba(1, 1, 1, .15); c.set_line_width(2); c.move_to(PX - 14, R[1]); c.line_to(PX - 14, R[3]); c.stroke()


def person(c, x, y, col, a, s=1.0):
    c.set_source_rgba(*col, a)
    c.arc(x, y - 4 * s, 3.2 * s, 0, 2 * math.pi); c.fill()
    c.move_to(x - 4 * s, y + 6 * s); c.line_to(x, y); c.line_to(x + 4 * s, y + 6 * s); c.set_line_width(2 * s); c.stroke()


def profile(x, grow=1.0, mode="plain", k=1.0):
    """mode: plain (all grey), sides (buyers green / sellers red in the wide zone), defend (sellers flip green),
    break (wide zone buyers flip red and drop through the thin zone)"""
    c, T = x.c, x.T
    rowh = (R[3] - R[1]) / NB
    for j in range(NB):
        n = int(CNT[j] * clamp(grow * 1.4 - (j % 7) * .05))
        y = Yv((j + .5) / NB)
        for i in range(n):
            px = PX + i * 12.5
            col, a, dy = (0.78, 0.80, 0.86), .85, 0
            if j in WIDE and mode != "plain":
                buyer = SIDE[j][i]
                col = UP if buyer else DN
                if mode == "sides" and not buyer:
                    dy = 1.5 * math.sin(T * 14 + i)          # trapped sellers sweat
                if mode == "defend" and not buyer:
                    col = tuple(DN[q] + (UP[q] - DN[q]) * k for q in range(3))
                if mode == "break" and buyer:
                    col = tuple(UP[q] + (DN[q] - UP[q]) * k for q in range(3))
                    dy = (Yv(.08) - y) * ease(clamp(k * 1.6 - .6 - (i % 5) * .08)); a *= 1 - .45 * clamp(k * 1.6 - .8)
            person(c, px, y + dy, col, a, 1.15)


def b0(x):
    c = x.c; chart_bg(c)
    candles(c, R, DB, clamp(.3 + x.T / 9) * NA / len(DB), 1, (0, 1))
    profile(x, clamp(.25 + x.T / 9))
    q = .5 + .5 * math.sin(x.T * 3)
    for s_, yy in (("WHO", 560), ):
        pass
    pill(c, "?", PX + 120, Yv(.38) - 90, clamp(x.T * 2), GOLD, INK, 44, 18)


def b1(x):
    c = x.c; chart_bg(c)
    kr = clamp(.6 + x.f * .55)
    candles(c, R, DB, kr * NA / len(DB), 1, (0, 1))
    profile(x, kr)
    kv = x.k(x.ws("volume"), .15)
    pill(c, "VOLUME PROFILE", 810, 595, kv, GOLD, INK, 28, 12)
    # a few traders fly from the newest candle to the profile
    n = int(kr * NA)
    if 0 < n < len(DB):
        o, h, l, cl = DB[n - 1]; cw = (R[2] - R[0]) / len(DB); sx = R[0] + (n - .5) * cw
        for i in range(4):
            f = (x.T * 1.5 + i * .25) % 1
            person(c, sx + (PX - sx) * f, Yv(cl) + 20 * math.sin(f * 3 + i), WHITE, 1 - f, 1.2)


def b2(x):
    c = x.c; chart_bg(c); candles(c, R, DB, NA / len(DB), .6, (0, 1)); profile(x)
    kw, kt = x.k(x.ws("Wide"), .15), x.k(x.ws("Thin"), .15)
    for (v0, v1, k, s, col) in ((.29, .45, kw, "WIDE: LOTS OF TRADES", GOLD), (.12, .28, kt, "THIN: ALMOST NOBODY", BLUE)):
        if k <= 0: continue
        c.rectangle(PX - 12, Yv(v1), 260 * eout(k), Yv(v0) - Yv(v1)); c.set_source_rgba(*col, .9); c.set_line_width(3); c.stroke()
        pill(c, s, 380, Yv((v0 + v1) / 2) + (0 if col == GOLD else 30), k, col, INK, 26, 12)


def b3(x):
    c = x.c; chart_bg(c)
    candles(c, R, DB, NA / len(DB), 1, (0, 1)); profile(x, 1, "sides")
    cw = (R[2] - R[0]) / len(DB)
    o, h, l, cl = DB[NA - 1]; px, py = R[0] + (NA - .5) * cw, Yv(cl)
    c.arc(px, py, 12 + 4 * math.sin(x.T * 6), 0, 2 * math.pi); c.set_source_rgba(*GOLD, .8); c.fill()
    kb, ks = x.k(x.ws("Buyers"), .12), x.k(x.ws("Sellers"), .12)
    pill(c, "BUYERS: WINNING", 810, 595, kb, UP, INK, 26, 12)
    pill(c, "SELLERS: STUCK", 330, Yv(.18), ks, DN, WHITE, 28, 12)
    if ks > 0:
        c.set_source_rgba(*DN, .9 * ks); c.set_line_width(3); c.set_dash([8, 8])
        c.move_to(480, Yv(.18)); c.line_to(PX - 20, Yv(.37)); c.stroke(); c.set_dash([])


def b4(x):
    c = x.c; chart_bg(c)
    kr = clamp(.1 + x.f * 1.15)
    candles(c, R, DB, (NA + (len(DB) - NA) * kr) / len(DB), 1, (0, 1))
    kd = x.k(x.ws("defend"), .1); kg = x.k(x.ws("stuck"), .2)
    profile(x, 1, "defend", kg)
    pill(c, "BUYERS DEFEND", 810, 595, kd, UP, INK, 26, 12)
    pill(c, "SELLERS BUY TO GET OUT", 360, Yv(.12), kg, UP, INK, 26, 12)
    kb = x.k(x.ws("bounces"), .15)
    if kb > 0:
        for i in range(3):
            yy = Yv(.45) - 40 * i - 30 * eout(kb)
            c.set_source_rgba(*UP, kb); c.move_to(X(.86) - 22, yy + 18); c.line_to(X(.86), yy - 6); c.line_to(X(.86) + 22, yy + 18); c.set_line_width(6); c.stroke()


def b5(x):
    c = x.c; chart_bg(c)
    kr = clamp(.05 + x.f * 1.3)
    candles(c, R, DK, (NA + (len(DK) - NA) * kr) / len(DK), 1, (0, 1))
    kl = x.k(x.ws("losing"), .2); kn = x.k(x.ws("nobody"), .15)
    profile(x, 1, "break", clamp(kl * .6 + kn * .6))
    pill(c, "IF IT BREAKS BELOW", 330, Yv(.95), x.k(0, .1), DN, WHITE, 28, 12)
    pill(c, "EXIT = SELL", 810, 595, kl, DN, WHITE, 26, 12)
    if kn > 0:
        c.rectangle(PX - 12, Yv(.28), 250, Yv(.12) - Yv(.28)); c.set_source_rgba(.35, .62, 1, .12 + .06 * math.sin(x.T * 8)); c.fill()
        pill(c, "NOBODY TO CATCH IT", 330, Yv(.20), kn, (0.35, 0.62, 1.0), INK, 26, 12)


def b6(x):
    c = x.c; chart_bg(c)
    candles(c, R, DB, 1, .55, (0, 1)); profile(x, 1, "sides")
    kt = x.k(x.ws("tick"), .12); kc = x.k(x.ws("context"), .12)
    pill(c, "SPOT GOLD = TICK VOLUME", 540, 760, kt, GOLD, INK, 30, 14)
    pill(c, "COUNT OF PRICE CHANGES", 540, 840, kt, (0.12, 0.13, 0.18), WHITE, 26, 12, False)
    pill(c, "CONTEXT, NOT A PREDICTION", 540, 1000, kc, WHITE, INK, 30, 14)
    for i in range(6):   # a slow scanning tick counter so the frame keeps moving
        yy = 900 + 8 * math.sin(x.T * 4 + i)
        c.arc(420 + i * 48, yy, 6, 0, 2 * math.pi); c.set_source_rgba(*GOLD, .5 + .5 * clamp(math.sin(x.T * 6 - i))); c.fill()


def b7(x):
    c = x.c; chart_bg(c); candles(c, R, DB, 1, .45, (0, 1)); profile(x, 1, "defend", 1)
    pill(c, "WIDE = A FIGHT   THIN = SPEED", 540, 780, x.k(0, .1), (0.12, 0.13, 0.18), GOLD, 28, 12, False)
    save_box(c, x.k(x.ws("Save"), .1), 960)


EP = {"voice": {"en": "stuck_en"}, "cap": CAP, "hook": {"en": ["DON'T ASK WHERE GOLD GOES", "ASK WHO IS STUCK"]},
      "foot": {"en": "Example chart, not live data. Education only, not financial advice."},
      "tempo": {"en": 1.08}, "gap": 0.24, "icons": False, "music": "m05_ambient_piano.mp3",
      "layout": ["gold"] * 8, "beats": [b0, b1, b2, b3, b4, b5, b6, b7], "alive": True}

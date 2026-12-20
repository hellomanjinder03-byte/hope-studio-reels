"""XAU HINDI: 12 trading words (remake of the structure of @trading_with_gs DeX-j9ovQAf, 65,827 shares / 79,960 likes,
2.7M views: "50 trading terms jo har trader ko pata hone chahiye", a teacher ticking a printed glossary). Same promise
(the words you need to read a chart), same one line meaning per word, cut to 12 beginner words for 45 s. Our own look:
each word gets a live mini chart that draws itself, a 12 step progress bar, no whiteboard."""
import math
from split import text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.hikit import SAFF, TEAL, header, save_end

CAP = {"hi": [
 "Ye 12 trading words nahi pata, to chart padhna mushkil hai. Chalo ek ek karke.",
 "Bull market matlab price lagaataar upar. Bear market matlab lagaataar neeche. Volatility matlab price kitni tezi se hilta hai.",
 "Support woh level jahan se price upar uchhalta hai. Resistance woh jahan se neeche aata hai.",
 "Trend matlab market ki disha. Sideways matlab na upar na neeche, bas ek range mein.",
 "Breakout matlab price ne ek zaroori level toda. Pullback matlab tod ke wapas aaya.",
 "Retest matlab toota hua level dobara chhua. Doji matlab buyer seller barabar, market confuse.",
 "Engulfing matlab ek badi candle ne pichhli candle ko poora dhak liya. Ye ishaara hai ki taaqat badal rahi hai.",
 "Save karo, aur us dost ko share karo jo abhi trading seekh raha hai."]}

PURP = (0.62, 0.45, 1.0)
T = {   # word: (title, meaning, mini chart kind, colour, number)
 "bull": ("BULL MARKET", "PRICE LAGAATAAR UPAR", "bull", UP, 1),
 "bear": ("BEAR MARKET", "LAGAATAAR NEECHE", "bear", DN, 2),
 "vol": ("VOLATILITY", "KITNI TEZI SE HILTA HAI", "vol", GOLD, 3),
 "sup": ("SUPPORT", "YAHAN SE UPAR UCHHAAL", "sup", UP, 4),
 "res": ("RESISTANCE", "YAHAN SE NEECHE", "res", DN, 5),
 "trend": ("TREND", "MARKET KI DISHA", "trend", TEAL, 6),
 "side": ("SIDEWAYS", "NA UPAR NA NEECHE: RANGE", "side", SAFF, 7),
 "bo": ("BREAKOUT", "ZAROORI LEVEL TOOTA", "bo", UP, 8),
 "pb": ("PULLBACK", "TOD KE WAPAS AAYA", "pb", PURP, 9),
 "rt": ("RETEST", "TOOTA LEVEL DOBARA CHHUA", "rt", TEAL, 10),
 "doji": ("DOJI", "BUYER SELLER BARABAR", "doji", GOLD, 11),
 "eng": ("ENGULFING", "BADI CANDLE NE PICHHLI DHAKI", "eng", UP, 12)}

PATHS = {
 "bull": [(0, .15), (.25, .4), (.4, .3), (.65, .65), (.8, .55), (1, .9)],
 "bear": [(0, .85), (.25, .6), (.4, .7), (.65, .35), (.8, .45), (1, .1)],
 "vol": [(0, .5), (.1, .9), (.2, .1), (.3, .85), (.4, .15), (.5, .8), (.6, .2), (.7, .9), (.8, .1), (.9, .8), (1, .4)],
 "sup": [(0, .85), (.3, .25), (.45, .6), (.6, .25), (.8, .7), (1, .5)],
 "res": [(0, .15), (.3, .75), (.45, .4), (.6, .75), (.8, .3), (1, .5)],
 "trend": [(0, .1), (.2, .35), (.3, .25), (.5, .55), (.6, .45), (.8, .75), (.9, .65), (1, .95)],
 "side": [(0, .5), (.15, .7), (.3, .3), (.45, .7), (.6, .3), (.75, .7), (.9, .3), (1, .5)],
 "bo": [(0, .3), (.3, .55), (.45, .4), (.62, .58), (1, .95)],
 "pb": [(0, .2), (.35, .85), (.65, .52), (1, .95)],
 "rt": [(0, .2), (.3, .8), (.52, .5), (1, .92)]}
LEVEL = {"sup": .25, "res": .75, "bo": .6, "pb": .5, "rt": .5}


def mini(c, kind, x0, y0, w, h, k, T_, col):
    """a little chart that draws itself (k 0..1), a dot keeps running along it afterwards"""
    rr(c, x0, y0, w, h, 14); c.set_source_rgba(.03, .04, .07, 1); c.fill()
    X = lambda u: x0 + 14 + (w - 28) * u
    Yv = lambda v: y0 + h - 14 - (h - 28) * v
    if kind in LEVEL:
        c.set_source_rgba(*WHITE, .7); c.set_line_width(3); c.set_dash([8, 6])
        c.move_to(X(0), Yv(LEVEL[kind])); c.line_to(X(1), Yv(LEVEL[kind])); c.stroke(); c.set_dash([])
    if kind == "side":
        c.set_source_rgba(*SAFF, .18); c.rectangle(X(0), Yv(.72), X(1) - X(0), Yv(.28) - Yv(.72)); c.fill()
    if kind in PATHS:
        pts = PATHS[kind]; n = 60; m = int(n * eout(k))
        def at(u):
            for j in range(len(pts) - 1):
                if pts[j][0] <= u <= pts[j + 1][0]:
                    return pts[j][1] + (pts[j + 1][1] - pts[j][1]) * (u - pts[j][0]) / max(1e-6, pts[j + 1][0] - pts[j][0])
            return pts[-1][1]
        c.set_source_rgba(*col, 1); c.set_line_width(6); c.set_line_join(1)
        for i in range(m + 1):
            u = i / n; (c.move_to if i == 0 else c.line_to)(X(u), Yv(at(u)))
        c.stroke()
        if k >= 1:
            u = (T_ * .35) % 1; c.arc(X(u), Yv(at(u)), 9, 0, 2 * math.pi); c.set_source_rgba(*WHITE, 1); c.fill()
        if kind == "rt" and k > .55:
            c.arc(X(.52), Yv(.5), 22 + 3 * math.sin(T_ * 8), 0, 2 * math.pi); c.set_source_rgba(*TEAL, 1); c.set_line_width(4); c.stroke()
    elif kind == "doji":
        cx = x0 + w / 2; s = eout(k); wob = 4 * math.sin(T_ * 6)
        c.set_source_rgba(*GOLD, 1); c.set_line_width(7)
        c.move_to(cx, y0 + h / 2 - 50 * s); c.line_to(cx, y0 + h / 2 + 50 * s); c.stroke()
        c.rectangle(cx - 34, y0 + h / 2 - 4 + wob * .3, 68, 8); c.fill()
    elif kind == "eng":
        bx = x0 + w * .35; s = eout(k)
        c.set_source_rgba(*DN, 1); c.rectangle(bx - 18, y0 + h * .35, 36, h * .25); c.fill()
        gx = x0 + w * .65; hh = (h - 40) * s
        c.set_source_rgba(*UP, 1); c.rectangle(gx - 30, y0 + h - 20 - hh, 60, hh); c.fill()


def tile(x, key, i, k, n_rows=3):
    """row i of the beat: mini chart on the left, word and meaning on the right"""
    if k <= 0: return
    c = x.c; title, mean, kind, col, num = T[key]
    h = {3: 170, 2: 250, 1: 360}[n_rows]; gap = 26
    y = {3: 640, 2: 650, 1: 700}[n_rows] + i * (h + gap)
    mw = 250 if n_rows == 3 else 330; tx = 160 + mw
    dx = 70 * (1 - eout(clamp(k * 1.6)))
    rr(c, 110 + dx, y, 860, h, 22); c.set_source_rgba(.08, .09, .13, .96 * clamp(k * 2)); c.fill_preserve()
    c.set_source_rgba(*col, clamp(k * 2)); c.set_line_width(3); c.stroke()
    mini(c, kind, 130 + dx, y + 18, mw, h - 36, clamp(k * 1.3 - .1), x.T, col)
    text(c, f"{num}/12", 950 + dx, y + 42, 26, col, clamp(k * 2), "anton", "r")
    sz = 54 if n_rows == 3 else 66
    text(c, title, tx + dx, y + h / 2 + 4, sz, WHITE, clamp(k * 2), "anton", "l", maxw=930 - tx)
    text(c, mean, tx + dx, y + h / 2 + 48, 26, MUTED, clamp(k * 2), "bold", "l", maxw=930 - tx)


def progress(x, n):
    """12 step bar under the title: how many words are done"""
    c = x.c
    for i in range(12):
        on = i < n
        rr(c, 150 + i * 66, 545, 54, 14, 7); c.set_source_rgba(*(GOLD if on else (.2, .21, .26)), 1); c.fill()


def b0(x):
    c = x.c
    header(c, "12 TRADING WORDS", clamp(.5 + x.k(0, .1)), x.T)
    keys = list(T)
    for i, key in enumerate(keys):
        k = clamp(.6 + x.f * 3 - i * .12)
        if k <= 0: continue
        col = T[key][3]; cx = 230 + (i % 3) * 310; cy = 680 + (i // 3) * 150
        s = eob(k) * (1 + .04 * math.sin(x.T * 4 + i)); c.save(); c.translate(cx, cy); c.scale(s, s)
        rr(c, -140, -55, 280, 110, 18); c.set_source_rgba(.08, .09, .13, .96); c.fill_preserve(); c.set_source_rgba(*col, 1); c.set_line_width(3); c.stroke()
        text(c, T[key][0], 0, 12, 30, WHITE, 1, "anton", maxw=250); c.restore()


def rows(x, keys, words, done_before):
    ks = []
    for i, (key, w) in enumerate(zip(keys, words)):
        k = x.k(x.ws(w) - .04, .18)
        if i == 0: k = max(k, clamp(.45 + x.k(0, .1)))
        ks.append(k); tile(x, key, i, k, len(keys))
    progress(x, done_before + sum(1 for k in ks if k > .3))


def b1(x): header(x.c, "MARKET KA MOOD", 1, x.T); rows(x, ["bull", "bear", "vol"], ["Bull", "Bear", "Volatility"], 0)
def b2(x): header(x.c, "LEVELS", 1, x.T, TEAL); rows(x, ["sup", "res"], ["Support", "Resistance"], 3)
def b3(x): header(x.c, "DISHA", 1, x.T); rows(x, ["trend", "side"], ["Trend", "Sideways"], 5)
def b4(x): header(x.c, "LEVEL TOOTA", 1, x.T, TEAL); rows(x, ["bo", "pb"], ["Breakout", "Pullback"], 7)
def b5(x): header(x.c, "CHART KE ISHAARE", 1, x.T); rows(x, ["rt", "doji"], ["Retest", "Doji"], 9)
def b6(x): header(x.c, "AAKHRI WORD", 1, x.T, TEAL); rows(x, ["eng"], ["Engulfing"], 11); pill(x.c, "TAAQAT BADAL RAHI HAI", 540, 1220, x.k(x.ws("taaqat") - .05, .1), UP, INK, 32, 14)


def b7(x):
    c = x.c
    header(c, "12 / 12 DONE", clamp(.5 + x.k(0, .1)), x.T, TEAL)
    progress(x, 12)
    save_end(c, clamp(.6 + x.f * 4), 800, "JO ABHI TRADING SEEKH RAHA HAI", x.k(x.ws("seekh") - .05, .12))
    for i in range(6):
        cx = 200 + i * 136; cy = 1180 + 8 * math.sin(x.T * 4 + i)
        c.arc(cx, cy, 22, 0, 2 * math.pi); c.set_source_rgba(*TEAL, 1); c.fill()
        c.set_source_rgba(*INK, 1); c.set_line_width(5); c.move_to(cx - 10, cy); c.line_to(cx - 2, cy + 8); c.line_to(cx + 11, cy - 8); c.stroke()


EP = {"voice": {"hi": "terms_hi"}, "cap": CAP, "icons": False, "tempo": {"hi": 1.06}, "gap": 0.22,
      "hook": {"hi": ["12 TRADING WORDS", "JINKE BINA CHART NAHI PADHOGE"]},
      "foot": {"hi": "Example charts. Sirf education ke liye, financial advice nahi."},
      "glow": {"hi": ((0.95, 0.75, 0.2), (0.16, 0.7, 0.75))},
      "layout": ["gold"] * 8, "beats": [b0, b1, b2, b3, b4, b5, b6, b7], "alive": True}

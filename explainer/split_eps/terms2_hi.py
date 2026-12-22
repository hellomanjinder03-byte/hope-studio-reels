"""XAU HINDI: 12 trading words PART 2 (remake of the structure of @trading_with_gs DeX-j9ovQAf, 65,827 shares / 79,960
likes, 2.7M views: "50 trading terms jo har trader ko pata hone chahiye"). Part 1 (terms_hi, 20 Dec) is xauhi's best
post on shares and saves, so this is the next 12 words from the same glossary: long, short, stop loss, take profit,
leverage, margin, margin call, slippage, wick, higher high, volume, FOMO. Same promise and one line meaning per word,
each word with its own live mini chart, 12 step progress bar."""
import math
from split import text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.hikit import SAFF, TEAL, header, save_end

CAP = {"hi": [
 "Ye 12 trading words nahi pata, to chart par paisa jaayega. Part 2, chalo.",
 "Long matlab buy, price upar gaya to faayda. Short matlab pehle sell, price neeche gaya to faayda.",
 "Stop loss matlab automatic exit, nuksaan wahin ruk jaata hai. Take profit matlab target par automatic exit.",
 "Leverage matlab thode paise se bada trade. Margin woh paisa jo broker trade ke liye rok leta hai.",
 "Margin call matlab paisa kam pada, broker trade band kar dega. Slippage matlab click ek price par, trade doosre par.",
 "Wick matlab candle ki patli line, price wahan tak gaya aur wapas aaya. Higher high matlab har naya top pichhle se upar.",
 "Volume matlab kitna trade hua. FOMO matlab chhoot jaane ka darr, jo top par buy karwata hai.",
 "Save karo, aur us dost ko share karo jo bina stop loss ke trade karta hai."]}

PURP = (0.62, 0.45, 1.0)
T = {   # word: (title, meaning, mini chart kind, colour, number)
 "long": ("LONG", "BUY: PRICE UPAR = FAAYDA", "long", UP, 1),
 "short": ("SHORT", "PEHLE SELL: NEECHE = FAAYDA", "short", DN, 2),
 "sl": ("STOP LOSS", "AUTOMATIC EXIT, NUKSAAN RUKA", "sl", DN, 3),
 "tp": ("TAKE PROFIT", "TARGET PAR AUTOMATIC EXIT", "tp", UP, 4),
 "lev": ("LEVERAGE", "THODE PAISE SE BADA TRADE", "lev", GOLD, 5),
 "mar": ("MARGIN", "BROKER NE PAISA ROKA", "mar", TEAL, 6),
 "mc": ("MARGIN CALL", "PAISA KAM, TRADE BAND", "mc", DN, 7),
 "slip": ("SLIPPAGE", "CLICK EK PRICE, FILL DOOSRA", "slip", PURP, 8),
 "wick": ("WICK", "GAYA AUR WAPAS AAYA", "wick", GOLD, 9),
 "hh": ("HIGHER HIGH", "HAR TOP PICHHLE SE UPAR", "hh", UP, 10),
 "vol": ("VOLUME", "KITNA TRADE HUA", "vol", TEAL, 11),
 "fomo": ("FOMO", "CHHOOT JAANE KA DARR", "fomo", SAFF, 12)}

PATHS = {
 "long": [(0, .15), (.3, .4), (.45, .32), (.7, .65), (.82, .58), (1, .88)],
 "short": [(0, .85), (.3, .6), (.45, .68), (.7, .35), (.82, .42), (1, .12)],
 "sl": [(0, .6), (.25, .75), (.6, .3), (1, .3)],
 "tp": [(0, .25), (.3, .4), (.45, .35), (1, .78)],
 "slip": [(0, .3), (.4, .35), (.5, .75), (1, .8)],
 "hh": [(0, .1), (.15, .4), (.25, .28), (.45, .6), (.55, .48), (.75, .8), (.85, .68), (1, .92)],
 "fomo": [(0, .15), (.45, .3), (.65, .9), (.72, .92), (1, .35)]}
LEVEL = {"sl": .3, "tp": .78, "slip": .35}


def mini(c, kind, x0, y0, w, h, k, T_, col):
    """a little chart that draws itself (k 0..1), a dot keeps running along it afterwards"""
    rr(c, x0, y0, w, h, 14); c.set_source_rgba(.03, .04, .07, 1); c.fill()
    X = lambda u: x0 + 14 + (w - 28) * u
    Yv = lambda v: y0 + h - 14 - (h - 28) * v
    if kind in LEVEL:
        lc = {"sl": DN, "tp": UP, "slip": WHITE}[kind]
        c.set_source_rgba(*lc, .8); c.set_line_width(3); c.set_dash([8, 6])
        c.move_to(X(0), Yv(LEVEL[kind])); c.line_to(X(1), Yv(LEVEL[kind])); c.stroke(); c.set_dash([])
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
        stop = {"sl": .6, "tp": .9}.get(kind)
        if k >= 1 and stop is None:
            u = (T_ * .35) % 1; c.arc(X(u), Yv(at(u)), 9, 0, 2 * math.pi); c.set_source_rgba(*WHITE, 1); c.fill()
        if kind in ("long", "short") and k > .05:   # entry dot with BUY or SELL tag at the start
            c.arc(X(0), Yv(at(0)), 11, 0, 2 * math.pi); c.set_source_rgba(*WHITE, 1); c.fill()
            text(c, "BUY" if kind == "long" else "SELL", X(.12), Yv(at(0)) + (-16 if kind == "short" else 34), 20, col, 1, "anton")
        if stop and k > .8:   # exit stamp where the level is hit
            s = eob(clamp((k - .8) * 5)) * (1 + .08 * math.sin(T_ * 8))
            c.arc(X(stop), Yv(LEVEL[kind]), 18 * s, 0, 2 * math.pi); c.set_source_rgba(*(DN if kind == "sl" else UP), 1); c.fill()
            text(c, "EXIT", X(stop), Yv(LEVEL[kind]) + (40 if kind == "sl" else -26), 20, WHITE, 1, "anton")
        if kind == "slip" and k > .55:   # clicked at the dashed price, filled higher
            yy = Yv(.35) + (Yv(.75) - Yv(.35)) * eout(clamp((k - .55) * 3))
            c.set_source_rgba(*PURP, 1); c.set_line_width(4); c.move_to(X(.5), Yv(.35)); c.line_to(X(.5), yy); c.stroke()
            c.arc(X(.5), yy, 9, 0, 2 * math.pi); c.fill()
            text(c, "CLICK", X(.28), Yv(.35) + 30, 18, WHITE, 1, "anton"); text(c, "FILL", X(.72), Yv(.75) - 14, 18, PURP, 1, "anton")
        if kind == "hh" and k > .4:
            for j, u in enumerate((.15, .45, .75)):
                if k > .35 + j * .2:
                    text(c, "HH", X(u), Yv(at(u)) - 16, 18, WHITE, 1, "anton")
        if kind == "fomo" and k > .66:
            c.arc(X(.68), Yv(.91), 12 + 3 * math.sin(T_ * 9), 0, 2 * math.pi); c.set_source_rgba(*DN, 1); c.fill()
            text(c, "BUY!", X(.5), Yv(.91) + 6, 20, DN, 1, "anton")
    elif kind == "lev":   # a small coin on one side lifts a big bar on the other
        s = eout(k); cx = x0 + w * .28; cy = y0 + h * .7
        c.arc(cx, cy, 18, 0, 2 * math.pi); c.set_source_rgba(*GOLD, 1); c.fill()
        hh_ = (h - 50) * s * (0.9 + .1 * math.sin(T_ * 4))
        c.set_source_rgba(*GOLD, .9); c.rectangle(x0 + w * .55, y0 + h - 14 - hh_, w * .3, hh_); c.fill()
        text(c, "1 : 100", x0 + w * .5, y0 + 32, 22, WHITE, s, "anton")
    elif kind == "mar":   # a stack of coins with a lock on it
        s = eout(k)
        for j in range(int(5 * s) + 1):
            rr(c, x0 + w * .3, y0 + h - 30 - j * 16, w * .4, 12, 6); c.set_source_rgba(*TEAL, 1); c.fill()
        lx, ly = x0 + w * .5, y0 + h * .3 + 3 * math.sin(T_ * 5)
        rr(c, lx - 20, ly, 40, 30, 6); c.set_source_rgba(*WHITE, s); c.fill()
        c.set_line_width(5); c.arc(lx, ly, 13, math.pi, 2 * math.pi); c.stroke()
    elif kind == "mc":   # account bar drains to red, alert blinks
        s = eout(k); full = w - 60; left = full * (1 - .85 * s)
        rr(c, x0 + 30, y0 + h / 2 - 18, full, 36, 10); c.set_source_rgba(.2, .2, .25, 1); c.fill()
        rr(c, x0 + 30, y0 + h / 2 - 18, left, 36, 10); c.set_source_rgba(*(DN if s > .6 else UP), 1); c.fill()
        if s > .6 and math.sin(T_ * 10) > -.3:
            text(c, "!", x0 + w * .5, y0 + 46, 40, DN, 1, "anton")
    elif kind == "wick":
        cx = x0 + w / 2; s = eout(k); m = y0 + h * .62
        c.set_source_rgba(*GOLD, 1); c.set_line_width(7)
        c.move_to(cx, m); c.line_to(cx, m - (h * .5) * s); c.stroke()
        c.set_source_rgba(*UP, 1); c.rectangle(cx - 24, m, 48, h * .22); c.fill()
        if k >= 1:
            yy = m - (h * .5) * (.5 + .5 * math.sin(T_ * 3)); c.arc(cx, yy, 9, 0, 2 * math.pi); c.set_source_rgba(*WHITE, 1); c.fill()
    elif kind == "vol":   # volume bars growing, one big spike
        s = eout(k)
        for j in range(8):
            hv = (.25 + .2 * math.sin(j * 1.3 + 1) ** 2 + (.5 if j == 5 else 0)) * (h - 40) * s * (1 + .06 * math.sin(T_ * 5 + j))
            c.set_source_rgba(*(TEAL if j != 5 else GOLD), 1); c.rectangle(x0 + 20 + j * (w - 40) / 8, y0 + h - 14 - hv, (w - 40) / 8 * .7, hv); c.fill()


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


def b1(x): header(x.c, "BUY YA SELL", 1, x.T); rows(x, ["long", "short"], ["Long", "Short"], 0)
def b2(x): header(x.c, "AUTOMATIC EXIT", 1, x.T, TEAL); rows(x, ["sl", "tp"], ["Stop", "Take"], 2)
def b3(x): header(x.c, "BROKER KA PAISA", 1, x.T); rows(x, ["lev", "mar"], ["Leverage", "Margin"], 4)
def b4(x): header(x.c, "KHATRE KE WORDS", 1, x.T, TEAL); rows(x, ["mc", "slip"], ["Margin", "Slippage"], 6)
def b5(x): header(x.c, "CHART KE ISHAARE", 1, x.T); rows(x, ["wick", "hh"], ["Wick", "Higher"], 8)
def b6(x): header(x.c, "AAKHRI DO", 1, x.T, TEAL); rows(x, ["vol", "fomo"], ["Volume", "FOMO"], 10)


def b7(x):
    c = x.c
    header(c, "12 / 12 DONE", clamp(.5 + x.k(0, .1)), x.T, TEAL)
    progress(x, 12)
    save_end(c, clamp(.6 + x.f * 4), 800, "JO BINA STOP LOSS TRADE KARTA HAI", x.k(x.ws("bina") - .05, .12))
    for i in range(6):
        cx = 200 + i * 136; cy = 1180 + 8 * math.sin(x.T * 4 + i)
        c.arc(cx, cy, 22, 0, 2 * math.pi); c.set_source_rgba(*TEAL, 1); c.fill()
        c.set_source_rgba(*INK, 1); c.set_line_width(5); c.move_to(cx - 10, cy); c.line_to(cx - 2, cy + 8); c.line_to(cx + 11, cy - 8); c.stroke()


EP = {"voice": {"hi": "terms2_hi"}, "cap": CAP, "icons": False, "tempo": {"hi": 1.1}, "gap": 0.18,
      "hook": {"hi": ["12 AUR TRADING WORDS: PART 2", "INKE BINA PAISA JAAYEGA"]}, "music": "m07_indian_fusion.mp3",
      "foot": {"hi": "Example charts. Sirf education ke liye, financial advice nahi."},
      "glow": {"hi": ((0.95, 0.75, 0.2), (0.16, 0.7, 0.75))},
      "layout": ["gold"] * 8, "beats": [b0, b1, b2, b3, b4, b5, b6, b7], "alive": True}

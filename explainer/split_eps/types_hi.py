"""XAU HINDI: trader ke 4 type (remake of the structure of @tradewith_gopal DhC2m6aOi09, 8,516 shares / 40,782 likes,
487K views): 4 traders, same trade, same $100 -> the formula: how long you hold -> each one's time -> small move big lot,
big move small lot -> cricket: T20, ODI, Test, series -> the honest part: fast money = fast loss -> choose by your life,
one type, stop loss always -> save + share. Our own look: 4 racing lanes, cards, no 3D city."""
import math
from split import text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.hikit import SAFF, TEAL, header, row, save_end, bar_gold

CAP = {"hi": [
 "Chaar trader, same gold trade, same 100 dollar profit. Phir bhi chaaron alag type ke.",
 "Type ka formula simple hai: tum trade kitni der hold karte ho.",
 "Pehla 2 minute mein 100 dollar. Doosra shaam tak. Teesra ek hafte mein. Chautha 2 mahine mein.",
 "Chhota move, bada lot. Bada move, chhota lot. Lot matlab tumhari trade ka size.",
 "Scalper minutes ka T20, intraday ek din ka ODI, swing kuch din ka test match, positional mahino ki series.",
 "Sach baat: naye log scalping se shuru karte hain. Jitna fast paisa, utna fast loss.",
 "Type apni life se chuno. Job hai to swing ya positional. Aur stop loss har trade mein.",
 "Save karo, aur us dost ko share karo jo har minute chart dekhta hai."]}

COLS = (SAFF, TEAL, (0.62, 0.45, 1.0), (1.0, 0.42, 0.62))
NAMES = ("SCALPER", "INTRADAY", "SWING", "POSITIONAL")
TIMES = ("2 MIN", "SHAAM TAK", "1 HAFTA", "2 MAHINE")
LY = (690, 820, 950, 1080)


def token(c, x, y, i, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.arc(0, 0, 34, 0, 2 * math.pi); c.set_source_rgba(*COLS[i], a); c.fill()
    text(c, str(i + 1), 0, 16, 44, INK, a, "anton"); c.restore()


def lanes(x, prog, labels=None, kl=None, dollar=True):
    """prog[i] 0..1 how far each trader has run; labels shown with kl[i]"""
    c = x.c
    for i, y in enumerate(LY):
        rr(c, 120, y - 8, 640, 16, 8); c.set_source_rgba(1, 1, 1, .08); c.fill()
        p = clamp(prog[i])
        rr(c, 120, y - 8, 640 * eout(p), 16, 8); c.set_source_rgba(*COLS[i], .85); c.fill()
        token(c, 120 + 640 * eout(p), y, i, 1 + .06 * math.sin(x.T * 8 + i))
        if dollar and p >= 1:
            pill(c, "+$100", 862, y + 12, clamp((p - 1) * 6 + 1), UP, INK, 24, 10, False)
        if labels and kl and kl[i] > 0:
            text(c, labels[i], 150, y - 30, 26, COLS[i], kl[i], "bold", "l")


def b0(x):
    c = x.c
    header(c, "SAME GOLD TRADE", clamp(.5 + x.k(0, .1)), x.T)
    sp = (5, 2.2, 1.4, 1.05)
    lanes(x, [clamp(.25 + x.f * s) for s in sp])
    pill(c, "PHIR BHI ALAG TYPE", 540, 1215, x.k(x.ws("alag"), .1), SAFF, INK, 32, 16)


def b1(x):
    c = x.c
    header(c, "TYPE = HOLD TIME", 1, x.T, TEAL)
    cx, cy, R = 540, 900, 190
    c.set_source_rgba(1, 1, 1, .9); c.set_line_width(10); c.arc(cx, cy, R, 0, 2 * math.pi); c.stroke()
    for i in range(12):
        a = i * math.pi / 6; c.set_line_width(6)
        c.move_to(cx + (R - 30) * math.cos(a), cy + (R - 30) * math.sin(a)); c.line_to(cx + (R - 12) * math.cos(a), cy + (R - 12) * math.sin(a)); c.stroke()
    a = -math.pi / 2 + x.T * 3.2
    c.set_source_rgba(*SAFF, 1); c.set_line_width(12); c.move_to(cx, cy); c.line_to(cx + (R - 50) * math.cos(a), cy + (R - 50) * math.sin(a)); c.stroke()
    c.set_source_rgba(*WHITE, 1); c.set_line_width(14); c.move_to(cx, cy); c.line_to(cx + 90 * math.cos(a / 12 - 1), cy + 90 * math.sin(a / 12 - 1)); c.stroke()
    for i in range(4):
        ang = x.T * .8 + i * math.pi / 2
        token(c, cx + (R + 90) * math.cos(ang), cy + (R + 90) * math.sin(ang) * .75, i, .9, clamp(.4 + x.k(i * .08, .1)))
    pill(c, "KITNI DER HOLD?", 540, 1230, x.k(x.ws("hold") - .05, .1), SAFF, INK, 34, 16)


def b2(x):
    c = x.c
    header(c, "SAME $100, ALAG TIME", 1, x.T)
    ks = [x.k(x.ws(w) - .02, .12) for w in ("Pehla", "Doosra", "Teesra", "Chautha")]
    dur = (.05, .1, .12, .12)
    prog = [clamp((x.f - (x.ws(w) - .02)) / d) if k > 0 else 0 for w, k, d in zip(("Pehla", "Doosra", "Teesra", "Chautha"), ks, dur)]
    lanes(x, [max(.04, p) for p in prog], TIMES, ks)


def b3(x):
    c = x.c
    header(c, "LOT = TRADE KA SIZE", clamp(.4 + x.k(x.ws("Lot") - .1, .1)), x.T, TEAL)
    for j, (wm, wl, mv, lot, col) in enumerate((("Chhota", "bada", .25, 1.0, SAFF), ("Bada", "chhota", 1.0, .3, (0.62, 0.45, 1.0)))):
        xx = 310 + 460 * j
        km = x.k(x.ws(wm, 1) - .02, .2) if j else clamp(.4 + x.k(0, .2))
        kl = x.k(x.ws(wl, j) - .02, .15)
        h = 330 * mv * eout(km)
        c.set_source_rgba(*UP, 1); c.set_line_width(12); c.move_to(xx - 90, 1000); c.line_to(xx - 90, 1000 - h); c.stroke()
        c.move_to(xx - 115, 1000 - h + 25); c.line_to(xx - 90, 1000 - h); c.line_to(xx - 65, 1000 - h + 25); c.stroke()
        text(c, "CHHOTA MOVE" if j == 0 else "BADA MOVE", xx - 90, 1060, 26, WHITE, max(km, .3), "bold")
        sz = 60 + 150 * lot * eout(kl) + 4 * math.sin(x.T * 5)
        if kl > 0:
            rr(c, xx + 60 - sz / 2, 990 - sz, sz, sz, 14); c.set_source_rgba(*col, .95); c.fill()
            text(c, "BADA LOT" if j == 0 else "CHHOTA LOT", xx + 60, 1110, 26, col, kl, "bold")
    pill(c, "PROFIT SAME: $100", 540, 1200, x.k(.75, .1), UP, INK, 30, 14)


def b4(x):
    c = x.c
    header(c, "CRICKET SE SAMJHO", 1, x.T)
    fm = ("T20", "ODI", "TEST", "SERIES"); tm = ("MINUTES", "1 DIN", "KUCH DIN", "MAHINE")
    keys = ("Scalper", "intraday", "swing", "positional")
    for i in range(4):
        k = max(x.k(x.ws(keys[i]) - .02, .1), clamp(.5 + x.k(0, .1)) if i == 0 else 0)
        if k <= 0: continue
        y = 680 + i * 140; dx = 80 * (1 - eout(k))
        rr(c, 120 + dx, y - 55, 840, 110, 20); c.set_source_rgba(.08, .09, .13, .96 * k); c.fill_preserve()
        c.set_source_rgba(*COLS[i], k); c.set_line_width(3); c.stroke()
        token(c, 180 + dx, y, i, .9, k)
        text(c, NAMES[i], 240 + dx, y + 16, 40, WHITE, k, "anton", "l")
        text(c, "=", 560 + dx, y + 16, 40, MUTED, k, "anton")
        text(c, fm[i], 600 + dx, y + 2, 46, COLS[i], k, "anton", "l")
        text(c, tm[i], 600 + dx, y + 38, 22, MUTED, k, "bold", "l")
        bx = 880 + dx; by = y - 10 + 18 * abs(math.sin(x.T * 5 + i))   # a bouncing cricket ball
        c.arc(bx, by, 16, 0, 2 * math.pi); c.set_source_rgba(.85, .15, .15, k); c.fill()


def b5(x):
    c = x.c
    header(c, "SACH BAAT", 1, x.T, DN)
    cx, cy, R = 540, 960, 200; kn = clamp(.4 + x.k(0, .3))
    c.set_line_width(26)
    for j, col in enumerate(((.2, .6, .4), SAFF, DN)):
        c.set_source_rgba(*col, kn); c.arc(cx, cy, R, math.pi + j * math.pi / 3, math.pi + (j + 1) * math.pi / 3); c.stroke()
    v = clamp(.2 + .75 * eout(x.k(x.ws("scalping") - .05, .3))) + .02 * math.sin(x.T * 25)
    a = math.pi + math.pi * v
    c.set_source_rgba(*WHITE, 1); c.set_line_width(9); c.move_to(cx, cy); c.line_to(cx + (R - 20) * math.cos(a), cy + (R - 20) * math.sin(a)); c.stroke()
    text(c, "SCALPING", cx, cy + 60, 40, WHITE, kn, "anton")
    pill(c, "FAST PAISA", 320, 1180, x.k(x.ws("paisa") - .03, .1), UP, INK, 32, 14)
    pill(c, "= FAST LOSS", 740, 1180, x.k(x.ws("loss") - .03, .1), DN, WHITE, 32, 14)


def b6(x):
    c = x.c
    header(c, "APNA TYPE KAISE CHUNO", 1, x.T, TEAL)
    items = (("LIFE SE CHUNO", "Dusron ki screen dekh ke nahi", "Type", "Job"),
             ("JOB HAI? SWING YA POSITIONAL", "Din bhar chart nahi dekh sakte", "Job", "stop"),
             ("STOP LOSS HAR TRADE MEIN", "Type koi bhi ho", "stop", "trade"))
    for i, (s, sub, w, nxt) in enumerate(items):
        k = max(clamp(.5 + x.k(0, .1)) * (.6 if i else 1), x.k(x.ws(w) - .02, .1)) if i == 0 else max(x.k(.02 + i * .04, .1) * .6, x.k(x.ws(w) - .02, .1))
        row(c, i, s, sub, k, x.k(x.ws(nxt) + .02, .1), 720, 150)


def b7(x):
    c = x.c
    header(c, "SAVE KARO", clamp(.5 + x.k(0, .1)), x.T, TEAL)
    for i in range(4):
        token(c, 330 + 140 * i, 1180 + 10 * math.sin(x.T * 4 + i), i, .8)
    save_end(c, clamp(.6 + x.f * 4), 800, "JO HAR MINUTE CHART DEKHTA HAI", x.k(x.ws("har") - .05, .12))


EP = {"voice": {"hi": "types_hi"}, "cap": CAP, "icons": False, "tempo": {"hi": 1.06}, "gap": 0.25,
      "hook": {"hi": ["4 TRADER, SAME $100", "PHIR BHI ALAG TYPE"]},
      "foot": {"hi": "Example numbers. Sirf education ke liye, financial advice nahi."},
      "glow": {"hi": ((0.16, 0.7, 0.75), (0.62, 0.3, 0.95))},
      "layout": ["gold"] * 8, "beats": [b0, b1, b2, b3, b4, b5, b6, b7], "alive": True}

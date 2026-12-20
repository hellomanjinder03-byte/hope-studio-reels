"""XAU HINDI: trading kya hai, zero se (remake of the structure of @tradewith_gopal DhARLKFBnQm, 64,239 shares /
210,015 likes, 4.1M views): the formula buy + sell -> buy low sell high with toy numbers -> the 4 kinds of market ->
price lives on a chart made of candles, green up red down -> open high low close -> the honest part: get rich quick
is the danger, trading is a skill -> learn, demo, only money you can lose -> save + share. Our own look: cards and
one live candle, no 3D street."""
import math
from split import series, candles, text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.hikit import SAFF, TEAL, header, row, save_end, bar_gold
from split_eps.kit import hero, Y

CAP = {"hi": [
 "Trading ka poora formula sirf do shabd hai: buy aur sell.",
 "Sasta kharido, mehnga becho. 100 pe kharida, 110 pe becha, beech ke 10 tumhara profit.",
 "Market chaar type ke: equity yaani company ke shares, F and O yaani contracts, commodity jaise gold, aur crypto.",
 "Price chart pe dikhta hai, chart candles se banta hai. Green candle matlab upar, red matlab neeche.",
 "Har candle chaar cheezein batati hai: open, high, low aur close.",
 "Sach baat: market khatarnaak nahi. Jaldi ameer banne ki soch khatarnaak hai. Trading gambling nahi, skill hai.",
 "Pehle seekho, phir demo pe, yaani nakli paise se, practice. Real paisa utna hi, jiska loss neend na udaaye.",
 "Save karo, aur us dost ko share karo jo trading shuru karna chahta hai."]}

PURP = (0.62, 0.45, 1.0)


def block(c, s, x, y, k, col, fg=INK, w=300, h=170, size=90):
    if k <= 0: return
    sc = eob(k); c.save(); c.translate(x, y); c.scale(sc, sc)
    rr(c, -w / 2, -h / 2, w, h, 26); c.set_source_rgba(*col, 1); c.fill()
    text(c, s, 0, size * .36, size, fg, 1, "anton"); c.restore()


def coin(c, x, y, s=1.0, T=0):
    w = abs(math.cos(T * 4)) * .7 + .3
    c.save(); c.translate(x, y); c.scale(s * w, s)
    c.arc(0, 0, 34, 0, 2 * math.pi); c.set_source_rgba(*GOLD, 1); c.fill()
    c.arc(0, 0, 24, 0, 2 * math.pi); c.set_source_rgba(.8, .55, .1, 1); c.set_line_width(4); c.stroke(); c.restore()


def b0(x):
    c = x.c
    header(c, "DAY 1: ZERO SE", clamp(.5 + x.k(0, .1)), x.T, TEAL)
    block(c, "BUY", 290, 880, clamp(.5 + x.k(0, .1)), UP)
    text(c, "+", 540, 915, 110, WHITE, clamp(.4 + x.k(.05, .1)), "anton")
    block(c, "SELL", 790, 880, max(clamp(.3 + x.k(.05, .1)), x.k(x.ws("sell") - .03, .1)), DN, WHITE)
    coin(c, 540, 1110 - 60 * abs(math.sin(x.T * 4)), 1.0, x.T)


def b1(x):
    c = x.c
    header(c, "SASTA KHARIDO, MEHNGA BECHO", 1, x.T, TEAL)
    xa, ya, xb, yb = 200, 1130, 860, 700
    kb = clamp(.4 + x.k(0, .1)); km = x.k(x.ws("110") - .05, .3)
    c.set_source_rgba(1, 1, 1, .25); c.set_line_width(5); c.set_dash([10, 8]); c.move_to(xa, ya); c.line_to(xb, yb); c.stroke(); c.set_dash([])
    block(c, "BUY 100", xa + 40, ya + 20, max(kb, x.k(x.ws("100") - .03, .1)), UP, INK, 250, 90, 46)
    block(c, "SELL 110", xb - 90, yb - 150, x.k(x.ws("110") - .03, .1), DN, WHITE, 270, 90, 46)
    p = clamp(.08 + km)
    coin(c, xa + (xb - xa) * eout(p), ya - 70 + (yb - ya) * eout(p), .9, x.T)
    kp = x.k(x.ws("profit") - .25, .15)
    if kp > 0:
        c.set_source_rgba(*GOLD, kp); c.set_line_width(5); bx = 920
        c.move_to(bx - 20, ya); c.line_to(bx, ya); c.line_to(bx, yb); c.line_to(bx - 20, yb); c.stroke()
        pill(c, f"+{10 * eout(kp):.0f} PROFIT", 760, 930, kp, GOLD, INK, 34, 16)


def b2(x):
    c = x.c
    header(c, "4 TYPE KE MARKET", 1, x.T)
    cards = (("equity", "EQUITY", "COMPANY KE SHARES", TEAL), ("F", "F AND O", "CONTRACTS", PURP),
             ("commodity", "COMMODITY", "GOLD, SILVER, OIL", GOLD), ("crypto", "CRYPTO", "BITCOIN JAISE", SAFF))
    for i, (w, t, s, col) in enumerate(cards):
        k = max(x.k(x.ws(w) - .03, .1), clamp(.5 + x.k(0, .1)) * .5 if i == 0 else 0)
        if k <= 0: continue
        cx = 315 + 450 * (i % 2); cy = 760 + 250 * (i // 2)
        c.save(); c.translate(cx, cy + 4 * math.sin(x.T * 3 + i)); c.scale(eob(k), eob(k))
        rr(c, -205, -105, 410, 210, 24); c.set_source_rgba(.08, .09, .13, .97); c.fill_preserve(); c.set_source_rgba(*col, 1); c.set_line_width(4); c.stroke()
        text(c, t, 0, -8, 52, col, 1, "anton"); text(c, s, 0, 46, 24, WHITE, 1, "bold")
        if i == 2: bar_gold(c, 140, -70, .5)
        c.restore()


def b3(x):
    c = x.c; r = (110, 640, 930, 1180)
    header(c, "CHART = CANDLES", 1, x.T, TEAL)
    data = series([(0, .3), (.3, .55), (.5, .45), (.8, .75), (1, .6)], 22, 77, .03)
    candles(c, r, data, clamp(.25 + x.f * 1.2), 1.0)
    pill(c, "GREEN = UPAR", 300, 1240, x.k(x.ws("Green") - .03, .1), UP, INK, 32, 14)
    pill(c, "RED = NEECHE", 780, 1240, x.k(x.ws("red") - .03, .1), DN, WHITE, 32, 14)


def b4(x):
    c = x.c; r = (200, 640, 880, 1220)
    header(c, "EK CANDLE, 4 BAATEIN", 1, x.T)
    kc = clamp(.4 + x.k(0, .3))
    hero(c, r, 520, .25, .92, .08, .75, kc, 170, glow=.4 + .2 * math.sin(x.T * 3))
    for w, lab, v, col in (("open", "OPEN", .25, WHITE), ("high", "HIGH", .92, UP), ("low", "LOW", .08, DN), ("close", "CLOSE", .75, GOLD)):
        k = x.k(x.ws(w) - .03, .1)
        if k <= 0: continue
        y = Y(r, v); c.set_source_rgba(*col, k); c.set_line_width(4)
        c.move_to(620, y); c.line_to(620 + 120 * eout(k), y); c.stroke()
        pill(c, lab, 820, y + 12, k, col, INK if col != DN else WHITE, 30, 14)


def b5(x):
    c = x.c
    header(c, "SACH BAAT", 1, x.T, DN)
    kl = clamp(.4 + x.k(0, .1)); kx = x.k(x.ws("khatarnaak", 1) - .03, .12)
    c.save(); c.translate(300, 880); c.rotate(.04 * math.sin(x.T * 10) * (1 - kx)); c.scale(eob(kl), eob(kl))
    rr(c, -180, -150, 360, 300, 26); c.set_source_rgba(.3, .1, .35, 1); c.fill()
    for i in range(3):
        rr(c, -140 + i * 95, -70, 85, 110, 12); c.set_source_rgba(.95, .95, .95, 1); c.fill()
        text(c, "7", -97 + i * 95, 22, 80, DN, 1, "anton")
    text(c, "JALDI AMEER", 0, 110, 34, GOLD, 1, "anton"); c.restore()
    if kx > 0:
        c.set_source_rgba(*DN, 1); c.set_line_width(18)
        c.move_to(150, 730); c.line_to(150 + 300 * eout(kx), 730 + 300 * eout(kx)); c.move_to(450, 730); c.line_to(450 - 300 * eout(kx), 730 + 300 * eout(kx)); c.stroke()
    ks = x.k(x.ws("skill") - .05, .12)
    block(c, "SKILL", 790, 880, ks, UP, INK, 300, 170, 80)
    if ks > 0:
        text(c, "TRADING =", 790, 760, 34, WHITE, ks, "anton")
    pill(c, "GAMBLING NAHI", 540, 1180, x.k(x.ws("gambling") - .03, .1), DN, WHITE, 32, 14)


def b6(x):
    c = x.c
    header(c, "SHURUAAT AISE KARO", 1, x.T, TEAL)
    items = (("PEHLE SEEKHO", "Concepts chart pe mark karo", "Pehle", "demo"),
             ("DEMO PE PRACTICE", "Nakli paise se, bina risk", "demo", "Real"),
             ("REAL PAISA UTNA HI", "Jiska loss neend na udaaye", "Real", "udaaye"))
    for i, (s, sub, w, nxt) in enumerate(items):
        k = max(clamp(.5 + x.k(0, .1)), x.k(x.ws(w) - .02, .1)) if i == 0 else max(x.k(.02 + i * .04, .1) * .6, x.k(x.ws(w) - .02, .1))
        row(c, i, s, sub, k, x.k(x.ws(nxt) - .02, .1), 720, 150)


def b7(x):
    c = x.c
    header(c, "SAVE KARO", clamp(.5 + x.k(0, .1)), x.T, TEAL)
    coin(c, 540, 1180 - 30 * abs(math.sin(x.T * 4)), .9, x.T)
    save_end(c, clamp(.6 + x.f * 4), 800, "JO TRADING SHURU KARNA CHAHTA HAI", x.k(x.ws("trading") - .05, .12))


EP = {"voice": {"hi": "whatis_hi"}, "cap": CAP, "icons": False, "tempo": {"hi": 1.09}, "gap": 0.2,
      "hook": {"hi": ["TRADING KA FORMULA", "BUY + SELL"]},
      "foot": {"hi": "Example numbers. Sirf education ke liye, financial advice nahi."},
      "glow": {"hi": ((0.2, 0.8, 0.55), (1.0, 0.56, 0.16))},
      "layout": ["gold"] * 8, "beats": [b0, b1, b2, b3, b4, b5, b6, b7], "alive": True}

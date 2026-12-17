"""Gold vs DXY (remake of @trading.playbook.official Dfme1S_A4j8, owner queued 17 Dec 15:11). Same structure:
one technique, DXY explained, inverse relation, check 1 (DXY breaks its last low = confirmation for a gold buy),
check 2 (DXY jumps but gold barely falls = gold absorbing pressure, then a strong move when the dollar pulls back),
save + check DXY first."""
import split as S
from split import series, candles, circle, arrow, text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK

CAP = {
 "en": ["One check makes gold's direction much easier to read.",
        "First, look at the DXY. That's the US dollar index: how strong the dollar is against other big currencies.",
        "Gold and the DXY usually move in opposite directions. Dollar up, gold down. Dollar down, gold up.",
        "Now two things to watch. One: before you buy gold, check if the DXY just broke below its last low, a new lower low. If yes, that's a strong confirmation for your gold buy.",
        "Two: the DXY jumps hard, but gold barely moves. That means gold is absorbing the pressure.",
        "So when the dollar pulls back even a little, gold can make a strong move up.",
        "Save this, and check the DXY before your next gold trade."],
 "hi": ["Ek cheez samajh gaye, toh gold ki direction padhna bahut aasaan ho jaayega.",
        "Sabse pehle DXY dekho, yaani US dollar index: baaki badi currencies ke muqable dollar kitna strong hai.",
        "Gold aur DXY aksar ulta chalte hain. Dollar upar, toh gold neeche. Dollar neeche, toh gold upar.",
        "Ab do baatein. Pehli: gold buy karne se pehle dekho, kya DXY ne apna pichhla low todkar naya lower low banaya? Agar haan, toh ye gold buy ke liye strong confirmation hai.",
        "Doosri: DXY zor se upar jaaye, par gold bas thoda sa hile, toh samjho gold dabaav jhel raha hai.",
        "Phir jaise hi dollar thoda bhi peeche aaye, gold mein tez move aa sakta hai.",
        "Ise save karo, aur agli gold trade se pehle DXY zaroor check karo."],
}
L = {
 "en": dict(index="US DOLLAR INDEX", vs="DOLLAR vs 6 BIG CURRENCIES", inv="OPPOSITE DIRECTIONS", dup="DOLLAR UP", gdn="GOLD DOWN", ddn="DOLLAR DOWN", gup="GOLD UP",
            ll="NEW LOWER LOW", last="LAST LOW", conf="STRONG CONFIRMATION", buy="BUY", jump="DXY JUMPS", barely="GOLD BARELY MOVES", absorb="ABSORBING PRESSURE",
            pull="DOLLAR PULLS BACK", strong="STRONG MOVE UP", first="CHECK DXY FIRST", save="SAVE + SHARE"),
 "hi": dict(index="US DOLLAR INDEX", vs="DOLLAR vs 6 BADI CURRENCIES", inv="ULTA CHALTE HAIN", dup="DOLLAR UPAR", gdn="GOLD NEECHE", ddn="DOLLAR NEECHE", gup="GOLD UPAR",
            ll="NAYA LOWER LOW", last="PICHHLA LOW", conf="STRONG CONFIRMATION", buy="BUY", jump="DXY ZOR SE UPAR", barely="GOLD BAS THODA HILA", absorb="DABAAV JHEL RAHA HAI",
            pull="DOLLAR PEECHE AAYA", strong="TEZ MOVE UPAR", first="PEHLE DXY CHECK KARO", save="SAVE + SHARE"),
}
G_UP = series([(0, .2), (.5, .45), (1, .75)], 26, 1)
D_DN = series([(0, .78), (.5, .55), (1, .25)], 26, 2)
D_WAVE = series([(0, .5), (.25, .65), (.5, .45), (.75, .6), (1, .5)], 30, 3)
D_UPDN = series([(0, .25), (.5, .78), (1, .25)], 34, 4)
G_DNUP = series([(0, .75), (.5, .25), (1, .75)], 34, 5)
D_BREAK = series([(0, .7), (.3, .4), (.5, .6), (.72, .42), (1, .18)], 32, 6, .014)
G_BUY = series([(0, .3), (.2, .26), (1, .82)], 24, 7)
D_JUMP = series([(0, .2), (1, .85)], 22, 8, .012)
G_FLAT = series([(0, .62), (1, .54)], 22, 9, .01)
D_BACK = series([(0, .85), (.25, .9), (1, .62)], 22, 10, .012)
G_RIP = series([(0, .54), (.2, .52), (1, .92)], 22, 11, .016)


def lab(x, key):
    return L[x.lang][key]


def b0(x):
    candles(x.c, x.gold_r, G_UP, clamp(x.f * 1.15)); candles(x.c, x.dxy_r, D_DN, clamp(x.f * 1.15))


def b1(x):
    c = x.c; candles(c, x.dxy_r, D_WAVE, clamp(x.f * 1.2))
    circle(c, x.icons[1], 450, 110, x.k(x.ws("dxy"), .15))
    pill(c, lab(x, "index"), 540, 660, x.k(x.ws("dollar") - .03), WHITE, INK, 40, 20)
    kc = x.k(x.ws("against"), .1) if x.lang == "en" else x.k(x.ws("muqable"), .1)
    pill(c, lab(x, "vs"), 540, 750, kc, GOLD, INK, 30, 16)
    for i, cur in enumerate(["EUR", "JPY", "GBP", "CAD", "SEK", "CHF"]):
        pill(c, cur, 220 + i * 128, 830, clamp(kc * 6 - i), (0.2, 0.24, 0.34), WHITE, 26, 12, False)


def b2(x):
    c = x.c; flip = x.ws("dollar", 2) if x.lang == "en" else x.ws("dollar", 1)
    flip = x.ws("down", 1) - .05 if x.lang == "en" else x.ws("neeche", 1) - .08
    r = clamp(x.f / max(.01, flip)) * .5 if x.f < flip else .5 + .5 * clamp((x.f - flip) / (1 - flip - .05))
    candles(c, x.dxy_r, D_UPDN, r); candles(c, x.gold_r, G_DNUP, r)
    pill(c, lab(x, "inv"), 540, 570, x.k(.02), DN, WHITE, 34, 18)
    first = x.f < flip
    k1 = x.k(x.ws("up" if x.lang == "en" else "upar") - .03) if first else 0
    k2 = x.k(flip + .02) if not first else 0
    gx, dx = x.icons
    arrow(c, dx, 900, True, k1); arrow(c, gx, 900, False, k1)
    arrow(c, dx, 900, False, k2); arrow(c, gx, 900, True, k2)
    if first:
        pill(c, lab(x, "dup"), min(800, dx), 1030, k1, UP, INK, 28, 14); pill(c, lab(x, "gdn"), gx, 1030, k1, DN, WHITE, 28, 14)
    else:
        pill(c, lab(x, "ddn"), min(800, dx), 1030, k2, DN, WHITE, 28, 14); pill(c, lab(x, "gup"), gx, 1030, k2, UP, INK, 28, 14)


def big_num(x, s):
    k = x.k(0, .06) * (1 - x.k(.1, .05))
    if k > 0:
        x.c.save(); x.c.translate(540, 860); x.c.scale(eob(k) * 1.0, eob(k) * 1.0)
        text(x.c, s, 0, 80, 260, GOLD, min(1, k), "anton"); x.c.restore()


def layout3(x):
    return "dxy" if x.f < (x.ws("confirmation") - .12 if x.lang == "en" else x.ws("strong") - .12) else "split"


def b3(x):
    c = x.c; big_num(x, "1")
    if x.f < .1:
        return
    sw = x.ws("confirmation") - .12 if x.lang == "en" else x.ws("strong") - .12
    r = clamp((x.f - .1) / (sw - .1)) if x.f < sw else 1.0
    pts = candles(c, x.dxy_r, D_BREAK, r * 0.82 + (0.18 * clamp((x.f - sw) / .25) if x.f >= sw else 0))
    x0, y0, x1, y1 = x.dxy_r
    lowv = min(d[2] for d in D_BREAK[:24])
    ly = y1 - lowv * (y1 - y0)
    kl = x.k(x.ws("last" if x.lang == "en" else "pichhla") - .04)
    if kl > 0:
        c.set_dash([14, 10]); c.set_source_rgba(1, 1, 1, .8 * kl); c.set_line_width(3); c.move_to(x0, ly); c.line_to(x0 + (x1 - x0) * eout(kl), ly); c.stroke(); c.set_dash([])
        text(c, lab(x, "last"), x0 + 10, ly - 14, 24, WHITE, kl, "bold", "l")
    kb = x.k(x.ws("lower") - .02)
    if kb > 0 and pts:
        px, py = pts[-1][0], pts[-1][3]
        pill(c, lab(x, "ll"), min(800, x1 - 150, px), min(y1 - 20, py + 60), kb, DN, WHITE, 28, 14)
    if x.f >= sw:
        kg = clamp((x.f - sw) / .3)
        xg0, yg0, xg1, yg1 = x.gold_r
        bx = xg0 + (xg1 - xg0) * .22
        c.rectangle(bx, yg0 + 40, (xg1 - bx) * eout(kg), yg1 - yg0 - 80); c.set_source_rgba(*UP, .16); c.fill()
        text(c, lab(x, "buy"), bx + 12, yg0 + 76, 26, UP, kg, "anton", "l")
        candles(c, x.gold_r, G_BUY, kg)
        pill(c, lab(x, "conf"), 540, 570, x.k(x.ws("confirmation" if x.lang == "en" else "confirmation") - .02), UP, INK, 34, 18)


def b4(x):
    c = x.c; big_num(x, "2")
    if x.f < .1:
        return
    r = clamp((x.f - .1) / .8)
    candles(c, x.dxy_r, D_JUMP, r, scale=(0, 1)); pts = candles(c, x.gold_r, G_FLAT, r)
    pill(c, lab(x, "jump"), min(800, x.icons[1]), 1040, x.k(x.ws("jumps" if x.lang == "en" else "zor") - .02), UP, INK, 26, 14)
    pill(c, lab(x, "barely"), x.icons[0], 1040, x.k(x.ws("barely" if x.lang == "en" else "thoda") - .02), WHITE, INK, 24, 12)
    ka = x.k(x.ws("absorbing" if x.lang == "en" else "dabaav") - .03)
    if ka > 0:
        x0, y0, x1, y1 = x.gold_r; yb = y1 - .66 * (y1 - y0)
        rr(c, x0 + 10, yb - 10, (x1 - x0) - 20, .2 * (y1 - y0), 10); c.set_source_rgba(*GOLD, .9 * ka); c.set_line_width(4); c.stroke()
        for i in range(3):
            xx = x0 + (x1 - x0) * (.25 + .25 * i); yy = yb - 70 - 12 * abs(((x.T * 3 + i * .3) % 1) - .5)
            arrow(c, xx, yy, False, ka, .55)
        pill(c, lab(x, "absorb"), 540, 570, ka, GOLD, INK, 34, 18)


def b5(x):
    c = x.c; r = clamp(x.f / .9)
    candles(c, x.dxy_r, D_BACK, r); x0, y0, x1, y1 = x.gold_r
    kg = clamp(x.f / .3); bx = x0 + (x1 - x0) * .15
    c.rectangle(bx, y0 + 30, (x1 - bx) * eout(kg), y1 - y0 - 60); c.set_source_rgba(*UP, .14); c.fill()
    text(c, lab(x, "buy"), bx + 12, y0 + 66, 26, UP, kg, "anton", "l")
    candles(c, x.gold_r, G_RIP, r)
    pill(c, lab(x, "pull"), min(800, x.icons[1]), 1040, x.k(x.ws("pulls" if x.lang == "en" else "peeche") - .02), DN, WHITE, 26, 14)
    pill(c, lab(x, "strong"), 540, 570, x.k(x.ws("strong" if x.lang == "en" else "tez") - .02), UP, INK, 34, 18)


def b6(x):
    c = x.c; candles(c, x.gold_r, G_RIP, 1, .35); candles(c, x.dxy_r, D_BACK, 1, .35)
    circle(c, x.icons[1], 450, 110, x.k(.02, .15))
    ks = x.k(x.ws("save") - .02)
    k1 = x.k(.05) * (1 - ks)
    if k1 > 0:
        pill(c, lab(x, "first"), 540, 820, k1, GOLD, INK, 52, 24)
    if ks > 0:
        sc = eob(ks); c.save(); c.translate(540, 820); c.scale(sc, sc)
        rr(c, -250, -70, 500, 140, 26); c.set_source_rgba(.02, .02, .05, .95); c.fill_preserve(); c.set_source_rgba(*GOLD, .9); c.set_line_width(4); c.stroke()
        text(c, lab(x, "save"), 0, 32, 90, GOLD, 1, "anton"); c.restore()


EP = {
    "voice": {"en": "dxy_en", "hi": "dxy_hi"},
    "cap": CAP,
    "hook": {"en": ["DOLLAR UP = GOLD DOWN", "THE ONE CHECK BEFORE A GOLD TRADE"], "hi": ["DOLLAR UPAR = GOLD NEECHE", "GOLD TRADE SE PEHLE YE EK CHECK"]},
    "foot": {"en": "Illustration, not live data. Education only, not financial advice.", "hi": "Sirf example, live data nahi. Sirf education ke liye."},
    "layout": ["split", "dxy", "split", layout3, "split", "split", "split"],
    "beats": [b0, b1, b2, b3, b4, b5, b6],
    "music": "m02_lofi_focus.mp3",
}

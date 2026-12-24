"""XAU HINDI lesson: 15 ka samosa 40 mein kyun bika? Gold ka price kaun decide karta hai (remake of @paisa.chaipe
DhA5QLgibwL, 27,092 shares / 81,601 likes, 1.44M views). Same order: the canteen auction for the last samosa (funny
bids), the next day glut (seller begs), the name of the rule (demand and supply), then OUR gold part: what brings buyers,
what brings sellers, and the bid and ask screen where the price is made. Bunty voice (lesson)."""
import math
from split import series, candles, text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import save_box, Y
from split_eps.hikit import SAFF, TEAL, CARD, header, save_end, bar_gold

CAP = {"hi": [
 "15 ka samosa 40 mein kyun bika? Isi se samjho gold ka price kaun decide karta hai.",
 "Canteen mein aakhri samosa. Ek bola 20, doosra 25, teesra 40! Samosa wahi, bas khareedne wale zyada.",
 "Agle din 50 samose, khareedne wale sirf 5. Dukaandaar bola, 10 mein le lo. Price neeche.",
 "Yahi hai demand aur supply. Buyers zyada, price upar. Sellers zyada, price neeche.",
 "Gold mein bhi yahi. Rate cut ki ummeed, war ka darr, shaadi ka season, buyers badh jaate hain.",
 "Dollar strong ho, ya log panic mein bechein, to sellers zyada, aur gold neeche.",
 "Screen par do bhaav: bid, jis par log khareedna chahte hain, aur ask, jis par bechna. Dono mile, wahi naya price.",
 "Save karo, aur us dost ko bhejo jo sochta hai gold ko koi ek aadmi chalata hai."]}
VO = {"hi": [
 "पंद्रह का समोसा चालीस में क्यों बिका? इसी से समझो gold का price कौन decide करता है।",
 "Canteen में आख़िरी समोसा। एक बोला बीस, दूसरा पच्चीस, तीसरा चालीस! समोसा वही, बस ख़रीदने वाले ज़्यादा।",
 "अगले दिन पचास समोसे, ख़रीदने वाले सिर्फ़ पाँच। दुकानदार बोला, दस में ले लो। Price नीचे।",
 "यही है demand और supply। Buyers ज़्यादा, price ऊपर। Sellers ज़्यादा, price नीचे।",
 "Gold में भी यही। Rate cut की उम्मीद, war का डर, शादी का season, buyers बढ़ जाते हैं।",
 "Dollar strong हो, या लोग panic में बेचें, तो sellers ज़्यादा, और gold नीचे।",
 "Screen पर दो भाव: bid, जिस पर लोग ख़रीदना चाहते हैं, और ask, जिस पर बेचना। दोनों मिले, वही नया price।",
 "Save करो, और उस दोस्त को भेजो जो सोचता है gold को कोई एक आदमी चलाता है।"]}


def samosa(c, x, y, s=1.0, a=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.move_to(0, -70); c.curve_to(30, -30, 70, 30, 75, 48); c.curve_to(20, 62, -20, 62, -75, 48); c.curve_to(-70, 30, -30, -30, 0, -70); c.close_path()
    c.set_source_rgba(0.86, 0.6, 0.24, a); c.fill_preserve(); c.set_source_rgba(0.6, 0.36, 0.1, a); c.set_line_width(4); c.stroke()
    for i in range(5):
        c.arc(-30 + i * 15, 25 + (i % 2) * 8, 3, 0, 2 * math.pi); c.set_source_rgba(0.62, 0.38, 0.12, a); c.fill()
    c.restore()


def person(c, x, y, col, k, T, jump=0.0, s=1.0):
    """a simple round head buyer or seller; jump lifts him"""
    if k <= 0: return
    yy = y - 30 * abs(math.sin(T * 7)) * jump
    c.save(); c.translate(x, yy); c.scale(s * eob(k), s * eob(k))
    rr(c, -34, 20, 68, 90, 24); c.set_source_rgba(*col, 1); c.fill()
    c.arc(0, 0, 30, 0, 2 * math.pi); c.set_source_rgba(0.86, 0.64, 0.45, 1); c.fill()
    c.arc(-10, -2, 4, 0, 2 * math.pi); c.arc(10, -2, 4, 0, 2 * math.pi); c.set_source_rgba(.1, .1, .1, 1); c.fill()
    c.restore()


def tag(c, val, x, y, k, col=GOLD):
    if k <= 0: return
    s = eob(k); c.save(); c.translate(x, y); c.scale(s, s)
    rr(c, -110, -50, 220, 100, 18); c.set_source_rgba(*CARD, .96); c.fill_preserve(); c.set_source_rgba(*col, 1); c.set_line_width(4); c.stroke()
    text(c, f"Rs {int(val)}", 0, 26, 64, col, 1, "anton"); c.restore()


def counter_desk(c, k):
    rr(c, 160, 880, 760, 40, 10); c.set_source_rgba(.45, .3, .18, k); c.fill()
    rr(c, 190, 920, 700, 130, 10); c.set_source_rgba(.3, .2, .13, k); c.fill()


def b0(x):
    c = x.c; counter_desk(c, 1)
    samosa(c, 540, 810, 1.3 + .05 * math.sin(x.T * 5))
    v = 15 + 25 * eout(x.k(x.ws("40"), .3))
    tag(c, v, 540, 640, 1, SAFF if v < 39 else UP)
    for i in range(3):
        person(c, 260 + i * 280, 1150, SAFF, 1, x.T + i, jump=.6, s=.9)
    kg = x.k(x.ws("gold"), .15)
    if kg > 0: bar_gold(c, 860, 560, 1.1 * eob(kg))


def b1(x):
    c = x.c; header(c, "AAKHRI SAMOSA", clamp(.5 + x.k(0, .1)), x.T)
    counter_desk(c, 1); samosa(c, 540, 810, 1.2)
    bids = [("20", "20"), ("25", "25"), ("40", "40!")]
    v = 15
    for i, (w, s) in enumerate(bids):
        kb = x.k(x.ws(w), .08)
        person(c, 250 + i * 290, 1150, (0.3, 0.6, 0.95), clamp(.4 + x.k(i * .05, .1)), x.T + i, jump=kb, s=.9)
        if kb > 0:
            pill(c, s, 250 + i * 290, 1060, kb, UP, INK, 40, 16); v = int(w)
    tag(c, v, 540, 640, 1, UP if v > 15 else SAFF)
    pill(c, "KHAREEDNE WALE ZYADA", 540, 995, x.k(x.ws("zyada"), .1), TEAL, INK, 32, 14)


def b2(x):
    c = x.c; header(c, "AGLE DIN", clamp(.5 + x.k(0, .1)), x.T)
    counter_desk(c, 1)
    n = int(1 + 49 * eout(clamp(.1 + x.k(x.ws("50"), .25))))
    for i in range(min(n, 50)):
        samosa(c, 230 + (i % 10) * 68, 860 - (i // 10) * 40, .42)
    for i in range(5):
        person(c, 230 + i * 155, 1160, (0.3, 0.6, 0.95), x.k(x.ws("5") + i * .03, .08), x.T + i, s=.7)
    v = 15 - 5 * eout(x.k(x.ws("10"), .3))
    tag(c, v, 540, 610, 1, DN if v < 14.5 else SAFF)
    pill(c, "PRICE NEECHE", 540, 995, x.k(x.ws("neeche"), .1), DN, WHITE, 30, 12)


def scale(c, tilt, k, T, lw="KHAREEDNE WALE", rw="BECHNE WALE"):
    """a see saw: left pan buyers, right pan sellers; tilt>0 = buyers heavier"""
    if k <= 0: return
    c.save(); c.translate(540, 980); a = -0.25 * tilt
    c.move_to(-40, 160); c.line_to(40, 160); c.line_to(0, 20); c.close_path(); c.set_source_rgba(.5, .5, .55, k); c.fill()
    c.rotate(a); rr(c, -380, 0, 760, 18, 9); c.set_source_rgba(*GOLD, k); c.fill()
    for sx, col, w in ((-320, UP, lw), (320, DN, rw)):
        rr(c, sx - 90, -40, 180, 40, 10); c.set_source_rgba(*col, k); c.fill()
        text(c, w, sx, -60, 24, col, k, "bold")
    c.restore()


def b3(x):
    c = x.c; header(c, "DEMAND AUR SUPPLY", clamp(.5 + x.k(0, .1)), x.T)
    ku = x.k(x.ws("upar"), .15); kd = x.k(x.ws("neeche"), .15)
    tilt = ku * (1 - kd) - kd
    scale(c, tilt, 1, x.T)
    if tilt > 0.2:
        pill(c, "PRICE UPAR", 540, 700, ku, UP, INK, 40, 16)
    if tilt < -0.2:
        pill(c, "PRICE NEECHE", 540, 700, kd, DN, WHITE, 40, 16)


REASB = [("Rate", "RATE CUT KI UMMEED"), ("war", "WAR KA DARR"), ("shaadi", "SHAADI KA SEASON")]
REASS = [("Dollar", "DOLLAR STRONG"), ("panic", "PANIC SELLING")]


def goldline(c, up, k, T, seed):
    d = series([(0, .4), (1, .8)] if up else [(0, .75), (1, .3)], 16, seed, .015)
    candles(c, (120, 950, 960, 1270), d, k, 1, (0.0, 1.0))


def b4(x):
    c = x.c; header(c, "GOLD MEIN BHI YAHI", clamp(.5 + x.k(0, .1)), x.T)
    bar_gold(c, 540, 640, 1.4 + .05 * math.sin(x.T * 3))
    for i, (w, s) in enumerate(REASB):
        pill(c, s, 540, 760 + i * 75, x.k(x.ws(w), .1), UP, INK, 30, 14)
    goldline(c, True, clamp(.1 + x.f * 1.2), x.T, 611)
    pill(c, "KHAREEDNE WALE BADHE = GOLD UPAR", 540, 1200, x.k(x.ws("badh"), .1), TEAL, INK, 26, 12)


def b5(x):
    c = x.c; header(c, "AUR GOLD NEECHE KAB?", clamp(.5 + x.k(0, .1)), x.T)
    bar_gold(c, 540, 640, 1.4 + .05 * math.sin(x.T * 3))
    for i, (w, s) in enumerate(REASS):
        pill(c, s, 540, 780 + i * 80, x.k(x.ws(w), .1), DN, WHITE, 32, 14)
    goldline(c, False, clamp(.1 + x.f * 1.2), x.T, 612)


def b6(x):
    c = x.c; header(c, "XAUUSD SCREEN", clamp(.5 + x.k(0, .1)), x.T)
    kb = x.k(x.ws("bid"), .15); ka = x.k(x.ws("ask"), .15); kdl = x.k(x.ws("mile"), .1)
    rr(c, 140, 640, 360, 520, 20); c.set_source_rgba(*CARD, .96); c.fill()
    rr(c, 580, 640, 360, 520, 20); c.set_source_rgba(*CARD, .96); c.fill()
    text(c, "BID (BUY)", 320, 700, 34, UP, clamp(.3 + kb), "anton"); text(c, "ASK (SELL)", 760, 700, 34, DN, clamp(.3 + ka), "anton")
    for i in range(5):
        w1 = 260 * (0.4 + 0.6 * abs(math.sin(i * 1.7 + x.T)))
        rr(c, 470 - w1 * kb, 740 + i * 80, w1 * kb, 56, 10); c.set_source_rgba(*UP, .5); c.fill()
        text(c, f"{4510 - i * 0.2 - 0.2:.1f}" if i else "4510.0", 210, 780 + i * 80, 30, WHITE, kb, "bold", "l")
        w2 = 260 * (0.4 + 0.6 * abs(math.cos(i * 1.3 + x.T)))
        rr(c, 610, 740 + i * 80, w2 * ka, 56, 10); c.set_source_rgba(*DN, .5); c.fill()
        text(c, f"{4510.3 + i * 0.2:.1f}", 870, 780 + i * 80, 30, WHITE, ka, "bold", "r")
    if kdl > 0:
        sc = eob(kdl); c.save(); c.translate(540, 760); c.scale(sc, sc)
        rr(c, -150, -46, 300, 92, 20); c.set_source_rgba(*GOLD, 1); c.fill()
        text(c, "DEAL = PRICE", 0, 16, 40, INK, 1, "anton"); c.restore()
    text(c, "example numbers", 540, 1200, 24, MUTED, 1, "bold")


def b7(x):
    c = x.c; scale(c, .6 * math.sin(x.T * 2), 1, x.T)
    pill(c, "ZYADA BUYERS = UPAR, ZYADA SELLERS = NEECHE", 540, 640, clamp(.5 + x.k(0, .1)), SAFF, INK, 28, 14)
    save_end(c, x.k(x.ws("Save"), .1), 780)


EP = {"voice": {"hi": "samosa_hi"}, "cap": CAP, "icons": False, "tempo": {"hi": 1.15}, "gap": 0.22,
      "hook": {"hi": ["15 KA SAMOSA 40 MEIN?", "GOLD KA PRICE AISE BANTA HAI"]},
      "foot": {"hi": "Example numbers, not live prices. Sirf education ke liye, financial advice nahi."},
      "glow": {"hi": ((1.0, 0.56, 0.16), (0.16, 0.78, 0.74))}, "music": "m07_indian_fusion.mp3",
      "layout": ["gold"] * 8, "beats": [b0, b1, b2, b3, b4, b5, b6, b7], "alive": True}

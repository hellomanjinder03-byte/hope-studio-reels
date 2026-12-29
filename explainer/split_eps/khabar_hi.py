"""XAU HINDI: achhi khabar, phir bhi price gira? (remake of @_the_trade_logic DfwzKQXMsSe, 18,144 shares / 37K likes,
1.12M views, a voiced stick figure cartoon: Rohan buys on a friend's tip and loses 500 in 10 minutes 'on the good news
day', then a mandi where buyers and sellers set the price, bid and ask). Same hook and structure (good news, price down,
why?), moved to gold: our own character Golu buys on rate cut news, a sarafa bazaar where everyone already bought on the
hope, on news day nobody new is left to buy and everyone books profit, the bid steps down, the price falls; the lesson
'market prices the hope, not the news'; honest line: if the news is bigger than the hope, price can rise. Toy numbers,
no real date, no prediction. Viraj voice (story)."""
import math
from split import text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.hikit import SAFF, TEAL, CARD, PAPER, header, fmt
from split_eps.kit import save_box
from split_eps.scripts29 import KHABAR

CAP = {"hi": KHABAR["cap"]}


def guy(c, x, y, col, k=1.0, s=1.0, T=0, walk=0.0, arms=0.0, bag=0.0, sad=False):
    """a simple stick person (y = feet); bag 0..1 = how full the gold bag in his hand is"""
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(s * eob(k), s * eob(k))
    sw = math.sin(T * 9) * 18 * walk
    c.set_source_rgba(.92, .92, .95, 1); c.set_line_width(7); c.set_line_cap(1)
    c.move_to(-sw, 0); c.line_to(0, -70); c.line_to(sw, 0); c.stroke()             # legs
    rr(c, -22, -140, 44, 76, 14); c.set_source_rgba(*col, 1); c.fill()                 # jacket
    c.arc(0, -168, 26, 0, 2 * math.pi); c.set_source_rgba(.92, .92, .95, 1); c.fill()  # head
    c.set_source_rgba(*INK, 1)
    c.arc(-9, -172, 3.5, 0, 2 * math.pi); c.fill(); c.arc(9, -172, 3.5, 0, 2 * math.pi); c.fill()
    c.set_line_width(3)
    if sad: c.arc(0, -150, 9, math.pi * 1.15, math.pi * 1.85)
    else: c.arc(0, -162, 9, math.pi * .15, math.pi * .85)
    c.stroke()
    c.set_source_rgba(.92, .92, .95, 1); c.set_line_width(7)
    a = -1.2 * arms
    c.move_to(-20, -125); c.line_to(-42, -95 + 60 * a); c.stroke()
    c.move_to(20, -125); c.line_to(42, -95 + 60 * a); c.stroke()
    if bag > 0:
        r = 10 + 22 * bag
        c.arc(52, -80 + 60 * a + r * .6, r, 0, 2 * math.pi); c.set_source_rgba(.75, .55, .25, 1); c.fill()
        c.arc(52, -80 + 60 * a + r * .6, r * .5, 0, 2 * math.pi); c.set_source_rgba(*GOLD, 1); c.fill()
    c.restore()


def chart_line(c, R, pts, k, col, w=6):
    x0, y0, x1, y1 = R; n = len(pts) - 1; u = k * n
    c.set_source_rgba(*col, 1); c.set_line_width(w); c.set_line_join(1); c.set_line_cap(1)
    c.move_to(x0 + pts[0][0] * (x1 - x0), y1 - pts[0][1] * (y1 - y0)); end = pts[0]
    for j in range(1, n + 1):
        f = clamp(u - (j - 1))
        if f <= 0: break
        a, b = pts[j - 1], pts[j]; end = (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
        c.line_to(x0 + end[0] * (x1 - x0), y1 - end[1] * (y1 - y0))
    c.stroke()
    ex, ey = x0 + end[0] * (x1 - x0), y1 - end[1] * (y1 - y0)
    c.arc(ex, ey, 10, 0, 2 * math.pi); c.set_source_rgba(*col, 1); c.fill()
    return ex, ey


DROP = [(0, .5), (.15, .55), (.3, .62), (.42, .7), (.5, .66), (.62, .5), (.75, .38), (.9, .3), (1, .26)]


def b0(x):
    c, T = x.c, x.T
    R = (140, 580, 940, 900)
    rr(c, R[0] - 20, R[1] - 20, R[2] - R[0] + 40, R[3] - R[1] + 40, 20); c.set_source_rgba(.05, .06, .09, .9); c.fill()
    kk = clamp(.35 + T / 3.5)
    ex, ey = chart_line(c, R, DROP, kk, DN if kk > .5 else UP)
    if kk > .42:
        text(c, "GOLU NE YAHAN KHAREEDA", R[0] + .42 * 800, R[1] - 4 + 40, 26, GOLD, clamp((kk - .42) * 6), "anton")
    guy(c, 300, 1230, SAFF, 1, 1.1, T, arms=.3, sad=kk > .6)
    rr(c, 520, 980, 380, 140, 18); c.set_source_rgba(*PAPER, 1); c.fill()   # the phone alert
    text(c, "BREAKING", 710, 1025, 26, DN, 1, "anton"); text(c, "RATE CUT!", 710, 1085, 52, INK, 1, "anton")
    loss = 500 * clamp((kk - .45) / .55)
    if loss > 0:
        pill(c, f"LOSS Rs {int(loss)}", 710, 1190, 1, DN, WHITE, 34, 14)


def b1(x):
    c, T = x.c, x.T
    header(c, "RATE CUT = BYAAJ DAR KAM", clamp(.4 + x.k(0, .1)), T, SAFF, 480)
    k = x.k(x.ws("sone"), .15)
    # a bank rate meter turning down, then a gold arrow up
    c.save(); c.translate(320, 860)
    rr(c, -150, -160, 300, 320, 24); c.set_source_rgba(*CARD, 1); c.fill()
    r = 6.5 - 1.0 * eout(x.k(x.ws("kam"), .2))
    text(c, "BYAAJ DAR", 0, -100, 34, MUTED, 1, "anton"); text(c, f"{r:.2f}%", 0, 20, 78, WHITE, 1, "anton")
    c.set_source_rgba(*UP, 1); c.set_line_width(8); c.move_to(-40, 70); c.line_to(0, 120); c.line_to(40, 70); c.stroke()
    c.restore()
    text(c, "example rate", 320, 1060, 24, MUTED, 1, "bold")
    if k > 0:
        c.save(); c.translate(760, 860 - 40 * eout(k) + 8 * math.sin(T * 3)); c.scale(eob(k), eob(k))
        c.move_to(-60, 60); c.line_to(60, 60); c.line_to(60, -10); c.line_to(110, -10); c.line_to(0, -130); c.line_to(-110, -10); c.line_to(-60, -10); c.close_path()
        c.set_source_rgba(*GOLD, 1); c.fill(); c.restore()
        pill(c, "SONE KE LIYE ACHHI", 760, 1060, k, GOLD, INK, 30, 14)


DAYS = ["SOM", "MANGAL", "BUDH", "GURU", "SHUKRA"]


def bazaar(c, T, fill, k=1.0, walk=0.0, to_x=0.0):
    rr(c, 110, 980, 860, 22, 8); c.set_source_rgba(.3, .22, .14, k); c.fill()     # counter
    for i in range(6):
        x0 = 170 + i * 140
        guy(c, x0 + to_x * (i + 1) * 0, 1230, TEAL, k, .95, T + i, walk=walk, arms=.2, bag=fill)


def b2(x):
    c, T = x.c, x.T
    header(c, "SARAFA BAZAAR", clamp(.4 + x.k(0, .1)), T, SAFF, 480)
    fill = clamp((x.f - x.ws("hafte")) / .5)
    for i, d in enumerate(DAYS):   # a week of buying on the hope
        on = fill * 5 > i
        rr(c, 140 + i * 165, 600, 140, 90, 14); c.set_source_rgba(*(SAFF if on else CARD), 1); c.fill()
        text(c, d, 210 + i * 165, 656, 28, INK if on else MUTED, 1, "anton", maxw=130)
    pill(c, "UMEED PE KHAREEDARI", 540, 780, x.k(x.ws("umeed"), .1), TEAL, INK, 30, 14)
    for i in range(6):
        guy(c, 170 + i * 140, 1230, TEAL, 1, .95, T + i, arms=.15 + .1 * math.sin(T * 2 + i), bag=.15 + .85 * clamp(fill * 1.3 - i * .05))
    pill(c, "THAILE BHARE", 540, 900, x.k(x.ws("Thaile"), .1), GOLD, INK, 32, 14)


def b3(x):
    c, T = x.c, x.T
    kn = clamp(.3 + x.k(0, .12)); kb = x.k(x.ws("koi"), .12); km = x.k(x.ws("munafa"), .12)
    c.save(); c.translate(540, 620 - 30 * (1 - eout(kn))); c.rotate(-.04)
    rr(c, -300, -80, 600, 160, 12); c.set_source_rgba(*PAPER, kn); c.fill()
    text(c, "RATE CUT HO GAYA", 0, 20, 56, INK, kn, "anton"); c.restore()
    rr(c, 150, 760, 330, 120, 16); c.set_source_rgba(*CARD, kb); c.fill()
    text(c, "NAYE KHAREEDAR", 315, 805, 28, MUTED, kb, "anton"); text(c, "0", 315, 862, 52, DN, kb, "anton")
    pill(c, "SAB BECHNE CHALE", 720, 820, km, DN, WHITE, 30, 14)
    for i in range(6):
        dx = 120 * eout(clamp(km * 1.5 - i * .1))
        guy(c, 170 + i * 140 + dx * .8, 1230, DN if km > .3 else TEAL, 1, .95, T + i, walk=km, arms=.6 * km, bag=1)


def b4(x):
    c, T = x.c, x.T
    header(c, "BID = KHAREEDNE WALE KA DAAM", clamp(.4 + x.k(0, .1)), T, TEAL, 480)
    ks = clamp((x.f - .05) / .5); kd = clamp((x.f - x.ws("Bid")) / .5)
    # order book: sellers pile up, the bid steps down
    rr(c, 130, 560, 390, 560, 20); c.set_source_rgba(*CARD, 1); c.fill()
    rr(c, 560, 560, 390, 560, 20); c.set_source_rgba(*CARD, 1); c.fill()
    text(c, "BECHNE WALE", 325, 610, 32, DN, 1, "anton"); text(c, "KHAREEDNE WALE", 755, 610, 32, UP, 1, "anton")
    ns, nb = 2 + int(8 * ks), 2
    for i in range(ns):
        rr(c, 160, 650 + i * 46, 330, 38, 8); c.set_source_rgba(*DN, .75); c.fill()
    for i in range(nb):
        rr(c, 590, 650 + i * 46, 330, 38, 8); c.set_source_rgba(*UP, .75); c.fill()
    bid = 100 - 4 * kd
    rr(c, 600, 900, 310, 140, 18); c.set_source_rgba(.1, .11, .16, 1); c.fill_preserve(); c.set_source_rgba(*GOLD, 1); c.set_line_width(4); c.stroke()
    text(c, "BID", 755, 945, 30, MUTED, 1, "anton"); text(c, f"{bid:.1f}", 755, 1015, 64, WHITE, 1, "anton")
    if kd > 0:
        for i in range(3):
            yy = 960 + 20 * i + 20 * ((T * 2) % 1)
            c.set_source_rgba(*DN, kd * .8); c.set_line_width(6); c.move_to(880, yy); c.line_to(895, yy + 14); c.line_to(910, yy); c.stroke()
    pill(c, "PRICE GIRA", 540, 1180, x.k(x.ws("gir"), .1), DN, WHITE, 36, 16)
    text(c, "toy numbers", 755, 1080, 22, MUTED, 1, "bold")


HOPE = [(0, .3), (.15, .38), (.3, .5), (.45, .62), (.58, .74), (.66, .72)]
AFTER = [(.66, .72), (.75, .6), (.88, .5), (1, .46)]
BIG = [(.66, .72), (.75, .8), (.88, .88), (1, .95)]


def b5(x):
    c, T = x.c, x.T
    R = (150, 600, 930, 1150)
    rr(c, R[0] - 20, R[1] - 20, R[2] - R[0] + 40, R[3] - R[1] + 40, 20); c.set_source_rgba(.05, .06, .09, .9); c.fill()
    kh = clamp(.3 + x.f * 2)
    chart_line(c, R, HOPE, kh, GOLD)
    xn = R[0] + .66 * (R[2] - R[0])
    c.set_source_rgba(1, 1, 1, .7); c.set_line_width(3); c.set_dash([10, 8]); c.move_to(xn, R[1]); c.line_to(xn, R[3]); c.stroke(); c.set_dash([])
    text(c, "KHABAR", xn, R[1] + 40, 30, WHITE, 1, "anton")
    c.rectangle(R[0], R[1] + 60, xn - R[0], R[3] - R[1] - 60); c.set_source_rgba(*GOLD, .08 + .04 * math.sin(T * 4)); c.fill()
    pill(c, "UMEED PEHLE SE PRICE MEIN", 380, R[3] - 40, x.k(x.ws("umeed"), .12), GOLD, INK, 26, 12)
    ka = clamp((x.f - .25) / .2); kbig = clamp((x.f - x.ws("badi")) / .3)
    chart_line(c, R, AFTER, ka * (1 - .5 * kbig), DN)
    if kbig > 0:
        chart_line(c, R, BIG, kbig, UP, 5)
        pill(c, "KHABAR UMEED SE BADI", 700, R[1] + 190, kbig, UP, INK, 26, 12)


def b6(x):
    c, T = x.c, x.T
    for i in range(6):
        guy(c, 170 + i * 140, 1230, TEAL, 1, .85, T + i, arms=.2, bag=1)
    k = clamp(.4 + x.k(0, .12))
    rr(c, 140, 560, 800, 230, 24); c.set_source_rgba(*PAPER, k); c.fill()
    text(c, "NEWS PE KHAREEDNE SE PEHLE", 540, 620, 30, (.45, .4, .3), k, "bold")
    text(c, "SAB PEHLE HI", 540, 690, 58, INK, k, "anton"); text(c, "KHAREED CHUKE HAIN?", 540, 760, 58, INK, k, "anton")
    save_box(c, x.k(x.ws("Save"), .1), 900)


EP = {"voice": {"hi": "khabar_hi"}, "cap": CAP, "icons": False, "tempo": {"hi": 1.05}, "gap": 0.24,
      "hook": {"hi": ["ACHHI KHABAR, PHIR BHI SONA GIRA?", "ASLI WAJAH YE HAI"]},
      "foot": {"hi": "Sirf education ke liye, financial advice nahi."},
      "glow": {"hi": ((1.0, 0.56, 0.16), (0.9, 0.3, 0.35))}, "music": "m06_news_pulse.mp3",
      "layout": ["gold"] * 7, "beats": [b0, b1, b2, b3, b4, b5, b6], "alive": True}

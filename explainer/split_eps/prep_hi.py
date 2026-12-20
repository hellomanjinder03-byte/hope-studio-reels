"""XAU HINDI: trade se pehle 15 minute ki checklist (remake of the structure of @tradewithsampati DgQSLZuB4fW, 34,552
shares / 83,725 likes, 3.8M views: "market 9:15 pe khulta hai, 9 baje aa jao, ye 4 cheezein check karo", each check with
its if this then that). Same promise and order (15 minutes early, 4 checks, what each one tells you), moved from the
Nifty open to a gold trader's day: news calendar, DXY, yesterday's high and low, the Asian session range; plus our
honest "kab fail hota hai" beat. Our own look: a 15 minute timer and live mini charts."""
import math
from split import series, candles, text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.hikit import SAFF, TEAL, header, save_end, row

CAP = {"hi": [
 "Gold pe pehla trade lene se pehle, sirf 15 minute nikaalo. Ye 4 cheezein check karo.",
 "Ek, economic calendar, yaani aaj ki news ki list. CPI ya jobs report jaisi badi US news hai, to gold tezi se hil sakta hai.",
 "Do, DXY, yaani dollar ka index. Dollar mazboot ho raha hai, to aksar gold pe dabaav aata hai.",
 "Teen, kal ka high aur low mark karo. Price inke paas aksar rukta ya palatta hai.",
 "Chaar, Asian session, yaani subah ke shaant ghanton ki range mark karo. Beech mein price aksar idhar udhar bhatakta hai.",
 "Kab fail hota hai: ye checklist direction nahi batati, sirf taiyaari karati hai. Stop loss phir bhi zaroori hai.",
 "Save karo, aur us dost ko share karo jo bina taiyaari ke trade le leta hai."]}

STEPS = ("CALENDAR", "DXY", "KAL KA HIGH LOW", "ASIAN RANGE")
R = (110, 640, 930, 1190)


def steps(x, n):
    """4 step pills under the title; the current one glows"""
    c = x.c
    for i, s in enumerate(STEPS):
        on = i < n; cur = i == n - 1
        cx = 200 + i * 227
        rr(c, cx - 100, 525, 200, 40, 20); c.set_source_rgba(*(GOLD if on else (.18, .19, .24)), 1 if on else .9); c.fill()
        text(c, f"{i + 1}  {s}", cx, 553, 18, INK if on else MUTED, 1, "bold", maxw=184)
        if cur:
            c.set_source_rgba(*GOLD, .4 + .3 * math.sin(x.T * 6)); c.set_line_width(3); rr(c, cx - 104, 521, 208, 48, 24); c.stroke()


def timer(c, cx, cy, Rr, secs, T, k=1.0):
    if k <= 0: return
    c.set_source_rgba(.2, .21, .26, k); c.set_line_width(18); c.arc(cx, cy, Rr, 0, 2 * math.pi); c.stroke()
    fr = secs / 900
    c.set_source_rgba(*GOLD, k); c.arc(cx, cy, Rr, -math.pi / 2, -math.pi / 2 + 2 * math.pi * fr); c.stroke()
    m, s = int(secs) // 60, int(secs) % 60
    text(c, f"{m:02d}:{s:02d}", cx, cy + 34, 96, WHITE, k, "anton")


def line(c, pts, x0, y0, w, h, k, col, width=7):
    n = 60; m = int(n * eout(k))
    def at(u):
        for j in range(len(pts) - 1):
            if pts[j][0] <= u <= pts[j + 1][0]:
                return pts[j][1] + (pts[j + 1][1] - pts[j][1]) * (u - pts[j][0]) / max(1e-6, pts[j + 1][0] - pts[j][0])
        return pts[-1][1]
    c.set_source_rgba(*col, 1); c.set_line_width(width); c.set_line_join(1)
    for i in range(m + 1):
        u = i / n; (c.move_to if i == 0 else c.line_to)(x0 + w * u, y0 + h - h * at(u))
    c.stroke()


def b0(x):
    c = x.c
    header(c, "TRADE SE PEHLE", clamp(.5 + x.k(0, .1)), x.T)
    timer(c, 540, 820, 170, 900 - x.T * 4, x.T, clamp(.5 + x.k(0, .1)))   # counts down fast so it visibly moves
    for i in range(4):
        k = max(x.k(x.ws("4") + i * .04, .08), clamp(.3 + x.f * 2 - i * .25) * .7)
        if k <= 0: continue
        cx = 200 + i * 227; s = eob(k); c.save(); c.translate(cx, 1130); c.scale(s, s)
        c.arc(0, 0, 50, 0, 2 * math.pi); c.set_source_rgba(*GOLD, 1); c.fill(); text(c, str(i + 1), 0, 24, 66, INK, 1, "anton"); c.restore()
        text(c, STEPS[i], cx, 1220, 22, WHITE, k, "bold", maxw=210)


def b1(x):
    c = x.c; steps(x, 1)
    header(c, "1  ECONOMIC CALENDAR", 1, x.T)
    rows_ = (("USD", "CPI (MEHNGAI)", DN, "HIGH"), ("USD", "JOBS REPORT", DN, "HIGH"), ("EUR", "CHHOTI NEWS", (.4, .42, .5), "LOW"))
    for i, (cur, ev, col, imp) in enumerate(rows_):
        k = max(clamp(.5 + x.k(0, .1) - i * .2), x.k(x.ws("CPI" if i == 0 else "jobs" if i == 1 else "list") - .03, .1))
        if k <= 0: continue
        y = 640 + i * 100; dx = 60 * (1 - eout(k))
        rr(c, 130 + dx, y, 820, 82, 16); c.set_source_rgba(.08, .09, .13, .96 * k); c.fill()
        text(c, cur, 160 + dx, y + 54, 32, MUTED, k, "anton", "l"); text(c, ev, 270 + dx, y + 54, 34, WHITE, k, "anton", "l")
        pill(c, imp, 860 + dx, y + 52, k, col, WHITE, 24, 12, False)
    kh = x.k(x.ws("hil") - .25, .3)
    pts = [(0, .5), (.3, .52), (.45, .48), (.5, .95), (.55, .1), (.62, .8), (.7, .3), (.8, .6), (1, .5)]
    line(c, pts, 150, 960, 780, 230, clamp(.15 + kh), GOLD)
    pill(c, "NEWS PE GOLD TEZI SE HILTA HAI", 540, 1240, x.k(x.ws("hil") - .05, .1), SAFF, INK, 28, 14)


def b2(x):
    c = x.c; steps(x, 2)
    header(c, "2  DXY = DOLLAR KA INDEX", 1, x.T)
    kd = clamp(.2 + x.k(x.ws("mazboot") - .1, .45))
    rr(c, 130, 640, 380, 400, 20); c.set_source_rgba(.08, .09, .13, .96); c.fill()
    rr(c, 570, 640, 380, 400, 20); c.set_source_rgba(.08, .09, .13, .96); c.fill()
    text(c, "DXY", 320, 700, 44, WHITE, 1, "anton"); text(c, "GOLD", 760, 700, 44, GOLD, 1, "anton")
    line(c, [(0, .1), (.3, .3), (.45, .25), (.7, .6), (.85, .55), (1, .9)], 160, 740, 320, 270, kd, UP)
    line(c, [(0, .9), (.3, .7), (.45, .75), (.7, .4), (.85, .45), (1, .1)], 600, 740, 320, 270, clamp(kd - .05), DN)
    pill(c, "DOLLAR UPAR", 320, 1100, x.k(x.ws("mazboot") - .03, .1), UP, INK, 28, 14)
    pill(c, "GOLD PE DABAAV", 760, 1100, x.k(x.ws("dabaav") - .05, .1), DN, WHITE, 28, 14)
    pill(c, "AKSAR, HAMESHA NAHI", 540, 1220, x.k(x.ws("aksar") - .03, .1), (.2, .21, .25), WHITE, 28, 14)


DATA3 = series([(0, .5), (.15, .82), (.3, .3), (.45, .2), (.55, .45), (.7, .8), (.8, .84), (.9, .62), (1, .7)], 28, 313, .02)


def b3(x):
    c = x.c; steps(x, 3)
    header(c, "3  KAL KA HIGH AUR LOW", 1, x.T)
    candles(c, R, DATA3, clamp(.3 + x.f * 1.1))
    for v, lab, col, w in ((.86, "KAL KA HIGH", UP, "high"), (.16, "KAL KA LOW", DN, "low")):
        k = x.k(x.ws(w) - .03, .15)
        if k <= 0: continue
        y = R[3] - (R[3] - R[1]) * v
        c.set_source_rgba(*col, 1); c.set_line_width(4); c.set_dash([14, 8]); c.move_to(R[0], y); c.line_to(R[0] + (R[2] - R[0]) * eout(k), y); c.stroke(); c.set_dash([])
        if v > .5: text(c, lab, R[0] + 10, y - 14, 26, col, k, "bold", "l")
        else: text(c, lab, R[2] - 10, y + 36, 26, col, k, "bold", "r")
    kr = x.k(x.ws("rukta") - .03, .15)
    for u, v in ((.8, .86), (.45, .16)):
        if kr > 0:
            cx = R[0] + (R[2] - R[0]) * u; cy = R[3] - (R[3] - R[1]) * v
            c.arc(cx, cy, 30 + 4 * math.sin(x.T * 8), 0, 2 * math.pi); c.set_source_rgba(*GOLD, kr); c.set_line_width(5); c.stroke()
    pill(c, "YAHAN RUKTA YA PALATTA HAI", 540, 1245, kr, GOLD, INK, 28, 14)


DATA4 = series([(0, .5), (.12, .58), (.25, .44), (.38, .56), (.5, .46), (.6, .54), (.72, .47), (.85, .55), (1, .5)], 30, 414, .03)


def b4(x):
    c = x.c; steps(x, 4)
    header(c, "4  ASIAN SESSION RANGE", 1, x.T)
    kb = x.k(x.ws("range") - .05, .2)
    y_hi = R[3] - (R[3] - R[1]) * .64; y_lo = R[3] - (R[3] - R[1]) * .36
    if kb > 0:
        c.set_source_rgba(*SAFF, .16 * kb); c.rectangle(R[0], y_hi, (R[2] - R[0]) * eout(kb), y_lo - y_hi); c.fill()
        c.set_source_rgba(*SAFF, kb); c.set_line_width(3); c.rectangle(R[0], y_hi, (R[2] - R[0]) * eout(kb), y_lo - y_hi); c.stroke()
        text(c, "SUBAH KI RANGE", R[0] + 16, y_hi - 14, 26, SAFF, kb, "bold", "l")
    candles(c, R, DATA4, clamp(.3 + x.f * 1.1))
    pill(c, "BEECH MEIN BHATAKTA HAI", 540, 1245, x.k(x.ws("bhatakta") - .05, .1), SAFF, INK, 28, 14)


def b5(x):
    c = x.c; steps(x, 4)
    header(c, "KAB FAIL HOTA HAI", 1, x.T, DN)
    items = (("DIRECTION NAHI BATATI", "Upar jayega ya neeche, ye nahi", "direction", None),
             ("SIRF TAIYAARI", "Kahan dhyaan dena hai, ye batati hai", "taiyaari", "taiyaari"),
             ("STOP LOSS PHIR BHI ZAROORI", "Har trade mein automatic exit", "Stop", "zaroori"))
    for i, (s, sub, w, nxt) in enumerate(items):
        k = max(clamp(.5 + x.k(0, .1)) if i == 0 else 0, x.k(x.ws(w) - .03, .1))
        row(c, i, s, sub, k, x.k(x.ws(nxt) - .02, .1) if nxt else 0, 720, 150)


def b6(x):
    c = x.c; steps(x, 4)
    header(c, "SAVE KARO", clamp(.5 + x.k(0, .1)), x.T, TEAL)
    save_end(c, clamp(.6 + x.f * 4), 800, "JO BINA TAIYAARI KE TRADE LETA HAI", x.k(x.ws("bina") - .05, .12))
    for i in range(4):
        cx = 300 + i * 160; cy = 1180 + 8 * math.sin(x.T * 4 + i)
        c.arc(cx, cy, 26, 0, 2 * math.pi); c.set_source_rgba(*TEAL, 1); c.fill()
        c.set_source_rgba(*INK, 1); c.set_line_width(6); c.move_to(cx - 12, cy); c.line_to(cx - 3, cy + 9); c.line_to(cx + 13, cy - 9); c.stroke()


EP = {"voice": {"hi": "prep_hi"}, "cap": CAP, "icons": False, "tempo": {"hi": 1.07}, "gap": 0.25,
      "hook": {"hi": ["GOLD TRADE SE PEHLE", "SIRF 15 MINUTE, 4 CHECK"]},
      "foot": {"hi": "Example charts. Sirf education ke liye, financial advice nahi."},
      "glow": {"hi": ((0.95, 0.75, 0.2), (0.85, 0.3, 0.25))},
      "layout": ["gold"] * 7, "beats": [b0, b1, b2, b3, b4, b5, b6], "alive": True}

"""XAU HINDI: 6 mahine nahi, 100 trades (remake of @agora.circle DeO9N9dB380, 37,098 shares / 123,187 likes, 1.96M views).
Same structure: hook (not 6 months, 100 documented trades), watching the market for 6 months is no achievement, the
question: what did 100 trades teach you (journaled, mistakes repeated, rules broken), treat every trade as data,
measure practice not time, target the next 100 trades. Our version: a counter 0 to 100 as trade cards fly into a
diary, each card has 4 boxes (setup, entry reason, result in R, rule followed), at 100 the diary opens into a bar chart
(one setup wins, one mistake repeated 23 times, example numbers), the mistake gets crossed out; honest line: small lot
or demo, 1% risk max. Bunty voice (lesson)."""
import math
from split import series, candles, text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.hikit import SAFF, TEAL, CARD, PAPER, header, save_end, row

CAP = {"hi": [
 "Better trader banne ke liye 6 mahine nahi, 100 trades chahiye. Lekin ek shart ke saath.",
 "6 mahine sirf chart dekhna koi achievement nahi. Sawaal ye hai, 100 trades se tumne kya seekha?",
 "Shart ye hai: har trade journal mein likho. Journal yaani trading ki diary.",
 "Har trade mein 4 cheezein: setup kya tha, entry kyun li, result kitne R, aur rule follow hua ya nahi. R yaani jitna risk liya, uska kitna guna.",
 "100 trades ke baad diary khol kar dekho. Ek setup baar baar jeet raha hai, aur ek galti 23 baar repeat hui.",
 "Bas wahi galti kaat do, aur jeetne wala setup rakho. Yahi data tumhe better trader banata hai.",
 "Dhyan rakho: in 100 trades mein lot chhota rakho, ya demo par karo, aur har trade mein risk 1 percent se zyada nahi.",
 "Save karo, aur us dost ko bhejo jo saal bhar se bina diary ke trade kar raha hai."]}

INKP = (0.16, 0.13, 0.1)


def diary(c, x, y, k, openk=0.0, s=1.0):
    """a closed diary that can open (openk 0..1)"""
    if k <= 0: return
    c.save(); c.translate(x, y); sc = s * eob(k); c.scale(sc, sc)
    w = 300 + 300 * eout(openk)
    rr(c, -w / 2 - 10, -190, w + 20, 380, 18); c.set_source_rgba(0.55, 0.25, 0.12, 1); c.fill()
    rr(c, -w / 2, -180, w, 360, 12); c.set_source_rgba(*PAPER, 1); c.fill()
    for i in range(9):
        c.set_source_rgba(0.6, 0.7, 0.85, 0.5); c.set_line_width(2); c.move_to(-w / 2 + 20, -130 + i * 36); c.line_to(w / 2 - 20, -130 + i * 36); c.stroke()
    if openk < 0.5:
        text(c, "TRADING", 0, -40, 52, INKP, 1 - openk * 2, "anton"); text(c, "DIARY", 0, 30, 64, (0.75, 0.3, 0.1), 1 - openk * 2, "anton")
    else:
        c.set_source_rgba(0.45, 0.3, 0.2, 1); c.set_line_width(4); c.move_to(0, -180); c.line_to(0, 180); c.stroke()
    c.restore()


def tcard(c, x, y, k, a=1.0, sc=1.0, fill=4, res="+2R", ok=True):
    """a trade card with 4 boxes"""
    if k <= 0: return
    c.save(); c.translate(x, y); s = sc * eob(min(1, k)); c.scale(s, s)
    rr(c, -230, -150, 460, 300, 22); c.set_source_rgba(*CARD, 0.97 * a); c.fill_preserve(); c.set_source_rgba(*SAFF, a); c.set_line_width(4); c.stroke()
    labs = [("SETUP", "RETEST"), ("ENTRY KYUN", "CLOSE UPAR"), ("RESULT", res), ("RULE", "YES" if ok else "NO")]
    for i, (l, v) in enumerate(labs):
        bx = -215 + (i % 2) * 220; by = -135 + (i // 2) * 140
        rr(c, bx, by, 210, 125, 14); c.set_source_rgba(0.13, 0.14, 0.2, a); c.fill()
        text(c, l, bx + 105, by + 38, 22, MUTED, a, "bold")
        if i < fill:
            col = WHITE if i < 2 else ((UP if res.startswith("+") else DN) if i == 2 else (TEAL if ok else DN))
            text(c, v, bx + 105, by + 96, 40, col, a, "anton", maxw=190)
    c.restore()


def counter(c, n, x, y, k, col=GOLD, size=150):
    if k <= 0: return
    text(c, str(int(n)), x, y, size, col, k, "anton")


def b0(x):
    c = x.c; header(c, "100 TRADES", clamp(.5 + x.k(0, .1)), x.T, SAFF)
    n = int(100 * ease(clamp(0.15 + x.f * 1.05)))
    diary(c, 540, 1040, 1, 0, 0.95)
    for i in range(3):   # cards fly into the diary in a loop, from both sides
        ph = (x.T * 1.2 + i / 3) % 1; sx = 150 if i % 2 else 930
        cx = sx + (540 - sx) * ease(ph); cy = 900 + (1040 - 900) * ease(ph)
        tcard(c, cx, cy, 1, 1 - ph * .8, 0.5 * (1 - 0.5 * ph))
    rr(c, 300, 720 - 120, 480, 150, 30); c.set_source_rgba(0.02, 0.02, 0.05, .8); c.fill()
    counter(c, n, 540, 740, 1, GOLD, 140)
    text(c, "/100", 760, 740, 50, MUTED, 1, "anton")
    ks = x.k(x.ws("shart"), .1)
    pill(c, "EK SHART KE SAATH", 540, 1220, ks, DN, WHITE, 32, 16)


def calendar(c, x, y, k, page, cross=0.0):
    if k <= 0: return
    c.save(); c.translate(x, y); s = eob(k); c.scale(s, s)
    rr(c, -170, -150, 340, 300, 20); c.set_source_rgba(*PAPER, 1); c.fill()
    rr(c, -170, -150, 340, 70, 20); c.set_source_rgba(*DN, 1); c.fill()
    months = ["JULY", "AUG", "SEPT", "OCT", "NOV", "DEC"]
    text(c, months[min(5, page)], 0, -100, 40, WHITE, 1, "anton")
    text(c, str(min(6, page + 1)), 0, 60, 110, INKP, 1, "anton")
    text(c, "MAHINA", 0, 120, 26, INKP, 1, "bold")
    if cross > 0:
        e = eout(cross); c.set_source_rgba(*DN, 1); c.set_line_width(14)
        c.move_to(-180, -160); c.line_to(-180 + 360 * e, -160 + 320 * e); c.stroke()
    c.restore()


def eyes_face(c, x, y, T, k):
    """a tired face staring at a screen"""
    if k <= 0: return
    c.save(); c.translate(x, y); s = eob(k); c.scale(s, s)
    c.arc(0, 0, 60, 0, 2 * math.pi); c.set_source_rgba(0.86, 0.62, 0.42, 1); c.fill()
    c.arc(0, -28, 56, math.pi * 1.05, math.pi * 1.95); c.set_source_rgba(.12, .1, .1, 1); c.fill()
    look = 8 * math.sin(T * 6)
    for ex in (-22, 22):
        c.arc(ex, -2, 12, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 1); c.fill()
        c.arc(ex + look * .5, -2, 5, 0, 2 * math.pi); c.set_source_rgba(0, 0, 0, 1); c.fill()
        c.set_source_rgba(.4, .25, .3, .7); c.set_line_width(3); c.arc(ex, 12, 10, .2, math.pi - .2); c.stroke()   # eye bags
    c.set_source_rgba(.25, .05, .05, 1); c.set_line_width(5); c.move_to(-14, 30); c.line_to(14, 30); c.stroke()
    c.restore()


def b1(x):
    c = x.c; header(c, "6 MAHINE CHART DEKHA", 1, x.T, DN)
    page = int(clamp(x.f * 1.6) * 6)
    calendar(c, 300, 820, clamp(.5 + x.k(0, .1)), page, x.k(x.ws("achievement"), .12))
    # a small screen with a moving chart and the face staring at it
    rr(c, 560, 690, 380, 260, 18); c.set_source_rgba(.05, .06, .09, 1); c.fill_preserve(); c.set_source_rgba(*TEAL, .9); c.set_line_width(3); c.stroke()
    d = series([(0, .4), (.3, .7), (.6, .3), (1, .6)], 18, int(x.T * 2) % 7 + 90, .03)
    candles(c, (580, 710, 920, 930), d, 1)
    eyes_face(c, 750, 1080, x.T, 1)
    kq = x.k(x.ws("seekha") - .05, .1)
    pill(c, "100 TRADES SE KYA SEEKHA?", 540, 1220, kq, GOLD, INK, 32, 16)


def b2(x):
    c = x.c; header(c, "SHART: JOURNAL", 1, x.T, TEAL)
    ko = x.k(x.ws("Journal", 1), .25)
    diary(c, 540, 900, clamp(.5 + x.k(0, .1)), ko, 1.0)
    kw = x.k(x.ws("likho") - .03, .1)
    if kw > 0 and ko <= 0:   # a pen writing on the cover
        px = 420 + 240 * ((x.T * 1.5) % 1); py = 980 + 10 * math.sin(x.T * 20)
        c.save(); c.translate(px, py); c.rotate(-0.7)
        rr(c, -8, -110, 16, 110, 6); c.set_source_rgba(*SAFF, kw); c.fill(); c.restore()
    if ko > 0:
        for i in range(3):
            kk = clamp(ko * 2 - i * .3)
            text(c, ["TRADE 1: +1R", "TRADE 2: -1R", "TRADE 3: +2R"][i], 400, 820 + i * 70, 34, (UP if i != 1 else DN), kk, "anton")
    pill(c, "JOURNAL = TRADING KI DIARY", 540, 1200, x.k(x.ws("diary"), .1), TEAL, INK, 32, 16)


def b3(x):
    c = x.c; header(c, "HAR TRADE: 4 CHEEZEIN", 1, x.T, SAFF)
    fill = sum(1 for w in ("setup", "entry", "result", "rule") if x.k(x.ws(w), .05) > 0)
    tcard(c, 540, 830, clamp(.5 + x.k(0, .1)), 1, 1.35, fill)
    kr = x.k(x.ws("yaani") - .03, .1)
    if kr > 0:   # R explained: a risk block and 2 of them stacked
        rr(c, 230, 1080, 120, 60, 10); c.set_source_rgba(*DN, kr); c.fill(); text(c, "1R = RISK", 290, 1175, 34, DN, kr, "anton")
        for i in range(2):
            kk = clamp(kr * 2 - i * .4)
            rr(c, 560 + i * 130, 1080, 120, 60, 10); c.set_source_rgba(*UP, kk); c.fill()
        text(c, "+2R = RISK KA 2 GUNA", 690, 1175, 34, UP, kr, "anton")


def b4(x):
    c = x.c; header(c, "100 TRADES KE BAAD", 1, x.T, GOLD)
    diary(c, 540, 920, 1, 1, 1.25)
    base = 1110
    kw = x.k(x.ws("setup") - .05, .3); km = x.k(x.ws("galti") - .03, .35)
    # bars inside the open diary
    bars = [("RETEST", 31, TEAL, kw), ("BREAKOUT", 9, MUTED, kw * .8), ("STOP HATAYA", 23, DN, km), ("JALDI EXIT", 7, MUTED, km * .8)]
    for i, (lab, v, col, k) in enumerate(bars):
        if k <= 0: continue
        bx = 250 + i * 150; hh = 8 * v * eout(k)
        rr(c, bx, base - hh, 100, hh, 10); c.set_source_rgba(*col, 0.95); c.fill()
        text(c, str(int(v * eout(k))), bx + 50, base - hh - 14, 40, col, 1, "anton")
        text(c, lab, bx + 50, base + 34, 20, INKP, 1, "bold", maxw=140)
    pill(c, "23 BAAR WAHI GALTI", 540, 1230, x.k(x.ws("repeat"), .1), DN, WHITE, 30, 14)


def b5(x):
    c = x.c; header(c, "GALTI KAATO", 1, x.T, DN)
    diary(c, 540, 920, 1, 1, 1.25)
    base = 1110
    kx = x.k(x.ws("kaat"), .15); kg = x.k(x.ws("jeetne"), .15)
    bars = [("RETEST", 31, TEAL), ("BREAKOUT", 9, MUTED), ("STOP HATAYA", 23, DN), ("JALDI EXIT", 7, MUTED)]
    for i, (lab, v, col) in enumerate(bars):
        bx = 250 + i * 150; hh = 8 * v
        if i == 2: hh *= 1 - 0.8 * eout(kx)
        if i == 0 and kg > 0:
            g = 0.5 + 0.5 * math.sin(x.T * 6); rr(c, bx - 8, base - hh - 8, 116, hh + 16, 14); c.set_source_rgba(*TEAL, 0.3 * kg * g); c.fill()
        rr(c, bx, base - hh, 100, hh, 10); c.set_source_rgba(*col, 0.95); c.fill()
        text(c, lab, bx + 50, base + 34, 20, INKP, 1, "bold", maxw=140)
    if kx > 0:
        e = eout(kx); c.set_source_rgba(*DN, 1); c.set_line_width(12)
        c.move_to(530, 880); c.line_to(530 + 160 * e, 880 + 230 * e); c.stroke()
    pill(c, "YAHI DATA = BETTER TRADER", 540, 1230, x.k(x.ws("data"), .1), TEAL, INK, 30, 14)


def b6(x):
    c = x.c; header(c, "DHYAN RAKHO", 1, x.T, SAFF)
    k1 = x.k(x.ws("lot"), .12); k2 = x.k(x.ws("demo"), .12); k3 = x.k(x.ws("risk"), .12)
    row(c, 0, "LOT CHHOTA RAKHO", "100 trades seekhne ke liye hain", clamp(.5 + x.k(0, .1)), k1, 740, 150)
    row(c, 1, "YA DEMO PAR KARO", "nakli paisa, asli chart", clamp(.3 + x.k(0, .1)), k2, 740, 150)
    row(c, 2, "RISK MAX 1% HAR TRADE", "$10,000 ke account par max $100", clamp(.1 + x.k(0, .1)), k3, 740, 150)


def b7(x):
    c = x.c; header(c, "NEXT 100 TRADES", clamp(.5 + x.k(0, .1)), x.T, TEAL)
    save_end(c, clamp(.6 + x.f * 4), 820, "JO BINA DIARY TRADE KARTA HAI", x.k(x.ws("bina") - .05, .12))
    n = int(100 * clamp(x.f * 1.2))
    counter(c, n, 540, 1180, 1, GOLD, 110); text(c, "/100", 720, 1180, 40, MUTED, 1, "anton")


EP = {"voice": {"hi": "hundred_hi"}, "cap": CAP, "icons": False, "tempo": {"hi": 1.15}, "gap": 0.15,
      "hook": {"hi": ["6 MAHINE NAHI", "100 TRADES CHAHIYE"]},
      "foot": {"hi": "Example numbers. Sirf education ke liye, financial advice nahi."},
      "glow": {"hi": ((1.0, 0.56, 0.16), (0.16, 0.78, 0.74))}, "music": "m07_indian_fusion.mp3",
      "layout": ["gold"] * 8, "beats": [b0, b1, b2, b3, b4, b5, b6, b7], "alive": True}

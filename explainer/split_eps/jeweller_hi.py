"""XAU HINDI: Jeweller ye 3 baatein nahi batayega (remake of @easyhaiifinance DRPN0GTiX1m, 39,732 shares / 26K likes,
1.17M views, Hindi original, 80 s, talking head with cut ins). Same structure: the promise (3 things that save you
thousands), 1) don't trust the quoted rate, call 3 to 4 local jewellers for the 22K and 24K rate including GST,
2) carat maths: 14K is about 58.5% gold but charged on a round 60, 3) at payment 'plus 3% GST': was it already in the
rate? take the bill breakdown and bargain the making charge, bonus: the hallmark. Ours: one bill that fills line by line
with numbered traps, phones calling 4 shops, a purity meter, the three BIS hallmark marks (BIS logo, purity grade like
22K916, a 6 character HUID). Dropped: the original's 'comment for PDF' and the app name. BIS lists 14K as 585 (58.5%),
the original said 58.3. No live prices on screen. Bunty voice (lesson)."""
import math
from split import text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.hikit import SAFF, TEAL, CARD, PAPER, header
from split_eps.kit import save_box
from split_eps.scripts28 import JEWELLER

CAP = {"hi": JEWELLER["cap"]}


def badge(c, n, x, y, k, col=SAFF):
    if k <= 0: return
    s = eob(k); c.save(); c.translate(x, y); c.scale(s, s)
    c.arc(0, 0, 46, 0, 2 * math.pi); c.set_source_rgba(*col, 1); c.fill()
    text(c, str(n), 0, 22, 60, INK, 1, "anton"); c.restore()


def b0(x):
    c = x.c; k = clamp(.15 + x.T * 2.5)
    c.save(); c.translate(540, 820); c.rotate(-.03 + .01 * math.sin(x.T * 2)); c.scale(eob(k), eob(k))
    rr(c, -300, -330, 600, 660, 18); c.set_source_rgba(*PAPER, 1); c.fill()
    text(c, "JEWELLERY BILL", 0, -260, 44, INK, 1, "anton")
    for i in range(3):
        y = -150 + i * 150; kk = clamp(x.T * 3 - .5 - i * .4)
        c.rectangle(-200, y - 12, 380, 22); c.set_source_rgba(.6, .6, .62, .6); c.fill()
        if kk > 0:
            c.save(); c.translate(-250, y); c.scale(eob(kk), eob(kk))
            c.arc(0, 0, 40, 0, 2 * math.pi); c.set_source_rgba(*DN, 1); c.fill()
            text(c, "?", 0, 20, 56, WHITE, 1, "anton"); c.restore()
    c.restore()
    pill(c, "3 BAATEIN", 540, 1230, x.k(x.ws("3"), .1), SAFF, INK, 34, 14)


def phone(c, x, y, k, T, i, best=0.0, kq=0.0):
    if k <= 0: return
    s = eob(k) * (1 + .03 * math.sin(T * 8 + i) * (kq < 1)); c.save(); c.translate(x, y); c.scale(s, s)
    rr(c, -80, -150, 160, 300, 22); c.set_source_rgba(.12, .13, .18, 1); c.fill_preserve()
    c.set_source_rgba(*(TEAL if best > 0 else (.4, .42, .5)), 1); c.set_line_width(4); c.stroke()
    text(c, f"SHOP {i + 1}", 0, -100, 26, WHITE, 1, "anton")
    L = [.92, .78, 1.0, .85][i]   # rate bar lengths: example quotes, shop 2 lowest
    rr(c, -55, -40, 110, 34, 6); c.set_source_rgba(.25, .26, .32, 1); c.fill()
    rr(c, -55, -40, 110 * L * eout(kq), 34, 6); c.set_source_rgba(*GOLD, 1); c.fill()
    text(c, "22K", -36, 28, 22, MUTED, kq, "bold"); text(c, "24K", 36, 28, 22, MUTED, kq, "bold")
    if best > 0:
        c.set_source_rgba(*TEAL, best); c.set_line_width(8); c.move_to(-26, 90); c.line_to(-6, 110); c.line_to(30, 70); c.stroke()
    c.restore()


def b1(x):
    c = x.c; badge(c, 1, 160, 480, x.k(0, .06))
    text(c, "RATE CROSS CHECK", 230, 500, 46, SAFF, x.k(0, .06), "anton", "l")
    kc = x.k(x.ws("call"), .2); kq = x.k(x.ws("rate", 1), .25)
    for i in range(4):
        phone(c, 205 + i * 208, 860, clamp(x.f * 5 - i * .4), x.T, i, kq if i == 1 else 0, kq)
    pill(c, "AANKH BAND KARKE BHAROSA NAHI", 540, 620, x.k(x.ws("aankh"), .1) * (1 - kc), DN, WHITE, 28, 12)
    pill(c, "3, 4 SHOPS KO CALL", 540, 620, kc * (1 - kq), TEAL, INK, 28, 12)
    pill(c, "22K + 24K RATE, GST KE SAATH", 540, 620, kq, GOLD, INK, 28, 12)
    text(c, "Example: bars = shops ke quote", 540, 1070, 22, MUTED, kq, "bold")


def b2(x):
    c = x.c; badge(c, 2, 160, 480, x.k(0, .06))
    text(c, "CARAT KA HISAAB", 230, 500, 46, SAFF, x.k(0, .06), "anton", "l")
    k1 = x.k(x.ws("14"), .3); k2 = x.k(x.ws("60"), .3)
    x0, x1, y = 140, 900, 820; W = x1 - x0
    rr(c, x0, y - 50, W, 100, 20); c.set_source_rgba(.08, .09, .13, 1); c.fill_preserve(); c.set_source_rgba(1, 1, 1, .3); c.set_line_width(3); c.stroke()
    w = W * .585 * eout(k1); rr(c, x0 + 6, y - 44, max(4, w - 6), 88, 16); c.set_source_rgba(*GOLD, 1); c.fill()
    text(c, f"14K = {58.5 * eout(k1):.1f}% SONA", x0 + 20, y + 120, 40, GOLD, k1, "anton", "l")
    if k2 > 0:
        xa = x0 + W * .585; xb = xa + W * .015 * eout(k2) + 26 * eout(k2)
        c.rectangle(xa, y - 44, xb - xa, 88); c.set_source_rgba(*DN, .85); c.fill()
        c.set_source_rgba(*DN, 1); c.set_line_width(4); c.move_to(xb, y - 80); c.line_to(xb, y + 60); c.stroke()
        pill(c, "CHARGE 60% PE", xb + 40, y - 110, k2, DN, WHITE, 28, 12)
        pill(c, "1.5% SEEDHA NUKSAAN", 540, 1060, x.k(x.ws("nuksaan"), .1), DN, WHITE, 32, 14)
    for v in (0, 50, 100):
        text(c, str(v), x0 + W * v / 100, y + 80, 22, MUTED, 1, "bold")


def bill(c, k, rows, y0=640, T=0):
    """rows: list of (label, value text, colour, k)"""
    if k <= 0: return
    c.save(); c.translate(540, 0); c.scale(eob(k), 1)
    rr(c, -330, y0 - 60, 660, 120 + 110 * max(1, len(rows)), 18); c.set_source_rgba(*PAPER, 1); c.fill()
    text(c, "BILL", 0, y0 - 6, 40, INK, 1, "anton")
    for i, (lab, val, col, kk) in enumerate(rows):
        if kk <= 0: continue
        y = y0 + 90 + i * 110; dx = 40 * (1 - eout(kk))
        text(c, lab, -290 + dx, y, 40, col, kk, "anton", "l")
        text(c, val, 290 + dx, y, 40, col, kk, "anton", "r")
        c.rectangle(-290, y + 28, 580, 2); c.set_source_rgba(.5, .5, .5, .4 * kk); c.fill()
    c.restore()


def b3(x):
    c = x.c; badge(c, 3, 160, 480, x.k(0, .06))
    text(c, "GST DOBARA?", 230, 500, 46, SAFF, x.k(0, .06), "anton", "l")
    kg = x.k(x.ws("GST"), .2); kq = x.k(x.ws("Poochho"), .2)
    bill(c, 1, [("BATAYA RATE", "Rs 100", INK, x.k(0, .1)), ("PLUS 3% GST", "Rs 3", DN, kg)], 640)
    if kq > 0:
        s = eob(kq) * (1 + .05 * math.sin(x.T * 6)); c.save(); c.translate(540, 1080); c.scale(s, s)
        rr(c, -330, -60, 660, 120, 24); c.set_source_rgba(*SAFF, 1); c.fill()
        text(c, "RATE MEIN GST THA YA NAHI?", 0, 18, 40, INK, 1, "anton", maxw=620); c.restore()
    text(c, "Example numbers", 540, 1180, 22, MUTED, kg, "bold")


def b4(x):
    c = x.c; header(c, "BILL KA BREAKDOWN", x.k(0, .06), x.T, SAFF, 470)
    ks, km, kg = x.k(x.ws("sona"), .15), x.k(x.ws("making"), .15), x.k(x.ws("GST"), .15)
    kb = x.k(x.ws("mol"), .25)
    bill(c, 1, [("SONA", "ALAG", INK, ks), ("MAKING (BANWAI)", "ALAG", (.75, .35, .05), km), ("GST 3%", "ALAG", DN, kg)], 620)
    if kb > 0:   # the making line gets a bargain arrow
        y = 620 + 90 + 110
        c.set_source_rgba(*TEAL, kb); c.set_line_width(8)
        c.move_to(850, y - 60); c.line_to(850, y - 60 + 90 * eout(kb)); c.stroke()
        c.move_to(825, y + 5); c.line_to(850, y + 35); c.line_to(875, y + 5); c.stroke()
        pill(c, "MOL BHAAV KARO", 540, 1140, kb, TEAL, INK, 32, 14)


def b5(x):
    c = x.c; header(c, "BONUS: HALLMARK", x.k(0, .06), x.T, GOLD, 470)
    kb, kp, kh = x.k(x.ws("BIS"), .2), x.k(x.ws("purity"), .2), x.k(x.ws("HUID"), .2)
    for i, (kk, lab) in enumerate(((kb, "BIS KA NISHAAN"), (kp, "PURITY"), (kh, "HUID"))):
        kc = max(kk, x.k(i * .05, .08))
        if kc <= 0: continue
        xx = 220 + i * 320; s = eob(kc) * (1 + .06 * math.sin(x.T * 6) * (0 < kk < 1)); c.save(); c.translate(xx, 760); c.scale(s, s)
        rr(c, -130, -110, 260, 220, 20); c.set_source_rgba(*CARD, 1); c.fill_preserve(); c.set_source_rgba(*GOLD, .8); c.set_line_width(4); c.stroke()
        if i == 0:
            c.move_to(-60, 50); c.line_to(0, -60); c.line_to(60, 50); c.close_path(); c.set_source_rgba(*GOLD, 1); c.set_line_width(8); c.stroke()
            text(c, "BIS", 0, 34, 34, GOLD, 1, "anton")
        elif i == 1:
            text(c, "22K916", 0, 22, 56, GOLD, 1, "anton")
        else:
            text(c, "AB12C3", 0, 22, 56, GOLD, 1, "anton")
        c.restore()
        text(c, lab, xx, 920, 30, WHITE, kk, "anton")
    pill(c, "HAR GEHNE KA APNA 6 AKSHAR KA CODE", 540, 1030, x.k(x.ws("apna"), .1), TEAL, INK, 28, 12)
    text(c, "Example code", 540, 1100, 22, MUTED, kh, "bold")


def b6(x):
    c = x.c
    for i, s in enumerate(("RATE CROSS CHECK", "CARAT KA HISAAB", "GST RATE MEIN THA?")):
        y = 520 + i * 105; k = clamp(.3 + x.f * 4 - i * .3)
        badge(c, i + 1, 190, y, k); text(c, s, 260, y + 18, 46, WHITE, k, "anton", "l")
    save_box(c, x.k(x.ws("Save"), .1), 1010)


EP = {"voice": {"hi": "jeweller_hi"}, "cap": CAP, "icons": False, "tempo": {"hi": 1.12}, "gap": 0.22,
      "hook": {"hi": ["SONA LENE JAA RAHE HO?", "YE 3 BAATEIN JEWELLER NAHI BATAYEGA"]},
      "foot": {"hi": "Sirf education ke liye, financial advice nahi."},
      "glow": {"hi": ((1.0, 0.56, 0.16), (0.16, 0.78, 0.74))}, "music": "m05_ambient_piano.mp3",
      "layout": ["gold"] * 7, "beats": [b0, b1, b2, b3, b4, b5, b6], "alive": True}

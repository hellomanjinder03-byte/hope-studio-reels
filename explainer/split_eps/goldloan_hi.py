"""XAU HINDI: girvi sona neelaam (remake of the structure of @tradinggaintg DgfLyAoxTni, 129,923 shares / 97,007 likes,
5.6M views): news hook (auction notices) -> who issued them -> how a gold loan works (toy numbers) -> gold fell about
28% from the January high -> loan now bigger than the gold, LTV broken -> margin call, pay or lose the gold ->
3 things to do today -> save + share with whoever took a gold loan.
Facts checked 20 Dec 2026: DCB Bank auction notices for 10 and 11 Dec after Bajaj Finance and Fedbank Financial
Services (Business Standard, 2 Dec 2026); 24k gold in India about 28 to 29% below its January 2026 peak in mid December
(Economic Times); RBI LTV cap 85% for gold loans up to Rs 2.5 lakh (RBI directions, from 1 Apr 2026)."""
import math
from split import series, candles, text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.hikit import SAFF, TEAL, fmt, header, gavel, bank, bar_gold, money_bar, row, phone, notice, save_end

CAP = {"hi": [
 "Bank girvi rakha sona neelaam kar rahe hain. Notice akhbaar mein chhap rahe hain.",
 "DCB Bank, Bajaj Finance aur Fedbank ne gold auction ke notice nikaale hain.",
 "Maan lo sona ek lakh ka, us par pachaasi hazaar ka loan liya.",
 "Ab sona January ke high se lagbhag 28 percent gira. Tumhara sona ab 72 hazaar ka.",
 "Loan sone se zyada ho gaya. Yaani LTV, loan aur sone ka ratio, limit se bahar.",
 "Tab margin call aata hai: aur paisa jama karo, ya loan chukao. Warna sona neelaam.",
 "Gold loan liya hai? Ek, LTV check karo. Do, branch se baat karo. Teen, thoda paisa ya sona jama karo.",
 "Save karo, aur us dost ko share karo jisne gold loan liya hai."]}

BASE = 1180


def ingots(c, cx, cy, n, k, s=0.9, T=0):
    for i in range(n):
        kk = clamp(k * n - i)
        if kk <= 0: continue
        bar_gold(c, cx - 70 * (n - 1) / 2 + 70 * i, cy - 30 * (1 - eout(kk)) + 3 * math.sin(T * 3 + i), s)


def b0(x):
    c = x.c
    header(c, "GOLD LOAN ALERT", clamp(.5 + x.k(0, .1)), x.T)
    ingots(c, 540, 1110, 5, clamp(.4 + x.f * 2), 1.0, x.T)
    kn = clamp(.35 + x.k(0, .2))
    c.save(); c.translate(540, 840); c.rotate(-0.03 + 0.01 * math.sin(x.T * 2))
    rr(c, -390, -190, 780, 330, 14); c.set_source_rgba(.95, .92, .84, kn); c.fill()
    text(c, "PUBLIC NOTICE", 0, -120, 54, INK, kn, "anton")
    text(c, "GOLD JEWELLERY AUCTION", 0, -70, 30, DN, kn, "bold")
    for i in range(5):
        rr(c, -330, -30 + i * 30, 660 * (0.6 + 0.4 * ((i * 37) % 10) / 10) * clamp(x.f * 3 - i * .2), 12, 6)
        c.set_source_rgba(.6, .56, .48, kn); c.fill()
    c.restore()
    gavel(c, 840, 990, x.k(x.ws("neelaam") - .1, .1), 0.9, x.k(x.ws("neelaam"), .12))
    pill(c, "AKHBAAR MEIN NOTICE", 540, 1240, x.k(x.ws("akhbaar"), .1), SAFF, INK, 30, 14)


def b1(x):
    c = x.c
    header(c, "AUCTION NOTICES", 1, x.T)
    for i, (w, nm, sub) in enumerate((("DCB", "DCB BANK", "NEELAAMI 10 AUR 11 DEC"), ("Bajaj", "BAJAJ FINANCE", "NOTICE PEHLE HI"),
                                       ("Fedbank", "FEDBANK FINANCIAL", "NOTICE PEHLE HI"))):
        k = max(x.k(x.ws(w) - .04, .12), clamp(.4 + x.k(0, .1)) if i == 0 else 0)
        notice(c, 520, 700 + i * 170, k, nm, sub, x.k(x.ws(w) + .06, .1))
    text(c, "Source: Business Standard, 2 Dec 2026", 540, 1235, 22, MUTED, x.k(.2, .1))


def b2(x):
    c = x.c
    header(c, "GOLD LOAN KAISE CHALTA HAI", 1, x.T)
    ks = clamp(.4 + x.k(0, .15)); kl = x.k(x.ws("pachaasi") - .02, .2)
    money_bar(c, 330, BASE, 190, 420, GOLD, "TUMHARA SONA", 100000 * clamp(ks * 1.2), ks)
    money_bar(c, 750, BASE, 190, 357, (0.78, 0.8, 0.86), "LOAN", 85000 * clamp(kl * 1.2), kl)
    bank(c, 750, 640, x.k(x.ws("loan") - .1, .15), 0.8)
    ka = x.k(x.ws("pachaasi"), .25)
    if ka > 0:   # the gold slides toward the bank
        bar_gold(c, 330 + 330 * eout(ka), 700 - 40 * math.sin(math.pi * ka), 0.8)
    pill(c, "85% TAK LOAN", 540, 1250, x.k(.75, .1), TEAL, INK, 28, 14)


def b3(x):
    c = x.c
    header(c, "SONA GIRA", 1, x.T, DN)
    kd = clamp(.12 + x.k(.02, .5))
    pts = [(0, .95), (.15, .82), (.3, .86), (.45, .62), (.6, .66), (.8, .42), (1, .3)]
    x0, y0, x1, y1 = 120, 600, 560, 1120
    c.set_source_rgba(*DN, 1); c.set_line_width(7)
    n = max(2, int(60 * clamp(.25 + kd)))
    for i in range(n + 1):
        u = i / 60
        for j in range(len(pts) - 1):
            if pts[j][0] <= u <= pts[j + 1][0]:
                v = pts[j][1] + (pts[j + 1][1] - pts[j][1]) * (u - pts[j][0]) / (pts[j + 1][0] - pts[j][0]); break
        (c.move_to if i == 0 else c.line_to)(x0 + (x1 - x0) * u, y1 - (y1 - y0) * v)
    c.stroke()
    text(c, "JAN HIGH", x0 + 10, y0 + 10, 26, WHITE, 1, "bold", "l")
    pc = 28 * eout(kd)
    rr(c, 170, 1150, 340, 96, 16); c.set_source_rgba(.25, .06, .08, .95); c.fill()
    text(c, f"-{pc:.0f}%", 340, 1222, 72, DN, 1, "anton")
    v = 100000 - 28000 * eout(x.k(x.ws("72") - .05, .3))
    money_bar(c, 780, BASE, 190, 420 * v / 100000, GOLD, "TUMHARA SONA", v, 1)


def b4(x):
    c = x.c
    header(c, "LOAN > SONA", 1, x.T, DN)
    money_bar(c, 300, BASE, 170, 302, GOLD, "SONA", 72000, 1)
    money_bar(c, 560, BASE, 170, 357, DN, "LOAN", 85000, 1)
    kg = x.k(x.ws("zyada"), .15)
    if kg > 0:
        c.set_source_rgba(*DN, kg); c.set_line_width(4); c.set_dash([10, 6])
        c.move_to(400, BASE - 302); c.line_to(400, BASE - 302 - 55 * eout(kg)); c.line_to(475, BASE - 357); c.stroke(); c.set_dash([])
        pill(c, "13,000 KAM", 300, BASE - 440, kg, DN, WHITE, 26, 12)
    # LTV meter: needle from 85% to 118%
    cx, cy, R = 815, 900, 120; kl = x.k(x.ws("LTV"), .12); km = x.k(x.ws("limit") - .1, .35)
    if kl > 0:
        c.set_line_width(22)
        c.set_source_rgba(.2, .6, .4, kl); c.arc(cx, cy, R, math.pi, math.pi * 1.7); c.stroke()
        c.set_source_rgba(*DN, kl); c.arc(cx, cy, R, math.pi * 1.7, math.pi * 2); c.stroke()
        val = 85 + 33 * eout(km) + (1.5 * math.sin(x.T * 18) if km >= 1 else 0)
        ang = math.pi + math.pi * min(val, 125) / 125
        c.set_source_rgba(*WHITE, kl); c.set_line_width(7); c.move_to(cx, cy); c.line_to(cx + (R - 10) * math.cos(ang), cy + (R - 10) * math.sin(ang)); c.stroke()
        text(c, f"LTV {val:.0f}%", cx, cy + 66, 44, DN if val > 86 else WHITE, kl, "anton")
        text(c, "LOAN / SONA", cx, cy + 104, 24, MUTED, kl, "bold")
        text(c, "LIMIT 85%", cx, cy - R - 26, 24, WHITE, kl, "bold")


def b5(x):
    c = x.c
    header(c, "MARGIN CALL", 1, x.T, DN)
    phone(c, 540, 770, clamp(.4 + x.k(0, .12)), x.T, "MARGIN CALL", "Gold loan limit ke paar")
    for i, (w, s) in enumerate((("paisa", "AUR PAISA JAMA"), ("chukao", "LOAN CHUKAO"))):
        k = x.k(x.ws(w) - .05, .12); xx = 300 + 480 * i
        if k <= 0: continue
        rr(c, xx - 200, 960, 400, 110, 20); c.set_source_rgba(.08, .09, .13, .95 * k); c.fill_preserve(); c.set_source_rgba(*SAFF, k); c.set_line_width(3); c.stroke()
        text(c, s, xx, 1030, 38, WHITE, k, "anton")
    text(c, "YA", 540, 1030, 34, SAFF, x.k(x.ws("chukao") - .05, .1), "anton")
    kd = clamp(x.f * 1.1); rr(c, 200, 1110, 680, 18, 9); c.set_source_rgba(.2, .2, .25, 1); c.fill()
    rr(c, 200, 1110, 680 * (1 - kd), 18, 9); c.set_source_rgba(*DN, 1); c.fill()
    text(c, "DEADLINE", 200, 1100, 22, DN, 1, "bold", "l")
    kw = x.k(x.ws("Warna"), .1)
    gavel(c, 830, 1190, kw, 0.6, x.k(x.ws("neelaam"), .1))
    pill(c, "WARNA NEELAAM", 470, 1215, kw, DN, WHITE, 30, 14)


def b6(x):
    c = x.c
    header(c, "AAJ HI YE 3 KAAM", 1, x.T, TEAL)
    items = (("LTV CHECK KARO", "Loan / aaj ke sone ki value", "Ek", "Do"),
             ("BRANCH SE BAAT KARO", "Lender ko aaj hi call", "Do", "Teen"),
             ("PAISA YA SONA JAMA KARO", "Neelaami taal do", "Teen", "jama"))
    for i, (s, sub, w, nxt) in enumerate(items):
        k = max(clamp(.5 + x.k(0, .1)) * .6, x.k(x.ws(w), .1)) if i == 0 else max(x.k(.02 + i * .04, .1) * .6, x.k(x.ws(w), .1))
        row(c, i, s, sub, k, x.k(x.ws(nxt) - .02, .1), 720, 150)


def b7(x):
    c = x.c
    header(c, "SAVE KARO", clamp(.5 + x.k(0, .1)), x.T, TEAL)
    ingots(c, 540, 1180, 3, 1, 0.8, x.T)
    save_end(c, clamp(.6 + x.f * 4), 800, "JISNE GOLD LOAN LIYA HAI", x.k(x.ws("jisne") - .05, .12))


EP = {"voice": {"hi": "goldloan_hi"}, "cap": CAP, "icons": False,
      "hook": {"hi": ["GIRVI RAKHA SONA", "NEELAAM HO RAHA HAI"]},
      "foot": {"hi": "Example numbers. Sirf education ke liye, financial advice nahi."},
      "glow": {"hi": ((1.0, 0.56, 0.16), (0.85, 0.2, 0.3))},
      "layout": ["gold"] * 8, "beats": [b0, b1, b2, b3, b4, b5, b6, b7], "alive": True}

"""XAU HINDI: Locker mein sona poora safe hai? (remake of @generous_gyan DgAPA81SuTS, 435,575 shares / 524,285 likes,
22.5M views, 64 s talking head; same story by rajtalksmoney DXWLUhojYZE, 158,052 shares). Same structure: gold at home =
theft fear; bank locker = the bank is liable only up to 100 times the yearly rent (2,000 rent = 2 lakh) however much
sits inside; the 'smart' way: pledge it for a gold overdraft, the bank values it and gives a limit, the gold is the
bank's responsibility, interest only on what you draw. Ours: no celebrity, a vault with a cover sticker, two bars
(cover vs inside), the bank scale and a limit meter, then the honest part the original skips (it is a loan: a fee,
margin call, auction when gold falls; link to goldloan_hi). Facts checked 31 Dec 2026: RBI locker rules (Aug 2021,
in force Jan 2022): liability up to 100 times the annual rent for fire, theft, burglary, building collapse or employee
fraud; RBI gold loan directions (June 2025, from 1 Apr 2026): LTV up to 85% for loans up to 2.5 lakh, 80% for 2.5 to
5 lakh, 75% above 5 lakh. Bunty voice, saffron and teal look."""
import math
from split import text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.hikit import SAFF, TEAL, CARD, PAPER, header, bar_gold, gavel, bank, fmt
from split_eps.kit import save_box
from split_eps.kit30 import counter, guy, plan_row, chart_line
from arena import stamp
from split_eps.scripts31 import LOCKER

CAP = {"hi": LOCKER["cap"]}


def card(c, y0=560, y1=1260):
    rr(c, 110, y0, 840, y1 - y0, 24); c.set_source_rgba(*CARD, .92); c.fill_preserve(); c.set_source_rgba(*TEAL, .35); c.set_line_width(2.5); c.stroke()


def vault(c, x, y, k, T, open_=0.0, s=1.0):
    """a round vault door; open_ swings the wheel"""
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(s * eob(k), s * eob(k))
    rr(c, -170, -170, 340, 340, 30); c.set_source_rgba(.32, .34, .40, 1); c.fill()
    c.arc(0, 0, 140, 0, 2 * math.pi); c.set_source_rgba(.55, .58, .65, 1); c.fill()
    c.arc(0, 0, 140, 0, 2 * math.pi); c.set_source_rgba(.25, .26, .3, 1); c.set_line_width(8); c.stroke()
    a0 = T * .8 + open_ * 3
    c.set_source_rgba(.2, .2, .24, 1); c.set_line_width(14); c.set_line_cap(1)
    for i in range(3):
        a = a0 + i * math.pi / 3
        c.move_to(-70 * math.cos(a), -70 * math.sin(a)); c.line_to(70 * math.cos(a), 70 * math.sin(a)); c.stroke()
    c.arc(0, 0, 22, 0, 2 * math.pi); c.fill()
    c.restore()


def jewels(c, x, y, k, T, n=7):
    for i in range(n):
        kk = clamp(k * n - i)
        if kk <= 0: continue
        a = i * 0.9 + T
        c.arc(x + (i - n / 2) * 34, y - 30 * eob(kk) + 4 * math.sin(a), 16, 0, 2 * math.pi); c.set_source_rgba(*GOLD, 1); c.fill()
        c.arc(x + (i - n / 2) * 34, y - 30 * eob(kk) + 4 * math.sin(a), 16, 0, 2 * math.pi); c.set_source_rgba(.7, .45, .08, 1); c.set_line_width(3); c.stroke()


def b0(x):
    c, T = x.c, x.T
    card(c)
    vault(c, 380, 900, 1, T)
    rr(c, 280, 1110, 200, 60, 12); c.set_source_rgba(*SAFF, 1); c.fill()
    text(c, "100 x KIRAYA", 380, 1150, 30, INK, 1, "anton")
    v = 2000000 * eout(clamp(.3 + T / 3))
    counter(c, "ANDAR", 760, 780, 40, MUTED, 1)
    counter(c, f"{fmt(v)}", 760, 860, 62, GOLD, 1)
    jewels(c, 760, 960, clamp(.4 + T / 2), T, 5)
    pill(c, "COVER SIRF 100 x KIRAYA", 650, 1215, clamp(.3 + x.k(x.ws("100"), .1)), DN, WHITE, 28, 12)


def b1(x):
    c, T = x.c, x.T
    card(c)
    k2 = clamp(.3 + x.k(x.ws("2,000"), .1))
    text(c, "KIRAYA 2,000  x 100", 540, 660, 46, WHITE, k2, "anton")
    base = 1180
    kb = x.k(x.ws("2", 1), .2)
    ki = clamp(.6 + x.f * 2)
    for i, (lab, v, col, kk) in enumerate((("BANK DEGA", 200000, SAFF, kb), ("ANDAR", 2000000, GOLD, ki))):
        bx = 330 + i * 420; h = 420 * (v / 2000000) * eout(kk)
        if kk > 0:
            rr(c, bx - 100, base - max(10, h), 200, max(10, h), 14); c.set_source_rgba(*col, .92); c.fill()
            text(c, fmt(v * eout(kk)), bx, base - max(10, h) - 20, 44, WHITE, kk, "anton")
        text(c, lab, bx, base + 50, 34, col, 1, "anton")
    # thief shadow and fire
    kt = x.k(x.ws("chori"), .1)
    if kt > 0:
        for i in range(5):
            fx = 540 + 20 * math.sin(T * 9 + i); fy = 760 - 10 * i
            c.arc(fx + i * 8 - 20, fy + 20, 26 - 4 * i, 0, 2 * math.pi); c.set_source_rgba(1, .45 + .08 * i, .1, .8 * kt); c.fill()
        pill(c, "CHORI, AAG", 540, 840, kt, DN, WHITE, 26, 12)


def b2(x):
    c, T = x.c, x.T
    card(c)
    header(c, "GOLD OVERDRAFT", clamp(.4 + x.k(0, .1)), T, TEAL, 650)
    # scale
    ks = clamp(.3 + x.k(x.ws("tolta"), .1)); tilt = .12 * math.sin(T * 2) * (1 - ks) + .02 * math.sin(T * 3)
    c.save(); c.translate(300, 960); c.rotate(tilt)
    c.set_source_rgba(*WHITE, .9); c.set_line_width(6); c.move_to(-130, 0); c.line_to(130, 0); c.stroke()
    for sx in (-130, 130):
        c.move_to(sx, 0); c.line_to(sx - 50, 70); c.line_to(sx + 50, 70); c.close_path(); c.set_source_rgba(*WHITE, .25); c.fill()
    c.restore()
    jewels(c, 205, 1025, ks, T, 3)
    bar_gold(c, 430, 1010, .6)
    c.set_source_rgba(*WHITE, .9); c.set_line_width(8); c.move_to(300, 960); c.line_to(300, 1120); c.stroke()
    # LTV table by loan size
    rows = [("2.5 LAKH TAK", "85%"), ("2.5 SE 5 LAKH", "80%"), ("5 LAKH SE UPAR", "75%")]
    kl = clamp(.15 + x.k(x.ws("hisaab"), .25))
    for i, (a, b) in enumerate(rows):
        kk = clamp(kl * 3 - i)
        if kk <= 0: continue
        y = 800 + i * 110
        rr(c, 560, y, 360, 90, 16); c.set_source_rgba(*PAPER, .95 * kk); c.fill()
        text(c, a, 580, y + 58, 28, INK, kk, "anton", "l"); text(c, b, 900, y + 62, 48, (0.05, .45, .42), kk, "anton", "r")
    pill(c, "LIMIT LOAN KE SIZE PAR", 740, 1170, kl, TEAL, INK, 24, 12)


def b3(x):
    c, T = x.c, x.T
    card(c)
    bank(c, 300, 760, clamp(.4 + x.k(0, .1)), 1.1, WHITE)
    kv = clamp(.3 + x.f * 2)
    bar_gold(c, 300 + 0 * kv, 1000 - 120 * eout(clamp(.3 + x.f)), .9)
    vault(c, 300, 1080, 1, T, s=.42)
    pill(c, "ZIMMEDARI BANK KI", 300, 1215, x.k(x.ws("zimmedari"), .1), TEAL, INK, 24, 12)
    # limit bar 1 lakh with a 20,000 slice drawn
    text(c, "LIMIT 1,00,000", 740, 780, 40, WHITE, 1, "anton")
    rr(c, 580, 820, 320, 70, 14); c.set_source_rgba(.25, .26, .32, 1); c.fill()
    kd = x.k(x.ws("nikale"), .2)
    rr(c, 580, 820, max(10, 64 * eout(kd)), 70, 14); c.set_source_rgba(*SAFF, 1); c.fill()
    text(c, f"NIKALE {fmt(20000 * eout(kd))}", 740, 960, 38, SAFF, clamp(.2 + kd), "anton")
    kb = x.k(x.ws("byaaj"), .1)
    stamp(c, "BYAAJ SIRF 20,000 PAR", 740, 1090, kb, SAFF, 44)


def b4(x):
    c, T = x.c, x.T
    card(c)
    pill(c, "PAR YE LOAN HI HAI", 540, 650, clamp(.4 + x.k(0, .1)), DN, WHITE, 32, 14)
    pill(c, "PROCESSING FEE", 300, 750, x.k(x.ws("Processing"), .1), PAPER, INK, 26, 12)
    R = (160, 800, 620, 1100)
    P = [(0, .8), (.3, .7), (.55, .5), (.8, .3), (1, .15)]
    kg = x.k(x.ws("gira"), .1)
    chart_line(c, R, P, clamp(.15 + x.f * 1.3), DN)
    text(c, "SONA", 170, 830, 26, GOLD, 1, "anton", "l")
    km = x.k(x.ws("margin"), .1)
    rr(c, 650, 800, 250, 120, 18); c.set_source_rgba(*(1, .7, .1), .95 * km); c.fill()
    text(c, "MARGIN DO", 775, 875, 38, INK, km, "anton")
    ka = x.k(x.ws("auction"), .1)
    gavel(c, 700, 1100, ka, .8, hit=clamp((x.f - x.ws("auction")) * 4))
    pill(c, "AUCTION", 760, 1215, ka, DN, WHITE, 28, 12)


def b5(x):
    c, T = x.c, x.T
    card(c)
    doors = [("GHAR", "chori ka dar", DN), ("LOCKER", "100 x kiraya", SAFF), ("OVERDRAFT", "loan hai", TEAL)]
    for i, (a, b, col) in enumerate(doors):
        k = clamp(.5 + T * 1.5 - i * .3)
        if k <= 0: continue
        dx = 250 + i * 290; sc = eob(k)
        c.save(); c.translate(dx, 1060); c.scale(sc, sc)
        rr(c, -110, -160, 220, 250, 18); c.set_source_rgba(*col, .9); c.fill()
        text(c, a, 0, -70, 40, INK, 1, "anton", maxw=200); text(c, b, 0, -10, 28, INK, 1, "bold", maxw=200)
        c.restore()
    pill(c, "SAFETY KE LIYE SAHI, FREE PAISA NAHI", 540, 1220, clamp(.3 + x.k(0, .1)), PAPER, INK, 26, 12)
    save_box(c, x.k(x.ws("Save"), .1), 720)


EP = {"voice": {"hi": "locker_hi"}, "cap": CAP, "icons": False, "gap": 0.22,
      "hook": {"hi": ["LOCKER MEIN SONA SAFE HAI?", "BANK DEGA SIRF 100 x KIRAYA"]},
      "foot": {"hi": "RBI locker rules 2021, gold loan directions 2025. Sirf education ke liye, financial advice nahi."},
      "glow": {"hi": ((0.16, 0.78, 0.74), (1.0, 0.56, 0.16))}, "music": "m07_indian_fusion.mp3",
      "layout": ["gold"] * 6, "beats": [b0, b1, b2, b3, b4, b5], "alive": True}

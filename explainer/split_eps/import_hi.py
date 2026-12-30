"""XAU HINDI: agar India 1 saal sona na khareede to? (remake of @professorofhow DYW_rcLB7oQ, 878,108 shares / 2.60M
likes, 44.0M views, an 89 s 3D explainer). Same structure: the rupees for a 10 g chain travel jeweller, wholesaler,
importer, become dollars and fly abroad; India mines almost no gold; the top suppliers (Switzerland, UAE, South
Africa); the import bill grows (fewer tonnes, more dollars); one year of no buying saves the dollars, but the jewellery
trade's jobs get hurt; close 'sona sirf investment nahi, desh ka hisaab bhi hai'. Dropped the real person opening.
Facts checked 30 Dec 2026 (Commerce Ministry data via PTI): FY26 imports 71.98 billion dollars (FY25 58, FY24 45.54,
FY23 35), 721 tonnes vs 757; Switzerland about 40%, UAE over 16%, South Africa about 10%; duty raised from 6% to 15%
on 13 May 2026 (CBIC: 10% basic + 5% AIDC). Bunty voice, our own map and coin, saffron and teal look."""
import math
from split import text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.hikit import SAFF, TEAL, CARD, PAPER, header, bar_gold
from split_eps.kit import save_box
from split_eps.kit30 import counter, guy
from arena import stamp
from split_eps.scripts30 import IMPORT

CAP = {"hi": IMPORT["cap"]}
NODES = [("JEWELLER", 220), ("WHOLESALER", 540), ("IMPORTER", 860)]


def card(c, y0=560, y1=1260):
    rr(c, 110, y0, 840, y1 - y0, 24); c.set_source_rgba(*CARD, .92); c.fill_preserve(); c.set_source_rgba(*SAFF, .35); c.set_line_width(2.5); c.stroke()


def chain(c, x, y, s, T, k=1.0):
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(s * eob(k), s * eob(k))
    for i in range(9):
        a = math.pi * .1 + math.pi * .8 * i / 8
        cx, cy = 120 * math.cos(a), 90 * math.sin(a) - 40
        c.save(); c.translate(cx, cy); c.rotate(a + (i % 2) * 1.2)
        c.scale(1, .55); c.arc(0, 0, 20, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(*GOLD, 1); c.set_line_width(7); c.stroke()
    c.arc(0, 75, 22 + 2 * math.sin(T * 5), 0, 2 * math.pi); c.set_source_rgba(1, .85, .4, 1); c.fill()
    c.restore()


def coin(c, x, y, sym, col, r=34):
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(*col, 1); c.fill()
    text(c, sym, x, y + r * .4, int(r * 1.1), INK, 1, "anton")


def plane(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s); c.set_source_rgba(*WHITE, 1)
    c.move_to(-50, 0); c.line_to(50, -6); c.line_to(60, 0); c.line_to(50, 6); c.close_path(); c.fill()
    c.move_to(0, -2); c.line_to(-20, -40); c.line_to(-8, -40); c.line_to(18, -2); c.fill()
    c.move_to(0, 2); c.line_to(-20, 40); c.line_to(-8, 40); c.line_to(18, 2); c.fill()
    c.restore()


def b0(x):
    c, T = x.c, x.T
    card(c)
    chain(c, 300, 820, 1.1, T)
    v = 72 * clamp(.25 + T / 3)
    counter(c, f"${v:.0f} BN", 700, 830, 110, TEAL, 1)
    text(c, "BACHENGE?", 700, 910, 40, WHITE, 1, "anton")
    px = 150 + ((T * 220) % 900)
    plane(c, px, 1120 - 60 * math.sin(px / 300), .9)
    coin(c, px - 90, 1140 - 60 * math.sin(px / 300), "$", GOLD, 22)


def b1(x):
    c, T = x.c, x.T
    card(c)
    header(c, "10 GRAM CHAIN KA PAISA", clamp(.4 + x.k(0, .1)), T, SAFF, 650)
    chain(c, 540, 860, .7, T)
    for i, (s, nx) in enumerate(NODES):
        kn = x.k(x.ws(s.lower()), .12) if i else clamp(.3 + x.k(x.ws("jeweller"), .1))
        guy(c, nx, 1200, (SAFF, TEAL, GOLD)[i], kn, .75, T, arms=.4)
        pill(c, s, nx, 1240, kn, (.12, .13, .18), WHITE, 22, 10, False)
    u = clamp(x.f * 1.2)
    cx = NODES[0][1] + (NODES[2][1] - NODES[0][1]) * ease(u)
    coin(c, cx, 1000 - 30 * abs(math.sin(u * 6)), "Rs", SAFF, 30)


def b2(x):
    c, T = x.c, x.T
    card(c)
    kd = x.k(x.ws("dollar"), .15)
    guy(c, 220, 1200, GOLD, 1, .8, T, arms=.4)
    pill(c, "IMPORTER", 220, 1240, 1, (.12, .13, .18), WHITE, 22, 10, False)
    col = tuple(SAFF[j] + (UP[j] - SAFF[j]) * kd for j in range(3))
    coin(c, 300, 920, "$" if kd > .5 else "Rs", col, 44)
    pill(c, "RUPAYA = DOLLAR", 300, 820, kd, UP, INK, 28, 12)
    kv = x.k(x.ws("videsh"), .3)
    plane(c, 320 + 520 * eout(kv), 740 - 80 * eout(kv), 1)
    if kv > 0: coin(c, 250 + 520 * eout(kv), 760 - 80 * eout(kv), "$", UP, 22)
    km = x.k(x.ws("khaanon"), .15)
    if km > 0:   # a nearly empty mine cart
        rr(c, 560, 1060, 300, 120, 16); c.set_source_rgba(.45, .32, .2, km); c.fill()
        bar_gold(c, 710, 1050, .5, km)
        for wx in (610, 810):
            c.arc(wx, 1190, 26, 0, 2 * math.pi); c.set_source_rgba(.2, .2, .24, km); c.fill()
        pill(c, "INDIA KI KHAAN: BAHUT KAM", 640, 990, km, PAPER, INK, 22, 10)


def b3(x):
    c, T = x.c, x.T
    card(c)
    header(c, "SONA KAHAN SE AATA HAI", clamp(.4 + x.k(0, .1)), T, TEAL, 650)
    rows = [("SWITZERLAND", 40, "Switzerland"), ("UAE", 16, "UAE"), ("SOUTH AFRICA", 10, "South")]
    for i, (s, p, w) in enumerate(rows):
        kk = clamp(.25 + x.k(x.ws(w), .18)) if i else clamp(.3 + x.k(x.ws(w), .18))
        y = 800 + i * 150
        text(c, s, 150, y, 34, WHITE, kk, "anton", "l")
        rr(c, 150, y + 20, 620 * p / 40 * eout(kk), 56, 14); c.set_source_rgba(*(GOLD, SAFF, TEAL)[i], .95); c.fill()
        text(c, f"{p * eout(kk):.0f}%", 170 + 620 * p / 40 * eout(kk), y + 64, 40, WHITE, kk, "anton", "l")
    text(c, "lagbhag, India ke sone ke import mein hissa", 540, 1230, 24, MUTED, 1, "bold")


def b4(x):
    c, T = x.c, x.T
    card(c)
    yrs = [("FY23", 35), ("FY24", 45.5), ("FY25", 58), ("FY26", 72)]
    for i, (s, v) in enumerate(yrs):
        kk = clamp((x.f - .02 - i * .1) / .15) if i < 2 else (x.k(x.ws("pehle"), .15) if i == 2 else x.k(x.ws("billion"), .15))
        if i == 2: kk = max(kk, clamp((x.f - .25) / .15))
        bx = 220 + i * 180; h = 440 * v / 72 * eout(kk)
        rr(c, bx - 60, 1150 - h, 120, h, 14); c.set_source_rgba(*(TEAL if i < 3 else SAFF), .95); c.fill()
        text(c, f"${v * eout(kk):.0f} BN" if v != 45.5 else f"${45.5 * eout(kk):.1f} BN", bx, 1130 - h, 32, WHITE, kk, "anton")
        text(c, s, bx, 1200, 30, MUTED, 1, "anton")
    kt = x.k(x.ws("Tonne"), .12)
    pill(c, "757 TONNE  >  721 TONNE", 420, 650, kt, PAPER, INK, 28, 12)
    pill(c, "TONNE KAM, BILL BADA", 420, 720, x.k(x.ws("bill", 1), .12), DN, WHITE, 28, 12)


def b5(x):
    c, T = x.c, x.T
    card(c)
    header(c, "MAY 2026: IMPORT DUTY", clamp(.4 + x.k(0, .1)), T, SAFF, 650)
    kd = x.k(x.ws("पंद्रह") if False else x.ws("15"), .25)
    v = 6 + 9 * eout(kd)
    c.save(); c.translate(540, 1000)
    for i in range(40):
        a = math.pi + math.pi * i / 39
        c.arc(0, 0, 220, a, a + .07); c.arc_negative(0, 0, 170, a + .07, a); c.close_path()
        c.set_source_rgba(*(TEAL if i < 16 else SAFF if i < 30 else DN), .25 + .7 * (i / 39 <= v / 20)); c.fill()
    ang = math.pi + math.pi * v / 20
    c.set_source_rgba(*WHITE, 1); c.set_line_width(10); c.set_line_cap(1); c.move_to(0, 0); c.line_to(190 * math.cos(ang), 190 * math.sin(ang)); c.stroke()
    c.restore()
    counter(c, f"{v:.0f}%", 540, 1130, 110, SAFF if v > 7 else TEAL, 1)
    pill(c, "KAM DOLLAR BAHAR", 540, 1220, x.k(x.ws("dollar"), .12), TEAL, INK, 26, 12)


def b6(x):
    c, T = x.c, x.T
    card(c)
    # left: a vault filling with dollars
    rr(c, 160, 700, 300, 340, 24); c.set_source_rgba(.3, .32, .38, 1); c.fill()
    fill = clamp(.2 + x.f)
    rr(c, 180, 1020 - 300 * fill, 260, 300 * fill, 14); c.set_source_rgba(*UP, .8); c.fill()
    text(c, "$", 310, 1000 - 150 * fill, 80, INK, 1, "anton")
    pill(c, "DOLLAR BACHE", 310, 1100, 1, UP, INK, 26, 12)
    # right: a jeweller shop with a shutter coming down
    rr(c, 600, 700, 300, 340, 14); c.set_source_rgba(*PAPER, 1); c.fill()
    text(c, "JEWELLERS", 750, 760, 34, INK, 1, "anton")
    ks = clamp(.2 + x.k(x.ws("रोज़ी") if False else x.ws("rozi"), .3) * .8 + .1 * math.sin(T * 2))
    for i in range(int(14 * ks)):
        c.rectangle(610, 790 + i * 17, 280, 13); c.set_source_rgba(.45, .45, .5, 1); c.fill()
    pill(c, "LAKHON KI ROZI", 750, 1100, x.k(x.ws("lakhon"), .12), DN, WHITE, 26, 12)
    text(c, "VS", 530, 900, 60, GOLD, 1, "anton")


def b7(x):
    c, T = x.c, x.T
    card(c)
    chain(c, 540, 1120, .7, T)
    pill(c, "SONA = DESH KA HISAAB", 540, 690, clamp(.3 + x.k(0, .1)), SAFF, INK, 36, 16)
    save_box(c, x.k(x.ws("Save"), .1), 880)


EP = {"voice": {"hi": "import_hi"}, "cap": CAP, "icons": False, "tempo": {"hi": 1.11}, "gap": 0.22,
      "hook": {"hi": ["AGAR INDIA 1 SAAL SONA NA KHAREEDE?", "72 BILLION DOLLAR KA HISAAB"]},
      "foot": {"hi": "Data: Commerce Ministry (PTI), FY26. Sirf education ke liye, financial advice nahi."},
      "glow": {"hi": ((1.0, 0.56, 0.16), (0.16, 0.78, 0.74))}, "music": "m07_indian_fusion.mp3",
      "layout": ["gold"] * 8, "beats": [b0, b1, b2, b3, b4, b5, b6, b7], "alive": True}

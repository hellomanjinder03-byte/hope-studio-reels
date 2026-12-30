"""XAU HINDI: Dubai mein sona India se sasta kyun? (remake of @geosukhwant DgbpnnSOhDo, 35,930 shares / 170,743 likes,
3.32M views, a 263 s talking head explainer, cut to 45 s). Same structure: same purity, different price; the world base
rate is set in London twice a day in an auction of big banks; each country then adds its tax (India: customs duty +
GST, about 18% on top); Dubai: no VAT on investment bars and coins, 5% on jewellery, so close to the world rate;
then the honest part (making charges, customs limits when you carry it home) and 'sona sasta nahi, tax kam hai'.
Facts checked 30 Dec 2026: India duty 6% to 15% from 13 May 2026 (CBIC: 10% basic + 5% AIDC; Khaleej Times, Gulf
News), GST on gold kept at 3% under GST 2.0; 1.15 x 1.03 = 1.1845 so about 18% over the world rate before making
charges; UAE: 99% pure investment gold zero rated, jewellery 5% VAT (FTA); LBMA gold price auction 10:30 and 15:00
London. Toy index (world rate = 100), no live prices. Bunty voice, saffron and teal look."""
import math
from split import text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.hikit import SAFF, TEAL, CARD, PAPER, header, bar_gold
from split_eps.kit import save_box
from split_eps.kit30 import counter, guy, plan_row
from arena import stamp
from split_eps.scripts30 import DUBAI

CAP = {"hi": DUBAI["cap"]}
BASE = 1150


def card(c, y0=560, y1=1260):
    rr(c, 110, y0, 840, y1 - y0, 24); c.set_source_rgba(*CARD, .92); c.fill_preserve(); c.set_source_rgba(*TEAL, .35); c.set_line_width(2.5); c.stroke()


def tower(c, x, name, v, k, col, stickers=(), T=0):
    """a price tower on a toy index: world rate 100 = 300 px; tax stickers stack on top (drawn 2x tall to read)"""
    if k <= 0: return
    h = 3.0 * v * eout(k)
    rr(c, x - 90, BASE - h, 180, h, 16); c.set_source_rgba(*col, .9); c.fill()
    text(c, name, x, BASE + 50, 36, WHITE, k, "anton")
    y = BASE - h; tot = v * eout(k)
    for i, (s, kk, hh) in enumerate(stickers):
        if kk <= 0: continue
        sh = hh * 6.0 * eout(kk)
        rr(c, x - 86, y - sh, 172, sh, 10); c.set_source_rgba(*(SAFF if i == 0 else DN), .95); c.fill()
        text(c, s, x, y - sh / 2 + 10, 26, INK, kk, "anton")
        y -= sh; tot += hh * eout(kk)
    bar_gold(c, x, y - 30, .8)
    text(c, f"{tot:.0f}", x, y - 70, 52, WHITE, k, "anton")


def b0(x):
    c, T = x.c, x.T
    card(c)
    k = clamp(.4 + T / 2.5)
    tower(c, 330, "DUBAI", 100, k, TEAL)
    tower(c, 730, "INDIA", 118, k, SAFF)
    pill(c, "SAME 10 GRAM, SAME PURITY", 540, 640, 1, PAPER, INK, 28, 12)
    text(c, "toy index: world rate = 100", 540, 1240, 22, MUTED, 1, "bold")


def b1(x):
    c, T = x.c, x.T
    card(c)
    header(c, "LONDON: DIN MEIN 2 BAAR", clamp(.4 + x.k(0, .1)), T, TEAL, 650)
    text(c, "10:30  AUR  15:00", 540, 750, 44, GOLD, 1, "anton")
    kb = clamp(.1 + x.f * 1.3)
    for side in (-1, 1):   # bids walk in from both sides and meet
        for i in range(4):
            px = 540 + side * (250 - 170 * ease(kb)) + side * i * 40
            guy(c, px, 1180, UP if side < 0 else DN, 1, .55, T + i, walk=1 - kb, arms=.5)
    km = clamp((x.f - .55) / .15)
    c.arc(540, 930, 60 * eob(km) if km > 0 else 0.1, 0, 2 * math.pi); c.set_source_rgba(*GOLD, .95 * km); c.fill()
    text(c, "100", 540, 950, 54, INK, km, "anton")
    pill(c, "BASE RATE", 540, 1030, km, GOLD, INK, 26, 12)


def b2(x):
    c, T = x.c, x.T
    card(c)
    kd, kg = x.k(x.ws("duty"), .2), x.k(x.ws("GST"), .2)
    tower(c, 540, "INDIA", 100, 1, (.45, .45, .5), [("DUTY 15%", kd, 15), ("GST 3%", kg, 3.45)], T)
    pill(c, "MAY 2026 SE", 270, 700, x.k(x.ws("May"), .1), SAFF, INK, 28, 12)


def b3(x):
    c, T = x.c, x.T
    card(c)
    v = 100 + 18.45 * eout(clamp(.1 + x.f * 1.4))
    counter(c, f"{v:.1f}", 540, 820, 150, SAFF, 1)
    text(c, "100  x 1.15  x 1.03", 540, 920, 40, WHITE, 1, "anton")
    stamp(c, "LAGBHAG 18% UPAR", 540, 1080, x.k(x.ws("18"), .1), SAFF, 60)
    text(c, "making charge alag", 540, 1220, 26, MUTED, 1, "bold")


def b4(x):
    c, T = x.c, x.T
    card(c)
    header(c, "DUBAI KA TAX", clamp(.4 + x.k(0, .1)), T, TEAL, 650)
    kb, kj = clamp(.3 + x.k(x.ws("bar"), .15)), x.k(x.ws("jewellery"), .15)
    rr(c, 160, 740, 360, 300, 22); c.set_source_rgba(*TEAL, .9 * kb); c.fill()
    bar_gold(c, 340, 830, 1.1, kb)
    text(c, "99% BAR, COIN", 340, 930, 34, INK, kb, "anton"); text(c, "VAT 0%", 340, 1005, 60, INK, kb, "anton")
    rr(c, 560, 740, 360, 300, 22); c.set_source_rgba(*SAFF, .9 * kj); c.fill()
    for i in range(7):
        a = math.pi * .15 + math.pi * .7 * i / 6
        c.arc(740 + 70 * math.cos(a), 790 + 50 * math.sin(a), 10, 0, 2 * math.pi); c.set_source_rgba(*GOLD, kj); c.fill()
    text(c, "JEWELLERY", 740, 930, 34, INK, kj, "anton"); text(c, "VAT 5%", 740, 1005, 60, INK, kj, "anton")
    pill(c, "DUNIYA KE RATE KE PAAS", 540, 1150, x.k(x.ws("paas"), .12), WHITE, INK, 28, 12)


def b5(x):
    c, T = x.c, x.T
    card(c)
    pill(c, "PAR DHYAN DO", 540, 650, clamp(.4 + x.k(0, .1)), DN, WHITE, 32, 14)
    plan_row(c, 0, "MAKING CHARGE ALAG LAGTA HAI", clamp(.4 + x.k(x.ws("making"), .1)), x.k(x.ws("alag"), .1), 780, 140, 780, 150, SAFF)
    plan_row(c, 1, "INDIA LAATE WAQT CUSTOMS LIMIT", x.k(x.ws("customs"), .1), x.k(x.ws("niyam"), .1), 780, 140, 780, 150, SAFF)
    plan_row(c, 2, "PEHLE CHECK KARO", x.k(x.ws("check"), .1), x.k(x.ws("check"), .1) * clamp(x.f * 3 - 2), 780, 140, 780, 150, SAFF)
    px = 300 + 200 * math.sin(T * 2)   # a magnifier drifting over the list
    c.set_source_rgba(*WHITE, .8); c.set_line_width(6); c.arc(px, 1200, 34, 0, 2 * math.pi); c.stroke()
    c.move_to(px + 24, 1224); c.line_to(px + 60, 1256); c.stroke()


def b6(x):
    c, T = x.c, x.T
    card(c)
    bar_gold(c, 540, 1010 + 8 * math.sin(T * 3), 1.4)
    pill(c, "DUBAI 100", 330, 1130, 1, TEAL, INK, 34, 14)
    pill(c, "INDIA 118", 750, 1130, 1, SAFF, INK, 34, 14)
    pill(c, "SONA SASTA NAHI, TAX KAM HAI", 540, 650, clamp(.3 + x.k(0, .1)), PAPER, INK, 30, 12)
    save_box(c, x.k(x.ws("Save"), .1), 820)


EP = {"voice": {"hi": "dubai_hi"}, "cap": CAP, "icons": False, "tempo": {"hi": 1.04}, "gap": 0.22,
      "hook": {"hi": ["DUBAI MEIN SONA SASTA KYUN?", "SAME 10 GRAM, SAME PURITY"]},
      "foot": {"hi": "Tax: CBIC (May 2026), UAE FTA. Toy index. Sirf education ke liye, financial advice nahi."},
      "glow": {"hi": ((0.16, 0.78, 0.74), (1.0, 0.56, 0.16))}, "music": "m08_deep_house_min.mp3",
      "layout": ["gold"] * 7, "beats": [b0, b1, b2, b3, b4, b5, b6], "alive": True}

"""XAU HINDI: Agar sona bol sakta (remake of @ai__bolta__hai DVAfaUYkv44, 74,722 shares / 246,698 likes, 6.18M views,
'agar paise bolte': talking rupee notes from Rs 10 to Rs 500, each one introduces itself in one line, smallest to
biggest, the biggest last in a spotlight). Same structure, moved to GOLD: each form of gold introduces itself, what it
is good for and its one catch, from a 1 gram coin to a London bar in a spotlight, then a 'which one is for you' card.
Facts checked 26 Dec 2026: BIS hallmark for 22 carat reads 22K916 (91.6% pure); 24 carat = 999 (99.9%); making charges
are not paid back when jewellery is sold; small coins carry a higher premium per gram; a gold ETF needs a demat
account and charges a yearly expense ratio; a London Good Delivery bar is about 400 troy ounces, about 12.4 kg, held in
central bank and bullion vaults. No prices (they go stale). Viraj voice (story reel)."""
import math
import cairocffi as cairo
from split import text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.hikit import SAFF, TEAL, CARD, header, save_end

CAP = {"hi": [
 "Agar sona bol sakta, to har roop apna sach khud batata. Chhote se bade tak, suno.",
 "Main 1 gram ka sikka hoon. Gift ke liye best, par chhote sikke pe premium zyada lagta hai.",
 "Main 22 carat jewellery hoon, hallmark pe 22K916. Par bechte waqt making charge wapas nahi milta.",
 "Main 24 carat ka bar hoon, 99.9 percent shuddh. Making charge kam, par locker chahiye.",
 "Main Gold ETF hoon. Demat mein rehta hoon, chhoti raqam se bhi milta hoon. Bas thodi saalana fee.",
 "Aur main London ka bada bar hoon, lagbhag 12 kilo. Central bank mujhe tijori mein rakhte hain.",
 "Pehenna hai to jewellery. Bachaana hai to bar, coin ya ETF. Pehle hallmark aur charges check karo.",
 "Ye save karo, aur us dost ko bhejo jo har Dhanteras pe sona leta hai."]}

CY = 860                 # character centre


def gold_grad(c, x0, y0, x1, y1, a=1.0):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    g.add_color_stop_rgba(0, 1.0, 0.88, 0.48, a); g.add_color_stop_rgba(.5, .96, .72, .2, a); g.add_color_stop_rgba(1, .72, .48, .1, a)
    return g


def face(c, x, y, s, T, talk, a=1.0, mood=0):
    """cartoon eyes, brows and a talking mouth; talk 0..1"""
    bl = 1.0 if (T * 0.7) % 3 > 0.12 else 0.15          # blink
    for dx in (-1, 1):
        c.save(); c.translate(x + dx * 26 * s, y - 10 * s); c.scale(1, bl)
        c.arc(0, 0, 15 * s, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a); c.fill()
        c.arc(3 * s * math.sin(T), 2 * s, 7 * s, 0, 2 * math.pi); c.set_source_rgba(.1, .07, .03, a); c.fill(); c.restore()
        c.set_source_rgba(.35, .22, .05, a); c.set_line_width(5 * s); c.set_line_cap(1)
        c.move_to(x + dx * 14 * s, y - (34 + 4 * mood * dx) * s); c.line_to(x + dx * 40 * s, y - (38 - 4 * mood * dx) * s); c.stroke()
    m = talk * (0.5 + 0.5 * abs(math.sin(T * 17))) if talk > 0 else 0
    c.save(); c.translate(x, y + 26 * s); c.scale(1, max(.18, m))
    c.arc(0, 0, 16 * s, 0, 2 * math.pi); c.set_source_rgba(.3, .08, .05, a); c.fill(); c.restore()
    if m < .25:
        c.set_source_rgba(.35, .22, .05, a); c.set_line_width(4 * s); c.arc(x, y + 14 * s, 18 * s, .3, math.pi - .3); c.stroke()


def limbs(c, x, y, s, T, a=1.0, wave=0.0):
    c.set_source_rgba(.45, .3, .08, a); c.set_line_width(7 * s); c.set_line_cap(1)
    for dx in (-1, 1):   # little arms, one waving
        ang = (0.6 + 0.5 * math.sin(T * 7)) * wave if dx > 0 else 0.2 * math.sin(T * 2)
        c.move_to(x + dx * 60 * s, y + 10 * s); c.line_to(x + dx * (96 * s), y + (40 - 70 * ang) * s); c.stroke()
    for dx in (-1, 1):
        c.move_to(x + dx * 22 * s, y + 70 * s); c.line_to(x + dx * 26 * s, y + 118 * s); c.line_to(x + dx * 44 * s, y + 118 * s); c.stroke()


def coin(c, x, y, s, T, talk, a=1.0):
    limbs(c, x, y, s * 1.1, T, a, talk)
    c.arc(x, y, 80 * s, 0, 2 * math.pi); c.set_source(gold_grad(c, x - 80 * s, y - 80 * s, x + 80 * s, y + 80 * s, a)); c.fill()
    c.arc(x, y, 66 * s, 0, 2 * math.pi); c.set_source_rgba(.75, .52, .12, .6 * a); c.set_line_width(4 * s); c.stroke()
    text(c, "1g", x + 46 * s, y + 58 * s, 26 * s, (.5, .33, .06), a, "anton")
    face(c, x, y - 4 * s, s * 0.9, T, talk, a)


def necklace(c, x, y, s, T, talk, a=1.0):
    c.set_source_rgba(1, .8, .3, a)
    for i in range(15):   # bead chain hanging in a U
        u = -1 + i / 7; bx = x + u * 120 * s; by = y - 140 * s + (1 - u * u) * 90 * s + 4 * math.sin(T * 2 + i) * s
        c.arc(bx, by, 9 * s, 0, 2 * math.pi); c.fill()
    limbs(c, x, y + 20 * s, s, T, a, talk)
    c.move_to(x, y - 60 * s); c.curve_to(x + 90 * s, y - 40 * s, x + 80 * s, y + 70 * s, x, y + 95 * s)
    c.curve_to(x - 80 * s, y + 70 * s, x - 90 * s, y - 40 * s, x, y - 60 * s); c.close_path()
    c.set_source(gold_grad(c, x - 90 * s, y - 60 * s, x + 90 * s, y + 95 * s, a)); c.fill()
    face(c, x, y + 10 * s, s * 0.85, T, talk, a)


def bar(c, x, y, s, T, talk, a=1.0, label="24K 999", big=False):
    w, h = (230, 120) if big else (170, 90)
    limbs(c, x, y + (-10 if big else -25) * s, s, T, a, talk)
    c.move_to(x - w * s, y + h / 2 * s); c.line_to(x + w * s, y + h / 2 * s); c.line_to(x + w * .78 * s, y - h / 2 * s); c.line_to(x - w * .78 * s, y - h / 2 * s); c.close_path()
    c.set_source(gold_grad(c, x - w * s, y - h * s, x + w * s, y + h * s, a)); c.fill()
    c.move_to(x - w * .78 * s, y - h / 2 * s); c.line_to(x + w * .78 * s, y - h / 2 * s); c.line_to(x + w * .66 * s, y - h * .85 * s); c.line_to(x - w * .66 * s, y - h * .85 * s); c.close_path()
    c.set_source_rgba(1, .94, .66, a); c.fill()
    text(c, label, x + w * .48 * s, y + h * .38 * s, 22 * s, (.45, .3, .05), a, "anton")
    face(c, x - 20 * s, y - 4 * s, s * (1.0 if big else 0.85), T, talk, a)


def phone(c, x, y, s, T, talk, a=1.0):
    limbs(c, x, y + 30 * s, s, T, a, talk)
    rr(c, x - 85 * s, y - 150 * s, 170 * s, 300 * s, 26 * s); c.set_source_rgba(.12, .13, .18, a); c.fill_preserve()
    c.set_source_rgba(*GOLD, a); c.set_line_width(5 * s); c.stroke()
    c.set_source_rgba(*UP, a); c.set_line_width(5 * s); c.move_to(x - 66 * s, y + 110 * s)
    for i in range(1, 9):
        c.line_to(x - 66 * s + i * 16.5 * s, y + 110 * s - (i * 9 + 12 * math.sin(i * 1.7 + T)) * s)
    c.stroke()
    text(c, "ETF", x, y - 96 * s, 40 * s, GOLD, a, "anton")
    face(c, x, y - 10 * s, s * 0.8, T, talk, a)


CHARS = [coin, lambda c, x, y, s, T, t, a=1.0: necklace(c, x, y + 30 * s, s * .92, T, t, a), bar, lambda c, x, y, s, T, t, a=1.0: phone(c, x, y - 15 * s, s * .8, T, t, a), lambda c, x, y, s, T, t, a=1.0: bar(c, x, y, s, T, t, a, "LONDON ~12 KG", True)]


def spot(c, x, k):
    if k <= 0: return
    g = cairo.RadialGradient(x, CY - 520, 20, x, CY + 120, 420)
    g.add_color_stop_rgba(0, 1, .9, .6, .35 * k); g.add_color_stop_rgba(1, 1, .9, .6, 0)
    c.move_to(x - 60, 560); c.line_to(x + 60, 560); c.line_to(x + 330, CY + 200); c.line_to(x - 330, CY + 200); c.close_path(); c.set_source(g); c.fill()


def stage(x, i, good, catch, kg, kc, title):
    """one character centre stage, sliding in, with its 'good for' and 'catch' cards"""
    c, T = x.c, x.T
    k = x.k(0, .12); dx = 700 * (1 - eout(k)); bob = 8 * math.sin(T * 3)
    spot(c, 540 + dx, 1 if i == 4 else .6)
    header(c, title, clamp(.3 + k), T, SAFF, 568)
    CHARS[i](c, 540 + dx, CY + bob, 1.6 if i != 4 else 1.4, T, 1.0 if x.f < .92 else 0)
    c.set_source_rgba(1, 1, 1, .2); c.set_line_width(3); c.move_to(160, CY + 200); c.line_to(920, CY + 200); c.stroke()
    if good: pill(c, good, 540, 1110, kg, TEAL, INK, 34, 16)
    if catch: pill(c, catch, 540, 1195, kc, DN, WHITE, 32, 16)


def b0(x):
    c, T = x.c, x.T
    for i in range(5):   # the whole family lined up, small to big, each one hops in turn
        k = clamp(.5 + x.k(i * .04, .1))
        xx = 175 + i * 170; hop = 26 * max(0, math.sin(T * 5 - i * .9))
        s = (.62, .6, .5, .55, .45)[i] * eob(k)
        CHARS[i](c, xx, 900 - hop - (50 if i == 3 else 0), s, T, .6 if (int(T * 1.5) % 5) == i else 0)
    pill(c, "1 GRAM SE 12 KILO TAK", 540, 640, x.k(x.ws("Chhote"), .1), SAFF, INK, 36, 18)


def b1(x): stage(x, 0, "GIFT KE LIYE BEST", "PREMIUM ZYADA", x.k(x.ws("Gift"), .1), x.k(x.ws("premium"), .1), "1 GRAM COIN")
def b2(x): stage(x, 1, "HALLMARK: 22K916", "MAKING CHARGE WAPAS NAHI", x.k(x.ws("hallmark"), .1), x.k(x.ws("making"), .1), "22 CARAT JEWELLERY")
def b3(x): stage(x, 2, "99.9% SHUDDH", "LOCKER CHAHIYE", x.k(x.ws("99.9"), .1), x.k(x.ws("locker"), .1), "24 CARAT BAR")
def b4(x): stage(x, 3, "DEMAT MEIN, CHHOTI RAQAM", "SAALANA FEE", x.k(x.ws("Demat"), .1), x.k(x.ws("fee"), .1), "GOLD ETF")
def b5(x): stage(x, 4, "CENTRAL BANK KI TIJORI", None, x.k(x.ws("Central"), .1), 0, "LONDON BAR, ~12 KILO")


def b6(x):
    c, T = x.c, x.T
    rows = [("PEHENNA HAI?", "JEWELLERY", "Pehenna", 1), ("BACHAANA HAI?", "BAR, COIN YA ETF", "Bachaana", 2), ("PEHLE CHECK", "HALLMARK + CHARGES", "hallmark", 0)]
    for j, (q, a_, w, ch) in enumerate(rows):
        k = x.k(x.ws(w), .12); y = 700 + j * 170
        if k <= 0: continue
        dx = 80 * (1 - eout(k))
        rr(c, 140 + dx, y - 62, 790, 124, 22); c.set_source_rgba(*CARD, .97 * k); c.fill_preserve(); c.set_source_rgba(*SAFF, .7 * k); c.set_line_width(3); c.stroke()
        text(c, q, 190 + dx, y - 12, 30, MUTED, k, "bold", "l")
        text(c, a_, 190 + dx, y + 40, 50, GOLD, k, "anton", "l", maxw=560)
        CHARS[ch](c, 840 + dx, y + 4 + 4 * math.sin(T * 3 + j), .34, T, 0, k)
    header(c, "TUMHARE LIYE KAUNSA?", clamp(.4 + x.k(0, .1)), T, SAFF, 580)


def b7(x):
    c, T = x.c, x.T
    for i in range(5):
        xx = 175 + i * 170; hop = 14 * max(0, math.sin(T * 5 - i * .9))
        CHARS[i](c, xx, 760 - hop - (40 if i == 3 else 0), (.55, .52, .45, .5, .42)[i], T, 0)
    save_end(c, x.k(x.ws("save"), .1), 1060, "DHANTERAS WALE DOST KO BHEJO", x.k(x.ws("bhejo"), .1))


EP = {"voice": {"hi": "sonabolta_hi"}, "cap": CAP, "icons": False, "tempo": {"hi": 1.12}, "gap": 0.22,
      "hook": {"hi": ["AGAR SONA BOL SAKTA...", "1 GRAM SE 12 KILO TAK"]},
      "foot": {"hi": "Koi bhaav nahi, sirf jaankari. Sirf education ke liye, financial advice nahi."},
      "glow": {"hi": ((1.0, 0.56, 0.16), (1.0, 0.78, 0.25))}, "music": "m07_indian_fusion.mp3",
      "layout": ["gold"] * 8, "beats": [b0, b1, b2, b3, b4, b5, b6, b7], "alive": True}

"""XAU HINDI: averaging down (remake of @tradingstation_academy DhKrBxLPV0P, 55,691 shares / 220,657 likes, 3.2M views).
Their 17 s wordless skit: a trader buys, price drops, he raises the quantity and buys more at a worse price while his
friend panics, luck saves him, end card 'do not copy'. Same beats (buy, drop, add more, lucky bounce, warning) turned
into a lesson with our own numbers: 1 lot at 100, 2 at 95, 4 at 90 (example account $10,000, 1 lot = 100 oz), version A
bounces and he feels like a genius, version B (same chart, next day) falls to 80 and the margin call closes everything.
Ends on one rule: never add to a losing trade, the stop loss decides. Viraj voice (story)."""
import math
from split import series, candles, text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.hikit import SAFF, TEAL, CARD, header, save_end, phone, fmt

CAP = {"hi": [
 "Gold gira, aur usne quantity double kar di. Kabhi bach jaata hai, lekin ek din account khatam.",
 "100 par ek lot buy. Price 95 aaya. Stop loss nahi, socha sasta mil raha hai.",
 "95 par do lot aur, 90 par chaar lot aur. Ise kehte hain averaging down, haarti trade mein aur paisa daalna.",
 "Kismat se gold wapas 100 ke upar, sab green, aur woh khud ko genius samajhne laga.",
 "Agle din wahi chart. Gold 80 tak gira. Saat lot, yaani har dollar par saat guna nuksaan.",
 "Phir margin call: paisa kam pada, broker ne saari trades band kar di. Das hazaar mein se nau hazaar gaye.",
 "Rule simple hai: haarti trade mein kabhi add mat karo. Faisla stop loss karega, ummeed nahi.",
 "Save karo, aur us dost ko bhejo jo loss mein quantity badhaata hai."]}

R = (100, 700, 690, 1220)
LO, HI = 77.0, 105.0
NSLOT = 26
V = lambda p: (p - LO) / (HI - LO)
P = lambda v: LO + v * (HI - LO)
YP = lambda p: R[3] - V(p) * (R[3] - R[1])
SA = series([(0, V(101)), (.3, V(102)), (1, V(95))], 8, 41, .012)
SB = series([(0, V(95)), (.5, V(92)), (1, V(90))], 7, 42, .012)
SC = series([(0, V(90)), (.6, V(98)), (1, V(102.5))], 9, 43, .014)
SD = series([(0, V(90)), (.5, V(85)), (1, V(80))], 10, 44, .014)
ENTRIES = [(100, 1), (95, 2), (90, 4)]
PURP = (0.62, 0.45, 1.0)


def chart(c, parts, reveal, a=1.0):
    """parts: list of candle arrays shown one after the other; the last one grows with reveal (0..1)"""
    cw = (R[2] - R[0]) / NSLOT; x = R[0]; last = None
    for j, d in enumerate(parts):
        k = 1.0 if j < len(parts) - 1 else reveal
        w = cw * len(d)
        candles(c, (x, R[1], x + w, R[3]), d, k, a)
        n = int(len(d) * k)
        if n > 0: last = d[min(len(d), max(1, math.ceil(len(d) * k))) - 1][3]
        x += w
    return last, x


def entry_line(c, price, lots, k, col=TEAL):
    if k <= 0: return
    y = YP(price); x1 = R[0] + (R[2] - R[0]) * eout(k)
    c.set_source_rgba(*col, .9); c.set_line_width(3); c.set_dash([10, 7]); c.move_to(R[0], y); c.line_to(x1, y); c.stroke(); c.set_dash([])
    pill(c, f"{lots} LOT @ {price}", R[0] + 95, y - 22, k, col, INK, 22, 10, False)


def panel(c, x, lots, pnl, T, k=1.0, acct=None):
    """right side scoreboard: lots, P/L, account"""
    if k <= 0: return
    rr(c, 720, 700, 230, 520, 22); c.set_source_rgba(*CARD, .96 * k); c.fill_preserve()
    c.set_source_rgba(*(DN if pnl < 0 else TEAL), k); c.set_line_width(3); c.stroke()
    text(c, "LOTS", 835, 750, 26, MUTED, k, "bold"); text(c, str(lots), 835, 840, 92, GOLD, k, "anton")
    text(c, "P / L", 835, 910, 26, MUTED, k, "bold")
    col = UP if pnl >= 0 else DN; sh = 3 * math.sin(T * 30) if pnl < -3000 else 0
    text(c, ("+$" if pnl >= 0 else "-$") + fmt(abs(pnl)), 835 + sh, 975, 46, col, k, "anton", maxw=210)
    a = 10000 + pnl if acct is None else acct
    text(c, "ACCOUNT", 835, 1050, 24, MUTED, k, "bold")
    rr(c, 745, 1075, 180, 28, 10); c.set_source_rgba(.2, .2, .25, k); c.fill()
    fr = clamp(a / 16400)
    rr(c, 745, 1075, max(12, 180 * fr), 28, 10); c.set_source_rgba(*(UP if a >= 10000 else (DN if a < 4000 else SAFF)), k); c.fill()
    text(c, "$" + fmt(max(0, a)), 835, 1150, 40, WHITE, k, "anton")


def face(c, x, y, mood, T, k=1.0):
    """the trader: a round head; mood 0 calm, 1 grin, -1 panic"""
    if k <= 0: return
    c.save(); c.translate(x, y + 4 * math.sin(T * 3)); c.scale(eob(k), eob(k))
    c.arc(0, 0, 56, 0, 2 * math.pi); c.set_source_rgba(0.86, 0.62, 0.42, 1); c.fill()
    c.arc(0, -26, 52, math.pi * 1.05, math.pi * 1.95); c.set_source_rgba(.12, .1, .1, 1); c.fill()   # hair
    for ex in (-20, 20):
        r = 9 if mood >= 0 else 12
        c.arc(ex, -4, r, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 1); c.fill()
        c.arc(ex, -4, 4, 0, 2 * math.pi); c.set_source_rgba(0, 0, 0, 1); c.fill()
    c.set_source_rgba(.25, .05, .05, 1); c.set_line_width(5)
    if mood > 0:
        c.arc(0, 14, 22, .15 * math.pi, .85 * math.pi); c.stroke()
    elif mood < 0:
        c.arc(0, 30, 12, 0, 2 * math.pi); c.fill()
        c.set_source_rgba(.5, .8, 1, 1); c.arc(46, -20 + 10 * ((T * 2) % 1), 7, 0, 2 * math.pi); c.fill()   # sweat
    else:
        c.move_to(-14, 22); c.line_to(14, 22); c.stroke()
    c.restore()


def pnl_at(p, n):
    return int(sum((p - e) * l * 100 for e, l in ENTRIES[:n]))


def b0(x):
    c = x.c; header(c, "LOT DOUBLE", clamp(.5 + x.k(0, .1)), x.T, DN)
    r = clamp(.35 + x.f * 1.4)
    last, _ = chart(c, [SA, SB], r)
    n = 1 + (r > .45) + (r > .8)
    for i in range(n):
        entry_line(c, *ENTRIES[i], 1)
    lots = sum(l for _, l in ENTRIES[:n]); p = P(last) if last else 100
    panel(c, x, lots, pnl_at(p, n), x.T)
    face(c, 600, 640, -1 if n > 2 else 0, x.T)


def b1(x):
    c = x.c; header(c, "PEHLI BUY", 1, x.T)
    last, _ = chart(c, [SA], clamp(.35 + x.f * 1.3))
    entry_line(c, 100, 1, x.k(.03, .12))
    p = P(last) if last else 101; panel(c, x, 1, pnl_at(min(p, 100.5), 1), x.T)
    ks = x.k(x.ws("Stop") - .02, .1)
    if ks > 0:
        pill(c, "STOP LOSS: NAHI", 400, 1190, ks, DN, WHITE, 30, 14)
    kk = x.k(x.ws("sasta") - .03, .1)
    face(c, 600, 640, 1 if kk > 0 else 0, x.T)
    pill(c, "SASTA MIL RAHA HAI!", 360, 640, kk, SAFF, INK, 28, 12)


def b2(x):
    c = x.c; header(c, "AUR LOT, AUR LOT", 1, x.T, SAFF)
    last, _ = chart(c, [SA, SB], clamp(x.f * 1.6))
    k2 = x.k(x.ws("95") - .02, .1); k3 = x.k(x.ws("90") - .02, .1)
    entry_line(c, 100, 1, 1); entry_line(c, 95, 2, k2, SAFF); entry_line(c, 90, 4, k3, DN)
    n = 1 + (k2 > 0) + (k3 > 0); p = P(last) if last else 95
    panel(c, x, sum(l for _, l in ENTRIES[:n]), pnl_at(p, n), x.T)
    face(c, 600, 640, 0, x.T)
    ka = x.k(x.ws("averaging") - .03, .1)
    if ka > 0:
        c.save(); c.translate(400, 1150); s = eob(ka); c.scale(s, s)
        rr(c, -300, -60, 600, 120, 20); c.set_source_rgba(.07, .05, .1, .95); c.fill_preserve(); c.set_source_rgba(*PURP, 1); c.set_line_width(4); c.stroke()
        text(c, "AVERAGING DOWN", 0, 4, 46, PURP, 1, "anton"); text(c, "HAARTI TRADE MEIN AUR PAISA", 0, 42, 22, WHITE, 1, "bold")
        c.restore()


def b3(x):
    c = x.c; header(c, "VERSION A: KISMAT", 1, x.T, UP)
    last, _ = chart(c, [SA, SB, SC], clamp(.1 + x.f * 1.5))
    for e in ENTRIES: entry_line(c, e[0], e[1], 1, UP)
    p = P(last) if last else 90; pnl = pnl_at(p, 3)
    panel(c, x, 7, pnl, x.T)
    kg = x.k(x.ws("genius") - .03, .1)
    face(c, 600, 640, 1 if pnl > 0 else 0, x.T)
    if kg > 0:
        pill(c, "MAIN GENIUS HOON!", 360, 640, kg, UP, INK, 30, 12)
        for i in range(8):   # little confetti
            a = i * .8 + x.T * 2; rd = 90 + 20 * math.sin(x.T * 4 + i)
            c.arc(600 + rd * math.cos(a), 640 + rd * math.sin(a) * .6, 6, 0, 2 * math.pi); c.set_source_rgba(*(GOLD if i % 2 else UP), kg); c.fill()


def b4(x):
    c = x.c; header(c, "VERSION B: AGLA DIN", 1, x.T, DN)
    rw = x.k(0, .14)
    if rw < 1:   # rewind: the bounce rolls back, tape lines
        last, _ = chart(c, [SA, SB, SC], 1 - rw)
        for i in range(10):
            yy = 600 + (i * 67 + x.T * 900) % 650
            c.set_source_rgba(1, 1, 1, .12); c.rectangle(0, yy, 1080, 4); c.fill()
        text(c, "<<", 400, 960, 120, WHITE, .6 * (1 - rw), "anton")
        panel(c, x, 7, pnl_at(P(last) if last else 90, 3), x.T)
        face(c, 600, 640, 0, x.T); return
    last, _ = chart(c, [SA, SB, SD], clamp((x.f - .14) * 1.5))
    for e in ENTRIES: entry_line(c, e[0], e[1], 1, DN)
    p = P(last) if last else 90; pnl = pnl_at(p, 3)
    panel(c, x, 7, pnl, x.T)
    face(c, 600, 640, -1, x.T)
    pill(c, "7 LOT = 7 GUNA NUKSAAN", 400, 1190, x.k(x.ws("Saat") - .03, .1), DN, WHITE, 28, 12)


def b5(x):
    c = x.c; header(c, "MARGIN CALL", 1, x.T, DN)
    last, _ = chart(c, [SA, SB, SD], 1, .35)
    kd = clamp(x.f * 1.6)
    acct = int(10000 - 9000 * eout(kd))
    panel(c, x, 0 if x.k(x.ws("band"), .05) > 0 else 7, acct - 10000, x.T, 1, acct)
    face(c, 600, 640, -1, x.T)
    phone(c, 400, 900, x.k(x.ws("margin") - .02, .12), x.T, "MARGIN CALL", "PAISA KAM PADA: TRADES BAND")
    kb = x.k(x.ws("band"), .1)
    if kb > 0:
        for i, e in enumerate(ENTRIES):
            y = YP(e[0]); c.set_source_rgba(*DN, kb); c.set_line_width(7)
            c.move_to(R[0] + 20, y - 18); c.line_to(R[0] + 60, y + 18); c.move_to(R[0] + 60, y - 18); c.line_to(R[0] + 20, y + 18); c.stroke()
    pill(c, "$10,000 SE $1,000", 400, 1150, x.k(x.ws("nau") - .03, .1), DN, WHITE, 34, 14)


def b6(x):
    c = x.c; header(c, "RULE", clamp(.5 + x.k(0, .1)), x.T, TEAL)
    k1 = clamp(.4 + x.k(0, .12))
    c.save(); c.translate(540, 820); s = eob(k1); c.scale(s, s)
    rr(c, -330, -110, 660, 220, 26); c.set_source_rgba(*CARD, .97); c.fill_preserve(); c.set_source_rgba(*DN, 1); c.set_line_width(4); c.stroke()
    rr(c, -280, -60, 200, 120, 18); c.set_source_rgba(*UP, .9); c.fill(); text(c, "+ ADD", -180, 18, 48, INK, 1, "anton")
    kx = x.k(x.ws("add") - .02, .12)
    if kx > 0:
        c.set_source_rgba(*DN, 1); c.set_line_width(14); e = eout(kx)
        c.move_to(-290, -70); c.line_to(-290 + 220 * e, -70 + 140 * e); c.stroke()
        c.move_to(-70, -70); c.line_to(-70 - 220 * e, -70 + 140 * e); c.stroke()
    text(c, "HAARTI TRADE", 120, -10, 46, WHITE, 1, "anton"); text(c, "MEIN ADD NAHI", 120, 50, 46, DN, 1, "anton")
    c.restore()
    ks = x.k(x.ws("Faisla") - .03, .12)
    if ks > 0:
        c.save(); c.translate(540, 1100); s = eob(ks); c.scale(s, s)
        rr(c, -330, -70, 660, 140, 24); c.set_source_rgba(*TEAL, .95); c.fill()
        text(c, "STOP LOSS DECIDE KAREGA", 0, 0, 40, INK, 1, "anton"); text(c, "UMMEED NAHI", 0, 44, 28, INK, 1, "bold")
        c.restore()
        c.set_source_rgba(*DN, .9); c.set_line_width(4); c.set_dash([12, 8])   # a live stop line under the card
        y = 1205 + 4 * math.sin(x.T * 4); c.move_to(230, y); c.line_to(230 + 620 * eout(ks), y); c.stroke(); c.set_dash([])


def b7(x):
    c = x.c; header(c, "YAAD RAKHO", clamp(.5 + x.k(0, .1)), x.T, TEAL)
    save_end(c, clamp(.6 + x.f * 4), 820, "JO LOSS MEIN QUANTITY BADHAATA HAI", x.k(x.ws("loss") - .05, .12))
    for i in range(7):   # the 7 lots fall away one by one
        k = clamp(x.f * 3 - i * .2); y = 1150 + 260 * ease(k) ** 2
        if y < 1260:
            rr(c, 200 + i * 100, y, 80, 40, 8); c.set_source_rgba(*SAFF, 1 - k * .7); c.fill()


EP = {"voice": {"hi": "avgdown_hi"}, "cap": CAP, "icons": False, "tempo": {"hi": 1.08}, "gap": 0.2,
      "hook": {"hi": ["GOLD GIRA, LOT DOUBLE KIYA", "BACHEGA YA ACCOUNT JAAYEGA?"]},
      "foot": {"hi": "Example numbers (1 lot = 100 oz). Sirf education ke liye, financial advice nahi."},
      "glow": {"hi": ((0.95, 0.3, 0.3), (0.16, 0.7, 0.75))}, "music": "m01_tense_cinematic.mp3",
      "layout": ["gold"] * 8, "beats": [b0, b1, b2, b3, b4, b5, b6, b7], "alive": True}

"""XAU HINDI: overtrading (remake of @bihari.das_trading DILd1UvzDYp, 22,507 shares / 62,506 likes, 1.13M views).
Same structure: you already made your money in trade 1 or 2 but keep clicking; the reason is not money, you run from
boredom and want to feel busy; every click digs a deeper pit; it is a psychological problem, not a technical one, so
more chart hours won't fix it; trading is a game of patience, not addiction; save. Their talking head becomes a desk
story: he is up after 2 trades, keeps clicking, a pit opens under his chair, the P/L slides red, his friend closes the
laptop after trade 2. We add 2 fixes they skip (max 3 trades a day, stop after the target or 2 losses). Viraj voice."""
import math
from split import series, candles, text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.hikit import SAFF, TEAL, CARD, PAPER, header, save_end, fmt

CAP = {"hi": [
 "Do trades mein profit ho gaya tha. Phir bhi usne laptop band nahi kiya.",
 "Trade teen, chaar, paanch. Paisa kamaane ke liye nahi, bore hone se bachne ke liye. Ise kehte hain overtrading.",
 "Har click par lagta tha kuch kaam ho raha hai. Lekin har click ke saath gaddha aur gehra hota gaya.",
 "Shaam tak din ka saara profit gaya, aur account laal mein. Usi din uske dost ne do trades ke baad laptop band kar diya tha.",
 "Overtrading chart ki problem nahi, mann ki problem hai. Isliye zyada chart dekhne se nahi rukti.",
 "Do rule likh kar screen par chipka do. Din mein maximum teen trades. Aur din ka target ya do loss, phir laptop band.",
 "Trading patience ka game hai, addiction ka nahi. Save karo, aur us dost ko bhejo jo profit ke baad bhi click karta rehta hai."]}

PURP = (0.62, 0.45, 1.0)
PNL = [0, 120, 200, 140, 90, 20, -60, -150]   # after trade n (example numbers)


def pnl_at(t):
    i = int(clamp(t / 7) * 7); f = t - i
    if i >= 7: return PNL[7]
    return PNL[i] + (PNL[i + 1] - PNL[i]) * clamp(f)


def face(c, x, y, mood, T, k=1.0, s=1.0, hair=(.12, .1, .1)):
    if k <= 0: return
    c.save(); c.translate(x, y + 3 * math.sin(T * 3)); c.scale(s * eob(k), s * eob(k))
    c.arc(0, 0, 56, 0, 2 * math.pi); c.set_source_rgba(0.86, 0.62, 0.42, 1); c.fill()
    c.arc(0, -26, 52, math.pi * 1.05, math.pi * 1.95); c.set_source_rgba(*hair, 1); c.fill()
    for ex in (-20, 20):
        c.arc(ex, -4, 10 if mood > -1 else 12, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 1); c.fill()
        c.arc(ex + 3 * math.sin(T * 9) * (mood == 2), -4, 4, 0, 2 * math.pi); c.set_source_rgba(0, 0, 0, 1); c.fill()
    c.set_source_rgba(.25, .05, .05, 1); c.set_line_width(5)
    if mood == 1:
        c.arc(0, 14, 22, .15 * math.pi, .85 * math.pi); c.stroke()
    elif mood == -1:
        c.arc(0, 30, 12, 0, 2 * math.pi); c.fill()
        c.set_source_rgba(.5, .8, 1, 1); c.arc(46, -20 + 10 * ((T * 2) % 1), 7, 0, 2 * math.pi); c.fill()
    else:
        c.move_to(-14, 22); c.line_to(14, 22); c.stroke()
    c.restore()


def laptop(c, x, y, pnl, trades, k=1.0, closed=0.0, s=1.0, T=0):
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(s * eob(k), s * eob(k))
    rr(c, -190, 60, 380, 26, 8); c.set_source_rgba(0.55, 0.58, 0.65, 1); c.fill()      # base
    hgt = 220 * (1 - eout(closed))
    if hgt > 4:
        rr(c, -170, 60 - hgt, 340, hgt, 14); c.set_source_rgba(0.1, 0.11, 0.16, 1); c.fill_preserve()
        c.set_source_rgba(0.55, 0.58, 0.65, 1); c.set_line_width(6); c.stroke()
        if hgt > 150:
            col = UP if pnl >= 0 else DN
            text(c, ("+$" if pnl >= 0 else "-$") + fmt(abs(pnl)), 0, -60, 64, col, 1, "anton")
            text(c, f"TRADES: {trades}", 0, 10, 30, WHITE, 1, "bold")
    c.restore()


def hole(c, x, y, depth, k=1.0):
    if depth <= 0: return
    w = 260 + 60 * depth
    c.save(); c.translate(x, y); c.scale(1, 0.28)
    c.arc(0, 0, w / 2, 0, 2 * math.pi); c.set_source_rgba(0.0, 0.0, 0.0, 0.95 * k); c.fill()
    c.set_source_rgba(*PURP, 0.6 * k); c.set_line_width(8); c.arc(0, 0, w / 2, 0, 2 * math.pi); c.stroke()
    c.restore()
    for i in range(int(depth * 4)):   # depth rings going down
        c.set_source_rgba(*PURP, 0.35 * k); c.set_line_width(3)
        c.save(); c.translate(x, y + 18 + i * 22); c.scale(1, .25); c.arc(0, 0, w / 2 - 30 - i * 20, 0, math.pi); c.stroke(); c.restore()


def desk(c, x, trades, pnl, depth, mood, T, closed=0.0, cx=540, k=1.0, sink=0.0, sc=1.35):
    c.save(); c.translate(cx, 950); c.scale(sc, sc); c.translate(-cx, -950)
    _desk(c, x, trades, pnl, depth, mood, T, closed, cx, k, sink); c.restore()


def _desk(c, x, trades, pnl, depth, mood, T, closed=0.0, cx=540, k=1.0, sink=0.0):
    hole(c, cx, 1150, depth, k)
    face(c, cx, 730 + 90 * sink, mood, T, k)
    rr(c, cx - 70, 820 + 90 * sink, 140, 150, 30); c.set_source_rgba(*SAFF, k); c.fill()   # body
    rr(c, cx - 260, 990, 520, 20, 6); c.set_source_rgba(0.45, 0.3, 0.2, k); c.fill()        # desk
    laptop(c, cx, 920, pnl, trades, k, closed, 0.75, T)


def clickfx(c, x, y, T, k):
    if k <= 0: return
    ph = (T * 3) % 1
    c.set_source_rgba(*GOLD, k * (1 - ph)); c.set_line_width(4); c.arc(x, y, 20 + 50 * ph, 0, 2 * math.pi); c.stroke()
    text(c, "CLICK", x, y - 70 - 20 * ph, 30, GOLD, k * (1 - ph), "anton")


def b0(x):
    c = x.c; header(c, "PROFIT HO GAYA", clamp(.5 + x.k(0, .1)), x.T, UP)
    t = 1 + clamp(0.1 + x.f * 1.6)
    desk(c, x, int(t), int(pnl_at(t)), 0, 1, x.T)
    kn = x.k(x.ws("band"), .1)
    pill(c, "LAPTOP BAND? NAHI", 540, 1200, kn, DN, WHITE, 32, 16)
    clickfx(c, 700, 860, x.T, kn)


def b1(x):
    c = x.c; header(c, "TRADE 3, 4, 5...", 1, x.T, SAFF)
    t = 2 + 3 * clamp(x.f * 1.6)
    desk(c, x, int(t), int(pnl_at(t)), 0.3 * clamp(x.f * 2), 2, x.T)
    clickfx(c, 700, 860, x.T, 1)
    kb = x.k(x.ws("bore") - .02, .1)
    if kb > 0:   # a thought bubble: BORE
        c.save(); c.translate(300, 640); s = eob(kb); c.scale(s, s)
        rr(c, -130, -55, 260, 110, 50); c.set_source_rgba(*WHITE, .95); c.fill()
        c.arc(110, 70, 16, 0, 2 * math.pi); c.fill(); c.arc(150, 100, 9, 0, 2 * math.pi); c.fill()
        text(c, "BORE HO RAHA", 0, 12, 32, INK, 1, "anton"); c.restore()
    pill(c, "OVERTRADING = BINA ZAROORAT TRADES", 540, 1200, x.k(x.ws("overtrading"), .1), PURP, WHITE, 28, 14)


def b2(x):
    c = x.c; header(c, "HAR CLICK = GADDHA GEHRA", 1, x.T, PURP)
    t = 5 + 1.5 * clamp(x.f * 1.4)
    d = 0.3 + 1.2 * clamp(x.f * 1.2)
    desk(c, x, int(t), int(pnl_at(t)), d, 2, x.T, sink=0.4 * clamp(x.f))
    clickfx(c, 700, 860, x.T, 1)
    kk = x.k(x.ws("kaam"), .1) * (1 - x.k(x.ws("Lekin"), .08))
    pill(c, "LAGTA HAI KAAM HO RAHA HAI", 540, 640, kk, TEAL, INK, 30, 14)
    pill(c, "ASAL MEIN: GADDHA", 540, 640, x.k(x.ws("gaddha"), .1), PURP, WHITE, 30, 14)


def b3(x):
    c = x.c; header(c, "SHAAM TAK", 1, x.T, DN)
    kd = x.k(x.ws("dost"), .2)
    off = 200 * eout(kd)
    t = 6.5 + 0.5 * clamp(x.f * 2)
    desk(c, x, 7, int(pnl_at(t)), 1.5, -1, x.T, cx=540 - off, sink=0.4, sc=1.35 - 0.35 * eout(kd))
    if kd > 0:   # the friend on the right: closed his laptop after trade 2, keeps +$200
        cl = x.k(x.ws("band") - .02, .15)
        face(c, 540 + off + 40, 760, 1, x.T, kd, 0.9, (.35, .2, .1))
        rr(c, 540 + off - 20, 815, 120, 140, 28); c.set_source_rgba(*TEAL, kd); c.fill()
        laptop(c, 540 + off + 40, 920, 200, 2, kd, cl, 0.55, x.T)
        pill(c, "DOST: 2 TRADES, +$200", 540, 1210, kd, TEAL, INK, 26, 12)
    pill(c, "PROFIT GAYA, ACCOUNT LAAL", 540, 640, x.k(x.ws("laal"), .1) * (1 - kd), DN, WHITE, 30, 14)


def b4(x):
    c = x.c; header(c, "MANN KI PROBLEM", 1, x.T, PURP)
    k1 = clamp(.5 + x.k(0, .1))
    # chart icon (crossed) on the left, a head with a spinning swirl on the right
    c.save(); c.translate(300, 860); s = eob(k1); c.scale(s, s)
    rr(c, -150, -110, 300, 220, 20); c.set_source_rgba(*CARD, 1); c.fill()
    candles(c, (-130, -90, 130, 90), series([(0, .3), (.5, .7), (1, .4)], 10, 93, .03), 1)
    kx = x.k(x.ws("chart"), .12)
    if kx > 0:
        e = eout(kx); c.set_source_rgba(*DN, 1); c.set_line_width(12); c.move_to(-160, -120); c.line_to(-160 + 320 * e, -120 + 240 * e); c.stroke()
    c.restore()
    text(c, "CHART NAHI", 300, 1050, 36, DN, x.k(x.ws("chart"), .1), "anton")
    km = x.k(x.ws("mann"), .12)
    if km > 0:
        c.save(); c.translate(780, 860); s = eob(km); c.scale(s, s)
        c.arc(0, -20, 110, 0, 2 * math.pi); c.set_source_rgba(*PURP, .25); c.fill()
        c.arc(0, -20, 110, 0, 2 * math.pi); c.set_source_rgba(*PURP, 1); c.set_line_width(6); c.stroke()
        c.set_line_width(7)
        for i in range(3):
            c.arc(0, -20, 30 + i * 22, x.T * 4 + i, x.T * 4 + i + 4.2); c.stroke()
        c.restore()
        text(c, "MANN", 780, 1050, 40, PURP, km, "anton")
    pill(c, "ZYADA CHART = ILAAJ NAHI", 540, 1200, x.k(x.ws("zyada"), .1), WHITE, INK, 30, 14)


def sticky(c, x, y, s1, s2, k, col, ang):
    if k <= 0: return
    c.save(); c.translate(x, y - 60 * (1 - eout(k))); c.rotate(ang); s = eob(k); c.scale(s, s)
    rr(c, -190, -110, 380, 220, 8); c.set_source_rgba(*col, 1); c.fill()
    text(c, s1, 0, -10, 56, INK, 1, "anton", maxw=350); text(c, s2, 0, 60, 30, INK, 1, "bold", maxw=350)
    c.restore()


def b5(x):
    c = x.c; header(c, "2 RULE, SCREEN PAR", 1, x.T, TEAL)
    rr(c, 160, 640, 760, 520, 26); c.set_source_rgba(0.1, 0.11, 0.16, 1); c.fill_preserve(); c.set_source_rgba(0.55, 0.58, 0.65, 1); c.set_line_width(8); c.stroke()
    candles(c, (200, 680, 880, 1120), series([(0, .4), (.5, .6), (1, .45)], 22, 94, .03), 1, .3)
    sticky(c, 350, 850, "MAX 3 TRADES", "har din, bas", x.k(x.ws("maximum") - .03, .12), (1, .88, .35), -0.06)
    sticky(c, 720, 960, "TARGET YA 2 LOSS", "phir laptop band", x.k(x.ws("target") - .03, .12), (0.55, 0.95, 0.75), 0.05)


def b6(x):
    c = x.c; header(c, "PATIENCE, ADDICTION NAHI", clamp(.5 + x.k(0, .1)), x.T, TEAL)
    save_end(c, clamp(x.k(x.ws("Save") - .03, .12)), 820, "JO PROFIT KE BAAD BHI CLICK KARTA HAI", x.k(x.ws("profit") - .05, .12))
    kp = 1 - x.k(x.ws("Save") - .03, .1)
    if kp > 0:
        laptop(c, 540, 900, 200, 2, kp, clamp(x.f * 3), 0.9, x.T)
    pill(c, "MAX 3 TRADES  |  TARGET YA 2 LOSS = BAND", 540, 1150, x.k(x.ws("Save"), .1), (1, .88, .35), INK, 26, 12)


EP = {"voice": {"hi": "overtrade_hi"}, "cap": CAP, "icons": False, "tempo": {"hi": 1.03}, "gap": 0.25,
      "hook": {"hi": ["2 TRADE MEIN PROFIT", "PHIR BHI CLICK, CLICK, CLICK"]},
      "foot": {"hi": "Example numbers. Sirf education ke liye, financial advice nahi."},
      "glow": {"hi": ((0.62, 0.45, 1.0), (1.0, 0.56, 0.16))}, "music": "m04_dark_trap.mp3",
      "layout": ["gold"] * 7, "beats": [b0, b1, b2, b3, b4, b5, b6], "alive": True}

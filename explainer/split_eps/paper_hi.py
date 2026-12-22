"""XAU HINDI: paper trading, nakli paise se gold trading seekho (remake of @aayush.trades Ddg0ZXbJbiF, 23,706 shares /
61,960 likes, 1.4M views). Same structure: promise (trade gold with fake money), open the chart app, pick gold, connect
paper trading in the trading panel, practice balance, buy and sell panel with market order, limit order and stop loss,
choose quantity, press buy, test as much as you like, then start real with a small amount. Our own illustrated phone
(no real app name or logo), every order word explained, plus our value add: a 3 point check before real money and the
honest line that practice has no fear. Bunty voice (lesson)."""
import math
import cairocffi as cairo
from split import text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.hikit import SAFF, TEAL, CARD, header, save_end, row, fmt

CAP = {"hi": [
 "Asli paisa lagaaye bina gold trading seekho, nakli paison se, bilkul free.",
 "Ise kehte hain paper trading: practice account, nakli balance, lekin chart bilkul asli.",
 "Chart app kholo, gold ka chart chuno, aur trading panel mein paper trading connect karo.",
 "Ab order chuno. Market order matlab abhi ke bhaav par. Limit order matlab apne chune hue bhaav par.",
 "Stop loss bhi lagao, yaani nuksaan ki seema. Quantity chuno, buy dabao, trade lag gayi.",
 "Real paise se pehle teen check: 50 practice trades likho, har trade mein stop loss, aur loss waale din bhi plan follow karo.",
 "Sach ye hai, practice mein darr nahi hota, real mein hota hai. Isliye chhoti amount se shuru karo.",
 "Save karo, aur us dost ko share karo jo seedha real paise se shuru karne waala hai."]}

PX, PY, PW, PH = 540, 950, 400, 600          # phone centre and size
SX0, SY0, SX1, SY1 = PX - PW / 2 + 22, PY - PH / 2 + 60, PX + PW / 2 - 22, PY + PH / 2 - 40
BLUE = (0.30, 0.55, 1.0)


def gold_line(c, x0, y0, x1, y1, T, k=1.0, col=GOLD):
    """a live price line that keeps moving"""
    n = 50; c.set_source_rgba(*col, 1); c.set_line_width(4)
    for i in range(int(n * eout(k)) + 1):
        u = i / n; v = .5 + .22 * math.sin(u * 7 + T * 1.2) + .12 * math.sin(u * 17 + T * 2.3) + .15 * (u - .5)
        (c.move_to if i == 0 else c.line_to)(x0 + (x1 - x0) * u, y1 - (y1 - y0) * v)
    c.stroke()
    return y1 - (y1 - y0) * (.5 + .22 * math.sin(7 + T * 1.2) + .12 * math.sin(17 + T * 2.3) + .075)


def phone_frame(c, k, T, tilt=0.0):
    if k <= 0: return False
    s = max(.01, eob(k)); c.save(); c.translate(PX, PY + 6 * math.sin(T * 1.5)); c.rotate(tilt); c.scale(s, s); c.translate(-PX, -PY)
    rr(c, PX - PW / 2 - 10, PY - PH / 2 - 10, PW + 20, PH + 20, 54); c.set_source_rgba(.75, .62, .35, 1); c.fill()
    rr(c, PX - PW / 2, PY - PH / 2, PW, PH, 46); c.set_source_rgba(.05, .06, .09, 1); c.fill()
    rr(c, PX - 50, PY - PH / 2 + 14, 100, 24, 12); c.set_source_rgba(0, 0, 0, 1); c.fill()
    text(c, "PRACTICE MODE", PX, PY - PH / 2 + 52, 18, SAFF, 1, "bold")
    return True


def phone_end(c):
    c.restore()


def tap(c, x, y, k):
    """a finger tap ripple"""
    if k <= 0 or k >= 1: return
    c.set_source_rgba(1, 1, 1, .8 * (1 - k)); c.set_line_width(5); c.arc(x, y, 20 + 50 * k, 0, 2 * math.pi); c.stroke()
    c.arc(x, y, 14, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, .5 * (1 - k)); c.fill()


def notes(c, x, y, k, T):
    """a stack of fake notes stamped PRACTICE"""
    if k <= 0: return
    for i in range(5):
        kk = clamp(k * 2 - i * .2)
        if kk <= 0: continue
        yy = y - i * 18 - 30 * (1 - eout(kk))
        c.save(); c.translate(x, yy); c.rotate(-.08 + .03 * i + .02 * math.sin(T * 2 + i))
        rr(c, -110, -40, 220, 80, 10); c.set_source_rgba(.35, .62, .40, 1); c.fill_preserve(); c.set_source_rgba(.2, .4, .25, 1); c.set_line_width(3); c.stroke()
        c.arc(0, 0, 24, 0, 2 * math.pi); c.set_source_rgba(.5, .8, .55, 1); c.fill()
        text(c, "$", 0, 12, 34, (.2, .4, .25), 1, "anton")
        c.restore()
    if k * 1.5 - .3 <= 0.02: return
    c.save(); c.translate(x, y - 60); c.rotate(-.2); s = max(.01, eob(clamp(k * 1.5 - .3))); c.scale(s, s)
    rr(c, -110, -30, 220, 60, 8); c.set_source_rgba(*DN, .9); c.set_line_width(5); c.stroke()
    text(c, "PRACTICE", 0, 16, 40, DN, 1, "anton"); c.restore()


def chart_screen(c, T, k=1.0):
    rr(c, SX0, SY0 + 40, SX1 - SX0, 250, 16); c.set_source_rgba(.08, .09, .13, 1); c.fill()
    text(c, "XAU/USD  GOLD", SX0 + 16, SY0 + 22, 24, WHITE, 1, "anton", "l")
    return gold_line(c, SX0 + 10, SY0 + 60, SX1 - 10, SY0 + 280, T, k)


def b0(x):
    c = x.c
    if phone_frame(c, clamp(.5 + x.k(0, .1)), x.T):
        chart_screen(c, x.T)
        bal = 100000 * eout(clamp(.3 + x.f * 1.5))
        text(c, "BALANCE", PX, SY0 + 340, 24, MUTED, 1, "bold")
        text(c, f"${int(bal):,}", PX, SY0 + 400, 58, GOLD, 1, "anton")
        rr(c, SX0 + 20, SY1 - 70, SX1 - SX0 - 40, 60, 16); c.set_source_rgba(*UP, 1); c.fill()
        text(c, "FREE", PX, SY1 - 28, 34, INK, 1, "anton")
        phone_end(c)
    notes(c, 190, 1180, clamp(.4 + x.f * 2), x.T)


def b1(x):
    c = x.c; header(c, "PAPER TRADING", 1, x.T)
    if phone_frame(c, 1, x.T):
        chart_screen(c, x.T)
        text(c, "$100,000", PX, SY0 + 400, 58, GOLD, 1, "anton"); text(c, "NAKLI BALANCE", PX, SY0 + 340, 24, MUTED, 1, "bold")
        phone_end(c)
    for w, s, xx, yy, col, tx, ty in (("practice", "PRACTICE ACCOUNT", 250, 610, TEAL, PX - 120, PY - PH / 2 + 50),
                                     ("balance", "NAKLI BALANCE", 810, 1150, SAFF, PX + 100, SY0 + 390),
                                     ("chart", "CHART ASLI", 840, 700, UP, PX + 120, SY0 + 160)):
        k = x.k(x.ws(w) - .03, .1)
        if k <= 0: continue
        c.set_source_rgba(*col, k); c.set_line_width(3); c.move_to(xx, yy); c.line_to(xx + (tx - xx) * eout(k), yy + (ty - yy) * eout(k)); c.stroke()
        pill(c, s, xx, yy, k, col, INK, 28, 12)


def b2(x):
    c = x.c; header(c, "3 TAP SETUP", 1, x.T, TEAL)
    kg = x.k(x.ws("gold") - .03, .12); kc = x.k(x.ws("connect") - .05, .12); kp = x.k(x.ws("trading") - .03, .1)
    if phone_frame(c, 1, x.T):
        if kp <= 0:   # list of markets, gold gets tapped
            for i, (s, sub) in enumerate((("NIFTY 50", "index"), ("XAU/USD", "gold"), ("BTC/USD", "crypto"), ("EUR/USD", "forex"))):
                y = SY0 + 40 + i * 90; on = i == 1 and kg > 0
                rr(c, SX0, y, SX1 - SX0, 76, 14); c.set_source_rgba(*((.30, .25, .08) if on else (.09, .10, .14)), 1); c.fill()
                text(c, s, SX0 + 24, y + 38, 30, GOLD if i == 1 else WHITE, 1, "anton", "l"); text(c, sub, SX0 + 24, y + 64, 18, MUTED, 1, "bold", "l")
            tap(c, PX + 80, SY0 + 168, kg)
            text(c, "CHART APP", PX, SY0 + 420, 30, MUTED, 1, "anton")
        else:
            chart_screen(c, x.T)
            rr(c, SX0, SY0 + 320, SX1 - SX0, 170, 18); c.set_source_rgba(.09, .10, .14, 1); c.fill()
            text(c, "TRADING PANEL", PX, SY0 + 358, 22, MUTED, 1, "bold")
            text(c, "PAPER TRADING", PX, SY0 + 400, 34, WHITE, 1, "anton")
            rr(c, PX - 120, SY0 + 420, 240, 56, 14); c.set_source_rgba(*(UP if kc > .5 else BLUE), 1); c.fill()
            text(c, "CONNECTED" if kc > .5 else "CONNECT", PX, SY0 + 458, 28, INK if kc > .5 else WHITE, 1, "anton")
            tap(c, PX, SY0 + 448, kc)
        phone_end(c)
    for i, (s, w) in enumerate((("1  APP KHOLO", "Chart"), ("2  GOLD CHUNO", "gold"), ("3  CONNECT", "connect"))):
        k = max(x.k(x.ws(w) - .04, .1), clamp(.5 + x.k(0, .1)) if i == 0 else 0)
        pill(c, s, 190, 700 + i * 90, k, TEAL if k > 0 else CARD, INK, 24, 12)


def order_panel(c, x, mode, kprice):
    rr(c, SX0, SY0 + 300, SX1 - SX0, 220, 18); c.set_source_rgba(.09, .10, .14, 1); c.fill()
    for i, s in enumerate(("MARKET", "LIMIT", "STOP")):
        on = s == mode; xx = SX0 + 14 + i * 112
        rr(c, xx, SY0 + 316, 100, 46, 12); c.set_source_rgba(*(GOLD if on else (.16, .17, .22)), 1); c.fill()
        text(c, s, xx + 50, SY0 + 348, 22, INK if on else MUTED, 1, "anton")


def b3(x):
    c = x.c; header(c, "ORDER KE TYPE", 1, x.T)
    km = x.k(x.ws("Market") - .03, .1); kl = x.k(x.ws("Limit") - .03, .1)
    mode = "LIMIT" if kl > 0 else ("MARKET" if km > 0 else None)
    if phone_frame(c, 1, x.T):
        yp = chart_screen(c, x.T)
        if kl > 0:   # your own price: a dashed level below the market
            yl = SY0 + 230; c.set_source_rgba(*BLUE, kl); c.set_line_width(3); c.set_dash([10, 7])
            c.move_to(SX0 + 10, yl); c.line_to(SX1 - 10, yl); c.stroke(); c.set_dash([])
            pill(c, "APNA BHAAV", SX0 + 90, yl - 22, kl, BLUE, WHITE, 20, 8, False)
        order_panel(c, x, mode, 1)
        text(c, "ABHI KA BHAAV" if mode != "LIMIT" else "APNA BHAAV", PX, SY0 + 420, 32, GOLD if mode != "LIMIT" else BLUE, 1, "anton")
        rr(c, SX0 + 20, SY0 + 446, SX1 - SX0 - 40, 56, 14); c.set_source_rgba(*UP, 1); c.fill(); text(c, "BUY", PX, SY0 + 486, 32, INK, 1, "anton")
        phone_end(c)
    pill(c, "MARKET = ABHI KE BHAAV PAR", 540, 600, km * (1 - kl), GOLD, INK, 30, 14)
    pill(c, "LIMIT = APNE BHAAV PAR", 540, 600, kl, BLUE, WHITE, 30, 14)


def b4(x):
    c = x.c; header(c, "TRADE LAGAO", 1, x.T, TEAL)
    ks = x.k(x.ws("Stop") - .03, .1); kq = x.k(x.ws("Quantity") - .03, .1); kb = x.k(x.ws("buy") - .03, .12); kd = x.k(x.ws("gayi") - .06, .1)
    if phone_frame(c, 1, x.T):
        chart_screen(c, x.T)
        if ks > 0:
            ys = SY0 + 270; c.set_source_rgba(*DN, ks); c.set_line_width(4); c.set_dash([10, 7])
            c.move_to(SX0 + 10, ys); c.line_to(SX0 + 10 + (SX1 - SX0 - 20) * eout(ks), ys); c.stroke(); c.set_dash([])
            pill(c, "STOP LOSS", SX1 - 80, ys - 20, ks, DN, WHITE, 20, 8, False)
        order_panel(c, x, "MARKET", 1)
        q = 1 if kq > 0 else 0
        text(c, "QUANTITY", SX0 + 30, SY0 + 412, 24, MUTED, 1, "bold", "l")
        for j, s in enumerate(("-", str(q), "+")):
            rr(c, SX0 + 190 + j * 54, SY0 + 384, 46, 40, 10); c.set_source_rgba(.16, .17, .22, 1); c.fill()
            text(c, s, SX0 + 213 + j * 54, SY0 + 414, 28, GOLD if j == 1 else WHITE, 1, "anton")
        sc = 1 - .08 * math.sin(kb * math.pi) if 0 < kb < 1 else 1
        c.save(); c.translate(PX, SY0 + 474); c.scale(sc, sc)
        rr(c, -(SX1 - SX0 - 40) / 2, -28, SX1 - SX0 - 40, 56, 14); c.set_source_rgba(*UP, 1); c.fill(); text(c, "BUY", 0, 12, 32, INK, 1, "anton")
        c.restore()
        tap(c, PX, SY0 + 474, kb)
        if kd > 0:
            rr(c, SX0 + 10, SY0 + 60, SX1 - SX0 - 20, 70, 16); c.set_source_rgba(*TEAL, kd); c.fill()
            text(c, "TRADE LAG GAYI", PX, SY0 + 106, 32, INK, kd, "anton")
        phone_end(c)
    pill(c, "STOP LOSS = NUKSAAN KI SEEMA", 540, 600, ks * (1 - kd), DN, WHITE, 30, 14)


def b5(x):
    c = x.c; header(c, "REAL SE PEHLE 3 CHECK", 1, x.T, SAFF)
    items = (("50 PRACTICE TRADES LIKHO", "har trade ki entry, exit, wajah", "50"),
             ("HAR TRADE MEIN STOP LOSS", "bina stop loss koi trade nahi", "har"),
             ("LOSS WAALE DIN BHI PLAN", "plan follow, gussa nahi", "plan"))
    for i, (s, sub, w) in enumerate(items):
        k = x.k(x.ws(w) - .05, .1)
        if i == 0: k = max(k, clamp(.4 + x.k(0, .1)) * .99)
        row(c, i, s, sub, k, x.k(x.ws(w) + .06, .1), 700, 150)
    cnt = int(50 * clamp((x.f - .1) * 3))
    text(c, f"{cnt} / 50", 540, 1180, 60, GOLD, clamp(.5 + x.f * 3), "anton")


def meter(c, x, cx, label, level, col, k):
    if k <= 0: return
    rr(c, cx - 150, 700, 300, 420, 24); c.set_source_rgba(*CARD, .96 * k); c.fill_preserve(); c.set_source_rgba(*col, k); c.set_line_width(4); c.stroke()
    text(c, label, cx, 760, 46, WHITE, k, "anton")
    rr(c, cx - 40, 800, 80, 260, 20); c.set_source_rgba(.18, .19, .24, k); c.fill()
    hh = 260 * level * eout(k); sh = 4 * math.sin(x.T * 25) * level
    rr(c, cx - 40 + sh, 1060 - hh, 80, max(10, hh), 20); c.set_source_rgba(*col, k); c.fill()
    text(c, "DARR", cx, 1100, 30, MUTED, k, "bold")


def b6(x):
    c = x.c; header(c, "SACH", 1, x.T, DN)
    meter(c, x, 300, "PRACTICE", .08 + .03 * math.sin(x.T * 2), TEAL, clamp(.5 + x.k(0, .1)))
    meter(c, x, 780, "REAL", .9, DN, x.k(x.ws("real") - .04, .12))
    pill(c, "CHHOTI AMOUNT SE SHURU", 540, 1205, x.k(x.ws("chhoti") - .03, .1), SAFF, INK, 34, 14)


def b7(x):
    c = x.c; header(c, "PEHLE PRACTICE", clamp(.5 + x.k(0, .1)), x.T, TEAL)
    save_end(c, clamp(.6 + x.f * 4), 800, "JO SEEDHA REAL PAISE SE SHURU KAREGA", x.k(x.ws("seedha") - .05, .12))
    notes(c, 540, 1200, clamp(.3 + x.f * 2), x.T)


EP = {"voice": {"hi": "paper_hi"}, "cap": CAP, "icons": False, "tempo": {"hi": 1.02}, "gap": 0.22,
      "hook": {"hi": ["NAKLI PAISE SE GOLD TRADING", "ASLI PAISA ZERO, SEEKHNA FREE"]},
      "foot": {"hi": "Example app screens. Sirf education ke liye, financial advice nahi."},
      "glow": {"hi": ((0.3, 0.55, 1.0), (0.95, 0.7, 0.2))}, "music": "m03_upbeat_tech.mp3",
      "layout": ["gold"] * 8, "beats": [b0, b1, b2, b3, b4, b5, b6, b7], "alive": True}

"""Gold holiday volume drop (remake of the structure of @tradewith_gopal DgeZb6Cxf_D, 157K views, 4,674 shares on 5,962
likes): hook -> dates -> 3 numbered reasons -> the warning (low volume is not low risk) -> action + recap.
Our words, our drawings, Aman as the character. Education only."""
from paper import *


def b0(x):
    """In two weeks, gold trading almost stops. Every single year."""
    c, f, ws, L = x.c, x.f, x.ws, x.L
    y0 = 620
    k = ease(seg(f, 0.02, 0.14))
    card(c, 150, y0, 330, 360, k)
    if k > 0:
        rr(c, 150, y0, 330, 80, 14); c.set_source_rgba(*RED, k); c.fill()
        c.rectangle(150, y0 + 60, 330, 20); c.fill()
        text(c, L["lab"]["dec"], 315, y0 + 56, 34, (1, 1, 1), k, "bold", "c")
        n = L["lab"].get("n", 14)
        text(c, str(n), 315, y0 + 250, 150, INK, k, "bold", "c")
        mono(c, L["lab"]["left"], 315, y0 + 320, 26, INK, k, "c")
    # trading meter draining
    km = ease(seg(f, 0.1, 0.25))
    if km > 0:
        mono(c, L["lab"]["activity"], 560, y0 + 40, 24, INK, km)
        for i in range(8):
            on = i < 8 - int(6 * ease(seg(f, 0.2, 0.75)))
            rr(c, 560 + i * 46, y0 + 70, 36, 130, 6)
            c.set_source_rgba(*(GOLD if on else (0.85, 0.83, 0.78)), km); c.fill_preserve()
            c.set_source_rgba(*INK, km); c.set_line_width(2.5); c.stroke()
    chip(c, L["lab"]["almost"], 720, y0 + 270, seg(f, 0.3, 0.38), bg=RED, fg=(1, 1, 1), size=30)
    ke = seg(f, ws("every", 0.7), ws("every", 0.7) + 0.06)
    if ke > 0:
        c.arc(600, y0 + 370, 26, 0.3, 2 * math.pi - 0.3); c.set_source_rgba(*INK, ke); c.set_line_width(5); c.stroke()
        chip(c, L["lab"]["every"], 760, y0 + 372, ke, bg=INK, fg=HL, size=26)
    x.aman = ["idle", "shocked"] if f > 0.3 else ["idle", "happy"]


DATES = [15, 16, 17, 18, 19, 20, 22, 23, 24, 25, 26, 29, 30, 31, 1]
VOL = [100, 96, 92, 90, 84, 78, 46, 40, 30, 0, 22, 24, 20, 16, 0]


def b1(x):
    """After December 20, volume drops hard. On Christmas and New Year's Day, most brokers close gold."""
    c, f, ws, L = x.c, x.f, x.ws, x.L
    bx, by, bw = 100, 1080, 56
    chip(c, L["lab"]["vol"], 330, 600, ease(seg(f, 0.02, 0.1)), bg=(1, 1, 1), size=24)
    t20 = ws("20", 0.15)
    for i, (d, v) in enumerate(zip(DATES, VOL)):
        k = ease(seg(f, 0.03 + i * 0.02, 0.1 + i * 0.02))
        if k <= 0:
            continue
        xx = bx + i * bw
        hgt = 3.6 * v * k
        after = i >= 6
        col = GOLD if not after else (0.93, 0.77, 0.40)
        if v > 0:
            c.rectangle(xx, by - hgt, bw - 12, hgt); c.set_source_rgb(*col); c.fill_preserve()
            c.set_source_rgb(*INK); c.set_line_width(2.5); c.stroke()
        rr(c, xx - 2, by + 12, bw - 8, 40, 6); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2); c.stroke()
        mono(c, str(d), xx + (bw - 12) / 2, by + 40, 20, INK, 1, "c")
    # the drop after the 20th
    kd = ease(seg(f, t20, t20 + 0.12))
    if kd > 0:
        x20 = bx + 6 * bw - 6
        stroke_line(c, [(x20, 650), (x20, by + 60)], kd, RED, 4, [12, 8])
        chip(c, L["lab"]["drop"], x20 + 170, 680, kd, bg=RED, fg=(1, 1, 1), size=24)
        stroke_line(c, [(bx + 20, by - 380), (bx + 5 * bw, by - 300), (bx + 8 * bw, by - 130), (bx + 13 * bw, by - 70)], kd, RED, 5)
    kc = seg(f, ws("brokers", 0.75), ws("brokers", 0.75) + 0.08)
    for i in (9, 14):
        xx = bx + i * bw + (bw - 12) / 2
        if kc > 0:
            c.move_to(xx - 18, by - 36); c.line_to(xx + 18, by); c.move_to(xx + 18, by - 36); c.line_to(xx - 18, by)
            c.set_source_rgba(*RED, kc); c.set_line_width(7); c.stroke()
    chip(c, L["lab"]["closed"], bx + 11.5 * bw, by - 120, kc, bg=INK, fg=HL, size=24)
    x.aman = ["idle", "worried"]


def reason_head(x, n, label):
    c, f = x.c, x.f
    badge(c, n, LM + 44, 640, ease(seg(f, 0.0, 0.08)))
    chip(c, label, LM + 110, 640, ease(seg(f, 0.04, 0.12)), bg=HL, size=26, anchor="l")


def desk(c, x0, y0, k, out_k, lab):
    if k <= 0:
        return
    rr(c, x0, y0, 170, 110, 10); c.set_source_rgba(1, 1, 1, k); c.fill_preserve(); c.set_source_rgba(*INK, k); c.set_line_width(3); c.stroke()
    c.rectangle(x0 + 16, y0 + 16, 138, 62); c.set_source_rgba(0.2, 0.3, 0.5, k * (1 - out_k)); c.fill()
    for j in range(4):
        c.rectangle(x0 + 26 + j * 30, y0 + 60 - j * 9, 18, 8 + j * 9); c.set_source_rgba(*GREEN, k * (1 - out_k)); c.fill()
    c.rectangle(x0 + 70, y0 + 110, 30, 30); c.set_source_rgba(*INK, k); c.fill()
    if out_k > 0:
        c.save(); c.translate(x0 + 85, y0 + 46); c.rotate(-0.12); c.scale(eob(out_k), eob(out_k))
        rr(c, -70, -24, 140, 48, 6); c.set_source_rgb(1.0, 0.93, 0.45); c.fill()
        mono(c, lab, 0, 8, 18, INK, 1, "c"); c.restore()


def b2(x):
    """Reason one: holidays. The big bank traders who move gold go on vacation."""
    c, f, ws, L = x.c, x.f, x.ws, x.L
    reason_head(x, 1, L["lab"]["r1"])
    # christmas tree
    kt = ease(seg(f, 0.08, 0.18))
    if kt > 0:
        for j, (w_, y_) in enumerate(((120, 870), (95, 820), (70, 770))):
            c.move_to(200 - w_ / 2, y_); c.line_to(200, y_ - 90); c.line_to(200 + w_ / 2, y_); c.close_path()
            c.set_source_rgba(*GREEN, kt); c.fill_preserve(); c.set_source_rgba(*INK, kt); c.set_line_width(3); c.stroke()
        c.rectangle(186, 870, 28, 34); c.set_source_rgba(0.45, 0.3, 0.15, kt); c.fill()
        c.arc(200, 690, 12, 0, 2 * math.pi); c.set_source_rgba(*GOLD, kt); c.fill()
    tb = ws("bank", 0.4); tv = ws("vacation", 0.8)
    kd = ease(seg(f, tb - 0.05, tb + 0.08)); ko = seg(f, tv, tv + 0.1)
    for j in range(3):
        desk(c, 360 + j * 200, 760, kd, ko, L["lab"]["ooo"])
    mono(c, L["lab"]["desks"], 360, 740, 22, INK, kd)
    if ko > 0:   # a plane flying off
        px_ = 400 + 520 * eout(ko); py_ = 1040 - 140 * eout(ko)
        c.save(); c.translate(px_, py_); c.rotate(-0.25)
        c.move_to(-50, 0); c.line_to(50, -6); c.line_to(60, 0); c.line_to(50, 6); c.close_path(); c.set_source_rgb(*NAVY); c.fill()
        c.move_to(-5, -3); c.line_to(15, -40); c.line_to(25, -3); c.close_path(); c.fill()
        c.restore()
        chip(c, L["lab"]["gone"], 560, 1120, ko, bg=RED, fg=(1, 1, 1), size=24)
    x.aman = ["idle", "happy"]


def b3(x):
    """Reason two: big funds close their year. They lock profits and stop new trades."""
    c, f, ws, L = x.c, x.f, x.ws, x.L
    reason_head(x, 2, L["lab"]["r2"])
    kb = ease(seg(f, 0.08, 0.18))
    if kb > 0:   # bank building
        c.move_to(110, 800); c.line_to(250, 730); c.line_to(390, 800); c.close_path()
        c.set_source_rgba(1, 1, 1, kb); c.fill_preserve(); c.set_source_rgba(*INK, kb); c.set_line_width(3); c.stroke()
        for j in range(5):
            c.rectangle(130 + j * 54, 810, 26, 150); c.set_source_rgba(1, 1, 1, kb); c.fill_preserve(); c.set_source_rgba(*INK, kb); c.stroke()
        c.rectangle(110, 960, 280, 26); c.set_source_rgba(*INK, kb); c.fill()
        mono(c, L["lab"]["funds"], 250, 1020, 22, INK, kb, "c")
    kl = ease(seg(f, ws("close", 0.3), ws("close", 0.3) + 0.08))
    card(c, 450, 740, 190, 240, kl)
    if kl > 0:
        for j in range(6):
            c.rectangle(475, 790 + j * 26, 140 - (j % 3) * 30, 8); c.set_source_rgba(*GREY, kl); c.fill()
        chip(c, L["lab"]["books"], 545, 950, kl, bg=INK, fg=HL, size=20)
    kp = ease(seg(f, ws("lock", 0.55), ws("lock", 0.55) + 0.08))
    if kp > 0:   # padlock with coins
        c.arc(800, 800, 44, math.pi, 2 * math.pi); c.set_line_width(14); c.set_source_rgba(*INK, kp); c.stroke()
        rr(c, 735, 800, 130, 110, 14); c.set_source_rgba(*GOLD, kp); c.fill_preserve(); c.set_source_rgba(*INK, kp); c.set_line_width(3); c.stroke()
        c.arc(800, 845, 12, 0, 2 * math.pi); c.set_source_rgba(*INK, kp); c.fill()
        mono(c, L["lab"]["locked"], 800, 950, 22, INK, kp, "c")
    kn = seg(f, ws("stop", 0.8), ws("stop", 0.8) + 0.1)
    for j in range(3):
        kk = seg(kn, j * 0.2, j * 0.2 + 0.5)
        if kk > 0:
            x0 = 140 + j * 230
            card(c, x0, 1090, 200, 70, kk, shadow=False)
            mono(c, L["lab"]["newtrade"], x0 + 100, 1133, 20, INK, kk, "c")
            c.move_to(x0 + 30, 1100); c.line_to(x0 + 170, 1150); c.set_source_rgba(*RED, kk); c.set_line_width(5); c.stroke()
    x.aman = ["idle", "happy"]


def b4(x):
    """Reason three: no big news left after the Fed. No news, no direction."""
    c, f, ws, L, T = x.c, x.f, x.ws, x.L, x.T
    reason_head(x, 3, L["lab"]["r3"])
    kc = ease(seg(f, 0.08, 0.2))
    if kc > 0:   # a week strip: FED done, then empty days
        for j in range(7):
            x0 = 110 + j * 118
            card(c, x0, 760, 100, 110, kc, shadow=False)
            if j == 0:
                text(c, "FED", x0 + 50, 812, 28, INK, kc, "bold", "c")
                c.move_to(x0 + 30, 840); c.line_to(x0 + 45, 855); c.line_to(x0 + 72, 826); c.set_source_rgba(*GREEN, kc); c.set_line_width(5); c.stroke()
            else:
                stroke_line(c, [(x0 + 25, 815), (x0 + 75, 815)], kc, GREY, 3, [6, 6])
        mono(c, L["lab"]["calendar"], 110, 740, 22, INK, kc)
    kd = ease(seg(f, ws("direction", 0.75) - 0.06, ws("direction", 0.75) + 0.06))
    if kd > 0:   # compass needle spinning with no direction
        cx, cy = 330, 1060
        c.arc(cx, cy, 90, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, kd); c.fill_preserve(); c.set_source_rgba(*INK, kd); c.set_line_width(4); c.stroke()
        ang = T * 4.0
        c.save(); c.translate(cx, cy); c.rotate(ang)
        c.move_to(0, -70); c.line_to(12, 0); c.line_to(0, 70); c.line_to(-12, 0); c.close_path(); c.set_source_rgba(*RED, kd); c.fill(); c.restore()
        chip(c, L["lab"]["nodir"], 640, 1060, kd, bg=INK, fg=HL, size=28)
    x.aman = ["idle", "confused"]


def b5(x):
    """But low volume isn't low risk. Spreads widen, price spikes, and stops get hit."""
    c, f, ws, L, T = x.c, x.f, x.ws, x.L, x.T
    k = ease(seg(f, 0.0, 0.08))
    if k <= 0:
        return
    X0, Y0, WW, HH = 90, 600, 900, 620
    rr(c, X0, Y0, WW, HH, 22); c.set_source_rgba(0.09, 0.09, 0.11, k); c.fill()
    # LOW VOLUME =/= LOW RISK
    chip(c, L["lab"]["lowvol"], X0 + 210, Y0 + 70, k, bg=(1, 1, 1), size=26)
    chip(c, L["lab"]["lowrisk"], X0 + 650, Y0 + 70, k, bg=(1, 1, 1), size=26)
    text(c, "=", X0 + 430, Y0 + 90, 56, (1, 1, 1), k, "bold", "c")
    c.move_to(X0 + 410, Y0 + 98); c.line_to(X0 + 450, Y0 + 48); c.set_source_rgba(*RED, k); c.set_line_width(7); c.stroke()
    # spread: buy and sell price lines move apart
    ts = ws("spreads", 0.3)
    gapk = ease(seg(f, ts, ts + 0.14))
    mid, g = Y0 + 230, 18 + 70 * gapk
    for yy, lab, col in ((mid - g, L["lab"]["buyp"], GREEN), (mid + g, L["lab"]["sellp"], RED)):
        c.move_to(X0 + 60, yy); c.line_to(X0 + 380, yy); c.set_source_rgba(*col, k); c.set_line_width(5); c.stroke()
        mono(c, lab, X0 + 60, yy - 10, 18, (1, 1, 1), k)
    c.move_to(X0 + 400, mid - g); c.line_to(X0 + 400, mid + g); c.set_source_rgba(*HL, k); c.set_line_width(4); c.stroke()
    chip(c, L["lab"]["spread"], X0 + 400, mid, seg(f, ts + 0.05, ts + 0.12), bg=HL, size=22)
    # candles with a spike through the stop
    sy = Y0 + 470
    c.set_dash([14, 10]); c.move_to(X0 + 480, sy); c.line_to(X0 + 860, sy); c.set_source_rgba(*RED, k); c.set_line_width(4); c.stroke(); c.set_dash([])
    mono(c, L["lab"]["stop"], X0 + 860, sy + 30, 18, RED, k, "r")
    tk = ws("spikes", 0.6)
    for j in range(6):
        cx = X0 + 510 + j * 60
        o, cl = Y0 + 380 + (j % 2) * 10, Y0 + 370 + ((j + 1) % 2) * 10
        lo = cl + 20
        if j == 4:
            lo = Y0 + 380 + 160 * ease(seg(f, tk, tk + 0.08))
        c.move_to(cx, min(o, cl) - 18); c.line_to(cx, lo); c.set_source_rgba(1, 1, 1, k); c.set_line_width(3); c.stroke()
        c.rectangle(cx - 14, min(o, cl), 28, abs(cl - o) + 6); c.set_source_rgba(*(GREEN if j % 2 else RED), k); c.fill()
    kh = seg(f, ws("hit", 0.85), ws("hit", 0.85) + 0.06)
    chip(c, L["lab"]["stophit"], X0 + 700, Y0 + 570, kh, bg=RED, fg=(1, 1, 1), size=24)
    x.aman = ["idle", "worried"] if f < 0.8 else ["idle", "shocked"]


def b6(x):
    """So cut your lot size, or take a break. Save this, and share it with a trader friend."""
    c, f, ws, L = x.c, x.f, x.ws, x.L
    rows = L["lab"]["recap"]
    for j, s in enumerate(rows):
        k = ease(seg(f, 0.02 + j * 0.05, 0.08 + j * 0.05))
        if k <= 0:
            continue
        y = 600 + j * 108
        card(c, 100, y, 780, 84, k)
        c.arc(150, y + 42, 22, 0, 2 * math.pi); c.set_source_rgba(*INK, k); c.fill()
        mono(c, str(j + 1), 150, y + 50, 22, HL, k, "c")
        text(c, s, 190, y + 54, 32, INK, k, "bold", "l", maxw=670)
    kr = seg(f, ws("cut", 0.1), ws("cut", 0.1) + 0.08)
    chip(c, L["lab"]["rule"], 490, 1080, kr, bg=HL, size=30)
    ks = seg(f, ws("save", 0.5), ws("save", 0.5) + 0.06)
    if ks > 0:
        sc = eob(ks)
        c.save(); c.translate(490, 1210); c.scale(sc, sc)
        rr(c, -240, -50, 480, 100, 50); c.set_source_rgb(*NAVY); c.fill()
        text(c, "SAVE + SHARE", 0, 18, 46, (1, 1, 1), 1, "bold", "c")
        c.restore()
    x.aman = ["wave", "happy"]


LAB_EN = {"dec": "DEC 2026", "left": "DAYS LEFT", "activity": "GOLD ACTIVITY", "almost": "ALMOST CLOSED",
          "every": "EVERY YEAR", "vol": "GOLD VOLUME · DECEMBER", "drop": "AFTER DEC 20", "closed": "BROKERS CLOSED",
          "r1": "HOLIDAYS", "desks": "BANK TRADING DESKS", "ooo": "ON HOLIDAY", "gone": "MARKET MOVERS GONE",
          "r2": "YEAR END · BIG FUNDS", "funds": "BIG FUNDS", "books": "YEAR CLOSED", "locked": "PROFIT LOCKED",
          "newtrade": "NEW TRADE", "r3": "NO BIG NEWS", "calendar": "NEWS CALENDAR", "nodir": "NO DIRECTION",
          "lowvol": "LOW VOLUME", "lowrisk": "LOW RISK", "buyp": "BUY PRICE", "sellp": "SELL PRICE",
          "spread": "SPREAD", "stop": "YOUR STOP LOSS", "stophit": "STOP HIT",
          "recap": ["Holidays: bank traders are away", "Year end: funds lock profits", "No big news, no direction",
                    "Low volume is NOT low risk"],
          "rule": "CUT LOT SIZE OR TAKE A BREAK"}
LAB_HI = {"dec": "DEC 2026", "left": "CHRISTMAS", "n": 25, "activity": "GOLD ACTIVITY", "almost": "LAGBHAG BAND",
          "every": "HAR SAAL", "vol": "GOLD VOLUME · DECEMBER", "drop": "20 DEC KE BAAD", "closed": "BROKERS BAND",
          "r1": "HOLIDAYS", "desks": "BANK TRADING DESKS", "ooo": "CHHUTTI PE", "gone": "MARKET MOVERS GAAYAB",
          "r2": "YEAR END · BADE FUNDS", "funds": "BADE FUNDS", "books": "SAAL CLOSE", "locked": "PROFIT LOCK",
          "newtrade": "NAYI TRADE", "r3": "FED MEETING HO CHUKI", "calendar": "NEWS CALENDAR", "nodir": "DIRECTION NAHI",
          "lowvol": "KAM VOLUME", "lowrisk": "KAM RISK", "buyp": "BUY PRICE", "sellp": "SELL PRICE",
          "spread": "SPREAD", "stop": "TUMHARA STOP LOSS", "stophit": "STOP HIT",
          "recap": ["Holidays: bank traders chhutti pe", "Year end: funds profit lock karte", "Fed ho chuki, direction nahi",
                    "Kam volume matlab kam risk NAHI"],
          "rule": "LOT SIZE KAM YA BREAK LO"}

EN_CAP = ["In two weeks, gold trading almost stops. Every single year.",
          "After December 20, volume drops hard. On Christmas and New Year's Day, most brokers close gold.",
          "Reason one: holidays. The big bank traders who move gold go on vacation.",
          "Reason two: big funds close their year. They lock profits and stop new trades.",
          "Reason three: no big news left after the Fed. No news, no direction.",
          "But low volume isn't low risk. Spreads widen, price spikes, and stops get hit.",
          "So cut your lot size, or take a break. Save this, and share it with a trader friend."]
EN_VO = [s.replace("December 20", "December twentieth") for s in EN_CAP]
HI_CAP = ["Christmas se pehle hi gold trading almost band. Aur ye har saal hota hai.",
          "20 December ke baad volume bahut gir jaata hai. Christmas aur New Year pe zyadatar brokers pe gold band rehta hai.",
          "Pehla reason: holidays. Gold ko move karne wale bade bank traders chhutti pe chale jaate hain.",
          "Doosra reason: bade funds apna saal close karte hain. Profit lock, nayi trades band.",
          "Teesra reason: Fed ki meeting ho chuki hai. Bada trigger nahi, to direction nahi.",
          "Par kam volume ka matlab kam risk nahi. Spread badhta hai, price spike karta hai, aur stop loss bina wajah hit hote hain.",
          "To lot size kam karo, ya break lo. Ise save karo aur trader dost ke saath share karo."]
HI_VO = ["क्रिसमस से पहले ही गोल्ड ट्रेडिंग लगभग बंद। और ये हर साल होता है।",
         "बीस दिसंबर के बाद वॉल्यूम बहुत गिर जाता है। क्रिसमस और न्यू ईयर पे ज़्यादातर ब्रोकर्स पे गोल्ड बंद रहता है।",
         "पहला रीज़न: हॉलिडेज़। गोल्ड को मूव करने वाले बड़े बैंक ट्रेडर्स छुट्टी पे चले जाते हैं।",
         "दूसरा रीज़न: बड़े फ़ंड्स अपना साल क्लोज़ करते हैं। प्रॉफ़िट लॉक, नई ट्रेड्स बंद।",
         "तीसरा रीज़न: फ़ेड की मीटिंग हो चुकी है। बड़ा ट्रिगर नहीं, तो डायरेक्शन नहीं।",
         "पर कम वॉल्यूम का मतलब कम रिस्क नहीं। स्प्रेड बढ़ता है, प्राइस स्पाइक करता है, और स्टॉप लॉस बिना वजह हिट होते हैं।",
         "तो लॉट साइज़ कम करो, या ब्रेक लो। इसे सेव करो और ट्रेडर दोस्त के साथ शेयर करो।"]

SEC_EN = ["GOLD · DECEMBER", "DECEMBER CALENDAR", "REASON 1 · HOLIDAYS", "REASON 2 · YEAR END", "REASON 3 · NO BIG NEWS",
          "CAREFUL", "WHAT TO DO"]
SEC_HI = ["GOLD · DECEMBER", "DECEMBER CALENDAR", "REASON 1 · HOLIDAYS", "REASON 2 · YEAR END", "REASON 3 · TRIGGER NAHI",
          "DHYAN DO", "KYA KARE"]

EP = {
    "voice": "gold_holiday",
    "beats": [b0, b1, b2, b3, b4, b5, b6],
    "en": {"cap": EN_CAP, "vo": EN_VO, "lab": LAB_EN, "sec": SEC_EN, "dots": 3, "dotlabel": "3 REASONS",
           "dotmap": {2: 1, 3: 2, 4: 3, 5: 3, 6: 3},
           "keys": {0: ["stops.", "year."], 1: ["volume", "close"], 2: ["holidays.", "vacation."], 3: ["profits"],
                    4: ["news,", "direction."], 5: ["isn't", "risk.", "stops"], 6: ["lot", "break.", "share"]}},
    "hi": {"cap": HI_CAP, "vo": HI_VO, "lab": LAB_HI, "sec": SEC_HI, "dots": 3, "dotlabel": "3 REASONS",
           "dotmap": {2: 1, 3: 2, 4: 3, 5: 3, 6: 3},
           "keys": {0: ["band.", "saal"], 1: ["volume", "band"], 2: ["holidays.", "chhutti"], 3: ["profit"],
                    4: ["meeting", "direction"], 5: ["risk", "stop"], 6: ["lot", "break", "share"]},
           "w": {"every": "har", "20": "20", "brokers": "brokers", "bank": "bank", "vacation": "chhutti", "close": "close",
                 "lock": "lock", "stop": "nayi", "direction": "direction", "spreads": "spread", "spikes": "spike",
                 "hit": "hit", "cut": "lot", "save": "save"}},
}

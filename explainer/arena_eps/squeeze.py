"""The squeeze, in the Bull vs Bear arena (replaces The Exit Door, owner 17 Dec 2026 00:04: "do the other reels same like
this ... in detail and well explained"). Our own angle: Aman SELLS gold, and the stop losses of all the sellers above
price turn into a chain of forced buying (a stop on a sell is a buy order). Prices are an illustration."""
from arena import *

PRE = legs_to_candles([4004, 3996, 4003, 3995, 4001], per_leg=[2, 2, 2, 1], seed=31)   # 7 calm candles
SQZ = [[4001, 4016, 3999, 4015], [4015, 4028, 4013, 4027], [4027, 4041, 4025, 4040], [4040, 4055, 4038, 4054],
       [4054, 4069, 4052, 4068], [4068, 4082, 4065, 4080]]
FADE = [[4080, 4083, 4064, 4066], [4066, 4070, 4055, 4058]]
ALL = PRE + SQZ + FADE
CH = Chart(ALL, 3982, 4092, slots=16, axis=[4000, 4020, 4040, 4060, 4080])
ROWS = [4012, 4024, 4036, 4050, 4064]
N0 = len(PRE)


def stops(c, x, f, flip, fired, T):
    """5 rows of sellers' stop orders above price. flip 0..1 turns STOP chips into BUY chips; fired = rows used up
    (float: 2.4 = rows 0 and 1 gone, row 2 bursting)"""
    lab_s, lab_b = x.L["lab"]["stop"], x.L["lab"]["buy"]
    for r, p in enumerate(ROWS):
        y = CH.y(p)
        burst = clamp(fired - r)
        if burst >= 1:
            continue
        for j in range(5):
            cx = CH.x(N0) + 40 + j * 80 + (r % 2) * 26
            if burst > 0:   # chips blow up into green sparks that fly into the candle
                rnd = random.Random(r * 10 + j)
                for q in range(4):
                    ang = rnd.uniform(0, 2 * math.pi); d = 70 * eout(burst)
                    c.arc(cx + math.cos(ang) * d, y + math.sin(ang) * d, 5 * (1 - burst), 0, 2 * math.pi)
                    c.set_source_rgba(*UP, 1 - burst); c.fill()
                continue
            sx = abs(math.cos(math.pi * clamp(flip * 1.4 - j * 0.08)))  # card flip, left to right
            showing_buy = flip * 1.4 - j * 0.08 > 0.5
            col = UP if showing_buy else DN
            w = 76 * max(0.08, sx)
            rr(c, cx - w / 2, y - 15, w, 30, 8); c.set_source_rgba(*col, 0.92); c.fill()
            if sx > 0.4:
                text(c, lab_b if showing_buy else lab_s, cx, y + 7, 18, INK if showing_buy else WHITE, 1)


def price_tile(x, p, k=1.0):
    counter_box(x.c, 110, 236, 410, x.L["lab"]["gold"], f"${p:,.0f}", GOLD, k)


def live_price(prog):
    i = min(len(ALL) - 1, int(prog)); fr = prog - int(prog)
    o, h, l, cl = ALL[i]
    return o + (cl - o) * eout(fr) if fr > 0 else (ALL[i - 1][3] if i > 0 else o)


def b0(x):
    """Aman sold gold at $4,000, sure it would fall. Minutes later, it hit $4,080."""
    c, f, ws = x.c, x.f, x.ws
    panel(c, PX, PY, PW, PH)
    ts, tm = ws("sold", 0.12), ws("minutes", 0.55)
    prog = N0 + 6 * seg(f, tm - 0.04, tm + 0.3)
    x.grow = CH.draw(c, prog)
    ks = seg(f, ts, ts + 0.06)
    if ks > 0:
        sx_, sy_ = CH.x(N0 - 1), CH.y(4001)
        c.arc(sx_, sy_, 12, 0, 2 * math.pi); c.set_source_rgba(*GOLD, ks); c.fill()
        pill(c, x.L["lab"]["sell"], sx_, sy_ + 48, ks, bg=GOLD, size=24)
    x.aman = ["phone", "happy"] if f < tm + 0.1 else ["idle", "shocked"]
    kl = seg(f, tm + 0.3, tm + 0.38)
    x.after.append(lambda: bubble(c, "-$240", AMAN_X, FEET - 330, kl, col=DN, fg=WHITE, size=40))


def b1(x):
    """Lots of sellers did the same. And every seller had a stop loss above price."""
    c, f, ws = x.c, x.f, x.ws
    panel(c, PX, PY, PW, PH)
    pill(c, x.L["lab"]["rewind"], PX + PW - 130, PY + 40, 1 - seg(f, 0.15, 0.25), bg=WHITE, size=22)
    x.grow = CH.draw(c, N0)
    kst = seg(f, ws("stop", 0.55) - 0.02, ws("stop", 0.55) + 0.25)
    # rows appear one by one
    c.save()
    vis = 5 * kst
    for r in range(5):
        if vis > r:
            c.push_group()
            stops_row(c, x, r, 0.0, 0.0)
            c.pop_group_to_source(); c.paint_with_alpha(clamp(vis - r))
    c.restore()
    kc = seg(f, ws("sellers", 0.15), ws("sellers", 0.15) + 0.06)
    kt = ease(seg(f, 0.12, 0.2))
    price_tile(x, 4001, kt)
    counter_box(c, 560, 236, 410, x.L["lab"]["stops"], str(int(25 * clamp(vis / 5))), DN, min(kt, max(kc, kt)))
    x.bear = ["hold", "smug"]; x.aman = ["phone", "happy"]


def stops_row(c, x, r, flip, burst):
    y = CH.y(ROWS[r])
    for j in range(5):
        cx = CH.x(N0) + 40 + j * 80 + (r % 2) * 26
        ph = flip * 1.4 - j * 0.08
        sx = abs(math.cos(math.pi * clamp(ph)))
        showing_buy = ph > 0.5
        col = UP if showing_buy else DN
        w = 76 * max(0.08, sx)
        rr(c, cx - w / 2, y - 15, w, 30, 8); c.set_source_rgba(*col, 0.92); c.fill()
        if sx > 0.4:
            text(c, x.L["lab"]["buy"] if showing_buy else x.L["lab"]["stop"], cx, y + 7, 18, INK if showing_buy else WHITE, 1)


def b2(x):
    """A stop on a sell is a buy order. So above price sat a wall of buys."""
    c, f, ws = x.c, x.f, x.ws
    panel(c, PX, PY, PW, PH)
    x.grow = CH.draw(c, N0)
    tb = ws("buy", 0.35)
    flip = ease(seg(f, tb - 0.02, tb + 0.2))
    for r in range(5):
        stops_row(c, x, r, flip, 0)
    kw = seg(f, ws("wall", 0.8), ws("wall", 0.8) + 0.06)
    if kw > 0:   # bracket the wall
        x0_, y0_, y1_ = CH.x(N0) - 10, CH.y(ROWS[-1]) - 26, CH.y(ROWS[0]) + 26
        c.move_to(x0_ + 14, y0_); c.line_to(x0_, y0_); c.line_to(x0_, y1_); c.line_to(x0_ + 14, y1_)
        c.set_line_width(5); c.set_source_rgba(*UP, kw); c.stroke()
        pill(c, x.L["lab"]["wall"], x0_ - 120, (y0_ + y1_) / 2, kw, bg=UP, size=24)
    # an equation card at the top: STOP on a SELL = BUY order
    ke = ease(seg(f, 0.03, 0.12))
    price_tile(x, 4001, 1 - ke)
    if ke > 0:
        rr(c, 110, 236, 860, 140, 22); c.set_source_rgba(0.07, 0.08, 0.14, 0.92 * ke); c.fill_preserve()
        c.set_source_rgba(*GOLD, 0.8 * ke); c.set_line_width(3); c.stroke()
        q = x.L["lab"]
        text(c, q["eq1"], 330, 325, 46, DN, ke, "anton")
        text(c, "=", 540, 325, 54, WHITE, seg(f, tb - 0.04, tb), "anton")
        text(c, q["eq2"], 750, 325, 46, UP, seg(f, tb, tb + 0.06), "anton")
    x.bear = ["hold", "worried"] if f > tb else ["hold", "smug"]


def b3(x):
    """Buyers pushed into the first stops. Those stops bought... and pushed price higher."""
    c, f, ws = x.c, x.f, x.ws
    panel(c, PX, PY, PW, PH)
    t1, t2 = ws("first", 0.3), ws("higher", 0.85)
    prog = N0 + seg(f, 0.05, t1 + 0.04) + seg(f, t2 - 0.12, t2 + 0.02)
    fired = seg(f, t1 + 0.04, t1 + 0.14) + seg(f, t2 + 0.02, t2 + 0.1)
    for r in range(5):
        if fired < r + 1:
            stops_row(c, x, r, 1.0, 0)
    for r in range(2):   # bursts
        b = clamp(fired - r)
        if 0 < b < 1:
            y = CH.y(ROWS[r]); rnd = random.Random(r)
            for j in range(18):
                ang = rnd.uniform(0, 2 * math.pi); d = 90 * eout(b)
                c.arc(CH.x(N0 + 1) + 180 + math.cos(ang) * d * 2.2, y + math.sin(ang) * d, 7 * (1 - b), 0, 2 * math.pi)
                c.set_source_rgba(*UP, 1 - b); c.fill()
            flash_line(c, y, 1 - b)
    x.grow = CH.draw(c, prog)
    x.forced = f > t1 + 0.04
    if x.grow and f < t1 + 0.04:
        x.forced = False
    price_tile(x, live_price(prog))
    counter_box(c, 560, 236, 410, x.L["lab"]["fired"], str(int(5 * min(fired, 2))), UP, 1.0)
    x.aman = ["idle", "worried"]


def flash_line(c, y, a):
    if a <= 0:
        return
    c.move_to(PX + 110, y); c.line_to(PX + PW - 30, y); c.set_line_width(16); c.set_source_rgba(*UP, 0.25 * a); c.stroke()


def b4(x):
    """That hit the next stops, and the next. Sellers forced to buy. That's a squeeze."""
    c, f, ws = x.c, x.f, x.ws
    panel(c, PX, PY, PW, PH)
    tq = ws("squeeze", 0.85)
    prog = N0 + 2 + 4 * seg(f, 0.04, tq - 0.02)
    fired = 2 + clamp(prog - N0 - 2) + clamp(prog - N0 - 3) + clamp(prog - N0 - 4)
    for r in range(5):
        if fired < r + 1:
            stops_row(c, x, r, 1.0, 0)
        b = clamp(fired - r)
        if 0 < b < 1:
            flash_line(c, CH.y(ROWS[r]), 1 - b)
    x.grow = CH.draw(c, prog)
    x.forced = True
    price_tile(x, live_price(prog))
    counter_box(c, 560, 236, 410, x.L["lab"]["fired"], str(int(5 * min(5, fired))), UP, 1.0)
    kf = seg(f, ws("forced", 0.55), ws("forced", 0.55) + 0.06)
    pill(c, x.L["lab"]["forced"], 540, PY + 50, kf, bg=UP, size=28)
    ks = seg(f, tq, tq + 0.08)
    x.after.append(lambda: stamp(c, x.L["lab"]["sq"], 540, 840, ks, UP, 84, -0.07))
    x.aman = ["idle", "shocked"]
    if f > tq:
        x.bull = ["cheer", "excited"]


def b5(x):
    """When the stops run out, it ends. Never sell into a fast rise."""
    c, f, ws = x.c, x.f, x.ws
    panel(c, PX, PY, PW, PH)
    te, tn = ws("ends", 0.35), ws("never", 0.55)
    prog = N0 + 6 + 2 * seg(f, te - 0.05, te + 0.2)
    x.grow = CH.draw(c, prog)
    counter_box(c, 560, 236, 410, x.L["lab"]["left"], "0", GOLD, 1.0)
    price_tile(x, live_price(prog))
    kr = seg(f, tn, tn + 0.08)
    x.after.append(lambda: stamp(c, x.L["lab"]["rule"], 540, 840, kr, GOLD, 58, -0.04))
    x.bear = ["slam", "angry"] if x.grow else ["idle", "smug"]
    x.bull = ["tired", "tired"] if f > te else x.bull
    x.aman = ["idle", "worried"]


def b6(x):
    """Save this, and tell me... have you ever been squeezed?"""
    c, f, ws = x.c, x.f, x.ws
    panel(c, PX, PY, PW, PH)
    x.grow = CH.draw(c, len(ALL), 0.55)
    k1 = ease(seg(f, 0.02, 0.12))
    for j, (ln, col) in enumerate(x.L["lab"]["recap"]):
        rr(c, PX + 120, PY + 70 + j * 120, PW - 240, 96, 22); c.set_source_rgba(0.04, 0.05, 0.09, 0.9 * seg(k1 * 3, j, j + 1)); c.fill()
        text(c, ln, 540, PY + 132 + j * 120, 34, col, seg(k1 * 3, j, j + 1), "bold", maxw=PW - 280)
    ksv = seg(f, ws("save", 0.1), ws("save", 0.1) + 0.06)
    pill(c, "SAVE + SHARE", 540, 320, ksv, bg=(0.26, 0.48, 0.98), fg=WHITE, size=58, pad=40)
    kq = seg(f, ws("tell", 0.4), ws("tell", 0.4) + 0.06)
    x.after.append(lambda: bubble(c, x.L["lab"]["q"], AMAN_X + 10, FEET - 330, kq, size=30))
    x.bull = ["wave", "happy"]; x.bear = ["tired", "tired"]; x.aman = ["wave", "happy"]


LAB_EN = {"sell": "AMAN SELLS", "rewind": "REWIND", "stop": "STOP", "buy": "BUY", "stops": "SELLERS' STOPS ABOVE",
          "gold": "GOLD", "eq1": "STOP ON A SELL", "eq2": "BUY ORDER", "wall": "WALL OF BUYS", "fired": "STOPS HIT",
          "forced": "SELLERS FORCED TO BUY", "sq": "SHORT SQUEEZE", "left": "STOPS LEFT",
          "rule": "NEVER SELL INTO A FAST RISE", "q": "Ever been squeezed?",
          "recap": [("Sellers' stops sit above price", WHITE), ("Each stop hit = a forced BUY", UP),
                    ("It ends when the stops run out", GOLD)]}
LAB_HI = {"sell": "AMAN NE BECHA", "rewind": "REWIND", "stop": "STOP", "buy": "BUY", "stops": "UPAR SELLERS KE STOPS",
          "gold": "GOLD", "eq1": "SELL KA STOP", "eq2": "BUY ORDER", "wall": "BUY KI DEEWAR", "fired": "STOPS HIT",
          "forced": "SELLERS KO KHAREEDNA PADA", "sq": "SHORT SQUEEZE", "left": "STOPS BACHE",
          "rule": "TEZ RALLY MEIN SELL MAT KARO", "q": "Kabhi squeeze mein phase ho?",
          "recap": [("Sellers ke stops price ke upar", WHITE), ("Har stop hit = zabardasti BUY", UP),
                    ("Stops khatam, squeeze khatam", GOLD)]}

EN_CAP = ["Aman sold gold at $4,000, sure it would fall. Minutes later, it hit $4,080.",
          "Lots of sellers did the same. And every seller had a stop loss above price.",
          "A stop on a sell is a buy order. So above price sat a wall of buys.",
          "Buyers pushed into the first stops. Those stops bought... and pushed price higher.",
          "That hit the next stops, and the next. Sellers forced to buy. That's a squeeze.",
          "When the stops run out, it ends. Never sell into a fast rise.",
          "Save this, and tell me... have you ever been squeezed?"]
EN_VO = [s.replace("$4,000", "four thousand dollars").replace("$4,080", "four thousand eighty") for s in EN_CAP]
HI_CAP = ["Aman ne $4,000 pe gold becha, pakka gir jaayega. Kuch minute mein $4,080 pahunch gaya.",
          "Bahut sellers ne yahi kiya. Aur har seller ka stop loss price ke upar tha.",
          "Sell ka stop asal mein buy order hai. To price ke upar buy orders ki deewar thi.",
          "Buyers ne price pehle stops tak dhakela. Un stops ne khareeda... aur price aur upar gaya.",
          "Phir agle stops, aur agle. Sellers ko khareedna pada. Ye hai squeeze.",
          "Stops khatam, to squeeze khatam. Tez chadhte market mein kabhi sell mat karo.",
          "Ise save karo... aur batao, kabhi squeeze mein phase ho?"]
HI_VO = ["अमन ने चार हज़ार डॉलर पे गोल्ड बेचा, पक्का गिर जाएगा। कुछ मिनट में चार हज़ार अस्सी पहुँच गया।",
         "बहुत सेलर्स ने यही किया। और हर सेलर का स्टॉप लॉस प्राइस के ऊपर था।",
         "सेल का स्टॉप असल में बाय ऑर्डर है। तो प्राइस के ऊपर बाय ऑर्डर्स की दीवार थी।",
         "बायर्स ने प्राइस पहले स्टॉप्स तक धकेला। उन स्टॉप्स ने ख़रीदा... और प्राइस और ऊपर गया।",
         "फिर अगले स्टॉप्स, और अगले। सेलर्स को ख़रीदना पड़ा। ये है स्क्वीज़।",
         "स्टॉप्स ख़त्म, तो स्क्वीज़ ख़त्म। तेज़ चढ़ते मार्केट में कभी सेल मत करो।",
         "इसे सेव करो... और बताओ, कभी स्क्वीज़ में फँसे हो?"]

EP = {
    "voice": "squeeze",
    "beats": [b0, b1, b2, b3, b4, b5, b6],
    "en": {"hook": ["GOLD +$80 IN MINUTES", "AND AMAN WAS SELLING"], "cap": EN_CAP, "vo": EN_VO, "lab": LAB_EN,
           "handle": "@xauexplained"},
    "hi": {"hook": ["GOLD +$80 KUCH MINUTE MEIN", "AUR AMAN SELL PE THA"], "cap": HI_CAP, "vo": HI_VO, "lab": LAB_HI,
           "handle": "@xauexplainedhindi",
           "w": {"sold": "becha", "minutes": "minute", "sellers": "sellers", "stop": "stop", "buy": "buy",
                 "wall": "deewar", "first": "pehle", "higher": "upar", "next": "agle", "forced": "khareedna",
                 "squeeze": "squeeze", "ends": "khatam", "never": "kabhi", "save": "save", "tell": "batao"}},
}

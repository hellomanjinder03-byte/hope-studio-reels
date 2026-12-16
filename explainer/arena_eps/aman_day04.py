"""Aman Day 4 in the Bull vs Bear arena: support (the floor) and resistance (the ceiling).
Mechanism shown with numbers: each hit on the ceiling uses up sellers (1,200 -> 500 -> 0), then the break, the flip
(old ceiling = new floor) and the fake break (wait for the close). Prices are an illustration, not live gold."""
from arena import *

FLOOR, CEIL = 4000, 4050
AX = [3980, 4000, 4020, 4040, 4060, 4080]
PMIN, PMAX = 3968, 4092


def C(cs, slots=15):
    return Chart(cs, PMIN, PMAX, slots=slots, axis=AX)


def sched(f, ends, dur=0.07):
    """candles complete at the given beat fractions; returns a float progress"""
    p = 0.0
    for e in ends:
        p += seg(f, e - dur, e)
    return p


def flash(c, x, y, k, col):
    if 0 < k < 1:
        r = 20 + 70 * eout(k)
        c.arc(x, y, r, 0, 2 * math.pi); c.set_line_width(8 * (1 - k) + 1); c.set_source_rgba(*col, 1 - k); c.stroke()


# beat 0: the climb to the ceiling, Aman buys the top, it falls back
CA = legs_to_candles([4006, 4049], per_leg=6, seed=21) + [[4049, 4050, 4033, 4036], [4036, 4039, 4018, 4021]]
CH_A = C(CA, 12)
# beat 1: drop to the floor and two bounces
CB = legs_to_candles([4021, 4001, 4028, 4002, 4030], per_leg=2, seed=22)
CH_B = C(CB, 12)
# beat 2: up to the ceiling, rejected
CC = CB + legs_to_candles([4030, 4049, 4031], per_leg=[2, 2], seed=23)
CH_C = C(CC, 15)
# beat 3: three hits on the ceiling
CD = legs_to_candles([4031, 4049, 4035, 4049, 4039, 4049], per_leg=2, seed=24)
CH_D = Chart(CD, 3988, 4084, slots=13, axis=[4000, 4020, 4040, 4060, 4080])
HITS = [1, 5, 9]
# beat 4: the break, the retest, the flip
CE = CD + [[4049, 4074, 4047, 4071], [4071, 4073, 4058, 4061], [4061, 4063, 4051, 4054], [4054, 4072, 4052, 4069]]
CH_E = Chart(CE, 3988, 4084, slots=15, axis=[4000, 4020, 4040, 4060, 4080])
# beat 5: a fake break: the wick pokes above, the candle closes back below
CF = legs_to_candles([4012, 4044], per_leg=5, seed=26) + [[4044, 4064, 4040, 4041], [4041, 4043, 4024, 4027]]
CH_F = Chart(CF, 3996, 4076, slots=11, axis=[4000, 4020, 4040, 4060])


def tile(c, x, title, val, col, k):
    counter_box(c, 110, 236, 860, title, val, col, k)


def b0(x):
    """Day four. Aman bought gold at $4,050... and it fell right back."""
    c, f, ws = x.c, x.f, x.ws
    panel(c, PX, PY, PW, PH)
    fell = ws("fell", 0.75)
    prog = 5 + seg(f, 0.03, 0.2) + seg(f, fell - 0.02, fell + 0.08) + seg(f, fell + 0.08, fell + 0.17)
    x.grow = CH_A.draw(c, prog)
    tx, ty = CH_A.hi_pt(5)
    kb = seg(f, ws("bought", 0.3), ws("bought", 0.3) + 0.06)
    if kb > 0:
        c.arc(tx, CH_A.y(4049), 12, 0, 2 * math.pi); c.set_source_rgba(*GOLD, kb); c.fill()
        pill(c, x.L["lab"]["buy"], tx - 150, CH_A.y(4049) - 6, kb, bg=GOLD, size=24)
    level(c, CH_A, CEIL, DN, seg(f, fell, fell + 0.2), a=0.6)
    kf = seg(f, fell + 0.12, fell + 0.2)
    x.aman = ["phone", "happy"] if f < fell else ["idle", "shocked"]
    if f > fell + 0.18:
        x.bear = ["cheer", "smug"]
    x.after.append(lambda: bubble(c, "-$150", AMAN_X, FEET - 330, kf, col=DN, fg=WHITE, size=40))


def b1(x):
    """Price is a fight. At $4,000, buyers wait. That's support, the floor."""
    c, f, ws = x.c, x.f, x.ws
    panel(c, PX, PY, PW, PH)
    kb = ws("buyers", 0.4)
    level(c, CH_B, FLOOR, UP, seg(f, kb, kb + 0.15), x.L["lab"]["sup"], seg(f, ws("support", 0.7), ws("support", 0.7) + 0.06))
    prog = len(CB) * seg(f, 0.04, 0.92)
    x.grow = CH_B.draw(c, prog)
    for i in (1, 5):
        if prog >= i + 1:
            lx, ly = CH_B.lo_pt(i); flash(c, lx, CH_B.y(FLOOR), clamp((prog - i - 1) * 1.5), UP)
    tile(c, 0, x.L["lab"]["buyord"], "900", UP, ease(seg(f, kb, kb + 0.1)))
    if f > kb:
        x.bull = ["hold", "determined"] if not x.grow or x.grow[0] != "up" else x.bull


def b2(x):
    """At $4,050, sellers wait. That's resistance, the ceiling. Aman bought right under it."""
    c, f, ws = x.c, x.f, x.ws
    panel(c, PX, PY, PW, PH)
    level(c, CH_C, FLOOR, UP, 1.0, a=0.55)
    ks = ws("sellers", 0.2)
    level(c, CH_C, CEIL, DN, seg(f, ks, ks + 0.15), x.L["lab"]["res"], seg(f, ws("resistance", 0.45), ws("resistance", 0.45) + 0.06))
    ka = ws("aman", 0.72)
    prog = len(CB) + sched(f, [0.3, ka + 0.02, 0.86, 0.95])
    x.grow = CH_C.draw(c, prog)
    tx, ty = CH_C.hi_pt(len(CB) + 1)
    kk = seg(f, ka, ka + 0.06)
    if kk > 0:
        pill(c, x.L["lab"]["buy"], tx - 150, CH_C.y(4049) + 10, kk, bg=GOLD, size=24)
    tile(c, 0, x.L["lab"]["sellord"], "1,200", DN, ease(seg(f, ks, ks + 0.1)))
    if f > ks:
        x.bear = ["hold", "determined"] if not x.grow or x.grow[0] != "dn" else x.bear
    x.aman = ["phone", "happy"] if f < 0.86 else ["idle", "worried"]


def b3(x):
    """Each hit on the ceiling uses up sellers. Twelve hundred... five hundred... zero."""
    c, f, ws = x.c, x.f, x.ws
    panel(c, PX, PY, PW, PH)
    level(c, CH_D, FLOOR, UP, 1.0, a=0.4)
    w1, w2, w3 = ws("twelve", 0.55), ws("five", 0.72), ws("zero", 0.9)
    ends = [0.12, w1, w1 + 0.05, w1 + 0.09, w2 - 0.06, w2, w2 + 0.04, w3 - 0.07, w3 - 0.035, w3]
    prog = sched(f, ends, 0.035)
    hits = sum(1 for i in HITS if prog >= i + 1)
    level(c, CH_D, CEIL, DN, 1.0, crack=[0, 0.25, 0.6, 1.0][hits])
    x.grow = CH_D.draw(c, prog)
    for n, i in enumerate(HITS):
        if prog >= i + 1:
            hx, hy = CH_D.hi_pt(i); flash(c, hx, CH_D.y(CEIL), clamp((prog - i - 1) * 2), GOLD)
            pill(c, x.L["lab"]["hit"] + f" {n + 1}", hx, CH_D.y(CEIL) - 44, clamp((prog - i - 1) * 3), bg=DN, fg=WHITE, size=22)
    val = ["1,200", "1,200", "500", "0"][hits]
    tile(c, 0, x.L["lab"]["sellord"], val, DN if hits < 3 else GOLD, 1.0)
    x.bear = ["hold", "determined"] if hits < 2 else ["tired", "tired"]
    if x.grow and x.grow[0] == "dn" and hits < 3:
        x.bear = ["slam", "angry"]
    x.aman = ["idle", "confused"]


def b4(x):
    """With no sellers left, price breaks through. The old ceiling becomes the new floor."""
    c, f, ws = x.c, x.f, x.ws
    panel(c, PX, PY, PW, PH)
    level(c, CH_E, FLOOR, UP, 1.0, a=0.35)
    kbr = ws("breaks", 0.3)
    kold = ws("old", 0.55)
    flip = ease(seg(f, kold, kold + 0.1))
    col = tuple(DN[j] + (UP[j] - DN[j]) * flip for j in range(3))
    shatter = seg(f, kbr + 0.05, kbr + 0.3)
    if f < kbr + 0.06 or flip > 0:
        level(c, CH_E, CEIL, col, 1.0, x.L["lab"]["flip"], seg(f, ws("floor", 0.8), ws("floor", 0.8) + 0.06),
              crack=1.0 - flip, a=max(flip, 1 - shatter))
    if 0 < shatter < 1:   # shards fly off the broken ceiling
        rnd = random.Random(7)
        for j in range(26):
            sx0 = PX + 150 + rnd.uniform(0, PW - 220); vy = rnd.uniform(-1, 1) * 260; vx = rnd.uniform(-1, 1) * 120
            sx, sy = sx0 + vx * shatter, CH_E.y(CEIL) + vy * shatter + 300 * shatter ** 2
            c.rectangle(sx, sy, 14, 5); c.set_source_rgba(*DN, 1 - shatter); c.fill()
    n0 = len(CD)
    prog = n0 + sched(f, [kbr + 0.04, kold + 0.04, ws("floor", 0.8) + 0.03, 0.97], 0.08)
    x.grow = CH_E.draw(c, prog)
    if prog >= n0 + 3:
        hx, hy = CH_E.lo_pt(n0 + 2); flash(c, hx, CH_E.y(CEIL), clamp((prog - n0 - 3) * 2), UP)
    tile(c, 0, x.L["lab"]["sellord"], "0", GOLD, 1.0 - flip) if flip < 1 else None
    if flip > 0:
        counter_box(c, 110, 236, 860, x.L["lab"]["newfloor"], "$4,050", UP, flip)
    if f > kbr + 0.06:
        x.bull = ["cheer", "excited"]; x.bear = ["tired", "tired"]; x.aman = ["cheer", "excited"]
    if x.grow and x.grow[0] == "up":
        x.bull = ["lift", "determined"]


def b5(x):
    """But if the candle closes back below, it was a fake break. Wait for the close."""
    c, f, ws = x.c, x.f, x.ws
    panel(c, PX, PY, PW, PH)
    level(c, CH_F, CEIL, DN, 1.0)
    kc = ws("closes", 0.3)
    prog = 5 * seg(f, 0.02, 0.2) + seg(f, 0.22, kc + 0.12) + seg(f, kc + 0.14, kc + 0.24)
    x.grow = CH_F.draw(c, prog)
    i = 5
    if prog > i + 0.3:
        hx, hy = CH_F.hi_pt(i)
        pill(c, x.L["lab"]["poke"], hx - 170, hy + 6, seg(prog, i + 0.3, i + 0.6), bg=WHITE, size=22)
    kf = seg(f, ws("fake", 0.55), ws("fake", 0.55) + 0.08)
    x.after.append(lambda: stamp(c, x.L["lab"]["fake"], 540, 840, kf, DN, 80, -0.06))
    kw = seg(f, ws("wait", 0.8), ws("wait", 0.8) + 0.06)
    if kw > 0:   # a closing clock: wait for the candle to finish
        cx_, cy_ = 540, 320
        c.arc(cx_ - 330, cy_, 52, 0, 2 * math.pi); c.set_source_rgba(0.07, 0.08, 0.14, kw); c.fill_preserve()
        c.set_source_rgba(*GOLD, kw); c.set_line_width(5); c.stroke()
        c.move_to(cx_ - 330, cy_); c.arc(cx_ - 330, cy_, 40, -math.pi / 2, -math.pi / 2 + 2 * math.pi * seg(f, ws("wait", 0.8), 1.0))
        c.close_path(); c.set_source_rgba(*GOLD, 0.8 * kw); c.fill()
        pill(c, x.L["lab"]["close"], cx_ + 60, cy_ + 8, kw, bg=GOLD, size=40, pad=30)
    x.bear = ["cheer", "smug"] if f > kc + 0.2 else x.bear
    x.aman = ["idle", "confused"] if f < kc + 0.2 else ["idle", "worried"]


def b6(x):
    """Tomorrow, stop losses. Save this, and tell me... where would you buy?"""
    c, f, ws, T = x.c, x.f, x.ws, x.T
    panel(c, PX, PY, PW, PH)
    k1 = ease(seg(f, 0.02, 0.12))
    text(c, x.L["lab"]["next"], 540, PY + 120, 80, GOLD, k1, "anton")
    text(c, x.L["lab"]["next2"], 540, PY + 178, 34, WHITE, k1, "bold")
    # preview: a shield line under a trade
    y_e, y_s = PY + 280, PY + 380
    c.move_to(PX + 140, y_e); c.line_to(PX + PW - 140, y_e); c.set_line_width(5); c.set_source_rgba(*GOLD, k1); c.stroke()
    c.set_dash([16, 10]); c.move_to(PX + 140, y_s); c.line_to(PX + PW - 140, y_s); c.set_source_rgba(*DN, k1); c.stroke(); c.set_dash([])
    text(c, "ENTRY", PX + 150, y_e - 14, 24, GOLD, k1, "bold", "l")
    text(c, "STOP LOSS", PX + 150, y_s - 14, 24, DN, k1, "bold", "l")
    px_ = PX + 140 + (PW - 280) * ((T * 0.25) % 1)
    c.arc(px_, y_e + 50 * math.sin(T * 3), 12, 0, 2 * math.pi); c.set_source_rgba(*WHITE, k1); c.fill()
    ksv = seg(f, ws("save", 0.4), ws("save", 0.4) + 0.06)
    pill(c, "SAVE + SHARE", 540, 320, ksv, bg=(0.26, 0.48, 0.98), fg=WHITE, size=58, pad=40)
    kq = seg(f, ws("tell", 0.6), ws("tell", 0.6) + 0.06)
    x.after.append(lambda: bubble(c, x.L["lab"]["q"], AMAN_X + 10, FEET - 330, kq, size=30))
    x.bull = ["wave", "happy"]; x.bear = ["cheer", "smug"]; x.aman = ["wave", "happy"]


LAB_EN = {"buy": "AMAN BUYS", "sup": "SUPPORT = FLOOR", "res": "RESISTANCE = CEILING",
          "buyord": "BUYERS WAITING AT $4,000", "sellord": "SELLERS WAITING AT $4,050", "hit": "HIT",
          "flip": "OLD CEILING = NEW FLOOR", "newfloor": "NEW FLOOR", "poke": "WICK ABOVE", "fake": "FAKE BREAK",
          "close": "WAIT FOR THE CLOSE", "next": "DAY 5", "next2": "THE STOP LOSS", "q": "Where would you buy?"}
LAB_HI = {"buy": "AMAN NE KHAREEDA", "sup": "SUPPORT = FLOOR", "res": "RESISTANCE = CEILING",
          "buyord": "$4,000 PE BUYERS", "sellord": "$4,050 PE SELLERS", "hit": "HIT",
          "flip": "PURANI CEILING = NAYA FLOOR", "newfloor": "NAYA FLOOR", "poke": "WICK UPAR", "fake": "FAKE BREAK",
          "close": "CLOSE KA INTEZAAR", "next": "DAY 5", "next2": "STOP LOSS", "q": "Tum kahan khareedte?"}

EN_CAP = ["Day four. Aman bought gold at $4,050... and it fell right back.",
          "Price is a fight. At $4,000, buyers wait. That's support, the floor.",
          "At $4,050, sellers wait. That's resistance, the ceiling. Aman bought right under it.",
          "Each hit on the ceiling uses up sellers. Twelve hundred... five hundred... zero.",
          "With no sellers left, price breaks through. The old ceiling becomes the new floor.",
          "But if the candle closes back below, it was a fake break. Wait for the close.",
          "Tomorrow, stop losses. Save this, and tell me... where would you buy?"]
EN_VO = [s.replace("$4,050", "four thousand fifty dollars").replace("$4,000", "four thousand dollars") for s in EN_CAP]
HI_CAP = ["Day 4. Aman ne $4,050 pe gold khareeda... aur wo seedha wapas gir gaya.",
          "Price ek ladai hai. $4,000 pe buyers intezaar karte hain. Ye support hai, yaani floor.",
          "$4,050 pe sellers intezaar karte hain. Ye resistance hai, yaani ceiling. Aman ne theek uske neeche khareeda.",
          "Har baar ceiling se takraane pe sellers khatam hote hain. Barah sau... paanch sau... zero.",
          "Sellers khatam, to price upar nikal jaata hai. Purani ceiling ban jaati hai naya floor.",
          "Par agar candle wapas neeche close ho, to wo fake break tha. Close ka intezaar karo.",
          "Kal, stop loss. Ise save karo... aur batao, tum kahan khareedte?"]
HI_VO = ["डे फ़ोर। अमन ने चार हज़ार पचास डॉलर पे गोल्ड ख़रीदा... और वो सीधा वापस गिर गया।",
         "प्राइस एक लड़ाई है। चार हज़ार डॉलर पे बायर्स इंतज़ार करते हैं। ये सपोर्ट है, यानी फ़्लोर।",
         "चार हज़ार पचास पे सेलर्स इंतज़ार करते हैं। ये रेज़िस्टेंस है, यानी सीलिंग। अमन ने ठीक उसके नीचे ख़रीदा।",
         "हर बार सीलिंग से टकराने पे सेलर्स ख़त्म होते हैं। बारह सौ... पाँच सौ... ज़ीरो।",
         "सेलर्स ख़त्म, तो प्राइस ऊपर निकल जाता है। पुरानी सीलिंग बन जाती है नया फ़्लोर।",
         "पर अगर कैंडल वापस नीचे क्लोज़ हो, तो वो फ़ेक ब्रेक था। क्लोज़ का इंतज़ार करो।",
         "कल, स्टॉप लॉस। इसे सेव करो... और बताओ, तुम कहाँ ख़रीदते?"]

EP = {
    "voice": "aman_day04",
    "beats": [b0, b1, b2, b3, b4, b5, b6],
    "en": {"hook": ["DAY 4: GOLD HIT A CEILING", "AND AMAN BOUGHT IT"], "cap": EN_CAP, "vo": EN_VO, "lab": LAB_EN,
           "handle": "@xauexplained"},
    "hi": {"hook": ["DAY 4: GOLD CEILING SE TAKRAYA", "AUR AMAN NE KHAREEDA"], "cap": HI_CAP, "vo": HI_VO, "lab": LAB_HI,
           "handle": "@xauexplainedhindi",
           "w": {"bought": "khareeda", "fell": "gir", "buyers": "buyers", "support": "support", "sellers": "sellers",
                 "resistance": "resistance", "aman": "aman", "twelve": "barah", "five": "paanch", "zero": "zero",
                 "breaks": "nikal", "old": "purani", "floor": "floor", "closes": "close", "fake": "fake",
                 "wait": "intezaar", "save": "save", "tell": "batao"}},
}

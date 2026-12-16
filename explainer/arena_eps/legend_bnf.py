"""Legend story in the Bull vs Bear arena: BNF (Takashi Kotegawa), the 2005 fat finger order, and the real rule
(small losses). Owner 17 Dec 2026 00:04: every reel this detailed. No real face: BNF is a gold silhouette badge.
Facts as widely reported (about 1.6m yen start in 2000, about $153m by 2008, J-Com order error Dec 2005, about
2bn yen / $17m in minutes). Wording says "reportedly"."""
from arena import *

MINI = (PX + 150, PY + 250, PW - 200, 190)


def ticket(c, x, y, w, rows, k, flip=0.0, bad=False, L=None):
    """an order ticket card; rows = [(label, value)]; flip 0..1 squashes it like a card turning"""
    if k <= 0:
        return
    sx = abs(math.cos(math.pi * flip)) if flip > 0 else 1.0
    h = 70 + 62 * len(rows)
    c.save(); c.translate(x + w / 2, y + h / 2); c.scale(max(0.04, sx) * (0.9 + 0.1 * eob(k)), 0.9 + 0.1 * eob(k))
    c.translate(-w / 2, -h / 2)
    rr(c, 0, 0, w, h, 20); c.set_source_rgba(0.96, 0.95, 0.92, min(1, k)); c.fill()
    rr(c, 0, 0, w, 54, 20); c.set_source_rgba(*(DN if bad else (0.20, 0.24, 0.36)), min(1, k)); c.fill()
    c.rectangle(0, 34, w, 20); c.fill()
    text(c, L["lab"]["order"], w / 2, 38, 28, WHITE, min(1, k))
    for j, (lab, val) in enumerate(rows):
        yy = 100 + j * 62
        text(c, lab, 30, yy, 28, (0.35, 0.35, 0.42), min(1, k), "bold", "l")
        text(c, val, w - 30, yy, 34, DN if bad else INK, min(1, k), "bold", "r")
        if j < len(rows) - 1:
            c.move_to(24, yy + 22); c.line_to(w - 24, yy + 22); c.set_source_rgba(0, 0, 0, 0.1 * k); c.set_line_width(2); c.stroke()
    c.restore()


def badge(c, x, y, r, k, T):
    """BNF as a gold silhouette badge (never a real face)"""
    if k <= 0:
        return
    s = eob(k)
    c.save(); c.translate(x, y); c.scale(s, s)
    for g, a in ((18, 0.10), (9, 0.18)):
        c.arc(0, 0, r + g, 0, 2 * math.pi); c.set_source_rgba(*GOLD, a); c.fill()
    c.arc(0, 0, r, 0, 2 * math.pi)
    rg = cairo.LinearGradient(0, -r, 0, r); rg.add_color_stop_rgb(0, 0.20, 0.22, 0.32); rg.add_color_stop_rgb(1, 0.08, 0.09, 0.14)
    c.set_source(rg); c.fill_preserve(); c.set_source_rgb(*GOLD); c.set_line_width(5); c.stroke()
    c.save(); c.arc(0, 0, r - 4, 0, 2 * math.pi); c.clip()
    c.arc(0, -r * 0.18, r * 0.32, 0, 2 * math.pi); c.set_source_rgb(*GOLD2); c.fill()
    c.save(); c.translate(0, r * 0.75); c.scale(1, 0.75); c.arc(0, 0, r * 0.62, 0, 2 * math.pi); c.restore(); c.fill()
    c.restore()
    c.restore()


def equity(c, k, a=1.0):
    """the account line from $13,600 to $153 million"""
    x0, y0, w, h = PX + 70, PY + 60, PW - 140, PH - 110
    pts = []
    n = 80
    for i in range(n + 1):
        t = i / n
        v = (math.exp(4.2 * t) - 1) / (math.exp(4.2) - 1)
        v += 0.02 * math.sin(i * 1.7) * t
        pts.append((x0 + w * t, y0 + h - h * v))
    m = max(2, int(len(pts) * k))
    c.move_to(*pts[0])
    for p in pts[1:m]:
        c.line_to(*p)
    for g, ga in ((14, 0.10), (6, 0.25)):
        c.set_line_width(g); c.set_source_rgba(*GOLD, ga * a); c.stroke_preserve()
    c.set_line_width(5); c.set_source_rgba(*GOLD, a); c.stroke()
    ex, ey = pts[m - 1]
    c.arc(ex, ey, 10, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a); c.fill()
    return ex, ey


def money(v):
    if v >= 1e6:
        return f"${v / 1e6:,.0f} MILLION" if v >= 1e7 else f"${v / 1e6:,.1f} MILLION"
    return f"${v:,.0f}"


def b0(x):
    """$13,600 into $153 million. One rule did it."""
    c, f, ws = x.c, x.f, x.ws
    panel(c, PX, PY, PW, PH)
    k = eout(seg(f, 0.04, ws("one", 0.6)))
    equity(c, k)
    v = 13600 * (153e6 / 13600) ** k
    text(c, money(v), PX + 360, PY + 110, 62, GOLD, 1, "anton")
    text(c, x.L["lab"]["acct"], PX + 360, PY + 150, 26, MUTED, 1)
    kr = seg(f, ws("rule", 0.75), ws("rule", 0.75) + 0.08)
    x.after.append(lambda: stamp(c, x.L["lab"]["onerule"], 540, 860, kr, GOLD, 72, -0.05))
    x.aman = ["idle", "shocked"] if f > 0.3 else ["idle", "happy"]
    x.bull = ["cheer", "excited"] if f > 0.3 else x.bull


def b1(x):
    """Takashi Kotegawa, called BNF, started at 22 with his savings."""
    c, f, ws, T = x.c, x.f, x.ws, x.T
    panel(c, PX, PY, PW, PH)
    badge(c, PX + 200, PY + 210, 110, seg(f, 0.04, 0.16), T)
    kb = seg(f, ws("called", 0.25), ws("called", 0.25) + 0.06)
    pill(c, "BNF", PX + 200, PY + 380, kb, bg=GOLD, size=40, pad=30)
    lab = x.L["lab"]
    rows = [(lab["name"], ws("takashi", 0.05)), (lab["age"], ws("22", 0.55)), (lab["savings"], ws("savings", 0.85))]
    for j, (s, t0) in enumerate(rows):
        kk = seg(f, t0, t0 + 0.06)
        if kk > 0:
            rr(c, PX + 380, PY + 95 + j * 110, PW - 440, 86, 18); c.set_source_rgba(1, 1, 1, 0.06 * kk); c.fill()
            text(c, s, PX + 410, PY + 152 + j * 110, 38, WHITE if j else GOLD, kk, "bold", "l", maxw=PW - 500)
    counter_box(c, 110, 236, 860, lab["start"], "$13,600", GOLD, ease(seg(f, 0.1, 0.2)))
    x.aman = ["idle", "happy"]


def b2(x):
    """In 2005, a broker meant to sell one share at 610,000 yen."""
    c, f, ws = x.c, x.f, x.ws
    panel(c, PX, PY, PW, PH)
    lab = x.L["lab"]
    counter_box(c, 110, 236, 860, lab["where"], "2005", WHITE, ease(seg(f, 0.03, 0.12)))
    kt = seg(f, ws("sell", 0.35), ws("sell", 0.35) + 0.08)
    ticket(c, PX + 180, PY + 90, PW - 360, [(lab["qty"], lab["q1"]), (lab["px"], "¥610,000")], kt, L=x.L)
    kc = seg(f, ws("one", 0.55), ws("one", 0.55) + 0.06)
    if kc > 0:
        _check(c, PX + PW - 160, PY + 140, kc, UP)
    x.aman = ["idle", "happy"]


def _check(c, x_, y_, k, col):
    c.arc(x_, y_, 30 * eob(k), 0, 2 * math.pi); c.set_source_rgba(*col, 1); c.fill()
    c.move_to(x_ - 13, y_); c.line_to(x_ - 3, y_ + 11); c.line_to(x_ + 15, y_ - 11)
    c.set_line_width(7); c.set_source_rgba(*INK, min(1, k)); c.stroke()


CR = legs_to_candles([905, 900, 912, 906, 910], per_leg=1, seed=41) + [[910, 912, 560, 572], [572, 790, 568, 772]]
CHM = Chart(CR, 520, 950, slots=9, rect=MINI)


def b3(x):
    """He typed it backwards: 610,000 shares at one yen. Price crashed."""
    c, f, ws = x.c, x.f, x.ws
    panel(c, PX, PY, PW, PH)
    lab = x.L["lab"]
    tb = ws("backwards", 0.2)
    fl = seg(f, tb, tb + 0.1)
    bad = fl > 0.5
    rows = [(lab["qty"], lab["q2"]), (lab["px"], "¥1")] if bad else [(lab["qty"], lab["q1"]), (lab["px"], "¥610,000")]
    sc = 1 - 0.32 * ease(seg(f, ws("crashed", 0.75) - 0.12, ws("crashed", 0.75) - 0.02))
    c.save(); c.translate(540, PY + 40); c.scale(sc, sc); c.translate(-540, -(PY + 40))
    ticket(c, PX + 180, PY + 40 + 50 * (1 - sc) / 0.32 * 0, PW - 360, rows, 1.0, flip=fl if fl < 1 else 0, bad=bad, L=x.L)
    c.restore()
    kty = seg(f, tb + 0.1, tb + 0.18)
    x.after.append(lambda: stamp(c, lab["typo"], PX + PW - 170, PY + 120, kty, DN, 56, 0.1))
    tc = ws("crashed", 0.75)
    if f > tc - 0.12:
        prog = 4 + seg(f, tc - 0.04, tc + 0.12)
        x.grow = CHM.draw(c, prog, ease(seg(f, tc - 0.12, tc - 0.04)))
    counter_box(c, 110, 236, 860, lab["shares"], "610,000" if bad else "1", DN if bad else WHITE, 1.0)
    x.aman = ["idle", "shocked"] if bad else ["idle", "happy"]


def b4(x):
    """BNF bought fast, and reportedly made about $17 million in minutes."""
    c, f, ws = x.c, x.f, x.ws
    panel(c, PX, PY, PW, PH)
    lab = x.L["lab"]
    tb = ws("bought", 0.15)
    prog = 5 + seg(f, tb + 0.02, tb + 0.22)
    x.grow = CHM.draw(c, prog)
    bx, by = CHM.lo_pt(4)
    kb = seg(f, tb, tb + 0.06)
    if kb > 0:
        c.arc(bx, CHM.y(575), 12, 0, 2 * math.pi); c.set_source_rgba(*GOLD, kb); c.fill()
        pill(c, lab["bnfbuys"], bx - 170, CHM.y(575) + 10, kb, bg=GOLD, size=26)
    km = ease(seg(f, ws("million", 0.6) - 0.15, ws("million", 0.6) + 0.05))
    counter_box(c, 110, 236, 860, lab["made"], "+" + money(17e6 * km) if km > 0.02 else "+$0", UP, 1.0)
    kq = seg(f, ws("reportedly", 0.4), ws("reportedly", 0.4) + 0.06)
    pill(c, lab["rep"], 540, PY + 60, kq, bg=WHITE, size=24)
    x.bull = ["cheer", "excited"] if f > tb + 0.22 else x.bull
    x.aman = ["cheer", "excited"] if f > 0.6 else ["idle", "shocked"]


TRADES = [-1, 1.4, -1, -1, 2.0, -1, 1.2, -1, -1, 1.6, -1, 12.0]


def b5(x):
    """But the rule wasn't luck. He kept every loss small, so he was still there when the chance came."""
    c, f, ws = x.c, x.f, x.ws
    panel(c, PX, PY, PW, PH)
    lab = x.L["lab"]
    ts, tc = ws("small", 0.4), ws("chance", 0.85)
    base = PY + 300; bw = (PW - 200) / len(TRADES)
    c.move_to(PX + 90, base); c.line_to(PX + PW - 60, base); c.set_source_rgba(1, 1, 1, 0.25); c.set_line_width(2); c.stroke()
    for i, v in enumerate(TRADES):
        last = i == len(TRADES) - 1
        k = seg(f, tc - 0.04, tc + 0.1) if last else seg(f, 0.05 + i * 0.035, 0.09 + i * 0.035)
        if k <= 0:
            continue
        hgt = (v * 30 if not last else 230) * eout(k)
        xx = PX + 110 + i * bw
        col = UP if v > 0 else DN
        rr(c, xx, base - max(hgt, 0), bw * 0.66, abs(hgt), 6); c.set_source_rgba(*col, 1); c.fill()
    kl = seg(f, ts, ts + 0.08)
    if kl > 0:
        for i, v in enumerate(TRADES[:-1]):
            if v < 0:
                xx = PX + 110 + i * bw + bw * 0.33
                c.arc(xx, base + 34, 22 * eob(kl), 0, 2 * math.pi); c.set_line_width(4); c.set_source_rgba(*DN, 1); c.stroke()
        pill(c, lab["small"], PX + 330, base - 120, kl, bg=DN, fg=WHITE, size=26)
    kc = seg(f, tc + 0.06, tc + 0.12)
    pill(c, lab["chance"], PX + PW - 190, PY + 50, kc, bg=UP, size=26)
    counter_box(c, 110, 236, 860, lab["rule"], lab["rulev"], GOLD, ease(seg(f, 0.03, 0.12)))
    x.bull = ["cheer", "excited"] if f > tc + 0.1 else ["idle", "determined"]
    x.aman = ["idle", "happy"]


def b6(x):
    """Set your stop before you enter. Save this, and send it to a friend who never cuts a loss."""
    c, f, ws = x.c, x.f, x.ws
    panel(c, PX, PY, PW, PH)
    lab = x.L["lab"]
    k1 = ease(seg(f, 0.02, 0.14))
    text(c, lab["final1"], 540, PY + 140, 70, GOLD, k1, "anton", maxw=PW - 120)
    text(c, lab["final2"], 540, PY + 215, 40, WHITE, k1, "bold", maxw=PW - 120)
    y_e, y_s = PY + 320, PY + 400
    c.move_to(PX + 150, y_e); c.line_to(PX + PW - 150, y_e); c.set_line_width(5); c.set_source_rgba(*GOLD, k1); c.stroke()
    c.set_dash([16, 10]); c.move_to(PX + 150, y_s); c.line_to(PX + PW - 150, y_s); c.set_source_rgba(*DN, k1); c.stroke(); c.set_dash([])
    text(c, lab["entry"], PX + 160, y_e - 14, 24, GOLD, k1, "bold", "l")
    text(c, lab["stopl"], PX + 160, y_s - 14, 24, DN, k1, "bold", "l")
    ksv = seg(f, ws("save", 0.4), ws("save", 0.4) + 0.06)
    pill(c, "SAVE + SHARE", 540, 320, ksv, bg=(0.26, 0.48, 0.98), fg=WHITE, size=58, pad=40)
    kq = seg(f, ws("send", 0.6), ws("send", 0.6) + 0.06)
    x.after.append(lambda: bubble(c, lab["q"], AMAN_X + 10, FEET - 330, kq, size=30))
    x.bull = ["wave", "happy"]; x.bear = ["idle", "smug"]; x.aman = ["wave", "happy"]


LAB_EN = {"acct": "ONE TRADER'S ACCOUNT", "onerule": "ONE RULE", "name": "Takashi Kotegawa", "age": "Started at 22",
          "savings": "With his own savings", "start": "STARTING MONEY", "where": "TOKYO STOCK MARKET", "order": "SELL ORDER",
          "qty": "Quantity", "px": "Price", "q1": "1 share", "q2": "610,000 shares", "typo": "TYPO!",
          "shares": "SHARES FOR SALE", "bnfbuys": "BNF BUYS", "made": "REPORTEDLY MADE", "rep": "AS REPORTED",
          "small": "LOSSES KEPT SMALL", "chance": "THE BIG CHANCE", "rule": "HIS REAL RULE", "rulev": "SMALL LOSSES",
          "final1": "STOP FIRST, THEN ENTER", "final2": "and never move it", "entry": "ENTRY", "stopl": "STOP LOSS",
          "q": "Send this to a friend"}
LAB_HI = {"acct": "EK TRADER KA ACCOUNT", "onerule": "EK RULE", "name": "Takashi Kotegawa", "age": "22 saal mein shuru",
          "savings": "Apni savings se", "start": "SHURUAATI PAISA", "where": "TOKYO STOCK MARKET", "order": "SELL ORDER",
          "qty": "Quantity", "px": "Price", "q1": "1 share", "q2": "610,000 shares", "typo": "TYPO!",
          "shares": "BIKNE WALE SHARES", "bnfbuys": "BNF NE KHAREEDA", "made": "REPORTS KE MUTABIK KAMAAYE",
          "rep": "REPORTS KE MUTABIK", "small": "LOSS CHHOTE RAKHE", "chance": "BADA MAUKA", "rule": "ASLI RULE",
          "rulev": "CHHOTE LOSS", "final1": "PEHLE STOP, PHIR ENTRY", "final2": "aur use kabhi mat hilao",
          "entry": "ENTRY", "stopl": "STOP LOSS", "q": "Dost ko bhejo"}

EN_CAP = ["$13,600 into $153 million. One rule did it.",
          "Takashi Kotegawa, called BNF, started at 22 with his savings.",
          "In 2005, a broker meant to sell one share at 610,000 yen.",
          "He typed it backwards: 610,000 shares at one yen. Price crashed.",
          "BNF bought fast, and reportedly made about $17 million in minutes.",
          "But the rule wasn't luck. He kept every loss small, so he was still there when the chance came.",
          "Set your stop before you enter. Save this, and send it to a friend who never cuts a loss."]
EN_VO = ["Thirteen thousand six hundred dollars into a hundred and fifty three million. One rule did it.",
         "Takashi Kotegawa, called B N F, started at twenty two with his savings.",
         "In two thousand five, a broker meant to sell one share at six hundred and ten thousand yen.",
         "He typed it backwards: six hundred and ten thousand shares at one yen. Price crashed.",
         "B N F bought fast, and reportedly made about seventeen million dollars in minutes.",
         EN_CAP[5], EN_CAP[6]]
HI_CAP = ["$13,600 se $153 million. Ek rule ne ye kiya.",
          "Takashi Kotegawa, yaani BNF, ne 22 saal ki umar mein apni savings se shuru kiya.",
          "2005 mein ek broker ko ek share 610,000 yen pe bechna tha.",
          "Usne ulta type kar diya: 610,000 shares, ek yen pe. Price crash ho gaya.",
          "BNF ne turant khareeda, aur reports ke mutabik kuch minute mein lagbhag $17 million kamaaye.",
          "Par raaz luck nahi tha. Wo har loss chhota rakhta tha, isliye mauke pe wo market mein tha.",
          "Entry se pehle stop lagao. Ise save karo, aur us dost ko bhejo jo kabhi loss nahi kaatta."]
HI_VO = ["तेरह हज़ार छह सौ डॉलर से एक सौ तिरेपन मिलियन डॉलर। एक रूल ने ये किया।",
         "ताकाशी कोतेगावा, यानी बी एन एफ, ने बाईस साल की उम्र में अपनी सेविंग्स से शुरू किया।",
         "दो हज़ार पाँच में एक ब्रोकर को एक शेयर छह लाख दस हज़ार येन पे बेचना था।",
         "उसने उल्टा टाइप कर दिया: छह लाख दस हज़ार शेयर, एक येन पे। प्राइस क्रैश हो गया।",
         "बी एन एफ ने तुरंत ख़रीदा, और रिपोर्ट्स के मुताबिक़ कुछ मिनट में लगभग सत्रह मिलियन डॉलर कमाए।",
         "पर राज़ लक नहीं था। वो हर लॉस छोटा रखता था, इसलिए मौक़े पे वो मार्केट में था।",
         "एंट्री से पहले स्टॉप लगाओ। इसे सेव करो, और उस दोस्त को भेजो जो कभी लॉस नहीं काटता।"]

EP = {
    "voice": "legend2",
    "beats": [b0, b1, b2, b3, b4, b5, b6],
    "en": {"hook": ["$13,600 TO $153 MILLION", "ONE RULE DID IT"], "cap": EN_CAP, "vo": EN_VO, "lab": LAB_EN,
           "handle": "@xauexplained"},
    "hi": {"hook": ["$13,600 SE $153 MILLION", "EK RULE NE KIYA"], "cap": HI_CAP, "vo": HI_VO, "lab": LAB_HI,
           "handle": "@xauexplainedhindi",
           "w": {"one": "ek", "rule": "rule", "called": "yaani", "takashi": "takashi", "22": "22", "savings": "savings",
                 "sell": "bechna", "backwards": "ulta", "crashed": "crash", "bought": "khareeda", "reportedly": "reports",
                 "million": "million", "small": "chhota", "chance": "mauke", "save": "save", "send": "bhejo"}},
}

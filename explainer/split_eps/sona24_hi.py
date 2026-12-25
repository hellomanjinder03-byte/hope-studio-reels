"""XAU HINDI: sona 24 ghante kaise bikta hai (remake of @anchorlinedigital DfuKzDQyNSi, 18,029 shares / 83,465 likes,
1.97M views; their 'roz 9:15 pe ek bazaar khulta hai' stock market explainer, moved to GOLD). Same structure: a time
hook, 'par dukaan? ek nahi', where it trades, who sets the price (more buyers up, more sellers down), how Indians get in,
and the honest 'daam girta bhi hai, pehle seekho' close. Ours: a 24 hour India time strip with a playhead, the Asia,
London and New York bars lighting up and the candles getting bigger as markets overlap, MCX futures in one line, a
buyers vs sellers tarazu, then the India + Dubai time table as the SAVE frame (LEARNINGS 25 Dec: Hindi time map test).
Times checked 25 Dec 2026, winter: Tokyo 09:00 JST = 05:30 IST; London 08:00 GMT = 13:30 IST = 12:00 Dubai;
London and New York overlap about 18:30 to 22:30 IST = 17:00 to 21:00 Dubai (one hour earlier in summer);
MCX 09:00 to 23:55 IST in winter (23:30 in summer). London is the biggest gold trading hub. Bunty voice (lesson)."""
import math
from split import series, candles, text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import save_box, Y
from split_eps.hikit import SAFF, TEAL, CARD, header, save_end, bar_gold

CAP = {"hi": [
 "Raat 11 baje bhi gold ka bhaav kyun badalta hai? Kyunki sona lagbhag 24 ghante bikta hai.",
 "Subah Asia jaagta hai: Tokyo, Hong Kong, Singapore. Is waqt gold aksar dheere chalta hai.",
 "Dopahar dedh baje London khulta hai, sone ka sabse bada bazaar. Bade bank yahin sauda karte hain.",
 "Shaam ko New York judta hai. Dono saath khule, to sabse zyada buyer aur seller, aur sabse bade move.",
 "India mein MCX par gold futures subah 9 se raat lagbhag 12 tak. Futures yaani aage ki date ka sauda.",
 "Daam kaun tay karta hai? Tarazu. Buyer zyada to upar, seller zyada to neeche. Jeweller, bank, trader, sab isi par.",
 "Par sabse tez move mein loss bhi sabse tez hota hai. Pehle seekho, chhota size rakho.",
 "Ye time table save karo, aur us dost ko bhejo jo raat ko chart dekhta hai."]}
VO = {"hi": [
 "रात ग्यारह बजे भी gold का भाव क्यों बदलता है? क्योंकि सोना लगभग चौबीस घंटे बिकता है।",
 "सुबह Asia जागता है: Tokyo, Hong Kong, Singapore. इस वक्त gold अक्सर धीरे चलता है।",
 "दोपहर डेढ़ बजे London खुलता है, सोने का सबसे बड़ा बाज़ार। बड़े bank यहीं सौदा करते हैं।",
 "शाम को New York जुड़ता है। दोनों साथ खुले, तो सबसे ज़्यादा buyer और seller, और सबसे बड़े move.",
 "India में MCX पर gold futures सुबह नौ से रात लगभग बारह तक। Futures यानी आगे की date का सौदा।",
 "दाम कौन तय करता है? तराज़ू। Buyer ज़्यादा तो ऊपर, seller ज़्यादा तो नीचे। Jeweller, bank, trader, सब इसी पर।",
 "पर सबसे तेज़ move में loss भी सबसे तेज़ होता है। पहले सीखो, छोटा size रखो।",
 "ये time table save करो, और उस दोस्त को भेजो जो रात को chart देखता है।"]}

BLUE = (0.35, 0.62, 1.0)
X0, X1 = 110, 970          # the 24 hour strip, India time 0..24
SESS = [("ASIA", 5.5, 14.5, SAFF), ("LONDON", 13.5, 22.0, TEAL), ("NEW YORK", 18.5, 27.5, BLUE)]


def hx(h): return X0 + (h % 24) / 24 * (X1 - X0)


def strip(c, k, play, light):
    """hours axis + session bars; light = which sessions are lit (0..1 each)"""
    if k <= 0: return
    c.set_source_rgba(1, 1, 1, .5 * k); c.set_line_width(3); c.move_to(X0, 560); c.line_to(X1, 560); c.stroke()
    for h in range(0, 25, 3):
        x = hx(h) if h < 24 else X1
        c.move_to(x, 552); c.line_to(x, 568); c.stroke()
        lab = {0: "12AM", 3: "3", 6: "6AM", 9: "9", 12: "12PM", 15: "3", 18: "6PM", 21: "9", 24: "12"}[h]
        text(c, lab, x, 540, 22, MUTED, k, "bold")
    text(c, "INDIA TIME", X0, 505, 22, WHITE, k, "bold", "l")
    for i, (nm, a, b, col) in enumerate(SESS):
        lt = light[i] if i < len(light) else 0
        y = 600 + i * 46
        segs = [(a, min(b, 24))] + ([(0, b - 24)] if b > 24 else [])
        for s0, s1 in segs:
            w = (hx(s1) if s1 < 24 else X1) - hx(s0)
            rr(c, hx(s0), y - 16, w, 32, 10); c.set_source_rgba(*col, (.22 + .7 * lt) * k); c.fill()
        text(c, nm, hx(a) + 12, y + 9, 22, INK if lt > .5 else col, k, "anton", "l")
    if play is not None:   # the playhead
        x = hx(play); c.set_source_rgba(*GOLD, k); c.set_line_width(4); c.move_to(x, 575); c.line_to(x, 730); c.stroke()
        c.arc(x, 560, 12, 0, 2 * math.pi); c.fill()


def act(h):
    """how busy gold is at India hour h (0.2 quiet .. 1 overlap)"""
    a = 0.2
    if 5.5 <= h % 24 <= 14.5: a = .35
    if 13.5 <= h % 24 <= 22: a = .65
    if 18.5 <= h % 24 <= 22.5: a = 1.0
    return a


def live(c, play, T, r=(110, 790, 930, 1190), n=24):
    """candles whose size follows how busy the hour is"""
    out = []; v = .5
    import random
    rnd = random.Random(int(play * 4))
    for i in range(n):
        h = play - (n - 1 - i) * .4; amp = .012 + .17 * act(h)
        o = v; cl = min(.92, max(.08, v + rnd.uniform(-amp, amp))); hi = max(o, cl) + rnd.uniform(.005, amp * .6); lo = min(o, cl) - rnd.uniform(.005, amp * .6)
        out.append((o, hi, lo, cl)); v = cl
    candles(c, r, out, 1, .95, (0.0, 1.0))


def clock(c, h, k, x=790, y=1110):
    if k <= 0: return
    hh = int(h) % 12 or 12; mm = int((h % 1) * 60); ap = "AM" if (h % 24) < 12 else "PM"
    rr(c, x - 120, y - 46, 240, 80, 16); c.set_source_rgba(.02, .02, .05, .92 * k); c.fill_preserve(); c.set_source_rgba(*GOLD, k); c.set_line_width(3); c.stroke()
    text(c, f"{hh}:{mm:02d} {ap}", x, y + 14, 44, GOLD, k, "anton")


def b0(x):
    c = x.c; play = 22.5 + .6 * x.f
    strip(c, 1, play, [0, 1, 1]); live(c, play, x.T); clock(c, 23.0 + .3 * x.f, 1)
    pill(c, "GOLD KABHI SOTA NAHI", 540, 1240, x.k(x.ws("24"), .1), SAFF, INK, 34, 16)


def b1(x):
    c = x.c; play = 5.5 + 6 * x.f
    strip(c, 1, play, [1, 0, 0]); live(c, play, x.T); clock(c, play, 1)
    for i, cty in enumerate(("TOKYO", "HONG KONG", "SINGAPORE")):
        pill(c, cty, 250 + i * 290, 1240, x.k(x.ws(cty.split()[0].title()), .1), SAFF, INK, 28, 12)
    pill(c, "DHEERE", 540, 760, x.k(x.ws("dheere"), .1), (0.12, 0.13, 0.18), WHITE, 30, 14, False)


def b2(x):
    c = x.c; play = 13.5 + 3 * x.f
    strip(c, 1, play, [.3, 1, 0]); live(c, play, x.T); clock(c, play, 1)
    pill(c, "LONDON: SABSE BADA GOLD BAZAAR", 540, 1240, x.k(x.ws("sabse"), .1), TEAL, INK, 30, 14)
    kb = x.k(x.ws("bank"), .2)
    if kb > 0:
        for i in range(3):
            sc = .7 * eob(clamp(kb * 2 - i * .3))
            if sc > .01: bar_gold(c, 300 + i * 240, 770, sc)


def b3(x):
    c = x.c; play = 18.5 + 3.5 * x.f
    strip(c, 1, play, [0, 1, 1]); live(c, play, x.T); clock(c, play, 1)
    ko = x.k(x.ws("Dono"), .2)
    if ko > 0:   # the overlap window glows
        xa, xb = hx(18.5), hx(22.5)
        c.rectangle(xa, 580, (xb - xa) * eout(ko), 110); c.set_source_rgba(*GOLD, .18 + .08 * math.sin(x.T * 6)); c.fill()
        text(c, "OVERLAP", (xa + xb) / 2, 712, 22, GOLD, ko, "anton")
    pill(c, "SABSE BADE MOVE", 540, 1240, x.k(x.ws("bade"), .1), GOLD, INK, 32, 14)


def b4(x):
    c = x.c; ka = clamp(.5 + x.k(0, .12))
    xa, xb = hx(9), hx(23.92)
    strip(c, 1, None, [0, 0, 0])
    w = (xb - xa) * eout(ka)
    rr(c, xa, 735, w, 34, 10); c.set_source_rgba(*GOLD, .9); c.fill()
    text(c, "MCX  9 AM to 11:55 PM", xa + 14, 761, 24, INK, ka, "anton", "l")
    kf = x.k(x.ws("Futures", 1), .2)
    # a calendar page: today -> a later date
    c.save(); c.translate(540, 1000); s = eob(clamp(.4 + kf)); c.scale(s, s)
    rr(c, -150, -150, 300, 300, 24); c.set_source_rgba(.95, .92, .84, 1); c.fill()
    rr(c, -150, -150, 300, 70, 24); c.set_source_rgba(*DN, 1); c.fill()
    text(c, "AAGE KI DATE", 0, -102, 30, WHITE, 1, "anton")
    day = 5 + int(20 * eout(kf)); text(c, str(day), 0, 80, 150, INK, 1, "anton")
    c.restore()
    pill(c, "FUTURES = AAGE KI DATE KA SAUDA", 540, 1240, kf, SAFF, INK, 30, 14)


def person(c, x, y, s, col, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s); c.set_source_rgba(*col, a); c.set_line_width(8); c.set_line_cap(1)
    c.arc(0, -70, 16, 0, 2 * math.pi); c.fill(); c.move_to(0, -52); c.line_to(0, -10); c.stroke()
    c.move_to(0, -10); c.line_to(-12, 26); c.stroke(); c.move_to(0, -10); c.line_to(12, 26); c.stroke(); c.restore()


def b5(x):
    c = x.c; T = x.T
    kb = x.k(x.ws("Buyer"), .2); ks = x.k(x.ws("seller"), .2)
    tilt = -.22 * eout(kb) + .44 * eout(ks) if ks > 0 else -.22 * eout(kb)
    tilt += .015 * math.sin(T * 3)
    c.save(); c.translate(540, 820)
    c.set_source_rgba(*GOLD, 1); c.set_line_width(10); c.move_to(0, 0); c.line_to(0, 300); c.stroke()
    c.rotate(tilt); rr(c, -290, -10, 580, 20, 8); c.fill()
    for side, col, nm, cnt in ((-1, UP, "BUYERS", 3 + int(4 * kb)), (1, DN, "SELLERS", 3 + int(4 * ks))):
        px = side * 270
        c.set_source_rgba(1, 1, 1, .6); c.set_line_width(3); c.move_to(px, 0); c.line_to(px, 110); c.stroke()
        rr(c, px - 110, 110, 220, 24, 8); c.set_source_rgba(*col, .9); c.fill()
        for j in range(cnt):
            person(c, px - 90 + (j % 4) * 60, 104 - (j // 4) * 60, .55, col)
        text(c, nm, px, 170, 28, col, 1, "anton")
    c.restore()
    up = tilt < -.05; dn = tilt > .05
    if up or dn:
        pill(c, "DAAM UPAR" if up else "DAAM NEECHE", 540, 700, 1, UP if up else DN, INK if up else WHITE, 36, 16)
    kw = x.k(x.ws("Jeweller"), .15)
    for i, s in enumerate(("JEWELLER", "BANK", "TRADER")):
        pill(c, s, 250 + i * 290, 1240, clamp(kw * 3 - i * .7), TEAL, INK, 26, 12)


def b6(x):
    c = x.c
    d = series([(0, .45), (.5, .5), (.6, .88), (.75, .3), (1, .35)], 18, 88, .02)
    candles(c, (110, 640, 930, 1150), d, clamp(.5 + x.f * 1.2), 1, (0.0, 1.0))
    pill(c, "TEZ MOVE = TEZ LOSS BHI", 540, 600, clamp(.5 + x.k(0, .1)), DN, WHITE, 34, 16)
    pill(c, "PEHLE SEEKHO, CHHOTA SIZE", 540, 1240, x.k(x.ws("Pehle"), .1), TEAL, INK, 32, 14)


def b7(x):
    c = x.c; ka = clamp(.4 + x.k(0, .12))
    header(c, "GOLD TIME TABLE (SARDI)", ka, x.T, SAFF, 470)
    text(c, "INDIA", 640, 560, 28, SAFF, ka, "anton"); text(c, "DUBAI", 850, 560, 28, TEAL, ka, "anton")
    rows = [("ASIA", "5:30 AM", "4:00 AM", MUTED), ("LONDON KHULA", "1:30 PM", "12:00 PM", TEAL),
            ("LONDON + NY", "6:30 to 10:30 PM", "5 to 9 PM", GOLD), ("MCX", "9 AM to 11:55 PM", "", SAFF)]
    for i, (nm, a, b, col) in enumerate(rows):
        k = clamp(ka * 1.8 - i * .18); y = 630 + i * 86
        if k <= 0: continue
        dx = 60 * (1 - eout(k))
        rr(c, 90 + dx, y - 38, 900, 76, 16); c.set_source_rgba(*CARD, .96 * k); c.fill()
        text(c, nm, 115 + dx, y + 14, 34, col, k, "anton", "l", maxw=400)
        text(c, a, 640 + dx, y + 14, 30, WHITE, k, "anton", maxw=220)
        text(c, b, 850 + dx, y + 14, 30, WHITE, k, "anton", maxw=190)
    text(c, "Garmi mein London aur NY 1 ghanta pehle", 540, 1000, 24, MUTED, ka, "bold")
    save_end(c, x.k(x.ws("save"), .1), 1130)


EP = {"voice": {"hi": "sona24_hi"}, "cap": CAP, "icons": False, "tempo": {"hi": 1.13}, "gap": 0.22,
      "hook": {"hi": ["SONA 24 GHANTE KAISE BIKTA HAI?", "RAAT 11 BAJE BHI BHAAV BADALTA HAI"]},
      "foot": {"hi": "Timings approx, sardi ka time. Sirf education ke liye, financial advice nahi."},
      "glow": {"hi": ((1.0, 0.56, 0.16), (0.35, 0.62, 1.0))}, "music": "m07_indian_fusion.mp3",
      "layout": ["gold"] * 8, "beats": [b0, b1, b2, b3, b4, b5, b6, b7], "alive": True}

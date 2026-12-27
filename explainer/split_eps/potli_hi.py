"""XAU HINDI money story: har mahine 1 gram sona, 10 saal baad 120 sikke (remake of @chintukesawaal DhHx1hRMQ9c,
34,755 shares / 67K likes, 2.22M views, Hindi family story voice over, 75 s). Same structure: the payoff first (a potli
with 120 coins), Maa's one rule (1 gram on the 1st of every month, price up or down), the doubters (Bua, Papa, the
sunar laughing), she keeps buying through expensive and cheap months, 10 years later the rishta is fixed and the potli
pays for it, no loan, no land sold. Ours: our own family (no real people), a live price line that wiggles month by
month above the potli with a coin dropped every month, the averaging idea named and explained, and the honest line that
past prices are not a promise. Example story and prices, not advice. Viraj voice (story)."""
import math, random
from split import text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.hikit import SAFF, TEAL, CARD, header, save_end
from arena import bubble

CAP = {"hi": [
 "Har mahine sirf 1 gram sona. 10 saal baad, potli mein 120 sikke.",
 "Maa ka ek hi rule tha: har mahine ki pehli taareekh, 1 gram ka sikka. Bhaav upar ho ya neeche.",
 "Bua boli, abhi se kya? Papa bole, 1 gram se kya hoga? Sunar bhi hans diya.",
 "Kabhi sona mehnga mila, kabhi sasta. Maa ne bhaav nahi dekha, bas rule nibhaaya.",
 "Ise averaging kehte hain: thoda thoda har mahine, to poora paisa ek din ke bhaav par nahi atakta.",
 "10 saal baad beti ka rishta pakka hua. Potli mein 120 sikke. Na loan, na zameen bechi.",
 "Rule: chhota aur regular, ek bade din se behtar. Par purana bhaav kal ka promise nahi hai.",
 "Save karo, aur us dost ko bhejo jo ek saath bada sona lene ka wait kar raha hai."]}
VO = {"hi": [
 "हर महीने सिर्फ़ एक ग्राम सोना। दस साल बाद, पोटली में एक सौ बीस सिक्के।",
 "माँ का एक ही rule था: हर महीने की पहली तारीख़, एक ग्राम का सिक्का। भाव ऊपर हो या नीचे।",
 "बुआ बोली, अभी से क्या? पापा बोले, एक ग्राम से क्या होगा? सुनार भी हँस दिया।",
 "कभी सोना महँगा मिला, कभी सस्ता। माँ ने भाव नहीं देखा, बस rule निभाया।",
 "इसे averaging कहते हैं: थोड़ा थोड़ा हर महीने, तो पूरा पैसा एक दिन के भाव पर नहीं अटकता।",
 "दस साल बाद बेटी का रिश्ता पक्का हुआ। पोटली में एक सौ बीस सिक्के। ना loan, ना ज़मीन बेची।",
 "Rule: छोटा और regular, एक बड़े दिन से बेहतर। पर पुराना भाव कल का promise नहीं है।",
 "Save करो, और उस दोस्त को भेजो जो एक साथ बड़ा सोना लेने का wait कर रहा है।"]}

# an example month by month price path: drifts, dips, rises (illustration, not real data)
_r = random.Random(120); PR = [0.35]
for m in range(1, 121):
    drift = .004 if m < 30 else (-.006 if m < 48 else (.006 if m < 90 else (-.004 if m < 102 else .007)))
    PR.append(min(.95, max(.08, PR[-1] + drift + _r.uniform(-.03, .03))))
S = (110, 560, 900, 740)          # price strip
PX, PY = 330, 1110                # potli centre
MAROON = (0.62, 0.10, 0.16)


def sx(m): return S[0] + m / 120 * (S[2] - S[0])
def sy(v): return S[3] - v * (S[3] - S[1])


def strip(c, m, k=1.0, avg=0.0, T=0):
    """the price line up to month m, one dot per coin bought"""
    if k <= 0: return
    rr(c, S[0] - 20, S[1] - 40, S[2] - S[0] + 40, S[3] - S[1] + 70, 20); c.set_source_rgba(*CARD, .9 * k); c.fill()
    text(c, "SONE KA BHAAV (EXAMPLE)", S[0], S[1] - 10, 24, MUTED, k, "bold", "l")
    mm = int(m)
    if mm >= 1:
        c.set_source_rgba(*GOLD, k); c.set_line_width(4); c.set_line_join(1)
        c.move_to(sx(0), sy(PR[0]))
        for i in range(1, mm + 1): c.line_to(sx(i), sy(PR[i]))
        c.stroke()
        for i in range(0, mm + 1, 3):
            c.arc(sx(i), sy(PR[i]), 3.5, 0, 2 * math.pi); c.set_source_rgba(*WHITE, .7 * k); c.fill()
        c.arc(sx(mm), sy(PR[mm]), 9 + 2 * math.sin(T * 8), 0, 2 * math.pi); c.set_source_rgba(*SAFF, k); c.fill()
    if avg > 0 and mm >= 2:
        a = sum(PR[:mm + 1]) / (mm + 1)
        c.set_source_rgba(*TEAL, avg); c.set_line_width(4); c.set_dash([12, 8])
        c.move_to(sx(0), sy(a)); c.line_to(sx(mm), sy(a)); c.stroke(); c.set_dash([])
        text(c, "AVERAGE", sx(mm) - 6, sy(a) + 34, 24, TEAL, avg, "bold", "r")


def potli(c, n, T, k=1.0, glow=0.0):
    """a red cloth pouch; n coins (0..120): the pile shows at the mouth and the bag swells"""
    if k <= 0: return
    sw = 1 + .35 * clamp(n / 120)
    c.save(); c.translate(PX, PY); c.scale(eob(k) * sw, eob(k) * sw)
    if glow > 0:
        import cairocffi as cairo
        g = cairo.RadialGradient(0, 0, 0, 0, 0, 220); g.add_color_stop_rgba(0, *GOLD, .45 * glow); g.add_color_stop_rgba(1, *GOLD, 0)
        c.set_source(g); c.arc(0, 0, 220, 0, 2 * math.pi); c.fill()
    c.move_to(-50, -80); c.curve_to(-150, -40, -150, 110, 0, 110); c.curve_to(150, 110, 150, -40, 50, -80); c.close_path()
    c.set_source_rgba(*MAROON, 1); c.fill()
    c.move_to(-50, -80); c.curve_to(-70, -120, -30, -112, -10, -96); c.line_to(10, -96); c.curve_to(30, -112, 70, -120, 50, -80); c.close_path()
    c.set_source_rgba(0.78, 0.16, 0.22, 1); c.fill()
    c.set_source_rgba(*GOLD, 1); c.set_line_width(6); c.move_to(-52, -82); c.line_to(52, -82); c.stroke()
    for i in range(min(9, int(n / 12) + (1 if n > 0 else 0))):   # coins peeking out of the mouth
        cxp = -42 + (i % 5) * 21; cyp = -104 - (i // 5) * 14
        c.arc(cxp, cyp, 13, 0, 2 * math.pi); c.set_source_rgba(1, .82, .3, 1); c.fill()
        c.arc(cxp, cyp, 8, 0, 2 * math.pi); c.set_source_rgba(.8, .55, .1, 1); c.set_line_width(2.5); c.stroke()
    c.restore()


def dropcoin(c, ph, a=1.0):
    """a coin falling into the potli, ph 0..1"""
    if ph <= 0 or ph >= 1: return
    y = PY - 330 + 200 * ease(ph); s = 1 - .3 * ph
    c.save(); c.translate(PX + 30 * (1 - ph), y); c.scale(s * abs(math.cos(ph * 9)) + .2, s)
    c.arc(0, 0, 22, 0, 2 * math.pi); c.set_source_rgba(1, .84, .32, a); c.fill()
    c.arc(0, 0, 14, 0, 2 * math.pi); c.set_source_rgba(.8, .55, .1, a); c.set_line_width(3); c.stroke()
    c.restore()


def counter(c, n, k=1.0, pop=0.0):
    if k <= 0: return
    s = 1 + .2 * pop
    c.save(); c.translate(720, 1050); c.scale(s, s)
    text(c, f"{int(n)}", 0, 0, 130, GOLD, k, "anton")
    c.restore()
    text(c, "SIKKE (1 GRAM)", 720, 1100, 28, WHITE, k, "bold")


def calendar(c, m, k=1.0):
    if k <= 0: return
    yrs, mo = int(m // 12), int(m % 12) + 1
    rr(c, 610, 1125, 220, 110, 16); c.set_source_rgba(*PAPER_C, k); c.fill()
    rr(c, 610, 1125, 220, 34, 16); c.set_source_rgba(*DN, k); c.fill()
    text(c, "PEHLI TAAREEKH", 720, 1151, 20, WHITE, k, "bold")
    text(c, f"SAAL {yrs + 1}, MAHINA {mo}", 720, 1207, 28, INK, k, "anton")


PAPER_C = (0.95, 0.92, 0.84)


def months(x, m0, m1, a=0.0, b=1.0):
    return m0 + (m1 - m0) * clamp((x.f - a) / (b - a))


def scene(x, m, avg=0.0, glow=0.0, a=1.0):
    c = x.c; strip(c, m, a, avg, x.T); potli(c, m, x.T, a, glow); counter(c, m, a)
    if m < 119.5:
        calendar(c, m, a)
    ph = (m % 1) if m > 0 else 0
    dropcoin(c, ph * 1.4, a)


def b0(x):   # payoff first: the potli fills to 120 fast
    m = 120 * ease(clamp(.15 + x.f * 1.1))
    scene(x, m, glow=x.k(x.ws("potli"), .3))
    pill(x.c, "120 SIKKE", 330, 835, x.k(x.ws("120"), .1), GOLD, INK, 36, 16)


def b1(x):
    m = months(x, 0, 3.99, .25, 1)
    scene(x, m)
    pill(x.c, "MAA KA RULE", 540, 835, clamp(.4 + x.k(0, .1)), SAFF, INK, 34, 16)
    pill(x.c, "BHAAV UPAR HO YA NEECHE", 540, 905, x.k(x.ws("Bhaav"), .1), (0.12, 0.13, 0.18), WHITE, 26, 12, False)


def b2(x):
    scene(x, months(x, 4, 7.99))
    bubble(x.c, "ABHI SE KYA?", 260, 835, x.k(x.ws("Bua"), .1), WHITE, INK, 30)
    bubble(x.c, "1 GRAM SE KYA HOGA?", 640, 835, x.k(x.ws("Papa"), .1), WHITE, INK, 30)
    kh = x.k(x.ws("Sunar"), .1)
    if kh > 0:
        text(x.c, "HA HA HA", 500 + 6 * math.sin(x.T * 20), 930, 44, SAFF, kh, "anton")


def b3(x):
    m = months(x, 8, 55)
    scene(x, m)
    v = PR[int(m)]; hi = v > sum(PR[:int(m) + 1]) / (int(m) + 1)
    pill(x.c, "MEHNGA" if hi else "SASTA", 540, 835, clamp(.4 + x.k(0, .1)), DN if hi else UP, WHITE if hi else INK, 30, 14)
    pill(x.c, "PHIR BHI 1 GRAM", 540, 905, x.k(x.ws("rule"), .1), SAFF, INK, 28, 14)


def b4(x):
    m = months(x, 55, 92)
    scene(x, m, avg=x.k(x.ws("averaging"), .2))
    pill(x.c, "AVERAGING = THODA THODA, HAR MAHINE", 540, 835, x.k(x.ws("averaging"), .1), TEAL, INK, 28, 14)


def b5(x):
    m = months(x, 92, 120, 0, .45)
    scene(x, m, glow=x.k(x.ws("rishta"), .3))
    pill(x.c, "RISHTA PAKKA", 540, 835, x.k(x.ws("rishta"), .1), SAFF, INK, 36, 16)
    pill(x.c, "NA LOAN, NA ZAMEEN BECHI", 540, 905, x.k(x.ws("loan"), .1), GOLD, INK, 28, 14)


def rulecard(c, k1, k2):
    for i, (s, col, k) in enumerate((("CHHOTA + REGULAR, EK BADE DIN SE BEHTAR", TEAL, k1),
                                     ("PURANA BHAAV, KAL KA PROMISE NAHI", DN, k2))):
        if k <= 0: continue
        y = 900 + i * 120; dx = 60 * (1 - eout(k))
        rr(c, 110 + dx, y - 50, 800, 100, 20); c.set_source_rgba(*CARD, .97 * k); c.fill_preserve()
        c.set_source_rgba(*col, .8 * k); c.set_line_width(3); c.stroke()
        text(c, s, 510 + dx, y + 14, 38, col, k, "anton", maxw=740)


def b6(x):
    c = x.c; strip(c, 120, 1, 1, x.T)
    header(c, "RULE", clamp(.4 + x.k(0, .1)), x.T, SAFF, 830)
    rulecard(c, x.k(x.ws("chhota"), .12), x.k(x.ws("purana"), .12))


def b7(x):
    c = x.c; strip(c, 120, .5, 1, x.T); rulecard(c, 1, 1)
    from split_eps.kit import save_box
    save_box(c, x.k(x.ws("Save"), .1), 1170)


EP = {"voice": {"hi": "potli_hi"}, "cap": CAP, "icons": False, "tempo": {"hi": 1.1}, "gap": 0.22,
      "hook": {"hi": ["HAR MAHINE SIRF 1 GRAM", "10 SAAL BAAD 120 SIKKE"]},
      "foot": {"hi": "Example kahani aur bhaav. Sirf education ke liye, financial advice nahi."},
      "glow": {"hi": ((1.0, 0.56, 0.16), (0.62, 0.10, 0.16))}, "music": "m07_indian_fusion.mp3",
      "layout": ["gold"] * 8, "beats": [b0, b1, b2, b3, b4, b5, b6, b7], "alive": True}

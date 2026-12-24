"""XAU HINDI story: 12 lakh se 1,300 crore, hathiyaar risk management (remake of @tradinggaintg DgXX94Jxvk_,
45,769 shares / 90,053 likes, 2.79M views). Same order: the payoff number, the humble start, how he picked trades, the
real secret (cut losses fast), the famous 2005 broker error day, the result, then the rule for you.
Facts as widely reported: Takashi Kotegawa began in 2000 with about 1.6 million yen (about $13,600), bought shares far
below their 25 day average, cut losers fast; 8 Dec 2005 J-Com order error, about 2 billion yen in minutes; about
$153 million by 2008. Rupee figures are rough conversions at today's rate. Told as a risk plan, not as his own rules.
Viraj voice (story)."""
import math
from split import series, candles, text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import save_box, Y
from split_eps.hikit import SAFF, TEAL, CARD, header, save_end, phone

CAP = {"hi": [
 "Usne 12 lakh se 1,300 crore banaye. Hathiyaar tha risk management.",
 "Japan, saal 2000. Takashi Kotegawa ke paas sirf 16 lakh yen the.",
 "Woh aise share pakadta jo apne average se bahut neeche gir chuke hote. Average yaani normal bhaav.",
 "Asli raaz: trade galat, to turant bahar. Chhota loss lo, agle setup ka wait karo.",
 "2005 mein ek broker ki galti se panic hua. Usne shaant rehkar kharida, aur minuton mein 2 billion yen kamaye.",
 "Reports ke mutabik 2008 tak 153 million dollar. Par aisi kahani laakhon mein ek hai.",
 "Rule: trade se pehle stop loss, yaani automatic exit. Hit ho to band, kabhi aage mat khiskao.",
 "Save karo, aur us dost ko bhejo jo kabhi loss cut nahi karta."]}
VO = {"hi": [
 "उसने बारह लाख से तेरह सौ करोड़ बनाए। हथियार था risk management।",
 "जापान, साल दो हज़ार। ताकाशी कोटेगावा के पास सिर्फ़ सोलह लाख yen थे।",
 "वो ऐसे share पकड़ता जो अपने average से बहुत नीचे गिर चुके होते। Average यानी normal भाव।",
 "असली राज़: trade गलत, तो तुरंत बाहर। छोटा loss लो, अगले setup का wait करो।",
 "दो हज़ार पाँच में एक broker की गलती से panic हुआ। उसने शांत रहकर ख़रीदा, और मिनटों में दो billion yen कमाए।",
 "Reports के मुताबिक दो हज़ार आठ तक एक सौ तिरेपन million डॉलर। पर ऐसी कहानी लाखों में एक है।",
 "Rule: trade से पहले stop loss, यानी automatic exit। Hit हो तो बंद, कभी आगे मत खिसकाओ।",
 "Save करो, और उस दोस्त को भेजो जो कभी loss cut नहीं करता।"]}

R = (80, 700, 1000, 1240)
PURP = (0.62, 0.45, 1.0)


def counter(c, label, val, y, k, col=GOLD, size=110):
    if k <= 0: return
    text(c, val, 540, y, size, col, k, "anton", maxw=900)
    text(c, label, 540, y + 56, 28, MUTED, k, "bold")


def climb(c, f, k, T, r=(120, 760, 960, 1180)):
    """a rising account curve with small dips: the long climb"""
    if k <= 0: return
    pts = []
    for i in range(61):
        u = i / 60
        if u > f: break
        v = (math.exp(3.2 * u) - 1) / (math.exp(3.2) - 1) - 0.04 * math.sin(u * 40) * (1 - u)
        pts.append((r[0] + u * (r[2] - r[0]), r[3] - clamp(v) * (r[3] - r[1])))
    if len(pts) < 2: return
    c.set_source_rgba(*TEAL, k); c.set_line_width(7); c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    c.stroke()
    c.arc(*pts[-1], 12 + 3 * math.sin(T * 8), 0, 2 * math.pi); c.set_source_rgba(*GOLD, k); c.fill()


def b0(x):
    c = x.c; f = clamp(.25 + x.f * 1.1)
    climb(c, f, 1, x.T)
    v = 12 * (1300 * 100 / 12) ** clamp(x.k(x.ws("1,300"), .5)) if x.k(x.ws("1,300"), .5) > 0 else 12
    s = f"Rs {v:,.0f} LAKH" if v < 100 else f"Rs {v / 100:,.0f} CRORE"
    counter(c, "lagbhag, aaj ke rupaye mein", s, 640, 1)
    pill(c, "HATHIYAAR: RISK MANAGEMENT", 540, 1230, x.k(x.ws("hathiyaar"), .1), SAFF, INK, 34, 16)


def desk(c, k, T):
    if k <= 0: return
    c.save(); c.translate(540, 1000); s = eob(k); c.scale(s, s)
    rr(c, -300, 120, 600, 24, 8); c.set_source_rgba(.35, .25, .18, 1); c.fill()
    rr(c, -180, -120, 360, 220, 16); c.set_source_rgba(.1, .11, .16, 1); c.fill_preserve(); c.set_source_rgba(*TEAL, .8); c.set_line_width(4); c.stroke()
    for i in range(9):   # the screen shows a ticking chart
        h = 30 + 50 * (0.5 + 0.5 * math.sin(T * 2 + i * 1.3))
        c.rectangle(-150 + i * 33, 40 - h, 18, h); c.set_source_rgba(*(UP if i % 3 else DN), .9); c.fill()
    rr(c, -20, 100, 40, 22, 4); c.set_source_rgba(.2, .2, .25, 1); c.fill()
    c.restore()


def b1(x):
    c = x.c; header(c, "JAPAN, SAAL 2000", x.k(0, .1) * 0 + clamp(.5 + x.k(0, .1)), x.T)
    desk(c, clamp(.4 + x.k(0, .15)), x.T)
    ky = clamp(.15 + x.k(0, .25))
    counter(c, "16 lakh yen, lagbhag", f"${int(13600 * eout(ky)):,}", 690, 1)
    pill(c, "TAKASHI KOTEGAWA", 540, 1250, x.k(x.ws("Takashi"), .1), (0.12, 0.13, 0.18), WHITE, 30, 14, False)


AVG = lambda u: .62 + .06 * math.sin(u * 3)
PR = series([(0, .64), (.45, .6), (.7, .26), (.85, .34), (1, .55)], 24, 501, .015)


def b2(x):
    c = x.c; header(c, "WOH KAUNSA SHARE PAKADTA?", clamp(.5 + x.k(0, .1)), x.T)
    k = clamp(.25 + x.f * 1.2)
    candles(c, R, PR, k, 1, (0.0, 1.0))
    ka = x.k(x.ws("average"), .3)
    if ka > 0:
        c.set_source_rgba(*SAFF, .95); c.set_line_width(5); n = int(60 * ka)
        for i in range(n + 1):
            u = i / 60; px, py = R[0] + u * (R[2] - R[0]), Y(R, AVG(u))
            c.line_to(px, py) if i else c.move_to(px, py)
        c.stroke()
        pill(c, "AVERAGE = NORMAL BHAAV", 300, Y(R, .85), x.k(x.ws("matlab"), .1), SAFF, INK, 26, 12)
    kd = x.k(x.ws("neeche"), .2)
    if kd > 0:
        gx = R[0] + .72 * (R[2] - R[0])
        c.set_source_rgba(*WHITE, kd); c.set_line_width(4); c.move_to(gx, Y(R, AVG(.72))); c.line_to(gx, Y(R, AVG(.72)) + (Y(R, .3) - Y(R, AVG(.72))) * eout(kd)); c.stroke()
        pill(c, "BAHUT NEECHE", gx, Y(R, .2), kd, DN, WHITE, 28, 12)


def b3(x):
    c = x.c; header(c, "ASLI RAAZ", clamp(.5 + x.k(0, .1)), x.T)
    vals = [-1, 3, -1, -1, 4, -1, 2, -1, -1, 5, -1, 3]
    base = 1000; k = clamp(.2 + x.f * 1.3)
    for i, v in enumerate(vals):
        kk = clamp(k * len(vals) - i)
        if kk <= 0: continue
        h = 50 * abs(v) * eout(kk); xx = 140 + i * 68
        if v > 0: rr(c, xx, base - h, 44, h, 8); c.set_source_rgba(*UP, .95); c.fill()
        else: rr(c, xx, base, 44, h, 8); c.set_source_rgba(*DN, .95); c.fill()
    c.set_source_rgba(1, 1, 1, .4); c.set_line_width(2); c.move_to(120, base); c.line_to(960, base); c.stroke()
    text(c, "CHHOTE LOSS", 540, base + 120, 30, DN, x.k(x.ws("Chhota"), .1), "anton")
    pill(c, "GALAT? TURANT BAHAR", 540, 740, x.k(x.ws("turant"), .1), DN, WHITE, 38, 16)
    pill(c, "AGLE SETUP KA WAIT", 540, 1200, x.k(x.ws("wait"), .1), TEAL, INK, 32, 14)


def b4(x):
    c = x.c; header(c, "8 DECEMBER 2005", clamp(.5 + x.k(0, .1)), x.T)
    phone(c, 540, 690, clamp(.3 + x.k(0, .1)), x.T, "BROKER ERROR", "galat order, market mein panic")
    d = series([(0, .8), (.35, .78), (.5, .2), (.7, .3), (1, .7)], 20, 502, .015)
    kc = clamp(.2 + x.f * 1.3)
    candles(c, (100, 960, 980, 1250), d, kc, 1, (0.0, 1.0))
    kb = x.k(x.ws("kharida"), .1)
    pill(c, "SHAANT REHKAR BUY", 280, 1240, kb, TEAL, INK, 28, 12)
    ky = x.k(x.ws("kamaye"), .3)
    text(c, f"+ {2 * eout(ky):.1f} BILLION YEN", 540, 910, 54, GOLD, ky, "anton")


def b5(x):
    c = x.c; climb(c, 1, 1, x.T)
    ks = x.k(0, .3)
    counter(c, "reports ke mutabik, 2008", f"${153 * eout(clamp(.2 + ks)):.0f} MILLION", 640, 1)
    kl = x.k(x.ws("laakhon"), .1)
    pill(c, "LAAKHON MEIN EK", 540, 1230, kl, SAFF, INK, 38, 16)


def b6(x):
    c = x.c; header(c, "TUMHARA RULE", clamp(.5 + x.k(0, .1)), x.T)
    d = series([(0, .5), (.3, .58), (1, .3)], 18, 503, .014)
    candles(c, R, d, clamp(.4 + x.f * 1.2), 1, (0.0, 1.0))
    yb = Y(R, .52); c.set_source_rgba(*TEAL, .9); c.set_line_width(3); c.move_to(R[0], yb); c.line_to(R[2], yb); c.stroke()
    text(c, "ENTRY", R[2] - 60, yb - 12, 24, TEAL, 1, "bold")
    ks = x.k(x.ws("stop"), .15); ys = Y(R, .4)
    if ks > 0:
        c.set_source_rgba(*DN, ks); c.set_line_width(5); c.move_to(R[0], ys); c.line_to(R[0] + (R[2] - R[0]) * eout(ks), ys); c.stroke()
        text(c, "STOP LOSS", R[0] + 100, ys + 34, 26, DN, ks, "anton")
    km = x.k(x.ws("khiskao"), .15)
    if km > 0:
        sh = 20 * math.sin(x.T * 10); c.set_source_rgba(*DN, .5 * km); c.set_line_width(4); c.set_dash([8, 8])
        c.move_to(R[0], ys + 70 + sh); c.line_to(R[2], ys + 70 + sh); c.stroke(); c.set_dash([])
        pill(c, "NEECHE MAT KHISKAO", 540, ys + 150, km, DN, WHITE, 32, 14)
    pill(c, "HIT HUA = BAND", 540, 760, x.k(x.ws("Hit"), .1), SAFF, INK, 32, 14)


def b7(x):
    c = x.c
    pill(c, "PEHLE STOP LOSS, PHIR TRADE", 540, 680, clamp(.5 + x.k(0, .1)), SAFF, INK, 44, 20)
    save_end(c, x.k(x.ws("Save"), .1), 920)


EP = {"voice": {"hi": "bnf_hi"}, "cap": CAP, "icons": False, "tempo": {"hi": 1.14}, "gap": 0.2,
      "hook": {"hi": ["12 LAKH SE 1,300 CRORE", "HATHIYAAR: RISK MANAGEMENT"]},
      "foot": {"hi": "Figures as widely reported, rupees approx. Sirf education ke liye, financial advice nahi."},
      "glow": {"hi": ((1.0, 0.56, 0.16), (0.16, 0.78, 0.74))}, "music": "m07_indian_fusion.mp3",
      "layout": ["gold"] * 8, "beats": [b0, b1, b2, b3, b4, b5, b6, b7], "alive": True}

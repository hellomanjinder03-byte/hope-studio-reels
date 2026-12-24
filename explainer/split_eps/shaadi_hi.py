"""XAU HINDI money story: shaadi ka kharcha aur sona (remake of @geosukhwant Dg38fIwutAg, 21,650 shares / 26,812
likes, 469K views). Same key line: of all the wedding spending only the jewellery keeps value after the wedding.
Our gold angle: an example Rs 15 lakh wedding as money piles that burn to zero the next morning except the gold pile,
then the honest part (making charge and 3% GST are lost on resale, a wedding loan means years of EMI).
Fact checked 24 Dec 2026: World Gold Council report (Jan 2023): brides buy about half of India's gold jewellery.
Bunty voice (lesson)."""
import math
from split import series, candles, text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import save_box, Y
from split_eps.hikit import SAFF, TEAL, CARD, header, save_end, bar_gold, fmt

CAP = {"hi": [
 "Shaadi ka kharcha ek raat mein khatam. Sirf ek cheez agli subah bhi value rakhti hai.",
 "Example lo, 15 lakh ki shaadi. Tent, khaana, kapde, decoration, photo... agle din inki value lagbhag zero.",
 "Bachta hai sirf sona. World Gold Council ke hisaab se India ki lagbhag aadhi gold jewellery shaadi ke liye bikti hai.",
 "Gold ka bhaav upar neeche hota rehta hai, lekin woh raat bhar mein zero nahi hota.",
 "Par dhyaan do: jewellery par making charge aur 3 percent GST lagta hai. Bechte waqt yeh wapas nahi milta.",
 "Value ke liye coin ya bar, pehenne ke liye jewellery. Aur shaadi ka loan, matlab saalon tak EMI.",
 "Rule: kharch se pehle poochho, kya kal bhi iski value hogi?",
 "Save karo, aur us dost ko bhejo jiske ghar shaadi aane wali hai."]}
VO = {"hi": [
 "शादी का ख़र्चा एक रात में ख़त्म। सिर्फ़ एक चीज़ अगली सुबह भी value रखती है।",
 "Example लो, पंद्रह लाख की शादी। Tent, खाना, कपड़े, decoration, photo... अगले दिन इनकी value लगभग ज़ीरो।",
 "बचता है सिर्फ़ सोना। World Gold Council के हिसाब से India की लगभग आधी gold jewellery शादी के लिए बिकती है।",
 "Gold का भाव ऊपर नीचे होता रहता है, लेकिन वो रात भर में ज़ीरो नहीं होता।",
 "पर ध्यान दो: jewellery पर making charge और तीन percent GST लगता है। बेचते वक़्त ये वापस नहीं मिलता।",
 "Value के लिए coin या bar, पहनने के लिए jewellery। और शादी का loan, मतलब सालों तक EMI।",
 "Rule: ख़र्च से पहले पूछो, क्या कल भी इसकी value होगी?",
 "Save करो, और उस दोस्त को भेजो जिसके घर शादी आने वाली है।"]}

PILES = [("TENT", 2.0, (0.55, 0.45, 0.9)), ("KHAANA", 4.0, (0.95, 0.45, 0.3)), ("KAPDE", 2.5, (0.9, 0.35, 0.6)),
         ("DECOR", 1.5, (0.3, 0.7, 0.95)), ("PHOTO", 1.0, (0.6, 0.6, 0.65)), ("SONA", 4.0, GOLD)]
BASE = 1180


def piles(c, k, burn, T, only_gold=False):
    """six money bars (lakh); burn 0..1 shrinks every bar except SONA to zero with flames"""
    for i, (n, v, col) in enumerate(PILES):
        kk = clamp(k * 1.5 - i * .1)
        if kk <= 0: continue
        x = 130 + i * 145; g = n == "SONA"
        h = v * 85 * eout(kk) * (1 if g else (1 - eout(burn)))
        a = 1 if (g or not only_gold) else .3
        rr(c, x - 52, BASE - h, 104, max(4, h), 12); c.set_source_rgba(*col, .95 * a); c.fill()
        if g and h > 40:
            bar_gold(c, x, BASE - h + 30, .7, a)
        if 0 < burn < 1 and not g:   # flames on top of the shrinking bar
            for j in range(4):
                fy = BASE - h - 10 - 25 * abs(math.sin(T * 9 + j)); fx = x - 36 + j * 24
                c.arc(fx, fy, 12, 0, 2 * math.pi); c.set_source_rgba(1, .5 + .2 * math.sin(T * 7 + j), .1, .8); c.fill()
        text(c, n, x, BASE + 40, 26, WHITE, kk * a, "bold")
        val = v * (1 if g else (1 - eout(burn)))
        text(c, f"{val:.1f}L", x, BASE - h - 18, 30, col, kk * a, "anton")


def b0(x):
    c = x.c; f = clamp(.3 + x.f * 1.2)
    piles(c, 1, x.k(x.ws("khatam"), .35), x.T)
    pill(c, "AGLI SUBAH?", 540, 640, x.k(x.ws("subah"), .1), SAFF, INK, 40, 16)


def b1(x):
    c = x.c; header(c, "EXAMPLE: Rs 15 LAKH KI SHAADI", clamp(.5 + x.k(0, .1)), x.T)
    piles(c, clamp(.2 + x.k(x.ws("Tent"), .3)), x.k(x.ws("agle"), .3), x.T)
    tot = 15 - 11 * eout(x.k(x.ws("agle"), .3))
    text(c, f"Rs {tot:.0f} LAKH", 540, 680, 80, GOLD if tot < 14.5 else WHITE, 1, "anton")
    pill(c, "RESALE VALUE: ZERO", 540, 780, x.k(x.ws("zero"), .1), DN, WHITE, 32, 14)


def b2(x):
    c = x.c; header(c, "BACHTA HAI SIRF SONA", clamp(.5 + x.k(0, .1)), x.T)
    piles(c, 1, 1, x.T, only_gold=True)
    kw = x.k(x.ws("World"), .1)
    if kw > 0:   # a ring split in half: half of India's gold jewellery goes to weddings
        c.set_source_rgba(1, 1, 1, .15 * kw); c.arc(540, 760, 120, 0, 2 * math.pi); c.fill()
        ka = x.k(x.ws("aadhi"), .3)
        c.move_to(540, 760); c.arc(540, 760, 120, -math.pi / 2, -math.pi / 2 + math.pi * eout(ka)); c.close_path()
        c.set_source_rgba(*GOLD, .95); c.fill()
        text(c, "~50%", 540, 782, 60, WHITE, ka, "anton")
        text(c, "gold jewellery = shaadi (WGC)", 540, 925, 28, MUTED, kw, "bold")


def b3(x):
    c = x.c; header(c, "GOLD KA BHAAV", clamp(.5 + x.k(0, .1)), x.T)
    d = series([(0, .45), (.25, .62), (.45, .5), (.7, .72), (.85, .6), (1, .7)], 26, 701, .02)
    R = (100, 640, 980, 1200)
    candles(c, R, d, clamp(.2 + x.f * 1.3), 1, (0.0, 1.0))
    c.set_source_rgba(*DN, .7); c.set_line_width(3); c.set_dash([8, 8]); c.move_to(100, 1200); c.line_to(980, 1200); c.stroke(); c.set_dash([])
    text(c, "ZERO", 150, 1190, 24, DN, 1, "bold")
    pill(c, "UPAR NEECHE, PAR ZERO NAHI", 540, 1260, x.k(x.ws("zero"), .1), TEAL, INK, 30, 14)


def b4(x):
    c = x.c; header(c, "PAR DHYAAN DO", clamp(.5 + x.k(0, .1)), x.T)
    # a jewellery bill: gold value plus extras that come off on resale
    rr(c, 200, 640, 680, 470, 20); c.set_source_rgba(*CARD, .97); c.fill()
    rows = [("GOLD KI VALUE", "4,00,000", WHITE, 0), ("MAKING CHARGE", "+ extra", SAFF, x.k(x.ws("making"), .1)),
            ("GST 3%", "+ 12,000", SAFF, x.k(x.ws("GST"), .1))]
    for i, (a, b, col, k) in enumerate(rows):
        kk = 1 if i == 0 else k
        text(c, a, 240, 720 + i * 100, 36, col, kk, "anton", "l"); text(c, b, 840, 720 + i * 100, 36, col, kk, "anton", "r")
        kc = x.k(x.ws("wapas"), .15)
        if i > 0 and kc > 0:
            c.set_source_rgba(*DN, 1); c.set_line_width(6); c.move_to(230, 708 + i * 100); c.line_to(230 + 620 * eout(kc), 708 + i * 100); c.stroke()
    pill(c, "BECHTE WAQT WAPAS NAHI", 540, 1040, x.k(x.ws("wapas"), .1), DN, WHITE, 32, 14)


def b5(x):
    c = x.c; header(c, "SAMAJHDAARI", clamp(.5 + x.k(0, .1)), x.T)
    kv = clamp(.4 + x.k(0, .1)); kj = x.k(x.ws("pehenne"), .1)
    if kv > 0:
        bar_gold(c, 330, 760, 1.4 * eob(kv)); c.arc(330, 860, 46 * eob(kv), 0, 2 * math.pi); c.set_source_rgba(*GOLD, 1); c.fill()
        pill(c, "VALUE: COIN / BAR", 330, 960, kv, GOLD, INK, 28, 12)
    if kj > 0:
        c.set_source_rgba(*GOLD, 1); c.set_line_width(12); c.arc(750, 800, 70 * eob(kj), 0, 2 * math.pi); c.stroke()
        c.arc(750, 728, 16 * eob(kj), 0, 2 * math.pi); c.set_source_rgba(.9, .2, .3, 1); c.fill()
        pill(c, "PEHENNE KE LIYE: JEWELLERY", 750, 960, kj, SAFF, INK, 26, 12)
    ke = x.k(x.ws("loan"), .1)
    if ke > 0:
        for i in range(12):   # months of EMI ticking past
            kk = clamp((x.f - x.ws("loan")) * 14 - i * .5)
            rr(c, 150 + i * 66, 1080, 54, 60, 8); c.set_source_rgba(*(DN if kk > 0 else (0.25, 0.25, 0.3)), .9); c.fill()
        text(c, "EMI, EMI, EMI...", 540, 1200, 34, DN, ke, "anton")


def b6(x):
    c = x.c; piles(c, 1, 1, x.T, only_gold=False)
    q = clamp(.4 + x.k(0, .1)); s = eob(q) * (1 + .03 * math.sin(x.T * 4))
    c.save(); c.translate(540, 650); c.scale(s, s)
    rr(c, -400, -90, 800, 180, 24); c.set_source_rgba(.06, .06, .1, .96); c.fill_preserve(); c.set_source_rgba(*SAFF, 1); c.set_line_width(4); c.stroke()
    text(c, "KYA KAL BHI ISKI", 0, -12, 56, WHITE, 1, "anton"); text(c, "VALUE HOGI?", 0, 60, 56, GOLD, 1, "anton")
    c.restore()


def b7(x):
    c = x.c; piles(c, 1, 1, x.T)
    save_end(c, clamp(.3 + x.k(x.ws("Save"), .1)), 680, "KYA KAL BHI ISKI VALUE HOGI?", clamp(.3 + x.k(0, .1)))


EP = {"voice": {"hi": "shaadi_hi"}, "cap": CAP, "icons": False, "tempo": {"hi": 1.06}, "gap": 0.22,
      "hook": {"hi": ["SHAADI KA SAB KHARCHA ZERO", "SIRF EK CHEEZ BACHTI HAI"]},
      "foot": {"hi": "Example numbers. WGC report 2023. Sirf education ke liye, financial advice nahi."},
      "glow": {"hi": ((1.0, 0.56, 0.16), (0.9, 0.3, 0.5))}, "music": "m05_ambient_piano.mp3",
      "layout": ["gold"] * 8, "beats": [b0, b1, b2, b3, b4, b5, b6, b7], "alive": True}

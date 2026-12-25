"""XAU HINDI legend: Warren Buffett ke 5 rule (remake of @tradewith_gopal Dgbk9MHo0Dy, 20,024 shares / 73,658 likes,
1.1M views). Same structure as the original: first share at 11, he is gone, 5 lines most traders never get, each quote
then 'matlab ...' in plain Hindi, then 'kaunsi line?' comment ask. Ours: no face (a memorial card with a candle), each
rule acted out for a gold trader (shield on the capital, a crowd rushing to buy while one waits, coins flowing from the
impatient jar to the patient jar, a risk gauge, a price vs value seesaw), a rules recap save card (LEARNINGS 25 Dec).
Facts checked 25 Dec 2026: Buffett died at 96, Berkshire announced it on 1 Dec 2026 (born 30 Aug 1930); bought his first
share at 11; all 5 quotes are his well known lines. Viraj voice (legend)."""
import math
from split import series, candles, text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import save_box, Y, badge
from split_eps.hikit import SAFF, TEAL, CARD, PAPER, header, save_end, row, bar_gold

CAP = {"hi": [
 "11 saal ki umar mein pehla share. Warren Buffett ab nahi rahe, par 5 rule chhod gaye.",
 "Ek: never lose money. Pehle capital, yaani trading ka paisa, bachao.",
 "Do: jab sab greedy, yaani lalchi hon, tab daro. Jab sab dare hue hon, tab mauka dhoondho.",
 "Teen: market jaldi waalon ka paisa sabr waalon ki jeb mein daalta hai. Har candle par trade mat karo.",
 "Chaar: risk tab hai jab pata hi nahi tum kya kar rahe ho. Market risky nahi, bina samjhe trade risky hai.",
 "Paanch: price woh jo dete ho, value woh jo asal mein milta hai. Gira gold hamesha sasta nahi.",
 "Ek rule apni screen par chipka do.",
 "Kaunsi line sabse achhi lagi? Comment karo. Save karo, aur us dost ko bhejo jo jaldi mein trade karta hai."]}
VO = {"hi": [
 "ग्यारह साल की उम्र में पहला share। Warren Buffett अब नहीं रहे, पर पाँच rule छोड़ गए।",
 "एक: never lose money। पहले capital, यानी trading का पैसा, बचाओ।",
 "दो: जब सब greedy, यानी लालची हों, तब डरो। जब सब डरे हुए हों, तब मौका ढूंढो।",
 "तीन: market जल्दी वालों का पैसा सब्र वालों की जेब में डालता है। हर candle पर trade मत करो।",
 "चार: risk तब है जब पता ही नहीं तुम क्या कर रहे हो। Market risky नहीं, बिना समझे trade risky है।",
 "पाँच: price वो जो देते हो, value वो जो असल में मिलता है। गिरा gold हमेशा सस्ता नहीं।",
 "एक rule अपनी screen पर चिपका दो।",
 "कौन सी line सबसे अच्छी लगी? Comment करो। Save करो, और उस दोस्त को भेजो जो जल्दी में trade करता है।"]}

QUOTES = [None,
          ("Rule No. 1: Never lose money.", "Rule No. 2: Never forget rule No. 1."),
          ("Be fearful when others are greedy,", "and greedy when others are fearful."),
          ("The stock market is a device for transferring", "money from the impatient to the patient."),
          ("Risk comes from not knowing", "what you're doing."),
          ("Price is what you pay.", "Value is what you get.")]


def quote(c, i, k):
    """the English quote on a paper card with the rule number"""
    if k <= 0 or not QUOTES[i]: return
    dy = 60 * (1 - eout(k))
    c.save(); c.translate(0, dy)
    rr(c, 90, 520, 900, 150, 18); c.set_source_rgba(*PAPER, .97 * k); c.fill()
    c.arc(150, 595, 40, 0, 2 * math.pi); c.set_source_rgba(*INK, k); c.fill()
    text(c, str(i), 150, 614, 52, GOLD, k, "anton")
    for j, ln in enumerate(QUOTES[i]):
        text(c, ln, 215, 585 + j * 44, 34, INK, clamp(k * 2 - j * .5), "bold", "l", maxw=750)
    c.restore()
    dots(c, i, k)


def dots(c, n, k):
    for j in range(5):
        on = j < n; x = 380 + j * 80
        c.arc(x, 1235, 18, 0, 2 * math.pi); c.set_source_rgba(*(SAFF if on else (0.25, 0.26, 0.3)), k); c.fill()
        text(c, str(j + 1), x, 1245, 24, INK if on else WHITE, k, "anton")


def person(c, x, y, s, col, a=1.0, arm=0.0, walk=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(*col, a); c.set_line_width(9); c.set_line_cap(1)
    c.arc(0, -86, 20, 0, 2 * math.pi); c.fill()
    c.move_to(0, -64); c.line_to(0, -10); c.stroke()
    c.move_to(0, -10); c.line_to(-16 + 10 * math.sin(walk), 34); c.stroke()
    c.move_to(0, -10); c.line_to(16 - 10 * math.sin(walk), 34); c.stroke()
    c.move_to(0, -50); c.line_to(-26, -24 - 30 * arm); c.stroke()
    c.move_to(0, -50); c.line_to(26, -24 - 30 * arm); c.stroke()
    c.restore()


def flame(c, x, y, T, k):
    fl = 1 + .1 * math.sin(T * 9) + .05 * math.sin(T * 23)
    c.save(); c.translate(x, y); c.scale(k, k * fl)
    c.move_to(0, -60); c.curve_to(26, -26, 22, 6, 0, 10); c.curve_to(-22, 6, -26, -26, 0, -60)
    c.set_source_rgba(1, .72, .2, .95); c.fill()
    c.move_to(0, -34); c.curve_to(10, -16, 8, 2, 0, 6); c.curve_to(-8, 2, -10, -16, 0, -34); c.set_source_rgba(1, .95, .7, 1); c.fill()
    c.restore()
    rr(c, x - 22, y + 14, 44, 120, 8); c.set_source_rgba(.95, .92, .84, k); c.fill()


def b0(x):
    c = x.c; T = x.T; ka = clamp(.5 + x.k(0, .12))
    # memorial card with a candle, a counter to 11 and five rule cards fanning out
    rr(c, 170, 470, 740, 330, 26); c.set_source_rgba(.06, .06, .09, .97 * ka); c.fill_preserve(); c.set_source_rgba(*GOLD, .6 * ka); c.set_line_width(3); c.stroke()
    flame(c, 300, 620, T, ka)
    text(c, "WARREN BUFFETT", 380, 590, 52, WHITE, ka, "anton", "l", maxw=500)
    text(c, "1930 to 2026", 380, 650, 40, GOLD, ka, "anton", "l")
    n = int(clamp(.3 + x.f * 2.5) * 11)
    text(c, f"{n} SAAL: PEHLA SHARE", 380, 720, 34, SAFF, clamp(x.f * 4), "anton", "l", maxw=500)
    kc = clamp(.15 + x.f * 1.6)
    for i in range(5):
        k = clamp(kc * 2 - i * .2)
        if k <= 0: continue
        ang = (i - 2) * .16 * eout(k); xx = 540 + (i - 2) * 150 * eout(k); yy = 1020 + abs(i - 2) * 18
        c.save(); c.translate(xx, yy); c.rotate(ang)
        rr(c, -62, -90, 124, 180, 16); c.set_source_rgba(*PAPER, k); c.fill()
        text(c, str(i + 1), 0, 30, 96, INK, k, "anton"); c.restore()
    pill(c, "5 RULE", 540, 1200, kc, SAFF, INK, 36, 18)


def b1(x):
    c = x.c; T = x.T; quote(c, 1, clamp(.5 + x.k(0, .1)))
    kc = x.k(x.ws("capital"), .2)
    for j in range(7):   # the coin stack = capital
        bar_gold(c, 540, 1080 - j * 34, 1.3)
    text(c, "CAPITAL", 540, 1170, 36, GOLD, 1, "anton")
    # a red drain arrow tries to take the coins; the shield blocks it after "never"
    ks = x.k(x.ws("never"), .2)
    sh = clamp(ks)
    t = (T * 1.4) % 1
    ax = 900 - 260 * t
    c.set_source_rgba(*DN, .9); c.set_line_width(10); c.move_to(ax + 80, 860); c.line_to(ax, 860); c.stroke()
    c.move_to(ax + 24, 836); c.line_to(ax, 860); c.line_to(ax + 24, 884); c.stroke()
    text(c, "LOSS", ax + 50, 830, 26, DN, 1, "anton")
    if sh > 0:
        c.save(); c.translate(700, 940); c.scale(eob(sh), eob(sh))
        c.move_to(0, -120); c.line_to(80, -90); c.line_to(70, 30); c.line_to(0, 100); c.line_to(-70, 30); c.line_to(-80, -90); c.close_path()
        c.set_source_rgba(*TEAL, .9); c.fill(); text(c, "1", 0, 20, 90, INK, 1, "anton"); c.restore()
    pill(c, "PEHLE BACHAO, PROFIT BAAD MEIN", 540, 760, kc, TEAL, INK, 30, 14)


def b2(x):
    c = x.c; T = x.T; quote(c, 2, clamp(.5 + x.k(0, .1)))
    sw = x.ws("Jab", 1)
    greedy = x.f < sw
    # gold price line: spikes while the crowd buys, then drops when they panic
    d = series([(0, .3), (.6, .85), (1, .8)] if greedy else [(0, .8), (.6, .25), (1, .3)], 16, 71 if greedy else 72, .015)
    rev = clamp(.3 + (x.f / sw if greedy else (x.f - sw) / (1 - sw)) * 1.2)
    candles(c, (120, 720, 960, 960), d, rev, .9)
    col = UP if greedy else DN; run = 1 if greedy else -1
    for i in range(6):   # the crowd runs to BUY (or away in fear)
        px = 200 + i * 70 + run * 180 * ((T * .7 + i * .13) % 1)
        person(c, px, 1150, .8, col, .9, .8, T * 10 + i)
    pill(c, "SAB BUY" if greedy else "SAB DARE", 330, 1010, 1, col, INK if greedy else WHITE, 30, 14)
    person(c, 820, 1150, .95, TEAL, 1, 0 if greedy else .9, 0)
    pill(c, "RUKO" if greedy else "MAUKA", 820, 1010, clamp(.6 + x.k(x.ws("daro") if greedy else x.ws("mauka"), .1)), TEAL, INK, 34, 16)


def jar(c, x, y, fill, label, col):
    c.set_source_rgba(1, 1, 1, .8); c.set_line_width(5)
    c.move_to(x - 90, y - 180); c.line_to(x - 90, y); c.line_to(x + 90, y); c.line_to(x + 90, y - 180); c.stroke()
    h = 170 * fill
    c.rectangle(x - 84, y - h, 168, h); c.set_source_rgba(*GOLD, .85); c.fill()
    pill(c, label, x, y + 50, 1, col, INK if col != DN else WHITE, 28, 14)


def b3(x):
    c = x.c; T = x.T; quote(c, 3, clamp(.5 + x.k(0, .1)))
    m = eout(clamp(.15 + x.f * 1.1))
    jar(c, 300, 1110, .85 - .7 * m, "JALDI", DN); jar(c, 780, 1110, .15 + .7 * m, "SABR", TEAL)
    for j in range(5):   # coins arc from the impatient jar to the patient one
        u = (T * .9 + j * .2) % 1
        px = 300 + 480 * u; py = 900 - 220 * math.sin(math.pi * u)
        c.arc(px, py, 18, 0, 2 * math.pi); c.set_source_rgba(*GOLD, 1); c.fill()
    pill(c, "HAR CANDLE PAR TRADE NAHI", 540, 760, x.k(x.ws("Har"), .1), SAFF, INK, 30, 14)


def b4(x):
    c = x.c; T = x.T; quote(c, 4, clamp(.5 + x.k(0, .1)))
    sw = x.ws("Market")
    calm = x.k(sw, .4)
    cx0, cy0 = 540, 1080
    for j in range(30):   # the gauge arc, teal to red
        a0 = math.pi + j * math.pi / 30
        u = j / 29; col = (TEAL[0] + (DN[0] - TEAL[0]) * u, TEAL[1] + (DN[1] - TEAL[1]) * u, TEAL[2] + (DN[2] - TEAL[2]) * u)
        c.set_source_rgba(*col, .95); c.set_line_width(36); c.arc(cx0, cy0, 220, a0, a0 + math.pi / 30 + .01); c.stroke()
    v = .9 + .04 * math.sin(T * 9) - .7 * eout(calm)
    a = math.pi + v * math.pi
    c.set_source_rgba(*WHITE, 1); c.set_line_width(10); c.set_line_cap(1)
    c.move_to(cx0, cy0); c.line_to(cx0 + 190 * math.cos(a), cy0 + 190 * math.sin(a)); c.stroke()
    c.arc(cx0, cy0, 18, 0, 2 * math.pi); c.fill()
    text(c, "RISK", cx0, cy0 + 70, 40, WHITE, 1, "anton")
    if calm <= 0: pill(c, "BINA SAMJHE = RISKY", 540, 760, clamp(.4 + x.f * 3), DN, WHITE, 30, 14)
    else: pill(c, "SAMJHO, PHIR TRADE", 540, 760, calm, TEAL, INK, 30, 14)


def b5(x):
    c = x.c; T = x.T; quote(c, 5, clamp(.5 + x.k(0, .1)))
    tilt = (.18 * eout(x.k(x.ws("value"), .3)) - .1) + .02 * math.sin(T * 2)
    c.save(); c.translate(540, 1020); c.rotate(tilt)
    rr(c, -340, -10, 680, 20, 8); c.set_source_rgba(*WHITE, .9); c.fill()
    pill(c, "PRICE", -250, -40, 1, DN, WHITE, 32, 14); pill(c, "VALUE", 250, -40, 1, TEAL, INK, 32, 14)
    c.restore()
    c.move_to(540, 1030); c.line_to(500, 1110); c.line_to(580, 1110); c.close_path(); c.set_source_rgba(*GOLD, 1); c.fill()
    pill(c, "GIRA HUA GOLD, SASTA NAHI", 540, 1170, x.k(x.ws("Gira"), .1), SAFF, INK, 30, 14)
    kd = x.k(x.ws("Gira"), .4)
    if kd > 0:
        d = series([(0, .8), (1, .3)], 10, 75, .015); candles(c, (140, 720, 520, 920), d, kd, .9)


def b6(x):
    c = x.c; ka = clamp(.4 + x.k(0, .12))
    header(c, "BUFFETT KE 5 RULE", ka, x.T, SAFF, 480)
    rules = ["Paisa mat gawao", "Lalach mein ruko", "Sabr waala jeetta hai", "Samjho, phir trade", "Price aur value alag"]
    for i, s in enumerate(rules):
        row(c, i, s, None, clamp(ka * 1.8 - i * .18), clamp(ka * 1.5 - i * .15 - .3), 600, 118)
    pill(c, "SCREEN PAR CHIPKA DO", 540, 1215, x.k(x.ws("chipka"), .1), TEAL, INK, 30, 14)


def b7(x):
    c = x.c
    pill(c, "KAUNSI LINE? COMMENT KARO", 540, 680, clamp(.5 + x.k(0, .1)), SAFF, INK, 40, 18)
    flame(c, 540, 1040, x.T, 1)
    save_end(c, x.k(x.ws("Save"), .1), 880)


EP = {"voice": {"hi": "buffett_hi"}, "cap": CAP, "icons": False, "tempo": {"hi": 1.12}, "gap": 0.22,
      "hook": {"hi": ["WARREN BUFFETT KE 5 RULE", "JO ZYAADATAR TRADERS BHOOL JAATE"]},
      "foot": {"hi": "Buffett ke famous quotes. Sirf education ke liye, financial advice nahi."},
      "glow": {"hi": ((1.0, 0.56, 0.16), (0.16, 0.78, 0.74))}, "music": "m05_ambient_piano.mp3",
      "layout": ["gold"] * 8, "beats": [b0, b1, b2, b3, b4, b5, b6, b7], "alive": True}

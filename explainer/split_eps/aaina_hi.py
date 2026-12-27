"""XAU HINDI: trading ek aaina hai (remake of @psychologytrading DYaGCSEzbZq, 7,848 shares / 30,052 likes, 352K views,
Hindi voice over, 61 s). Same structure: same setup and same money, one earns and one blows the account, why? trading
is a mirror of who you are: the impatient one forces entries, the greedy one never books profit, the emotional one
revenge trades after one loss; the problem is not a new indicator, it is not following rules; a profitable trader is
usually boring. Ours: a gold framed mirror with a live gold chart inside, the reflection acts out each mistake on the
chart, three fixes on a rule card (entry only at the setup, book at the target, stop after 2 losses a day).
Different from the English greed vs discipline desk reel (26 Dec): three personality types and a mirror.
Example chart, not live data. Viraj voice (story)."""
import math
from split import series, candles, text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.hikit import SAFF, TEAL, CARD, header

CAP = {"hi": [
 "Same setup, same paisa. Ek trader kamaata hai, doosra account uda deta hai. Kyun?",
 "Kyunki trading ek aaina hai. Tum jaise ho, chart pe wahi dikhta hai.",
 "Jaldbaaz insaan setup, yaani apna plan wala pattern, banne se pehle hi entry le leta hai. Ise forced entry kehte hain.",
 "Laalchi insaan profit book nahi karta, yaani trade band karke munafa pakka nahi karta. Aur dekhte dekhte green trade red ho jaata hai.",
 "Emotional insaan ek loss ke baad gusse mein ek aur trade leta hai. Ise revenge trade kehte hain.",
 "Problem naya indicator nahi hai. Problem hai apne rules na maanna.",
 "Teen rule: entry sirf setup pe. Target pe profit book. Do loss ke baad, us din trading band.",
 "Profitable trader aksar boring hota hai. Save karo, aur us dost ko bhejo jo har loss ke baad ek aur trade leta hai."]}

MX, MY, MW, MH = 540, 890, 340, 280      # mirror centre and half sizes
CR = (250, 700, 830, 1060)               # chart inside the mirror
LO_, HI_ = 0.1, 0.95
BLUE = (0.55, 0.75, 1.0)


def mirror(c, k, T, tint=None):
    if k <= 0: return
    s = eob(k)
    c.save(); c.translate(MX, MY); c.scale(s, s)
    c.save(); c.scale(1, MH / MW); c.arc(0, 0, MW, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(.06, .08, .12, .96); c.fill_preserve()
    c.set_source_rgba(*GOLD, 1); c.set_line_width(16); c.stroke()
    if tint:
        c.save(); c.scale(1, MH / MW); c.arc(0, 0, MW - 10, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(*tint, .12 + .05 * math.sin(T * 6)); c.fill()
    # a glint sweeping across the glass
    gx = -MW + ((T * 260) % (2 * MW + 200))
    c.save(); c.scale(1, MH / MW); c.arc(0, 0, MW - 12, 0, 2 * math.pi); c.restore(); c.clip()
    c.set_source_rgba(1, 1, 1, .06); c.move_to(gx, -MH); c.line_to(gx + 60, -MH); c.line_to(gx - 40, MH); c.line_to(gx - 100, MH); c.fill()
    c.reset_clip(); c.restore()
    # stand
    c.set_source_rgba(*GOLD, .8 * k); c.set_line_width(10); c.move_to(MX - 120, MY + MH + 50); c.line_to(MX, MY + MH - 6); c.line_to(MX + 120, MY + MH + 50); c.stroke()


def mchart(c, data, upto, a=1.0):
    candles(c, CR, data, clamp(upto / len(data)), a, (LO_, HI_))


def yv(v): return CR[3] - (v - LO_) / (HI_ - LO_) * (CR[3] - CR[1])
def xi(i, n): return CR[0] + (i + .5) * (CR[2] - CR[0]) / n


def person(c, x, y, col, s=1.0, a=1.0, arms=0.0, T=0, shake=0.0):
    if a <= 0: return
    c.save(); c.translate(x + 4 * math.sin(T * 40) * shake, y); c.scale(s, s)
    c.set_source_rgba(*col, a); c.set_line_width(7); c.set_line_cap(1)
    c.arc(0, -80, 14, 0, 2 * math.pi); c.fill()
    c.move_to(0, -64); c.line_to(0, -28); c.stroke()
    c.move_to(0, -28); c.line_to(-13, 0); c.move_to(0, -28); c.line_to(13, 0); c.stroke()
    ay = -40 - 44 * arms
    c.move_to(0, -56); c.line_to(-20, ay); c.move_to(0, -56); c.line_to(20, ay); c.stroke()
    c.restore()


def trader(c, T, a=1.0, arms=0.0, shake=0.0):
    """the trader standing in front of the mirror, bottom left"""
    person(c, 150, 1255, WHITE, 1.5, a, arms, T, shake)


D_IMP = series([(0, .75), (.5, .55), (.75, .45), (1, .62)], 24, 31, .015)
D_GRD = series([(0, .35), (.45, .72), (.7, .72), (1, .3)], 24, 32, .015)
D_EMO = series([(0, .6), (.35, .42), (.5, .5), (.75, .38), (1, .3)], 24, 33, .015)


def zonebox(c, v0, v1, k, label, col=TEAL):
    if k <= 0: return
    c.rectangle(CR[0], yv(v1), (CR[2] - CR[0]) * eout(k), yv(v0) - yv(v1)); c.set_source_rgba(*col, .18); c.fill()
    c.rectangle(CR[0], yv(v1), (CR[2] - CR[0]) * eout(k), yv(v0) - yv(v1)); c.set_source_rgba(*col, .9 * k); c.set_line_width(3); c.stroke()
    text(c, label, CR[0] + 12, yv(v0) - 12, 24, col, k, "bold", "l")


def entry(c, i, n, v, k, s, col):
    if k <= 0: return
    x = xi(i, n); y = yv(v)
    c.set_source_rgba(*col, k); c.arc(x, y, 12 * eob(k), 0, 2 * math.pi); c.fill()
    pill(c, s, x, y - 44, k, col, WHITE if col == DN else INK, 24, 10)


def b0(x):   # payoff first: two mirrors of the same chart, two different accounts
    c = x.c; f = clamp(.2 + x.f * 1.3)
    d = series([(0, .3), (.5, .6), (1, .5)], 18, 30, .015)
    for j, (cx0, col, lab) in enumerate(((300, UP, "KAMAAYA"), (740, DN, "ACCOUNT UDA"))):
        rr(c, cx0 - 190, 620, 380, 420, 30); c.set_source_rgba(.06, .08, .12, .95); c.fill_preserve()
        c.set_source_rgba(*GOLD, .9); c.set_line_width(8); c.stroke()
        candles(c, (cx0 - 165, 660, cx0 + 165, 900), d, f, 1, (0.1, 0.9))
        bal = 100 + (60 if j == 0 else -100) * ease(clamp(x.f * 1.6))
        rr(c, cx0 - 160, 950, 320 * bal / 160, 40, 12); c.set_source_rgba(*col, .95); c.fill()
        text(c, lab, cx0, 1020, 30, col, clamp(x.f * 3), "anton")
    pill(c, "SAME SETUP, SAME PAISA", 540, 1110, clamp(.4 + x.k(0, .1)), (0.12, 0.13, 0.18), WHITE, 28, 14, False)
    pill(c, "KYUN?", 540, 1190, x.k(x.ws("Kyun"), .1), SAFF, INK, 40, 18)


def b1(x):
    c = x.c; km = clamp(.3 + x.k(0, .2))
    mirror(c, km, x.T); mchart(c, D_IMP, 24 * clamp(x.f * 1.5), .9)
    trader(c, x.T)
    person(c, 700, 1110, BLUE, 1.0, .6 * km, 0, x.T)
    header(c, "TRADING = AAINA", x.k(x.ws("aaina"), .1), x.T, SAFF, 560)


def b2(x):
    c = x.c; mirror(c, 1, x.T, SAFF)
    up = 6 + 18 * ease(clamp(x.f * 1.1))
    zonebox(c, .42, .5, x.k(x.ws("setup"), .2), "SETUP ZONE")
    mchart(c, D_IMP, up)
    ke = x.k(x.ws("entry"), .1)
    entry(c, 7, 24, .66, ke, "BUY (JALDI)", DN)
    trader(c, x.T, arms=.6 * ke)
    header(c, "JALDBAAZ", clamp(.4 + x.k(0, .1)), x.T, SAFF, 560)
    pill(c, "FORCED ENTRY", 540, 1118, x.k(x.ws("forced"), .1), DN, WHITE, 30, 14)


def b3(x):
    c = x.c; mirror(c, 1, x.T, GOLD)
    up = 4 + 20 * ease(clamp(x.f * 1.15))
    mchart(c, D_GRD, up)
    entry(c, 3, 24, .42, clamp(.3 + x.k(0, .1)), "BUY", UP)
    i = int(min(23, up)); v = D_GRD[i][3]; pnl = (v - .42) * 1000
    col = UP if pnl >= 0 else DN
    rr(c, 640, 980, 170, 60, 14); c.set_source_rgba(*col, .95); c.fill()
    text(c, ("+" if pnl >= 0 else "") + f"{abs(int(pnl))}" + (" PROFIT" if pnl >= 0 else " LOSS"), 725, 1022, 26, WHITE if col == DN else INK, 1, "anton")
    trader(c, x.T, arms=.5 if pnl > 0 else 0)
    header(c, "LAALCHI", clamp(.4 + x.k(0, .1)), x.T, GOLD, 560)
    pill(c, "PROFIT BOOK NAHI KIYA", 540, 1118, x.k(x.ws("book"), .1), (0.12, 0.13, 0.18), WHITE, 28, 14, False)


def b4(x):
    c = x.c; kr = x.k(x.ws("revenge"), .1); ka = x.k(x.ws("gusse"), .1)
    mirror(c, 1, x.T, DN if ka > 0 else None)
    mchart(c, D_EMO, 6 + 18 * ease(clamp(x.f * 1.2)))
    entry(c, 6, 24, .5, x.k(x.ws("loss"), .1), "LOSS", DN)
    entry(c, 15, 24, .45, x.k(x.ws("aur"), .1), "EK AUR TRADE", DN)
    slam = abs(math.sin(x.T * 7)) * ka
    trader(c, x.T, arms=slam, shake=ka)
    header(c, "EMOTIONAL", clamp(.4 + x.k(0, .1)), x.T, DN, 560)
    pill(c, "REVENGE TRADE", 540, 1118, kr, DN, WHITE, 32, 14)


def b5(x):
    c = x.c; mirror(c, .9 + .1 * x.f, x.T)
    for j, s in enumerate(("NAYA INDICATOR", "NAYI STRATEGY", "NAYA MENTOR")):
        kk = clamp(.4 + x.f * 3 - j * .3); y = 760 + j * 100 + 6 * math.sin(x.T * 3 + j)
        pill(c, s, 540, y, kk, (0.2, 0.21, 0.27), WHITE, 32, 16, False)
        kx = x.k(x.ws("indicator"), .15)
        if kx > 0:   # crossed out
            c.set_source_rgba(*DN, kx); c.set_line_width(6); c.move_to(370, y - 14); c.line_to(370 + 340 * eout(kx), y - 4); c.stroke()
    pill(c, "ASLI PROBLEM: RULES NA MAANNA", 540, 1100, x.k(x.ws("rules"), .1), SAFF, INK, 32, 16)
    trader(c, x.T)


RULES = [("1", "ENTRY SIRF SETUP PE", TEAL), ("2", "TARGET PE PROFIT BOOK", GOLD), ("3", "2 LOSS? AAJ TRADING BAND", DN)]


def rulecard(c, ks):
    for i, (n, s, col) in enumerate(RULES):
        k = clamp(ks[i])
        if k <= 0: continue
        y = 720 + i * 125; dx = 60 * (1 - eout(k))
        rr(c, 110 + dx, y - 52, 800, 104, 20); c.set_source_rgba(*CARD, .97 * k); c.fill_preserve()
        c.set_source_rgba(*col, .8 * k); c.set_line_width(3); c.stroke()
        text(c, n, 170 + dx, y + 20, 56, GOLD, k, "anton")
        text(c, s, 230 + dx, y + 16, 44, col, k, "anton", "l", maxw=650)


def b6(x):
    c = x.c
    header(c, "TEEN RULE", clamp(.4 + x.k(0, .1)), x.T, SAFF, 580)
    rulecard(c, (x.k(x.ws("entry"), .12), x.k(x.ws("Target"), .12), x.k(x.ws("Do"), .12)))


def b7(x):
    c = x.c; header(c, "BORING = PROFITABLE", clamp(.4 + x.k(0, .1)), x.T, TEAL, 580)
    rulecard(c, (1, 1, 1))
    from split_eps.kit import save_box
    save_box(c, x.k(x.ws("Save"), .1), 1170)


EP = {"voice": {"hi": "aaina_hi"}, "cap": CAP, "icons": False, "tempo": {"hi": 1.12}, "gap": 0.22,
      "hook": {"hi": ["SAME SETUP, SAME PAISA", "EK KAMAATA, EK ACCOUNT UDAATA"]},
      "foot": {"hi": "Example chart. Sirf education ke liye, financial advice nahi."},
      "glow": {"hi": ((1.0, 0.56, 0.16), (0.55, 0.75, 1.0))}, "music": "m01_tense_cinematic.mp3",
      "layout": ["gold"] * 8, "beats": [b0, b1, b2, b3, b4, b5, b6, b7], "alive": True}

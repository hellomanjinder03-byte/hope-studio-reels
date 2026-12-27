"""XAU HINDI money story: Didi ke kangan vs Bhabhi ke sikke (remake of @budgetedbittu DgM-T6XyVQM, 14,474 shares / 22K
likes, 2.0M views, Hindi voice over, 41 s). Same structure: the result first (same 5 lakh, one in profit, one in loss),
the two purchases on the same day, the why (making charge on bangles vs coins, 3% GST on the whole bill), the real gold
each one got, gold up 10%, the jeweller only weighs the gold, the rule (jewellery to wear, coins to save, buy back rate
on the bill). Ours: our own two characters as two money towers that split into GOLD, MAKING and GST slices.
Numbers recomputed 27 Dec 2026 (example rates: making 12% on bangles, about 3% premium on coins, GST 3% on the bill):
Didi gold = 5,00,000 / (1.12 x 1.03) = 4,33,426; Bhabhi = 5,00,000 / (1.03 x 1.03) = 4,71,298; after +10%: 4,76,769
(loss 23,231) and 5,18,428 (profit 18,428). Real making charges vary by jeweller and design. Bunty voice (lesson)."""
import math
from split import text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.hikit import SAFF, TEAL, CARD, header, fmt

CAP = {"hi": [
 "Dono ne 5 lakh ka sona liya. Saal baad, ek profit mein, doosri loss mein.",
 "Didi ne 5 lakh ke kangan liye, Bhabhi ne 5 lakh ke sikke. Same din, same bhaav.",
 "Kangan pe making charge, yaani banwai, 12 percent. Sikkon pe lagbhag 3. Upar se poore bill pe 3 percent GST.",
 "To Didi ke 5 lakh mein asli sona sirf 4,33,000 ka. Bhabhi ke paas 4,71,000 ka.",
 "Saal bhar mein gold 10 percent badha. Par badha sirf asli sona, making aur GST nahi.",
 "Bechne gaye, to sunar ne sirf wazan aur shuddhta dekhi. Didi 23,000 loss mein, Bhabhi 18,000 profit mein.",
 "Rule: pehenne ke liye jewellery, bachat ke liye sikke. Aur buy back ka rate bill pe likhwao.",
 "Save karo, aur us dost ko bhejo jo sona khareedne wala hai."]}

BASE, HPX = 1210, 440 / 500000      # tower base y and px per rupee (5 lakh = 440 px)
COLS = {"G": GOLD, "M": SAFF, "T": DN}
D = {"x": 300, "G": 433426, "M": 52011, "T": 14563, "name": "DIDI: KANGAN"}
B = {"x": 740, "G": 471298, "M": 14139, "T": 14563, "name": "BHABHI: SIKKE"}


def tower(c, p, k, split=1.0, grow=0.0, drop=0.0, T=0, show=1.0):
    """split 0 = one 5 lakh block, 1 = three slices; grow lifts gold 10%; drop throws making and GST off"""
    if k <= 0: return
    x = p["x"]; w = 220; y = BASE
    if split <= 0:
        h = 500000 * HPX * eout(k)
        rr(c, x - w / 2, y - h, w, h, 14); c.set_source_rgba(*GOLD, .9); c.fill()
        text(c, "Rs 5,00,000", x, y - h - 20, 36, WHITE, k, "anton")
        return
    gold = p["G"] * (1 + .10 * ease(grow))
    for key, v in (("G", gold), ("M", p["M"]), ("T", p["T"])):
        h = v * HPX; dy = 0; a = 1
        if key != "G" and drop > 0:
            dy = 420 * ease(drop); a = 1 - drop
        gap = 8 * split
        rr(c, x - w / 2 + (30 * drop if key != "G" else 0), y - h + dy, w, max(4, h), 10)
        c.set_source_rgba(*COLS[key], a * (1 if key == "G" or grow <= 0 else .45)); c.fill()
        if key == "G":
            text(c, fmt(v), x, y - h / 2 + 18, 46, INK, show, "anton")
            text(c, "ASLI SONA", x, y - h / 2 + 56, 24, INK, show, "bold")
        y -= h + gap
    if drop <= 0:
        text(c, "+ MAKING  + GST", x, y - 14, 26, SAFF, show * split, "bold")


def icon(c, p, k, T):
    if k <= 0: return
    x = p["x"]; y = 555
    if p is D:   # a bangle
        c.set_source_rgba(*GOLD, k); c.set_line_width(14); c.save(); c.translate(x, y); c.scale(1, .55 + .05 * math.sin(T * 3))
        c.arc(0, 0, 46 * eob(k), 0, 2 * math.pi); c.restore(); c.stroke()
    else:        # a stack of coins
        for i in range(3):
            c.save(); c.translate(x, y + 14 - i * 16); c.scale(1, .4)
            c.arc(0, 0, 44 * eob(k), 0, 2 * math.pi); c.set_source_rgba(1, .82 - i * .05, .3, k); c.fill(); c.restore()
    pill(c, p["name"], x, 640, k, (0.12, 0.13, 0.18), WHITE, 28, 14, False)


def both(x, k=1.0, split=1.0, grow=0.0, drop=0.0, show=1.0):
    for p in (D, B):
        icon(x.c, p, k, x.T); tower(x.c, p, k, split, grow, drop, x.T, show)


def result(c, k):
    if k <= 0: return
    pill(c, "23,000 LOSS", D["x"], 712, k, DN, WHITE, 34, 16)
    pill(c, "18,000 PROFIT", B["x"], 712, k, UP, INK, 34, 16)


def b0(x):
    both(x, 1, 1, 1, clamp(.2 + x.f * 1.5))
    result(x.c, x.k(x.ws("profit"), .1))


def b1(x):
    both(x, clamp(.3 + x.f * 2), 0)
    pill(x.c, "SAME DIN, SAME BHAAV", 540, 712, x.k(x.ws("Same"), .1), TEAL, INK, 30, 14)


def legend(c, k):
    for i, (s, col) in enumerate((("ASLI SONA", GOLD), ("MAKING (BANWAI)", SAFF), ("GST 3%", DN))):
        pill(c, s, 220 + i * 290 + (20 if i == 1 else 0), 712, clamp(k * 3 - i), col, INK if i < 2 else WHITE, 24, 12)


def b2(x):
    km = x.k(x.ws("making"), .3)
    both(x, 1, km if km > 0 else 0)
    if km > 0:
        pill(x.c, "12%", 455, 930, km, SAFF, INK, 28, 12)
        pill(x.c, "~3%", 590, 1000, x.k(x.ws("Sikkon"), .1), SAFF, INK, 28, 12)


def b3(x):
    both(x, 1, show=1)
    for p, kk in ((D, x.k(x.ws("Didi"), .1)), (B, x.k(x.ws("Bhabhi"), .1))):
        if kk > 0:   # a ring pulses around the gold slice value
            h = p["G"] * HPX; cy = BASE - h / 2
            c = x.c; c.set_source_rgba(*WHITE, kk * (.6 + .4 * math.sin(x.T * 6))); c.set_line_width(4)
            rr(c, p["x"] - 122, BASE - h - 2, 244, h + 4, 12); c.stroke()
    pill(x.c, "SIRF ITNA ASLI SONA", 540, 1258, x.k(x.ws("asli"), .1), GOLD, INK, 30, 14)


def b4(x):
    kg = x.k(x.ws("badha"), .4)
    both(x, 1, 1, kg)
    pill(x.c, "GOLD +10%", D["x"], 1258, kg, UP, INK, 32, 14)
    pill(x.c, "MAKING, GST: NAHI", B["x"], 1258, x.k(x.ws("making"), .1), (0.12, 0.13, 0.18), WHITE, 26, 12, False)


def scale(c, k, T):
    """the jeweller's balance above the towers"""
    if k <= 0: return
    tilt = .06 * math.sin(T * 2)
    c.save(); c.translate(540, 570); c.scale(eob(k), eob(k))
    c.set_source_rgba(*WHITE, .9); c.set_line_width(6)
    c.move_to(0, -40); c.line_to(0, 60); c.stroke()
    c.save(); c.rotate(tilt); c.move_to(-120, -40); c.line_to(120, -40); c.stroke()
    for sx in (-120, 120):
        c.move_to(sx, -40); c.line_to(sx - 30, 10); c.move_to(sx, -40); c.line_to(sx + 30, 10); c.stroke()
        c.move_to(sx - 40, 10); c.line_to(sx + 40, 10); c.stroke()
    c.restore(); c.restore()
    text(c, "WAZAN + SHUDDHTA", 540, 660, 26, WHITE, k, "bold")


def b5(x):
    kd = x.k(x.ws("sunar"), .4)
    for p in (D, B):
        tower(x.c, p, 1, 1, 1, kd, x.T)
    scale(x.c, kd, x.T)
    result(x.c, x.k(x.ws("Didi"), .1))


def rulecard(c, ks):
    rows = (("PEHENNE KE LIYE: JEWELLERY", SAFF), ("BACHAT KE LIYE: SIKKE", GOLD), ("BUY BACK RATE BILL PE LIKHWAO", TEAL))
    for i, (s, col) in enumerate(rows):
        k = clamp(ks[i])
        if k <= 0: continue
        y = 760 + i * 120; dx = 60 * (1 - eout(k))
        rr(c, 110 + dx, y - 50, 800, 100, 20); c.set_source_rgba(*CARD, .97 * k); c.fill_preserve()
        c.set_source_rgba(*col, .8 * k); c.set_line_width(3); c.stroke()
        text(c, s, 510 + dx, y + 16, 44, col, k, "anton", maxw=740)


def b6(x):
    for p in (D, B): tower(x.c, p, 1, 1, 1, 1, x.T, show=.25)
    header(x.c, "RULE", clamp(.4 + x.k(0, .1)), x.T, SAFF, 640)
    rulecard(x.c, (x.k(x.ws("pehenne"), .12), x.k(x.ws("bachat"), .12), x.k(x.ws("buy"), .12)))


def b7(x):
    header(x.c, "RULE", 1, x.T, SAFF, 640); rulecard(x.c, (1, 1, 1))
    from split_eps.kit import save_box
    save_box(x.c, x.k(x.ws("Save"), .1), 1160)


EP = {"voice": {"hi": "kangan_hi"}, "cap": CAP, "icons": False, "tempo": {"hi": 1.12}, "gap": 0.22,
      "hook": {"hi": ["DONO NE 5 LAKH KA SONA LIYA", "EK PROFIT MEIN, EK LOSS MEIN"]},
      "foot": {"hi": "Example numbers. Sirf education ke liye, financial advice nahi."},
      "glow": {"hi": ((1.0, 0.56, 0.16), (0.16, 0.78, 0.74))}, "music": "m07_indian_fusion.mp3",
      "layout": ["gold"] * 8, "beats": [b0, b1, b2, b3, b4, b5, b6, b7], "alive": True}

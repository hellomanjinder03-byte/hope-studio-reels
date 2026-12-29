"""XAU HINDI: hallmark ka number padho, carat khud bata dega (remake of @mrnewsmk De7GtxjPbeX, 738,607 shares / 745K
likes, 43 s, a news style presenter at a board of hallmark codes 375 to 999; with the twist of the skit version
@diya.bafnaa DWmHfNdj8iW, 97,617 shares: the seller says 22 carat, the stamp says 750, and the fair rate formula).
Same structure: buying gold now, watch out or you get cheated, every piece has a number, each number = a carat, share it.
Ours: the code table builds row by row with live purity bars, the chain challenge, the rate formula with an example rate,
HUID check. Facts checked 29 Dec 2026 against BIS: grades 14K585, 18K750, 20K833, 22K916, 23K958, 24K995, and 9K375 added
in July 2025; 875 (21K) is NOT a BIS grade, though the original lists it, so we say so. HUID = 6 character alphanumeric,
verify in the BIS Care app. Bunty voice (money guide lesson)."""
import math
from split import text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.hikit import SAFF, TEAL, CARD, PAPER, header, fmt
from split_eps.kit import save_box
from split_eps.scripts29 import HALLMARK

CAP = {"hi": HALLMARK["cap"]}
ROWS = [("375", "9 CARAT", 37.5, 1), ("585", "14 CARAT", 58.5, 1), ("750", "18 CARAT", 75.0, 2), ("833", "20 CARAT", 83.3, 2),
        ("916", "22 CARAT", 91.6, 2), ("958", "23 CARAT", 95.8, 3), ("995", "24 CARAT", 99.5, 3)]
CUE = ["375", "585", "750", "833", "916", "958", "995"]
NTH = [0, 0, 0, 0, 0, 0, 0]


def ring(c, x, y, s, k, T, stamp=None, ks=0.0):
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(s * eob(k), s * eob(k)); c.rotate(.05 * math.sin(T * 1.5))
    c.save(); c.scale(1, .55); c.arc(0, 0, 150, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(*GOLD, 1); c.set_line_width(42); c.stroke()
    c.save(); c.scale(1, .55); c.arc(0, -10, 136, math.pi * 1.1, math.pi * 1.9); c.restore()
    c.set_source_rgba(1, 1, 1, .4); c.set_line_width(7); c.stroke()
    if stamp and ks > 0:
        rr(c, -70, 50, 140, 44, 8); c.set_source_rgba(.55, .38, .08, ks); c.fill()
        text(c, stamp, 0, 84, 34, (1, .93, .62), ks, "anton")
    c.restore()


def glass(c, x, y, r, k, T):
    """a magnifier with a soft lens glow"""
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(eob(k), eob(k))
    c.arc(0, 0, r, 0, 2 * math.pi); c.set_source_rgba(.7, .9, 1, .08); c.fill()
    c.arc(0, 0, r, 0, 2 * math.pi); c.set_source_rgba(*WHITE, .95); c.set_line_width(12); c.stroke()
    c.set_line_width(26); c.set_line_cap(1); c.move_to(r * .72, r * .72); c.line_to(r * 1.4, r * 1.4)
    c.set_source_rgba(.45, .28, .14, 1); c.stroke()
    c.restore()


def kr(x, i):
    b = ROWS[i][3]
    if x.b > b: return 1.0
    if x.b < b: return 0.0
    return x.k(x.ws(CUE[i]), .1)


def table(x, a=1.0):
    c, T = x.c, x.T
    for i, (code, kar, pct, b) in enumerate(ROWS):
        k = kr(x, i)
        if k <= 0:   # a dim placeholder row waits for its number
            if a >= 1 and x.b in (1, 2, 3):
                y = 600 + i * 82; p = .35 + .15 * math.sin(T * 4 + i)
                rr(c, 120, y - 34, 840, 70, 16); c.set_source_rgba(*CARD, .6); c.fill()
                text(c, "???", 225, y + 18, 46, MUTED, p, "anton")
            continue
        y = 600 + i * 82; on = x.b == b and k < 1.5 and (i == max(j for j in range(7) if kr(x, j) > 0))
        dx = 50 * (1 - eout(k))
        rr(c, 120 + dx, y - 34, 840, 70, 16); c.set_source_rgba(*((.2, .15, .05) if on else CARD), .96 * a); c.fill()
        c.save(); c.translate(225 + dx, y + 2); s = 1 + (.08 * math.sin(T * 8) if on else 0); c.scale(s, s)
        rr(c, -78, -28, 156, 56, 10); c.set_source_rgba(*SAFF, a); c.set_line_width(4); c.stroke()
        text(c, code, 0, 18, 46, SAFF, a, "anton"); c.restore()
        text(c, kar, 440 + dx, y + 16, 44, WHITE, a, "anton")
        bw = 300 * pct / 100 * eout(clamp(k * 1.5 - .3))
        rr(c, 600 + dx, y - 18, 300, 36, 10); c.set_source_rgba(.12, .13, .18, a); c.fill()
        rr(c, 600 + dx, y - 18, bw, 36, 10); c.set_source_rgba(*GOLD, a); c.fill()
        text(c, f"{pct:.1f}%", 750 + dx, y + 11, 28, INK if bw > 120 else WHITE, a * clamp(k * 2 - 1), "anton")


def b0(x):
    c, T = x.c, x.T
    ring(c, 540, 860, 1.3, clamp(.6 + T * 2), T, "916", clamp(T * 1.5 - .3))
    gx = 540 + 220 * math.cos(T * 1.2) * (1 - x.k(.55, .3)); gy = 960 + 40 * math.sin(T * 2)
    glass(c, gx, gy, 120, clamp(.5 + T * 2), T)
    pill(c, "HALLMARK NUMBER", 540, 1160, x.k(x.ws("number"), .1), SAFF, INK, 34, 16)


def b1(x):
    c = x.c; header(c, "1000 MEIN KITNA SONA?", x.k(0, .1), x.T, SAFF, 480); table(x)


def b2(x):
    c = x.c; header(c, "HALLMARK = SHUDDHTA", 1, x.T, SAFF, 480); table(x)


def b3(x):
    c, T = x.c, x.T; header(c, "HALLMARK = SHUDDHTA", 1, T, SAFF, 480); table(x)
    k = x.k(x.ws("875"), .1)
    if k > 0:
        y = 600 + 7 * 82; dx = 50 * (1 - eout(k))
        rr(c, 120 + dx, y - 34, 840, 70, 16); c.set_source_rgba(.25, .06, .08, .96); c.fill()
        text(c, "875", 225 + dx, y + 18, 46, DN, 1, "anton")
        text(c, "BIS GRADE NAHI", 600 + dx, y + 16, 40, DN, 1, "anton")
        kx = x.k(x.ws("grade"), .15)
        c.set_source_rgba(*DN, 1); c.set_line_width(7); c.move_to(140, y); c.line_to(140 + 800 * eout(kx), y); c.stroke()


def chain(c, x0, y0, k, T):
    if k <= 0: return
    for i in range(15):
        a = math.pi * (.12 + i * .054); px, py = 540 + 330 * math.cos(a), y0 - 160 + 240 * math.sin(a)
        c.save(); c.translate(px, py); c.rotate(a + (.6 if i % 2 else -.6))
        c.save(); c.scale(1, .5); c.arc(0, 0, 26, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(*GOLD, clamp(k * 15 - i)); c.set_line_width(9); c.stroke(); c.restore()


def b4(x):
    c, T = x.c, x.T
    chain(c, 540, 820, clamp(.4 + x.f * 3), T)
    k22, k750, k18 = x.k(x.ws("22"), .1), x.k(x.ws("750"), .12), x.k(x.ws("18"), .12)
    sw = .12 * math.sin(T * 3)
    c.save(); c.translate(300, 620); c.rotate(sw)   # the shop's price tag
    c.set_source_rgba(*WHITE, .8); c.set_line_width(3); c.move_to(0, -80); c.line_to(0, -30); c.stroke()
    rr(c, -110, -30, 220, 100, 12); c.set_source_rgba(*PAPER, clamp(.5 + k22)); c.fill()
    text(c, "22 CARAT", 0, 18, 40, INK, clamp(.5 + k22), "anton"); text(c, "DUKAAN KA TAG", 0, 56, 20, (.45, .4, .3), clamp(.5 + k22), "bold")
    if k750 > 0:
        c.set_source_rgba(*DN, 1); c.set_line_width(10)
        c.move_to(-100, -20); c.line_to(-100 + 200 * eout(k750), -20 + 80 * eout(k750)); c.stroke()
    c.restore()
    if k750 > 0:   # zoom on the clasp stamp
        glass(c, 700, 980, 130, k750, T)
        text(c, "750", 700, 1005, 80, SAFF, k750, "anton")
    pill(c, "ASAL MEIN: 18 CARAT", 540, 1200, k18, DN, WHITE, 36, 16)


def b5(x):
    c, T = x.c, x.T
    header(c, "SAHI DAAM KA HISAAB", x.k(0, .1), T, TEAL, 480)
    k1, k2, k3, km = x.k(.02, .1), x.k(x.ws("999"), .1), x.k(x.ws("hallmark"), .1), x.k(x.ws("Making"), .1)
    for i, (s, k, col) in enumerate((("24K RATE", k1, GOLD), ("÷ 999", k2, WHITE), ("x 750", k3, SAFF))):
        if k <= 0: continue
        xx = 220 + i * 320
        rr(c, xx - 140, 580, 280, 110, 20); c.set_source_rgba(*CARD, k); c.fill_preserve(); c.set_source_rgba(*col, k); c.set_line_width(4); c.stroke()
        text(c, s, xx, 655, 50, col, k, "anton")
    ke = clamp((x.f - x.ws("hallmark")) / .25)
    if ke > 0:
        rr(c, 140, 760, 800, 230, 22); c.set_source_rgba(*PAPER, ke); c.fill()
        text(c, "EXAMPLE: 10 GRAM KA 24K RATE", 540, 815, 30, (.45, .4, .3), ke, "bold")
        v = 100000 * 750 / 999 * eout(ke)
        text(c, "Rs 1,00,000 ÷ 999 x 750", 540, 880, 44, INK, ke, "anton")
        text(c, "= Rs " + fmt(v), 540, 955, 56, (0.1, 0.5, 0.3), ke, "anton")
    pill(c, "MAKING + GST ALAG", 540, 1080, km, DN, WHITE, 34, 16)
    text(c, "example rate, aaj ka rate alag hoga", 540, 1160, 26, MUTED, km, "bold")


def b6(x):
    c, T = x.c, x.T
    k = clamp(.5 + x.k(0, .15))
    c.save(); c.translate(540, 870); c.scale(eob(k), eob(k))
    rr(c, -200, -330, 400, 660, 44); c.set_source_rgba(.1, .11, .15, 1); c.fill_preserve(); c.set_source_rgba(1, 1, 1, .5); c.set_line_width(5); c.stroke()
    rr(c, -175, -290, 350, 580, 24); c.set_source_rgba(.95, .96, .98, 1); c.fill()
    text(c, "BIS CARE APP", 0, -220, 36, INK, 1, "anton")
    text(c, "VERIFY HUID", 0, -150, 30, (0.3, 0.3, 0.4), 1, "bold")
    code = "AB12C3"; n = int(clamp((x.f - x.ws("HUID")) / .4) * 6.99)
    rr(c, -140, -100, 280, 90, 14); c.set_source_rgba(*SAFF, 1); c.set_line_width(4); c.stroke()
    text(c, code[:n] + ("|" if int(T * 3) % 2 else ""), 0, -38, 54, INK, 1, "anton")
    kc = x.k(x.ws("check"), .1)
    if kc > 0:
        c.arc(0, 120, 70 * eob(kc), 0, 2 * math.pi); c.set_source_rgba(*UP, 1); c.fill()
        c.set_source_rgba(1, 1, 1, 1); c.set_line_width(14); c.move_to(-30, 120); c.line_to(-8, 145); c.line_to(34, 92); c.stroke()
        text(c, "ASLI HALLMARK", 0, 240, 34, (0.1, 0.5, 0.3), kc, "anton")
    c.restore()
    pill(c, "HUID = 6 AKSHAR KA CODE", 540, 470, x.k(x.ws("HUID"), .1), TEAL, INK, 32, 14)
    text(c, "example code", 540, 1250, 24, MUTED, 1, "bold")


def b7(x):
    c = x.c; table(x, .18)
    pill(c, "NUMBER PADHO, PHIR DAAM DO", 540, 800, x.k(0, .1), SAFF, INK, 38, 18)
    save_box(c, x.k(x.ws("Save"), .1), 1000)


EP = {"voice": {"hi": "hallmark_hi"}, "cap": CAP, "icons": False, "tempo": {"hi": 1.12}, "gap": 0.22,
      "hook": {"hi": ["GEHNE PE LIKHA NUMBER", "ASLI CARAT BATA DETA HAI"]},
      "foot": {"hi": "Sirf education ke liye, financial advice nahi."},
      "glow": {"hi": ((1.0, 0.56, 0.16), (0.16, 0.78, 0.74))}, "music": "m07_indian_fusion.mp3",
      "layout": ["gold"] * 8, "beats": [b0, b1, b2, b3, b4, b5, b6, b7], "alive": True}

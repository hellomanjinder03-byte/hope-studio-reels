"""XAU HINDI: sona kuch sau rupaye mein: gold ETF vs digital gold (remake of @rochit.unfiltered DO5ay_5EsSC, 53,897
shares / 74K likes, 44 s, a two voice podcast Q&A: '1 lakh ka sona 100 mein?' = gold ETF, moves with gold, any amount,
open a demat with a broker, search gold ETF, buy; plus the SEBI part from @rahulmalodiaofficial DRR-bfzjHcQ (5,307
shares): app digital gold is outside SEBI, ETFs are regulated; and the 2 metrics from @casarthakahuja DPswg9LD5Jw
(36,666 shares): expense ratio and tracking error). Same order: the small amount hook, what an ETF is, it moves with gold,
how to buy (demat), the SEBI warning, the 2 checks. Ours: animated vault, exchange units, two price lines, an app box
with a cracked lock vs a shield; no broker, app or fund names, no price prediction (the original's '1.25 lakh' talk is
dropped), plus 'gold falls too'. Checked 29 Dec 2026: SEBI caution of 8 Nov 2025 (digital gold and e gold sold by online
platforms are outside its purview; regulated routes it named: gold ETFs, exchange traded commodity derivatives,
electronic gold receipts on exchanges). Bunty voice."""
import math
from split import text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.hikit import SAFF, TEAL, CARD, PAPER, header, bar_gold
from split_eps.kit import save_box
from split_eps.scripts29 import ETF

CAP = {"hi": ETF["cap"]}


def note(c, x, y, s, k, val, col=(0.55, 0.78, 0.55)):
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(s * eob(k), s * eob(k))
    rr(c, -110, -52, 220, 104, 10); c.set_source_rgba(*col, 1); c.fill()
    c.arc(0, 0, 34, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, .5); c.set_line_width(4); c.stroke()
    text(c, val, 0, 14, 40, INK, 1, "anton"); c.restore()


def line(c, pts, k, col, w=6, dash=False):
    if k <= 0 or len(pts) < 2: return
    n = len(pts) - 1; u = k * n
    c.set_source_rgba(*col, 1); c.set_line_width(w); c.set_line_cap(1); c.set_line_join(1)
    if dash: c.set_dash([14, 10])
    c.move_to(*pts[0])
    for j in range(1, n + 1):
        f = clamp(u - (j - 1))
        if f <= 0: break
        a, b = pts[j - 1], pts[j]; c.line_to(a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
    c.stroke(); c.set_dash([])


def gold_path(x0, x1, y0, amp, T, n=40, drift=0.0, off=0.0, down=0.0):
    out = []
    for i in range(n + 1):
        u = i / n
        y = y0 - amp * (math.sin(u * 7 + 1) * .4 + u * .8) - drift * u + off + down * max(0, u - .55) * 2.2
        y += 4 * math.sin(u * 30 + T * 2)
        out.append((x0 + (x1 - x0) * u, y))
    return out


def b0(x):
    c, T = x.c, x.T
    k = clamp(.6 + T * 2)
    # a big stack of lakh notes, crossed out, vs one small note that buys a slice of a bar
    for i in range(6):
        note(c, 270, 1040 - i * 28, 1.0, clamp(k * 6 - i * .8), "Rs 500", (0.75, 0.72, 0.6))
    text(c, "LAKHON?", 270, 800, 52, WHITE, k, "anton")
    kx = clamp(T * 1.2 - .2)
    if kx > 0:
        c.set_source_rgba(*DN, 1); c.set_line_width(12); c.move_to(150, 830); c.line_to(150 + 240 * eout(kx), 830 + 260 * eout(kx)); c.stroke()
    bar_gold(c, 780, 860, 2.4)
    for i in range(6):   # the bar splits into thin unit slices
        sx = 640 + i * 50 + 20 * eout(clamp(T - .3)) * (i - 2.5) / 2.5
        c.set_source_rgba(.05, .05, .08, .55 * clamp(T - .3)); c.set_line_width(4); c.move_to(sx, 800); c.line_to(sx - 10, 920); c.stroke()
    note(c, 780, 1060, .8, clamp(.4 + T), "Rs 100", (0.6, 0.55, 0.75))
    pill(c, "1 UNIT = SONE KA CHHOTA HISSA", 540, 1200, x.k(x.ws("shuru"), .1), SAFF, INK, 30, 14)


def b1(x):
    c, T = x.c, x.T
    header(c, "GOLD ETF", x.k(0, .1), T, SAFF, 470)
    kf = clamp(.4 + x.k(x.ws("fund"), .15)); ke = x.k(x.ws("exchange"), .15); ku = x.k(x.ws("units"), .15)
    rr(c, 130, 600, 360, 420, 26); c.set_source_rgba(.25, .27, .32, kf); c.fill()
    c.arc(310, 700, 60, 0, 2 * math.pi); c.set_source_rgba(.4, .42, .48, kf); c.fill()
    for i in range(3):
        for j in range(3 - i):
            bar_gold(c, 230 + j * 80 + i * 40, 920 - i * 45, .9, kf)
    text(c, "ASLI SONA", 310, 1070, 36, GOLD, kf, "anton")
    if ke > 0:
        rr(c, 580, 600, 380, 420, 26); c.set_source_rgba(*CARD, ke); c.fill_preserve(); c.set_source_rgba(*TEAL, ke); c.set_line_width(4); c.stroke()
        text(c, "STOCK EXCHANGE", 770, 660, 34, TEAL, ke, "anton")
        for i in range(6):   # unit tiles ticking
            kk = clamp(ku * 6 - i)
            if kk <= 0: continue
            xx, yy = 650 + (i % 3) * 120, 760 + (i // 3) * 130
            rr(c, xx - 48, yy - 40, 96, 80, 12); c.set_source_rgba(*GOLD, kk); c.fill()
            text(c, "1 UNIT", xx, yy + 10, 22, INK, kk, "anton")
        f = (T * .8) % 1
        bar_gold(c, 490 + 90 * f, 820, .5, 1 - f)
    text(c, "illustration", 540, 1150, 24, MUTED, 1, "bold")


def b2(x):
    c, T = x.c, x.T
    kd = x.k(x.ws("demat"), .12)
    a = 1 - .6 * kd
    rr(c, 110, 560, 860, 440, 24); c.set_source_rgba(.05, .06, .09, .9 * a); c.fill()
    dn = x.k(x.ws("neeche"), .3)
    g = gold_path(150, 930, 860, 160, T, down=200 * dn)
    u = gold_path(150, 930, 880, 160, T, down=200 * dn)
    kk = clamp(.3 + x.f * 2.2)
    line(c, g, kk, GOLD, 7); line(c, u, kk, TEAL, 5, True)
    pill(c, "SONA", 220, 600, a, GOLD, INK, 26, 12); pill(c, "ETF UNIT", 400, 600, a, TEAL, INK, 26, 12)
    if kd > 0:   # the digital locker
        c.save(); c.translate(540, 1110); c.scale(eob(kd), eob(kd))
        rr(c, -230, -90, 460, 180, 22); c.set_source_rgba(*CARD, 1); c.fill_preserve(); c.set_source_rgba(*SAFF, 1); c.set_line_width(5); c.stroke()
        c.arc(-150, 0, 46, 0, 2 * math.pi); c.set_source_rgba(*SAFF, 1); c.set_line_width(8); c.stroke()
        c.move_to(-150, 0); c.line_to(-150 + 34 * math.cos(T * 3), 34 * math.sin(T * 3)); c.stroke()
        text(c, "DEMAT", 50, -4, 56, WHITE, 1, "anton"); text(c, "digital locker", 50, 44, 28, MUTED, 1, "bold")
        c.restore()


def phone(c, x, y, k, T, crack=0.0, dim=0.0):
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(eob(k), eob(k))
    rr(c, -170, -300, 340, 600, 40); c.set_source_rgba(.1, .11, .15, 1); c.fill_preserve(); c.set_source_rgba(1, 1, 1, .5); c.set_line_width(5); c.stroke()
    rr(c, -148, -265, 296, 530, 22); c.set_source_rgba(.95, .96, .98, 1 - .7 * dim); c.fill()
    text(c, "PAYMENT APP", 0, -200, 30, (0.3, 0.3, 0.4), 1, "bold")
    for i in range(3):
        c.arc(-60 + i * 60, -80 + 6 * math.sin(T * 4 + i), 30, 0, 2 * math.pi); c.set_source_rgba(*GOLD, 1 - .6 * dim); c.fill()
    rr(c, -120, 10, 240, 80, 16); c.set_source_rgba(*SAFF, 1 - .6 * dim); c.fill()
    text(c, "DIGITAL GOLD", 0, 62, 32, INK, 1, "anton")
    if crack > 0:   # a padlock with a crack
        c.save(); c.translate(0, 180); c.scale(eob(crack), eob(crack))
        c.set_source_rgba(*DN, 1); c.set_line_width(9); c.arc(0, -24, 24, math.pi, 0); c.stroke()
        rr(c, -36, -10, 72, 58, 10); c.fill()
        c.set_source_rgba(1, 1, 1, 1); c.set_line_width(4); c.move_to(-12, -8); c.line_to(4, 14); c.line_to(-6, 22); c.line_to(10, 46); c.stroke()
        c.restore()
    c.restore()


def b3(x):
    c, T = x.c, x.T
    phone(c, 360, 860, clamp(.5 + x.k(0, .15)), T, x.k(x.ws("regulation"), .15))
    ks = x.k(x.ws("SEBI"), .12)
    rr(c, 600, 640, 360, 150, 20); c.set_source_rgba(*PAPER, ks); c.fill()
    text(c, "SEBI CAUTION", 780, 700, 38, INK, ks, "anton"); text(c, "8 NOVEMBER 2025", 780, 755, 28, (.45, .4, .3), ks, "bold")
    kr = x.k(x.ws("regulation"), .12)
    if kr > 0:
        c.save(); c.translate(780, 930); c.rotate(-.07); c.scale(eob(kr), eob(kr))
        rr(c, -170, -70, 340, 140, 12); c.set_source_rgba(*DN, 1); c.set_line_width(7); c.stroke()
        text(c, "SEBI REGULATED", 0, -8, 40, DN, 1, "anton"); text(c, "NAHI", 0, 48, 48, DN, 1, "anton"); c.restore()


def shield(c, x, y, k, T):
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(eob(k), eob(k))
    c.move_to(0, -70); c.curve_to(50, -50, 60, -50, 64, -46); c.line_to(60, 20); c.curve_to(50, 50, 20, 70, 0, 80)
    c.curve_to(-20, 70, -50, 50, -60, 20); c.line_to(-64, -46); c.curve_to(-60, -50, -50, -50, 0, -70); c.close_path()
    c.set_source_rgba(*UP, 1); c.fill()
    c.set_source_rgba(*INK, 1); c.set_line_width(9); c.move_to(-24, 4); c.line_to(-4, 26); c.line_to(28, -18); c.stroke()
    c.restore()


def b4(x):
    c, T = x.c, x.T
    kb = x.k(x.ws("band"), .2); ke = x.k(x.ws("ETF"), .12); kr = x.k(x.ws("regulated"), .12)
    phone(c, 540 - 330 * ke, 860, 1, T, 1, kb)
    if kb > 0 and ke < 1:
        pill(c, "BACHANE WALA KOI NAHI", 540 - 330 * ke, 1200, kb * (1 - ke), DN, WHITE, 28, 12)
    for i, (s, sub) in enumerate((("GOLD ETF", "mutual fund ka"), ("EGR", "electronic gold receipt"))):
        kk = clamp(ke * 2 - i * .6)
        if kk <= 0: continue
        yy = 700 + i * 300
        rr(c, 540, yy - 110, 420, 220, 24); c.set_source_rgba(*CARD, kk); c.fill_preserve(); c.set_source_rgba(*TEAL, kk); c.set_line_width(4); c.stroke()
        text(c, s, 700, yy - 10, 52, WHITE, kk, "anton"); text(c, sub, 700, yy + 40, 24, MUTED, kk, "bold")
        shield(c, 880, yy, kr, T)
    pill(c, "SEBI REGULATED", 750, 1180, kr, UP, INK, 30, 14)


def gauge(c, x, y, k, T, title, sub, low=0.18):
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(eob(k), eob(k))
    c.arc(0, 0, 130, math.pi, 2 * math.pi); c.set_source_rgba(.12, .13, .18, 1); c.set_line_width(34); c.stroke()
    c.arc(0, 0, 130, math.pi, math.pi * 1.33); c.set_source_rgba(*UP, 1); c.stroke()
    c.arc(0, 0, 130, math.pi * 1.66, 2 * math.pi); c.set_source_rgba(*DN, .8); c.stroke()
    a = math.pi * (1 + low + .03 * math.sin(T * 3))
    c.set_source_rgba(*WHITE, 1); c.set_line_width(8); c.set_line_cap(1); c.move_to(0, 0); c.line_to(110 * math.cos(a), 110 * math.sin(a)); c.stroke()
    c.arc(0, 0, 16, 0, 2 * math.pi); c.fill()
    text(c, "KAM = ACHHA", 0, 60, 30, UP, 1, "anton")
    text(c, title, 0, 130, 40, WHITE, 1, "anton"); text(c, sub, 0, 172, 26, MUTED, 1, "bold")
    c.restore()


def b5(x):
    c, T = x.c, x.T
    header(c, "ETF CHUNNE SE PEHLE", x.k(0, .1), T, TEAL, 470)
    gauge(c, 290, 760, x.k(.03, .12), T, "EXPENSE RATIO", "saalana fees")
    kt = x.k(x.ws("Tracking"), .12)
    gauge(c, 790, 760, kt, T, "TRACKING ERROR", "sone se fark", .12)
    if kt > 0:
        g = gold_path(150, 930, 1180, 90, T, n=30); u = gold_path(150, 930, 1180, 90, T, n=30, off=18)
        line(c, g, kt, GOLD, 6); line(c, u, kt, TEAL, 4, True)
        pill(c, "CHHOTA FARK", 760, 1090, clamp(kt * 2 - 1), TEAL, INK, 24, 10)


def b6(x):
    c, T = x.c, x.T
    kd = x.k(.05, .4); ks = x.k(x.ws("Save"), .1)
    g = gold_path(150, 930, 900, 160, T, down=200 * kd)
    rr(c, 110, 600, 860, 440, 24); c.set_source_rgba(.05, .06, .09, .9); c.fill()
    line(c, g, 1, GOLD, 7)
    pill(c, "SONA NEECHE BHI JAATA HAI", 540, 640, x.k(.02, .1), DN, WHITE, 32, 14)
    save_box(c, ks, 1150)


EP = {"voice": {"hi": "etf_hi"}, "cap": CAP, "icons": False, "tempo": {"hi": 1.1}, "gap": 0.22,
      "hook": {"hi": ["SONA, SIRF KUCH SAU RUPAYE MEIN?", "GOLD ETF VS DIGITAL GOLD"]},
      "foot": {"hi": "Sirf education ke liye, financial advice nahi."},
      "glow": {"hi": ((0.16, 0.78, 0.74), (1.0, 0.56, 0.16))}, "music": "m03_upbeat_tech.mp3",
      "layout": ["gold"] * 7, "beats": [b0, b1, b2, b3, b4, b5, b6], "alive": True}

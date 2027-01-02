"""XAU HINDI: payment se pehle HUID check (remake of @ca.poojaonfinance DeTbhe7tjoo, 150,658 shares, 3.95M views,
85 s Hindi talking head with graphic inserts). Same structure: scam alert, kacha vs pakka hallmark (tag 22K, actual
18K); the 3 marks (BIS logo, purity 22K916, 6 character HUID); check the HUID in the BIS Care app; match the app with
the bill; verify first, then pay; share. Ours: no talking head, a magnifier over a bangle band, a big phone with the
Verify HUID screen, the bill sliding next to it, a stop stamp. Fact checked: HUID (6 character alphanumeric) mandatory
since 1 July 2021; BIS Care app verifies HUID (purity, article type, jeweller) and takes complaints. Bunty voice, teal
and violet look (not the saffron of exch_hi)."""
import math
from split import text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.hikit import TEAL, CARD, PAPER
from split_eps.kit import save_box
from arena import stamp
from split_eps.scripts0102 import HUID

CAP = {"hi": HUID["cap"]}
VIO = (0.62, 0.45, 1.0)
CODE = "AB12CD"


def card(c, y0=560, y1=1260):
    rr(c, 110, y0, 840, y1 - y0, 24); c.set_source_rgba(*CARD, .92); c.fill_preserve(); c.set_source_rgba(*VIO, .4); c.set_line_width(2.5); c.stroke()


def band(c, y, k, marks, T, fake=False):
    """a flat bangle band with up to 3 hallmark marks (logo, purity, HUID)"""
    if k <= 0: return
    rr(c, 170, y - 70, 740, 140, 70)
    c.set_source_rgba(.95, .74, .25, k); c.fill()
    c.set_source_rgba(1, 1, 1, .3 * k); c.set_line_width(6); c.move_to(230, y - 52); c.line_to(850, y - 52); c.stroke()
    xs = [330, 540, 750]
    if marks[0] > 0:   # BIS triangle logo
        s = eob(marks[0]); c.save(); c.translate(xs[0], y); c.scale(s, s)
        c.move_to(0, -38); c.line_to(40, 30); c.line_to(-40, 30); c.close_path(); c.set_source_rgba(.35, .2, .02, 1); c.set_line_width(6); c.stroke()
        c.arc(0, 8, 10, 0, 2 * math.pi); c.fill(); c.restore()
    if marks[1] > 0: text(c, "22K916", xs[1], y + 18, 50, (.35, .2, .02), marks[1], "anton")
    if marks[2] > 0: text(c, "??????" if fake else CODE, xs[2], y + 18, 50, (.35, .2, .02), marks[2], "anton")


def phone(c, x, y, k, rows, T, title="VERIFY HUID", code="", bad=False):
    if k <= 0: return
    c.save(); c.translate(x, y + 60 * (1 - eout(k)))
    rr(c, -190, -300, 380, 600, 40); c.set_source_rgba(.1, .1, .14, 1); c.fill_preserve(); c.set_source_rgba(*VIO, .9); c.set_line_width(5); c.stroke()
    rr(c, -170, -270, 340, 540, 26); c.set_source_rgba(.96, .96, .98, 1); c.fill()
    rr(c, -170, -270, 340, 70, 26); c.set_source_rgba(*VIO, 1); c.fill()
    text(c, "BIS CARE", 0, -223, 32, WHITE, 1, "anton")
    text(c, title, 0, -160, 30, INK, 1, "anton")
    rr(c, -140, -135, 280, 60, 10); c.set_source_rgba(.88, .88, .92, 1); c.fill()
    cur = "|" if (T * 2) % 1 < .5 else ""
    text(c, code + cur, 0, -92, 38, INK, 1, "anton")
    for i, (a, b, kk) in enumerate(rows):
        if kk <= 0: continue
        yy = -20 + i * 80
        text(c, a, -140, yy, 24, MUTED, kk, "bold", "l")
        text(c, b, -140, yy + 36, 34, DN if (bad and i == 0) else INK, kk, "anton", "l")
    c.restore()


def b0(x):
    c, T = x.c, x.T
    card(c)
    kr = x.k(x.ws("nikla"), .2)
    # price tag swinging from a ring
    c.save(); c.translate(380, 760); c.rotate(.08 * math.sin(T * 2.4))
    c.set_source_rgba(*WHITE, .6); c.set_line_width(3); c.move_to(0, -120); c.line_to(0, -60); c.stroke()
    rr(c, -120, -60, 240, 140, 18); c.set_source_rgba(*PAPER, 1); c.fill()
    text(c, "TAG", 0, -14, 26, MUTED, 1, "bold"); text(c, "22 CARAT", 0, 48, 50, INK, 1, "anton"); c.restore()
    c.set_source_rgba(*GOLD, 1); c.set_line_width(26); c.arc(700, 760, 100, 0, 2 * math.pi); c.stroke()
    stamp(c, "ANDAR 18K", 700, 770, kr, DN, 50)
    kt = x.k(x.ws("10"), .1)
    if kt > 0:   # a 10 second timer ring
        c.set_source_rgba(*TEAL, kt); c.set_line_width(14)
        c.arc(540, 1100, 80, -math.pi / 2, -math.pi / 2 + 2 * math.pi * clamp((x.f - x.ws("10")) * 2.5)); c.stroke()
        text(c, "10 s", 540, 1120, 50, TEAL, kt, "anton")
        text(c, "PAYMENT SE PEHLE", 540, 1225, 30, WHITE, kt, "anton")


def b1(x):
    c, T = x.c, x.T
    card(c)
    m = [clamp(.3 + x.k(x.ws("logo"), .12)), x.k(x.ws("22K916"), .12), x.k(x.ws("HUID"), .12)]
    band(c, 760, 1, m, T)
    labs = ["BIS LOGO", "PURITY", "HUID"]
    for i in range(3):
        if m[i] <= 0: continue
        xx = [330, 540, 750][i]
        c.set_source_rgba(*TEAL, m[i]); c.set_line_width(3); c.move_to(xx, 840); c.line_to(xx, 900); c.stroke()
        pill(c, labs[i], xx, 930, m[i], TEAL, INK, 28, 12)
    # magnifier sweeping along the band
    mx = 330 + 420 * (.5 + .5 * math.sin(T * 1.2))
    c.set_source_rgba(*WHITE, .9); c.set_line_width(8); c.arc(mx, 760, 95, 0, 2 * math.pi); c.stroke()
    c.set_line_width(18); c.move_to(mx + 68, 828); c.line_to(mx + 130, 900); c.stroke()
    text(c, "3 NISHAAN", 540, 1110, 64, VIO, clamp(.3 + x.f * 2), "anton")


def b2(x):
    c, T = x.c, x.T
    card(c)
    kk = x.k(x.ws("Kachche"), .15)
    band(c, 745, 1, [1, 1, 1], T)
    pill(c, "PAKKA: " + CODE, 540, 865, 1, UP, INK, 32, 14)
    pill(c, "HAR GEHNE KA APNA ID", 540, 605, clamp(.3 + x.k(x.ws("ID"), .1)), TEAL, INK, 28, 12)
    if kk > 0:
        band(c, 1030, kk, [1, 1, 1], T, fake=True)
        stamp(c, "KACHCHA", 540, 1170, x.k(x.ws("nakli"), .1), DN, 54)


def b3(x):
    c, T = x.c, x.T
    card(c)
    kc = x.k(x.ws("code"), .3)
    code = CODE[: int(6 * eout(kc))] if kc > 0 else ""
    rows = [("PURITY", "22K916", x.k(x.ws("purity"), .1)), ("GEHNA", "NECKLACE", x.k(x.ws("type"), .1)), ("JEWELLER", "REG. NO. SHOWN", x.k(x.ws("jeweller"), .1))]
    phone(c, 540, 910, clamp(.4 + x.k(0, .1)), rows, T, code=code)


def b4(x):
    c, T = x.c, x.T
    card(c)
    rows = [("PURITY", "18K750", 1), ("GEHNA", "NECKLACE", 1), ("JEWELLER", "REG. NO. SHOWN", 1)]
    c.save(); c.translate(-200, 0); c.scale(1, 1)
    phone(c, 540, 910, 1, rows, T, code=CODE, bad=True); c.restore()
    kb = clamp(.3 + x.k(x.ws("bill"), .12))
    dy = 60 * (1 - eout(kb))
    rr(c, 580, 650 + dy, 320, 420, 12); c.set_source_rgba(*PAPER, kb); c.fill()
    text(c, "BILL", 740, 710 + dy, 44, INK, kb, "anton")
    text(c, "22 CARAT RATE", 740, 800 + dy, 30, DN, kb, "anton")
    for i in range(4):
        c.rectangle(620, 850 + dy + i * 44, 240 - 60 * (i % 2), 10); c.set_source_rgba(.4, .4, .45, .5 * kb); c.fill()
    ks = x.k(x.ws("ruk"), .1)
    stamp(c, "RUKO", 740, 1160, ks, DN, 60)
    if ks <= 0:
        text(c, "MATCH?", 740, 1170, 56, VIO, clamp(.3 + x.f * 3), "anton")


def b5(x):
    c, T = x.c, x.T
    card(c)
    from split_eps.hikit import row
    k0 = clamp(.3 + x.k(0, .1)); k1 = x.k(x.ws("complaint"), .12)
    row(c, 0, "CODE NA MILE? PAYMENT NAHI", "ya app aur bill match na ho", k0, x.k(x.ws("payment"), .2), 760, 170)
    row(c, 1, "APP MEIN COMPLAINT", "BIS Care: complaint register karo", k1, x.k(x.ws("complaint"), .3), 760, 170)
    # a card payment machine that stays locked
    px = 540 + 10 * math.sin(T * 20) * clamp(1 - x.f * 2)
    rr(c, px - 90, 1080, 180, 150, 16); c.set_source_rgba(.2, .2, .25, 1); c.fill()
    rr(c, px - 70, 1095, 140, 50, 8); c.set_source_rgba(*DN, .9); c.fill()
    text(c, "HOLD", px, 1132, 30, WHITE, 1, "anton")


def b6(x):
    c, T = x.c, x.T
    card(c)
    band(c, 1040, 1, [1, 1, 1], T)
    pill(c, "PEHLE HUID, PHIR PAYMENT", 540, 1190, 1, TEAL, INK, 32, 14)
    save_box(c, clamp(.25 + x.k(x.ws("Save"), .1)), 760)


EP = {"voice": {"hi": "huid_hi"}, "cap": CAP, "icons": False, "tempo": {"hi": 1.0}, "gap": 0.22,
      "hook": {"hi": ["TAG 22 CARAT, ANDAR 18 CARAT?", "10 SECOND KA HUID CHECK"]},
      "foot": {"hi": "Example code. HUID 1 July 2021 se zaroori. Sirf education ke liye, financial advice nahi."},
      "glow": {"hi": ((0.62, 0.45, 1.0), (0.16, 0.78, 0.74))}, "music": "m03_upbeat_tech.mp3",
      "layout": ["gold"] * 7, "beats": [b0, b1, b2, b3, b4, b5, b6], "alive": True}

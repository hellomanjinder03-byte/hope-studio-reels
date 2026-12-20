"""DXB Explained: no income tax, so who pays for Dubai? (remake of @inside_decoded DeKRaX3HYWl, 6.4K shares, and
@money_decodded Db6B7dJPnVX, 32.5K shares). Facts: Dubai budget reports (oil about 4 to 6 percent of revenue,
non tax revenue mostly fees), UAE VAT 5 percent, UAE corporate tax 9 percent above a threshold, DLD transfer fee 4 percent."""
import math
from mk import *
from dxb import *

LINES = ["Dubai takes zero income tax from your salary. So who pays for the roads and the metro?",
         "Not oil. Today, oil is only a small slice of Dubai's money.",
         "Most of it comes from fees, every time you use something the government runs.",
         "Salik tolls, parking, visas, trade licences, and four percent when a property is sold.",
         "Plus five percent VAT, and nine percent corporate tax on bigger business profits.",
         "You don't pay with your salary. You pay when you use the city. Save this, and share it with someone moving here."]

RED = hexc("#B5523E")


def payslip(c, cx, cy, k, g, zero_k):
    if k <= 0: return
    w, h = 560, 420
    c.save(); c.translate(cx, cy + 60 * (1 - k)); c.rotate(-0.03 + 0.01 * math.sin(g * 0.8))
    card(c, -w / 2, -h / 2, w, h, k)
    small(c, "Monthly payslip", 0, -h / 2 + 50, 20, GREY, k)
    rows = [("Salary", "AED 20,000", INK), ("Income tax", "AED 0", TEAL), ("You keep", "AED 20,000", CHAMP_D)]
    for i, (a, b, col) in enumerate(rows):
        y = -h / 2 + 130 + i * 80
        c.set_source_rgba(*SAND, k); c.rectangle(-w / 2 + 40, y + 24, w - 80, 2); c.fill()
        serif(c, a, -w / 2 + 40, y + 10, 38, INK, k, "l")
        serif(c, b, w / 2 - 40, y + 10, 38, col, k, "r")
    if zero_k > 0:
        s = back(zero_k)
        c.save(); c.translate(170, 215); c.rotate(-0.12); c.scale(s, s)
        rrect(c, -130, -50, 260, 100, 18); c.set_source_rgba(*TEAL, 0.92 * zero_k); c.set_line_width(5); c.stroke()
        serif(c, "0% tax", 0, 14, 42, TEAL, zero_k)
        c.restore()
    c.new_path(); c.restore()


def pie(c, cx, cy, r, frac, col, k, g):
    if k <= 0: return
    c.arc(cx, cy, r, 0, 6.2832); c.set_source_rgba(*SAND, k); c.fill()
    a0 = -math.pi / 2
    c.move_to(cx, cy); c.arc(cx, cy, r, a0, a0 + 2 * math.pi * frac); c.close_path(); c.set_source_rgba(*col, k); c.fill()
    c.arc(cx, cy, r, 0, 6.2832); c.set_source_rgba(*CHAMP, k); c.set_line_width(3); c.stroke()


def barrel(c, x, y, s, k, g):
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -60, -85, 120, 170, 20); c.set_source_rgba(*INK, k); c.fill()
    for yy in (-45, 45):
        c.set_source_rgba(*CHAMP, k); c.rectangle(-60, yy - 4, 120, 8); c.fill()
    c.set_source_rgba(*IVORY, k * 0.8); c.arc(0, 0, 20, 0, 6.2832); c.fill()
    c.set_source_rgba(*INK, k); c.move_to(0, -12); c.curve_to(10, 2, 10, 12, 0, 12); c.curve_to(-10, 12, -10, 2, 0, -12); c.fill()
    c.restore()


def icon(c, kind, x, y, k, g):
    s = back(k); c.new_path()
    c.save(); c.translate(x, y + 4 * math.sin(g * 1.3 + x)); c.scale(s, s)
    c.arc(0, 0, 78, 0, 6.2832); c.set_source_rgba(*IVORY, k); c.fill_preserve(); c.set_source_rgba(*CHAMP, k); c.set_line_width(3); c.stroke()
    c.set_source_rgba(*TEAL, k); c.set_line_width(6)
    if kind == "salik":
        c.rectangle(-40, -36, 10, 66); c.rectangle(30, -36, 10, 66); c.fill(); c.rectangle(-40, -40, 80, 12); c.fill()
        a = 0.3 * math.sin(g * 2)
        c.save(); c.translate(-30, 10); c.rotate(a); c.set_source_rgba(*RED, k); c.rectangle(0, -4, 60, 8); c.fill(); c.restore()
    elif kind == "parking":
        rrect(c, -36, -40, 72, 80, 12); c.fill(); serif(c, "P", 0, 22, 62, IVORY, k)
    elif kind == "visa":
        rrect(c, -30, -42, 60, 84, 8); c.fill(); c.set_source_rgba(*CHAMP, k); c.arc(0, -8, 14, 0, 6.2832); c.set_line_width(3); c.stroke()
        c.rectangle(-16, 18, 32, 4); c.fill()
    elif kind == "licence":
        rrect(c, -40, -30, 80, 60, 8); c.fill(); c.set_source_rgba(*IVORY, k)
        for i in range(3): c.rectangle(-28, -16 + i * 14, 40 - i * 8, 5); c.fill()
        c.set_source_rgba(*CHAMP, k); c.arc(24, 14, 9, 0, 6.2832); c.fill()
    elif kind == "house":
        c.move_to(-40, -2); c.line_to(0, -40); c.line_to(40, -2); c.close_path(); c.fill(); c.rectangle(-30, -4, 60, 42); c.fill()
        c.set_source_rgba(*CHAMP, k); c.rectangle(-8, 14, 16, 24); c.fill()
    c.new_path(); c.restore()


def s0(c, lt, d, g):
    dusk(c, g, 1180); sea(c, g, 1180); skyline(c, 1180, g, 1.0 + 0.05 * lt / d, 540, 0.6, 0.8)
    c.set_source_rgba(*IVORY, 0.25); c.paint()
    title(c, "Dubai explained", "Zero income tax.", "So who pays?", lt, 300)
    payslip(c, 540, 720, eout(seg(lt, 0.3, 0.9)), g, seg(lt, 1.3, 1.8))
    kq = eout(seg(lt, d * 0.6, d * 0.6 + 0.4))
    if kq > 0:
        for i, (lab, x) in enumerate((("Roads", 330), ("Metro", 750))):
            k = eout(seg(lt, d * 0.6 + i * 0.25, d * 0.6 + i * 0.25 + 0.4))
            rrect(c, x - 130, 1010, 260, 80, 40); c.set_source_rgba(*TEAL, k); c.fill()
            small(c, lab + "  ?", x, 1060, 26, IVORY, k, "c", 4)


def s1(c, lt, d, g):
    paper(c, g)
    kt = eout(seg(lt, 0.1, 0.5))
    small(c, "Where Dubai's money comes from", 540, 300, 24, CHAMP_D, kt)
    serif(c, "Not oil", 540, 390, 80, INK, kt)
    shrink = eout(seg(lt, 0.8, 2.2))
    barrel(c, 300, 760, lerp(1.6, 0.55, shrink), kt, g)
    kx = eout(seg(lt, 0.5, 0.9))
    if kx > 0:
        c.set_source_rgba(*RED, kx); c.set_line_width(10)
        c.move_to(200, 640); c.line_to(400, 880); c.stroke()
    kp = eout(seg(lt, 1.2, 1.8))
    pie(c, 740, 760, 170, 0.06 * kp, CHAMP_D, kp, g)
    if kp > 0:
        small(c, "Oil", 740, 980, 22, CHAMP_D, kp)
        serif(c, "A small slice", 740, 1040, 44, INK, kp)


def s2(c, lt, d, g):
    paper(c, g)
    kt = eout(seg(lt, -0.3, 0.2))
    small(c, "Most of it", 540, 300, 24, CHAMP_D, kt)
    serif(c, "Government fees", 540, 390, 76, TEAL, kt)
    pie(c, 540, 760, 230, 0.7 * eout(seg(lt, 0.1, 1.8)), TEAL, kt, g)
    # coins flowing in from the sides
    for i in range(10):
        u = (g * 0.5 + i / 10) % 1
        side = -1 if i % 2 else 1
        x = 540 + side * lerp(520, 240, ease(u)); y = 760 + (i % 3 - 1) * 120 * (1 - u)
        c.arc(x, y, 16, 0, 6.2832); c.set_source_rgba(*CHAMP, (1 - u) * kt); c.fill()
    kc = eout(seg(lt, d * 0.5, d * 0.5 + 0.4))
    if kc > 0:
        card(c, 190, 1050, 700, 110, kc); serif(c, "You pay when you use it", 540, 1120, 44, INK, kc)


def s3(c, lt, d, g):
    paper(c, g)
    items = [("salik", "Salik tolls", None), ("parking", "Parking", None), ("visa", "Visas", None),
             ("licence", "Trade licences", None), ("house", "Property sale", "4%")]
    kt = eout(seg(lt, 0.0, 0.4))
    serif(c, "Fees you pay", 540, 330, 70, INK, kt)
    pos = [(310, 560), (770, 560), (310, 820), (770, 820), (540, 1080)]
    for i, (kind, lab, big) in enumerate(items):
        k = eout(seg(lt, 0.2 + i * d * 0.15, 0.6 + i * d * 0.15))
        if k <= 0: continue
        x, y = pos[i]
        icon(c, kind, x, y, k, g)
        small(c, lab, x, y + 112, 20, INK, k, "c", 3)
        if big:
            kb = eout(seg(lt, d * 0.8, d * 0.8 + 0.35))
            if kb > 0:
                rrect(c, x + 70, y - 70, 130, 80, 40); c.set_source_rgba(*CHAMP_D, kb); c.fill()
                serif(c, big, x + 135, y - 16, 48, IVORY, kb)


def s4(c, lt, d, g):
    paper(c, g)
    k1 = eout(seg(lt, 0.2, 0.6)); k2 = eout(seg(lt, d * 0.45, d * 0.45 + 0.4))
    v1 = 5 * eout(seg(lt, 0.3, 1.2)); v2 = 9 * eout(seg(lt, d * 0.45, d * 0.45 + 0.9))
    stat(c, 540, 560, f"{v1:.0f}%", "VAT on what you buy", k1, TEAL, 560, 230, 110)
    stat(c, 540, 880, f"{v2:.0f}%", "Corporate tax, bigger profits", k2, CHAMP_D, 560, 230, 110)
    kp = eout(seg(lt, d * 0.75, d * 0.75 + 0.4))
    if kp > 0:
        small(c, "On companies, not on your salary", 540, 1100, 22, GREY, kp)


def s5(c, lt, d, g):
    dusk(c, g, 1180); sea(c, g, 1180); skyline(c, 1180, g, 1.0 + 0.04 * lt / d, 540, eout(seg(lt, 0, 2.0)), 0.8)
    # metro line gliding across
    x = ((lt * 260) % 1600) - 300
    rrect(c, x, 1090, 260, 34, 14); c.set_source_rgba(*IVORY, 0.95); c.fill()
    c.set_source_rgba(*TEAL, 0.9)
    for i in range(6): c.rectangle(x + 14 + i * 40, 1098, 26, 12); c.fill()
    c.set_source_rgba(*INK, 0.7); c.rectangle(0, 1126, W, 6); c.fill()
    ka = eout(seg(lt, 0.3, 0.8)); kb = eout(seg(lt, 1.6, 2.1))
    card(c, 150, 260, 780, 260, max(ka, 0.001) if ka > 0 else 0)
    if ka > 0:
        small(c, "Not your salary", 540, 330, 24, GREY, ka)
        c.set_source_rgba(*RED, ka); c.set_line_width(4); c.move_to(400, 322); c.line_to(680, 322); c.stroke()
    if kb > 0:
        serif(c, "You pay when you", 540, 410, 56, INK, kb)
        serif(c, "use the city", 540, 476, 56, TEAL, kb)
    save_card(c, seg(lt, d - 2.4, d - 1.8), 860)


def sfx(starts, durs):
    return [(s - 0.15, "whoosh", -28) for s in starts[1:]]


EP = {"voice": "dxb_tax", "lines": LINES, "tempo": 1.0, "lead": 0.2, "gap": 0.35, "tail": 1.0, "cap": DCAP, "motes": False,
      "scenes": [s0, s1, s2, s3, s4, s5], "music": "m05_ambient_piano.mp3", "music_vol": 0.14, "sfx": sfx,
      "keys": ("zero", "income", "tax", "oil", "fees", "salik", "parking", "visas", "licences", "vat", "corporate", "city")}

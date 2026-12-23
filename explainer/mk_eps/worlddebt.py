"""WHAT IF the world had to pay back all its debt by tomorrow? Facts checked 24 Dec 2026:
- IIF Global Debt Monitor (reported 8 Dec 2026, startupfortune.com 9 Dec and piqmarkets.com 8 Dec): global debt a record $372 trillion
  after Q3 2026 (governments, companies, households and banks together).
- IMF World Economic Outlook October 2026 (ceoworld.biz table, 5 Nov 2026): world nominal GDP 2026 about $128.0 trillion.
- UN estimate, World Population Day July 2026 (ahram.org.eg): about 8.3 billion people.
Our maths: 372 / 128 = 2.91 years ("almost three"); 372e12 / 8.3e9 = $44,819 a person ("about 45,000").
No real people, no logos. The three doors are the standard textbook choices (inflation, taxes, more borrowing)."""
import math, random
from mk import *
from mk_eps.trillion import cam, room

LINES = ["What if the world had to pay back all its debt... by tomorrow? 372 trillion dollars.",
         "That's everything governments, companies and families owe. A new record.",
         "Now, the whole world earns about 128 trillion dollars a year.",
         "So every person on Earth would work almost three years... and spend nothing.",
         "That's about 45,000 dollars each. Even a newborn baby.",
         "It can't be paid. So when debt gets too big, there are only three doors.",
         "Print money, and cash buys less. Raise taxes, and pay shrinks. Borrow more, and the bill grows.",
         "Which door will the world pick? Comment PRINT, TAX or BORROW, and send this to a friend."]


def stage(c, g, dim=0.4):
    vgrad(c, 0, 0, W, H, hexc("#141420"), BASE)
    window(c, 90, 330, 900, 900, g, dim); c.set_source_rgba(*BASE, 0.6); c.paint()
    spotlight(c, 540, 0, 1240, 160, 700, g, 0.12)


def stamp(c, s, x, y, lt, t0, col=RED, size=70, rot=-0.08):
    if lt < t0: return
    k = seg(lt, t0, t0 + 0.25); sc = lerp(2.2, 1.0, eout(k)); a = clamp(k * 2)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc)
    font(c, HEAD, size); tw = c.text_extents(s)[4]
    rrect(c, -tw / 2 - 26, -size * 0.85, tw + 52, size * 1.15, 12); c.set_source_rgba(*col, a); c.set_line_width(7); c.stroke()
    text(c, s, 0, size * 0.18, size, col, a)
    c.restore()


def globe(c, x, y, r, g, a=1.0, tint=None):
    """our own plain globe: navy sphere, drifting land patches, turning meridians, rim light"""
    glow(c, x, y, r * 1.5, tint or hexc("#3A5BA8"), 0.22 * a)
    c.save(); c.arc(x, y, r, 0, 2 * math.pi); c.clip()
    gr = cairo.RadialGradient(x - r * 0.35, y - r * 0.35, r * 0.1, x, y, r); gr.add_color_stop_rgba(0, *hexc("#2E4C8E"), a); gr.add_color_stop_rgba(1, *hexc("#0F1A3A"), a)
    c.set_source(gr); c.paint()
    rnd = random.Random(11)
    for i in range(9):   # land patches sliding round
        u = (rnd.random() + g * 0.04) % 1.0; lat = rnd.uniform(-0.6, 0.6)
        px = x + math.sin((u - 0.5) * math.pi) * r; sq = math.cos((u - 0.5) * math.pi)
        c.save(); c.translate(px, y + lat * r); c.scale(max(0.05, sq), 1)
        c.arc(0, 0, rnd.uniform(0.15, 0.3) * r, 0, 2 * math.pi); c.set_source_rgba(*hexc("#4F6E4A"), 0.85 * a * sq); c.fill(); c.restore()
    c.set_source_rgba(*PAPER, 0.12 * a); c.set_line_width(2)
    for k in range(6):
        ph = (k / 6 + g * 0.04) % 1.0; ex = math.cos(ph * math.pi) * r
        c.save(); c.translate(x, y); c.scale(max(0.01, abs(ex) / r), 1); c.arc(0, 0, r, 0, 2 * math.pi); c.restore(); c.stroke()
    for k in (-0.5, 0, 0.5):
        c.save(); c.translate(x, y + k * r); c.scale(1, 0.12); c.arc(0, 0, r * math.sqrt(1 - k * k), 0, 2 * math.pi); c.restore(); c.stroke()
    c.restore()
    c.arc(x, y, r, -1.2, 0.4); c.set_source_rgba(*(tint or GOLD), 0.45 * a); c.set_line_width(6); c.stroke()


def iou(c, x, y, rot, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rrect(c, -60, -40, 120, 80, 6); c.set_source_rgba(*PAPER, a); c.fill()
    c.set_source_rgba(*RED, a); text(c, "IOU", 0, 10, 40, RED, a)
    c.set_source_rgba(*SAGE, 0.6 * a); c.rectangle(-44, 20, 88, 4); c.fill()
    c.restore()


def big_counter(c, v, x, y, size, col, a=1.0):
    s = f"${v:,.0f}T" if v < 1000 else "$372T"
    text(c, s, x, y, size, col, a)


def building(c, kind, x, y, s, a=1.0, g=0):
    c.save(); c.translate(x, y); c.scale(s, s)
    col = hexc("#2B3352")
    if kind == "gov":      # dome + columns
        rrect(c, -110, -120, 220, 120, 6); c.set_source_rgba(*col, a); c.fill()
        c.arc(0, -120, 70, math.pi, 2 * math.pi); c.fill()
        c.set_source_rgba(*PAPER, 0.5 * a)
        for k in range(5): c.rectangle(-90 + k * 42, -105, 14, 95); c.fill()
        c.rectangle(-120, -132, 240, 12); c.fill()
    elif kind == "co":     # tall office tower with lit windows
        rrect(c, -70, -300, 140, 300, 6); c.set_source_rgba(*col, a); c.fill()
        for r_ in range(9):
            for q in range(3):
                on = math.sin(g * 1.3 + r_ * 1.7 + q * 2.1) > -0.4
                c.set_source_rgba(*(GOLD if on else NIGHT), (0.7 if on else 1) * a); c.rectangle(-52 + q * 38, -280 + r_ * 30, 24, 16); c.fill()
    else:                  # family house
        c.move_to(-110, -110); c.line_to(0, -200); c.line_to(110, -110); c.close_path(); c.set_source_rgba(*WINE, a); c.fill()
        rrect(c, -90, -112, 180, 112, 4); c.set_source_rgba(*col, a); c.fill()
        c.set_source_rgba(*GOLD, 0.8 * a); c.rectangle(-60, -85, 40, 34); c.fill(); c.rectangle(25, -60, 36, 60); c.set_source_rgba(*BRONZE, a); c.fill()
    c.restore()


# ---------------- scenes ----------------
def s0(c, lt, d, g):
    # HOOK: buzz rings -> IOUs rain onto the globe -> DUE TOMORROW stamp -> counter races -> $372T card slams with a red flash
    tS, tC = 1.6, d * 0.68
    z = punch(lt, (tS, tC, tC + 0.5), 0.07); sx, sy = shake(lt, tC, tC + 0.45, 14)
    c.save(); apply_punch(c, z, 540, 900, sx, sy)
    stage(c, g, 0.45)
    sag = 18 * ease(seg(lt, 0.4, d))
    globe(c, 540, 915 + sag, 210, g * 3, 1.0, lerp3(GOLD, RED, clamp(seg(lt, tC, tC + 0.4))))
    rings(c, 540, 915, lt, 0.0, 0.7, RED)
    r = random.Random(5)
    for i in range(22):   # IOUs falling and piling on the globe
        t0 = 0.25 + i * 0.12
        if lt < t0: continue
        u = clamp((lt - t0) / 0.55); rx = r.uniform(-180, 180); ry = r.uniform(-10, 40)
        yy = lerp(-100, 715 + ry - abs(rx) * 0.35 + sag, eout(u))
        iou(c, 540 + rx, yy, r.uniform(-0.6, 0.6) + (1 - u) * 3, 0.8)
    stamp(c, "DUE: TOMORROW", 540, 1185, lt, tS, RED, 58)
    c.restore()
    headline(c, "WHAT IF THE WORLD", "PAID ALL ITS DEBT?", RED, lt, y=285)
    if lt > tS + 0.3:
        v = 372 * (seg(lt, tS + 0.3, tC) ** 2) if lt < tC else 372
        k = back(seg(lt, tS + 0.3, tS + 0.6)); a = clamp(seg(lt, tS + 0.3, tS + 0.5))
        c.save(); c.translate(540, 520); c.scale(max(k, 0.02) * 0.85, max(k, 0.02) * 0.85)
        card(c, -270, -100, 540, 200, f"${v:,.0f} TRILLION" if v < 372 else "$372 TRILLION", "OWED  ·  WHOLE WORLD", RED if lt > tC else PAPER, a, 92)
        c.restore()
    flash(c, lt, tS, RED, 0.2); flash(c, lt, tC, RED, 0.3)


def s1(c, lt, d, g):
    stage(c, g, 0.35)
    kinds = [("gov", "GOVERNMENTS", 220, 0.1), ("co", "COMPANIES", 540, 0.9), ("home", "FAMILIES", 860, 1.7)]
    pile = 0
    for kind, nm, x, t0 in kinds:
        k = back(seg(lt, t0, t0 + 0.4)); a = clamp(seg(lt, t0, t0 + 0.25))
        if a <= 0: continue
        building(c, kind, x, 1180 - 40 * (1 - k), 1.0, a, g)
        text(c, nm, x, 1230, 30, PAPER, a, BODY, True, track=2)
        for j in range(4):    # IOUs stream up from each into the pile at the top
            u = ((lt - t0) * 0.9 + j / 4) % 1
            iou(c, lerp(x, 540, u), lerp(950, 640, u) - 80 * math.sin(math.pi * u), 0.3 * math.sin(lt * 4 + j), 0.55, a * (1 - u * 0.4))
        pile += a
    # the pile of debt grows
    h = 30 + 130 * ease(seg(lt, 0.3, d))
    for i in range(int(h // 13)):
        yy = 800 - i * 13; xo = 6 * math.sin(i * 2.3)
        rrect(c, 540 - 130 + xo, yy, 260, 14, 4); c.set_source_rgba(*PAPER, 0.92); c.fill()
        c.set_source_rgba(*RED, 0.7); c.rectangle(540 - 100 + xo, yy + 5, 200, 3); c.fill()
    k = back(seg(lt, 0.0, 0.4))
    c.save(); c.translate(540, 420); c.scale(max(k, 0.02) * 0.8, max(k, 0.02) * 0.8)
    card(c, -240, -95, 480, 190, "$372T", "TOTAL DEBT", RED, clamp(k), 110); c.restore()
    stamp(c, "NEW RECORD", 540, 590, lt, d * 0.75, GOLD, 56)


def s2(c, lt, d, g):
    stage(c, g, 0.3)
    tilt = -0.28 * ease(seg(lt, 0.5, 1.6)) + 0.015 * math.sin(g * 3)
    px, py = 540, 760
    c.set_source_rgba(*BRONZE, 1); c.move_to(px, py); c.line_to(px - 60, 1180); c.line_to(px + 60, 1180); c.close_path(); c.fill()
    rrect(c, 380, 1170, 320, 30, 10); c.fill()
    c.save(); c.translate(px, py); c.rotate(tilt)
    rrect(c, -400, -10, 800, 20, 8); c.set_source_rgba(*GOLD, 1); c.fill()
    pts = []
    for sx in (-1, 1):
        pts.append(c.user_to_device(sx * 380, 0))
    c.restore()
    for i, (x, y) in enumerate(pts):
        c.set_source_rgba(*SAGE, 0.8); c.set_line_width(3)
        c.move_to(x, y); c.line_to(x - 110, y + 180); c.move_to(x, y); c.line_to(x + 110, y + 180); c.stroke()
        c.save(); c.translate(x, y + 180); c.scale(1, 0.3); c.arc(0, 0, 130, 0, math.pi); c.restore()
        c.set_source_rgba(*SAGE, 0.9); c.fill()
        if i == 0:   # debt pan: a heavy stack of IOUs
            for k in range(9): iou(c, x + 6 * math.sin(k * 2), y + 160 - k * 18, 0.05 * math.sin(k * 3), 0.9)
            text(c, "DEBT", x, y + 260, 40, RED, 1)
        else:        # income pan: coins arriving
            n = int(lerp(0, 8, ease(seg(lt, 0.4, d - 0.6))))
            for k in range(n): coin(c, x - 40 + (k % 3) * 40, y + 165 - (k // 3) * 22, 0.3, 1.0)
            text(c, "WORLD INCOME", x, y + 260, 40, LIME, 1)
    v = lerp(0, 128, ease(seg(lt, 0.4, d - 0.6)))
    k = eout(seg(lt, 0.1, 0.5))
    c.save(); c.translate(300, 470); c.scale(0.7, 0.7); card(c, -230, -90, 460, 180, "$372T", "OWED", RED, k, 100); c.restore()
    c.save(); c.translate(780, 470); c.scale(0.7, 0.7); card(c, -230, -90, 460, 180, f"${v:,.0f}T", "EARNED A YEAR", LIME, k, 100); c.restore()


def s3(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.05, 540, 1000)
    room(c, g, 0.45)
    spotlight(c, 360, 0, 1290, 140, 480, g, 0.16)
    sw = math.sin(g * 7)
    person(c, 360, 1290, 1.15, {"arm_r": -1.1 + 0.5 * sw, "fore_r": 1.2 - 0.4 * sw, "arm_l": 1.0 - 0.4 * sw, "fore_l": -1.0,
                                 "look": 0.3, "blink": 1.0 if (g % 2.5) < 0.1 else 0, "smile": -0.4})
    c.restore()
    yrs = 2.91 * ease(seg(lt, 0.3, d - 0.4))
    # calendar pages flipping
    k = eout(seg(lt, 0, 0.3))
    rrect(c, 640, 560, 300, 300, 22); c.set_source_rgba(*PAPER, k); c.fill()
    rrect(c, 640, 560, 300, 80, 22); c.set_source_rgba(*RED, k); c.fill()
    text(c, "YEARS", 790, 620, 40, PAPER, k)
    text(c, f"{yrs:.1f}", 790, 800, 140, BASE, k)
    flip = (lt * 3) % 1
    if yrs < 2.9:
        c.save(); c.translate(790, 640); c.scale(1, max(0.02, 1 - flip)); rrect(c, -150, 0, 300, 40, 4); c.set_source_rgba(*SAGE, 0.6 * k); c.fill(); c.restore()
    # paid back bar
    bx, by, bw = 580, 960, 360
    rrect(c, bx, by, bw, 46, 23); c.set_source_rgba(*PAPER, 0.12); c.fill()
    rrect(c, bx, by, max(46, bw * yrs / 2.91), 46, 23); c.set_source_rgba(*GOLD, 1); c.fill()
    text(c, "DEBT PAID BACK", bx, by - 18, 28, SAGE, 1, BODY, True, align="l", track=2)
    tag(c, "EVERY PERSON ON EARTH", 540, 420, PAPER, k)
    if lt > d * 0.6:
        for i, s in enumerate(("NO FOOD", "NO RENT")):
            t0 = d * 0.6 + i * 0.35
            stamp(c, s, 760, 1090 + i * 110, lt, t0, RED, 50, -0.05 + 0.1 * i)


def baby(c, x, y, s, g, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(0.06 * math.sin(g * 2))
    rrect(c, -70, -40, 140, 90, 40); c.set_source_rgba(*hexc("#8FA6D8"), a); c.fill()
    c.arc(0, -70, 42, 0, 2 * math.pi); c.set_source_rgba(*SKIN, a); c.fill()
    for sx in (-14, 14): c.arc(sx, -72, 4, 0, 2 * math.pi); c.set_source_rgba(*BASE, a); c.fill()
    c.arc(0, -55, 7, 0, math.pi); c.set_source_rgba(*hexc("#7A4A3A"), a); c.set_line_width(3); c.stroke()
    c.restore()


def s4(c, lt, d, g):
    stage(c, g, 0.3)
    # crowd of tiny people fills in, each gets a gold tag; then the camera singles out a baby with a big price tag
    n = int(lerp(0, 120, ease(seg(lt, 0.0, 1.4))))
    for i in range(n):
        col, row = i % 12, i // 12
        x = 130 + col * 70; y = 640 + row * 62
        c.arc(x, y - 18, 10, 0, 2 * math.pi); c.set_source_rgba(*PAPER, 0.5); c.fill()
        rrect(c, x - 13, y - 6, 26, 24, 9); c.fill()
        if (i + int(lt * 8)) % 9 == 0: c.arc(x + 12, y - 28, 5, 0, 2 * math.pi); c.set_source_rgba(*GOLD, 0.9); c.fill()
    k = eout(seg(lt, 0.2, 0.6))
    tag(c, "8.3 BILLION PEOPLE", 540, 560, SAGE, k)
    v = 45000 * ease(seg(lt, 0.3, 1.6))
    kk = back(seg(lt, 0.3, 0.7))
    c.save(); c.translate(540, 420); c.scale(max(kk, 0.02) * 0.85, max(kk, 0.02) * 0.85)
    card(c, -260, -100, 520, 200, f"${v:,.0f}", "ABOUT  ·  EVERY PERSON", GOLD, clamp(kk), 110); c.restore()
    tb = d * 0.55
    if lt > tb:
        a = ease(seg(lt, tb, tb + 0.4))
        c.set_source_rgba(*BASE, 0.6 * a); c.rectangle(0, 600, W, 700); c.fill()
        glow(c, 540, 1020, 260, GOLD, 0.25 * a)
        baby(c, 540, 1100, 1.6 * a, g, a)
        sw = 0.25 * math.sin(lt * 4)
        c.save(); c.translate(660, 930); c.rotate(sw)
        rrect(c, 0, 0, 200, 80, 12); c.set_source_rgba(*GOLD, a); c.fill()
        text(c, "$45,000", 100, 55, 44, BASE, a); c.restore()


def door(c, x, y, label, col, openk, a=1.0, glowk=0.0):
    w, h = 220, 400
    glow(c, x, y + h * 0.95, 160, col, (0.15 + 0.3 * glowk) * a)
    c.set_source_rgba(*col, (0.5 + 0.5 * openk) * a); c.rectangle(x - w / 2, y, w, h); c.fill()
    c.set_source_rgba(*NIGHT, a); c.move_to(x - w / 2, y); c.line_to(x - w / 2 + w * (1 - openk * 0.8), y + 20 * openk)
    c.line_to(x - w / 2 + w * (1 - openk * 0.8), y + h - 20 * openk); c.line_to(x - w / 2, y + h); c.close_path(); c.fill()
    c.set_source_rgba(*BRONZE, a); c.set_line_width(8); c.rectangle(x - w / 2 - 4, y - 4, w + 8, h + 8); c.stroke()
    c.arc(x - w / 2 + w * (1 - openk * 0.8) - 26, y + h / 2, 9, 0, 2 * math.pi); c.set_source_rgba(*GOLD, a); c.fill()
    text(c, label, x, y - 30, 52, col, a)


DOORS = [("PRINT", GOLD, 220), ("TAX", RED, 540), ("BORROW", hexc("#8FA6D8"), 860)]


def s5(c, lt, d, g):
    stage(c, g, 0.25)
    stamp(c, "CAN'T BE PAID", 540, 470, lt, 0.2, RED, 70)
    for i, (nm, col, x) in enumerate(DOORS):
        t0 = d * 0.3 + i * 0.35
        k = back(seg(lt, t0, t0 + 0.4)); a = clamp(seg(lt, t0, t0 + 0.25))
        if a <= 0: continue
        c.save(); c.translate(0, 60 * (1 - k)); door(c, x, 680, nm, col, 0.1 + 0.05 * math.sin(g * 3 + i), a, 0.5 + 0.5 * math.sin(g * 4 + i)); c.restore()
    fo = 1 - ease(seg(lt, d * 0.25, d * 0.35))
    if fo > 0:
        kk = back(seg(lt, 0.0, 0.35)); c.save(); c.translate(540 + 6 * math.sin(lt * 30) * fo, 860); c.scale(max(kk, 0.02) * 0.8, max(kk, 0.02) * 0.8)
        card(c, -240, -95, 480, 190, "$372T", "OWED", RED, fo * clamp(kk), 110); c.restore()
    if lt > d * 0.6:
        text(c, "3", 540, 1260, 90, PAPER, ease(seg(lt, d * 0.6, d * 0.75)))


def s6(c, lt, d, g):
    stage(c, g, 0.2)
    part = d / 3; cur = min(2, int(lt / part)); u = (lt - cur * part) / part
    for i, (nm, col, x) in enumerate(DOORS):
        on = i == cur
        door(c, x, 480, nm, col, ease(seg(u, 0, 0.3)) if on else (1.0 if i < cur else 0.1), 1.0 if on else 0.35, 1.0 if on else 0)
    k = eout(seg(u, 0.05, 0.35))
    y0 = 1010
    if cur == 0:   # printer spits bills; a price tag on a loaf climbs, the bill shrinks
        rrect(c, 120, y0, 260, 130, 16); c.set_source_rgba(*SAGE, k); c.fill()
        for j in range(4):
            v = ((lt * 1.6 + j / 4) % 1)
            bill(c, 250 + v * 60, y0 + 40 - v * 120, 0.2 * j, 0.8, k * (1 - v))
        p = 2.0 + 1.5 * ease(seg(u, 0.3, 0.9))
        rrect(c, 560, y0 + 10, 380, 120, 18); c.set_source_rgba(*NIGHT, 0.95 * k); c.fill()
        text(c, "BREAD", 600, y0 + 85, 40, PAPER, k, align="l")
        text(c, f"${p:.2f}", 900, y0 + 88, 56, RED, k, align="r")
        tag(c, "CASH BUYS LESS", 540, y0 + 210, GOLD, k)
    elif cur == 1:  # pay slip, a tax bite takes a chunk
        pay = 3000 - 450 * ease(seg(u, 0.3, 0.8))
        rrect(c, 250, y0 - 10, 580, 160, 18); c.set_source_rgba(*PAPER, 0.95 * k); c.fill()
        text(c, "PAYSLIP", 290, y0 + 40, 30, SAGE, k, BODY, True, align="l", track=2)
        text(c, f"${pay:,.0f}", 540, y0 + 120, 80, BASE, k)
        stamp(c, "TAX", 740, y0 + 70, u, 0.3, RED, 52, 0.12)
        tag(c, "PAY SHRINKS", 540, y0 + 210, RED, k)
    else:          # debt counter keeps climbing past 372
        v = 372 + 40 * ease(seg(u, 0.2, 0.95))
        c.save(); c.translate(540, y0 + 70); c.scale(0.8, 0.8); card(c, -260, -100, 520, 200, f"${v:,.0f}T", "DEBT", RED, k, 110); c.restore()
        r = random.Random(3)
        for j in range(8):
            t0 = 0.15 + j * 0.08
            if u < t0: continue
            vv = clamp((u - t0) / 0.15); iou(c, r.uniform(150, 930), lerp(900, y0 + 180 + r.uniform(-20, 20), eout(vv)), r.uniform(-0.5, 0.5), 0.6)
        tag(c, "THE BILL GROWS", 540, y0 + 210, PAPER, k)
    tag(c, "EACH DOOR LANDS ON YOU", 540, 330, SAGE)


def s7(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.06, 1.0, 540, 1000)
    room(c, g)
    spotlight(c, 540, 0, 1290, 160, 560, g, 0.2)
    person(c, 540, 1290, 0.95, {"phone": True, "arm_r": -0.35, "fore_r": 1.9, "arm_l": 0.12, "fore_l": -0.1,
                                 "look": 0.5 * math.sin(g * 1.4), "blink": 1.0 if (g % 2.7) < 0.12 else 0, "smile": 0.3})
    c.restore()
    headline(c, "WHICH DOOR", "WILL THE WORLD PICK?", GOLD, lt)
    sel = int(g * 1.6) % 3
    for i, (nm, col, x) in enumerate(DOORS):
        k = back(seg(lt, 0.3 + i * 0.25, 0.7 + i * 0.25)); a = clamp(seg(lt, 0.3 + i * 0.25, 0.5 + i * 0.25))
        if a <= 0: continue
        on = sel == i; xx = 220 + i * 320
        c.save(); c.translate(xx, 560); s_ = max(0.02, k) * (1.08 if on else 1.0); c.scale(s_, s_)
        glow(c, 0, 0, 200, col, (0.25 if on else 0.08) * a)
        rrect(c, -140, -55, 280, 110, 55); c.set_source_rgba(*col, (0.95 if on else 0.35) * a); c.fill()
        text(c, nm, 0, 22, 56, BASE if on else PAPER, a)
        c.restore()
    if lt > d - 2.8:
        k = back(seg(lt, d - 2.8, d - 2.3)); a = clamp(seg(lt, d - 2.8, d - 2.5))
        c.save(); c.translate(540, 1110); c.scale(max(k, 0.02), max(k, 0.02))
        glow(c, 0, 0, 360, GOLD, 0.15 * a)
        rrect(c, -300, -64, 600, 128, 64); c.set_source_rgba(*GOLD, a); c.fill()
        text(c, "COMMENT + SHARE", 0, 22, 60, BASE, a)
        c.restore()


def sfx(starts, durs):
    out = [(s - 0.22, "whoosh", -24) for s in starts[1:]]
    out.append((starts[5] + 0.2, "stomp", -20))
    out.append((starts[4] + 0.3, "coin", -24))
    return out


EP = {"voice": "worlddebt", "lines": LINES, "tempo": 1.05, "lead": 0.25, "gap": 0.2, "tail": 1.2,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m01_tense_cinematic.mp3", "music_vol": 0.16, "sfx": sfx,
      "keys": ("debt", "tomorrow", "record", "earns", "years", "nothing", "baby", "doors", "print", "taxes", "borrow", "tax")}

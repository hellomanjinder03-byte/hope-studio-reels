"""WHAT IF everyone asked the bank for all their money back tomorrow (a bank run). Facts checked 20 Dec 2026:
US commercial bank deposits $19,929.2B (Fed H.8, week ending 2 Dec 2026, seasonally adjusted) -> "about twenty trillion".
Currency in circulation $2,524.3B (FRED WCURCIR, week of 16 Dec 2026) -> "about two and a half trillion"; 2,524 / 19,929 = 12.7% -> 13 cents.
Loans and leases $14,311.7B (same H.8 table) -> "most of the rest was lent out" (14.3T of the other 17.4T).
Silicon Valley Bank, Thu 9 Mar 2023: customers tried to pull $42B in one day (Bloomberg, Fortune, Axios); closed by regulators Fri 10 Mar 2023.
FDIC insures deposits up to $250,000 per depositor, per bank. Our own characters only, no logos."""
import math, random
from mk import *
from mk_eps.trillion import cam, room

LINES = ["What if everyone went to the bank tomorrow... and asked for all their money back?",
         "Americans keep about twenty trillion dollars in their banks.",
         "But all the paper cash that exists is about two and a half trillion. Thirteen cents for every dollar in the bank.",
         "Most of the rest was lent out. Home loans, car loans, business loans.",
         "In 2023, people tried to pull forty two billion dollars out of one bank in a single day. The next day, it was shut down.",
         "So in a real panic, the central bank lends cash to the banks, and deposits are insured up to two hundred fifty thousand dollars.",
         "Your money is safe because we don't all ask at once. Send this to the friend who hides cash under the mattress."]

TOPS = [hexc("#2B3A66"), hexc("#5E7FA8"), hexc("#6E5530"), hexc("#3E5E34"), hexc("#7A3E4D"), hexc("#3A3F4E")]


def bank(c, x, y, w, h, g, a=1.0, closed=0.0, sign="BANK"):
    """classic bank front, base centre (x, y): steps, columns, pediment, doors"""
    c.save()
    glow(c, x, y - h * 0.5, w * 0.8, GOLD, 0.10 * a)
    for k in range(3):   # steps
        rrect(c, x - w / 2 - 30 + k * 14, y - 22 - k * 22, w + 60 - k * 28, 24, 4); c.set_source_rgba(*lerp3(SAGE, BASE, 0.45 + k * 0.08), a); c.fill()
    top = y - h
    c.set_source_rgba(*lerp3(PAPER, SAGE, 0.45), a); c.rectangle(x - w / 2, top + 90, w, h - 156); c.fill()
    c.move_to(x - w / 2 - 30, top + 92); c.line_to(x, top - 10); c.line_to(x + w / 2 + 30, top + 92); c.close_path()
    c.set_source_rgba(*lerp3(PAPER, SAGE, 0.3), a); c.fill()
    text(c, sign, x, top + 76, min(48, w * 0.11), BASE, a)
    # doors (glow inside), closing doors cover the light
    dw = w * 0.26; dy = y - 66 - 200
    c.set_source_rgba(*GOLD, 0.55 * a * (1 - closed)); c.rectangle(x - dw / 2, dy, dw, 200); c.fill()
    for sx in (-1, 1):
        ww = dw / 2 * closed
        c.set_source_rgba(*hexc("#3E2E22"), a); c.rectangle(x + (sx * dw / 2) - (ww if sx > 0 else 0), dy, ww, 200); c.fill()
    n = 6
    for i in range(n):
        cx = x - w / 2 + 30 + i * (w - 60) / (n - 1)
        if abs(cx - x) < dw / 2 + 10: continue
        vgrad(c, cx - 16, top + 100, 32, h - 168, PAPER, lerp3(PAPER, SAGE, 0.6), a, a)
        c.set_source_rgba(*BASE, 0.18 * a); c.rectangle(cx - 4, top + 100, 3, h - 168); c.fill()
    c.restore()


def walker(c, x, y, s, t, i, a=1.0, face=1):
    """small running figure (our own generic person)"""
    sw = math.sin(t * 11 + i)
    person(c, x, y, s, {"top": TOPS[i % len(TOPS)], "hoodie": i % 2 == 0, "arm_r": 0.7 * sw, "fore_r": -0.8, "arm_l": -0.7 * sw, "fore_l": 0.8,
                        "look": 0.6 * face, "lean": 0.12 * face, "hair": ["messy", "slick", "short"][i % 3], "smile": -0.4}, a)


def column(c, x, base, w, h, col, a=1.0, label=None, bills=False):
    """glass column filled to height h with stacked money"""
    glow(c, x, base - h / 2, w * 1.1, col, 0.12 * a)
    for k in range(int(h / 20)):
        rrect(c, x - w / 2 + 6 + (k % 2) * 4, base - 20 - k * 20, w - 12, 18, 6)
        c.set_source_rgba(*lerp3(col, BASE, (k % 3) * 0.12), a); c.fill()
    rrect(c, x - w / 2, base - max(h, 40) - 10, w, max(h, 40) + 10, 18); c.set_source_rgba(*PAPER, 0.35 * a); c.set_line_width(3); c.stroke()
    if label: text(c, label, x, base + 54, 30, SAGE, a, BODY, True, track=2)


def backdrop(c, g, dim=0.35, tint="#141420"):
    vgrad(c, 0, 0, W, H, hexc(tint), BASE)
    window(c, 90, 330, 900, 900, g, dim); c.set_source_rgba(*BASE, 0.6); c.paint()
    spotlight(c, 540, 0, 1240, 160, 680, g, 0.12)


def pop(c, lt, t0, x, y, draw, dur=0.4):
    if lt < t0: return
    k = back(seg(lt, t0, t0 + dur)); a = clamp(seg(lt, t0, t0 + dur * 0.6))
    c.save(); c.translate(x, y); c.scale(max(k, 0.02), max(k, 0.02)); draw(c, a); c.restore()


# ---------------- scenes ----------------
def s0(c, lt, d, g):
    # HOOK: crowd sprints in from both sides (new runners every 0.3 s), queue piles up, a teller's drawer slams EMPTY,
    # withdrawals counter rolls, cash bursts, red flash on "all their money back"
    tE = d - 1.4
    z = punch(lt, (0.35, 1.2, tE), 0.06); sx, sy = shake(lt, tE, tE + 0.45, 12)
    c.save(); apply_punch(c, z, 540, 1000, sx, sy)
    c.save(); cam(c, lt, d, 1.0, 1.1, 540, 1050)
    vgrad(c, 0, 0, W, H, hexc("#0B1226"), BASE)
    city(c, 0, 380, W, 700, g, 0.55)
    floor(c, 1230, hexc("#16151D"))
    spotlight(c, 540, 0, 1230, 160, 700, g, 0.16 + 0.1 * clamp(seg(lt, tE, tE + 0.2)))
    bank(c, 540, 1230, 640, 600, g, 1.0, ease(seg(lt, tE, tE + 0.35)))
    # runners
    for i in range(14):
        t0 = 0.05 + i * 0.22; side = -1 if i % 2 == 0 else 1
        u = ease(seg(lt, t0, t0 + 1.3))
        if lt < t0: continue
        qx = 540 + side * (120 + (i // 2) * 62)
        x = lerp(540 + side * 720, qx, u)
        walker(c, x, 1290 + (i % 3) * 14, 0.44 + (i % 3) * 0.02, g + i, i, 1.0, -side)
    c.restore()
    burst(c, lt, tE + 0.1, 540, 1000, 20, 6, "bill", spread=850, up=1300)
    c.restore()
    headline(c, "WHAT IF EVERYONE", "WANTS IT BACK?", RED, lt)
    # live counter of withdrawal requests
    v = 2e7 * (seg(lt, 0.3, d) ** 2.2) * 1e6
    a = eout(seg(lt, 0.3, 0.6))
    tag(c, "WITHDRAWALS REQUESTED  " + ("${:,.1f} TRILLION".format(v / 1e12) if v >= 1e12 else "${:,.0f}B".format(v / 1e9) if v >= 1e9 else "${:,.0f}M".format(v / 1e6)), 540, 520, RED if lt > tE else PAPER, a)
    flash(c, lt, tE, RED, 0.22)


def s1(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.06, 540, 950)
    backdrop(c, g, 0.4)
    c.restore()
    v = 20e12 * ease(seg(lt, 0.25, d - 0.5))
    h = 560 * v / 20e12
    column(c, 540, 1180, 300, h, GOLD, 1.0, "U.S. BANK DEPOSITS")
    # new bills dropping into the column every 0.3 s
    for i in range(int(d / 0.3)):
        t0 = 0.2 + i * 0.3; u = seg(lt, t0, t0 + 0.4)
        if 0 < u < 1: bill(c, 540 + 60 * math.sin(i * 2.3), lerp(480, 1160 - h, u * u), math.sin(i + lt * 4) * 0.8, 0.9, 1 - u * 0.3)
    k = eout(seg(lt, 0, 0.35))
    text(c, "${:,.1f} TRILLION".format(v / 1e12) if v < 19.95e12 else "$20 TRILLION", 540, 330, 104, GOLD, k)
    text(c, "SITTING IN AMERICA'S BANKS", 540, 400, 32, SAGE, k, BODY, True, track=3)


def s2(c, lt, d, g):
    backdrop(c, g, 0.3)
    tC = d * 0.55
    p = ease(seg(lt, 0.4, 2.4))
    column(c, 330, 1160, 240, 560, GOLD, 1.0, "IN THE BANK")
    text(c, "$20T", 330, 560, 72, GOLD, 1)
    hc = 560 * 2.52 / 19.93 * p
    column(c, 750, 1160, 240, hc, hexc("#7FA86A"), 1.0, "ALL PAPER CASH")
    text(c, "${:,.1f}T".format(2.52 * p) if p < 0.999 else "$2.5T", 750, 1160 - max(hc, 40) - 40, 72, hexc("#9FC48A"), clamp(p * 3))
    # bills piling on the cash column, one every 0.25 s
    for i in range(8):
        t0 = 0.4 + i * 0.25; u = seg(lt, t0, t0 + 0.35)
        if 0 < u < 1: bill(c, 750 + 30 * math.sin(i * 1.7), lerp(560, 1150 - hc, u * u), 0.4 * math.sin(i + lt * 5), 0.9)
    if lt > tC:
        def dr(c, a):
            glow(c, 0, 0, 340, GOLD, 0.16 * a)
            rrect(c, -330, -100, 660, 200, 30); c.set_source_rgba(*NIGHT, 0.95 * a); c.fill_preserve(); c.set_source_rgba(*GOLD, a); c.set_line_width(3); c.stroke()
            coin(c, -230, -4, lt * 5, 2.2, a)
            text(c, "13¢", -60, 40, 110, GOLD, a, align="l")
            text(c, "PER $1 IN THE BANK", 30, 80, 24, SAGE, a, BODY, True, track=2)
        pop(c, lt, tC, 540, 360, dr)
    else:
        text(c, "PAPER CASH VS BANK BALANCES", 540, 360, 36, PAPER, eout(seg(lt, 0, 0.4)), BODY, True, track=3)


def house(c, x, y, s, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(*PAPER, a); c.rectangle(-60, -70, 120, 70); c.fill()
    c.move_to(-75, -68); c.line_to(0, -128); c.line_to(75, -68); c.close_path(); c.set_source_rgba(*RED, a); c.fill()
    c.set_source_rgba(*GOLD, a); c.rectangle(-40, -52, 26, 24); c.fill(); c.rectangle(14, -52, 26, 24); c.fill()
    c.set_source_rgba(*hexc("#3E2E22"), a); c.rectangle(-12, -40, 24, 40); c.fill()
    c.restore()


def car(c, x, y, s, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -80, -50, 160, 38, 14); c.set_source_rgba(*hexc("#5E7FA8"), a); c.fill()
    c.move_to(-46, -50); c.line_to(-26, -84); c.line_to(30, -84); c.line_to(52, -50); c.close_path(); c.fill()
    c.set_source_rgba(*PAPER, 0.7 * a); c.move_to(-36, -52); c.line_to(-22, -76); c.line_to(0, -76); c.line_to(0, -52); c.close_path(); c.fill()
    c.move_to(8, -52); c.line_to(8, -76); c.line_to(26, -76); c.line_to(42, -52); c.close_path(); c.fill()
    for wx in (-46, 46):
        c.arc(wx, -12, 18, 0, 6.2832); c.set_source_rgba(*BASE, a); c.fill(); c.arc(wx, -12, 8, 0, 6.2832); c.set_source_rgba(*SAGE, a); c.fill()
    c.set_source_rgba(*GOLD, a); c.arc(76, -38, 6, 0, 6.2832); c.fill()
    c.restore()


def shop(c, x, y, s, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(*SAGE, a); c.rectangle(-70, -110, 140, 110); c.fill()
    for k in range(6):
        c.set_source_rgba(*(RED if k % 2 else PAPER), a); c.move_to(-76 + k * 25.3, -110); c.line_to(-76 + (k + 1) * 25.3, -110); c.line_to(-76 + (k + 1) * 25.3, -84); c.line_to(-76 + k * 25.3, -84); c.close_path(); c.fill()
    c.set_source_rgba(*GOLD, 0.8 * a); c.rectangle(-56, -70, 60, 46); c.fill()
    c.set_source_rgba(*hexc("#3E2E22"), a); c.rectangle(18, -70, 34, 70); c.fill()
    c.restore()


def s3(c, lt, d, g):
    backdrop(c, g, 0.3)
    times = [d * 0.42, d * 0.58, d * 0.74]
    left = 560 * (1 - 0.72 * ease(seg(lt, 0.3, times[2] + 0.4)))
    column(c, 540, 1180, 260, left, GOLD, 1.0, "THE REST")
    text(c, "LENT OUT", 540, 330, 110, GOLD, eout(seg(lt, 0, 0.4)))
    text(c, "$14.3 TRILLION IN LOANS", 540, 400, 32, SAGE, eout(seg(lt, 0.4, 0.8)), BODY, True, track=3)
    spots = [(210, 860, house, "HOME"), (860, 860, car, "CAR"), (540, 660, shop, "BUSINESS")]
    for i, (tx, ty, fn, lab) in enumerate(spots):
        t0 = times[i]
        # stream of bills flying from the column to the target, starting just before the word
        for j in range(6):
            u = seg(lt, t0 - 0.5 + j * 0.12, t0 - 0.05 + j * 0.12)
            if 0 < u < 1:
                bx, by = lerp(540, tx, ease(u)), lerp(1180 - left, ty - 60, ease(u)) - 120 * math.sin(math.pi * u)
                bill(c, bx, by, u * 6, 0.6)
        def dr(c, a, fn=fn, lab=lab):
            glow(c, 0, -60, 170, GOLD, 0.15 * a); fn(c, 0, 0, 1.5, a)
            text(c, lab + " LOANS", 0, 50, 30, PAPER, a, BODY, True, track=2)
        pop(c, lt, t0, tx, ty, dr)


def s4(c, lt, d, g):
    tN = d * 0.7
    shut = ease(seg(lt, tN, tN + 0.4))
    c.save(); cam(c, lt, d, 1.0, 1.07, 540, 950)
    vgrad(c, 0, 0, W, H, hexc("#0B1226"), BASE)
    city(c, 0, 420, W, 640, g, 0.45)
    floor(c, 1180, hexc("#16151D"))
    spotlight(c, 540, 0, 1180, 160, 640, g, 0.14 * (1 - shut) + 0.05)
    bank(c, 540, 1180, 560, 520, g, 1.0, shut, "ONE BANK")
    # stream of money leaving through the doors toward the camera before the shutdown
    if lt < tN:
        for j in range(18):
            u = ((lt * 1.4 + j / 18) % 1)
            bill(c, 540 + (j % 5 - 2) * 80 * u, lerp(1050, 1350, u), j + u * 5, 0.5 + 0.6 * u, 0.9 * (1 - u))
    c.restore()
    tag(c, "2023  ·  ONE DAY", 540, 230, PAPER)
    v = max(1e9, 42e9 * ease(seg(lt, 0.3, tN - 0.3)))
    k = eout(seg(lt, 0.2, 0.5))
    text(c, "${:,.0f} BILLION".format(v / 1e9), 540, 360, 110, RED, k)
    text(c, "ASKED FOR IN ONE DAY", 540, 430, 32, SAGE, k * (1 - clamp(seg(lt, tN, tN + 0.2))), BODY, True, track=3)
    clock(c, 830, 600, 70, 9 * 3600 + lt * 7000, k)
    if lt > tN:
        def dr(c, a):
            glow(c, 0, 0, 360, RED, 0.25 * a)
            rrect(c, -260, -70, 520, 140, 24); c.set_source_rgba(*WINE, 0.5 * a); c.fill_preserve(); c.set_source_rgba(*RED, a); c.set_line_width(5); c.stroke()
            text(c, "CLOSED", 0, 34, 100, RED, a)
        pop(c, lt, tN, 540, 860, dr)
        text(c, "THE NEXT DAY", 540, 500, 34, PAPER, clamp(seg(lt, tN + 0.3, tN + 0.6)), BODY, True, track=3)
    flash(c, lt, tN, RED, 0.2)


def shield(c, x, y, s, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    glow(c, 0, 0, 260, LIME, 0.18 * a)
    c.move_to(0, -170); c.curve_to(90, -130, 150, -140, 170, -130); c.curve_to(170, 20, 120, 120, 0, 190)
    c.curve_to(-120, 120, -170, 20, -170, -130); c.curve_to(-150, -140, -90, -130, 0, -170); c.close_path()
    c.set_source_rgba(*NIGHT, 0.95 * a); c.fill_preserve(); c.set_source_rgba(*LIME, a); c.set_line_width(8); c.stroke()
    c.restore()


def s5(c, lt, d, g):
    tD = d * 0.5
    backdrop(c, g, 0.3, "#111A16" if lt > tD else "#141420")
    k = eout(seg(lt, 0, 0.4))
    text(c, "THE SAFETY NET", 540, 300, 96, LIME, k)
    if lt < tD + 0.3:
        a = 1 - clamp(seg(lt, tD, tD + 0.3))
        bank(c, 250, 1080, 380, 330, g, a, 0, "CENTRAL BANK")
        bank(c, 820, 1080, 260, 300, g, a, 0, "YOUR BANK")
        for j in range(10):     # cash pipeline from the central bank to your bank
            u = ((lt * 1.2 + j / 10) % 1)
            if lt > 0.5: bill(c, lerp(330, 760, u), 820 - 120 * math.sin(math.pi * u), u * 3, 0.6, a)
        text(c, "LENDS CASH", 540, 600, 44, PAPER, a * eout(seg(lt, 0.6, 1.0)), BODY, True, track=3)
    else:
        def dr(c, a):
            shield(c, 0, 0, 1.3, a)
            text(c, "$250,000", 0, 10, 96, LIME, a)
            text(c, "INSURED", 0, 70, 36, PAPER, a, BODY, True, track=4)
        pop(c, lt, tD + 0.2, 540, 820, dr, 0.45)
        text(c, "PER PERSON, PER BANK", 540, 1130, 32, SAGE, clamp(seg(lt, tD + 0.8, tD + 1.2)), BODY, True, track=3)
        rings(c, 540, 820, lt, tD + 0.3, tD + 1.3, LIME)


def mattress(c, x, y, a=1.0, lift=0.0):
    rrect(c, x - 260, y - 40, 520, 50, 12); c.set_source_rgba(*hexc("#5A4330"), a); c.fill()
    rrect(c, x - 250, y - 110 - lift, 500, 80, 26); c.set_source_rgba(*PAPER, 0.9 * a); c.fill()
    c.set_source_rgba(*SAGE, 0.6 * a); c.set_line_width(3)
    for k in range(6): c.move_to(x - 210 + k * 84, y - 100 - lift); c.line_to(x - 210 + k * 84, y - 40 - lift); c.stroke()


def s6(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.06, 1.0, 540, 1000)
    room(c, g)
    spotlight(c, 400, 0, 1290, 160, 560, g, 0.2)
    lift = 22 * abs(math.sin(lt * 3)) * (lt > 1.0)
    for j in range(5):   # bills peeking out and wiggling under the mattress
        bill(c, 600 + j * 70, 1190 - lift * 0.5, 0.3 * math.sin(lt * 4 + j), 0.8)
    mattress(c, 700, 1290, 1.0, lift)
    person(c, 300, 1290, 1.2, {"arm_r": 0.5 + 0.2 * math.sin(lt * 3), "fore_r": -0.9, "arm_l": -0.4, "fore_l": 0.8, "smile": 0.7, "look": 0.6,
                                "blink": 1.0 if (g % 2.6) < 0.1 else 0})
    c.restore()
    headline(c, "SAFE, BECAUSE WE", "DON'T ALL ASK AT ONCE", GOLD, lt)
    if lt > d - 3.0:
        def dr(c, a):
            glow(c, 0, 0, 360, GOLD, 0.15 * a)
            rrect(c, -280, -64, 560, 128, 64); c.set_source_rgba(*GOLD, a); c.fill(); text(c, "SAVE + SHARE", 0, 22, 60, BASE, a)
        pop(c, lt, d - 3.0, 540, 560, dr, 0.5)


def sfx(starts, durs):
    out = [(s - 0.22, "whoosh", -24) for s in starts[1:]]
    out.append((starts[4] + durs[4] * 0.7, "stomp", -27))
    out.append((starts[5] + durs[5] * 0.5 + 0.2, "chest", -28))
    return out


EP = {"voice": "bankrun", "lines": LINES, "tempo": 1.05, "lead": 0.25, "gap": 0.2, "tail": 1.2,
      "scenes": [s0, s1, s2, s3, s4, s5, s6], "music": "m01_tense_cinematic.mp3", "music_vol": 0.16, "sfx": sfx,
      "keys": ("everyone", "all", "trillion", "thirteen", "lent", "billion", "shut", "insured", "safe", "mattress")}

"""WHAT IF you had $1 trillion and 24 hours to spend it. Facts checked 18 Dec 2026: Salvator Mundi $450.3M (Christie's 2017, record),
Gulfstream G700 list ~$79M, Icon of the Seas ~$2B to build. 365 x 79M = 28.8B; +20B ships +0.45B = 49.3B (4.9%). 1e12 / 86,400 s = $11,574,074 a second."""
import math, random
from mk import *

LINES = ["What if you had one trillion dollars... and only 24 hours to spend all of it?",
         "No giving it away. No investing. Whatever is left at midnight, you lose.",
         "Easy. You start with the most expensive painting ever sold. 450 million dollars.",
         "Then a private jet for every day of the year. 365 jets. About 29 billion.",
         "Ten of the biggest cruise ships on Earth. Two billion each.",
         "You check your balance. You've spent 49 billion. Not even five percent.",
         "Here's the problem. To hit zero, you have to spend eleven and a half million dollars every second. For 24 hours. Even while you sleep.",
         "So what are you buying first? Comment it below, and send this to the friend who'd blow it all in an hour."]


def cam(c, lt, d, z0=1.0, z1=1.07, cx=540, cy=900, dx=0, dy=0):
    k = ease(lt / max(d, 0.1)); z = lerp(z0, z1, k)
    c.translate(cx + dx * k, cy + dy * k); c.scale(z, z); c.translate(-cx, -cy)


def room(c, g, dim=1.0):
    vgrad(c, 0, 0, W, H, lerp3(NIGHT, NAVY, 0.25), BASE)
    window(c, 120, 330, 840, 760, g, dim)
    floor(c, 1290)
    # wall trim + skirting
    c.set_source_rgba(*BRONZE, 0.25 * dim); c.rectangle(0, 1270, W, 6); c.fill()


# ---------------- scenes ----------------
def s0(c, lt, d, g):
    # HOOK, a new beat every ~0.5 s: buzz -> phone flies up -> balance rolls to $1T -> punch + cash rain + jump -> 24h countdown
    z = punch(lt, (1.75, 2.6, 3.3), 0.07); sx, sy = shake(lt, 1.75, 2.2, 12)
    c.save(); apply_punch(c, z, 540, 900, sx, sy)
    c.save(); cam(c, lt, d, 1.0, 1.1, 540, 1000)
    room(c, g)
    spotlight(c, 540, 0, 1290, 160, 560, g, 0.20 + 0.12 * clamp(seg(lt, 1.7, 2.0)))
    jump = math.sin(math.pi * seg(lt, 1.8, 2.25)) * 70 + math.sin(math.pi * seg(lt, 2.4, 2.8)) * 35
    up = ease(seg(lt, 1.7, 1.95))
    buzz = 4 * math.sin(lt * 80) if lt < 0.6 else 0
    person(c, 540, 1290 - jump, 1.33, {"phone": up < 0.5, "arm_r": lerp(-0.35, 2.4, up) + 0.18 * math.sin(g * 9) * up, "fore_r": lerp(1.9 + buzz * 0.02, 0.6, up),
                                        "arm_l": lerp(0.12, -2.4, up) - 0.18 * math.sin(g * 9) * up, "fore_l": lerp(-0.1, -0.6, up),
                                        "look": 0.25 * math.sin(g * 1.3), "blink": 1.0 if (g % 2.3) < 0.1 else 0, "smile": 0.2 + 0.8 * up})
    rings(c, 610, 1000, lt, 0.0, 0.6)
    c.restore()
    rain(c, lt, 1.8, 30, 3, "bill")
    c.restore()
    headline(c, "WHAT IF YOU HAD", "$1 TRILLION?", GOLD, lt)
    # phone rises to the camera with the balance rolling up
    k_in = back(seg(lt, 0.35, 0.8)); k_out = ease(seg(lt, 1.55, 1.85))
    if 0.35 < lt < 1.85:
        bal = 1e12 * (seg(lt, 0.6, 1.3) ** 3)
        def scr(c, x, y, w, h, a):
            vgrad(c, x, y, w, h, hexc("#10121C"), hexc("#090A10"))
            text(c, "BALANCE", x + w / 2, y + 150, 30, SAGE, a, BODY, True, track=4)
            text(c, ("$1 TRILLION" if bal >= 0.9995e12 else f"${bal/1e9:,.0f}B" if bal >= 1e9 else f"${bal/1e6:,.0f}M" if bal >= 1e6 else f"${bal:,.0f}"), x + w / 2, y + 290, 72, GOLD, a)
            text(c, "$" + f"{bal:,.0f}", x + w / 2, y + 350, 24, PAPER, 0.7 * a, BODY, True)
            pk = eout(seg(lt, 0.75, 1.0)); rrect(c, x + 24, y + 40 + 30 * (1 - pk), w - 48, 70, 16); c.set_source_rgba(*PAPER, 0.12 * a * pk); c.fill()
            text(c, "+ DEPOSIT RECEIVED", x + w / 2, y + 84 + 30 * (1 - pk), 22, LIME, a * pk, BODY, True, track=2)
        phone(c, 540 + 700 * k_out, lerp(1250, 880, k_in) + 200 * k_out, 400, clamp(k_in) * (1 - k_out), scr, 0.05 * math.sin(lt * 6) - 0.5 * k_out)
    # 24 hour countdown slams in on "only 24 hours"
    t24 = d - 1.9
    if lt > t24:
        k = back(seg(lt, t24, t24 + 0.35)); a = clamp(seg(lt, t24, t24 + 0.2))
        secs = max(0, 86400 - (lt - t24) * 9000)
        hh, mm, ss = int(secs // 3600), int(secs % 3600 // 60), int(secs % 60)
        c.save(); c.translate(540, 510); c.scale(max(k, 0.02) * 0.8, max(k, 0.02) * 0.8)
        glow(c, 0, 0, 300, RED, 0.25 * a * (0.7 + 0.3 * math.sin(lt * 12)))
        rrect(c, -230, -70, 460, 140, 24); c.set_source_rgba(*NIGHT, 0.92 * a); c.fill_preserve(); c.set_source_rgba(*RED, a); c.set_line_width(4); c.stroke()
        text(c, f"{hh:02d}:{mm:02d}:{ss:02d}", 0, 34, 92, RED, a)
        c.restore()
    flash(c, lt, 1.75, GOLD, 0.3); flash(c, lt, t24, RED, 0.2)


def s1(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.04, 1.0, 540, 900)
    room(c, g, 0.55)
    c.restore()
    c.set_source_rgba(*BASE, 0.55); c.paint()
    headline(c, None, "THE RULES", PAPER, lt, y=210)
    clock(c, 540, 540, 120, 2 + lt * 900, eout(seg(lt, 0, 0.4)))
    rows = [("GIVE IT AWAY", 0.2), ("INVEST IT", 1.0)]
    for i, (s, t0) in enumerate(rows):
        k = back(seg(lt, t0, t0 + 0.45)); a = clamp(seg(lt, t0, t0 + 0.3))
        y = 780 + i * 150; x = 540 + 60 * (1 - k)
        rrect(c, x - 330, y, 660, 118, 24); c.set_source_rgba(*NIGHT, 0.95 * a); c.fill_preserve(); c.set_source_rgba(*PAPER, 0.25 * a); c.set_line_width(2); c.stroke()
        text(c, s, x - 280, y + 80, 56, PAPER, a, align="l")
        kx = eout(seg(lt, t0 + 0.35, t0 + 0.6))
        c.set_source_rgba(*RED, a); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND)
        cx_, cy_ = x + 250, y + 59
        c.move_to(cx_ - 28, cy_ - 28); c.line_to(cx_ - 28 + 56 * kx, cy_ - 28 + 56 * kx); c.stroke()
        if kx > 0.5: c.move_to(cx_ + 28, cy_ - 28); c.line_to(cx_ + 28 - 56 * (kx - 0.5) * 2, cy_ - 28 + 56 * (kx - 0.5) * 2); c.stroke()
    k = back(seg(lt, 2.2, 2.7)); a = clamp(seg(lt, 2.2, 2.5))
    if a > 0:
        c.save(); c.translate(540, 1170); c.scale(max(k, 0.02), max(k, 0.02))
        glow(c, 0, 0, 420, RED, 0.18 * a)
        rrect(c, -340, -70, 680, 140, 26); c.set_source_rgba(*WINE, 0.35 * a); c.fill_preserve(); c.set_source_rgba(*RED, a); c.set_line_width(4); c.stroke()
        text(c, "MIDNIGHT: THE REST IS GONE", 0, 22, 52, RED, a)
        c.restore()


def painting(c, x, y, w, h, g):
    # frame
    rrect(c, x - 34, y - 34, w + 68, h + 68, 8); c.set_source_rgb(*BRONZE); c.fill()
    rrect(c, x - 22, y - 22, w + 44, h + 44, 6); c.set_source_rgb(*GOLD); c.fill()
    c.set_source_rgba(*BASE, 0.35); c.set_line_width(3); c.rectangle(x - 10, y - 10, w + 20, h + 20); c.stroke()
    c.save(); c.rectangle(x, y, w, h); c.clip()
    vgrad(c, x, y, w, h * 0.62, hexc("#2A3A5E"), hexc("#C98B55"))
    vgrad(c, x, y + h * 0.62, w, h * 0.38, hexc("#3B2E2A"), hexc("#17120F"))
    glow(c, x + w * 0.62, y + h * 0.55, 110, hexc("#F3C77A"), 0.9)
    c.arc(x + w * 0.62, y + h * 0.56, 46, 0, 2 * math.pi); c.set_source_rgba(*hexc("#F7DDA0"), 1); c.fill()
    rnd = random.Random(4)
    for i in range(70):   # brush strokes
        yy = y + h * (0.62 + rnd.random() * 0.36); xx = x + rnd.random() * w
        c.set_source_rgba(*rnd.choice([hexc("#5A4234"), hexc("#7B5A3E"), hexc("#2C211C")]), 0.6)
        c.set_line_width(rnd.uniform(4, 10)); c.move_to(xx, yy); c.line_to(xx + rnd.uniform(30, 90), yy + rnd.uniform(-6, 6)); c.stroke()
    for i in range(3):   # hills
        c.move_to(x, y + h * (0.6 + i * 0.05))
        for k in range(9): c.line_to(x + w * k / 8, y + h * (0.6 + i * 0.05) - 30 * math.sin(k * 0.9 + i * 2))
        c.line_to(x + w, y + h); c.line_to(x, y + h); c.close_path(); c.set_source_rgba(*lerp3(hexc("#2E2520"), hexc("#5B4434"), i / 2), 0.75); c.fill()
    c.restore()
    g2 = cairo.LinearGradient(x, y, x + w, y + h); g2.add_color_stop_rgba(0, 1, 1, 1, 0.10); g2.add_color_stop_rgba(0.5, 1, 1, 1, 0); c.set_source(g2); c.rectangle(x, y, w, h); c.fill()


def s2(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.09, 540, 820)
    vgrad(c, 0, 0, W, H, hexc("#1B1A24"), BASE)
    c.set_source_rgba(*BRONZE, 0.18); c.rectangle(0, 1120, W, 4); c.fill()
    floor(c, 1300, hexc("#16151D"))
    spotlight(c, 540, 0, 1300, 140, 760, g, 0.17)
    painting(c, 290, 560, 500, 600, g)
    # rope barrier
    for px in (230, 850):
        c.set_source_rgb(*BRONZE); c.rectangle(px - 7, 1210, 14, 110); c.fill(); c.arc(px, 1206, 14, 0, 2 * math.pi); c.fill()
    c.set_source_rgba(*WINE, 1); c.set_line_width(10); c.move_to(230, 1222); c.curve_to(400, 1290, 680, 1290, 850, 1222); c.stroke()
    c.restore()
    tag(c, "BALANCE  " + ("$999.5B" if lt > 2.9 else "$1,000B"), 540, 260, GOLD if lt > 2.9 else SAGE)
    if lt > 0.6:
        k = eout(seg(lt, 0.6, 1.1)); tag(c, "MOST EXPENSIVE PAINTING EVER SOLD", 540, 420 + 16 * (1 - k), PAPER, k)
    if lt > 2.7:
        k = back(seg(lt, 2.7, 3.2)); a = clamp(seg(lt, 2.7, 3.0))
        c.save(); c.translate(780, 1080); c.rotate(-0.06); c.scale(max(k, 0.02), max(k, 0.02))
        card(c, -190, -95, 380, 190, "$450.3M", "SOLD  ·  2017", GOLD, a, 96); c.restore()


def jet(c, x, y, s, a=1.0, body=PAPER):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.save(); c.scale(1, 0.16); glow(c, 0, 210, 120, (0, 0, 0), 0.5 * a); c.restore()
    c.move_to(-120, 0); c.curve_to(-120, -22, -90, -26, -40, -26); c.line_to(70, -26); c.curve_to(110, -26, 130, -14, 140, 0)
    c.curve_to(128, 12, 100, 18, 60, 18); c.line_to(-100, 18); c.curve_to(-116, 16, -120, 8, -120, 0); c.close_path()
    c.set_source_rgba(*body, a); c.fill()
    c.move_to(-90, -24); c.line_to(-128, -80); c.line_to(-104, -80); c.line_to(-60, -24); c.close_path(); c.set_source_rgba(*body, a); c.fill()
    c.move_to(-20, 6); c.line_to(-70, 44); c.line_to(-40, 44); c.line_to(30, 6); c.close_path(); c.set_source_rgba(*lerp3(body, BASE, 0.25), a); c.fill()
    c.set_source_rgba(*GOLD, a); c.rectangle(-112, 2, 238, 5); c.fill()
    for i in range(7):
        c.arc(-30 + i * 16, -10, 4.5, 0, 2 * math.pi); c.set_source_rgba(*NAVY, a); c.fill()
    c.move_to(118, -14); c.curve_to(126, -12, 132, -6, 134, -2); c.set_source_rgba(*NAVY, a); c.set_line_width(5); c.stroke()
    c.restore()


def s3(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.06, 540, 900, 0, -20)
    vgrad(c, 0, 0, W, 900, hexc("#0B1226"), NAVY)
    glow(c, 820, 420, 300, hexc("#2C3A6E"), 0.6)
    city(c, 0, 520, W, 300, g, 0.6)
    vgrad(c, 0, 820, W, H - 820, hexc("#14172A"), BASE)
    for i in range(14):   # runway lights in perspective
        k = i / 13; y = 830 + (k ** 1.7) * 760; sp = lerp(40, 520, k ** 1.7)
        for sx in (-1, 1): glow(c, 540 + sx * sp, y, 10 + 14 * k, GOLD, 0.7)
    n = int(lerp(1, 365, ease(seg(lt, 0.6, d - 0.5))))
    shown = 0
    for r_ in range(9):              # rows from back to front
        k = r_ / 8; y = 880 + (k ** 1.5) * 330; s = lerp(0.11, 0.55, k ** 1.5); cols = int(lerp(18, 5, k))
        for q in range(cols):
            idx = (8 - r_) * 18 + q
            if idx >= n: continue
            x = 540 + (q - (cols - 1) / 2) * (1080 / cols) * 0.95
            jet(c, x, y, s, 0.95)
    c.restore()
    k = eout(seg(lt, 0.3, 0.8))
    text(c, f"{n}", 540, 330, 190, PAPER, k)
    text(c, "JETS · ONE FOR EVERY DAY", 540, 400, 34, SAGE, k, BODY, True, track=2)
    if lt > d * 0.62:
        k = back(seg(lt, d * 0.62, d * 0.62 + 0.45)); a = clamp(seg(lt, d * 0.62, d * 0.62 + 0.3))
        c.save(); c.translate(540, 510); c.scale(max(k, 0.02) * 0.8, max(k, 0.02) * 0.8); card(c, -230, -80, 460, 160, "$28.8B", "365 × $79M", GOLD, a, 88); c.restore()


def ship(c, x, y, s, g, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-300, -40); c.line_to(300, -40); c.line_to(270, 40); c.line_to(-280, 40); c.close_path(); c.set_source_rgba(*PAPER, a); c.fill()
    c.set_source_rgba(*NAVY, a); c.rectangle(-280, 22, 552, 16); c.fill()
    for i, (w_, h_) in enumerate([(520, 36), (460, 32), (380, 30), (280, 26)]):
        yy = -40 - (i + 1) * h_
        rrect(c, -w_ / 2 - 20, yy, w_, h_ + 2, 6); c.set_source_rgba(*lerp3(PAPER, SAGE, 0.15 * i), a); c.fill()
        for k in range(int(w_ / 14)):
            on = (k * 7 + i * 3) % 5 != 0
            c.set_source_rgba(*(GOLD if on else NAVY), (0.9 if on else 0.6) * a); c.rectangle(-w_ / 2 - 12 + k * 14, yy + 10, 8, 10); c.fill()
    rrect(c, 60, -250, 50, 70, 8); c.set_source_rgba(*RED, a); c.fill()
    c.restore()
    c.save(); c.translate(x, y + 48 * s); c.scale(s, s * 0.25)   # reflection
    for k in range(5):
        c.set_source_rgba(*GOLD, 0.12 * a); c.rectangle(-260 + 40 * math.sin(g * 1.5 + k), k * 40, 520, 10); c.fill()
    c.restore()


def s4(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.06, 540, 900, -20, 0)
    vgrad(c, 0, 0, W, 980, hexc("#0B1226"), hexc("#22305A"))
    glow(c, 860, 640, 90, PAPER, 0.9); c.arc(860, 640, 46, 0, 2 * math.pi); c.set_source_rgba(*PAPER, 1); c.fill()
    vgrad(c, 0, 980, W, H - 980, hexc("#101830"), BASE)
    for k in range(40):
        y = 990 + k * 22; c.set_source_rgba(*PAPER, 0.05); c.rectangle(0, y, W, 2); c.fill()
    glow(c, 860, 1080, 220, PAPER, 0.10)
    n = int(lerp(1, 10, ease(seg(lt, 0.4, d - 0.6))))
    slots = [(i % 5, i // 5) for i in range(10)]
    for i in reversed(range(n)):
        col_, row = slots[i]
        s_ = 0.30 if row == 0 else 0.40
        x = 150 + col_ * 195 + (0 if row == 0 else 95)
        y = 1040 if row == 0 else 1170
        if row == 1 and x > 960: continue
        ship(c, x, y, s_, g + i, 1.0)
    c.restore()
    k = eout(seg(lt, 0.2, 0.7))
    text(c, f"{n} CRUISE SHIPS", 540, 330, 96, PAPER, k)
    text(c, "THE BIGGEST ON EARTH", 540, 395, 34, SAGE, k, BODY, True, track=2)
    if lt > d * 0.55:
        k = back(seg(lt, d * 0.55, d * 0.55 + 0.45)); a = clamp(seg(lt, d * 0.55, d * 0.55 + 0.3))
        c.save(); c.translate(540, 510); c.scale(max(k, 0.02) * 0.8, max(k, 0.02) * 0.8); card(c, -230, -80, 460, 160, "$20B", "10 × $2B", GOLD, a, 96); c.restore()


def s5(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.05, 540, 950)
    room(c, g, 0.5)
    c.restore()
    c.set_source_rgba(*BASE, 0.5); c.paint()
    p = ease(seg(lt, 0.8, 2.6)) * 0.0493
    def screen(c, x0, y0, w0, h0, a):
        sc = w0 / 470; c.save(); c.translate(x0, y0); c.scale(sc, sc); x, y, w, h = 0, 0, 470, h0 / sc
        vgrad(c, x, y, w, h, hexc("#10121C"), hexc("#090A10"))
        text(c, "14:05", x + 50, y + 80, 28, PAPER, a, BODY, True, align="l")
        text(c, "Balance", x + 50, y + 190, 34, SAGE, a, BODY, True, align="l")
        left = 1e12 * (1 - p)
        text(c, f"${left / 1e9:,.1f}B", x + w / 2, y + 310, 104, PAPER, a)
        text(c, f"SPENT  ${p * 1e12 / 1e9:,.1f}B", x + w / 2, y + 380, 34, RED, a, BODY, True)
        bx, by, bw = x + 50, y + 470, w - 100
        rrect(c, bx, by, bw, 34, 17); c.set_source_rgba(*PAPER, 0.12 * a); c.fill()
        rrect(c, bx, by, max(34, bw * p / 0.05 * 0.05 * 1.0 + 34 * (p > 0)), 34, 17); c.set_source_rgba(*GOLD, a); c.fill()
        text(c, f"{p * 100:.1f}% SPENT", x + w / 2, y + 570, 44, GOLD, a)
        for i, (nm, v) in enumerate([("Painting", "$450.3M"), ("365 jets", "$28.8B"), ("10 ships", "$20B")]):
            yy = y + 660 + i * 110; ka = clamp(seg(lt, 0.3 + i * 0.25, 0.6 + i * 0.25))
            rrect(c, x + 40, yy, w - 80, 90, 18); c.set_source_rgba(*PAPER, 0.06 * a * ka); c.fill()
            text(c, nm, x + 70, yy + 58, 34, PAPER, a * ka, BODY, True, align="l")
            text(c, "−" + v, x + w - 70, yy + 58, 34, RED, a * ka, BODY, True, align="r")
        c.restore()
    k = eout(seg(lt, 0, 0.5))
    phone(c, 540, 700 + 80 * (1 - k), 400, k, screen, -0.03 + 0.03 * k)


def s6(c, lt, d, g):
    sleep = seg(lt, d * 0.72, d * 0.8)
    c.save(); cam(c, lt, d, 1.0, 1.06, 540, 900)
    room(c, g, lerp(0.7, 0.3, sleep))
    c.restore()
    c.set_source_rgba(*BASE, lerp(0.6, 0.45, sleep)); c.paint()
    headline(c, None, "THE PROBLEM", RED, lt, y=210)
    secs = 1e12 / 86400
    k = eout(seg(lt, 0.25, 0.7))
    glow(c, 540, 760, 420, GOLD, 0.12 * k)
    val = secs * (1 + 0.000 * lt)
    text(c, "${:,.0f}".format(val), 540, 800, 150, GOLD, k)
    text(c, "EVERY SECOND", 540, 880, 48, PAPER, k, BODY, True, track=4)
    # second ring ticks around
    if k > 0:
        c.set_source_rgba(*GOLD, 0.6 * k); c.set_line_width(6)
        c.new_sub_path(); c.arc(540, 760, 280, -math.pi / 2, -math.pi / 2 + 2 * math.pi * (lt % 1)); c.stroke()
    clock(c, 540, 1140, 95, 8 * 3600 + lt * 2400, clamp(seg(lt, 2.5, 3.0)))
    if sleep > 0:
        a = ease(sleep)
        glow(c, 860, 520, 120, PAPER, 0.25 * a); c.arc(860, 520, 44, 0, 2 * math.pi); c.set_source_rgba(*PAPER, a); c.fill()
        c.arc(880, 505, 40, 0, 2 * math.pi); c.set_source_rgba(*BASE, a); c.fill()
        tag(c, "EVEN WHILE YOU SLEEP", 540, 400, PAPER, a)


def s7(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.06, 1.0, 540, 1000)
    room(c, g)
    spotlight(c, 540, 0, 1290, 160, 560, g, 0.2)
    person(c, 540, 1290, 1.45, {"phone": True, "arm_r": -0.35, "fore_r": 1.9, "arm_l": 0.12, "fore_l": -0.1,
                                 "look": 0.0, "blink": 1.0 if (g % 2.7) < 0.12 else 0, "smile": 0.8})
    c.restore()
    headline(c, "WHAT ARE YOU", "BUYING FIRST?", GOLD, lt)
    if lt > 1.6:
        k = back(seg(lt, 1.6, 2.1)); a = clamp(seg(lt, 1.6, 1.9))
        c.save(); c.translate(540, 1110); c.scale(max(k, 0.02), max(k, 0.02))
        glow(c, 0, 0, 360, GOLD, 0.15 * a)
        rrect(c, -300, -64, 600, 128, 64); c.set_source_rgba(*GOLD, a); c.fill()
        text(c, "COMMENT + SHARE", 0, 22, 60, BASE, a)
        c.restore()


def sfx(starts, durs):
    out = []
    for s in starts[1:]: out.append((s - 0.22, "whoosh", -24))
    return out


EP = {"voice": "trillion", "lines": LINES, "tempo": 1.05, "lead": 0.25, "gap": 0.2, "tail": 1.2,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m06_news_pulse.mp3", "music_vol": 0.16, "sfx": sfx,
      "keys": ("trillion", "midnight", "painting", "jets", "ships", "balance", "problem", "second", "sleep", "first")}

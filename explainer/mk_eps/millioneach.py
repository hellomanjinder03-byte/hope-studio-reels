"""WHAT IF every person on Earth woke up with one million dollars? Facts checked 28 Dec 2026 (same sources as worlddebt.py):
- UN estimate, World Population Day July 2026: about 8.3 billion people.
- IMF World Economic Outlook October 2026: world nominal GDP 2026 about $128.0 trillion (ceoworld.biz table, 5 Nov 2026).
Our maths: 8.3e9 x 1e6 = 8.3e15 = $8,300 trillion. 8,300 / 128 = 64.8 years ("about 65 years of everything the world makes").
The $3 to $300 loaf is a clearly hypothetical example inside the what if, not a forecast. Our own characters, no real people, no logos."""
import math, random
from mk import *
from mk_eps.trillion import room
from mk_eps.cheatkid import stamp

LINES = ["What if tomorrow, every person on Earth woke up with one million dollars?",
         "8.3 billion new millionaires. You, your boss, the guy who makes your coffee.",
         "Day two. Who goes to work? The bakery is closed. The bus driver quit.",
         "Same bread... but everyone can pay anything. So prices fly. A three dollar loaf... three hundred.",
         "8.3 billion times a million is 8,300 trillion dollars. About 65 years of everything the world makes.",
         "But nobody baked one extra loaf. More money, same stuff, so each dollar buys less.",
         "Money isn't wealth. Wealth is the bread, the work, the skills.",
         "So would you still take the million? Comment YES or NO, and send this to a friend."]

BOSS = {"top": hexc("#2A2A30"), "hoodie": False, "lapels": True, "shirt": hexc("#3A3F4E"), "hair": "short", "hair_col": hexc("#8A8A8A"), "glasses": True}
BARISTA = {"top": hexc("#6B4E2E"), "hoodie": False, "shirt": PAPER, "hair": "slick", "hair_col": hexc("#1A1416")}
TOPS = [HOOD, hexc("#6B4E2E"), hexc("#5E7FA8"), hexc("#3E5E34"), hexc("#7A3A44"), hexc("#4A4A58")]


def cam(c, lt, d, z0=1.0, z1=1.07, cx=540, cy=900):
    k = ease(lt / max(d, 0.1)); z = lerp(z0, z1, k); c.translate(cx, cy); c.scale(z, z); c.translate(-cx, -cy)


def blink(g, o=0): return 1.0 if (g + o) % 2.6 < 0.1 else 0


def backdrop(c, g, dim=0.35):
    vgrad(c, 0, 0, W, H, hexc("#141420"), BASE)
    window(c, 90, 330, 900, 880, g, dim); c.set_source_rgba(*BASE, 0.6); c.paint()
    spotlight(c, 540, 0, 1290, 200, 860, g, 0.08, PAPER)


def pill(c, s, lt, t0, y=1110, col=GOLD, w=640, x=540, ink=BASE, size=58):
    k = back(seg(lt, t0, t0 + 0.5)); a = clamp(seg(lt, t0, t0 + 0.3))
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(max(k, 0.02), max(k, 0.02))
    glow(c, 0, 0, w * 0.6, col, 0.15 * a)
    rrect(c, -w / 2, -64, w, 128, 64); c.set_source_rgba(*col, a); c.fill()
    text(c, s, 0, 22, size, ink, a)
    c.restore()


def loaf(c, x, y, s=1.0, a=1.0, glowa=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    if glowa: glow(c, 0, -40, 200, GOLD, glowa * a)
    c.save(); c.scale(1, 0.2); glow(c, 0, 0, 150, (0, 0, 0), 0.5 * a); c.restore()
    c.move_to(-120, 0); c.curve_to(-140, -60, -110, -110, -50, -112); c.line_to(50, -112); c.curve_to(110, -110, 140, -60, 120, 0); c.close_path()
    g_ = cairo.LinearGradient(0, -112, 0, 0); g_.add_color_stop_rgba(0, *hexc("#C9853F"), a); g_.add_color_stop_rgba(1, *hexc("#7A4A22"), a)
    c.set_source(g_); c.fill()
    c.set_source_rgba(*hexc("#F0C98A"), 0.8 * a); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(4):
        x0 = -78 + k * 48; c.move_to(x0, -86); c.curve_to(x0 + 12, -96, x0 + 26, -96, x0 + 34, -86); c.stroke()
    c.restore()


def pricetag(c, x, y, s, val, col, a=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    glow(c, 0, 0, 200, col, 0.18 * a)
    c.move_to(-150, -60); c.line_to(110, -60); c.line_to(160, 0); c.line_to(110, 60); c.line_to(-150, 60); c.close_path()
    c.set_source_rgba(*NIGHT, 0.95 * a); c.fill_preserve(); c.set_source_rgba(*col, a); c.set_line_width(5); c.stroke()
    c.arc(118, 0, 10, 0, 6.2832); c.set_source_rgba(*col, a); c.fill()
    text(c, val, -20, 32, 92, col, a)
    c.restore()


def shutter(c, x, y, w, h, k, label, g, a=1.0):
    """shop front; k 0..1 = shutter coming down"""
    c.set_source_rgba(*hexc("#22283E"), a); c.rectangle(x - 16, y - 70, w + 32, h + 70); c.fill()
    rrect(c, x, y - 58, w, 48, 8); c.set_source_rgba(*NIGHT, a); c.fill()
    text(c, label, x + w / 2, y - 21, 34, GOLD, a, BODY, True, track=3)
    c.save(); c.rectangle(x, y, w, h); c.clip()
    vgrad(c, x, y, w, h, hexc("#3A3020"), hexc("#1A1610"))
    glow(c, x + w / 2, y + h * 0.5, w * 0.6, GOLD, 0.35 * (1 - k) * a)
    sh = h * eout(k)
    c.set_source_rgba(*hexc("#5A6070"), a); c.rectangle(x, y, w, sh); c.fill()
    for j in range(int(sh // 18)):
        c.set_source_rgba(*BASE, 0.35 * a); c.rectangle(x, y + j * 18 + 14, w, 3); c.fill()
    c.restore()
    if k > 0.85:
        kk = back(seg(k, 0.85, 1.0))
        c.save(); c.translate(x + w / 2, y + h * 0.55); c.rotate(0.12 * math.sin(g * 3)); c.scale(max(kk, 0.02), max(kk, 0.02))
        rrect(c, -110, -40, 220, 80, 12); c.set_source_rgba(*RED, a); c.fill()
        text(c, "CLOSED", 0, 18, 52, PAPER, a); c.restore()


def calpage(c, x, y, day, flip, a=1.0):
    c.save(); c.translate(x, y)
    rrect(c, -90, -100, 180, 200, 16); c.set_source_rgba(*PAPER, a); c.fill()
    c.rectangle(-90, -100, 180, 54); c.set_source_rgba(*RED, a); c.fill()
    text(c, "DAY", 0, -60, 34, PAPER, a, BODY, True, track=3)
    text(c, str(day), 0, 76, 120, BASE, a)
    if flip > 0 and flip < 1:   # page falling away
        c.save(); c.translate(0, -46); c.scale(1, max(0.02, 1 - flip)); c.translate(0, 46)
        rrect(c, -90, -46, 180, 146, 10); c.set_source_rgba(*PAPER, a * (1 - flip)); c.fill()
        text(c, str(day - 1), 0, 76, 120, BASE, a * (1 - flip)); c.restore()
    c.restore()


def mini(c, x, y, s, i, g, a=1.0, cheer=0.0):
    w = math.sin(g * 6 + i * 1.7)
    person(c, x, y, s, {"top": TOPS[i % len(TOPS)], "hoodie": i % 2 == 0, "hair": ["messy", "slick", "short"][i % 3],
                        "arm_r": lerp(-0.2, 2.4, cheer) + 0.2 * w * cheer, "fore_r": lerp(0.2, 0.6, cheer),
                        "arm_l": lerp(0.2, -2.4, cheer) - 0.2 * w * cheer, "fore_l": lerp(-0.2, -0.6, cheer),
                        "smile": 0.3 + 0.6 * cheer, "blink": blink(g, i * 0.37), "look": 0.3 * math.sin(g + i)}, a)


# ---------------- scenes ----------------
def s0(c, lt, d, g):
    # HOOK: phone buzz -> flies up -> balance rolls to $1,000,000 -> cheer + cash rain -> phones light up in every window
    z = punch(lt, (1.45, 2.3, 3.0), 0.07); sx, sy = shake(lt, 1.45, 1.85, 12)
    c.save(); apply_punch(c, z, 540, 900, sx, sy)
    c.save(); cam(c, lt, d, 1.0, 1.1, 540, 1000)
    room(c, g)
    # every window of the city lights up gold, one after another: everyone got it
    lit = clamp(seg(lt, 2.2, 3.9))
    r = random.Random(11)
    for i in range(70):
        u = r.random()
        if u > lit: continue
        wx, wy = r.uniform(150, 930), r.uniform(560, 1060)
        kk = eout(seg(lit, u, u + 0.08))
        glow(c, wx, wy, 34, GOLD, 0.55 * kk)
        text(c, "+$1M", wx, wy + 8, 20, GOLD, kk, BODY, True)
    spotlight(c, 540, 0, 1290, 160, 560, g, 0.20 + 0.12 * clamp(seg(lt, 1.4, 1.7)))
    up = ease(seg(lt, 1.4, 1.65))
    jump = math.sin(math.pi * seg(lt, 1.5, 1.95)) * 70 + math.sin(math.pi * seg(lt, 2.1, 2.5)) * 35
    buzz = 4 * math.sin(lt * 80) if lt < 0.5 else 0
    person(c, 540, 1290 - jump, 1.33, {"phone": up < 0.5, "arm_r": lerp(-0.35, 2.4, up) + 0.18 * math.sin(g * 9) * up, "fore_r": lerp(1.9 + buzz * 0.02, 0.6, up),
                                        "arm_l": lerp(0.12, -2.4, up) - 0.18 * math.sin(g * 9) * up, "fore_l": lerp(-0.1, -0.6, up),
                                        "look": 0.25 * math.sin(g * 1.3), "blink": blink(g), "smile": 0.2 + 0.8 * up})
    rings(c, 610, 1000, lt, 0.0, 0.5)
    c.restore()
    rain(c, lt, 1.5, 30, 3, "bill")
    c.restore()
    headline(c, "WHAT IF EVERYONE", "GOT $1 MILLION?", GOLD, lt)
    k_in = back(seg(lt, 0.25, 0.65)); k_out = ease(seg(lt, 1.3, 1.6))
    if 0.25 < lt < 1.6:
        bal = 1e6 * (seg(lt, 0.45, 1.15) ** 2.5)
        def scr(c, x, y, w, h, a):
            vgrad(c, x, y, w, h, hexc("#10121C"), hexc("#090A10"))
            text(c, "BALANCE", x + w / 2, y + 150, 30, SAGE, a, BODY, True, track=4)
            text(c, "${:,.0f}".format(bal), x + w / 2, y + 290, 66, GOLD if bal > 999999 else PAPER, a)
            pk = eout(seg(lt, 0.55, 0.8)); rrect(c, x + 24, y + 40 + 30 * (1 - pk), w - 48, 70, 16); c.set_source_rgba(*PAPER, 0.12 * a * pk); c.fill()
            text(c, "+ DEPOSIT RECEIVED", x + w / 2, y + 84 + 30 * (1 - pk), 22, LIME, a * pk, BODY, True, track=2)
        phone(c, 540 - 700 * k_out, lerp(1250, 880, k_in) + 200 * k_out, 400, clamp(k_in) * (1 - k_out), scr, 0.05 * math.sin(lt * 6) + 0.5 * k_out)
    if lt > 2.3:
        k = back(seg(lt, 2.3, 2.7)); a = clamp(seg(lt, 2.3, 2.5))
        c.save(); c.translate(540, 480); c.scale(max(k, 0.02) * 0.85, max(k, 0.02) * 0.85)
        tag(c, "EVERY PERSON ON EARTH", 0, 0, PAPER, a); c.restore()
    flash(c, lt, 1.45, GOLD, 0.3)


def s1(c, lt, d, g):
    # a crowd fills the frame while the counter rolls to 8.3 billion; then YOU / YOUR BOSS / THE BARISTA step forward
    backdrop(c, g, 0.4)
    c.save(); cam(c, lt, d, 1.0, 1.06, 540, 950)
    n = int(lerp(0, 90, ease(seg(lt, 0.1, 2.0))))
    r = random.Random(5)
    for i in range(90):
        row = i // 15; col = i % 15
        x = 40 + col * 72 + (36 if row % 2 else 0) + r.uniform(-8, 8); y = 760 + row * 70
        if i >= n: continue
        dim = 0.45 if lt > 2.6 else 0.9
        bob = 6 * abs(math.sin(g * 5 + i))
        mini(c, x, y - bob, 0.17 + row * 0.012, i, g, dim, cheer=1.0)
    c.restore()
    v = 8.3e9 * ease(seg(lt, 0.1, 2.1))
    k = eout(seg(lt, 0, 0.35))
    glow(c, 540, 370, 380, GOLD, 0.10 * k)
    text(c, f"{v / 1e9:.1f} BILLION" if v > 0.95e9 else "{:,.0f}".format(v), 540, 410, 140, GOLD, k)
    text(c, "NEW MILLIONAIRES", 540, 470, 34, SAGE, k, BODY, True, track=3)
    # three hero cards step forward on the words
    who = [("YOU", {"top": HOOD}, 2.4), ("YOUR BOSS", BOSS, 3.25), ("THE BARISTA", BARISTA, 4.15)]
    for j, (lab, P, t0) in enumerate(who):
        if lt < t0: continue
        kk = back(seg(lt, t0, t0 + 0.4)); a = clamp(seg(lt, t0, t0 + 0.25))
        x = 210 + j * 300; y = 1230 + 60 * (1 - kk)
        spotlight(c, x, 560, y, 60, 260, g + j, 0.12 * a)
        person(c, x, y, 0.62, dict(P, arm_r=2.2 + 0.15 * math.sin(g * 7 + j), fore_r=0.5, arm_l=0.15, fore_l=-0.2, smile=0.9, blink=blink(g, j)), a)
        tag(c, lab, x, 640, PAPER, a)
        c.save(); c.translate(x, 710); c.scale(max(kk, 0.02) * 0.6, max(kk, 0.02) * 0.6)
        card(c, -150, -55, 300, 110, "$1M", None, GOLD, a, 80); c.restore()


def s2(c, lt, d, g):
    # DAY 2: calendar flips, shutters slam down on the bakery and the bus depot, an empty bus rolls past
    c.save(); cam(c, lt, d, 1.0, 1.05, 540, 950)
    vgrad(c, 0, 0, W, H, hexc("#0B1226"), BASE)
    city(c, 0, 360, W, 420, g, 0.55)
    floor(c, 1160, hexc("#161A2A"))
    tb = 2.1; tq = 3.4
    shutter(c, 90, 860, 400, 300, seg(lt, tb, tb + 0.5), "BAKERY", g)
    shutter(c, 590, 860, 400, 300, seg(lt, tq, tq + 0.5), "BUS DEPOT", g)
    # an empty bus drives away on "driver quit"
    bx = lerp(1300, -500, seg(lt, tq - 0.2, d + 0.2))
    if -480 < bx < 1300:
        c.save(); c.translate(bx, 1195)
        rrect(c, -230, -130, 460, 120, 22); c.set_source_rgba(*hexc("#B98A3A"), 1); c.fill()
        for k in range(6): rrect(c, -200 + k * 68, -112, 54, 48, 8); c.set_source_rgba(*NAVY, 1); c.fill()
        for wx in (-150, 150): c.arc(wx, -10, 26, 0, 6.2832); c.set_source_rgba(*BASE, 1); c.fill()
        rrect(c, -170, -160, 200, 34, 8); c.set_source_rgba(*NIGHT, 1); c.fill()
        text(c, "NO DRIVER", -70, -134, 22, RED, 1, BODY, True, track=2)
        c.restore()
    c.restore()
    fl = seg(lt, 0.2, 0.6)
    calpage(c, 540, 470, 2, fl, eout(seg(lt, 0, 0.3)))
    if lt > 0.9:
        k = eout(seg(lt, 0.9, 1.3)); tag(c, "WHO GOES TO WORK?", 540, 660, PAPER, k)
    # nobody: an alarm clock rings unanswered
    if 0.9 < lt < tb:
        rings(c, 540, 760, lt, 0.9, tb, RED)


def s3(c, lt, d, g):
    # one loaf, a crowd waving cash, the price tag rolls $3 -> $30 -> $300
    backdrop(c, g, 0.3)
    c.save(); cam(c, lt, d, 1.0, 1.08, 540, 900)
    # counter
    rrect(c, 160, 960, 760, 40, 10); c.set_source_rgb(*hexc("#5A4330")); c.fill()
    vgrad(c, 190, 1000, 700, 230, hexc("#3E2E22"), hexc("#21180F"))
    spotlight(c, 540, 0, 960, 120, 420, g, 0.22)
    loaf(c, 540, 955, 1.15, 1.0, 0.25)
    tag(c, "BREAD LEFT: SAME", 540, 1100, SAGE)
    # hands with cash reaching in from both sides, more and more
    n = int(lerp(0, 8, ease(seg(lt, 1.0, 3.2))))
    for i in range(n):
        side = -1 if i % 2 == 0 else 1; row = i // 2
        reach = 60 * math.sin(g * 4 + i)
        x = 540 + side * (330 - reach * 0.6 - row * 12); y = 640 + row * 66
        c.set_source_rgba(*TOPS[i % 6], 1); c.set_line_width(40); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(540 + side * 700, y + 60); c.line_to(x + side * 60, y + 10); c.stroke()
        c.arc(x + side * 40, y + 6, 20, 0, 6.2832); c.set_source_rgba(*SKIN, 1); c.fill()
        bill(c, x, y - 10, side * 0.3 + 0.1 * math.sin(g * 6 + i), 0.85)
    c.restore()
    # the price tag
    t1, t2 = 3.9, 5.2
    if lt < t1: val, col = "$3", PAPER
    elif lt < t2: val, col = "$30", RED
    else: val, col = "$300", RED
    hits = [h for h in (t1, t2) if lt >= h]
    sc = 0.8 + 0.25 * sum(math.sin(math.pi * clamp((lt - h) / 0.3)) for h in hits)
    k = back(seg(lt, 0.1, 0.5))
    pricetag(c, 540, 450, max(k, 0.02) * sc, val, col, clamp(seg(lt, 0.1, 0.3)), -0.06 + 0.03 * math.sin(g * 2))
    # an arrow shoots up beside the tag
    if lt > t1 - 0.3:
        u = eout(seg(lt, t1 - 0.3, t2 + 0.4))
        c.set_source_rgba(*RED, 0.9); c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(860, 640); c.line_to(860, 640 - 320 * u); c.stroke()
        c.move_to(830, 640 - 320 * u + 34); c.line_to(860, 640 - 320 * u); c.line_to(890, 640 - 320 * u + 34); c.stroke()
    if 2.0 < lt < 3.6:
        k2 = eout(seg(lt, 2.0, 2.3)); tag(c, "PRICES FLY", 540, 270, RED, k2)
    flash(c, lt, t1, RED, 0.18); flash(c, lt, t2, RED, 0.25)


def s4(c, lt, d, g):
    # the maths: 8.3 BILLION x $1,000,000 = $8,300 TRILLION, then year blocks of world output fill up to 65
    backdrop(c, g, 0.25)
    k1 = eout(seg(lt, 0.0, 0.4)); k2 = eout(seg(lt, 0.9, 1.3)); k3 = back(seg(lt, 2.0, 2.5))
    text(c, "8.3 BILLION", 540, 300, 96, PAPER, k1)
    text(c, "× $1,000,000", 540, 400, 76, PAPER, k2, BODY, True)
    if lt > 2.0:
        a = clamp(seg(lt, 2.0, 2.3))
        c.save(); c.translate(540, 540); c.scale(max(k3, 0.02) * 0.9, max(k3, 0.02) * 0.9)
        card(c, -330, -95, 660, 190, "$8,300 TRILLION", "ALL THE NEW MONEY", GOLD, a, 92); c.restore()
    # grid of year blocks: each block = one year of everything the world makes ($128 trillion)
    t0 = 3.9
    if lt > t0 - 0.3:
        a = clamp(seg(lt, t0 - 0.3, t0))
        tag(c, "1 BLOCK = 1 YEAR OF EVERYTHING THE WORLD MAKES", 540, 740, SAGE, a)
        n = int(lerp(0, 65, ease(seg(lt, t0, d - 0.6))))
        for i in range(65):
            r_, q = i // 13, i % 13
            x = 116 + q * 64; y = 780 + r_ * 64
            on = i < n
            rrect(c, x, y, 56, 56, 8)
            c.set_source_rgba(*(GOLD if on else PAPER), (0.9 if on else 0.06) * a); c.fill()
            if on and i == n - 1: glow(c, x + 28, y + 28, 60, GOLD, 0.6 * a)
        text(c, f"{n} YEARS", 540, 1190, 80, GOLD, a)
        if lt > t0 + 0.4:
            kk = eout(seg(lt, t0 + 0.4, t0 + 0.8)); text(c, "WORLD MAKES ABOUT $128 TRILLION A YEAR", 540, 680, 30, PAPER, kk * 0.85, BODY, True)


def s5(c, lt, d, g):
    # seesaw: MONEY piles up on one side, ONE LOAF on the other; a dollar shrinks
    backdrop(c, g, 0.3)
    c.save(); cam(c, lt, d, 1.0, 1.05, 540, 900)
    pile = ease(seg(lt, 1.3, 3.6))
    ang = -0.22 * pile + 0.01 * math.sin(g * 3)
    c.save(); c.translate(540, 1000)
    c.move_to(-60, 120); c.line_to(0, 0); c.line_to(60, 120); c.close_path(); c.set_source_rgb(*BRONZE); c.fill()
    c.rotate(ang)
    rrect(c, -420, -18, 840, 26, 10); c.set_source_rgb(*hexc("#5A4330")); c.fill()
    # money side (left, goes down)
    nb = int(lerp(1, 14, pile))
    for i in range(nb):
        bill(c, -300 + (i % 2) * 30 - 15, -50 - i * 22, 0.05 * math.sin(i * 1.3), 1.1)
    loaf(c, 300, -18, 0.8)
    c.restore(); c.restore()
    k = eout(seg(lt, 0.0, 0.4))
    tag(c, "ONE EXTRA LOAF BAKED: 0", 540, 300, RED, k)
    if lt > 1.4:
        kk = eout(seg(lt, 1.4, 1.8)); text(c, "MORE MONEY", 260, 1200, 56, GOLD, kk); text(c, "SAME STUFF", 780, 1200, 56, PAPER, kk)
    if lt > 3.0:
        kk = back(seg(lt, 3.0, 3.5)); a = clamp(seg(lt, 3.0, 3.3))
        sh = lerp(1.0, 0.35, ease(seg(lt, 3.3, d)))
        c.save(); c.translate(540, 440); c.scale(max(kk, 0.02), max(kk, 0.02))
        bill(c, 0, 0, 0, 1.5 * sh, a)
        text(c, "EACH $1 BUYS LESS", 0, 110, 46, RED, a)
        c.restore()


def s6(c, lt, d, g):
    # MONEY = a ticket (red NOT WEALTH stamp), then BREAD / WORK / SKILLS light up gold
    backdrop(c, g, 0.25)
    k = back(seg(lt, 0.0, 0.4))
    c.save(); c.translate(540, 470); c.rotate(-0.06 + 0.03 * math.sin(g * 2)); c.scale(max(k, 0.02) * 2.2, max(k, 0.02) * 2.2)
    bill(c, 0, 0, 0, 1.0); c.restore()
    stamp(c, "NOT WEALTH", 540, 500, lt, 0.7, RED, -0.1, 90)
    items = [("BREAD", 1.3), ("WORK", 1.85), ("SKILLS", 2.4)]
    for j, (lab, t0) in enumerate(items):
        if lt < t0: continue
        kk = back(seg(lt, t0, t0 + 0.35)); a = clamp(seg(lt, t0, t0 + 0.2))
        x = 220 + j * 320; y = 930
        c.save(); c.translate(x, y); c.scale(max(kk, 0.02), max(kk, 0.02))
        glow(c, 0, 0, 170, GOLD, 0.22 * a)
        c.arc(0, 0, 120, 0, 6.2832); c.set_source_rgba(*NIGHT, 0.95 * a); c.fill_preserve(); c.set_source_rgba(*GOLD, a); c.set_line_width(5); c.stroke()
        if j == 0: loaf(c, 0, 40, 0.55, a)
        elif j == 1:   # wrench
            c.save(); c.rotate(0.7 + 0.1 * math.sin(g * 4)); c.set_source_rgba(*PAPER, a); c.rectangle(-12, -60, 24, 110); c.fill()
            c.arc(0, -62, 30, 0, 6.2832); c.fill(); c.set_source_rgba(*NIGHT, a); c.rectangle(-10, -98, 20, 40); c.fill(); c.restore()
        else:          # open book
            for sx in (-1, 1):
                c.move_to(0, 40); c.curve_to(sx * 30, 26, sx * 60, 26, sx * 74, 36); c.line_to(sx * 74, -44); c.curve_to(sx * 60, -54, sx * 30, -54, 0, -40); c.close_path()
                c.set_source_rgba(*PAPER, a); c.fill()
            c.set_source_rgba(*GOLD, a); c.set_line_width(3)
            for q in range(3):
                for sx in (-1, 1): c.move_to(sx * 14, -24 + q * 18); c.line_to(sx * 60, -26 + q * 18); c.stroke()
        c.restore()
        tag(c, lab, x, 1110, GOLD, a)
    if lt > 1.5:
        kk = eout(seg(lt, 1.5, 1.9)); text(c, "REAL WEALTH", 540, 760, 60, PAPER, kk)


def s7(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.06, 1.0, 540, 1000)
    room(c, g)
    spotlight(c, 540, 0, 1290, 160, 560, g, 0.2)
    think = 0.5 + 0.5 * math.sin(g * 1.4)
    person(c, 540, 1290, 1.2, {"phone": True, "arm_r": -0.35, "fore_r": 1.9, "arm_l": 0.5, "fore_l": -2.3 + 0.1 * think,
                                 "look": 0.4 * math.sin(g * 0.9), "blink": blink(g), "smile": 0.4})
    c.restore()
    headline(c, "WOULD YOU STILL", "TAKE THE MILLION?", GOLD, lt)
    bob = 10 * math.sin(g * 4)
    pill(c, "YES", lt, 1.4, 540 + bob, LIME, 260, 360, BASE, 64)
    pill(c, "NO", lt, 1.8, 540 - bob, RED, 260, 720, PAPER, 64)
    pill(c, "COMMENT + SHARE", lt, 2.6, 1110, GOLD, 640)


def sfx(starts, durs):
    out = [(s - 0.22, "whoosh", -24) for s in starts[1:]]
    out += [(starts[0] + 1.45, "register", -22), (starts[2] + 2.1, "crash", -26), (starts[2] + 3.4, "crash", -28),
            (starts[3] + 3.9, "coin", -22), (starts[3] + 5.2, "coin", -20), (starts[6] + 0.7, "stomp", -22)]
    return out


EP = {"voice": "millioneach", "lines": LINES, "tempo": 1.05, "lead": 0.25, "gap": 0.2, "tail": 1.2,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m06_news_pulse.mp3", "music_vol": 0.16, "sfx": sfx,
      "keys": ("million", "millionaires", "work", "bread", "prices", "loaf", "trillion", "years", "money", "wealth", "skills", "less", "yes", "no")}

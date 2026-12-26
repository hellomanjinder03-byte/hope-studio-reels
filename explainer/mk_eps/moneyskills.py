"""STORY: MONEY OR SKILLS, WHO WINS IN 10 YEARS? (STORIES row 'MONEY OR KNOWLEDGE', nurakhunov.dilmurat DYQuOBdCrRO, 306,783 shares).
Our own two families, our own wording, a parable: three tests (pit, gap, sea). Counters are story counters, not real data:
CASH LEFT $100K -> $50K (pit) -> $20K (gap) -> $0 (sea).  SKILLS 0 -> 1 (books) -> 2 (bridge) -> 3 (boat).
Ending made clear (runbook): the cash boy has nothing left, the skills boy runs the ferry. No real people, no logos."""
import math, random
from mk import *

LINES = ["Two fathers. One gives his son money. The other gives him skills. Ten years later, only one is winning.",
         "Test one. Both boys fall into a deep pit.",
         "One climbs out on a pile of cash. The other, on a pile of books.",
         "Test two. A gap between two cliffs. One fills it with cash. The other builds a bridge.",
         "Test three. The open sea. The last of the cash goes in the water... and floats away.",
         "The other boy grabs a hammer and builds a boat.",
         "Ten years later, one has nothing left. The other runs a ferry across that sea.",
         "Money runs out. Skills multiply. Comment MONEY or SKILLS, and send this to a parent."]

GY = 820                      # ground line
CASHDAD = {"top": hexc("#2A2A30"), "hoodie": False, "lapels": True, "shirt": hexc("#3A3F4E"), "chain": True, "hair": "slick", "hair_col": hexc("#1A1416")}
SKILLDAD = {"top": hexc("#5A4A3A"), "hoodie": False, "shirt": hexc("#C9C2B0"), "hair": "short", "hair_col": hexc("#8A8A8A"), "glasses": True}
CASHKID = {"top": hexc("#7A5A2A"), "hoodie": True, "hair": "slick", "hair_col": hexc("#1A1416")}
SKILLKID = {"top": hexc("#3F5E2A"), "hoodie": True, "hair": "messy"}
BOOKC = [hexc("#8E3B46"), hexc("#2B3A66"), hexc("#5B7A3A"), hexc("#AA824A"), hexc("#6A4C7A")]
WOOD, WOOD2 = hexc("#A87A4E"), hexc("#6E4C2E")


def blink(g, off=0): return 1.0 if ((g + off) % 2.6) < 0.1 else 0


def sky(c, g, dim=1.0, sea=False):
    vgrad(c, 0, 0, W, GY, hexc("#0B1226"), lerp3(NAVY, BRONZE, 0.25 if sea else 0.0))
    city(c, 0, GY - 260, W, 260, g, 0.35 * dim)
    vgrad(c, 0, GY, W, H - GY, hexc("#1B1A20"), BASE)


def divider(c, a=1.0):
    c.set_source_rgba(*PAPER, 0.18 * a); c.set_line_width(3); c.move_to(540, 200); c.line_to(540, 1230); c.stroke()


def counters(c, cash, skills, lt, flashL=None, flashR=None):
    """the two scoreboards the story is about"""
    for x, lab, val, col in ((270, "CASH LEFT", f"${cash:,.0f}K" if cash > 0 else "$0", GOLD if cash > 0 else RED),
                             (810, "SKILLS", f"{skills}", LIME)):
        rrect(c, x - 180, 265, 360, 130, 24); c.set_source_rgba(*NIGHT, 0.92); c.fill_preserve(); c.set_source_rgba(*col, 0.8); c.set_line_width(3); c.stroke()
        text(c, lab, x, 303, 24, SAGE, 1, BODY, True, track=3)
        text(c, val, x, 378, 70, col, 1)


def test_tag(c, s, lt):
    tag(c, s, 540, 238, PAPER, eout(seg(lt, 0, 0.3)))


def kid(c, x, y, P, g, s=0.7, off=0):
    person(c, x, y, s, dict(P, blink=blink(g, off)))


def book(c, x, y, w, col, rot=0, a=1.0):
    c.save(); c.translate(x, y); c.rotate(rot)
    rrect(c, -w / 2, -14, w, 28, 4); c.set_source_rgba(*col, a); c.fill()
    c.set_source_rgba(*PAPER, 0.8 * a); c.rectangle(-w / 2 + 6, -10, w - 12, 4); c.fill()
    c.set_source_rgba(*GOLD, a); c.rectangle(-w / 2 + 14, 2, 26, 5); c.fill()
    c.restore()


def bundle(c, x, y, rot=0, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rrect(c, -60, -18, 120, 36, 4); c.set_source_rgba(*hexc("#7FA86A"), a); c.fill()
    c.set_source_rgba(*hexc("#3E5E34"), a); c.rectangle(-12, -18, 24, 36); c.fill()
    c.set_source_rgba(*hexc("#E9F2DC"), 0.5 * a); c.set_line_width(2); c.move_to(-56, -8); c.line_to(56, -8); c.stroke()
    c.restore()


def plank(c, x, y, w=70, rot=0, a=1.0):
    c.save(); c.translate(x, y); c.rotate(rot)
    glow(c, 0, 0, w, GOLD, 0.15 * a)
    rrect(c, -w / 2, -14, w, 28, 3); c.set_source_rgba(*WOOD, a); c.fill()
    c.set_source_rgba(*WOOD2, a); c.set_line_width(2); c.move_to(-w / 2 + 6, 0); c.line_to(w / 2 - 6, 0); c.stroke()
    c.restore()


def pit(c, cx, top=GY, bot=1215, w=220):
    c.set_source_rgb(*hexc("#07070B")); c.rectangle(cx - w / 2, top, w, bot - top); c.fill()
    vgrad(c, cx - w / 2, top, w, 60, hexc("#2A2530"), hexc("#07070B"))
    c.set_source_rgba(*BRONZE, 0.4); c.set_line_width(3); c.move_to(cx - w / 2, top); c.line_to(cx - w / 2, bot); c.move_to(cx + w / 2, top); c.line_to(cx + w / 2, bot); c.stroke()


# ---------------- scenes ----------------
def s0(c, lt, d, g):
    # HOOK: cash rains on the left, books thump down on the right, both counters spin, then YEAR 0 -> 10 slams in
    hits = [0.4 + 0.45 * k for k in range(8)]
    z = punch(lt, hits[::2] + [d - 1.6], 0.04, 0.3); sx, sy = shake(lt, d - 1.6, d - 1.2, 10)
    c.save(); apply_punch(c, z, 540, 900, sx, sy)
    c.save(); c.translate(0, 0)
    sky(c, g)
    spotlight(c, 270, 0, GY, 100, 380, g, 0.18)
    spotlight(c, 810, 0, GY, 100, 380, g, 0.16, LIME)
    th = 0.6 + 0.6 * math.sin(g * 6)
    person(c, 150, GY, 0.7, dict(CASHDAD, arm_r=-1.6 - 0.6 * th, fore_r=-0.4, arm_l=0.2, fore_l=-0.2, look=0.6, smile=0.5, blink=blink(g)))
    person(c, 690, GY, 0.7, dict(SKILLDAD, arm_r=-1.3 - 0.3 * th, fore_r=-0.6, arm_l=0.2, fore_l=-0.2, look=0.6, smile=0.6, blink=blink(g, 1)))
    kid(c, 380, GY, dict(CASHKID, arm_r=-2.4, fore_r=0.3, arm_l=2.4, fore_l=-0.3, smile=0.9, look=-0.5), g)
    kid(c, 900, GY, dict(SKILLKID, arm_r=-0.4, fore_r=1.6, arm_l=0.4, fore_l=-1.6, smile=0.6, look=-0.5), g, off=1)
    # books stack beside the skills boy
    nb = sum(1 for h in hits if lt >= h)
    for i in range(nb):
        u = clamp((lt - hits[i]) / 0.25)
        book(c, 800 + 8 * math.sin(i * 2), lerp(500, GY - 16 - i * 28, eout(u)), 110, BOOKC[i % 5], 0.05 * math.sin(i * 3) * u)
    divider(c)
    c.restore()
    for k, tb in enumerate((0.3, 1.2, 2.1, 3.0, 3.9)):
        burst(c, lt, tb, 200, 560, 7, 10 + k, "bill", spread=320, up=700, dur=1.3)
    c.restore()
    headline(c, "MONEY OR SKILLS?", "WHO WINS?", GOLD, lt, y=300)
    k = eout(seg(lt, 0.6, 1.0))
    text(c, "MONEY", 270, GY + 95, 64, GOLD, k); text(c, "SKILLS", 810, GY + 95, 64, LIME, k)
    if lt > d - 1.6:
        yr = int(clamp((lt - (d - 1.6)) / 1.0) * 10)
        kk = back(seg(lt, d - 1.6, d - 1.25)); a = clamp(seg(lt, d - 1.6, d - 1.4))
        c.save(); c.translate(540, 1120); c.scale(max(kk, 0.02), max(kk, 0.02))
        rrect(c, -260, -70, 520, 140, 24); c.set_source_rgba(*NIGHT, 0.95 * a); c.fill_preserve(); c.set_source_rgba(*GOLD, a); c.set_line_width(4); c.stroke()
        text(c, f"YEAR {yr}", 0, 32, 92, GOLD, a)
        c.restore()
    flash(c, lt, d - 1.6, GOLD, 0.2)


def s1(c, lt, d, g):
    sky(c, g, 0.7)
    for cx in (270, 810): pit(c, cx)
    fall = ease(seg(lt, 0.9, 1.6))
    for cx, P, off in ((270, CASHKID, 0), (810, SKILLKID, 1)):
        y = lerp(GY, 1210, fall)
        c.save(); c.rectangle(0, 0, W, 1215); c.clip()
        kid(c, cx, y, dict(P, arm_r=-2.4 * fall, fore_r=0.4, arm_l=2.4 * fall, fore_l=-0.4, smile=0.4 - 0.8 * fall, look=0), g, off=off)
        c.restore()
        if 1.5 < lt < 2.3:   # dust puff on landing
            u = (lt - 1.5) / 0.8
            for k in range(6): glow(c, cx + (k - 2.5) * 30 * (1 + u), 1200 - 20 * u, 30, SAGE, 0.3 * (1 - u))
    divider(c)
    counters(c, 100, 0, lt)
    test_tag(c, "TEST 1 · THE PIT", lt)
    flash(c, lt, 1.55, PAPER, 0.12)


def s2(c, lt, d, g):
    sky(c, g, 0.7)
    for cx in (270, 810): pit(c, cx)
    u = ease(seg(lt, 0.2, d - 0.6))
    lift = (1205 - GY) * u
    # cash pile rising on the left
    for i in range(int(u * 14) + 1):
        bundle(c, 270 + 50 * ((i % 3) - 1), 1200 - i * 28, 0.1 * math.sin(i), 0.9)
    for i in range(int(u * 14) + 1):
        book(c, 810 + 10 * math.sin(i * 2.3), 1200 - i * 28, 150, BOOKC[i % 5], 0.04 * math.sin(i * 3))
    kid(c, 270, 1205 - lift, dict(CASHKID, arm_r=-2.0, fore_r=0.4, arm_l=2.0, fore_l=-0.4, smile=0.7), g)
    kid(c, 810, 1205 - lift, dict(SKILLKID, arm_r=-0.4, fore_r=1.6, arm_l=0.4, fore_l=-1.6, smile=0.6, look=0.3 * math.sin(g)), g, off=1)
    if 0.2 < lt < d - 0.6: bill(c, 270 + 40 * math.sin(lt * 5), lerp(700, 1200 - int(u * 14) * 28, (lt * 2.2) % 1), lt * 4, 0.9)
    divider(c)
    cash = 100 - 50 * u
    counters(c, round(cash), 1 if u > 0.5 else 0, lt)
    test_tag(c, "TEST 1 · THE PIT", 1)


def cliffs(c, x0, x1, gap0, gap1):
    for a, b in ((x0, gap0), (gap1, x1)):
        c.move_to(a, GY); c.line_to(b, GY); c.line_to(b - (8 if b == gap0 else -8), 1220); c.line_to(a, 1220); c.close_path()
        c.set_source_rgb(*hexc("#2A2530")); c.fill()
        c.set_source_rgba(*BRONZE, 0.5); c.rectangle(a, GY - 4, b - a, 6); c.fill()


def s3(c, lt, d, g):
    sky(c, g, 0.7)
    vgrad(c, 0, GY + 2, W, 260, hexc("#07070B"), BASE)
    cliffs(c, 0, 540, 170, 380); cliffs(c, 540, W, 710, 920)
    fill = ease(seg(lt, 1.8, 3.4)); build = ease(seg(lt, 3.6, d - 0.6))
    # cash bundles fall into the left gap
    nb = int(fill * 30)
    for i in range(nb):
        bundle(c, 205 + (i % 3) * 70, 1200 - (i // 3) * 40, 0.08 * math.sin(i * 2), 0.95)
    if 0 < fill < 1: bundle(c, 275, lerp(700, 1200 - (nb // 3) * 40, (lt * 2.5) % 1), lt * 3, 0.95)
    # planks form a bridge on the right
    npk = int(build * 5)
    for i in range(npk): plank(c, 730 + i * 42, GY - 2, 44, 0)
    if 0 < build < 1: plank(c, 730 + npk * 42, lerp(GY - 140, GY - 2, (lt * 3) % 1), 44, 0.3 * math.sin(lt * 9))
    wl = ease(seg(lt, 3.0, d - 0.3)); wr = ease(seg(lt, d - 1.0, d))
    kid(c, lerp(110, 470, wl), GY, dict(CASHKID, arm_r=-0.3 + 0.5 * math.sin(g * 8) * wl, arm_l=0.3 - 0.5 * math.sin(g * 8) * wl, smile=0.6), g)
    kid(c, lerp(650, 930, wr * 0.6), GY, dict(SKILLKID, arm_r=-1.2 + 0.4 * math.sin(g * 10) * build, fore_r=-0.5, smile=0.5), g, off=1)
    divider(c)
    counters(c, round(50 - 30 * fill), 2 if build > 0.6 else 1, lt)
    test_tag(c, "TEST 2 · THE GAP", lt)


def sea(c, g, y0=GY + 40):
    vgrad(c, 0, y0, W, 1230 - y0, hexc("#1B2A4A"), hexc("#0B1226"))
    for k in range(10):
        yy = y0 + 12 + k * 22
        c.set_source_rgba(*PAPER, 0.07 + 0.03 * math.sin(g * 2 + k)); c.set_line_width(2)
        c.move_to(0, yy)
        for x in range(0, W + 40, 40): c.line_to(x, yy + 5 * math.sin(x * 0.03 + g * 2 + k))
        c.stroke()


def shore(c, x0, x1):
    c.move_to(x0, GY); c.line_to(x1, GY); c.line_to(x1 + 40, GY + 50); c.line_to(x0, GY + 50); c.close_path(); c.set_source_rgb(*hexc("#5A4A3A")); c.fill()


def boat(c, x, y, k, g, a=1.0):
    """boat built plank by plank: k 0..1"""
    c.save(); c.translate(x, y + 4 * math.sin(g * 2.2)); c.rotate(0.03 * math.sin(g * 1.7)); c.scale(1.4, 1.4)
    n = int(k * 4)
    for i in range(n):
        w = 200 - i * 26
        rrect(c, -w / 2, -i * 18, w, 18, 6); c.set_source_rgba(*(WOOD if i % 2 else WOOD2), a); c.fill()
    c.restore()


def s4(c, lt, d, g):
    sky(c, g, 0.6, True)
    sea(c, g)
    shore(c, 0, 360); shore(c, 540, 720)
    thr = seg(lt, 2.2, 2.6)
    kid(c, 300, GY, dict(CASHKID, arm_r=lerp(-0.4, -2.6, ease(thr)), fore_r=0.2, smile=0.5 - thr), g)
    kid(c, 660, GY, dict(SKILLKID, arm_r=-0.2, fore_r=0.4, arm_l=0.2, look=0.5 * math.sin(g)), g, off=1)
    r = random.Random(9)
    if lt > 2.3:      # bills float away on the waves
        for i in range(8):
            u = lt - 2.3 - i * 0.12
            if u < 0: continue
            x = 330 + u * r.uniform(70, 110) + i * 22; y = min(GY + 70 + (i % 3) * 35, lerp(GY - 200, GY + 70, u * 2.2)) + 6 * math.sin(g * 3 + i)
            if x < 530: bill(c, x, y, 0.4 * math.sin(g * 2 + i), 0.7, clamp(1.2 - u * 0.3))
    divider(c)
    cash = 20 * (1 - ease(seg(lt, 2.4, d - 0.8)))
    counters(c, round(cash), 2, lt)
    test_tag(c, "TEST 3 · THE SEA", lt)
    if lt > d - 0.9: flash(c, lt, d - 0.9, RED, 0.15)


def s5(c, lt, d, g):
    sky(c, g, 0.6, True)
    sea(c, g)
    shore(c, 0, 360); shore(c, 540, 720)
    c.set_source_rgba(*BASE, 0.45); c.rectangle(0, 200, 540, 1030); c.fill()
    kid(c, 300, GY, dict(CASHKID, arm_r=0.1, fore_r=0.1, smile=-0.5, look=0.3), g)
    k = ease(seg(lt, 0.1, d - 0.8)); row = ease(seg(lt, d - 0.8, d))
    bx = 790 + 120 * row
    boat(c, bx, GY + 90, k, g)
    sw = math.sin(lt * 18)
    kid(c, bx if row > 0 else 660, (GY + 60 if row > 0 else GY), dict(SKILLKID, arm_r=-1.6 - 0.6 * max(0, sw) * (1 - row), fore_r=-0.3, smile=0.7), g, 0.5 if row > 0 else 0.62, off=1)
    if k < 1 and sw > 0.8: glow(c, 740, GY - 60, 50, GOLD, 0.6)
    divider(c)
    counters(c, 0, 3 if k >= 1 else 2, lt)
    test_tag(c, "TEST 3 · THE SEA", 1)


def ferry(c, x, y, g):
    c.save(); c.translate(x, y + 3 * math.sin(g * 2)); c.scale(1.2, 1.2)
    c.move_to(-180, -30); c.line_to(180, -30); c.line_to(150, 30); c.line_to(-160, 30); c.close_path(); c.set_source_rgb(*PAPER); c.fill()
    c.set_source_rgb(*LIME); c.rectangle(-160, 14, 312, 10); c.fill()
    rrect(c, -130, -90, 240, 60, 8); c.set_source_rgb(*lerp3(PAPER, SAGE, 0.2)); c.fill()
    for k in range(9):
        c.set_source_rgba(*GOLD, 0.9); c.rectangle(-118 + k * 25, -74, 14, 18); c.fill()
    rrect(c, -40, -140, 120, 46, 8); c.set_source_rgb(*NIGHT); c.fill()
    text(c, "FERRY CO.", 20, -108, 24, LIME, 1, BODY, True)
    c.restore()


def s6(c, lt, d, g):
    sky(c, g, 0.6, True)
    sea(c, g)
    shore(c, 0, 360); shore(c, 540, 640)
    k = eout(seg(lt, 0, 0.5))
    # left: grown cash boy sits alone, pockets out
    c.set_source_rgba(*BASE, 0.4); c.rectangle(0, 200, 540, 1030); c.fill()
    person(c, 230, GY, 0.72, dict(CASHKID, arm_r=0.3, fore_r=-0.9, arm_l=-0.3, fore_l=0.9, smile=-0.6, look=0.4, blink=blink(g)))
    # right: ferry crossing, staff on deck
    fx = lerp(730, 790, ease(seg(lt, 0, d)))
    ferry(c, fx, GY + 90, g)
    person(c, fx - 70, GY + 54, 0.4, dict(SKILLKID, hoodie=False, shirt=PAPER, arm_r=-2.4, fore_r=0.4, smile=0.9, blink=blink(g, 1)))
    divider(c)
    counters(c, 0, 3, lt)
    test_tag(c, "10 YEARS LATER", lt)
    if lt > 1.2: tag(c, "NOTHING LEFT", 270, 1120, RED, eout(seg(lt, 1.2, 1.5)))
    if lt > 2.4: tag(c, "RUNS THE FERRY", 790, 1120, LIME, eout(seg(lt, 2.4, 2.7)))


def s7(c, lt, d, g):
    sky(c, g, 0.5, True)
    sea(c, g)
    c.set_source_rgba(*BASE, 0.5); c.paint()
    k1 = eout(seg(lt, -0.28, 0.15)); k2 = eout(seg(lt, 1.0, 1.4))
    text(c, "MONEY", 540, 400, 120, PAPER, k1); text(c, "RUNS OUT", 540, 520, 120, RED, k1)
    text(c, "SKILLS", 540, 700, 120, PAPER, k2); text(c, "MULTIPLY", 540, 820, 120, LIME, k2)
    # coins drip away on the left, skill sparks multiply on the right
    for i in range(6):
        u = (lt * 0.8 + i / 6) % 1
        coin(c, 140, 360 + 500 * u, lt * 5 + i, 0.8, k1 * (1 - u))
    n = min(32, int(2 ** (seg(lt, 1.0, 3.0) * 5)))
    r = random.Random(2)
    for i in range(n):
        x, y = 940 + r.uniform(-60, 0), 640 + r.uniform(-60, 230)
        glow(c, x, y, 18, LIME, 0.7 * k2); c.arc(x, y, 5, 0, 6.2832); c.set_source_rgba(*PAPER, k2); c.fill()
    t0 = 2.4
    kk = back(seg(lt, t0, t0 + 0.5)); a = clamp(seg(lt, t0, t0 + 0.3))
    if a > 0:
        c.save(); c.translate(540, 1050); c.scale(max(kk, 0.02), max(kk, 0.02))
        glow(c, 0, 0, 380, GOLD, 0.15 * a)
        rrect(c, -380, -64, 760, 128, 64); c.set_source_rgba(*GOLD, a); c.fill()
        text(c, "COMMENT MONEY OR SKILLS", 0, 22, 50, BASE, a)
        c.restore()


def sfx(starts, durs):
    out = [(s - 0.22, "whoosh", -24) for s in starts[1:]]
    out += [(starts[1] + 1.55, "stomp", -22), (starts[2] + 0.4, "coins_pour", -26), (starts[3] + 2.0, "coins_pour", -28),
            (starts[4] + 2.4, "whoosh", -26), (starts[5] + 0.4, "dig", -28), (starts[6] + 0.3, "sigh", -28), (starts[7] + 2.4, "coin", -22)]
    return out


EP = {"voice": "moneyskills", "lines": LINES, "tempo": 1.05, "lead": 0.25, "gap": 0.2, "tail": 1.2,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m05_ambient_piano.mp3", "music_vol": 0.16, "sfx": sfx,
      "keys": ("money", "skills", "cash", "books", "bridge", "boat", "ferry", "nothing", "multiply", "pit", "sea", "gap")}

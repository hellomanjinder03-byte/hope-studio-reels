"""STORY: the kid who cheats might end up the richest (STORIES row, owner sent 18 Dec, reference innerthinkings Df25E6JTO_3).
OUR ANGLE (runbook): never praise cheating. Keep the twist (the energy he puts into shortcuts is a skill: seeing how systems work and
finding the gap) and land it on: cheating is wrong and gets you caught, point that brain at real problems people pay to fix.
Our own characters, invented teacher plaque, no real people, no numbers to check except 3 hours vs a 15 minute test (12 times longer)."""
import math, random
from mk import *

LINES = ["The kid who cheats on every test might end up the richest. Not for the reason you think.",
         "He never studies. But he knows which teacher leaves the answers on her desk.",
         "He knows who trades their notes for a bag of chips.",
         "He spends three hours hiding answers in a gum wrapper... for a fifteen minute test.",
         "That's not lazy. That brain is studying how a system works, and finding the gap.",
         "But cheating is wrong, and it gets you caught. So aim that brain at real problems.",
         "A slow delivery. A messy shop. A confusing bill. Fix the gap, and people pay you.",
         "Know a kid like this? Send this to them."]

KID = {"top": hexc("#2B3A66"), "hair": "messy"}
PAL = {"top": hexc("#5E3A4A"), "hair": "short", "hair_col": hexc("#3A2A20"), "glasses": True}
ADULT = {"top": hexc("#2A2E3E"), "hoodie": False, "lapels": True, "shirt": PAPER, "hair": "messy"}
TEACH = {"top": hexc("#6B4E2E"), "hoodie": False, "shirt": PAPER, "hair": "slick", "hair_col": hexc("#4A3020"), "glasses": True}


def woman(c, x, y, s, P, a=1.0):
    """our teacher: person() with long hair drawn behind the head"""
    hx = x + P.get("look", 0) * 6 * s; hy = y - 470 * s
    c.save(); c.translate(hx, hy); c.scale(s, s)
    c.move_to(-58, -30); c.curve_to(-70, 40, -66, 90, -50, 110); c.line_to(50, 110); c.curve_to(66, 90, 70, 40, 58, -30); c.close_path()
    c.set_source_rgba(*P.get("hair_col", HAIR), a); c.fill(); c.restore()
    person(c, x, y, s, P, a)


def cam(c, lt, d, z0=1.0, z1=1.07, cx=540, cy=900):
    k = ease(lt / max(d, 0.1)); z = lerp(z0, z1, k); c.translate(cx, cy); c.scale(z, z); c.translate(-cx, -cy)


def classroom(c, g, dim=1.0, board=True):
    vgrad(c, 0, 0, W, H, lerp3(NIGHT, NAVY, 0.3), BASE)
    window(c, 690, 380, 330, 560, g, 0.8 * dim)
    if board:
        rrect(c, 60, 480, 580, 380, 10); c.set_source_rgba(*BRONZE, dim); c.fill()
        rrect(c, 74, 494, 552, 352, 6); c.set_source_rgba(*hexc("#1F3330"), dim); c.fill()
        c.set_source_rgba(*PAPER, 0.55 * dim); c.set_line_width(3)
        for k in range(4):
            y = 560 + k * 70; c.move_to(110, y); c.line_to(110 + 200 + 160 * math.sin(k * 2.1) ** 2, y + 4 * math.sin(k)); c.stroke()
        text(c, "2 + 2 = 4", 480, 780, 44, PAPER, 0.5 * dim, BODY, True)
    floor(c, 1290)
    c.set_source_rgba(*BRONZE, 0.25 * dim); c.rectangle(0, 1270, W, 6); c.fill()


def schooldesk(c, x, y, w=300, paper=0.0, a=1.0):
    """small school desk, feet at y; paper 0..1 slides a test sheet on top"""
    rrect(c, x - w / 2, y - 190, w, 24, 6); c.set_source_rgba(*hexc("#7A5A3A"), a); c.fill()
    c.set_source_rgba(*GOLD, 0.25 * a); c.rectangle(x - w / 2, y - 191, w, 3); c.fill()
    c.set_source_rgba(*hexc("#3A3D46"), a); c.set_line_width(8)
    for sx in (-1, 1): c.move_to(x + sx * (w / 2 - 20), y - 166); c.line_to(x + sx * (w / 2 - 30), y); c.stroke()
    if paper > 0:
        px = x + 200 * (1 - eout(paper))
        c.save(); c.translate(px, y - 196); c.rotate(-0.06)
        rrect(c, -70, -10, 140, 18, 3); c.set_source_rgba(*PAPER, a * clamp(paper * 3)); c.fill(); c.restore()


def wrapper(c, x, y, s, k, a=1.0, lines=8):
    """gum wrapper unfolding (k 0..1) with tiny written lines"""
    c.save(); c.translate(x, y); c.scale(s, s)
    w = lerp(30, 220, eout(k)); h = 120
    c.save(); c.rotate(0.05 * math.sin(k * 6))
    rrect(c, -w / 2, -h / 2, w, h, 6); c.set_source_rgba(*hexc("#C8CDD6"), a); c.fill()
    rrect(c, -w / 2, -h / 2, w, h, 6); c.set_source_rgba(*PAPER, 0.4 * a); c.set_line_width(2); c.stroke()
    n = int(lines * clamp((k - 0.3) / 0.7))
    c.set_source_rgba(*NAVY, a); c.set_line_width(2.5)
    for j in range(n):
        yy = -h / 2 + 14 + j * 12; c.move_to(-w / 2 + 14, yy); c.line_to(-w / 2 + 14 + (w - 28) * (0.6 + 0.4 * math.sin(j * 1.9) ** 2), yy); c.stroke()
    c.restore(); c.restore()


def stamp(c, s, x, y, lt, t0, col, rot=-0.12, size=120, wpad=60):
    if lt < t0: return
    k = back(seg(lt, t0, t0 + 0.3)); a = clamp(seg(lt, t0, t0 + 0.15))
    sc = lerp(2.2, 1.0, eout(seg(lt, t0, t0 + 0.25)))
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc)
    font(c, HEAD, size); tw = c.text_extents(s)[4]
    rrect(c, -tw / 2 - wpad / 2, -size * 0.62, tw + wpad, size * 1.0, 16); c.set_source_rgba(*BASE, 0.75 * a); c.fill_preserve()
    c.set_source_rgba(*col, a); c.set_line_width(8); c.stroke()
    text(c, s, 0, size * 0.3, size, col, a)
    c.restore()


def gear(c, x, y, r, ang, col, a=1.0, teeth=10):
    c.save(); c.translate(x, y); c.rotate(ang)
    for k in range(teeth):
        an = k * 2 * math.pi / teeth
        c.save(); c.rotate(an); rrect(c, -r * 0.16, -r - r * 0.22, r * 0.32, r * 0.4, 4); c.set_source_rgba(*col, a); c.fill(); c.restore()
    c.arc(0, 0, r, 0, 6.2832); c.set_source_rgba(*col, a); c.fill()
    c.arc(0, 0, r * 0.35, 0, 6.2832); c.set_source_rgba(*BASE, a); c.fill()
    c.restore()


# ---------------- scenes ----------------
def s0(c, lt, d, g):
    # HOOK: test slides in -> eyes dart -> gum wrapper unfolds -> A+ slams (punch) -> coins burst -> NOT WHY YOU THINK tag
    tA = 1.35
    z = punch(lt, (0.25, tA, tA + 0.6), 0.07); sx, sy = shake(lt, tA, tA + 0.4, 12)
    c.save(); apply_punch(c, z, 540, 1000, sx, sy)
    c.save(); cam(c, lt, d, 1.0, 1.08, 540, 1050)
    classroom(c, g)
    spotlight(c, 470, 0, 1290, 150, 520, g, 0.22)
    look = 0.8 * math.sin(lt * 9) if 0.4 < lt < 1.1 else (0.2 if lt < tA else 0.0)
    person(c, 470, 1290, 1.1, dict(KID, arm_r=-0.6, fore_r=2.0, arm_l=0.4, fore_l=-1.6, look=look, smile=0.2 + 0.7 * seg(lt, tA, tA + 0.3),
                                   blink=1.0 if (g % 2.3) < 0.1 else 0))
    schooldesk(c, 470, 1290, 380, seg(lt, 0.0, 0.35))
    c.restore()
    c.restore()
    wrapper(c, 760, 900, 1.3, seg(lt, 0.7, 1.25), clamp(seg(lt, 0.6, 0.8)) * (1 - seg(lt, tA + 0.2, tA + 0.5)))
    stamp(c, "A+", 760, 900, lt, tA, GOLD, size=170)
    burst(c, lt, tA + 0.1, 760, 900, 18, 6, "coin", spread=700, up=1300)
    headline(c, "THE KID WHO CHEATS", "MIGHT GET RICH", GOLD, lt)
    if lt > d - 1.7:
        k = back(seg(lt, d - 1.7, d - 1.35)); tag(c, "BUT NOT FOR THE REASON YOU THINK", 540, 520, RED, clamp(k))
    flash(c, lt, tA, GOLD, 0.25)


def s1(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.06, 540, 1000)
    classroom(c, g, 0.8)
    # teacher's desk with plaque, mug and the ANSWERS folder
    tx = 640
    rrect(c, tx - 260, 1080, 520, 30, 6); c.set_source_rgb(*hexc("#5A4330")); c.fill()
    vgrad(c, tx - 240, 1108, 480, 182, hexc("#3E2E22"), hexc("#21180F"))
    rrect(c, tx - 15, 1042, 150, 36, 6); c.set_source_rgb(*BRONZE); c.fill(); text(c, "MRS. HALE", tx + 60, 1068, 22, BASE, 1, BODY, True, track=2)
    rrect(c, tx + 190, 1020, 50, 60, 8); c.set_source_rgb(*PAPER); c.fill()
    for k in range(3):
        u = (lt * 0.7 + k / 3) % 1; c.set_source_rgba(*PAPER, 0.3 * (1 - u)); c.set_line_width(3)
        c.move_to(tx + 205 + k * 10, 1010 - u * 60); c.curve_to(tx + 215 + k * 10, 990 - u * 60, tx + 200 + k * 10, 980 - u * 60, tx + 210 + k * 10, 960 - u * 60); c.stroke()
    ka = eout(seg(lt, d * 0.45, d * 0.6))
    glow(c, tx - 160, 1060, 170, GOLD, 0.45 * ka * (0.8 + 0.2 * math.sin(g * 6)))
    c.save(); c.translate(tx - 160, 1062); c.rotate(-0.05)
    rrect(c, -90, -22, 180, 34, 4); c.set_source_rgba(*GOLD, 1); c.fill(); text(c, "ANSWERS", 0, 4, 24, BASE, 1, BODY, True, track=2); c.restore()
    # teacher walks out to the left while the kid watches
    wk = seg(lt, 0.2, d * 0.5)
    if wk < 1:
        step = math.sin(lt * 10) * 0.25
        woman(c, lerp(560, -160, ease(wk)), 1290, 1.25, dict(TEACH, arm_r=step, fore_r=0.2, arm_l=-step, fore_l=-0.2, look=-0.6, smile=0.2))
    # kid at his desk on the right, eyes on the folder
    person(c, 870, 1290 + 60, 1.0, dict(KID, arm_r=0.3, fore_r=-1.2, arm_l=-0.2, fore_l=1.0, look=-0.9 if lt > d * 0.4 else -0.2 * math.sin(g), smile=0.4 * ka))
    c.restore()
    # closed book with dust: NEVER STUDIES
    kb = back(seg(lt, 0.1, 0.5))
    c.save(); c.translate(270, 320); c.scale(max(kb, 0.02), max(kb, 0.02))
    rrect(c, -110, -60, 220, 120, 10); c.set_source_rgba(*WINE, 1); c.fill(); c.set_source_rgba(*PAPER, 0.8); c.rectangle(-100, 40, 200, 12); c.fill()
    text(c, "BOOK", 0, 12, 44, PAPER, 0.9)
    for k in range(6):
        u = (lt * 0.5 + k / 6) % 1; c.arc(-90 + k * 36, -70 - u * 50, 4, 0, 6.2832); c.set_source_rgba(*SAGE, 0.6 * (1 - u)); c.fill()
    c.restore()
    tag(c, "NEVER STUDIES", 270, 450, SAGE, clamp(kb))
    if ka > 0: tag(c, "GAP 1  ·  THE TEACHER'S DESK", 540, 860, GOLD, ka)


def chips(c, x, y, s, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-50, -70); c.line_to(50, -70); c.line_to(44, 70); c.line_to(-44, 70); c.close_path(); c.set_source_rgba(*RED, a); c.fill()
    c.set_source_rgba(*GOLD, a); c.arc(0, 0, 26, 0, 6.2832); c.fill()
    text(c, "CHIPS", 0, 52, 22, PAPER, a, BODY, True)
    for k in range(5): c.move_to(-50 + k * 25, -70); c.line_to(-38 + k * 25, -80); c.line_to(-25 + k * 25, -70)
    c.set_source_rgba(*RED, a); c.fill()
    c.restore()


def notebook(c, x, y, s, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -60, -78, 120, 156, 8); c.set_source_rgba(*PAPER, a); c.fill()
    c.set_source_rgba(*NAVY, 0.6 * a); c.set_line_width(3)
    for k in range(6): c.move_to(-44, -50 + k * 22); c.line_to(44, -50 + k * 22); c.stroke()
    c.set_source_rgba(*BRONZE, a); c.rectangle(-60, -78, 14, 156); c.fill()
    text(c, "NOTES", 6, -58, 20, RED, a, BODY, True)
    c.restore()


def s2(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.05, 540, 1050)
    classroom(c, g, 0.6)
    spotlight(c, 540, 0, 1290, 160, 700, g, 0.16)
    person(c, 280, 1290, 1.05, dict(KID, arm_r=-1.3, fore_r=0.4, look=0.6, smile=0.6))
    person(c, 800, 1290, 1.05, dict(PAL, arm_l=1.3, fore_l=-0.4, look=-0.6, smile=0.4))
    c.restore()
    u = ease(seg(lt, 0.4, 1.5))
    notebook(c, lerp(760, 360, u), 900 - 80 * math.sin(math.pi * u), 1.1)
    chips(c, lerp(330, 740, u), 900 - 80 * math.sin(math.pi * u), 1.0)
    k = eout(seg(lt, 1.5, 1.9))
    tag(c, "GAP 2  ·  A TRADE", 540, 560, GOLD, k)
    stamp(c, "DEAL", 540, 1150, lt, 1.5, LIME, size=90)


def s3(c, lt, d, g):
    vgrad(c, 0, 0, W, H, hexc("#141420"), BASE)
    window(c, 90, 330, 900, 900, g, 0.3); c.set_source_rgba(*BASE, 0.62); c.paint()
    spotlight(c, 540, 0, 1300, 200, 900, g, 0.08, PAPER)
    # left: 3 hours racing on a clock; right: 15 minute test timer
    hrs = 3 * ease(seg(lt, 0.2, d * 0.55))
    clock(c, 300, 720, 150, 19 * 3600 + hrs * 3600, eout(seg(lt, 0, 0.3)))
    hn = min(3, int(hrs + 0.001))
    if hn >= 1: text(c, "1 HOUR" if hn == 1 else f"{hn} HOURS", 300, 980, 80, GOLD, 1)
    text(c, "HIDING ANSWERS", 300, 1030, 28, SAGE, eout(seg(lt, 0, 0.3)), BODY, True, track=3)
    wrapper(c, 300, 1180, 1.0, seg(lt, 0.2, d * 0.55), 1, 9)
    ka = eout(seg(lt, d * 0.6, d * 0.6 + 0.35))
    if ka > 0:
        c.save(); c.translate(780, 720); c.scale(ka, ka)
        glow(c, 0, 0, 220, RED, 0.15)
        c.arc(0, 0, 150, 0, 6.2832); c.set_source_rgba(*NIGHT, 0.95); c.fill_preserve(); c.set_source_rgba(*RED, 1); c.set_line_width(6); c.stroke()
        left = 1 - seg(lt, d * 0.6, d)
        c.new_sub_path(); c.arc(0, 0, 130, -math.pi / 2, -math.pi / 2 + 2 * math.pi * left); c.set_source_rgba(*RED, 0.8); c.set_line_width(16); c.stroke()
        text(c, "15", 0, 30, 110, PAPER, 1)
        c.restore()
        text(c, "MIN TEST", 780, 980, 80, RED, ka)
        text(c, "THE TEST ITSELF", 780, 1030, 28, SAGE, ka, BODY, True, track=3)
    tag(c, "FOR A 15 MINUTE TEST", 540, 260, PAPER, eout(seg(lt, d * 0.6, d * 0.6 + 0.3)))


def s4(c, lt, d, g):
    vgrad(c, 0, 0, W, H, lerp3(NIGHT, NAVY, 0.3), BASE)
    window(c, 90, 330, 900, 900, g, 0.3); c.set_source_rgba(*BASE, 0.6); c.paint()
    # LAZY gets crossed out, then a system of gears with one glowing gap a magnifier finds
    ka = clamp(seg(lt, 0.0, 0.25)) * (1 - seg(lt, 1.6, 1.9))
    if ka > 0:
        text(c, "LAZY?", 540, 820, 200, PAPER, ka)
        kx = eout(seg(lt, 0.5, 0.9))
        c.set_source_rgba(*RED, ka); c.set_line_width(20); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(320, 760); c.line_to(320 + 440 * kx, 760 - 80 * kx); c.stroke()
    kg = eout(seg(lt, 1.6, 2.0))
    if kg > 0:
        sp = g * 1.4
        gear(c, 340, 820, 120, sp, SAGE, kg)
        gear(c, 560, 690, 80, -sp * 1.5 + 0.3, PAPER, 0.85 * kg)
        gear(c, 720, 860, 100, -sp * 1.2 + 0.2, SAGE, kg)
        gx, gy = 640, 960
        kf = eout(seg(lt, 2.6, 3.2))
        glow(c, gx, gy, 120 * kf + 1, GOLD, 0.6 * kf * (0.8 + 0.2 * math.sin(g * 8)))
        c.arc(gx, gy, 26 * kf + 0.1, 0, 6.2832); c.set_source_rgba(*GOLD, kf); c.fill()
        mx, my = lerp(250, gx + 40, eout(seg(lt, 2.1, 3.0))), lerp(1150, gy + 40, eout(seg(lt, 2.1, 3.0)))
        c.save(); c.translate(mx, my)
        c.arc(0, 0, 70, 0, 6.2832); c.set_source_rgba(*PAPER, 0.12 * kg); c.fill_preserve(); c.set_source_rgba(*BRONZE, kg); c.set_line_width(12); c.stroke()
        c.set_line_width(22); c.move_to(50, 50); c.line_to(120, 120); c.stroke(); c.restore()
        if kf > 0: tag(c, "THE GAP", gx, gy - 70, GOLD, kf)
        headline(c, "HE STUDIES", "THE SYSTEM", GOLD, lt - 1.6)


def s5(c, lt, d, g):
    tC = 1.0; tG = d * 0.55
    sx, sy = shake(lt, tC, tC + 0.4, 12)
    c.save(); c.translate(sx, sy)
    c.save(); cam(c, lt, d, 1.0, 1.05, 540, 1050)
    classroom(c, g, 0.7 if lt < tG else 0.35)
    gk = ease(seg(lt, tG, tG + 0.6))
    if gk < 1:
        person(c, 470, 1290, lerp(1.05, 1.3, gk), dict(KID, arm_r=-0.6, fore_r=2.0, look=0.4, smile=lerp(0.3, -0.6, seg(lt, tC, tC + 0.3))), a=1 - gk)
    if gk > 0:
        person(c, 470, 1290, lerp(1.05, 1.3, gk), dict(ADULT, arm_r=-1.4, fore_r=0.1, look=0.6, smile=0.6), a=gk)
    if lt < tG: schooldesk(c, 470, 1290, 380, 1.0, 1 - gk)
    c.restore()
    c.restore()
    if lt < tG:
        c.set_source_rgba(*RED, 0.12 * (0.5 + 0.5 * math.sin(lt * 14)) * clamp(seg(lt, tC, tC + 0.2))); c.paint()
        stamp(c, "CAUGHT", 540, 560, lt, tC, RED, size=120)
        headline(c, "CHEATING", "IS WRONG", RED, lt, y=280)
    else:
        # a target board REAL PROBLEMS and a gold aim line
        kt = back(seg(lt, tG + 0.2, tG + 0.6)); at = clamp(seg(lt, tG + 0.2, tG + 0.45))
        c.save(); c.translate(820, 760); c.scale(max(kt, 0.02), max(kt, 0.02))
        for r_, col in ((150, PAPER), (110, RED), (70, PAPER), (32, RED)):
            c.arc(0, 0, r_, 0, 6.2832); c.set_source_rgba(*col, at); c.fill()
        c.restore()
        ka = eout(seg(lt, tG + 0.6, tG + 1.2))
        c.set_source_rgba(*GOLD, ka); c.set_dash([18, 14], -lt * 80); c.set_line_width(6)
        c.move_to(560, 860); c.line_to(lerp(560, 810, ka), lerp(860, 770, ka)); c.stroke(); c.set_dash([])
        if ka > 0.95: glow(c, 820, 760, 80, GOLD, 0.6)
        tag(c, "REAL PROBLEMS", 820, 970, GOLD, at)
        headline(c, "AIM THAT", "BRAIN", GOLD, lt - tG, y=280)


def scooter(c, x, y, s, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for wx in (-60, 60): c.arc(wx, 30, 26, 0, 6.2832); c.set_source_rgba(*PAPER, a); c.fill(); c.arc(wx, 30, 10, 0, 6.2832); c.set_source_rgba(*BASE, a); c.fill()
    c.move_to(-70, 20); c.line_to(60, 20); c.line_to(80, -40); c.set_source_rgba(*SAGE, a); c.set_line_width(12); c.stroke()
    rrect(c, -80, -50, 70, 60, 8); c.set_source_rgba(*RED, a); c.fill()
    c.restore()


def shop(c, x, y, s, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -80, -50, 160, 100, 6); c.set_source_rgba(*NAVY, a); c.fill()
    for k in range(4): c.move_to(-80 + k * 40, -50); c.line_to(-60 + k * 40, -80); c.line_to(-40 + k * 40, -50); c.set_source_rgba(*(RED if k % 2 else PAPER), a); c.fill()
    for k, (bx, by, r) in enumerate([(-40, 20, 0.3), (0, 30, -0.4), (40, 14, 0.6)]):
        c.save(); c.translate(bx, by); c.rotate(r); rrect(c, -18, -18, 36, 36, 4); c.set_source_rgba(*BRONZE, a); c.fill(); c.restore()
    c.restore()


def billdoc(c, x, y, s, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -55, -75, 110, 150, 6); c.set_source_rgba(*PAPER, a); c.fill()
    c.set_source_rgba(*SAGE, a); c.set_line_width(4)
    for k in range(5): c.move_to(-40, -50 + k * 18); c.line_to(30 - (k % 2) * 25, -50 + k * 18); c.stroke()
    text(c, "???", 0, 60, 40, RED, a)
    c.restore()


def s6(c, lt, d, g):
    vgrad(c, 0, 0, W, H, lerp3(NIGHT, NAVY, 0.3), BASE)
    city(c, 0, 960, W, 330, g, 0.4); floor(c, 1290)
    c.set_source_rgba(*BASE, 0.35); c.paint()
    items = [("SLOW DELIVERY", scooter, 0.1), ("MESSY SHOP", shop, d * 0.24), ("CONFUSING BILL", billdoc, d * 0.45)]
    fix0 = d * 0.62
    for i, (nm, fn, t0) in enumerate(items):
        k = back(seg(lt, t0, t0 + 0.4)); a = clamp(seg(lt, t0, t0 + 0.25))
        if a <= 0: continue
        x = 200 + i * 340; y = 780
        c.save(); c.translate(x, y + 10 * math.sin(g * 2 + i)); c.scale(max(k, 0.02), max(k, 0.02))
        rrect(c, -150, -140, 300, 280, 24); c.set_source_rgba(*NIGHT, 0.95 * a); c.fill_preserve()
        fixed = seg(lt, fix0 + i * 0.3, fix0 + i * 0.3 + 0.3)
        c.set_source_rgba(*lerp3(RED, LIME, fixed), a); c.set_line_width(4); c.stroke()
        fn(c, 0, -20, 0.9, a)
        text(c, nm, 0, 115, 26, PAPER, a, BODY, True, track=1)
        if fixed > 0:
            kk = back(fixed); c.save(); c.translate(105, -105); c.scale(max(kk, 0.02), max(kk, 0.02))
            c.arc(0, 0, 34, 0, 6.2832); c.set_source_rgba(*LIME, 1); c.fill()
            c.set_source_rgba(*BASE, 1); c.set_line_width(8); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(-14, 0); c.line_to(-3, 12); c.line_to(16, -12); c.stroke(); c.restore()
        c.restore()
        # a coin flies from each fixed card into the pile
        tc = fix0 + i * 0.3 + 0.2
        if lt > tc:
            u = seg(lt, tc, tc + 0.6)
            if u < 1: coin(c, lerp(x, 540, u), lerp(y, 1150, u) - 200 * math.sin(math.pi * u), u * 10, 1.2)
    n = sum(1 for i in range(3) if lt > fix0 + i * 0.3 + 0.8)
    for j in range(n * 4):
        coin(c, 480 + (j % 4) * 40, 1240 - (j // 4) * 22, 0, 1.0)
    if lt > fix0:
        kk = eout(seg(lt, fix0, fix0 + 0.3)); tag(c, f"PROBLEMS FIXED  ·  {n}", 540, 1060, GOLD, kk)
    headline(c, "FIX THE GAP", "GET PAID", LIME, lt, y=280)


def s7(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.05, 1.0, 540, 1000)
    classroom(c, g, 0.5)
    spotlight(c, 540, 0, 1290, 160, 560, g, 0.2)
    person(c, 540, 1290, 1.35, dict(ADULT, phone=True, arm_r=-0.35, fore_r=1.9, arm_l=0.12, fore_l=-0.1, smile=0.9,
                                     blink=1.0 if (g % 2.5) < 0.1 else 0))
    c.restore()
    headline(c, "KNOW A KID", "LIKE THIS?", GOLD, lt)
    k = back(seg(lt, 0.4, 0.9)); a = clamp(seg(lt, 0.4, 0.7))
    c.save(); c.translate(540, 560); c.scale(max(k, 0.02), max(k, 0.02))
    glow(c, 0, 0, 360, GOLD, 0.15 * a)
    rrect(c, -300, -60, 600, 120, 60); c.set_source_rgba(*GOLD, a); c.fill()
    text(c, "SEND THIS TO THEM", 0, 22, 56, BASE, a)
    c.restore()


def sfx(starts, durs):
    out = [(s - 0.22, "whoosh", -24) for s in starts[1:]]
    out += [(starts[5] + 1.0, "stomp", -22), (starts[6] + durs[6] * 0.62 + 0.3, "coin", -24), (starts[6] + durs[6] * 0.62 + 0.6, "coin", -26),
            (starts[6] + durs[6] * 0.62 + 0.9, "coin", -28)]
    return out


EP = {"voice": "cheatkid", "lines": LINES, "tempo": 1.05, "lead": 0.25, "gap": 0.2, "tail": 1.2,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m02_lofi_focus.mp3", "music_vol": 0.16, "sfx": sfx,
      "keys": ("cheats", "richest", "answers", "chips", "gum", "lazy", "gap", "wrong", "caught", "problems", "pay", "kid")}

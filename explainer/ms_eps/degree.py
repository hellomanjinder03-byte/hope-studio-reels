"""Remake of @motionhabitsclub Dg23QDtIuRt (32 s, 60K likes) "Degree vs Skill", split screen, wordless.
Left DEGREE, right SKILL. DAY 1: Degree graduates on a stage under fairy lights (diploma up, crowd, confetti); Skill
fixes watches at a folding table in a dark alley under one street lamp, a customer comes, takes a watch, pays cash.
YEAR 3: Degree walks into a cold blue cubicle (clock, diploma on the wall) and sits typing; Skill has a small wooden
shop "WATCHES", a customer pays at the counter. YEAR 10: Degree at the same desk; Skill owns a lit gold boutique "SKILL"
with spotlit watches and a queue behind a velvet rope. Then both out on the street at night: Degree walks home with
a briefcase, Skill steps out of his boutique, offers his hand: "Come work for me."
Our differences: white stick figures (page style), gold accents, a wall clock that races, Degree's tie, the cash is
gold coins + note, our own final line."""
import math
import numpy as np
import cairocffi as cairo
from ms import stick, coin, glow, label, seg, ease, eout, eob, clamp, lerp, GOLD, WHITE, GREY, text
import arena as A

T = 32.0
FY = 1130                       # floor line
S = 1.24
OFF = 110
RED = (0.92, 0.25, 0.3); NAVY = (0.16, 0.2, 0.42); CASH = (0.35, 0.8, 0.45); PALE = (0.66, 0.68, 0.74)
WOOD = (0.42, 0.26, 0.13); WOOD2 = (0.3, 0.18, 0.09)
P1, P2, P3, P4 = 0.0, 8.0, 16.0, 24.0   # Day 1, Year 3, Year 10, street


def walk_feet(x, fy, ph, stride=22, lift=14):
    return ((x + stride * math.sin(ph), fy - lift * max(0, math.cos(ph))), (x - stride * math.sin(ph), fy - lift * max(0, -math.cos(ph))))


def standing(c, x, fy, face=1, hands=None, walk=None, col=WHITE, lean=0.0, bob=0.0, s=S):
    hiph = 84 * s
    if walk is not None:
        feet = walk_feet(x, fy, walk, 22 * s, 14 * s); bob = abs(math.sin(walk)) * 5
    else:
        feet = ((x - 16 * s, fy), (x + 16 * s, fy))
    hip = (x, fy - hiph + bob)
    sh = (hip[0] + face * math.sin(lean) * 98 * s, hip[1] - math.cos(lean) * 98 * s)
    if hands is None:
        sw = math.sin(walk) * 22 if walk is not None else 0
        hands = ((sh[0] - 22 * s - sw, sh[1] + 58 * s), (sh[0] + 22 * s + sw, sh[1] + 58 * s))
    lb = (-1, -1) if face > 0 else (1, 1)
    ab = (1, 1) if face > 0 else (-1, -1)
    return stick(c, hip, sh, hands, feet, s, col, lbend=lb, abend=ab)


def seated(c, x, seat, fy, face=1, hands=None, lean=0.12, s=S):
    hip = (x, seat)
    sh = (x + face * math.sin(lean) * 98 * s, seat - math.cos(lean) * 98 * s)
    feet = ((x + face * 40 * s, fy), (x + face * 52 * s, fy))
    lb = (-1, -1) if face > 0 else (1, 1)
    ab = (1, 1) if face > 0 else (-1, -1)
    return stick(c, hip, sh, hands, feet, s, WHITE, lbend=lb, abend=ab)


def tag(c, s, x, y, a=1.0):
    A.font(c, 22, "bold"); w = c.text_extents(s)[4] + 24
    A.rr(c, x - w / 2, y - 19, w, 36, 18); c.set_source_rgba(0.97, 0.97, 0.98, a); c.fill()
    text(c, s, x, y + 7, 22, (0.07, 0.07, 0.09), a, "bold")


def tie(c, J, col=RED):
    sh, hip = J["sh"], J["hip"]
    c.set_source_rgb(*col); c.move_to(sh[0] - 5, sh[1] + 5); c.line_to(sh[0] + 5, sh[1] + 5)
    c.line_to(lerp(sh[0], hip[0], 0.45) + 3, lerp(sh[1], hip[1], 0.45)); c.line_to(lerp(sh[0], hip[0], 0.45) - 3, lerp(sh[1], hip[1], 0.45)); c.close_path(); c.fill()


def watch_face(c, x, y, r, a=1.0, gold=False, t=0.0):
    c.set_source_rgba(*((0.85, 0.65, 0.2) if gold else (0.55, 0.56, 0.6)), a); c.arc(x, y, r, 0, 6.3); c.fill()
    c.set_source_rgba(0.96, 0.95, 0.9, a); c.arc(x, y, r * 0.72, 0, 6.3); c.fill()
    c.set_source_rgba(0.1, 0.1, 0.12, a); c.set_line_width(max(1.5, r * 0.12))
    c.move_to(x, y); c.line_to(x + math.sin(t) * r * 0.55, y - math.cos(t) * r * 0.55); c.stroke()
    c.move_to(x, y); c.line_to(x + math.sin(t / 12) * r * 0.38, y - math.cos(t / 12) * r * 0.38); c.stroke()


def cash(c, x, y, a=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot)
    c.set_source_rgba(*CASH, a); A.rr(c, -22, -12, 44, 24, 3); c.fill()
    c.set_source_rgba(0.15, 0.45, 0.22, a); c.arc(0, 0, 6, 0, 6.3); c.fill()
    c.restore()


# ------------------------------------------------------------- backgrounds (clip to a half)
def half(c, side):
    c.save(); c.rectangle(0 if side < 0 else 540, 0, 540, 1920); c.clip()


def bg_stage(c, t):
    g = cairo.LinearGradient(0, 300, 0, FY)
    g.add_color_stop_rgb(0, 0.12, 0.07, 0.2); g.add_color_stop_rgb(1, 0.28, 0.14, 0.3)
    c.set_source(g); c.rectangle(0, 0, 540, 1920); c.fill()
    rnd = np.random.RandomState(4)
    for _ in range(40):   # stars
        x, y = rnd.uniform(0, 540), rnd.uniform(330, 620)
        c.set_source_rgba(1, 1, 1, 0.25 + 0.25 * math.sin(t * 2 + x)); c.arc(x, y, 1.6, 0, 6.3); c.fill()
    # hall with pillars
    c.set_source_rgb(0.2, 0.1, 0.2); c.rectangle(0, 700, 540, FY - 700); c.fill()
    c.move_to(-20, 700); c.line_to(270, 600); c.line_to(560, 700); c.close_path(); c.fill()
    for px in range(30, 540, 72):
        c.set_source_rgba(0.32, 0.18, 0.3, 1); c.rectangle(px, 720, 26, FY - 820); c.fill()
    # fairy lights: two swags
    for k, (y0, sag) in enumerate(((640, 70), (700, 50))):
        for i in range(24):
            u = i / 23; x = u * 540; y = y0 + sag * 4 * u * (1 - u)
            tw = 0.6 + 0.4 * math.sin(t * 5 + i * 1.7 + k)
            glow(c, x, y, 16, (1, 0.82, 0.5), 0.45 * tw)
            c.set_source_rgba(1, 0.9, 0.65, tw); c.arc(x, y, 3.2, 0, 6.3); c.fill()
    # cheering crowd behind
    for i in range(11):
        x = 18 + i * 50; jump = abs(math.sin(t * 4.2 + i * 1.3)) * 10
        c.set_source_rgb(0.1, 0.05, 0.11); c.arc(x, FY - 175 - jump, 17, 0, 6.3); c.fill()
        c.rectangle(x - 18, FY - 160 - jump, 36, 90); c.fill()
        if i % 3 == 0:
            c.set_line_width(8); c.set_line_cap(1); c.move_to(x + 12, FY - 150 - jump); c.line_to(x + 24, FY - 205 - jump); c.stroke()
    # stage
    c.set_source_rgb(0.2, 0.1, 0.17); c.rectangle(0, FY - 50, 540, 50); c.fill()
    c.set_source_rgb(0.42, 0.22, 0.34); c.rectangle(0, FY - 52, 540, 5); c.fill()
    glow(c, 270, FY - 220, 240, (1, 0.8, 0.55), 0.18)
    c.set_source_rgb(0.09, 0.05, 0.09); c.rectangle(0, FY, 540, 900); c.fill()


def bg_alley(c, t):
    c.set_source_rgb(0.13, 0.09, 0.07); c.rectangle(540, 0, 540, 1920); c.fill()
    for row in range(0, 30):   # bricks
        y = 300 + row * 30; off = 0 if row % 2 else 40
        for bx in range(540 - off, 1080, 80):
            c.set_source_rgba(0.2, 0.13, 0.1, 1); c.rectangle(bx + 3, y + 3, 74, 24); c.fill()
    # lit window
    c.set_source_rgb(0.9, 0.62, 0.28); c.rectangle(860, 380, 90, 120); c.fill()
    c.set_source_rgb(0.13, 0.09, 0.07); c.rectangle(902, 380, 6, 120); c.rectangle(860, 437, 90, 6); c.fill()
    # lamp + cone
    c.set_source_rgb(0.2, 0.2, 0.22); c.rectangle(700, 560, 60, 10); c.fill()
    c.rectangle(752, 540, 8, 40); c.fill()
    c.move_to(690, 570); c.line_to(740, 570); c.line_to(730, 590); c.line_to(700, 590); c.close_path(); c.fill()
    fl = 0.93 + 0.07 * math.sin(t * 13) * math.sin(t * 3.1)
    g = cairo.LinearGradient(0, 590, 0, FY)
    g.add_color_stop_rgba(0, 1, 0.8, 0.45, 0.42 * fl); g.add_color_stop_rgba(1, 1, 0.8, 0.45, 0.06)
    c.set_source(g); c.move_to(700, 590); c.line_to(730, 590); c.line_to(880, FY); c.line_to(560, FY); c.close_path(); c.fill()
    glow(c, 715, 595, 40, (1, 0.85, 0.5), 0.8 * fl)
    c.set_source_rgb(0.07, 0.05, 0.05); c.rectangle(540, FY, 540, 900); c.fill()


def bg_office(c, t, year10=False):
    g = cairo.LinearGradient(0, 300, 0, FY)
    g.add_color_stop_rgb(0, 0.1, 0.13, 0.18); g.add_color_stop_rgb(1, 0.2, 0.25, 0.32)
    c.set_source(g); c.rectangle(0, 0, 540, 1920); c.fill()
    # cubicle walls
    c.set_source_rgb(0.25, 0.3, 0.37); c.rectangle(40, 720, 470, FY - 720); c.fill()
    c.set_source_rgb(0.32, 0.37, 0.45); c.rectangle(40, 712, 470, 12); c.rectangle(36, 712, 12, FY - 712); c.fill()
    # fluorescent tube + cold cone
    fl = 1 if (t * 7) % 9 > 0.4 else 0.6
    c.set_source_rgba(0.85, 0.93, 1, fl); A.rr(c, 150, 610, 240, 12, 6); c.fill()
    g = cairo.LinearGradient(0, 620, 0, FY); g.add_color_stop_rgba(0, 0.7, 0.85, 1, 0.2 * fl); g.add_color_stop_rgba(1, 0.7, 0.85, 1, 0.03)
    c.set_source(g); c.move_to(150, 622); c.line_to(390, 622); c.line_to(500, FY); c.line_to(40, FY); c.close_path(); c.fill()
    # clock (races), diploma frame, calendar, sticky notes
    cx, cy = 100, 790
    c.set_source_rgb(0.9, 0.92, 0.95); c.arc(cx, cy, 28, 0, 6.3); c.fill()
    c.set_source_rgb(0.15, 0.15, 0.2); c.set_line_width(3)
    a = t * 9
    c.move_to(cx, cy); c.line_to(cx + math.sin(a) * 20, cy - math.cos(a) * 20); c.stroke()
    c.move_to(cx, cy); c.line_to(cx + math.sin(a / 12) * 13, cy - math.cos(a / 12) * 13); c.stroke()
    c.set_source_rgb(0.55, 0.42, 0.25); c.rectangle(250, 760, 110, 76); c.fill()
    c.set_source_rgb(0.94, 0.92, 0.86); c.rectangle(258, 768, 94, 60); c.fill()
    label(c, "DIPLOMA", 305, 792, 12, (0.4, 0.35, 0.3))
    c.set_source_rgb(0.6, 0.3, 0.3); c.rectangle(285, 806, 40, 4); c.fill()
    c.set_source_rgb(0.92, 0.92, 0.95); c.rectangle(80, 860, 60, 56); c.fill()
    c.set_source_rgb(*RED); c.rectangle(80, 860, 60, 14); c.fill()
    pg = int(t * 3) % 31 + 1 if t > P2 else 1
    label(c, str(pg), 110, 906, 22, (0.2, 0.2, 0.25))
    for i, (sx, sy) in enumerate(((400, 780), (430, 820), (395, 850), (460, 790))):
        c.set_source_rgb(*((0.95, 0.85, 0.35) if i % 2 else (0.95, 0.6, 0.7))); c.rectangle(sx, sy, 26, 26); c.fill()
    if year10:   # more notes, papers piled
        for i in range(5):
            c.set_source_rgb(0.95, 0.85, 0.35); c.rectangle(170 + i * 34, 880 + (i % 2) * 20, 24, 24); c.fill()
    # desk, monitor, chair
    c.set_source_rgb(0.18, 0.2, 0.25); c.rectangle(240, FY - 160, 270, 14); c.fill()
    c.rectangle(490, FY - 146, 12, 146); c.rectangle(250, FY - 146, 10, 146); c.fill()
    c.set_source_rgb(0.12, 0.13, 0.16); A.rr(c, 360, FY - 300, 120, 92, 6); c.fill()
    c.set_source_rgba(0.45, 0.7, 1, 0.85); A.rr(c, 367, FY - 293, 106, 76, 4); c.fill()
    for i in range(4):
        w = 30 + 40 * ((i * 37 + int(t * 6)) % 7) / 7
        c.set_source_rgba(1, 1, 1, 0.6); c.rectangle(376, FY - 282 + i * 16, w, 5); c.fill()
    c.set_source_rgb(0.12, 0.13, 0.16); c.rectangle(412, FY - 208, 14, 48); c.fill()
    c.set_source_rgb(0.3, 0.32, 0.38); c.rectangle(300, FY - 168, 90, 8); c.fill()
    glow(c, 420, FY - 250, 120, (0.45, 0.7, 1), 0.2)
    if year10:
        c.set_source_rgb(0.9, 0.9, 0.92)
        for i in range(6): c.rectangle(268, FY - 172 - i * 7, 60, 5); c.fill()
    c.set_source_rgb(0.07, 0.08, 0.1); c.rectangle(0, FY, 540, 900); c.fill()


def chair(c):
    c.set_source_rgb(0.1, 0.11, 0.14)
    c.rectangle(130, FY - 84, 110, 12); c.fill()
    c.rectangle(120, FY - 200, 14, 120); c.fill()
    c.rectangle(184, FY - 72, 10, 66); c.fill()
    c.set_line_width(6); c.move_to(150, FY - 6); c.line_to(228, FY - 6); c.stroke()


def bg_shop(c, t):
    c.set_source_rgb(0.36, 0.22, 0.11); c.rectangle(540, 0, 540, 1920); c.fill()
    for x in range(540, 1080, 46):
        c.set_source_rgba(0, 0, 0, 0.15); c.rectangle(x, 500, 3, FY - 500); c.fill()
    g = cairo.RadialGradient(780, 700, 0, 780, 700, 520); g.add_color_stop_rgba(0, 1, 0.75, 0.35, 0.35); g.add_color_stop_rgba(1, 1, 0.7, 0.3, 0)
    c.set_source(g); c.rectangle(540, 300, 540, FY); c.fill()
    c.set_source_rgb(0.2, 0.12, 0.06); c.rectangle(540, 300, 540, 200); c.fill()
    # sign
    c.set_source_rgb(0.55, 0.36, 0.18); A.rr(c, 640, 540, 240, 64, 8); c.fill()
    c.set_source_rgb(0.3, 0.18, 0.08); c.set_line_width(4); A.rr(c, 640, 540, 240, 64, 8); c.stroke()
    text(c, "WATCHES", 760, 588, 40, (1, 0.9, 0.7), 1, "anton")
    # shelves of watches + wall clocks
    for r in range(2):
        y = 700 + r * 90
        c.set_source_rgb(*WOOD2); c.rectangle(800, y + 22, 240, 10); c.fill()
        for i in range(6):
            watch_face(c, 820 + i * 38, y + 8, 12, 1, (i + r) % 3 == 0, t * 2 + i)
    for i, (x, y) in enumerate(((600, 690), (660, 740), (610, 790))):
        watch_face(c, x, y, 24, 1, False, t * 1.5 + i)
    glow(c, 760, 640, 50, (1, 0.85, 0.5), 0.8)
    c.set_source_rgb(0.15, 0.1, 0.05); c.rectangle(540, FY, 540, 900); c.fill()


def counter(c):
    c.set_source_rgb(*WOOD); c.rectangle(560, FY - 100, 250, 100); c.fill()
    c.set_source_rgb(*WOOD2); c.rectangle(552, FY - 110, 266, 14); c.fill()
    for i in range(3):
        c.set_source_rgba(0, 0, 0, 0.18); c.rectangle(590 + i * 75, FY - 90, 4, 80); c.fill()
    watch_face(c, 600, FY - 122, 12, 1, False, 0.5)


def bg_boutique(c, t, k=1.0):
    c.set_source_rgb(0.08, 0.08, 0.12); c.rectangle(540, 0, 540, 1920); c.fill()
    for x in range(570, 1080, 90):
        c.set_source_rgba(0.85, 0.65, 0.25, 0.35 * k); c.rectangle(x, 300, 2, FY - 300); c.fill()
    # SKILL letters
    glow(c, 810, 575, 230, GOLD, 0.35 * k)
    text(c, "SKILL", 810, 610, 84, (1, 0.82, 0.38), k, "anton")
    # spotlights + glass cases
    for i, x in enumerate((640, 760, 880)):
        g = cairo.LinearGradient(0, 650, 0, 900); g.add_color_stop_rgba(0, 1, 0.9, 0.65, 0.42 * k); g.add_color_stop_rgba(1, 1, 0.9, 0.65, 0)
        c.set_source(g); c.move_to(x - 6, 650); c.line_to(x + 6, 650); c.line_to(x + 46, 900); c.line_to(x - 46, 900); c.close_path(); c.fill()
        c.set_source_rgba(0.2, 0.18, 0.15, k); c.rectangle(x - 34, 790, 68, 70); c.fill()
        c.set_source_rgba(0.85, 0.65, 0.25, k); c.set_line_width(2); c.rectangle(x - 34, 790, 68, 70); c.stroke()
        watch_face(c, x, 825, 18, k, True, t * 2 + i)
        glow(c, x, 825, 40, GOLD, 0.35 * k)
    # pedestal with the hero watch
    c.set_source_rgba(0.05, 0.05, 0.06, k); c.rectangle(985, FY - 170, 46, 170); c.fill()
    watch_face(c, 1008, FY - 186, 14, k, True, t * 2)
    glow(c, 1008, FY - 190, 60, GOLD, 0.45 * k)
    c.set_source_rgb(0.04, 0.04, 0.06); c.rectangle(540, FY, 540, 900); c.fill()
    c.set_source_rgba(0.85, 0.65, 0.25, 0.4 * k); c.rectangle(540, FY, 540, 3); c.fill()


def rope(c, k=1.0):
    for x in (860, 1060):
        c.set_source_rgba(0.85, 0.65, 0.25, k); c.rectangle(x - 4, FY - 90, 8, 90); c.fill()
        c.arc(x, FY - 94, 9, 0, 6.3); c.fill()
    c.set_source_rgba(0.75, 0.1, 0.16, k); c.set_line_width(7); c.move_to(860, FY - 88); c.curve_to(920, FY - 50, 1000, FY - 50, 1060, FY - 88); c.stroke()


def bg_street(c, t):
    g = cairo.LinearGradient(0, 300, 0, FY); g.add_color_stop_rgb(0, 0.06, 0.07, 0.16); g.add_color_stop_rgb(1, 0.13, 0.12, 0.2)
    c.set_source(g); c.rectangle(0, 0, 1080, 1920); c.fill()
    c.set_source_rgb(0.17, 0.15, 0.2); c.rectangle(0, 700, 620, FY - 700); c.fill()
    for row in range(14):
        y = 710 + row * 30; off = 0 if row % 2 else 40
        for bx in range(-off, 620, 80):
            c.set_source_rgba(0.21, 0.19, 0.25, 1); c.rectangle(bx + 3, y + 3, 74, 24); c.fill()
    for (wx, wy, lit) in ((60, 760, 1), (200, 760, 0), (340, 760, 1), (480, 780, 0)):
        c.set_source_rgb(*((0.95, 0.7, 0.35) if lit else (0.1, 0.1, 0.15))); c.rectangle(wx, wy, 60, 80); c.fill()
    for dx in (120, 320):
        c.set_source_rgb(0.12, 0.1, 0.16); c.rectangle(dx, FY - 150, 70, 150); c.fill()
    # the boutique facade on the right
    c.set_source_rgb(0.08, 0.08, 0.12); c.rectangle(620, 420, 460, FY - 420); c.fill()
    for x in range(640, 1080, 70):
        c.set_source_rgba(0.85, 0.65, 0.25, 0.35); c.rectangle(x, 430, 2, FY - 430); c.fill()
    glow(c, 850, 520, 220, GOLD, 0.35)
    text(c, "SKILL", 850, 560, 80, (1, 0.82, 0.38), 1, "anton")
    for i, x in enumerate((700, 800, 900, 1000)):
        g = cairo.LinearGradient(0, 600, 0, 760); g.add_color_stop_rgba(0, 1, 0.9, 0.65, 0.35); g.add_color_stop_rgba(1, 1, 0.9, 0.65, 0)
        c.set_source(g); c.move_to(x - 5, 600); c.line_to(x + 5, 600); c.line_to(x + 32, 760); c.line_to(x - 32, 760); c.close_path(); c.fill()
        c.set_source_rgb(0.18, 0.16, 0.13); c.rectangle(x - 26, 700, 52, 52); c.fill()
        watch_face(c, x, 726, 14, 1, i != 2, t * 2 + i)
    # warm door light spilling on the pavement
    g = cairo.RadialGradient(960, FY, 0, 960, FY, 300); g.add_color_stop_rgba(0, 1, 0.78, 0.4, 0.35); g.add_color_stop_rgba(1, 1, 0.78, 0.4, 0)
    c.set_source(g); c.rectangle(600, FY - 300, 480, 340); c.fill()
    c.set_source_rgb(0.9, 0.72, 0.4); c.rectangle(930, FY - 200, 80, 200); c.fill()
    c.set_source_rgb(0.08, 0.08, 0.1); c.rectangle(0, FY, 1080, 900); c.fill()
    c.set_source_rgba(1, 1, 1, 0.06); c.rectangle(0, FY, 1080, 3); c.fill()


# ------------------------------------------------------------- characters per period
def degree_day1(c, t):
    x = 270
    k = seg(t, 0, P2)
    wave = math.sin(t * 3.2)
    lean = 0.04 * wave
    # gown behind the body
    hip = (x, FY - 50 - 84 * S); sh = (hip[0], hip[1] - 98 * S)
    c.set_source_rgb(*NAVY); c.move_to(sh[0] - 22, sh[1] + 6); c.line_to(sh[0] + 22, sh[1] + 6); c.line_to(x + 44, FY - 50 - 46); c.line_to(x - 44, FY - 50 - 46); c.close_path(); c.fill()
    up = (sh[0] + 30 + 8 * wave, sh[1] - 66 + 6 * wave)
    J = standing(c, x, FY - 50, 1, hands=((sh[0] - 26, sh[1] + 58), up), lean=lean)
    c.set_source_rgb(*RED); c.set_line_width(7); c.move_to(J["sh"][0] - 10, J["sh"][1] + 4); c.line_to(J["sh"][0] - 14, J["sh"][1] + 60); c.stroke()
    c.move_to(J["sh"][0] + 10, J["sh"][1] + 4); c.line_to(J["sh"][0] + 14, J["sh"][1] + 60); c.stroke()
    # cap
    hd = J["head"]
    c.set_source_rgb(0.06, 0.06, 0.1); c.move_to(hd[0] - 30, hd[1] - 16); c.line_to(hd[0], hd[1] - 28); c.line_to(hd[0] + 30, hd[1] - 16); c.line_to(hd[0], hd[1] - 6); c.close_path(); c.fill()
    c.set_source_rgb(*GOLD); c.set_line_width(3); c.move_to(hd[0], hd[1] - 17); c.line_to(hd[0] + 24, hd[1] - 4 + 4 * wave); c.stroke()
    # diploma
    hx, hy = J["hands"][1]
    c.save(); c.translate(hx, hy); c.rotate(-0.5 + 0.1 * wave)
    c.set_source_rgb(0.97, 0.95, 0.88); A.rr(c, -10, -36, 20, 52, 6); c.fill()
    c.set_source_rgb(*RED); c.rectangle(-11, -12, 22, 6); c.fill(); c.restore()
    # confetti
    for j in range(26):
        ph = (t * 0.28 + j * 0.091) % 1
        cx = (j * 97) % 520 + 10 + 12 * math.sin(t * 2 + j)
        c.save(); c.translate(cx, 330 + ph * 780); c.rotate(t * 3 + j)
        c.set_source_rgba(*((GOLD, (0.95, 0.45, 0.6), (0.5, 0.8, 1))[j % 3]), 0.85 * math.sin(math.pi * ph))
        c.rectangle(-5, -3, 10, 6); c.fill(); c.restore()
    return J["head"]


def skill_day1(c, t):
    # folding table + tray
    tx = 760
    c.set_source_rgb(0.25, 0.22, 0.2); c.set_line_width(6)
    c.move_to(tx - 70, FY); c.line_to(tx + 60, FY - 120); c.move_to(tx + 70, FY); c.line_to(tx - 60, FY - 120); c.stroke()
    c.set_source_rgb(0.32, 0.27, 0.22); c.rectangle(tx - 90, FY - 128, 180, 12); c.fill()
    c.set_source_rgb(0.6, 0.12, 0.16); c.rectangle(tx - 60, FY - 160, 120, 32); c.fill()
    sold = t > 5.8
    for i in range(4):
        if sold and i == 3: continue
        watch_face(c, tx - 42 + i * 28, FY - 144, 10, 1, False, t * 2 + i)
    # skill: left of the table, bent over, fixing
    x = 620
    fix = t < 5.0 or t > 7.6
    sw = math.sin(t * 9)
    hip = (x, FY - 84 * S); lean = 0.38 if fix else 0.15
    sh = (hip[0] + math.sin(lean) * 98 * S, hip[1] - math.cos(lean) * 98 * S)
    if fix:
        hands = ((tx - 50, FY - 150), (tx - 30 + 6 * sw, FY - 158 - 4 * abs(sw)))
    elif t < 6.4:   # hands the watch over
        k = ease(seg(t, 5.0, 5.8))
        hands = ((sh[0] + 20, sh[1] + 60), (lerp(tx + 42, tx + 90, k), lerp(FY - 150, FY - 190, k)))
    else:           # receives cash, lifts it
        k = ease(seg(t, 6.6, 7.1))
        hands = ((sh[0] + 20, sh[1] + 60), (lerp(tx + 80, sh[0] + 30, k), lerp(FY - 190, sh[1] - 40, k)))
    J = stick(c, hip, sh, hands, ((x - 16, FY), (x + 16, FY)), S, WHITE, lbend=(-1, -1), abend=(1, 1))
    c.set_source_rgb(0.55, 0.35, 0.2); c.move_to(J["sh"][0] - 14, J["sh"][1] + 30); c.line_to(J["sh"][0] + 18, J["sh"][1] + 30); c.line_to(hip[0] + 26, hip[1] + 30); c.line_to(hip[0] - 22, hip[1] + 30); c.close_path(); c.fill()
    if fix and sw > 0.8:
        for j in range(4):
            a = j * 1.6 + t * 3
            c.set_source_rgba(1, 0.9, 0.5, 0.9); c.set_line_width(2.5)
            hx, hy = J["hands"][1]; c.move_to(hx + math.cos(a) * 6, hy + math.sin(a) * 6); c.line_to(hx + math.cos(a) * 16, hy + math.sin(a) * 16); c.stroke()
    if not fix and t < 5.8:
        watch_face(c, *J["hands"][1], 10, 1, False, t)
    if 6.6 < t < 8.0:
        cash(c, J["hands"][1][0], J["hands"][1][1] - 8, 1, -0.3)
        glow(c, J["hands"][1][0], J["hands"][1][1], 50, CASH, 0.3)
    # customer from the right
    if t < 3.2: cx = 1140; wk = True
    elif t < 4.9: cx = lerp(1140, tx + 120, ease(seg(t, 3.2, 4.9))); wk = True
    elif t < 7.3: cx = tx + 120; wk = False
    else: cx = lerp(tx + 120, 1160, ease(seg(t, 7.3, 8.0))); wk = True
    face = -1 if t < 7.3 else 1
    if t < 7.3 and t > 4.9:
        csh = (cx, FY - 84 * S - 98 * S)
        if t < 6.0: hh = ((csh[0] - 40, csh[1] + 50), (csh[0] + 20, csh[1] + 58))
        else:
            k = ease(seg(t, 6.0, 6.6)) * (1 - ease(seg(t, 6.8, 7.2)))
            hh = ((lerp(csh[0] + 10, tx + 80, k), lerp(csh[1] + 60, FY - 190, k)), (csh[0] + 20, csh[1] + 58))
        CJ = standing(c, cx, FY, -1, hands=hh, col=PALE)
        if t > 5.8: watch_face(c, CJ["sh"][0] + 14, CJ["sh"][1] + 62, 9, 1, False, t)
        if 6.0 < t < 6.7: cash(c, *CJ["hands"][0], 1, 0.2)
    else:
        standing(c, cx, FY, face, walk=t * 9 if wk else None, col=PALE)
    return J["head"]


def degree_office(c, t, year10=False):
    chair(c)
    if not year10 and t < P2 + 1.3:   # walks in
        x = lerp(-40, 190, ease(seg(t, P2, P2 + 1.3)))
        J = standing(c, x, FY, 1, walk=t * 9)
        tie(c, J); return J["head"]
    if not year10 and t < P2 + 1.8:   # sits down
        k = ease(seg(t, P2 + 1.3, P2 + 1.8))
        hip = (190, lerp(FY - 84 * S, FY - 84, k))
        sh = (hip[0] + 10 * k, hip[1] - 98 * S)
        J = stick(c, hip, sh, ((sh[0] + 30, sh[1] + 55), (sh[0] + 40, sh[1] + 60)), ((190 + 60 * k, FY), (190 + 75 * k, FY)), S, WHITE, lbend=(-1, -1), abend=(1, 1))
        tie(c, J); return J["head"]
    if year10 and t > P4 - 1.4:       # stands, grabs the briefcase and leaves
        k = ease(seg(t, P4 - 1.4, P4 - 0.9))
        x = lerp(190, 120, ease(seg(t, P4 - 0.9, P4)))
        J = standing(c, x, FY, -1, walk=t * 9 if t > P4 - 0.9 else None)
        tie(c, J); briefcase(c, *J["hands"][0]); return J["head"]
    hunch = 0.22 + (0.14 if year10 else 0.0)
    ty = math.sin(t * 22); ty2 = math.sin(t * 22 + 1.7)
    hands = ((318 + 6 * ty, FY - 172 - 6 * max(0, ty)), (352 + 6 * ty2, FY - 172 - 6 * max(0, ty2)))
    J = seated(c, 200, FY - 84, FY, 1, hands, hunch)
    tie(c, J)
    if year10:   # tired: sigh puffs
        ph = (t * 0.7) % 1
        if ph < 0.5:
            c.set_source_rgba(0.8, 0.85, 0.95, 0.5 * (1 - ph * 2)); c.arc(J["head"][0] + 30 + ph * 40, J["head"][1] - 10 - ph * 30, 8 + ph * 10, 0, 6.3); c.fill()
    return J["head"]


def briefcase(c, x, y):
    c.set_source_rgb(0.45, 0.28, 0.14); A.rr(c, x - 24, y + 4, 48, 34, 4); c.fill()
    c.set_source_rgb(0.3, 0.18, 0.08); c.set_line_width(3); A.rr(c, x - 8, y - 4, 16, 10, 3); c.stroke()


def skill_shop(c, t):
    x = 680
    k = seg(t, P2, P3)
    sw = math.sin(t * 8)
    pay = 12.6 < t < 15.4
    hip = (x, FY - 84 * S); sh = (x + 6, hip[1] - 98 * S)
    if not pay:
        lift = 0.5 + 0.5 * math.sin(t * 1.8)
        hands = ((sh[0] + 26, sh[1] + 64 - 30 * lift), (sh[0] + 34 + 8 * sw, sh[1] + 56 - 34 * lift))
    else:
        kk = ease(seg(t, 13.6, 14.1)) * (1 - ease(seg(t, 14.6, 15.0)))
        hands = ((sh[0] + 20, sh[1] + 60), (lerp(sh[0] + 34, 830, kk), lerp(sh[1] + 56, FY - 190, kk)))
    J = stick(c, hip, sh, hands, ((x - 16, FY), (x + 16, FY)), S, WHITE, lbend=(-1, -1), abend=(1, 1))
    c.set_source_rgb(0.55, 0.35, 0.2); c.move_to(J["sh"][0] - 14, J["sh"][1] + 30); c.line_to(J["sh"][0] + 18, J["sh"][1] + 30); c.line_to(hip[0] + 26, hip[1] + 30); c.line_to(hip[0] - 22, hip[1] + 30); c.close_path(); c.fill()
    # loupe
    hd = J["head"]
    c.set_source_rgb(0.1, 0.1, 0.1); c.arc(hd[0] + 14, hd[1] - 2, 6, 0, 6.3); c.fill()
    counter(c)
    # customer
    if t < 9.8: return hd
    if t < 13.4: cx = lerp(1160, 890, seg(t, 9.8, 13.4) * 0.5 + 0.5 * ease(seg(t, 9.8, 13.4))); w = True; fc = -1
    elif t < 15.2: cx = 890; w = False; fc = -1
    else: cx = lerp(890, 1160, ease(seg(t, 15.2, P3))); w = True; fc = 1
    if not w:
        csh = (cx, FY - 84 * S - 98 * S)
        kk = ease(seg(t, 13.6, 14.1)) * (1 - ease(seg(t, 14.6, 15.0)))
        CJ = standing(c, cx, FY, -1, hands=((lerp(csh[0] - 10, 840, kk), lerp(csh[1] + 60, FY - 190, kk)), (csh[0] + 20, csh[1] + 58)), col=PALE)
        if 13.6 < t < 14.4: cash(c, *CJ["hands"][0], 1, 0.2)
        if t > 14.4:
            cash(c, J["hands"][1][0], J["hands"][1][1] - 6, 1, -0.2)
    else:
        standing(c, cx, FY, fc, walk=t * 9, col=PALE)
    return hd


def skill_boutique(c, t):
    k = ease(seg(t, P3, P3 + 0.7))
    bg_boutique(c, t, 0.35 + 0.65 * k)
    # skill in a dark suit, gold watch, hands a gift box to the front customer
    x = 680
    hip = (x, FY - 84 * S); sh = (x + 4, hip[1] - 98 * S)
    cyc = (t - P3) % 2.6
    kk = ease(seg(cyc, 0.5, 1.0)) * (1 - ease(seg(cyc, 1.5, 2.0)))
    hands = ((sh[0] - 22, sh[1] + 58), (lerp(sh[0] + 30, 790, kk), lerp(sh[1] + 58, FY - 175, kk)))
    c.set_source_rgb(0.24, 0.24, 0.3); c.move_to(sh[0] - 22, sh[1] + 4); c.line_to(sh[0] + 22, sh[1] + 4); c.line_to(hip[0] + 24, hip[1] + 16); c.line_to(hip[0] - 24, hip[1] + 16); c.close_path(); c.fill()
    J = stick(c, hip, sh, hands, ((x - 16, FY), (x + 16, FY)), S, WHITE, lbend=(-1, -1), abend=(1, 1))
    tie(c, J, GOLD)
    hx, hy = J["hands"][1]
    c.set_source_rgb(*GOLD); c.arc(hx - 10, hy - 6, 5, 0, 6.3); c.fill()
    if kk > 0.2:
        c.set_source_rgb(0.12, 0.12, 0.14); c.rectangle(hx - 4, hy - 18, 26, 22); c.fill()
        c.set_source_rgb(*GOLD); c.rectangle(hx + 6, hy - 18, 4, 22); c.fill()
    # the queue behind the rope: steps forward each cycle
    step = ease(seg(cyc, 2.0, 2.5))
    for i in range(3):
        qx = 880 + i * 85 - 85 * step
        if qx > 1120: continue
        a = 1.0 if i > 0 or step < 0.5 else 1 - (step - 0.5) * 2
        standing(c, qx, FY, -1, walk=t * 8 if step > 0 and step < 1 else None, col=PALE, s=S * 0.9,
                 hands=None).get("head")
    glow(c, 800, FY - 160, 80, GOLD, 0.3 * kk)
    rope(c, k)
    return J["head"]


def street(c, t):
    bg_street(c, t)
    # degree walks home with a briefcase
    if t < P4 + 3.4:
        dx = lerp(-40, 380, ease(seg(t, P4, P4 + 3.4))); w = True
    else:
        dx = 380; w = False
    stopk = seg(t, P4 + 5.2, P4 + 5.8)
    J = standing(c, dx, FY, 1, walk=t * 8 if w else None, lean=-0.06 * stopk)
    tie(c, J); briefcase(c, *J["hands"][0])
    # skill comes out of the boutique door
    if t < P4 + 1.6: sx = 970; wk = False; a = ease(seg(t, P4 + 0.6, P4 + 1.6))
    elif t < P4 + 4.0: sx = lerp(970, 560, ease(seg(t, P4 + 1.6, P4 + 4.0))); wk = True; a = 1
    else: sx = 560; wk = False; a = 1
    reach = ease(seg(t, P4 + 4.6, P4 + 5.2))
    ssh = (sx, FY - 84 * S - 98 * S)
    hands = None if wk else ((ssh[0] + 22, ssh[1] + 58), (lerp(ssh[0] - 22, ssh[0] - 80, reach), lerp(ssh[1] + 58, ssh[1] + 40, reach)))
    c.set_source_rgba(0.24, 0.24, 0.3, a); c.move_to(ssh[0] - 22, ssh[1] + 4 + (abs(math.sin(t * 8)) * 5 if wk else 0)); c.line_to(ssh[0] + 22, ssh[1] + 4); c.line_to(sx + 24, FY - 84 * S + 16); c.line_to(sx - 24, FY - 84 * S + 16); c.close_path(); c.fill()
    SJ = standing(c, sx, FY, -1, hands=hands, walk=t * 8 if wk else None)
    tie(c, SJ, GOLD)
    hx, hy = SJ["hands"][1]
    c.set_source_rgb(*GOLD); c.arc(hx + 8, hy - 6, 5, 0, 6.3); c.fill()
    return J["head"], SJ["head"]


def bubble(c, s, x, y, k):
    if k <= 0: return
    sc = eob(min(1, k)); al = min(1, k * 3)
    c.save(); c.translate(x, y); c.scale(sc, sc)
    A.font(c, 36, "bold"); w = c.text_extents(s)[4] + 44
    A.rr(c, -w / 2, -34, w, 64, 22); c.set_source_rgba(1, 1, 1, al); c.fill()
    c.move_to(30, 28); c.line_to(50, 52); c.line_to(58, 28); c.fill()
    text(c, s, 0, 12, 36, (0.08, 0.08, 0.1), al, "bold")
    c.restore()


def header(c, t):
    if t >= P4 + 1.6: return
    if t < P2: nm, num, t0 = "DAY", "1", 0
    elif t < P3: nm, num, t0 = "YEAR", "3", P2
    else: nm, num, t0 = "YEAR", "10", P3
    a = 1 - ease(seg(t, P4 + 1.0, P4 + 1.6))
    pop = eob(seg(t, t0, t0 + 0.35)) if t0 > 0 else 1
    c.save(); c.translate(540, 300); c.scale(0.8 + 0.2 * pop, 0.8 + 0.2 * pop)
    A.font(c, 72, "anton"); w1 = c.text_extents(nm + " ")[4]; w2 = c.text_extents(num)[4]
    c.set_source_rgba(0, 0, 0, 0.45 * a); A.rr(c, -(w1 + w2) / 2 - 26, -70, w1 + w2 + 52, 92, 20); c.fill()
    text(c, nm + " ", -(w1 + w2) / 2, 0, 72, WHITE, a, "anton", "l")
    text(c, num, -(w1 + w2) / 2 + w1, 0, 72, GOLD, a, "anton", "l")
    c.restore()


def draw(c, t):
    z = 1 + 0.03 * ((t % 8) / 8)
    c.set_source_rgb(0.05, 0.05, 0.07); c.paint()
    c.save(); c.translate(0, OFF); c.translate(540, 900); c.scale(z, z); c.translate(-540, -900)
    if t < P4:
        half(c, -1)
        if t < P2: bg_stage(c, t); hd = degree_day1(c, t)
        else: bg_office(c, t, t >= P3); hd = degree_office(c, t, t >= P3)
        c.restore()
        half(c, 1)
        if t < P2: bg_alley(c, t); hs = skill_day1(c, t)
        elif t < P3: bg_shop(c, t); hs = skill_shop(c, t)
        else: hs = skill_boutique(c, t)
        c.restore()
        c.restore()
        # divider + name tags
        c.set_source_rgba(1, 1, 1, 0.7); c.rectangle(538, 190, 4, 1210); c.fill()
        dz = lambda p: (540 + (p[0] - 540) * z, 900 + OFF + (p[1] - 900) * z)
        hd2 = dz(hd); hs2 = dz(hs)
        tag(c, "DEGREE", clamp(hd2[0], 80, 460), hd2[1] - (78 if t < P2 else 52))
        tag(c, "SKILL", clamp(hs2[0], 620, 900), hs2[1] - 52)
    else:
        hd, hs = street(c, t)
        c.restore()
        dz = lambda p: (540 + (p[0] - 540) * z, 900 + OFF + (p[1] - 900) * z)
        hd2 = dz(hd); hs2 = dz(hs)
        tag(c, "DEGREE", clamp(hd2[0], 80, 900), hd2[1] - 52)
        tag(c, "SKILL", clamp(hs2[0], 80, 900), hs2[1] - 52)
        bubble(c, "Come work for me.", clamp(hs2[0] - 60, 260, 800), hs2[1] - 150, seg(t, P4 + 5.0, P4 + 5.4))
        e = ease(seg(t, P4 + 6.4, P4 + 7.0))
        if e > 0:
            text(c, "Your degree is a ticket.", 540, 400, 54, WHITE, e, "bold")
            text(c, "Your skill is the business.", 540, 475, 54, GOLD, ease(seg(t, P4 + 6.8, P4 + 7.4)), "bold")
    # quick white flash on each cut
    for tc in (P2, P3, P4):
        f = 1 - seg(t, tc, tc + 0.25)
        if t >= tc and f > 0:
            c.set_source_rgba(1, 1, 1, 0.35 * f); c.paint()
    header(c, t)


def _sfx():
    return [(0.3, "coins_pour", 0.08), (5.3, "whoosh", 0.1), (6.6, "register", 0.18), (6.8, "coin", 0.15),
            (P2, "whoosh", 0.15), (P2 + 1.6, "stomp", 0.08), (13.9, "register", 0.18), (14.1, "coin", 0.15),
            (P3, "whoosh", 0.18), (P3 + 0.2, "chest", 0.15), (18.3, "register", 0.14), (20.9, "register", 0.14), (23.5, "register", 0.14),
            (P4, "whoosh", 0.15), (P4 + 0.8, "pedal", 0.08), (P4 + 5.0, "coin", 0.18), (P4 + 6.4, "coins_pour", 0.15)]


EP = {"seconds": T, "draw": draw, "music": "m05_ambient_piano.mp3", "music_vol": 0.5, "mark": "", "sfx": _sfx()}

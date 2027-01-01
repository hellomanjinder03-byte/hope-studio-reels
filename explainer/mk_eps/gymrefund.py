"""STORY: the gym that pays your fee back if you come 300 days (remake of the idecodethings DhmREmJT_3Y story row in NEWS_RUNBOOK
STORIES, told with our own owner, wife and miser, in dollars). Made 2 Jan 2027 for 3 Jan 18:00 (New Year gym rush).
Maths: 300 members x $100 = $30,000 in the till | 30 finish x $100 = $3,000 refunded (10%) | $30,000 - $3,000 = $27,000 kept.
Crowd by month (story numbers): 300 in January, 120 in February, 45 by summer, 30 in December. A folk story, not a real gym."""
import math
from mk import *
from mk_eps.fedhikes import pill, stamp, pop
from mk_eps.cheatkid import woman

LINES = ["A gym owner promised: come 300 days this year, and get your whole fee back.",
         "300 people paid 100 dollars each. 30,000 dollars in the till.",
         "What if everyone comes? He just took a photo of each member.",
         "The town's biggest miser joined to beat him. He sat on a chair, and left.",
         "Next day, every chair was gone. Only a bike was left.",
         "By February, 120 still came. By summer, 45. By December, 30.",
         "Day 300. 30 envelopes. 3,000 back, 27,000 kept. And the miser? 22 kilos lighter.",
         "He sold a promise most people never keep. Would you make it? Comment YES or NO."]

OWNER = {"top": hexc("#3C5B45"), "hoodie": False, "shirt": hexc("#2A3A30"), "hair": "messy", "hair_col": hexc("#231A18")}
MISER = {"top": hexc("#6A5238"), "hoodie": False, "shirt": SAGE, "hair": "short", "hair_col": hexc("#9A9A9A"), "glasses": True}
WIFE = {"top": WINE, "hoodie": False, "shirt": PAPER, "hair": "slick", "hair_col": hexc("#2C1C18")}


def blink(g, o=0): return 1.0 if ((g + o) % 2.6) < 0.1 else 0


def cam(c, lt, d, z0=1.0, z1=1.07, cx=540, cy=900):
    k = ease(lt / max(d, 0.1)); z = lerp(z0, z1, k); c.translate(cx, cy); c.scale(z, z); c.translate(-cx, -cy)


def gym(c, g, dim=1.0):
    """gym interior at night: big window on the city, mirror strip, dumbbell rack, rubber floor"""
    vgrad(c, 0, 0, W, H, lerp3(NIGHT, NAVY, 0.25), BASE)
    window(c, 80, 330, 920, 700, g, 0.75 * dim)
    c.set_source_rgba(*BASE, 0.25); c.paint()
    floor(c, 1290, hexc("#17161E"))
    for k in range(9):   # rubber floor tiles
        c.set_source_rgba(*PAPER, 0.03); c.rectangle(0, 1300 + k * 70, W, 2); c.fill()
    # dumbbell rack on the right wall
    c.set_source_rgba(*lerp3(BRONZE, BASE, 0.4), dim); c.rectangle(860, 1130, 190, 14); c.fill(); c.rectangle(870, 1144, 10, 146); c.rectangle(1030, 1144, 10, 146); c.fill()
    for k in range(4):
        x = 885 + k * 44
        c.set_source_rgba(*lerp3(SAGE, BASE, 0.3), dim); c.rectangle(x, 1108, 28, 22); c.fill()


def chair(c, x, y, s, a=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.set_source_rgba(*BRONZE, a); c.set_line_width(9)
    for sx in (-50, 50): c.move_to(sx, 0); c.line_to(sx, -120); c.stroke()
    c.move_to(50, -120); c.line_to(54, -260); c.stroke()
    rrect(c, -64, -134, 128, 24, 8); c.set_source_rgba(*RED, a); c.fill()
    rrect(c, 30, -270, 36, 130, 10); c.set_source_rgba(*RED, a); c.fill()
    c.restore()


def bike(c, x, y, s, g, spin=0.0, a=1.0):
    """exercise bike side on, flywheel spins with 'spin' (radians)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(*lerp3(SAGE, BASE, 0.2), a); rrect(c, -170, -20, 340, 20, 8); c.fill()
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(18); c.set_source_rgba(*PAPER, 0.85 * a)
    c.move_to(-110, -20); c.line_to(-40, -200); c.stroke()            # seat post frame
    c.move_to(-40, -200); c.line_to(90, -150); c.stroke()
    c.move_to(90, -150); c.line_to(110, -20); c.stroke()
    c.move_to(90, -150); c.line_to(110, -300); c.stroke()             # handle post
    c.set_line_width(14); c.move_to(80, -300); c.line_to(150, -310); c.stroke()
    rrect(c, -100, -232, 110, 26, 12); c.set_source_rgba(*BASE, a); c.fill()   # seat
    # flywheel
    c.arc(120, -110, 70, 0, 6.2832); c.set_source_rgba(*RED, a); c.fill()
    c.arc(120, -110, 56, 0, 6.2832); c.set_source_rgba(*WINE, a); c.fill()
    c.set_source_rgba(*PAPER, 0.7 * a); c.set_line_width(5)
    for k in range(4):
        an = spin + k * math.pi / 2; c.move_to(120, -110); c.line_to(120 + 50 * math.cos(an), -110 + 50 * math.sin(an)); c.stroke()
    c.restore()


def sitter(c, x, seat_y, s, P, g, pedal=None, a=1.0):
    """a person sitting: upper body from person(), thighs forward, shins down (or pedalling if pedal is an angle)"""
    c.save(); c.rectangle(0, 0, W, seat_y); c.clip()
    person(c, x, seat_y + 200 * s, s, P, a)       # hips (y -200) land on the seat
    c.restore()
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*hexc("#1C2238"), a); c.set_line_width(40 * s)
    for k, sx in enumerate((-1, 1)):
        hx, hy = x + sx * 10 * s, seat_y - 6 * s
        if pedal is None:
            kx, ky = hx + 110 * s, hy; fx, fy = kx + 6 * s, ky + 110 * s
        else:
            an = pedal + k * math.pi; px_, py_ = x + 150 * s + 34 * s * math.cos(an), seat_y + 120 * s + 34 * s * math.sin(an)
            kx, ky = (hx + px_) / 2 + 50 * s, (hy + py_) / 2 - 40 * s; fx, fy = px_, py_
        c.move_to(hx, hy); c.line_to(kx, ky); c.line_to(fx, fy); c.stroke()
        rrect(c, fx - 14 * s, fy - 10 * s, 56 * s, 22 * s, 10 * s); c.set_source_rgba(*PAPER, a); c.fill(); c.set_source_rgba(*hexc("#1C2238"), a)


def calpage(c, x, y, s, top, big, a=1.0, col=RED):
    c.save(); c.translate(x, y); c.scale(s, s)
    glow(c, 0, 0, 220, col, 0.12 * a)
    rrect(c, -120, -130, 240, 260, 20); c.set_source_rgba(*PAPER, a); c.fill()
    c.save(); rrect(c, -120, -130, 240, 260, 20); c.clip(); c.set_source_rgba(*col, a); c.rectangle(-120, -130, 240, 72); c.fill(); c.restore()
    text(c, top, 0, -80, 40, PAPER, a, BODY, True, track=4)
    font(c, HEAD, 120); tw = c.text_extents(big)[4]; sz = 120 if tw < 210 else 120 * 210 / tw
    text(c, big, 0, 70, sz, BASE, a)
    for k in (-60, 60): c.arc(k, -130, 10, 0, 6.2832); c.set_source_rgba(*BRONZE, a); c.fill()
    c.restore()


def board(c, x, y, s, a=1.0, glowk=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    glow(c, 0, 0, 420, GOLD, 0.16 * a * glowk)
    c.set_source_rgba(*BRONZE, a); c.set_line_width(6); c.move_to(-200, -150); c.line_to(-150, -100); c.move_to(200, -150); c.line_to(150, -100); c.stroke()
    rrect(c, -400, -100, 800, 200, 22); c.set_source_rgba(*NIGHT, 0.96 * a); c.fill_preserve(); c.set_source_rgba(*GOLD, a); c.set_line_width(5); c.stroke()
    text(c, "COME 300 DAYS", 0, -8, 76, PAPER, a)
    text(c, "GET YOUR FULL FEE BACK", 0, 62, 40, GOLD, a, BODY, True, track=2)
    c.restore()


def envelope(c, x, y, s, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -60, -40, 120, 80, 8); c.set_source_rgba(*PAPER, a); c.fill()
    c.set_source_rgba(*BRONZE, a); c.set_line_width(3); c.move_to(-60, -40); c.line_to(0, 8); c.line_to(60, -40); c.stroke()
    text(c, "$100", 0, 30, 20, BRONZE, a, BODY, True)
    c.restore()


def tick(c, x, y, s, k, col=LIME, a=1.0):
    c.set_source_rgba(*col, a); c.set_line_width(10 * s); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(x - 24 * s, y); c.line_to(x - 24 * s + 18 * s * clamp(k * 2), y + 18 * s * clamp(k * 2))
    if k > 0.5: c.line_to(x - 6 * s + 34 * s * (k - 0.5) * 2, y + 18 * s - 36 * s * (k - 0.5) * 2)
    c.stroke()


# ---------------- scenes ----------------
def s0(c, lt, d, g):
    # HOOK: board slams down -> day counter races to 300 -> $100 flies back into the member's hand with a cash burst
    tb = 0.25; tc = 0.9; tr = d - 1.4
    z = punch(lt, (tb + 0.2, tr), 0.07); sx, sy = shake(lt, tb + 0.2, tb + 0.6, 12)
    c.save(); apply_punch(c, z, 540, 900, sx, sy)
    c.save(); cam(c, lt, d, 1.0, 1.08, 540, 1000)
    gym(c, g)
    spotlight(c, 300, 0, 1290, 150, 480, g, 0.18)
    person(c, 300, 1290, 1.15, dict(OWNER, arm_r=2.4 + 0.1 * math.sin(g * 6), fore_r=0.3, arm_l=0.2, fore_l=-0.3, look=0.5, smile=0.9, blink=blink(g)))
    c.restore()
    c.restore()
    ab = pop(c, lt, tb, 540, 590, 1.0); board(c, 0, 0, 1.0, ab); c.restore()
    if lt > tc:
        day = int(lerp(1, 300, ease(seg(lt, tc, tr - 0.1))))
        a = pop(c, lt, tc, 800, 960, 0.9); calpage(c, 0, 0, 1, "DAY", str(day), a, GOLD if day == 300 else RED); c.restore()
    if lt > tr:
        burst(c, lt, tr, 800, 960, 16, 3, "bill", spread=700, up=1100)
        stamp(c, lt, tr + 0.1, 760, 1180, "$100 BACK", LIME, -0.1, 52)
    headline(c, "A GYM THAT", "PAYS YOU BACK?", GOLD, lt)
    flash(c, lt, tb + 0.2, GOLD, 0.2)


def s1(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.05, 540, 1000)
    gym(c, g, 0.6)
    c.restore()
    # a queue of members keeps walking in from the right into the till
    n = int(lerp(0, 300, ease(seg(lt, 0.2, d - 0.6))))
    for k in range(7):
        u = ((lt * 0.55 + k / 7) % 1.0)
        x = lerp(1120, 330, u); a = clamp((1 - u) * 6) * clamp(u * 8)
        person(c, x, 1250, 0.42, {"top": [HOOD, WINE, hexc("#3C5B45"), BRONZE][k % 4], "hair": ["messy", "short", "slick"][k % 3],
                                  "arm_r": 0.4 * math.sin(g * 8 + k), "arm_l": -0.4 * math.sin(g * 8 + k), "look": -0.6, "smile": 0.6}, a)
    # till
    c.save(); c.translate(220, 1250)
    rrect(c, -140, -230, 280, 230, 20); c.set_source_rgba(*lerp3(NAVY, BASE, 0.2), 1); c.fill_preserve(); c.set_source_rgba(*GOLD, 0.7); c.set_line_width(3); c.stroke()
    rrect(c, -110, -200, 220, 70, 10); c.set_source_rgba(*BASE, 1); c.fill()
    text(c, "${:,.0f}".format(n * 100), 0, -148, 44, LIME, 1)
    c.restore()
    for k in range(6):
        u = ((lt * 1.6 + k / 6) % 1.0); coin(c, 220 + 20 * math.sin(k * 3), lerp(820, 1020, u), lt * 8 + k, 0.7, clamp((1 - u) * 5) * clamp(seg(lt, 0.3, 0.5)))
    a = clamp(seg(lt, 0.0, 0.3))
    text(c, f"{n}", 760, 640, 170, PAPER, a)
    text(c, "MEMBERS · $100 EACH", 760, 700, 30, SAGE, a, BODY, True, track=2)
    headline(c, "$30,000", "IN THE TILL", LIME, lt, y=250)


def s2(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.06, 540, 1000)
    gym(c, g, 0.55)
    spotlight(c, 300, 0, 1290, 140, 460, g, 0.14, PAPER)
    spotlight(c, 780, 0, 1290, 140, 460, g, 0.16)
    wob = 0.08 * math.sin(g * 9)
    woman(c, 280, 1290, 1.05, dict(WIFE, arm_r=1.2 + wob, fore_r=-0.9, arm_l=-1.2 - wob, fore_l=0.9, look=0.3, smile=-0.8, blink=blink(g, 1)))
    # owner raises a camera and snaps: flash every 0.45 s
    snap = (lt - 0.8) % 0.45 if lt > 0.8 else 1
    person(c, 720, 1290, 1.05, dict(OWNER, arm_r=-2.0, fore_r=-1.1, arm_l=2.0, fore_l=1.1, look=-0.4, smile=0.9, blink=1.0 if snap < 0.1 else 0))
    c.save(); c.translate(680, 1290 - 1.05 * 480)
    rrect(c, -55, -38, 110, 76, 12); c.set_source_rgba(*hexc("#2A2C34"), 1); c.fill()
    c.arc(0, 0, 24, 0, 6.2832); c.set_source_rgba(*NAVY, 1); c.fill(); c.arc(0, 0, 14, 0, 6.2832); c.set_source_rgba(*BASE, 1); c.fill()
    if snap < 0.12: glow(c, 0, 0, 160, PAPER, 0.8 * (1 - snap / 0.12))
    c.restore()
    c.restore()
    # thought bubble over the wife
    a = pop(c, lt, 0.2, 300, 560, 0.9)
    for k, (bx, by, r) in enumerate(((0, 0, 110), (60, 150, 22), (40, 190, 12))):
        c.arc(bx, by, r, 0, 6.2832); c.set_source_rgba(*PAPER, 0.95 * a); c.fill()
    text(c, "300?!", 0, 26, 80, RED, a)
    c.restore()
    # polaroids stack up with a counter
    nph = int(clamp((lt - 0.8) / 0.45 + 1, 0, 8)) if lt > 0.8 else 0
    for k in range(nph):
        c.save(); c.translate(900 + 8 * math.sin(k * 2.1), 720 - k * 14); c.rotate(0.15 * math.sin(k * 1.7))
        rrect(c, -70, -80, 140, 160, 6); c.set_source_rgba(*PAPER, 1); c.fill()
        c.rectangle(-58, -68, 116, 112); c.set_source_rgba(*NAVY, 1); c.fill()
        c.arc(0, -20, 22, 0, 6.2832); c.set_source_rgba(*SKIN, 1); c.fill()
        c.restore()
    if nph:
        text(c, "PHOTO OF EVERY MEMBER", 820, 600 - nph * 14, 24, SAGE, 1, BODY, True, track=2, align="c")
    headline(c, "WHAT IF", "EVERYONE COMES?", RED, lt, y=250)


def s3(c, lt, d, g):
    tin, tsit, tup, tout = 0.0, 1.4, 2.9, d
    c.save(); cam(c, lt, d, 1.0, 1.05, 540, 1050)
    gym(c, g, 0.6)
    spotlight(c, 540, 0, 1290, 150, 520, g, 0.18)
    chair(c, 560, 1290, 1.2)
    if lt < tsit or lt > tup:
        if lt < tsit: x = lerp(1050, 470, eout(seg(lt, tin, tsit - 0.1)))
        else: x = lerp(470, -200, ease(seg(lt, tup + 0.1, tout)))
        stride = math.sin(g * 11)
        person(c, x, 1290, 1.05, dict(MISER, arm_r=0.35 * stride, arm_l=-0.35 * stride, look=-0.7 if lt < tsit else -0.9, smile=0.6, lean=-0.04, blink=blink(g)))
    else:
        sitter(c, 490, 1290 - 1.2 * 122, 1.05, dict(MISER, arm_r=0.5, fore_r=-0.8, arm_l=-0.3, fore_l=0.6, look=0.4 * math.sin(g * 2), smile=0.9, blink=blink(g)), g)
    c.restore()
    # attendance sheet on the wall ticks "DAY 1"
    a = pop(c, lt, tsit + 0.3, 800, 600, 0.9)
    rrect(c, -150, -120, 300, 240, 16); c.set_source_rgba(*PAPER, a); c.fill()
    text(c, "ATTENDANCE", 0, -70, 30, BASE, a, BODY, True, track=2)
    text(c, "MISER   DAY 1", -20, 10, 34, BASE, a, BODY, True)
    tick(c, 100, 50, 1.4, seg(lt, tsit + 0.6, tsit + 1.0), LIME, a)
    c.restore()
    headline(c, "THE TOWN MISER", "JOINS TO BEAT HIM", RED, lt, y=250)


def s4(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.06, 540, 1050)
    gym(c, g, 0.6)
    spotlight(c, 540, 0, 1290, 150, 560, g, 0.22)
    # four chairs fly out of the room one after another
    for k, (x0, dir_) in enumerate(((140, -1), (360, -1), (760, 1), (960, 1))):
        t0 = 0.1 + k * 0.22; u = seg(lt, t0, t0 + 0.6)
        if u >= 1: continue
        chair(c, x0 + dir_ * 900 * u * u, 1290 - 500 * math.sin(math.pi * u * 0.8), 0.8, 1, dir_ * 5 * u)
    pedal = g * 7
    bike(c, 540, 1290, 1.1, g, pedal, 1)
    if lt > 1.5:
        ka = clamp(seg(lt, 1.5, 1.8))
        sitter(c, 470, 1290 - 1.1 * 206, 0.9, dict(MISER, arm_r=-1.2, fore_r=-0.3, arm_l=-1.0, fore_l=-0.2, look=0.5, smile=-0.5, blink=blink(g)), g, pedal, ka)
    c.restore()
    headline(c, "NEXT DAY", "NO CHAIRS", RED, lt, y=250)
    if lt > 1.2: tag(c, "ONLY A BIKE", 540, 520, GOLD, clamp(seg(lt, 1.2, 1.5)))


MONTHS = [("JAN", 300, 0.0), ("FEB", 120, 0.05), ("JUN", 45, 0.42), ("DEC", 30, 0.72)]
_ord = sorted(range(300), key=lambda i: (i * 7919) % 300)      # who quits first (a fixed shuffle)
MISER_I = _ord[-1]


def s5(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.04, 540, 950)
    gym(c, g, 0.4); c.set_source_rgba(*BASE, 0.45); c.paint()
    c.restore()
    cur = 0
    for k, (_, _, f) in enumerate(MONTHS):
        if lt >= f * d: cur = k
    mon, n, f0 = MONTHS[cur]
    prev = MONTHS[cur - 1][1] if cur else 300
    shown = int(lerp(prev, n, ease(seg(lt, f0 * d, f0 * d + 0.7))))
    keep = set(_ord[300 - shown:]) | {MISER_I}
    for i in range(300):   # 20 x 15 little heads
        q, r = i % 20, i // 20; x, y = 110 + q * 45, 640 + r * 36
        on = i in keep
        col = GOLD if i == MISER_I else PAPER
        a = 0.9 if on else 0.08
        c.arc(x, y - 8, 9, 0, 6.2832); c.set_source_rgba(*col, a); c.fill()
        rrect(c, x - 13, y + 4, 26, 16, 7); c.fill()
    mx, my = 110 + (MISER_I % 20) * 45, 640 + (MISER_I // 20) * 36
    glow(c, mx, my, 50, GOLD, 0.5 + 0.2 * math.sin(g * 6))
    text(c, f"{shown}", 760, 520, 130, GOLD if n == 30 else PAPER, 1)
    text(c, "STILL COMING", 760, 570, 26, SAGE, 1, BODY, True, track=2)
    a = pop(c, lt, f0 * d, 280, 460, 0.62); calpage(c, 0, 0, 1, mon, str(n), a, RED if cur else LIME); c.restore()
    if lt > d * 0.78: tag(c, "THE MISER NEVER MISSED A DAY", 540, 1200, GOLD, clamp(seg(lt, d * 0.78, d * 0.78 + 0.3)))
    headline(c, None, "WHO KEPT COMING?", PAPER, lt, y=200)


def s6(c, lt, d, g):
    tA, tB, tC = 0.0, 2.3, 4.6
    c.save(); cam(c, lt, d, 1.0, 1.05, 540, 950)
    gym(c, g, 0.4); c.set_source_rgba(*BASE, 0.5); c.paint()
    c.restore()
    if lt < tB + 0.3:   # phase A: day 300 + 30 envelopes
        fa = 1 - seg(lt, tB, tB + 0.3)
        a = pop(c, lt, 0.05, 540, 470, 0.8); calpage(c, 0, 0, 1, "DAY", "300", a * fa, GOLD); c.restore()
        ne = int(clamp((lt - 0.6) / 0.045, 0, 30)) if lt > 0.6 else 0
        rrect(c, 120, 1060, 840, 30, 8); c.set_source_rgba(*BRONZE, fa); c.fill()
        for i in range(ne):
            q, r = i % 6, i // 6; x, y = 230 + q * 124, 700 + r * 98
            k = back(seg(lt, 0.6 + i * 0.045, 0.85 + i * 0.045)); envelope(c, x, y + 30 * (1 - k), 0.9, fa * clamp(k * 2))
        if ne: text(c, f"{ne} ENVELOPES", 540, 1150, 40, PAPER, fa, BODY, True, track=2)
    if tB <= lt < tC + 0.3:   # phase B: the till splits
        fb = clamp(seg(lt, tB, tB + 0.3)) * (1 - seg(lt, tC, tC + 0.3))
        k = ease(seg(lt, tB + 0.5, tB + 1.4))
        x0, y0, w, h = 140, 720, 800, 180
        text(c, "$30,000 IN THE TILL", 540, 650, 48, PAPER, fb)
        rrect(c, x0, y0, w, h, 20); c.set_source_rgba(*GOLD, fb); c.fill()
        rw = w * 0.1
        rrect(c, x0 + w - rw + 30 * k, y0 + 60 * k, rw, h, 16); c.set_source_rgba(*RED, fb); c.fill()
        text(c, "$27,000 KEPT", x0 + (w - rw) / 2, y0 + 112, 64, BASE, fb)
        kb = clamp(seg(lt, tB + 1.2, tB + 1.6))
        text(c, "$3,000 BACK", 790, y0 + h + 110, 48, RED, fb * kb)
        text(c, "ONLY 10% PAID OUT", 540, y0 + h + 200, 34, SAGE, fb * kb, BODY, True, track=2)
        if lt > tB + 0.6: rain(c, lt, tB + 0.6, 10, 4, "coin", dur=1.5, x0=180, x1=860, y_end=900)
    if lt >= tC:   # phase C: before and after
        fc = clamp(seg(lt, tC + 0.25, tC + 0.5))
        for k, (lbl, fat, x) in enumerate((("DAY 1", 1.3, 330), ("DAY 300", 1.0, 750))):
            kk = back(seg(lt, tC + 0.25 + k * 0.5, tC + 0.7 + k * 0.5))
            c.save(); c.translate(x, 860 + 300 * (1 - kk)); c.rotate(-0.06 + 0.12 * k)
            rrect(c, -180, -250, 360, 470, 10); c.set_source_rgba(*PAPER, fc); c.fill()
            c.save(); c.rectangle(-160, -230, 320, 380); c.clip(); c.set_source_rgba(*NAVY, fc); c.paint()
            c.save(); c.translate(0, 0); c.scale(fat, 1)
            person(c, 0, 380, 0.75, dict(MISER, arm_r=-0.15 if k == 0 else 2.4, fore_r=0.2 if k == 0 else 0.6, arm_l=0.15 if k == 0 else -2.4, fore_l=-0.2 if k == 0 else -0.6,
                                        smile=0.0 if k == 0 else 0.9, blink=blink(g, k)), fc)
            c.restore(); c.restore()
            text(c, lbl, 0, 196, 40, BASE, fc)
            c.restore()
        if lt > tC + 1.2: stamp(c, lt, tC + 1.2, 540, 540, "22 KG LIGHTER", LIME, -0.06, 70)
    headline(c, "THE LAST DAY", None, GOLD, lt, y=250)


def s7(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.06, 1.0, 540, 1000)
    gym(c, g, 0.9)
    spotlight(c, 540, 0, 1290, 160, 560, g, 0.2)
    person(c, 540, 1290, 1.3, dict(OWNER, arm_r=-0.2 + 0.15 * math.sin(g * 3), fore_r=0.3, arm_l=0.15, fore_l=-0.2,
                                   look=0.3 * math.sin(g * 1.3), blink=blink(g), smile=0.9))
    c.restore()
    headline(c, "HE SOLD A PROMISE", "MOST NEVER KEEP", GOLD, lt)
    if lt > 0.6: tag(c, "THE MONEY WORD: BREAKAGE", 540, 500, SAGE, clamp(seg(lt, 0.6, 0.9)))
    if lt > 1.5:
        a = pop(c, lt, 1.5, 280, 660, 0.75 * (1 + 0.04 * math.sin(lt * 8))); pill(c, "YES", 0, 0, LIME, a, 280); c.restore()
    if lt > 1.8:
        a = pop(c, lt, 1.8, 800, 660, 0.75 * (1 + 0.04 * math.sin(lt * 8 + 1))); pill(c, "NO", 0, 0, RED, a, 280); c.restore()
    if lt > 2.4:
        a = pop(c, lt, 2.4, 540, 1110, 1.0); pill(c, "COMMENT + SHARE", 0, 0, GOLD, a, 600, size=58); c.restore()


def sfx(starts, durs):
    out = [(s - 0.22, "whoosh", -24) for s in starts[1:]]
    out += [(starts[0] + 0.45, "stomp", -24), (starts[0] + durs[0] - 1.4, "register", -22)]
    out += [(starts[1] + 0.4 + k * 0.6, "coin", -30) for k in range(5)]
    out += [(starts[3] + 1.4, "stomp", -30), (starts[4] + 0.2, "crash", -30), (starts[4] + 1.6, "pedal", -28)]
    out += [(starts[6] + 0.6, "coins_pour", -26), (starts[6] + 2.8, "register", -24), (starts[6] + 5.8, "stomp", -26)]
    return out


EP = {"voice": "gymrefund", "lines": LINES, "tempo": 1.05, "lead": 0.25, "gap": 0.2, "tail": 1.2,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m02_lofi_focus.mp3", "music_vol": 0.15, "sfx": sfx,
      "keys": ("300", "fee", "till", "photo", "miser", "chair", "bike", "february", "summer", "december", "envelopes", "lighter", "promise", "yes", "no")}

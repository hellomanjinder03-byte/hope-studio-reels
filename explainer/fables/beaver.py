"""Dark Truth story 4: the beaver who keeps building a dam on a dry river = the sunk cost fallacy.
python3 fables/beaver.py <en|hi> out.mp4        python3 fables/beaver.py still <lang> sheet.png T1 T2 ..."""
import math
from common import F, C, E, seg, text, outline, rr, OUT, HERO, GREY, run, bubble, cairo

FUR = (0.60, 0.39, 0.25)
FUR_D = (0.38, 0.24, 0.15)
PAL = (0.44, 0.41, 0.38)      # the friend
TAIL = (0.20, 0.15, 0.12)
WOOD = (0.52, 0.37, 0.23)
RING = (0.78, 0.62, 0.42)
MUD = (0.15, 0.115, 0.085)
WATER = (0.05, 0.10, 0.14)
RED = (0.95, 0.40, 0.40)
BLUE = (0.55, 0.80, 1.0)

EN = ["The water was dropping. The beaver kept building.", "Watch closely.", "All summer, he built this dam. Log after log.",
      "Then the water dropped, lower every day. And every day, he added more logs.", "His friend said, there's water over the hill.",
      "He said... if I stop now, all these logs were for nothing.", "Psychologists call it the sunk cost fallacy: staying because of what you spent.",
      "Already spent. It's gone, whether you stay or leave.", "Think this is about a beaver?",
      "The job you hate... just because you've given it five years.", "You tell yourself: I've come too far.",
      "Same dry river. Still stacking logs.",
      "Ask: starting today, would I choose this? If not, move on. Save this, send it to a friend."]
HI = ["Paani kam ho raha tha. Phir bhi beaver banata raha.", "Dhyaan se dekho.",
      "Poori garmi usne ye baandh banaya. Ek ek lakdi jodkar.", "Phir paani roz neeche gaya. Aur wo roz aur lakdiyan jodta gaya.",
      "Dost ne kaha, pahaadi ke us paar paani hai.", "Usne kaha... ab ruka, to ye saari lakdiyan bekaar.",
      "Psychology mein ise sunk cost fallacy kehte hain: jo laga diya, uske liye ruke rehna.",
      "Jo laga chuke... ruko ya jao, wo wapas nahi aayega.",
      "Lagta hai ye beaver ki baat hai?", "Wo naukri jo pasand nahi... bas isliye kyunki paanch saal de diye.",
      "Khud se kehte ho: ab bahut aage aa gaya.", "Wahi sookhi nadi. Ab bhi lakdiyan jod rahe hain.",
      "Poocho: aaj shuru karta, to yahi chunta? Nahi, to aage badho. Save karo, dost ko bhejo."]
TXT = {
    "en": dict(hook1="THE WATER WAS DROPPING.", hook2="HE KEPT BUILDING.", lid="en", save="SAVE THIS", send="SEND IT TO A FRIEND",
               pre="PSYCHOLOGISTS CALL IT", t1="SUNK COST", t2="FALLACY", day="DAY", over="WATER OVER THE HILL",
               much="IF I STOP, IT WAS ALL FOR NOTHING", more="JUST A FEW MORE LOGS", wlab="WATER", plus="+1 LOG", time="TIME", money="MONEY", effort="EFFORT", works="GONE EITHER WAY", ask1="STARTING TODAY,", ask2="WOULD I CHOOSE THIS?",
               job="JOB", year="YEAR", years="5 YEARS", far="TOO FAR TO QUIT", water="WATER"),
    "hi": dict(hook1="PAANI KAM HO RAHA THA.", hook2="WO BANATA RAHA.", lid="hi", save="SAVE KARO", send="DOST KO BHEJO",
               pre="PSYCHOLOGY MEIN ISE KEHTE HAIN", t1="SUNK COST", t2="FALLACY", day="DIN", over="US PAAR PAANI HAI",
               much="AB RUKA, TO SAB BEKAAR", more="BAS THODI AUR LAKDI", wlab="PAANI", plus="+1 LAKDI", time="WAQT", money="PAISA", effort="MEHNAT", works="WAPAS NAHI AAYEGA", ask1="AAJ SHURU KARTA,", ask2="TO KYA YAHI CHUNTA?",
               job="NAUKRI", year="SAAL", years="5 SAAL", far="AB CHHOD NAHI SAKTA", water="PAANI"),
}
CAM = {0: ("pier", 2.0, 540, 1170, 1.6, 520, 1190), 1: ("pier", 1.6, 520, 1190), 2: ("pier", 1.35, 450, 1190),
       3: ("pier", 1.5, 530, 1190, 1.65, 540, 1200), 4: ("pier", 1.15, 760, 1150), 5: ("pier", 1.7, 560, 1160),
       6: ("title", 1, 540, 960), 7: ("stairs", 1.6, 440, 1130), 8: ("pier", 2.5, 540, 1040),
       9: ("stairs", 1.6, 700, 1130), 10: ("stairs", 1.6, 470, 1130), 11: ("stairs", 1.6, 440, 1130, 1.1, 560, 1120),
       12: ("stairs", 1.1, 560, 1120, 1.0, 600, 1110)}

_SKY = F.sky


def sky(c, moon=True, glow=0.0):
    """the engine sky, with the moon moved below the hook headline"""
    _SKY(c, False, glow)
    if moon:
        mx, my = 930, 165
        rg = cairo.RadialGradient(mx, my, 40, mx, my, 260 + 120 * glow)
        rg.add_color_stop_rgba(0, 0.9, 0.88, 0.78, 0.22 + 0.25 * glow); rg.add_color_stop_rgba(1, 0.9, 0.88, 0.78, 0)
        c.set_source(rg); c.paint()
        c.new_path(); c.arc(mx, my, 44, 0, 2 * math.pi); c.set_source_rgb(0.86, 0.85, 0.78); c.fill_preserve(); outline(c, 2.5)
        for (dx, dy, r_) in ((-13, -7, 9), (11, 10, 6), (5, -18, 4)):
            c.arc(mx + dx, my + dy, r_, 0, 2 * math.pi); c.set_source_rgba(0.7, 0.69, 0.63, 0.8); c.fill()


F.sky = sky


def L():
    return TXT[F.LID[0]]


# ------------------------------------------------------------------ beaver
def beaver(c, x, y, s=1.0, face=1, col=FUR, a=1.0, walk=0.0, T=0.0, carry=0.0, front=0.0, eyes=0.0, arm=0.0, nod=0.0):
    """side view beaver, (x, y) = feet. carry: a log held under the chin. front: head turns to you. arm: front arm
    raised to point. nod: head tilt (radians)"""
    if a <= 0.01:
        return
    dk = tuple(v * 0.62 for v in col)
    c.new_path(); c.save(); c.translate(x, y); c.scale(s * face, s)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    bob = abs(math.sin(T * 9)) * 5 * walk
    c.translate(0, -bob)
    # tail: flat paddle with a crosshatch
    c.save(); c.translate(-92, -18); c.rotate(-0.18 + 0.08 * math.sin(T * 4))
    c.save(); c.scale(1, 0.36); c.arc(0, 0, 46, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(*TAIL, a); c.fill_preserve(); outline(c, 2.6, a)
    for k in range(-3, 4):
        c.move_to(k * 11 - 6, -13); c.line_to(k * 11 + 6, 13)
        c.set_source_rgba(1, 1, 1, 0.12 * a); c.set_line_width(1.6); c.stroke()
    c.restore()
    # legs
    for lx, ph in ((-34, 0.0), (34, math.pi)):
        sw = math.sin(T * 9 + ph) * 12 * walk
        c.move_to(lx, -20); c.line_to(lx + sw, -2)
        c.set_source_rgba(*OUT, a); c.set_line_width(17); c.stroke()
        c.move_to(lx, -20); c.line_to(lx + sw, -2)
        c.set_source_rgba(*dk, a); c.set_line_width(12); c.stroke()
        c.save(); c.translate(lx + sw + 6, -1); c.scale(1, 0.45); c.arc(0, 0, 13, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(*dk, a); c.fill_preserve(); outline(c, 2, a)
    # body
    c.save(); c.translate(0, -50); c.scale(1, 0.66); c.arc(0, 0, 72, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(*col, a); c.fill_preserve(); outline(c, 3, a)
    c.save(); c.translate(14, -38); c.scale(1, 0.5); c.arc(0, 0, 38, 0.3, math.pi - 0.3); c.restore()
    c.set_source_rgba(*dk, 0.8 * a); c.set_line_width(2.5); c.stroke()
    # carried log (behind the arm, under the chin)
    if carry > 0.01:
        c.save(); c.translate(70, -62); c.rotate(-0.08)
        rr(c, -66, -13, 132, 26, 12); c.set_source_rgba(*WOOD, a * carry); c.fill_preserve(); outline(c, 2.4, a * carry)
        c.save(); c.translate(66, 0); c.scale(0.45, 1); c.arc(0, 0, 13, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(*RING, a * carry); c.fill_preserve(); outline(c, 2, a * carry)
        c.restore()
    # front arm
    ex, ey = (62 + 30 * arm, -60 - 60 * arm) if arm > 0 else (66, -48 - 10 * carry)
    c.move_to(36, -62); c.line_to(ex, ey)
    c.set_source_rgba(*OUT, a); c.set_line_width(14); c.stroke()
    c.move_to(36, -62); c.line_to(ex, ey)
    c.set_source_rgba(*dk, a); c.set_line_width(9); c.stroke()
    # head
    c.save(); c.translate(60, -86); c.rotate(nod)
    if front < 0.5:
        c.arc(0, 0, 32, 0, 2 * math.pi); c.set_source_rgba(*col, a); c.fill_preserve(); outline(c, 3, a)
        c.arc(-14, -26, 9, 0, 2 * math.pi); c.set_source_rgba(*dk, a); c.fill_preserve(); outline(c, 2, a)
        c.save(); c.translate(26, 8); c.scale(1, 0.75); c.arc(0, 0, 16, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(*col, a); c.fill_preserve(); outline(c, 2.4, a)
        c.arc(38, 2, 6, 0, 2 * math.pi); c.set_source_rgba(0.06, 0.05, 0.05, a); c.fill()
        rr(c, 22, 18, 12, 16, 3); c.set_source_rgba(0.98, 0.95, 0.85, a); c.fill_preserve(); outline(c, 1.8, a)
        er = 5 + 3.5 * eyes
        c.arc(8, -8, er, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a); c.fill()
        c.arc(10, -7, er * 0.55, 0, 2 * math.pi); c.set_source_rgba(0.02, 0.02, 0.03, a); c.fill()
    else:
        c.translate(-20, 0)
        for sd in (-1, 1):
            c.arc(sd * 26, -28, 10, 0, 2 * math.pi); c.set_source_rgba(*dk, a); c.fill_preserve(); outline(c, 2, a)
        c.save(); c.scale(1, 0.95); c.arc(0, 0, 36, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(*col, a); c.fill_preserve(); outline(c, 3, a)
        c.save(); c.translate(0, 14); c.scale(1, 0.7); c.arc(0, 0, 20, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(*tuple(min(1, v * 1.15) for v in col), a); c.fill_preserve(); outline(c, 2.2, a)
        c.arc(0, 6, 6, 0, 2 * math.pi); c.set_source_rgba(0.06, 0.05, 0.05, a); c.fill()
        for sd in (-1, 1):
            rr(c, sd * 7 - 6, 24, 12, 17, 3); c.set_source_rgba(0.98, 0.95, 0.85, a); c.fill_preserve(); outline(c, 1.8, a)
        er = 6 + 4 * eyes
        for sd in (-1, 1):
            c.arc(sd * 14, -8, er, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a); c.fill()
            c.arc(sd * 14, -7, er * 0.55, 0, 2 * math.pi); c.set_source_rgba(0.02, 0.02, 0.03, a); c.fill()
    c.restore()
    c.restore()


# ------------------------------------------------------------------ the river world
HZ, FLOOR = 1060, 1300          # far bank horizon, riverbed floor (feet)
FULL, LOW = 1150, 1320          # upstream water level full / gone
DAM = []
for r in range(6):
    for k in range(7 - r):
        DAM.append((540 - (6 - r) * 17 + k * 34, FLOOR - 16 - r * 30))
DAM.sort(key=lambda p: (-p[1], p[0]))
DTOP = DAM[-1][1] - 18          # top of a full dam


def log_end(c, x, y, a=1.0, r=18):
    c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(*WOOD, a); c.fill_preserve(); outline(c, 2.2, a)
    c.arc(x, y, r * 0.55, 0, 2 * math.pi); c.set_source_rgba(*RING, a); c.fill()
    c.arc(x, y, r * 0.22, 0, 2 * math.pi); c.set_source_rgba(*FUR_D, a); c.fill()


def dam(c, n, a=1.0, drop=None):
    """first n logs of the dam; drop = (k, q) animates log k falling into place"""
    n = max(0, min(len(DAM), n))
    if n == 0:
        return
    top = DAM[n - 1][1] - 16
    c.move_to(540 - 150, FLOOR + 4); c.line_to(540 - 20, top + 10); c.line_to(540 + 20, top + 10); c.line_to(540 + 150, FLOOR + 4)
    c.close_path(); c.set_source_rgba(0.10, 0.075, 0.055, a); c.fill()
    for i in range(n):
        x, y = DAM[i]
        if drop and i == drop[0]:
            q = drop[1]
            y = C.lerp(y - 70, y, E(q)) - 10 * math.sin(math.pi * min(1, q * 1.3))
            if q <= 0:
                continue
        log_end(c, x, y, a)
    for i in range(0, n, 4):    # sticks poking out
        x, y = DAM[i]
        c.move_to(x - 10, y - 6); c.line_to(x - 30, y - 26 - (i % 3) * 6)
        c.set_source_rgba(*WOOD, a); c.set_line_width(4); c.stroke()


def crack_lines(c, k, a=1.0):
    if k <= 0:
        return
    for j, (x0, y0) in enumerate(((-300, 1235), (60, 1268), (690, 1240), (900, 1275), (250, 1290), (-80, 1210))):
        pts = [(x0, y0)]
        for i in range(6):
            pts.append((x0 + 40 * (i + 1), y0 + (14 if (i + j) % 2 else -12)))
        m = 1 + int(k * 6)
        c.move_to(*pts[0])
        for p in pts[1:m]:
            c.line_to(*p)
        c.set_source_rgba(0.05, 0.035, 0.03, a); c.set_line_width(4); c.stroke()


def river_world(c, wl, cracks, T, n, drop=None, hill=0.0):
    # far bank
    c.set_source_rgb(0.07, 0.085, 0.07); c.rectangle(-2000, HZ - 30, 5000, 60); c.fill()
    if hill > 0:
        c.move_to(860, HZ - 28); c.curve_to(980, 820, 1160, 800, 1300, HZ - 28); c.close_path()
        c.set_source_rgba(0.08, 0.10, 0.08, 1); c.fill_preserve(); outline(c, 2.5, 0.6)
        g = cairo.RadialGradient(1090, 830, 10, 1090, 830, 200)
        g.add_color_stop_rgba(0, 0.55, 0.8, 1.0, 0.45 * hill * (0.8 + 0.2 * math.sin(T * 3)))
        g.add_color_stop_rgba(1, 0.55, 0.8, 1.0, 0)
        c.set_source(g); c.arc(1090, 830, 200, 0, 2 * math.pi); c.fill()
        for i in range(4):
            y = 790 + i * 12
            off = (T * 30 + i * 40) % 80
            c.move_to(1030 + off * 0.3, y); c.line_to(1150 - off * 0.3, y)
            c.set_source_rgba(*BLUE, 0.6 * hill); c.set_line_width(3); c.stroke()
    c.move_to(-2000, HZ - 30); c.line_to(3000, HZ - 30); outline(c, 2.5, 0.55)
    for i in range(70):
        x = -1500 + i * 60 + (i * 37) % 23
        c.move_to(x, HZ - 30); c.line_to(x - 6, HZ - 44); c.move_to(x, HZ - 30); c.line_to(x + 5, HZ - 46)
        c.set_source_rgba(0.45, 0.6, 0.45, 0.5); c.set_line_width(2); c.stroke()
    # riverbed
    g = cairo.LinearGradient(0, HZ, 0, FLOOR + 300)
    g.add_color_stop_rgb(0, 0.12, 0.09, 0.07); g.add_color_stop_rgb(1, 0.07, 0.05, 0.04)
    c.set_source(g); c.rectangle(-2000, HZ + 30, 5000, 2000); c.fill()
    crack_lines(c, cracks)
    # stones
    for x, y, r in ((-120, 1285, 14), (760, 1292, 11), (880, 1260, 9), (170, 1250, 10)):
        c.save(); c.translate(x, y); c.scale(1, 0.6); c.arc(0, 0, r, 0, 2 * math.pi); c.restore()
        c.set_source_rgb(0.22, 0.20, 0.19); c.fill_preserve(); outline(c, 1.6, 0.5)
    dam(c, n, 1.0, drop)
    return wl


def water_up(c, wl, T, a=1.0):
    """upstream pool, left of the dam"""
    if wl >= LOW - 2:
        return
    left = 540 - 150 + (FLOOR - wl) * 0.45
    c.move_to(-2000, wl); c.line_to(left, wl); c.line_to(540 - 150, FLOOR + 4); c.line_to(-2000, FLOOR + 4); c.close_path()
    c.set_source_rgba(*WATER, 0.9 * a); c.fill()
    for i in range(6):
        y = wl + 12 + i * 26
        if y > FLOOR:
            break
        off = (T * 40 * (1 + i % 3) + i * 97) % 260
        c.set_dash([90, 170], -off); c.move_to(-1500, y); c.line_to(left - 20, y)
        c.set_source_rgba(0.55, 0.7, 0.85, (0.2 if i == 0 else 0.08) * a); c.set_line_width(3); c.stroke()
    c.set_dash([])
    c.move_to(-2000, wl); c.line_to(left, wl); outline(c, 2.5, 0.6 * a)


def on_dam(n):
    """feet point on top of a dam of n logs"""
    if n <= 0:
        return 540, FLOOR
    return 540, DAM[max(0, n - 1)][1] - 16


def placing(c, T, f, x, y, col=FUR, s=0.72, face=1):
    """beaver on the dam lifting a log and setting it down, a loop"""
    q = (f * 2.2) % 1.0
    up = E(seg(q, 0.0, 0.4)) * (1 - E(seg(q, 0.6, 0.95)))
    beaver(c, x - 40 * face, y, s, face, col, carry=1.0 if q < 0.8 else 0.0, T=T, nod=-0.25 * up + 0.2 * seg(q, 0.6, 0.8))


def draw_animal(c, b, f, T, D):
    Lx = L()
    c.new_path()
    full = len(DAM)
    wl, cracks, n, hill = LOW, 1.0, full, 0.0
    if b == 0:
        wl = C.lerp(FULL, LOW, E(seg(f, 0.04, 0.55))); cracks = E(seg(f, 0.35, 0.8))
    elif b == 1:
        k = E(seg(f, 0.1, 0.9))
        wl = C.lerp(LOW, FULL, k); cracks = 1 - k; n = int(C.lerp(full, 6, k))
    elif b == 2:
        wl, cracks = FULL, 0.0
        n = int(C.lerp(6, full, seg(f, 0.05, 0.92)))
    elif b == 3:
        wl = C.lerp(FULL, LOW, E(seg(f, 0.05, 0.85))); cracks = E(seg(f, 0.6, 0.95))
    if b == 4:
        hill = E(seg(f, 0.3, 0.55))
    if b in (5,):
        hill = 1.0
    drop = None
    if b == 2:
        drop = (n - 1, (f * len(DAM) * 1.1) % 1.0 * 1.0)
    river_world(c, wl, cracks, T, n, drop, hill)
    tx, ty = on_dam(n)
    if b == 0:
        placing(c, T, f, tx + 20, ty)
    elif b == 1:
        # rewind: the beaver slides back with the dam, glancing at the camera
        beaver(c, tx - 20, ty, 0.72, 1, carry=1.0, T=T, eyes=0.4)
        for k in range(2):
            ax = 470 + k * 52
            a_ = 0.85 * (0.6 + 0.4 * math.sin(T * 8))
            c.move_to(ax + 40, 900); c.line_to(ax, 930); c.line_to(ax + 40, 960); c.close_path()
            c.set_source_rgba(1, 1, 1, a_ * seg(f, 0.05, 0.15) * (1 - seg(f, 0.85, 1))); c.fill()
    elif b == 2:
        cyc = (f * 3) % 1.0
        sw = E(seg(cyc, 0.0, 0.45)); cl = E(seg(cyc, 0.45, 0.65)); bk = E(seg(cyc, 0.8, 1.0))
        if cyc < 0.45:
            bx, by, fc, carry, walk = C.lerp(170, 380, sw), wl + 46, 1, 1.0, 1.0
        elif cyc < 0.8:
            bx = C.lerp(380, tx - 20, cl); by = C.lerp(wl + 46, ty, cl) - 20 * math.sin(math.pi * cl)
            fc, carry, walk = 1, 1.0 if cyc < 0.68 else 0.0, 1.0 if cyc < 0.65 else 0.0
        else:
            bx, by, fc, carry, walk = C.lerp(tx - 20, 300, bk), C.lerp(ty, wl + 46, bk), -1, 0.0, 1.0
        beaver(c, bx, by, 0.72, fc, carry=carry, walk=walk, T=T)
        day = 1 + int(89 * seg(f, 0.05, 0.92))
        text(c, f"{Lx['day']} {day}", 540, 1005, 64, OUT, E(seg(f, 0.03, 0.12)), font="Anton", bold=False)
        sx = C.lerp(120, 960, f); sy = 950 - 70 * math.sin(math.pi * f)   # a summer sun crossing the sky
        g = cairo.RadialGradient(sx, sy, 5, sx, sy, 90)
        g.add_color_stop_rgba(0, 1, 0.8, 0.45, 0.45); g.add_color_stop_rgba(1, 1, 0.8, 0.45, 0)
        c.set_source(g); c.arc(sx, sy, 90, 0, 2 * math.pi); c.fill()
        c.arc(sx, sy, 26, 0, 2 * math.pi); c.set_source_rgba(1, 0.82, 0.5, 0.9); c.fill_preserve(); outline(c, 2, 0.8)
    elif b == 3:
        # he keeps setting logs on the dam while the water falls along a depth pole
        placing(c, T, f * 1.6, tx + 20, ty)
        px = 330
        c.move_to(px, FULL - 70); c.line_to(px, FLOOR + 4); outline(c, 6, 1.0)
        for j in range(7):
            yy = FULL - 40 + j * (FLOOR - FULL + 30) / 6
            c.move_to(px - 14, yy); c.line_to(px + 14, yy); outline(c, 3, 0.9)
        c.move_to(px - 34, wl); c.line_to(px + 34, wl); c.set_source_rgba(*BLUE, 1); c.set_line_width(6); c.stroke()
        text(c, Lx["wlab"], px, FULL - 90, 30, BLUE, 1.0, shadow=False)
        tri_y = wl - 30
        c.move_to(px + 50, tri_y - 12); c.line_to(px + 74, tri_y - 12); c.line_to(px + 62, tri_y + 8); c.close_path()
        c.set_source_rgba(*RED, 0.6 + 0.4 * math.sin(T * 6)); c.fill()
        for j in range(4):   # +1 LOG pops each time a log goes on
            q = seg(f, 0.12 + j * 0.18, 0.28 + j * 0.18)
            if 0 < q < 1:
                text(c, Lx["plus"], tx + 120, ty - 120 - 60 * q, 30, (1, 0.8, 0.55), 1 - q, shadow=False)
        bubble(c, Lx["more"], 600, 1020, E(seg(f, 0.55, 0.65)) * (1 - E(seg(f, 0.92, 1.0))), 26, (1, 0.8, 0.55), False, (580, ty - 120))
    elif b in (4, 5, 8):
        if b == 4:
            beaver(c, tx - 20, ty, 0.72, 1, T=T, nod=0.2 * math.sin(T * 1.5))
        elif b == 5:
            shake = math.sin(T * 10) * 0.25 * seg(f, 0.05, 0.15) * (1 - seg(f, 0.4, 0.5))
            if f < 0.5:
                beaver(c, tx - 20, ty, 0.72, 1, T=T, nod=shake)
            else:
                placing(c, T, (f - 0.5) * 1.3, tx + 20, ty)
        else:
            beaver(c, tx - 20, ty, 0.72, 1, T=T, front=1.0 if f > 0.12 else 0.0, eyes=E(seg(f, 0.15, 0.5)))
    # the friend
    if b in (4, 5):
        q = E(seg(f, 0.0, 0.3)) if b == 4 else 1.0
        fx = C.lerp(1080, 800, q)
        beaver(c, fx, FLOOR, 0.66, -1 if (b == 4 and f < 0.3) else 1, PAL, walk=1.0 if (b == 4 and f < 0.3) else 0.0, T=T,
               arm=E(seg(f, 0.3, 0.45)) if b == 4 else 0.6, nod=-0.2 if b == 4 and f > 0.3 else 0.0)
        if b == 4:
            bubble(c, Lx["over"], 780, 960, E(seg(f, 0.35, 0.5)), 30, BLUE, False, (810, 1100))
    water_up(c, wl, T)
    if b == 5:
        bubble(c, Lx["much"], 560, 965, E(seg(f, 0.2, 0.32)) * (1 - E(seg(f, 0.88, 0.98))), 26, (1, 0.8, 0.55), False, (520, ty - 120))


# ------------------------------------------------------------------ the human allegory
FL = 1300
BW, BH = 180, 72
STACK = [(250, 0), (440, 0), (345, 1), (345, 2)]     # x, row
HX = 600


def block(c, x, row, label, a=1.0, dy=0.0, col=(0.13, 0.14, 0.17), lc=HERO):
    if a <= 0.01:
        return
    y = FL - (row + 1) * BH + dy
    rr(c, x - BW / 2, y, BW, BH - 4, 8); c.set_source_rgba(*col, a); c.fill_preserve(); outline(c, 2.6, a)
    if label:
        F_ = 30
        c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
        while F_ > 18:
            c.set_font_size(F_)
            if c.text_extents(label)[4] < BW - 24:
                break
            F_ -= 2
        text(c, label, x, y + BH / 2 + F_ * 0.33, F_, lc, a, shadow=False)


def drop_in(f, t0, t1):
    q = seg(f, t0, t1)
    return q, -260 * (1 - E(q)) + 14 * math.sin(math.pi * seg(q, 0.85, 1.0))


def person(c, x, y, col, pose, face=1, a=1.0, glow=0.0, s=0.8):
    C.draw_fig(c, C.Fig(x, y, s, col, face, alpha=a), pose, glow=glow)


def desk(c, a):
    if a <= 0.01:
        return
    x0 = 760
    c.rectangle(x0 - 110, FL - 110, 220, 14); c.set_source_rgba(0.18, 0.17, 0.2, a); c.fill_preserve(); outline(c, 2.4, a)
    for lx in (x0 - 96, x0 + 96):
        c.move_to(lx, FL - 96); c.line_to(lx, FL); outline(c, 4, a)
    rr(c, x0 - 50, FL - 180, 100, 66, 6); c.set_source_rgba(0.1, 0.12, 0.16, a); c.fill_preserve(); outline(c, 2.4, a)
    c.rectangle(x0 - 40, FL - 172, 80, 50); c.set_source_rgba(0.55, 0.75, 0.95, 0.35 * a); c.fill()
    c.move_to(x0 - 64, FL - 112); c.line_to(x0 + 64, FL - 112); outline(c, 4, a)
    rr(c, x0 - 52, FL - 84, 104, 40, 8); c.set_source_rgba(0.06, 0.07, 0.085, a); c.fill_preserve(); outline(c, 2, a)
    text(c, L()["job"], x0, FL - 54, 24, OUT, a, shadow=False)
    # chair
    c.move_to(612, FL - 60); c.line_to(680, FL - 60); outline(c, 5, a)
    c.move_to(612, FL - 60); c.line_to(612, FL - 150); outline(c, 5, a)
    c.move_to(646, FL - 60); c.line_to(646, FL); outline(c, 4, a)


def river_under(c, a, T):
    if a <= 0.01:
        return
    c.save(); c.push_group()
    c.set_source_rgb(0.07, 0.085, 0.07); c.rectangle(-2000, HZ - 30, 5000, 60); c.fill()
    g = cairo.LinearGradient(0, HZ, 0, FL + 300)
    g.add_color_stop_rgb(0, 0.12, 0.09, 0.07); g.add_color_stop_rgb(1, 0.07, 0.05, 0.04)
    c.set_source(g); c.rectangle(-2000, HZ + 30, 5000, 2000); c.fill()
    crack_lines(c, 1.0)
    c.move_to(-2000, HZ - 30); c.line_to(3000, HZ - 30); outline(c, 2.5, 0.55)
    c.move_to(760, HZ - 28); c.curve_to(880, 840, 1060, 820, 1200, HZ - 28); c.close_path()
    c.set_source_rgba(0.08, 0.10, 0.08, 1); c.fill_preserve(); outline(c, 2.5, 0.6)
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()


def draw_human(c, b, f, T, D, Lx):
    c.new_path()
    river = 0.0
    if b == 11:
        river = E(seg(f, 0.05, 0.5))
    elif b == 12:
        river = 1.0
    c.set_source_rgb(0.05, 0.055, 0.065); c.rectangle(-2000, FL, 5000, 2000); c.fill()
    river_under(c, river, T)
    if b == 12:
        hl = E(seg(f, 0.15, 0.4))
        g = cairo.RadialGradient(980, 850, 10, 980, 850, 220)
        g.add_color_stop_rgba(0, 0.55, 0.8, 1.0, 0.5 * hl * (0.85 + 0.15 * math.sin(T * 3)))
        g.add_color_stop_rgba(1, 0.55, 0.8, 1.0, 0)
        c.set_source(g); c.arc(980, 850, 220, 0, 2 * math.pi); c.fill()
        for i in range(4):
            off = (T * 30 + i * 40) % 80
            c.move_to(920 + off * 0.3, 820 + i * 12); c.line_to(1040 - off * 0.3, 820 + i * 12)
            c.set_source_rgba(*BLUE, 0.6 * hl); c.set_line_width(3); c.stroke()
        text(c, Lx["water"], 980, 800, 34, BLUE, E(seg(f, 0.25, 0.4)), font="Anton", bold=False)
    c.move_to(-2000, FL); c.line_to(3000, FL); outline(c, 2.5, 0.6 * (1 - river))
    labels = [Lx["time"], Lx["money"], Lx["effort"], Lx["years"]]
    # the stack: what was already spent
    for i, (x, row) in enumerate(STACK):
        a, dy = 1.0, 0.0
        if b == 7:
            if i < 3:
                q, dy = drop_in(f, 0.06 + i * 0.13, 0.16 + i * 0.13)
                a = 1.0 if q > 0 else 0.0
            else:
                a = 0.0
        if b in (8, 9) and i == 3:
            a = 0.0
        if b == 9 and i < 3:
            a = 0.0
        if b == 10 and i == 3:
            a = 1.0 if f > 0.5 else 0.0
        log_tint = river
        col = (C.lerp(0.13, WOOD[0] * 0.7, log_tint), C.lerp(0.14, WOOD[1] * 0.7, log_tint), C.lerp(0.17, WOOD[2] * 0.7, log_tint))
        block(c, x, row, labels[i], a, dy, col)
    hero_pose, hx, hy, hface, glow, carry = C.POSES["stand"], HX, FL, -1, 0.0, None
    if b == 7:
        hero_pose = C.POSES["holdup"]; carry = "blank"
        hx = HX + 8 * math.sin(T * 2)
        k = E(seg(f, 0.62, 0.75))
        rr(c, 200, 880, 440, 84, 20); c.set_source_rgba(0.05, 0.055, 0.065, 0.92 * k); c.fill_preserve(); outline(c, 2.5, k)
        text(c, Lx["works"], 420, 935, 34, OUT, k, shadow=False)
        xq = 0
        if xq > 0:   # (was: crossed out)
            c.new_path(); c.set_source_rgba(*RED, 1); c.set_line_width(8); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.move_to(262, 922); c.line_to(262 + 316 * xq, 922); c.stroke()
    if b == 9:
        desk(c, 1.0)
        hx, hy, hface = 650, FL - 56, 1
        hero_pose = C.POSES["sit"]
        yr = 1 + int(4.999 * E(seg(f, 0.2, 0.85)))
        k = E(seg(f, 0.05, 0.15))
        text(c, f"{Lx['year']} {yr}", 740, 975, 72, HERO, k, font="Anton", bold=False)
        for j in range(5):   # five calendar pages flip by
            pa = seg(f, 0.2 + 0.13 * j, 0.3 + 0.13 * j)
            if 0 < pa < 1:
                c.save(); c.translate(905, 1000); c.rotate(-1.4 * pa)
                rr(c, -30, -40, 60, 70, 6); c.set_source_rgba(0.85, 0.85, 0.82, 1 - pa); c.fill(); c.restore()
    if b == 10:
        desk(c, 1 - E(seg(f, 0.0, 0.25)))
        if f < 0.5:
            q = E(seg(f, 0.05, 0.45))
            hx = C.lerp(650, HX, q); hface = -1
            hero_pose = C.walk_pose(T * 1.6) if 0.05 < f < 0.45 else C.POSES["holdup"]
            carry = Lx["years"]
            hero_pose = C.POSES["holdup"]
        else:
            hero_pose = C.POSES["push"]; hface = -1
        bubble(c, Lx["far"], 500, 960, E(seg(f, 0.35, 0.5)), 28, (1, 0.8, 0.55), True, (610, FL - 190))
    if b == 11:
        hero_pose = C.POSES["holdup"]; carry = "blank"; hface = -1
        hx = HX + 6 * math.sin(T * 2)
    if b == 12:
        kq = E(seg(f, 0.02, 0.1)) * (1 - E(seg(f, 0.4, 0.48)))
        if kq > 0:
            rr(c, 140, 860, 800, 170, 24); c.set_source_rgba(0.05, 0.055, 0.065, 0.95 * kq); c.fill_preserve(); outline(c, 3, kq)
            text(c, Lx["ask1"], 540, 930, 44, OUT, kq, shadow=False)
            text(c, Lx["ask2"], 540, 992, 50, HERO, kq, shadow=False)
        if f < 0.12:
            hero_pose, hface = C.POSES["stand"], -1
        elif f < 0.25:
            hero_pose, hface = C.POSES["stand"], 1
        elif f < 0.62:
            q = E(seg(f, 0.25, 0.62)); hx = C.lerp(HX, 830, q); hface = 1
            hero_pose = C.walk_pose(T * 1.6)
        else:
            hx, hface = 830, 1
            hero_pose = C.POSES["cheer"]; glow = E(seg(f, 0.62, 0.75)) * 0.7
    # the beaver beside us (twist)
    if river > 0:
        if b == 11:
            placing(c, T, f, 760, FL, s=0.6, face=-1)
        else:
            q = E(seg(f, 0.3, 0.7))
            bx = C.lerp(800, 960, q)
            beaver(c, bx, FL, 0.6, 1 if f > 0.25 else -1, walk=1.0 if 0.3 < f < 0.7 else 0.0, T=T, carry=1.0 if f < 0.2 else 0.0)
    person(c, hx, hy, HERO, hero_pose, hface, 1.0, glow)
    if carry:
        fig = C.Fig(hx, hy, 0.8, HERO, hface)
        top = hy - 0.8 * (44 + 44 + 68 + 60) - 14
        rr(c, hx - 80, top - 20, 160, 58, 8); c.set_source_rgba(0.13, 0.14, 0.17, 1); c.fill_preserve(); outline(c, 2.6, 1)
        if carry != "blank":
            text(c, carry, hx, top + 18, 26, HERO, 1, shadow=False)


def emblem(c, a):
    beaver(c, 520, 1600, 1.5, 1, a=a / 0.18 * 0.22)


import fable as _fable
_fable.PHRASE_FROM = 6
_fable.GAP = 0.18

if __name__ == "__main__":
    run("beaver", EN, HI, TXT, CAM, draw_animal, draw_human, emblem)

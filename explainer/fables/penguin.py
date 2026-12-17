"""Dark Truth story 5: penguins at the ice edge, one falls in and all follow = social proof.
python3 fables/penguin.py <en|hi> out.mp4        python3 fables/penguin.py still <lang> sheet.png T1 T2 ..."""
import math
from common import F, C, E, seg, text, outline, rr, OUT, HERO, GREY, run, bubble, cairo

INK = (0.09, 0.10, 0.12)
BELLY = (0.90, 0.90, 0.88)
BEAK = (0.93, 0.58, 0.22)
ICE = (0.66, 0.74, 0.82)
ICE_D = (0.19, 0.24, 0.30)
WATER = (0.04, 0.09, 0.14)
RED = (0.95, 0.40, 0.40)
GOLD = (1, 0.8, 0.45)

EN = ["A hundred penguins at the edge. Is the water safe?", "Watch closely.", "Nobody knows. So nobody moves.",
      "Then one slips... and falls in.", "Now they all jump. One after another.",
      "Not one of them checked the water. They checked each other.", "Psychologists call this social proof.",
      "When we're unsure, we copy what everyone else is doing.", "Think this is about penguins?",
      "An empty restaurant feels wrong. A long queue feels right.", "Everyone's buying it... so you buy it too.",
      "Same icy edge. We just call it a trend.",
      "Before you jump, look at the water, not the crowd. Save this, and send it to a friend."]
HI = ["Sau penguin kinaare par khade the. Kya paani safe hai?", "Dhyaan se dekho.", "Kisi ko nahi pata. To koi nahi hilta.",
      "Phir ek ka pair fisla... aur wo gir gaya.", "Ab sab koodte hain. Ek ke baad ek.",
      "Kisi ne paani nahi dekha. Sabne bas ek doosre ko dekha.", "Psychology mein ise kehte hain social proof.",
      "Jab hum confuse hote hain, to wahi karte hain jo sab kar rahe hain.", "Lagta hai ye penguins ki baat hai?",
      "Khaali restaurant ajeeb lagta hai. Lambi line sahi lagti hai.", "Sab khareed rahe hain... to tum bhi khareed lete ho.",
      "Wahi barf ka kinaara. Bas hum ise trend kehte hain.",
      "Koodne se pehle paani dekho, bheed nahi. Ise save karo, aur dost ko bhejo."]
TXT = {
    "en": dict(hook1="NOBODY CHECKED THE WATER.", hook2="THEY CHECKED EACH OTHER.", lid="en", save="SAVE THIS",
               send="SEND IT TO A FRIEND", pre="PSYCHOLOGISTS CALL IT", t1="SOCIAL", t2="PROOF",
               checked="CHECKED THE WATER: 0", food="FOOD", sold="SOLD", trend="TREND"),
    "hi": dict(hook1="KISI NE PAANI NAHI DEKHA.", hook2="SABNE EK DOOSRE KO DEKHA.", lid="hi", save="SAVE KARO",
               send="DOST KO BHEJO", pre="PSYCHOLOGY MEIN ISE KEHTE HAIN", t1="SOCIAL", t2="PROOF",
               checked="PAANI DEKHA: 0", food="KHAANA", sold="BIK GAYE", trend="TREND"),
}
CAM = {0: ("pier", 2.0, 560, 1140, 1.6, 520, 1170), 1: ("pier", 1.6, 520, 1170, 2.0, 590, 1150),
       2: ("pier", 1.5, 430, 1160), 3: ("pier", 1.5, 560, 1180, 1.4, 600, 1200), 4: ("pier", 1.35, 540, 1190),
       5: ("pier", 1.2, 480, 1220), 6: ("title", 1, 540, 960), 7: ("stairs", 1.5, 520, 1150),
       8: ("pier", 2.6, 250, 1090), 9: ("stairs", 1.4, 540, 1140), 10: ("stairs", 1.45, 560, 1140),
       11: ("stairs", 1.45, 560, 1140, 1.1, 620, 1180), 12: ("stairs", 1.1, 620, 1180, 1.15, 680, 1200)}

_SKY = F.sky


def sky(c, moon=True, glow=0.0):
    """the engine sky, with the moon tucked above the hook headline"""
    _SKY(c, False, glow)
    if moon:
        mx, my = 930, 165
        rg = cairo.RadialGradient(mx, my, 30, mx, my, 220 + 120 * glow)
        rg.add_color_stop_rgba(0, 0.9, 0.88, 0.78, 0.22 + 0.25 * glow); rg.add_color_stop_rgba(1, 0.9, 0.88, 0.78, 0)
        c.set_source(rg); c.paint()
        c.new_path(); c.arc(mx, my, 44, 0, 2 * math.pi); c.set_source_rgb(0.86, 0.85, 0.78); c.fill_preserve(); outline(c, 2.5)
        for (dx, dy, r_) in ((-13, -7, 9), (11, 10, 6), (5, -18, 4)):
            c.arc(mx + dx, my + dy, r_, 0, 2 * math.pi); c.set_source_rgba(0.7, 0.69, 0.63, 0.8); c.fill()


F.sky = sky


def L():
    return TXT[F.LID[0]]


# ------------------------------------------------------------------ penguin
def penguin(c, x, y, s=1.0, face=1, a=1.0, T=0.0, waddle=0.0, rot=0.0, eyes=0.0, front=0.0, flap=0.0, ph=0.0):
    """(x, y) = feet. rot tips the whole bird forward (dive), front turns it to face you"""
    if a <= 0.01:
        return
    c.new_path(); c.save(); c.translate(x, y); c.scale(face, 1); c.rotate(rot); c.scale(s, s)
    c.rotate(math.sin(T * 10 + ph) * 0.08 * waddle)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for fx in ((-14, 14) if front > 0.5 else (-8, 16)):
        c.save(); c.translate(fx, -4); c.scale(1, 0.42); c.arc(0, 0, 15, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(*BEAK, a); c.fill_preserve(); outline(c, 2, a)
    flips = (-1, 1) if front > 0.5 else (-1,)
    for sd in flips:   # flippers behind the body edge
        bx = sd * 34 if front > 0.5 else -8
        c.move_to(bx, -104)
        c.curve_to(bx + sd * (26 + 30 * flap), -92 - 30 * flap, bx + sd * (30 + 34 * flap), -60 - 40 * flap, bx + sd * (14 + 26 * flap), -36 - 40 * flap)
        c.line_to(bx, -62); c.close_path()
        c.set_source_rgba(*INK, a); c.fill_preserve(); outline(c, 2.4, a)
    c.save(); c.translate(0, -74); c.scale(1, 1.75); c.arc(0, 0, 41, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(*INK, a); c.fill_preserve(); outline(c, 3, a)
    bx = 0 if front > 0.5 else 12
    c.save(); c.translate(bx, -58); c.scale(1, 1.9); c.arc(0, 0, 28 if front <= 0.5 else 31, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(*BELLY, a); c.fill()
    if front <= 0.5:
        if front <= 0.5 and flap == 0:
            c.move_to(-6, -100); c.curve_to(-32, -86, -34, -56, -24, -40); c.line_to(-8, -60); c.close_path()
            c.set_source_rgba(*INK, a); c.fill_preserve(); outline(c, 2.2, a)
        c.move_to(30, -126); c.line_to(58, -116); c.line_to(30, -108); c.close_path()
        c.set_source_rgba(*BEAK, a); c.fill_preserve(); outline(c, 2, a)
        er = 6 + 4 * eyes
        c.arc(16, -128, er, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a); c.fill()
        c.arc(18, -127, er * 0.5, 0, 2 * math.pi); c.set_source_rgba(0.02, 0.02, 0.03, a); c.fill()
    else:
        er = 6 + 4 * eyes
        for sd in (-1, 1):
            c.arc(sd * 14, -128, er, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a); c.fill()
            c.arc(sd * 14, -127, er * 0.5, 0, 2 * math.pi); c.set_source_rgba(0.02, 0.02, 0.03, a); c.fill()
        c.move_to(-8, -118); c.line_to(8, -118); c.line_to(0, -100); c.close_path()
        c.set_source_rgba(*BEAK, a); c.fill_preserve(); outline(c, 2, a)
    c.restore()


# ------------------------------------------------------------------ the ice world
TOP, EDGE, WS = 1180, 640, 1290
FRONT = [(600 - 70 * i, TOP, 0.75, 1) for i in range(12)]
BACK = [(565 - 70 * i, TOP - 26, 0.56, 1 if i % 3 else -1) for i in range(13)]
JUMP = [1, 2, 3, 4]          # FRONT indices that follow the first one in


def sea(c, T, ws=WS, a=1.0, front=False):
    c.set_source_rgba(*WATER, (0.8 if front else 1.0) * a); c.rectangle(-2000, ws, 5000, 2000); c.fill()
    for i in range(14):
        y = ws + 14 + i * 40
        off = (T * 40 * (1 + i % 3) + i * 97) % 260
        c.set_dash([90, 170], -off); c.move_to(-1500, y); c.line_to(2600, y)
        c.set_source_rgba(0.55, 0.7, 0.85, (0.16 if i == 0 else 0.06) * a); c.set_line_width(3); c.stroke()
    c.set_dash([])
    c.move_to(-2000, ws); c.line_to(3000, ws); outline(c, 2.5, 0.6 * a)


def bergs(c, ws, a=1.0):
    for x, w, h in ((860, 140, 70), (1100, 90, 40), (-300, 200, 60)):
        c.move_to(x - w / 2, ws); c.line_to(x - w / 4, ws - h); c.line_to(x + w / 6, ws - h * 0.7); c.line_to(x + w / 2, ws); c.close_path()
        c.set_source_rgba(*ICE_D, 0.6 * a); c.fill_preserve(); outline(c, 1.8, 0.4 * a)


def shelf(c, top, edge, ws, x0=-2000, a=1.0):
    c.move_to(x0, top); c.line_to(edge, top); c.line_to(edge - 14, ws + 60); c.line_to(edge + 10, ws + 260); c.line_to(x0, ws + 260)
    c.close_path(); c.set_source_rgba(*ICE_D, a); c.fill_preserve(); outline(c, 2.5, 0.7 * a)
    c.rectangle(x0, top, edge - x0, 18); c.set_source_rgba(*ICE, a); c.fill()
    c.move_to(x0, top); c.line_to(edge, top); outline(c, 2.5, a)
    for i in range(6):
        y = top + 40 + i * 30
        c.move_to(edge - 10 - (i % 2) * 6, y); c.line_to(edge - 60 - i * 9, y + 14)
        c.set_source_rgba(1, 1, 1, 0.18 * a); c.set_line_width(2); c.stroke()


def seal(c, x, y, a, T, s=1.0):
    """a big dark shape under the water"""
    if a <= 0.01:
        return
    c.new_path(); c.save(); c.translate(x + math.sin(T * 0.9) * 12, y + math.sin(T * 1.3) * 5); c.scale(s, s)
    c.move_to(-150, 0); c.curve_to(-110, -40, 60, -44, 120, -14); c.curve_to(150, -4, 150, 10, 120, 14)
    c.curve_to(60, 34, -100, 30, -150, 0); c.close_path()
    c.set_source_rgba(0.01, 0.02, 0.03, 0.9 * a); c.fill_preserve(); c.set_source_rgba(0.6, 0.75, 0.9, 0.6 * a); c.set_line_width(2); c.stroke()
    c.move_to(-150, 0); c.line_to(-196, -24); c.line_to(-186, 6); c.line_to(-196, 28); c.close_path()
    c.set_source_rgba(0.01, 0.02, 0.03, 0.85 * a); c.fill()
    c.arc(96, -8, 4, 0, 2 * math.pi); c.set_source_rgba(1, 0.85, 0.6, a * (0.6 + 0.4 * math.sin(T * 4))); c.fill()
    c.restore()


def splash(c, x, y, k):
    if k <= 0 or k >= 1:
        return
    c.new_path()
    for i in range(3):
        r = 24 + 100 * k + i * 26
        c.save(); c.translate(x, y); c.scale(1, 0.22); c.arc(0, 0, r, 0, 2 * math.pi); c.restore()
        outline(c, 3, (1 - k) * 0.7)
    for i in range(7):
        an = math.pi + (i + 0.5) * math.pi / 7
        d = 30 + 110 * k
        c.arc(x + math.cos(an) * d, y + math.sin(an) * d * 0.9 + 140 * k * k, 5, 0, 2 * math.pi)
        c.set_source_rgba(0.7, 0.85, 1.0, 1 - k); c.fill()


def dive(f, t0, x0, j):
    """walk to the edge, hop, dive: returns x, y, rot, alpha, splash k"""
    walk = E(seg(f, t0, t0 + 0.06))
    q = seg(f, t0 + 0.06, t0 + 0.14)
    tx = 700 + 40 * (j % 3)
    if q <= 0:
        return C.lerp(x0, EDGE - 30, walk), TOP, 0.0, 1.0, 0.0, walk > 0 and walk < 1
    x = C.lerp(EDGE - 30, tx, q); y = C.lerp(TOP, WS + 70, q * q) - 90 * math.sin(math.pi * min(1, q * 1.4)) * (1 - q)
    return x, y, 1.9 * E(q), 1 - seg(f, t0 + 0.16, t0 + 0.24), seg(f, t0 + 0.12, t0 + 0.3), False


def qmark(c, x, y, a, T, i=0):
    if a > 0.01:
        text(c, "?", x, y - 6 * math.sin(T * 3 + i), 46, GOLD, a, font="Anton", bold=False)


def draw_animal(c, b, f, T, D):
    Lx = L()
    c.new_path()
    bergs(c, WS)
    sea(c, T)
    shelf(c, TOP, EDGE, WS)
    gone = set()
    if b >= 3:
        gone.add(0)
    if b >= 5:
        gone |= set(JUMP)
    for i, (x, y, s, fc) in enumerate(BACK):
        look = fc
        if b in (2, 5):
            look = 1 if math.sin(T * 1.7 + i * 2.1) > 0 else -1
        penguin(c, x, y, s, look, 0.55, T, waddle=0.3, ph=i)
    under = []
    for i, (x, y, s, fc) in enumerate(FRONT):
        if i in gone or (b == 8 and i == 5):
            continue
        face, rot, eyes, wad, flap, a = fc, 0.0, 0.0, 0.25, 0.0, 1.0
        px, py = x, y
        if b in (0, 1) and i == 0:     # the one at the edge leans over and peers down
            rot = 0.18 * E(seg(f, 0.2, 0.5)) if b == 1 else 0.06 * math.sin(T * 2)
        if b == 2:
            face = 1 if math.sin(T * 1.6 + i * 1.9) > -0.2 else -1
        if b == 3 and i == 0:
            wob = seg(f, 0.05, 0.4)
            q = E(seg(f, 0.4, 0.62))
            rot = math.sin(T * 14) * 0.25 * wob * (1 - q) + 1.8 * q
            flap = 0.8 * wob
            px = C.lerp(x, 700, q); py = C.lerp(TOP, WS + 70, q * q) - 40 * math.sin(math.pi * q)
            a = 1 - seg(f, 0.65, 0.8)
            under.append((px, py, s, face, rot, a, flap))
            continue
        if b == 3 and i != 0:
            eyes = E(seg(f, 0.55, 0.7)); face = 1
        if b == 4 and i in JUMP:
            j = JUMP.index(i)
            px, py, rot, a, sk, walking = dive(f, 0.05 + 0.2 * j, x, j)
            if rot > 0:
                under.append((px, py, s, face, rot, a, 0.6))
                if sk > 0:
                    splash(c, 700 + 40 * (j % 3), WS, sk)
                continue
            wad = 1.0 if walking else 0.3
        if b == 5:
            face = 1 if math.sin(T * 1.1 + i * 2.4) > 0 else -1
        penguin(c, px, py, s, face, a, T, waddle=wad, rot=rot, eyes=eyes, flap=flap, ph=i)
        if b == 0 and i in (0, 2, 5):
            qmark(c, px, py - 150, E(seg(f, 0.55 + 0.05 * (i % 3), 0.65 + 0.05 * (i % 3))), T, i)
        if b == 2 and i < 7:
            qmark(c, px, py - 150, E(seg(f, 0.08 + 0.06 * i, 0.16 + 0.06 * i)), T, i)
    for (px, py, s, face, rot, a, flap) in under:
        penguin(c, px, py, s, face, a, T, rot=rot, flap=flap)
    if b == 8:
        x, y, s, _ = FRONT[5]
        penguin(c, x, y, s, 1, 1.0, T, front=1.0 if f > 0.12 else 0.0, eyes=E(seg(f, 0.15, 0.5)), waddle=0.15)
    c.save(); c.rectangle(EDGE - 20, WS, 5000, 2000); c.clip()
    sea(c, T, WS, 1.0, front=True)
    c.restore()
    seal(c, 820, 1395, E(seg(f, 0.15, 0.45)) if b == 5 else 0.0, T, 0.85)
    if b == 3:
        splash(c, 700, WS, seg(f, 0.58, 0.95))
    if b == 1:   # the edge penguin's line of sight goes down into the water, and stops short
        k = E(seg(f, 0.35, 0.7))
        c.new_path(); c.set_dash([10, 12]); c.move_to(625, TOP - 90); c.line_to(C.lerp(625, 690, k), C.lerp(TOP - 90, WS - 20, k))
        outline(c, 3, 0.7 * k * (1 - seg(f, 0.85, 1))); c.set_dash([])
    if b == 5:
        alive = [i for i in range(len(FRONT)) if i not in gone]
        for k_, (i1, i2) in enumerate(zip(alive[:4], alive[1:5])):   # they look at each other, never down
            k = E(seg(f, 0.45 + 0.08 * k_, 0.55 + 0.08 * k_))
            x1, x2 = FRONT[i1][0], FRONT[i2][0]
            yy = TOP - 100
            c.new_path(); c.set_dash([8, 10]); c.move_to(x1, yy); c.curve_to(x1, yy - 50, C.lerp(x1, x2, k), yy - 50, C.lerp(x1, x2, k), yy)
            outline(c, 3, 0.8 * k); c.set_dash([])
        text(c, Lx["checked"], 430, 950, 52, RED, E(seg(f, 0.12, 0.25)), font="Anton", bold=False)


# ------------------------------------------------------------------ the human allegory
FL = 1300
H_EDGE, H_WS = 860, 1340


def person(c, x, y, col, pose, face=1, a=1.0, glow=0.0, s=0.8):
    c.new_path()
    C.draw_fig(c, C.Fig(x, y, s, col, face, alpha=a), pose, glow=glow)


def box_over(c, x, y, a=1.0, s=0.8):
    top = y - s * 216 - 14
    rr(c, x - 34, top - 20, 68, 52, 6); c.set_source_rgba(*HERO, a); c.fill_preserve(); outline(c, 2.4, a)
    c.move_to(x, top - 20); c.line_to(x, top + 32); outline(c, 1.6, 0.6 * a)


def signpost(c, x, a, T):
    c.new_path(); c.move_to(x, FL); c.line_to(x, FL - 230); outline(c, 6, a)
    for sd, y in ((1, FL - 210), (-1, FL - 160)):
        c.move_to(x, y - 22); c.line_to(x + sd * 110, y - 22); c.line_to(x + sd * 134, y); c.line_to(x + sd * 110, y + 22); c.line_to(x, y + 22)
        c.close_path(); c.set_source_rgba(0.13, 0.14, 0.17, a); c.fill_preserve(); outline(c, 2.4, a)


def shop(c, x, lit, label, a, T):
    c.new_path()
    rr(c, x - 150, FL - 300, 300, 300, 6); c.set_source_rgba(0.10, 0.105, 0.12, a); c.fill_preserve(); outline(c, 2.6, a)
    for k in range(6):   # awning
        c.rectangle(x - 160 + k * 53.3, FL - 300, 53.3, 40)
        col = (HERO if k % 2 == 0 else (0.9, 0.88, 0.84)) if lit else ((0.3, 0.3, 0.32) if k % 2 == 0 else (0.18, 0.18, 0.2))
        c.set_source_rgba(*col, a); c.fill()
    c.rectangle(x - 160, FL - 300, 320, 40); outline(c, 2.4, a)
    c.rectangle(x - 120, FL - 230, 130, 120)
    if lit:
        g = cairo.LinearGradient(0, FL - 230, 0, FL - 110)
        g.add_color_stop_rgba(0, 1, 0.82, 0.5, 0.75 * a); g.add_color_stop_rgba(1, 1, 0.7, 0.35, 0.45 * a)
        c.set_source(g)
    else:
        c.set_source_rgba(0.04, 0.045, 0.055, a)
    c.fill_preserve(); outline(c, 2.2, a)
    rr(c, x + 40, FL - 190, 80, 190, 4); c.set_source_rgba(0.06, 0.065, 0.08, a); c.fill_preserve(); outline(c, 2.2, a)
    rr(c, x - 90, FL - 370, 180, 56, 12); c.set_source_rgba(0.05, 0.055, 0.065, a); c.fill_preserve(); outline(c, 2.2, a)
    text(c, label, x, FL - 331, 30, GOLD if lit else (0.45, 0.46, 0.5), a, shadow=False)


def ice_world(c, a, T, seal_a=0.0):
    if a <= 0.01:
        return
    c.save(); c.push_group()
    bergs(c, H_WS)
    sea(c, T, H_WS)
    shelf(c, FL, H_EDGE, H_WS)
    for i in range(9):
        penguin(c, -120 + i * 60, FL - 20, 0.45, 1 if i % 3 else -1, 0.45, T, waddle=0.3, ph=i)
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()


def draw_human(c, b, f, T, D, Lx):
    c.new_path()
    ice = 0.0
    if b == 11:
        ice = E(seg(f, 0.05, 0.45))
    elif b == 12:
        ice = 1.0
    if ice < 1:
        c.set_source_rgba(0.05, 0.055, 0.065, 1 - ice); c.rectangle(-2000, FL, 5000, 2000); c.fill()
        c.move_to(-2000, FL); c.line_to(3000, FL); outline(c, 2.5, 0.6 * (1 - ice))
    look = E(seg(f, 0.3, 0.5)) * (1 - E(seg(f, 0.75, 0.9))) if b == 12 else 0.0
    ice_world(c, ice, T, look)
    if b == 7:
        signpost(c, 300, 1.0, T)
        for i in range(5):
            x = C.lerp(-260 - i * 150, 1150 - i * 150, f)
            person(c, x, FL, GREY, C.walk_pose(T * 1.6 + i), 1)
        if f < 0.6:
            hx, pose, face = 360, C.POSES["stand"], 1 if math.sin(T * 2) > -0.3 else -1
            if 0.2 < f < 0.6:
                face = 1
        else:
            hx, pose, face = C.lerp(360, 700, E(seg(f, 0.6, 1.0))), C.walk_pose(T * 1.6), 1
        person(c, hx, FL, HERO, pose, face)
        qmark(c, hx, FL - 205, E(seg(f, 0.05, 0.15)) * (1 - E(seg(f, 0.55, 0.65))), T)
    if b == 9:
        shop(c, 260, False, Lx["food"], 1.0, T)
        shop(c, 800, True, Lx["food"], 1.0, T)
        for k, x in enumerate((700, 630, 560)):
            person(c, x + 3 * math.sin(T * 1.5 + k), FL, GREY, C.POSES["stand"] if k != 1 else C.POSES["phone"], 1)
        if f < 0.25:
            hx, pose, face = C.lerp(20, 260, E(seg(f, 0.0, 0.25))), C.walk_pose(T * 1.6), 1
        elif f < 0.55:
            hx, pose, face = 260, C.POSES["stand"], -1 if f < 0.45 else 1
        else:
            hx, pose, face = C.lerp(260, 490, E(seg(f, 0.55, 0.8))), C.walk_pose(T * 1.6) if f < 0.8 else C.POSES["stand"], 1
        person(c, hx, FL, HERO, pose, face)
        qmark(c, 260, FL - 205, E(seg(f, 0.27, 0.35)) * (1 - E(seg(f, 0.5, 0.58))), T)
    if b == 10:
        c.new_path(); c.rectangle(560, FL - 100, 200, 16); c.set_source_rgba(0.18, 0.17, 0.2, 1); c.fill_preserve(); outline(c, 2.4)
        for lx in (575, 745):
            c.move_to(lx, FL - 84); c.line_to(lx, FL); outline(c, 4)
        for k in range(5):
            bx, by = 600 + (k % 3) * 52 + (k // 3) * 26, FL - 150 - (k // 3) * 48
            if k == 4 and f > 0.7:
                continue
            rr(c, bx - 24, by, 48, 48, 5); c.set_source_rgba(*HERO, 1); c.fill_preserve(); outline(c, 2.2)
        n = int(9400 + 600 * E(seg(f, 0.05, 0.85)))
        text(c, f"{n:,} {Lx['sold']}", 660, 980, 64, GOLD, E(seg(f, 0.02, 0.1)), font="Anton", bold=False)
        for i in range(3):
            q = seg(f, 0.05 + 0.18 * i, 0.5 + 0.18 * i)
            if 0 < q < 1:
                x = C.lerp(700, 1150, q)
                person(c, x, FL, GREY, C.POSES["holdup"], 1)
                box_over(c, x, FL)
        if f < 0.6:
            hx = C.lerp(330, 520, E(seg(f, 0.3, 0.6)))
            pose = C.walk_pose(T * 1.6) if 0.3 < f < 0.6 else C.POSES["stand"]
            person(c, hx, FL, HERO, pose, 1)
        else:
            person(c, 520, FL, HERO, C.POSES["holdup"] if f > 0.72 else C.POSES["reach"], 1)
            if f > 0.72:
                box_over(c, 520, FL)
    if b == 11:
        c.new_path(); c.move_to(760, FL); c.line_to(760, FL - 220); outline(c, 6, ice)
        c.move_to(700, FL - 230); c.line_to(820, FL - 230); c.line_to(850, FL - 200); c.line_to(820, FL - 170); c.line_to(700, FL - 170)
        c.close_path(); c.set_source_rgba(0.13, 0.14, 0.17, ice); c.fill_preserve(); outline(c, 2.4, ice)
        text(c, Lx["trend"], 768, FL - 188, 30, GOLD, ice, shadow=False)
        for j in range(3):
            t0 = 0.3 + 0.2 * j
            w = E(seg(f, t0 - 0.2, t0)); q = seg(f, t0, t0 + 0.15)
            if q <= 0:
                x, y, pose, rot_ = C.lerp(560 - 90 * j, H_EDGE - 30, w), FL, C.walk_pose(T * 1.6 + j), 0
            else:
                x = C.lerp(H_EDGE - 30, 960 + 30 * j, q); y = C.lerp(FL, H_WS + 60, q * q) - 80 * math.sin(math.pi * min(1, q * 1.4)) * (1 - q)
                pose, rot_ = C.POSES["jump"], 0
            a = 1 - seg(f, t0 + 0.12, t0 + 0.18)
            person(c, x, y, GREY, pose, 1, a)
            sp = seg(f, t0 + 0.11, t0 + 0.3)
            splash(c, 960 + 30 * j, H_WS, sp)
        person(c, 450, FL, HERO, C.POSES["holdup"], 1)
        box_over(c, 450, FL)
    if b == 12:
        pass
    if ice > 0:
        c.save(); c.rectangle(H_EDGE - 20, H_WS, 5000, 2000); c.clip()
        sea(c, T, H_WS, ice, front=True)
        c.restore()
        seal(c, 990, 1395, look, T, 0.75)
    if b == 12:
        if f < 0.3:
            hx, pose = C.lerp(450, 790, E(seg(f, 0.03, 0.3))), C.walk_pose(T * 1.6)
        elif f < 0.62:
            hx, pose = 790, C.POSES["crouch"]
        elif f < 0.8:
            hx, pose = C.lerp(790, 660, E(seg(f, 0.62, 0.8))), C.walk_pose(T * 1.6)
        else:
            hx, pose = 660, C.POSES["stand"]
        if 0.3 < f < 0.65:   # a light into the water
            k = E(seg(f, 0.32, 0.45)) * (1 - E(seg(f, 0.58, 0.65)))
            g = cairo.LinearGradient(0, FL - 60, 0, 1450)
            g.add_color_stop_rgba(0, 1, 0.95, 0.8, 0.0); g.add_color_stop_rgba(1, 1, 0.95, 0.8, 0.22 * k)
            c.new_path(); c.move_to(810, FL - 60); c.line_to(840, FL - 60); c.line_to(1100, 1450); c.line_to(860, 1450); c.close_path()
            c.set_source(g); c.fill()
        person(c, hx, FL, HERO, pose, 1 if f < 0.62 else (-1 if f < 0.8 else 1), glow=E(seg(f, 0.8, 0.9)) * 0.7)
        if f < 0.3:
            box_over(c, hx, FL)


def emblem(c, a):
    penguin(c, 540, 1640, 1.6, 1, a / 0.18 * 0.22)


if __name__ == "__main__":
    run("penguin", EN, HI, TXT, CAM, draw_animal, draw_human, emblem)

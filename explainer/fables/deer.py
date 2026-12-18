"""Dark Truth story 6: a deer slips once at the river and hides for three days, sure every eye saw her, while the
herd never looked up from their own reflections = the spotlight effect.
python3 fables/deer.py <en|hi> out.mp4        python3 fables/deer.py still <lang> sheet.png T1 T2 ..."""
import math
from common import F, C, E, seg, text, outline, rr, OUT, HERO, GREY, run, bubble, cairo, hand_pos, phone

DOE = (0.80, 0.55, 0.36)
HERD = (0.40, 0.37, 0.35)
TRUNK = (0.10, 0.085, 0.075)
LEAF = (0.07, 0.10, 0.085)
BANKC = (0.09, 0.10, 0.08)
WATER = (0.04, 0.08, 0.12)
RED = (0.95, 0.40, 0.40)
GOLD = (1, 0.8, 0.45)
BLUE = (0.55, 0.80, 1.0)

EN = ["She slipped once. Then hid for three days.", "Watch closely.", "She tripped in front of the whole herd.",
      "She felt every eye on her.", "So she hid. One day. Two. Three.",
      "But nobody looked up. They were all staring at their own reflections.",
      "Psychologists call it the spotlight effect: feeling watched far more than you are.",
      "So you hide from people who already forgot.", "Think this is about a deer?",
      "One wrong word in a meeting. You replay it all night.", "They forgot it by lunch. Busy replaying their own.",
      "Same river. Every face on its own reflection.",
      "Ask: will anyone remember this next week? If not, come out. Save this, send it to a friend."]
HI = ["Ek baar fisli. Phir teen din chhupi rahi.", "Dhyaan se dekho.", "Poore jhund ke saamne wo gir gayi.",
      "Use laga, sabki nazar usi par hai.", "To wo chhup gayi. Ek din. Do. Teen.",
      "Par kisi ne sar uthaya hi nahi. Sab apni hi parchhaai dekh rahe the.",
      "Psychology mein ise spotlight effect kehte hain: jitna lagta hai, utna koi tumhe nahi dekhta.",
      "To tum un logon se chhupte ho, jo kab ka bhool chuke.", "Lagta hai ye hirni ki baat hai?",
      "Meeting mein ek galat baat. Aur poori raat wahi sochte rahe.", "Wo lunch tak bhool gaye. Apni baaton mein busy the.",
      "Wahi nadi. Har chehra apni hi parchhaai mein.",
      "Poocho: kya agle hafte kisi ko yaad rahega? Nahi, to bahar aao. Save karo, dost ko bhejo."]
TXT = {
    "en": dict(hook1="SHE HID FOR THREE DAYS.", hook2="NOBODY EVEN LOOKED.", lid="en", save="SAVE THIS",
               send="SEND IT TO A FRIEND", pre="PSYCHOLOGISTS CALL IT", t1="SPOTLIGHT", t2="EFFECT",
               saw="EVERYONE SAW", day="DAY", looked="LOOKED AT HER: 0", why="THEY ALREADY FORGOT",
               oops="UMM... I MEAN...", night="2 AM", own="DID I SOUND OK?", ask1="NEXT WEEK, WILL",
               ask2="ANYONE REMEMBER THIS?"),
    "hi": dict(hook1="TEEN DIN CHHUPI RAHI.", hook2="KISI NE DEKHA HI NAHI.", lid="hi", save="SAVE KARO",
               send="DOST KO BHEJO", pre="PSYCHOLOGY MEIN ISE KEHTE HAIN", t1="SPOTLIGHT", t2="EFFECT",
               saw="SABNE DEKHA", day="DIN", looked="USE DEKHA: 0", why="WO KAB KA BHOOL GAYE",
               oops="UMM... MATLAB...", night="RAAT 2 BAJE", own="MAIN THEEK BOLA?", ask1="AGLE HAFTE KISI KO",
               ask2="YAAD RAHEGA?"),
}
CAM = {0: ("pier", 1.6, 330, 1130, 1.3, 300, 1110), 1: ("pier", 1.3, 300, 1110), 2: ("pier", 1.35, 470, 1120),
       3: ("pier", 1.5, 400, 1120, 1.25, 480, 1080), 4: ("pier", 1.5, 270, 1090), 5: ("pier", 1.2, 420, 1120, 1.3, 760, 1150),
       6: ("title", 1, 540, 960), 7: ("stairs", 1.5, 520, 1150), 8: ("pier", 2.4, 400, 1090),
       9: ("stairs", 1.5, 560, 1150), 10: ("stairs", 1.5, 560, 1150, 1.4, 600, 1150),
       11: ("stairs", 1.3, 460, 1150, 1.1, 520, 1160), 12: ("stairs", 1.1, 520, 1160, 1.0, 540, 1150)}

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


# ------------------------------------------------------------------ deer
def deer(c, x, y, s=1.0, face=1, col=DOE, a=1.0, T=0.0, walk=0.0, head=0.0, trip=0.0, front=0.0, eyes=0.0, ph=0.0, run=False):
    """side view deer, (x, y) = hooves. head: 0 up .. 1 down drinking. trip: 0 standing .. 1 front legs folded, nose
    down. front: head turns to you. walk: leg swing amount"""
    if a <= 0.01:
        return
    dk = tuple(v * 0.6 for v in col)
    c.new_path(); c.save(); c.translate(x, y); c.scale(s * face, s)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    sp = 14 if run else 9
    bob = abs(math.sin(T * sp + ph)) * (8 if run else 4) * walk
    c.translate(0, -bob)
    # trip: the whole body pitches forward around the back hooves
    c.translate(-45, 0); c.rotate(0.30 * trip); c.translate(45, 22 * trip)

    def leg(lx, phs, fold):
        sw = math.sin(T * sp + phs + ph) * (26 if run else 16) * walk
        hip = (lx, -100)
        knee = (lx + sw * 0.5 + 8 * fold, -52 + 14 * fold)
        hoof = (lx + sw - 34 * fold, -4 - 22 * fold)
        for pas in (0, 1):
            c.move_to(*hip); c.line_to(*knee); c.line_to(*hoof)
            c.set_source_rgba(*(OUT if pas == 0 else dk), a); c.set_line_width(13 if pas == 0 else 8); c.stroke()
    leg(-50, math.pi, 0); leg(44, 0, trip)          # far legs
    # tail
    c.save(); c.translate(-74, -132); c.rotate(-0.5 + 0.15 * math.sin(T * 3 + ph)); c.scale(1, 0.55)
    c.arc(0, 0, 14, 0, 2 * math.pi); c.restore(); c.set_source_rgba(0.95, 0.93, 0.88, a); c.fill_preserve(); outline(c, 2, a)
    # body
    c.save(); c.translate(0, -118); c.scale(1, 0.5); c.arc(0, 0, 74, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(*col, a); c.fill_preserve(); outline(c, 3, a)
    for k in range(3):   # a few soft spots on the back
        c.arc(-30 + k * 22, -134 + (k % 2) * 6, 4, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.35 * a); c.fill()
    leg(-36, 0, 0); leg(56, math.pi, trip)            # near legs
    # neck and head
    hd = max(0.0, min(1.0, head))
    hx, hy = C.lerp(92, 168, hd), C.lerp(-198, -20, hd)
    for pas in (0, 1):
        c.move_to(42, -124); c.line_to(hx - 10 - 6 * hd, hy + 8 - 6 * hd)
        c.set_source_rgba(*(OUT if pas == 0 else col), a); c.set_line_width(34 if pas == 0 else 28); c.stroke()
    c.save(); c.translate(hx, hy)
    if front < 0.5:
        c.rotate(C.lerp(0.35, 1.35, hd))
        for k, ang in ((0, -2.2), (1, -2.6)):    # ears
            c.save(); c.rotate(ang); c.translate(26, 0); c.scale(1, 0.45); c.arc(0, 0, 18, 0, 2 * math.pi); c.restore()
            c.set_source_rgba(*(col if k else dk), a); c.fill_preserve(); outline(c, 2.2, a)
        c.save(); c.scale(1, 0.62); c.arc(10, 0, 30, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(*col, a); c.fill_preserve(); outline(c, 2.6, a)
        c.arc(38, 3, 6, 0, 2 * math.pi); c.set_source_rgba(0.06, 0.05, 0.05, a); c.fill()
        er = 4.5 + 3.5 * eyes
        c.arc(6, -6, er, 0, 2 * math.pi); c.set_source_rgba(0.03, 0.03, 0.04, a); c.fill()
        c.arc(7.5, -7.5, er * 0.35, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a); c.fill()
    else:
        for sd in (-1, 1):
            c.save(); c.translate(sd * 30, -26); c.rotate(sd * 0.6); c.scale(1, 0.5); c.arc(0, 0, 20, 0, 2 * math.pi); c.restore()
            c.set_source_rgba(*col, a); c.fill_preserve(); outline(c, 2.2, a)
        c.move_to(-26, -14); c.curve_to(-30, 20, -12, 46, 0, 50); c.curve_to(12, 46, 30, 20, 26, -14)
        c.curve_to(20, -34, -20, -34, -26, -14); c.close_path()
        c.set_source_rgba(*col, a); c.fill_preserve(); outline(c, 2.6, a)
        c.arc(0, 42, 7, 0, 2 * math.pi); c.set_source_rgba(0.06, 0.05, 0.05, a); c.fill()
        er = 5.5 + 4 * eyes
        for sd in (-1, 1):
            c.arc(sd * 12, -2, er, 0, 2 * math.pi); c.set_source_rgba(0.03, 0.03, 0.04, a); c.fill()
            c.arc(sd * 12 + 1.5, -3.5, er * 0.35, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a); c.fill()
    c.restore()
    c.restore()


def eye_of(x, y, s, face, head):
    """where a side view deer's eye sits (for sight lines)"""
    hd = max(0.0, min(1.0, head))
    hx, hy = C.lerp(92, 168, hd), C.lerp(-198, -20, hd)
    return x + face * s * hx, y + s * hy


# ------------------------------------------------------------------ the river world
BANK, WS = 1240, 1262
HERDX = [560, 720, 880, 1040, 1200]
X0 = 370            # where she trips
HIDE = 196          # behind the trunk
TRUNKX = 236


def hills(c):
    c.new_path(); c.move_to(-1500, 1060)
    for i in range(14):
        x = -1500 + i * 300
        c.curve_to(x + 80, 980 - 40 * (i % 3), x + 220, 990 - 30 * ((i + 1) % 2), x + 300, 1060)
    c.line_to(3000, 1300); c.line_to(-1500, 1300); c.close_path()
    c.set_source_rgb(0.06, 0.07, 0.075); c.fill()


def bank(c, top=BANK, ws=WS, T=0.0, a=1.0):
    c.new_path()
    c.set_source_rgba(*BANKC, a); c.rectangle(-2000, top - 140, 5000, ws - top + 140); c.fill()
    for i in range(80):
        gx = -1500 + i * 50 + (i * 29) % 17
        c.move_to(gx, top); c.line_to(gx - 5, top - 14); c.move_to(gx, top); c.line_to(gx + 4, top - 16)
        c.set_source_rgba(0.4, 0.55, 0.4, 0.45 * a); c.set_line_width(2); c.stroke()
    c.set_source_rgba(*WATER, a); c.rectangle(-2000, ws, 5000, 2000); c.fill()
    for i in range(12):
        y = ws + 12 + i * 34
        off = (T * 30 * (1 + i % 3) + i * 97) % 260
        c.set_dash([80, 180], -off); c.move_to(-1500, y); c.line_to(2600, y)
        c.set_source_rgba(0.55, 0.7, 0.85, (0.14 if i == 0 else 0.05) * a); c.set_line_width(3); c.stroke()
    c.set_dash([])
    c.move_to(-2000, ws); c.line_to(3000, ws); outline(c, 2.2, 0.55 * a)


def tree(c, x, top, base, w=56, a=1.0, sway=0.0):
    c.new_path()
    c.move_to(x - w / 2, base); c.line_to(x - w / 2 + 6, top + 120); c.line_to(x + w / 2 - 6, top + 120); c.line_to(x + w / 2, base)
    c.close_path(); c.set_source_rgba(*TRUNK, a); c.fill_preserve(); outline(c, 2.4, 0.8 * a)
    for dx, dy, r in ((0, 0, 120), (-80, 70, 90), (80, 60, 95), (0, 120, 100)):
        c.arc(x + dx + sway * (1 + dy / 120), top + dy, r, 0, 2 * math.pi)
        c.set_source_rgba(*LEAF, a); c.fill_preserve(); outline(c, 2, 0.35 * a)


def trees_back(c, T, a=1.0):
    for x, top in ((-200, 640), (-40, 700), (90, 620)):
        tree(c, x, top, BANK + 4, 64, a, math.sin(T * 0.7 + x) * 4)


def trunk_front(c, T, a=1.0):
    tree(c, TRUNKX, 600, BANK + 6, 64, a, math.sin(T * 0.8) * 5)


def eyes_ring(c, f0, T, k, fade=1.0):
    """imagined eyes in the dark, all turned on her (only in her head)"""
    pts = [(120, 900), (300, 1000), (520, 960), (640, 900), (760, 960), (880, 900), (240, 1010), (560, 1040),
           (980, 990), (40, 980), (700, 1060), (150, 820)]
    for i, (x, y) in enumerate(pts):
        a = E(seg(k, 0.05 + i * 0.05, 0.15 + i * 0.05)) * fade
        if a <= 0.01:
            continue
        blink = 0.15 if (int(T * 2.3 + i * 1.7) % 7 == 0) else 1.0
        for sd in (-1, 1):
            c.new_path(); c.save(); c.translate(x + sd * 18, y); c.scale(1, 0.55 * blink); c.arc(0, 0, 13, 0, 2 * math.pi); c.restore()
            g = cairo.RadialGradient(x + sd * 18, y, 2, x + sd * 18, y, 30)
            c.set_source_rgba(*GOLD, 0.9 * a); c.fill()
            c.arc(x + sd * 18 + 3, y, 4 * blink, 0, 2 * math.pi); c.set_source_rgba(0.02, 0.02, 0.03, a); c.fill()


def splash(c, x, y, k):
    if k <= 0 or k >= 1:
        return
    c.new_path()
    for i in range(2):
        r = 20 + 80 * k + i * 22
        c.save(); c.translate(x, y); c.scale(1, 0.22); c.arc(0, 0, r, 0, 2 * math.pi); c.restore()
        outline(c, 3, (1 - k) * 0.7)
    for i in range(6):
        an = math.pi + (i + 0.5) * math.pi / 6
        d = 24 + 80 * k
        c.arc(x + math.cos(an) * d, y + math.sin(an) * d * 0.9 + 110 * k * k, 4.5, 0, 2 * math.pi)
        c.set_source_rgba(0.7, 0.85, 1.0, 1 - k); c.fill()


def herd(c, T, a=1.0, refl=0.25, lines=0.0, skip=()):
    for i, x in enumerate(HERDX):
        if i in skip:
            continue
        hd = 0.92 + 0.08 * math.sin(T * 1.4 + i * 2)
        deer(c, x, BANK, 0.78, 1, HERD, a, T, head=hd, ph=i)
    # reflections: every deer is looking at its own face in the water
    c.save(); c.rectangle(-2000, WS, 5000, 2000); c.clip()
    c.translate(0, 2 * WS); c.scale(1, -1)
    for i, x in enumerate(HERDX):
        if i in skip:
            continue
        hd = 0.92 + 0.08 * math.sin(T * 1.4 + i * 2)
        deer(c, x, BANK, 0.78, 1, HERD, refl, T, head=hd, ph=i)
    c.restore()
    if lines > 0:
        for i, x in enumerate(HERDX):
            if i in skip:
                continue
            k = E(seg(lines, i * 0.12, 0.4 + i * 0.12))
            ex, ey = eye_of(x, BANK, 0.78, 1, 1.0)
            ry = 2 * WS - ey
            c.new_path(); c.set_dash([6, 8]); c.move_to(ex, ey + 6); c.line_to(ex, C.lerp(ey + 6, ry - 6, k))
            c.set_source_rgba(*BLUE, 0.85 * k); c.set_line_width(3); c.stroke(); c.set_dash([])


def draw_animal(c, b, f, T, D):
    Lx = L()
    c.new_path()
    hills(c)
    trees_back(c, T)
    bank(c, T=T)
    refl, lines, spot_a, eyes_k, eyes_fade = 0.22, 0.0, 0.0, 0.0, 1.0
    if b == 3:
        spot_a, eyes_k = E(seg(f, 0.0, 0.2)), f
    elif b == 4:
        spot_a, eyes_k = 0.8, 1.0
    elif b == 5:
        spot_a, eyes_k = 0.8 * (1 - E(seg(f, 0.0, 0.25))), 1.0
        eyes_fade = 1 - E(seg(f, 0.02, 0.22))
        refl = C.lerp(0.22, 0.55, E(seg(f, 0.3, 0.55)))
        lines = seg(f, 0.35, 0.85)
    herd(c, T, 1.0, refl, lines)
    # the doe
    x, face, walk, head, trip, run_, hide = X0, 1, 0.0, 0.0, 0.0, False, False
    if b == 0:
        if f < 0.1:
            x, walk = C.lerp(330, X0, E(seg(f, 0.0, 0.1))), 1.0
        trip = E(seg(f, 0.08, 0.3)) * (1 - E(seg(f, 0.4, 0.5)))
        if f >= 0.45:
            face = -1
            q = E(seg(f, 0.5, 0.86)); x = C.lerp(X0, HIDE, q); walk = 1.0 if 0.5 < f < 0.86 else 0.0; run_ = True
        if f >= 0.88:
            face, hide = 1, True
        splash(c, X0 + 90, WS, seg(f, 0.22, 0.6))
    elif b == 1:
        q = E(seg(f, 0.08, 0.9)); x = C.lerp(HIDE, 330, q); walk = 1.0 if 0.08 < f < 0.9 else 0.0
        hide = f < 0.15
        for k in range(2):
            ax = 470 + k * 52
            a_ = 0.85 * (0.6 + 0.4 * math.sin(T * 8)) * seg(f, 0.05, 0.15) * (1 - seg(f, 0.85, 1))
            c.new_path(); c.move_to(ax + 40, 900); c.line_to(ax, 930); c.line_to(ax + 40, 960); c.close_path()
            c.set_source_rgba(1, 1, 1, a_); c.fill()
    elif b == 2:
        x = C.lerp(330, X0, E(seg(f, 0.0, 0.35))); walk = 1.0 if f < 0.35 else 0.0
        trip = E(seg(f, 0.38, 0.62))
        splash(c, X0 + 90, WS, seg(f, 0.5, 0.95))
    elif b == 3:
        trip, head = 1.0, -0.15 * math.sin(T * 2.2) ** 2
    elif b == 4:
        trip = 1 - E(seg(f, 0.0, 0.1))
        q = E(seg(f, 0.08, 0.32)); x = C.lerp(X0, HIDE, q); face = -1 if f < 0.34 else 1
        walk = 1.0 if 0.08 < f < 0.32 else 0.0; run_ = True; hide = f > 0.34
    elif b in (5, 8):
        hide = b == 5
        x = HIDE if b == 5 else X0
    if b == 3 or b == 4 or (b == 5 and spot_a > 0):
        F.spot(c, x + 20, BANK, spot_a)
    fr = 1.0 if (b == 8 and f > 0.12) else 0.0
    deer(c, x, BANK, 0.9, face, DOE, 1.0, T, walk, head, trip, fr, eyes=E(seg(f, 0.15, 0.5)) if b == 8 else (0.6 if b == 3 else 0.0), run=run_)
    if hide or b in (0, 1, 4, 5):
        trunk_front(c, T)
    eyes_ring(c, 0, T, eyes_k, eyes_fade)
    if b == 3:
        bubble(c, Lx["saw"], 520, 900, E(seg(f, 0.45, 0.6)), 30, GOLD, True, (440, 1050))
    if b == 4:
        n = 3 if f > 0.8 else 2 if f > 0.62 else 1
        k = E(seg(f, 0.36, 0.44))
        pop = 1 + 0.15 * (1 - E(seg((f - (0.8 if n == 3 else 0.62 if n == 2 else 0.36)) * 12, 0, 1)))
        c.save(); c.translate(420, 850); c.scale(pop, pop); c.translate(-420, -850)
        text(c, f"{Lx['day']} {n}", 420, 870, 72, OUT, k, font="Anton", bold=False)
        c.restore()
    if b == 5:
        text(c, Lx["looked"], C.lerp(420, 760, E(f)), 920, 56, RED, E(seg(f, 0.12, 0.25)), font="Anton", bold=False)


# ------------------------------------------------------------------ the human allegory
FL = 1300
CW = (0.40, 0.42, 0.47)    # colleagues, a touch lighter than the crowd grey


def person(c, x, y, col, pose, face=1, a=1.0, glow=0.0, s=0.8):
    c.new_path()
    C.draw_fig(c, C.Fig(x, y, s, col, face, alpha=a), pose, glow=glow)


def walk_phone(T):
    p = dict(C.walk_pose(T * 1.6))
    for k in ("torso", "head", "uaL", "foL", "uaR", "foR"):
        p[k] = C.POSES["phone"][k]
    return p


def phone_in_hand(c, x, y, pose, face, a=1.0):
    hx, hy = hand_pos(C.Fig(x, y, 0.8, GREY, face), pose)
    phone(c, hx, hy - 6, 1.0, a)


def table(c, a=1.0, x0=380, x1=760):
    if a <= 0.01:
        return
    c.new_path(); c.rectangle(x0, FL - 110, x1 - x0, 16); c.set_source_rgba(0.18, 0.17, 0.2, a); c.fill_preserve(); outline(c, 2.4, a)
    for lx in (x0 + 16, x1 - 16):
        c.move_to(lx, FL - 94); c.line_to(lx, FL); outline(c, 4, a)


def stool(c, x, a=1.0):
    c.new_path(); c.move_to(x - 30, FL - 58); c.line_to(x + 30, FL - 58); outline(c, 5, a)
    c.move_to(x, FL - 58); c.line_to(x, FL); outline(c, 4, a)


def pillar(c, x, a=1.0):
    c.new_path(); rr(c, x - 34, FL - 340, 68, 340, 4); c.set_source_rgba(0.12, 0.125, 0.145, a); c.fill_preserve(); outline(c, 2.6, a)


def river_human(c, a, T):
    if a <= 0.01:
        return
    c.save(); c.push_group()
    hills(c)
    for x, top in ((-200, 640), (-40, 700), (90, 620)):
        tree(c, x, top, FL + 4, 64, 1.0, math.sin(T * 0.7 + x) * 4)
    bank(c, FL, FL + 24, T)
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()


SIT = [(650, -1), (760, -1), (480, 1)]


def draw_human(c, b, f, T, D, Lx):
    c.new_path()
    river = E(seg(f, 0.05, 0.5)) if b == 11 else (1.0 if b == 12 else 0.0)
    if river < 1:
        c.set_source_rgba(0.05, 0.055, 0.065, 1 - river); c.rectangle(-2000, FL, 5000, 2000); c.fill()
        c.move_to(-2000, FL); c.line_to(3000, FL); outline(c, 2.5, 0.6 * (1 - river))
    river_human(c, river, T)
    if b == 7:
        for i in range(4):
            x = C.lerp(1200 + i * 200, 380 + i * 200, f)
            pose = walk_phone(T + i)
            person(c, x, FL, CW, pose, -1)
            phone_in_hand(c, x, FL, pose, -1)
        F.spot(c, 270, FL, 0.55)
        person(c, 262 + 6 * math.sin(T * 1.5), FL, HERO, C.POSES["crouch"], 1)
        pillar(c, 330)
        k = E(seg(f, 0.42, 0.55))
        c.new_path(); rr(c, 250, 866, 600, 86, 20); c.set_source_rgba(0.05, 0.055, 0.065, 0.92 * k); c.fill_preserve(); outline(c, 2.5, k)
        text(c, Lx["why"], 550, 922, 36, OUT, k, shadow=False)
    if b in (9, 10):
        night = E(seg(f, 0.48, 0.6)) if b == 9 else 0.0
        table(c, 1.0)
        for j, (x, fc) in enumerate(SIT[:2]):
            ca = 1 - night
            stool(c, x + 10 * fc * -1, ca)
            person(c, x, FL - 56, CW, C.POSES["sit"], fc, ca)
        if b == 9:
            if f < 0.5:
                person(c, 440, FL, HERO, C.POSES["point"], 1)
                ka = E(seg(f, 0.06, 0.16)) * (1 - E(seg(f, 0.42, 0.5)))
                bubble(c, Lx["oops"], 420, 960, ka, 30, RED, False, (440, FL - 190))
                F.spot(c, 440, FL, E(seg(f, 0.12, 0.3)) * (1 - E(seg(f, 0.42, 0.5))))
            else:
                c.set_source_rgba(0.0, 0.0, 0.02, 0.5 * night); c.rectangle(-2000, -2000, 5000, 5000); c.fill()
                stool(c, 440, 1.0)
                person(c, 450, FL - 56, HERO, C.POSES["sit"], 1)
                text(c, Lx["night"], 740, 960, 52, OUT, night, font="Anton", bold=False)
                cyc = ((f - 0.55) / 0.15) % 1.0 if f > 0.55 else 0
                ka = E(seg(cyc, 0.0, 0.25)) * (1 - E(seg(cyc, 0.75, 1.0))) if f > 0.55 else 0
                bubble(c, Lx["oops"], 420, 960, ka, 30, RED, True, (450, FL - 190))
                # replay arrow circling beside the head
                ang = T * 4
                c.new_path(); c.arc(560, 1080, 26, ang, ang + 4.6); c.set_source_rgba(*RED, 0.9 * night); c.set_line_width(5); c.stroke()
                tx, ty = 560 + 26 * math.cos(ang + 4.6), 1080 + 26 * math.sin(ang + 4.6)
                c.arc(tx, ty, 6, 0, 2 * math.pi); c.fill()
        else:
            stool(c, 450, 1.0)
            person(c, 450, FL - 56, HERO, C.POSES["sit"], 1)
            gk = 1 - E(seg(f, 0.05, 0.3))   # the word she worried about fades: nobody kept it
            bubble(c, Lx["oops"], 420, 960, gk * 0.7, 30, RED, True, (450, FL - 190))
            for j, (x, fc) in enumerate(SIT[:2]):
                F.spot(c, x, FL, E(seg(f, 0.35 + 0.1 * j, 0.5 + 0.1 * j)) * 1.4)
            bubble(c, Lx["own"], 760, 940, E(seg(f, 0.5, 0.62)), 30, GOLD, True, (740, FL - 190))
    if b in (11, 12):
        a_ = river
        for j, x in enumerate((480, 620, 760)):
            pose = C.POSES["crouch"]
            person(c, x, FL, CW, pose, 1, a_)
            phone_in_hand(c, x, FL, pose, 1, a_)
        c.save(); c.rectangle(-2000, FL + 24, 5000, 2000); c.clip(); c.translate(0, 2 * (FL + 24)); c.scale(1, -1)
        for j, x in enumerate((480, 620, 760)):
            person(c, x, FL, CW, C.POSES["crouch"], 1, 0.3 * a_)
        c.restore()
        deer(c, 880, FL, 0.62, 1, HERD, a_, T, head=0.95 - (0.25 * math.sin(math.pi * seg(f, 0.8, 1.0)) if b == 12 else 0.0))
        if b == 12:
            if f < 0.45:
                hx, pose, glow = HIDE, C.POSES["crouch"], 0.0
            else:
                q = seg(f, 0.45, 1.0); hx = C.lerp(HIDE, 470, q)
                pose = C.walk_pose(T * 1.4)
                glow = E(seg(f, 0.7, 0.85)) * 0.35
            person(c, hx, FL, HERO, pose, 1, 1.0, glow)
            if f < 0.6:
                tree(c, TRUNKX, 600, FL + 6, 64, 1 - E(seg(f, 0.45, 0.6)), math.sin(T * 0.8) * 5)
            kq = E(seg(f, 0.02, 0.1)) * (1 - E(seg(f, 0.4, 0.48)))
            if kq > 0:
                c.new_path(); rr(c, 140, 850, 800, 180, 24); c.set_source_rgba(0.05, 0.055, 0.065, 0.95 * kq); c.fill_preserve(); outline(c, 3, kq)
                text(c, Lx["ask1"], 540, 925, 44, OUT, kq, shadow=False)
                text(c, Lx["ask2"], 540, 990, 50, HERO, kq, shadow=False)
        else:
            person(c, HIDE, FL, HERO, C.POSES["crouch"], 1, 1.0)
            tree(c, TRUNKX, 600, FL + 6, 64, a_, math.sin(T * 0.8) * 5)


def emblem(c, a):
    deer(c, 540, 1660, 1.5, 1, DOE, a / 0.18 * 0.22, head=0.0)


import fable as _fable
_fable.PHRASE_FROM = 6
_fable.GAP = 0.18

if __name__ == "__main__":
    run("deer", EN, HI, TXT, CAM, draw_animal, draw_human, emblem)

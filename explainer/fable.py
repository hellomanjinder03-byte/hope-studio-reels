"""Dark Truth Explained: psychology fable reels (owner, 16 Dec 2026: start the psychology pages,
@unkindtruth_ style, our own design and words). Story 1: the crab bucket = crab mentality.

Look: dark muted flat 2D, thin white outlines, one word caption at a time, a title card for the term,
then a human allegory on a staircase, then the reveal (the people are inside the bucket too).
python3 fable.py crab en out.mp4"""
import math, os, random, subprocess, sys, tempfile, zlib
import numpy as np
import cairocffi as cairo
import crowd as C
import newsreel

FPS = 30
W, H = 1080, 1920
HERE = os.path.dirname(os.path.abspath(__file__))
HANDLE = {"en": "@darktruth.explained", "hi": "@darktruth.explainedhindi"}
CRAB = (0.66, 0.34, 0.25)
CRAB_D = (0.45, 0.22, 0.17)
OUT = (0.93, 0.93, 0.90)
SKY0, SKY1 = (0.06, 0.07, 0.09), (0.11, 0.12, 0.15)
GREY = (0.33, 0.35, 0.40)
HERO = (0.80, 0.50, 0.33)

CAP = {
    "en": None,  # captions come from the voice script itself
    "hi": ["Ek machhuare ne kekdon se bhari baalti kinaare par chhod di. Bina dhakkan ke.",
           "Ise save kar lo. Aakhir mein samajh aayega kyun.",
           "Koi bhi ek kekda bahar nikal sakta tha. Ek kekda kinaara pakadta hai, aur upar chadhne lagta hai.",
           "Lekin neeche waale kekde uski taangein pakadte hain, aur use wapas neeche kheench lete hain.",
           "Baar baar. Ek bhi kekda kabhi bahar nahi nikalta.",
           "Machhuare ko dhakkan ki zaroorat hi nahi padi. Ye kaam kekdon ne khud kar diya.",
           "Psychology mein ise kehte hain, crab mentality.",
           "Jab koi ek insaan upar uthne lagta hai, to uske aas paas waale use wapas kheenchte hain. Kyunki uski chadhai unhe yaad dilaati hai ki wo wahin ruk gaye.",
           "Tumhe lag raha hai main kekdon ki baat kar raha hoon.",
           "Tum gym shuru karte ho. Koi business. Koi nayi skill. Aur sabse pehle hanste wahi hain jo sabse kareeb hain.",
           "Tu khud ko kya samajhta hai? Hamare saath hi reh.",
           "Unhe tum par dhakkan lagane ki zaroorat nahi. Bas tumhe baalti mein rakhna hai.",
           "Agar tumhe neeche kheencha ja raha hai, to shayad isliye ki tum chadh rahe ho. Ye usko bhejo jo abhi bhi chadh raha hai."],
}
EN = ["A fisherman left a bucket of crabs on the pier. With no lid.",
      "Save this. You will understand why at the end.",
      "Any single crab could climb out. One grabs the edge, and pulls himself up.",
      "But the crabs below grab his legs, and drag him back down.",
      "Again and again. Not one crab ever escapes.",
      "The fisherman never needed a lid. The crabs did the job for him.",
      "Psychologists have a name for this. Crab mentality.",
      "When one person starts to rise, the people around him pull him back. Because his climb reminds them they stayed.",
      "You think I am talking about crabs.",
      "You start the gym. A business. A new skill. And the first people to laugh are the ones closest to you.",
      "Who do you think you are? Stay with us.",
      "They never need a lid on you. They just need you to stay in the bucket.",
      "If you are being pulled down, maybe it is because you are climbing. Send this to someone who is still climbing."]
TXT = {
    "en": dict(save="SAVE THIS", send="SEND IT TO A FRIEND", pre="PSYCHOLOGISTS CALL IT", t1="CRAB", t2="MENTALITY",
               lid="NO LID", hook1="WHY CRABS NEVER", hook2="NEED A LID", end1="SEND THIS TO SOMEONE", end2="WHO IS STILL CLIMBING", gym="GYM", biz="BUSINESS", skill="NEW SKILL"),
    "hi": dict(save="SAVE KARO", send="DOST KO BHEJO", pre="PSYCHOLOGY MEIN ISE KEHTE HAIN", t1="CRAB", t2="MENTALITY",
               lid="DHAKKAN NAHI", hook1="KEKDON KI BAALTI KO", hook2="DHAKKAN KYUN NAHI CHAHIYE", end1="USKO BHEJO JO", end2="ABHI BHI CHADH RAHA HAI", gym="GYM", biz="BUSINESS", skill="NAYI SKILL"),
}
E = C.ease
_T = [0.0]   # current reel time, for ambient motion
LID = ["NO LID"]


def seg(f, a, b):
    return max(0.0, min(1.0, (f - a) / (b - a)))


def rr(c, x, y, w, h, r):
    C._rr(c, x, y, w, h, r)


def outline(c, w=3.0, a=1.0):
    c.set_source_rgba(*OUT, a); c.set_line_width(w); c.stroke()


# ------------------------------------------------------------------ crab
def crab(c, x, y, s=1.0, ang=0.0, ph=0.0, reach=0.0, a=1.0, eyes=0.0):
    """Front view crab. (x, y) = where its legs touch the ground; ang rotates it (climbing a wall)."""
    if a <= 0.01:
        return
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    by = -34
    # legs (white rim then colour)
    legs = []
    for sd in (-1, 1):
        for i in range(3):
            wig = math.sin(ph * 2 * math.pi + i * 1.7 + (sd > 0) * 2.1) * 6
            p0 = (sd * (26 + i * 6), by + 4 + i * 6)
            p1 = (sd * (58 + i * 10), by - 16 + i * 10 + wig)
            p2 = (sd * (70 + i * 12), 0 + wig * 0.3)
            legs.append((p0, p1, p2))
    for pas in (0, 1):
        for p0, p1, p2 in legs:
            c.move_to(*p0); c.line_to(*p1); c.line_to(*p2)
            if pas == 0:
                c.set_source_rgba(*OUT, a); c.set_line_width(11)
            else:
                c.set_source_rgba(*CRAB_D, a); c.set_line_width(6)
            c.stroke()
    # claws: arm from body to pincer, raised by reach
    for sd in (-1, 1):
        ry = -30 - 40 * reach
        e = (sd * (40 + 6 * reach), by - 22 - 30 * reach)
        pz = (sd * (44 - 8 * reach), by + ry)
        for pas in (0, 1):
            c.move_to(sd * 22, by - 8); c.line_to(*e); c.line_to(*pz)
            c.set_source_rgba(*(OUT if pas == 0 else CRAB_D), a); c.set_line_width(13 if pas == 0 else 8); c.stroke()
        c.save(); c.translate(*pz); c.rotate(-0.35 * sd)
        c.scale(1.0, 1.35); c.arc(0, -10, 14, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(*CRAB, a); c.fill_preserve(); outline(c, 2.6, a)
        c.save(); c.translate(*pz); c.rotate(-0.35 * sd)
        c.move_to(-2 * sd, -30); c.line_to(0, -12); c.restore()
        c.set_source_rgba(*OUT, a); c.set_line_width(2.6); c.stroke()
    # eye stalks
    for sd in (-1, 1):
        c.move_to(sd * 10, by - 18); c.line_to(sd * 14, by - 36)
        c.set_source_rgba(*OUT, a); c.set_line_width(5); c.stroke()
        c.arc(sd * 14, by - 40, 6 + 3 * eyes, 0, 2 * math.pi); c.set_source_rgba(0.05, 0.05, 0.06, a); c.fill_preserve(); outline(c, 2.2, a)
        c.arc(sd * 14 + 1.5, by - 42, 1.8 + eyes, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a); c.fill()
    # body
    c.save(); c.translate(0, by); c.scale(1.0, 0.62); c.arc(0, 0, 38, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(*CRAB, a); c.fill_preserve(); outline(c, 3.0, a)
    c.save(); c.translate(0, by + 4); c.scale(1.0, 0.4); c.arc(0, 0, 22, 0.2, math.pi - 0.2); c.restore()
    c.set_source_rgba(*CRAB_D, a * 0.8); c.set_line_width(2.5); c.stroke()
    c.restore()


# ------------------------------------------------------------------ backdrops (screen space)
STARS = [(random.Random(7).random() * W, random.Random(i * 13 + 1).random() * 900, random.Random(i).random()) for i in range(60)]


def sky(c, moon=True, glow=0.0):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, *SKY0); g.add_color_stop_rgb(1, *SKY1)
    c.set_source(g); c.paint()
    rnd = random.Random(3)
    for i in range(70):
        x, y, r = rnd.random() * W, rnd.random() * 1000, 1 + rnd.random() * 1.6
        c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.25 + 0.4 * rnd.random()); c.fill()
    if moon:
        mx, my = 840, 360
        rg = cairo.RadialGradient(mx, my, 40, mx, my, 260 + 120 * glow)
        rg.add_color_stop_rgba(0, 0.9, 0.88, 0.78, 0.22 + 0.25 * glow); rg.add_color_stop_rgba(1, 0.9, 0.88, 0.78, 0)
        c.set_source(rg); c.paint()
        c.arc(mx, my, 62, 0, 2 * math.pi); c.set_source_rgb(0.86, 0.85, 0.78); c.fill_preserve(); outline(c, 2.5)
        for (dx, dy, rr_) in ((-18, -10, 12), (16, 14, 8), (8, -24, 6)):
            c.arc(mx + dx, my + dy, rr_, 0, 2 * math.pi); c.set_source_rgba(0.7, 0.69, 0.63, 0.8); c.fill()


# ------------------------------------------------------------------ pier world
BKX, BKTOP, BKBOT, BKW0, BKW1 = 540, 930, 1250, 210, 165   # bucket: centre x, top y, base y, half widths


def bucket_wall(u, side=-1):
    """point on the inner wall, u=0 bottom .. 1 rim"""
    x = BKX + side * (BKW1 - 22 + (BKW0 - BKW1) * u)
    y = BKBOT - 14 - (BKBOT - BKTOP - 6) * u
    return x, y


def bucket_back(c, cx=BKX, top=BKTOP, bot=BKBOT, w0=BKW0, w1=BKW1):
    c.move_to(cx - w0, top); c.line_to(cx + w0, top); c.line_to(cx + w1, bot); c.line_to(cx - w1, bot); c.close_path()
    g = cairo.LinearGradient(0, top, 0, bot)
    g.add_color_stop_rgb(0, 0.11, 0.13, 0.14); g.add_color_stop_rgb(1, 0.07, 0.08, 0.09)
    c.set_source(g); c.fill()
    c.save(); c.translate(cx, top); c.scale(1, 0.09); c.arc(0, 0, w0, 0, 2 * math.pi); c.restore()
    c.set_source_rgb(0.05, 0.06, 0.07); c.fill()


def bucket_front(c, cx=BKX, top=BKTOP, bot=BKBOT, w0=BKW0, w1=BKW1, a=1.0, lw=3.2, handle=True):
    c.move_to(cx - w0, top); c.line_to(cx - w1, bot)
    c.save(); c.translate(cx, bot); c.scale(1, 0.09); c.arc_negative(-0.0, 0, w1, math.pi, 0); c.restore()
    c.line_to(cx + w0, top)
    c.save(); c.translate(cx, top); c.scale(1, 0.09); c.arc(0, 0, w0, 0, math.pi); c.restore()
    c.close_path()
    c.set_source_rgba(0.42, 0.48, 0.50, 0.20 * a); c.fill_preserve(); outline(c, lw, a)
    c.save(); c.translate(cx, top); c.scale(1, 0.09); c.arc(0, 0, w0, 0, 2 * math.pi); c.restore()
    outline(c, lw, a)
    for k in (0.32, 0.68):  # metal bands
        y = top + (bot - top) * k; hw = w0 + (w1 - w0) * k
        c.save(); c.translate(cx, y); c.scale(1, 0.09); c.arc(0, 0, hw, 0, math.pi); c.restore()
        outline(c, lw * 0.6, a * 0.55)
    if handle:
        c.save(); c.translate(cx, top); c.scale(1, 0.55); c.arc_negative(0, 0, w0 * 0.98, math.pi, 0); c.restore()
        outline(c, lw * 0.8, a * 0.7)


def pier(c):
    c.set_source_rgb(0.045, 0.06, 0.08); c.rectangle(-1200, 1290, 3600, 1600); c.fill()  # water
    for i in range(14):
        y = 1340 + i * 42
        c.move_to(-900 + (i % 3) * 140, y); c.line_to(2000, y)
        c.set_source_rgba(0.5, 0.6, 0.7, 0.05 + 0.02 * (i % 2)); c.set_line_width(2); c.stroke()
    for px in range(-700, 1900, 260):  # posts
        c.rectangle(px, 1275, 34, 260); c.set_source_rgb(0.12, 0.10, 0.09); c.fill_preserve(); outline(c, 2, 0.5)
    c.rectangle(-1200, 1240, 3600, 48); c.set_source_rgb(0.21, 0.17, 0.14); c.fill()  # deck
    for px in range(-1200, 2400, 120):
        c.move_to(px, 1240); c.line_to(px, 1288); c.set_source_rgba(0, 0, 0, 0.35); c.set_line_width(2); c.stroke()
    c.move_to(-1200, 1240); c.line_to(2400, 1240); outline(c, 3)
    c.move_to(-1200, 1288); c.line_to(2400, 1288); outline(c, 2, 0.5)


PILE = [(-120, 0.0), (-60, 0.4), (0, 0.8), (60, 0.2), (120, 0.6), (-90, 0.9), (-25, 0.3), (40, 0.7), (100, 0.1)]


def pile_pos(i):
    dx, ph = PILE[i]
    row = 0 if i < 5 else 1
    return BKX + dx, BKBOT - 10 - row * 42, ph


def fisherman(c, x, face, T, walking, a=1.0):
    pose = C.walk_pose(T * 1.6) if walking else C.POSES["stand"]
    f = C.Fig(x, 1240, 1.25, GREY, face, alpha=a)
    C.draw_fig(c, f, pose)
    # fishing rod over the shoulder
    c.move_to(x - 10 * face, 1060); c.line_to(x - 150 * face, 880); outline(c, 4, a)
    c.move_to(x - 150 * face, 880); c.curve_to(x - 170 * face, 940, x - 160 * face, 990, x - 165 * face, 1010); outline(c, 1.5, 0.6 * a)


# ------------------------------------------------------------------ stairs world
G0 = 1450      # ground


def step_top(k):
    """centre x and top y of step k (k=0 first step)"""
    return 200 + 100 * k, G0 - 75 * (k + 1)


def stairs(c, inside=False):
    gx0, gx1 = (-15, 1095) if inside else (-1500, 2500)
    c.set_source_rgb(0.05, 0.055, 0.065); c.rectangle(gx0, G0, gx1 - gx0, 20 if inside else 900); c.fill()
    c.move_to(gx0, G0); c.line_to(gx1, G0); outline(c, 2.5, 0.6)
    for k in range(8):
        x0 = 150 + 100 * k
        c.rectangle(x0, G0 - 75 * (k + 1), 1000 - x0, 75 * (k + 1) if k == 0 else 75)
    c.new_path()
    # solid staircase body
    c.move_to(150, G0)
    for k in range(8):
        c.line_to(150 + 100 * k, G0 - 75 * (k + 1)); c.line_to(250 + 100 * k, G0 - 75 * (k + 1))
    c.line_to(950, G0); c.close_path()
    c.set_source_rgb(0.10, 0.105, 0.12); c.fill_preserve(); outline(c, 3)
    for k in range(8):
        c.move_to(150 + 100 * k, G0 - 75 * (k + 1)); c.line_to(150 + 100 * k, G0)
        c.set_source_rgba(1, 1, 1, 0.06); c.set_line_width(2); c.stroke()


def spot(c, x, y, a=1.0):
    g = cairo.LinearGradient(0, y - 900, 0, y)
    g.add_color_stop_rgba(0, 1, 0.97, 0.85, 0.0); g.add_color_stop_rgba(1, 1, 0.97, 0.85, 0.13 * a)
    c.move_to(x - 40, y - 1100); c.line_to(x + 40, y - 1100); c.line_to(x + 150, y + 10); c.line_to(x - 150, y + 10); c.close_path()
    c.set_source(g); c.fill()
    c.save(); c.translate(x, y + 4); c.scale(1, 0.18); c.arc(0, 0, 150, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(1, 0.97, 0.85, 0.09 * a); c.fill()


CROWD = [(10, G0), (62, G0), (114, G0), (200, G0 - 75)]  # x, ground y


def arm(c, x0, y0, x1, y1, col=GREY, a=1.0):
    """a long grabbing arm with a hand"""
    for pas in (0, 1):
        c.move_to(x0, y0); c.curve_to(x0 + (x1 - x0) * 0.3, y0 - 30, x0 + (x1 - x0) * 0.7, y1 + 30, x1, y1)
        c.set_source_rgba(*((0.85, 0.9, 1.0) if pas == 0 else col), a * (0.55 if pas == 0 else 1))
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(20 if pas == 0 else 13); c.stroke()
    c.arc(x1, y1, 11, 0, 2 * math.pi); c.set_source_rgba(0.82, 0.66, 0.55, a); c.fill_preserve(); outline(c, 2.5, a)


def icon(c, kind, x, y, a):
    if a <= 0.01:
        return
    c.save(); c.translate(x, y)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    if kind == "gym":
        c.move_to(-34, 0); c.line_to(34, 0); outline(c, 6, a)
        for sx in (-1, 1):
            rr(c, sx * 34 - 9, -24, 18, 48, 4); c.set_source_rgba(*HERO, a); c.fill_preserve(); outline(c, 2.5, a)
            rr(c, sx * 48 - 6, -16, 12, 32, 3); c.set_source_rgba(*HERO, a); c.fill_preserve(); outline(c, 2.5, a)
    elif kind == "biz":
        rr(c, -40, -28, 80, 50, 6); c.set_source_rgba(0.15, 0.17, 0.2, a); c.fill_preserve(); outline(c, 3, a)
        c.move_to(-28, 10); c.line_to(-8, -4); c.line_to(6, 4); c.line_to(28, -16); c.set_source_rgba(0.4, 0.85, 0.5, a); c.set_line_width(4); c.stroke()
        c.move_to(-52, 26); c.line_to(52, 26); outline(c, 5, a)
    else:
        c.move_to(0, -26); c.curve_to(-20, -34, -40, -30, -46, -26); c.line_to(-46, 24); c.curve_to(-30, 18, -14, 20, 0, 28)
        c.curve_to(14, 20, 30, 18, 46, 24); c.line_to(46, -26); c.curve_to(40, -30, 20, -34, 0, -26); c.close_path()
        c.set_source_rgba(*HERO, a); c.fill_preserve(); outline(c, 3, a)
        c.move_to(0, -26); c.line_to(0, 28); outline(c, 2.5, a)
    c.restore()


# ------------------------------------------------------------------ text
def text(c, s, x, y, size, col=OUT, a=1.0, font="Inter", bold=True, anchor="c", shadow=True):
    if a <= 0.01:
        return 0
    c.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)
    ext = c.text_extents(s)
    tx = x - (ext[4] / 2 if anchor == "c" else ext[4] if anchor == "r" else 0)
    if shadow:
        c.set_source_rgba(0, 0, 0, 0.65 * a); c.move_to(tx + 3, y + 4); c.show_text(s)
    c.set_source_rgba(*col, a); c.move_to(tx, y); c.show_text(s)
    return ext[4]


def card(c, l1, l2, y, a):
    if a <= 0.01:
        return
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(54); w1 = c.text_extents(l1)[4]
    c.set_font_size(34); w2 = c.text_extents(l2)[4]
    w = max(w1, w2) + 80
    w = min(w, 960)
    rr(c, 540 - w / 2, y - 66, w, 150, 22); c.set_source_rgba(0.04, 0.045, 0.055, 0.9 * a); c.fill_preserve(); outline(c, 2.5, a)
    text(c, l1, 540, y, 54, HERO, a, shadow=False)
    text(c, l2, 540, y + 56, 34, OUT, a, shadow=False)


PHRASE_FROM = 99


def word_times(line, dur):
    ws = line.split()
    wt = [len(w) + 2.5 for w in ws]
    tot = sum(wt)
    t, out = 0.0, []
    for w, k in zip(ws, wt):
        out.append((t, w)); t += dur * 0.97 * k / tot
    return out


# ------------------------------------------------------------------ choreography
CAM = {0: ("pier", .9, 700, 1060, 1.0, 620, 1080), 1: ("pier", 1.2, 540, 1060), 2: ("pier", 1.35, 500, 1060),
       3: ("pier", 1.35, 500, 1080), 4: ("pier", 1.2, 540, 1070), 5: ("pier", .95, 680, 1040),
       6: ("title", 1, 540, 960), 7: ("stairs", 1.1, 480, 1200), 8: ("pier", 1.7, 540, 1060),
       9: ("stairs", 1.05, 520, 1060), 10: ("stairs", 1.2, 360, 1230), 11: ("stairs", .62, 560, 1100),
       12: ("stairs", .62, 560, 1100, .85, 840, 1000)}


def cam_at(b, f):
    v = CAM[b]
    if len(v) == 7:
        return v[0], C.lerp(v[1], v[4], E(f)), C.lerp(v[2], v[5], E(f)), C.lerp(v[3], v[6], E(f))
    return v[:4]


def draw_pier(c, b, f, T, D):
    pier(c)
    # fisherman
    if b == 0:
        fisherman(c, C.lerp(700, 1250, seg(f, 0.15, 1.0)), 1, T, True)
    if b == 5:
        x = C.lerp(1250, 800, E(seg(f, 0.0, 0.45)))
        fisherman(c, x, -1, T, f < 0.45)
    bucket_back(c)
    # pile
    climbers = {}
    for i in range(len(PILE)):
        x, y, ph = pile_pos(i)
        bob = math.sin(T * 3 + ph * 6) * 2
        reach, ang, eyes = 0.0, 0.0, 0.0
        if b == 3 and i in (0, 5):          # the two that grab the climber
            reach = E(seg(f, 0.0, 0.25)) * (1 - seg(f, 0.85, 1.0)); ang = -0.35
        if b == 4 and i in (0, 4, 5):
            reach = 0.5 + 0.5 * math.sin(T * 7 + i); ang = -0.3 if i != 4 else 0.3
        if b == 8 and i == 2:
            continue
        crab(c, x + math.sin(T * 1.3 + ph * 9) * 4, y + bob, 0.62, ang, T * 1.2 + ph, reach)
    # climbers
    if b in (2, 3):
        if b == 2:
            u = E(seg(f, 0.15, 0.9))
        else:
            u = 1 - E(seg(f, 0.25, 0.8))
        x, y = bucket_wall(u, -1)
        tug = math.sin(T * 30) * 4 * (b == 3) * (seg(f, 0.15, 0.3) - seg(f, 0.3, 0.4))
        over = E(seg(f, 0.75, 0.95)) if b == 2 else 1 - E(seg(f, 0.15, 0.3))
        crab(c, x + 26 + tug - 14 * over, y, 0.62, math.radians(90) - over * 1.0, T * 3, 0.4 + 0.6 * over)
        if b == 3 and f < 0.85:  # claws on its legs: little pull lines
            c.move_to(x + 20, y + 40); c.line_to(pile_pos(0)[0], pile_pos(0)[1] - 70); outline(c, 2, 0.4 * (1 - seg(f, 0.7, 0.85)))
    if b == 4:
        for side, off in ((-1, 0.0), (1, 0.5)):
            q = ((f * 2 + off) % 1.0)
            u = E(seg(q, 0.0, 0.6)) * (1 - E(seg(q, 0.65, 0.95)))
            x, y = bucket_wall(u * 0.92, side)
            crab(c, x - side * 26, y, 0.62, side * -math.radians(90), T * 3, 0.5)
    if b == 8:  # one crab in front, close, looking at you
        x, y, _ = pile_pos(2)
        crab(c, x, y + 8, 0.85, 0.0, T * 0.3, 0.0, eyes=E(seg(f, 0.1, 0.5)))
    bucket_front(c)
    if b == 5:  # the lid that was never needed
        a = seg(f, 0.35, 0.55)
        c.save(); c.translate(BKX, BKTOP - 150); c.scale(1, 0.12); c.arc(0, 0, BKW0 + 10, 0, 2 * math.pi); c.restore()
        c.set_dash([18, 14]); outline(c, 4, a * 0.8); c.set_dash([])
        if a > 0:
            k = seg(f, 0.5, 0.7)
            c.set_source_rgba(0.9, 0.3, 0.3, a); c.set_line_width(9)
            c.move_to(BKX - 60, BKTOP - 190); c.line_to(BKX - 60 + 120 * k, BKTOP - 190 + 80 * k); c.stroke()
            c.move_to(BKX + 60, BKTOP - 190); c.line_to(BKX + 60 - 120 * k, BKTOP - 190 + 80 * k); c.stroke()
            text(c, LID[0], BKX, BKTOP - 230, 40, (0.9, 0.35, 0.35), seg(f, 0.55, 0.7))


def hero_state(b, f, T):
    """returns x, y, pose, face, rot"""
    if b == 7:
        if f < 0.45:
            q = seg(f, 0.0, 0.45) * 3
            k = 2 + q
            x0, y0 = step_top(int(min(k, 4.999)))
            fr = k - int(k)
            x1, y1 = step_top(min(int(k) + 1, 5))
            x = C.lerp(x0, x1, E(fr)); y = C.lerp(y0, y1, E(fr)) - 18 * math.sin(math.pi * fr)
            return x, y, C.walk_pose(T * 1.4), 1, 0
        q = E(seg(f, 0.55, 0.85))
        k = 5 - 3 * q
        x, y = step_top(int(round(k)))
        x = C.lerp(step_top(5)[0], step_top(2)[0], q); y = C.lerp(step_top(5)[1], step_top(2)[1], q)
        return x, y, C.POSES["fall"] if 0.05 < q < 0.95 else (C.POSES["sad"] if q >= 0.95 else C.POSES["climb"]), 1, -18 * math.sin(math.pi * q)
    if b == 9:
        k = 2 + 3 * E(seg(f, 0.02, 0.62))
        x0, y0 = step_top(int(min(k, 4.999))); x1, y1 = step_top(min(int(k) + 1, 5)); fr = k - int(k)
        x = C.lerp(x0, x1, E(fr)); y = C.lerp(y0, y1, E(fr)) - 18 * math.sin(math.pi * fr)
        return x, y, (C.walk_pose(T * 1.4) if f < 0.62 else C.POSES["stand"]), 1, 0
    if b in (10, 11):
        x, y = step_top(5)
        return x, y, C.POSES["sad"], 1, 0
    if b == 12:
        if f < 0.2:
            x, y = step_top(5); return x, y, C.POSES["crouch"], 1, 0
        if f < 0.55:
            k = 5 + 2 * E(seg(f, 0.2, 0.55))
            x0, y0 = step_top(int(min(k, 6.999))); x1, y1 = step_top(min(int(k) + 1, 7)); fr = k - int(k)
            return C.lerp(x0, x1, E(fr)), C.lerp(y0, y1, E(fr)) - 18 * math.sin(math.pi * fr), C.walk_pose(T * 1.8), 1, 0
        q = E(seg(f, 0.55, 0.72))
        x0, y0 = step_top(7)
        x = C.lerp(x0, RIMX, q); y = C.lerp(y0, RIMY, q) - 140 * math.sin(math.pi * q)
        return x, y, (C.POSES["jump"] if q < 1 else C.POSES["cheer"]), 1, 0
    x, y = step_top(2)
    return x, y, C.POSES["stand"], 1, 0


RIMX, RIMY = 1120, 700   # where the hero lands on the giant bucket rim


def draw_stairs(c, b, f, T, D, L):
    hx, hy, pose, face, rot = hero_state(b, f, T)
    spot(c, hx, hy, 1.0)
    if b in (11, 12):
        a = E(seg(f, 0.05, 0.5)) if b == 11 else 1.0
        bucket_back_big(c, a)
    stairs(c, inside=b in (11, 12))
    # crowd
    held = (b == 7 and 0.4 < f < 0.88) or b in (10, 11) or (b == 12 and f < 0.2)
    laugh = b == 9 and f > 0.66
    for i, (x, gy) in enumerate(CROWD):
        if laugh:
            pose_i = C.POSES["point"] if i % 2 == 0 else C.POSES["shrug"]
        elif held:
            pose_i = C.POSES["holdup"]
        else:
            pose_i = C.POSES["stand"]
        C.draw_fig(c, C.Fig(x, gy, 0.62, GREY, 1), pose_i)
        if laugh:
            ha = seg(f, 0.66 + i * 0.04, 0.72 + i * 0.04)
            text(c, "HA" if (int(T * 4) + i) % 2 else "HA HA", x + 10, gy - 175 - 10 * math.sin(T * 9 + i), 26, OUT, ha)
    # the hero
    C.draw_fig(c, C.Fig(hx, hy, 0.62, HERO, face, rot=rot), pose, glow=0.6 if b == 12 and f > 0.7 else 0.0)
    if held:
        grab = 1.0 if b != 7 else E(seg(f, 0.4, 0.52))
        if b == 12:
            grab = 1 - E(seg(f, 0.1, 0.2))
        for i in (1, 2, 3) if b != 7 else (3,):
            x, gy = CROWD[i]
            hxx, hyy = x + 18, gy - 140
            tx, ty = hx - 6, hy - 10
            arm(c, hxx, hyy, C.lerp(hxx, tx, grab), C.lerp(hyy, ty, grab))
    # icons on the steps
    if b == 9:
        for j, kind in enumerate(("gym", "biz", "book")):
            x, y = step_top(3 + j)
            a = seg(f, 0.08 + j * 0.2, 0.18 + j * 0.2)
            icon(c, kind, x, y - 250, a)
            text(c, [L["gym"], L["biz"], L["skill"]][j], x, y - 190, 24, HERO, a)
    if b in (11, 12):
        a = E(seg(f, 0.05, 0.5)) if b == 11 else 1.0
        bucket_front_big(c, a)


def bucket_back_big(c, a):
    c.save(); c.push_group()
    bucket_back(c, 540, RIMY, G0 + 20, 620, 560)
    c.pop_group_to_source(); c.paint_with_alpha(a * 0.9); c.restore()


def bucket_front_big(c, a):
    bucket_front(c, 540, RIMY, G0 + 20, 620, 560, a=a, lw=5, handle=True)


def embers(c, T, a=1.0, n=40, seed=11):
    """slow drifting dust and embers so no frame is ever still (16 Dec 2026 motion check)"""
    rnd = random.Random(seed)
    for i in range(n):
        x0, sp, ph, r = rnd.random() * W, 18 + rnd.random() * 40, rnd.random() * 10, 1.5 + rnd.random() * 3
        y = H - ((T * sp + ph * 200) % (H + 100))
        x = x0 + math.sin(T * 0.8 + ph) * 30
        warm = i % 3 == 0
        c.arc(x, y, r, 0, 2 * math.pi)
        c.set_source_rgba(*((0.95, 0.6, 0.35) if warm else (0.85, 0.88, 0.95)), (0.35 + 0.3 * math.sin(T * 2 + ph)) * a)
        c.fill()


def draw_title(c, f, L):
    c.set_source_rgb(0.035, 0.038, 0.045); c.paint()
    bucket_front(c, 540, 1180, 1520, 230, 180, a=0.18 * E(seg(f, 0, 0.4)), lw=3)
    a = E(seg(f, 0.0, 0.18))
    text(c, L["pre"], 540, 780, 34, (0.65, 0.67, 0.7), a, bold=False)
    embers(c, _T[0], 0.8)
    s = 1.08 - 0.08 * f   # continuous slow pull back, never still
    a2 = E(seg(f, 0.15, 0.35))
    c.save(); c.translate(540, 960); c.scale(s, s); c.translate(-540, -960)
    text(c, L["t1"], 540, 935, 150, OUT, a2, font="Anton", bold=False)
    text(c, L["t2"], 540, 1085, 150, HERO, a2, font="Anton", bold=False)
    c.restore()


def voice_files(story, lang):
    fs, ds = [], []
    i = 0
    while True:
        p = os.path.join(HERE, "media", "gold_voice", f"fable_{story}_{lang}_{i}.mp3")
        if not os.path.exists(p):
            break
        out = subprocess.run([newsreel.ffmpeg(), "-i", p], capture_output=True, text=True).stderr
        hms = out.split("Duration: ")[1].split(",")[0].split(":")
        fs.append(p); ds.append(float(hms[0]) * 3600 + float(hms[1]) * 60 + float(hms[2])); i += 1
    return fs, ds


def render(story, lang, out, still=None):
    fs, ds = voice_files(story, lang)
    lines = EN if lang == "en" else CAP["hi"]
    L = TXT[lang]
    LID[0] = L["lid"]
    gap = 0.28
    starts, tt = [], 0.2
    for d in ds:
        starts.append(tt); tt += d + gap
    total = tt + 0.8
    words = [word_times(l, d) for l, d in zip(lines, ds)]
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    cx = cairo.Context(surf)

    def draw_at(T):
        _T[0] = T
        b = max(0, sum(1 for s in starts if s <= T) - 1)
        D = ds[b] + gap
        tl = T - starts[b]
        f = max(0.0, min(1.0, tl / D))
        world, z, fx, fy = cam_at(b, f)
        if b > 0 and CAM[b - 1][0] == world and tl < 0.6:   # glide from the last camera inside one world
            _, z0, fx0, fy0 = cam_at(b - 1, 1.0)
            q = E(tl / 0.6)
            z, fx, fy = C.lerp(z0, z, q), C.lerp(fx0, fx, q), C.lerp(fy0, fy, q)
        if world == "title":
            draw_title(cx, f, L)
        else:
            sky(cx, True, glow=E(seg(f, 0.6, 0.9)) if b == 12 else 0.0)
            z *= 1 + 0.05 * f   # every beat keeps a slow camera push (16 Dec motion check)
            cx.save(); cx.translate(540, 1000); cx.scale(z, z); cx.translate(-fx, -fy)
            if world == "pier":
                draw_pier(cx, b, f, T, D)
            else:
                draw_stairs(cx, b, f, T, D, L)
            cx.restore()
            # vignette
            g = cairo.RadialGradient(540, 1000, 500, 540, 1000, 1250)
            g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.55)
            cx.set_source(g); cx.paint()
        if b == len(starts) - 1:   # the final beat keeps drifting after the last word
            embers(cx, T, 0.6)
        # cut flash between worlds
        if b > 0 and CAM[b - 1][0] != world and tl < 0.18:
            cx.set_source_rgba(0, 0, 0, 1 - tl / 0.18); cx.paint()
        # one word caption (a story may switch to a 4 word phrase with the current word in colour from beat
        # PHRASE_FROM on, so the explanation part reads as a sentence: owner 17 Dec 2026, explain it better)
        if b != 6 and b >= PHRASE_FROM and tl < ds[b] + 0.15:
            ci = 0
            for i_, (t0, w) in enumerate(words[b]):
                if tl >= t0:
                    ci = i_
            s0 = (ci // 4) * 4; chunk = words[b][s0:s0 + 4]
            cx.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); cx.set_font_size(58)
            full = " ".join(w for _, w in chunk); tw = cx.text_extents(full)[4]
            xx = 540 - tw / 2
            for i_, (t0, w) in enumerate(chunk):
                ww = cx.text_extents(w + " ")[4]
                text(cx, w, xx + cx.text_extents(w)[4] / 2, 520, 58, HERO if s0 + i_ == ci else OUT, 1.0)
                cx.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); cx.set_font_size(58)
                xx += ww
        elif b != 6:
            cur = None
            for t0, w in words[b]:
                if tl >= t0:
                    cur = (t0, w)
            if cur and tl < ds[b] + 0.15:
                pop = 1 + 0.12 * (1 - E((tl - cur[0]) / 0.12))
                cx.save(); cx.translate(540, 500); cx.scale(pop, pop); cx.translate(-540, -500)
                text(cx, cur[1], 540, 520, 66, OUT, 1.0)
                cx.restore()
        # HOOK HEADLINE (16 Dec 2026: first reel kept only 24% watch time; the payoff must be on screen in frame 1)
        if L.get("hook1") and T < starts[min(2, len(starts) - 1)]:
            ha = 1.0 if b < 1 else 1.0 - E(seg(f, 0.85, 1.0))
            for k, (line, col) in enumerate(((L["hook1"], OUT), (L["hook2"], HERO))):
                cx.select_font_face("Anton", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
                sz = 96
                while sz > 50:
                    cx.set_font_size(sz)
                    if cx.text_extents(line)[4] <= 940:
                        break
                    sz -= 4
                text(cx, line, 540, 290 + k * 108, sz, col, ha, font="Anton", bold=False)
        # owner rule 16 Dec 2026: no save card at the start; ONE save + share box at the END
        if b == 12:
            card(cx, "SAVE + SHARE", L["send"], 1330, E(seg(f, 0.45, 0.58)))
        text(cx, HANDLE[lang], 540, 1880, 24, (0.75, 0.76, 0.8), 0.9, bold=False, shadow=False)
        surf.flush()
        return np.ndarray((H, W, 4), np.uint8, buffer=surf.get_data())

    if still is not None:
        return [draw_at(T).copy() for T in still], starts, ds
    tmp = tempfile.mkdtemp()
    vid = f"{tmp}/v.mp4"
    FF = newsreel.ffmpeg()
    pr = subprocess.Popen([FF, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                           "-pix_fmt", "yuv420p", vid], stdin=subprocess.PIPE)
    for fi in range(int(total * FPS)):
        pr.stdin.write(draw_at(fi / FPS).tobytes())
    pr.stdin.close(); pr.wait()
    import soundfile as sf
    sr = 44100
    mix = np.zeros(int(total * sr) + sr)
    for s0, fpath in zip(starts, fs):
        w = f"{tmp}/a.wav"
        subprocess.run([FF, "-y", "-loglevel", "error", "-i", fpath, "-ar", str(sr), "-ac", "1", w])
        a, _ = sf.read(w, dtype="float32")
        i0 = int(s0 * sr); mix[i0:i0 + len(a)] += a[: len(mix) - i0]
    vp = f"{tmp}/voice.wav"; sf.write(vp, mix[: int(total * sr)] / max(1e-6, np.abs(mix).max()) * 0.95, sr)
    mdir = os.path.join(HERE, "media", "music")
    dark = [x for x in sorted(os.listdir(mdir)) if x.startswith(("m01", "m04", "m05"))]
    trk = os.path.join(mdir, dark[zlib.crc32(story.encode()) % len(dark)])
    subprocess.run([FF, "-y", "-loglevel", "error", "-i", vid, "-i", vp, "-stream_loop", "-1", "-i", trk, "-filter_complex",
                    f"[1:a]aresample=44100,asplit=2[v][sc];[2:a]aresample=44100,volume=0.14,afade=t=out:st={total - 1:.2f}:d=1[m0];"
                    f"[m0][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[m];"
                    f"[v][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{total:.2f}",
                    "-movflags", "+faststart", out], check=True)
    print("REEL", out, round(total, 1), "s, music", os.path.basename(trk))


if __name__ == "__main__":
    render(sys.argv[1], sys.argv[2], sys.argv[3])

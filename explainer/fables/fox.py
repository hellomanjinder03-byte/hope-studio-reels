"""Dark Truth story 7: a fox asks a hen for one feather, then three, then to warm his paws inside, until by winter he
sleeps in her coop and she sleeps in the snow = the foot in the door technique.
python3 fables/fox.py <en|hi> out.mp4        python3 fables/fox.py still <lang> sheet.png T1 T2 ..."""
import math, random
from common import F, C, E, seg, text, outline, rr, OUT, HERO, GREY, run, bubble, cairo

HEN = (0.80, 0.50, 0.33)
HEN_D = (0.55, 0.32, 0.20)
COMB = (0.86, 0.26, 0.24)
LEGC = (0.92, 0.72, 0.32)
FOX = (0.55, 0.56, 0.60)
FOX_D = (0.34, 0.35, 0.39)
SNOW = (0.34, 0.37, 0.44)
WOODC = (0.17, 0.14, 0.12)
WARM = (1.0, 0.78, 0.45)
RED = (0.95, 0.40, 0.40)
GOLD = (1, 0.8, 0.45)

EN = ["One feather. That's how the fox got her house.", "Watch closely.", "He asked for one feather. Just one. She said yes.",
      "Next day, three. Then: let me warm my paws inside.", "Every ask was only a little bigger than the last.",
      "By winter, he slept inside. She slept in the snow.",
      "Psychologists call it foot in the door: a small yes makes a big yes easy.",
      "Each yes makes no harder.", "Think this is about a hen?", "Cover my shift? Just once.",
      "Then every weekend. Now it's your job.", "Same open door. We call it being nice.",
      "Ask: if this was the first ask, would I agree? If not, say no. Save this, send it to a friend."]
HI = ["Bas ek pankh. Aur murgi ka ghar chala gaya.", "Dhyaan se dekho.", "Lomdi ne ek pankh maanga. Bas ek. Murgi ne haan kar di.",
      "Agle din, teen. Phir, panje andar garam karne do.", "Har baar maang pichhli se bas thodi si badi thi.",
      "Sardi tak, lomdi andar. Murgi baahar barf mein.",
      "Psychology mein ise foot in the door kehte hain: chhoti haan se, badi haan aasaan.",
      "Har haan ke baad, na kehna aur mushkil.", "Lagta hai ye murgi ki baat hai?", "Meri shift kar doge? Bas ek baar.",
      "Phir har weekend. Ab wo tumhara hi kaam hai.", "Wahi khula darwaza. Hum ise achha banna kehte hain.",
      "Poocho: pehli baar maangta, to haan kehta? Nahi, to na kaho. Save karo, dost ko bhejo."]
TXT = {
    "en": dict(hook1="ONE FEATHER.", hook2="THEN THE FOX TOOK HER HOUSE.", lid="en", save="SAVE THIS",
               send="SEND IT TO A FRIEND", pre="PSYCHOLOGISTS CALL IT", t1="FOOT IN", t2="THE DOOR",
               one="JUST ONE FEATHER?", paws="JUST MY PAWS?", feathers="FEATHERS",
               steps=["1 FEATHER", "3 FEATHERS", "PAWS IN", "ONE NIGHT", "THE HOUSE"],
               yes="YES", no="NO", why="EACH YES MAKES NO HARDER", shift="COVER MY SHIFT?",
               job="YOUR JOB", nice="I'M JUST BEING NICE", ask1="IF THIS WAS THE FIRST ASK,", ask2="WOULD I AGREE?"),
    "hi": dict(hook1="BAS EK PANKH.", hook2="AUR GHAR CHALA GAYA.", lid="hi", save="SAVE KARO",
               send="DOST KO BHEJO", pre="PSYCHOLOGY MEIN ISE KEHTE HAIN", t1="FOOT IN", t2="THE DOOR",
               one="BAS EK PANKH?", paws="BAS PANJE ANDAR?", feathers="PANKH",
               steps=["1 PANKH", "3 PANKH", "PANJE ANDAR", "EK RAAT", "POORA GHAR"],
               yes="HAAN", no="NA", why="HAR HAAN KE BAAD NA MUSHKIL", shift="MERI SHIFT KAR DOGE?",
               job="TUMHARA KAAM", nice="MAIN BAS ACHHA BAN RAHA HOON", ask1="PEHLI BAAR MAANGTA,",
               ask2="TO KYA HAAN KEHTA?"),
}
CAM = {0: ("pier", 1.5, 640, 1090, 1.3, 620, 1070), 1: ("pier", 1.3, 620, 1070), 2: ("pier", 1.4, 520, 1090),
       3: ("pier", 1.4, 600, 1070), 4: ("pier", 1.05, 540, 1090), 5: ("pier", 1.3, 580, 1070, 1.2, 560, 1070),
       6: ("title", 1, 540, 960), 7: ("stairs", 1.5, 560, 1150), 8: ("pier", 2.3, 420, 1150),
       9: ("stairs", 1.35, 580, 1150), 10: ("stairs", 1.35, 580, 1150, 1.3, 600, 1150),
       11: ("stairs", 1.3, 580, 1120, 1.15, 600, 1120), 12: ("stairs", 1.15, 600, 1120, 1.1, 600, 1110)}

_SKY = F.sky


def sky(c, moon=True, glow=0.0):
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


# ------------------------------------------------------------------ characters
def hen(c, x, y, s=1.0, face=1, a=1.0, T=0.0, walk=0.0, nod=0.0, shiver=0.0, front=0.0, eyes=0.0, fluff=0.0, peck=0.0):
    if a <= 0.01:
        return
    c.new_path(); c.save()
    c.translate(x + math.sin(T * 40) * 2.5 * shiver, y); c.scale(s * face, s)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    bob = abs(math.sin(T * 10)) * 4 * walk
    c.translate(0, -bob)
    for lx, ph in ((-8, 0.0), (10, math.pi)):
        sw = math.sin(T * 10 + ph) * 8 * walk
        c.move_to(lx, -24); c.line_to(lx + sw, -2); c.set_source_rgba(*LEGC, a); c.set_line_width(5); c.stroke()
        c.move_to(lx + sw - 6, -1); c.line_to(lx + sw + 9, -1); c.stroke()
    if front < 0.5:
        for k in range(3):   # tail fan
            c.save(); c.translate(-30, -58); c.rotate(-2.0 + k * 0.32)
            c.scale(1, 0.42); c.arc(22, 0, 22, 0, 2 * math.pi); c.restore()
            c.set_source_rgba(*(HEN_D if k % 2 else HEN), a); c.fill_preserve(); outline(c, 2, a)
        r = 1 + 0.12 * fluff
        c.save(); c.translate(0, -46); c.scale(1.12 * r, 0.82 * r); c.arc(0, 0, 34, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(*HEN, a); c.fill_preserve(); outline(c, 2.8, a)
        c.save(); c.translate(-4, -46); c.rotate(0.15); c.scale(1, 0.55); c.arc(0, 0, 22, 0.2, math.pi + 0.4); c.restore()
        c.set_source_rgba(*HEN_D, a); c.fill_preserve(); outline(c, 2, a)
        c.save(); c.translate(22, -76); c.rotate(nod + 0.9 * peck)
        c.arc(0, 0, 17, 0, 2 * math.pi); c.set_source_rgba(*HEN, a); c.fill_preserve(); outline(c, 2.6, a)
        for k in range(3):
            c.arc(-6 + k * 7, -18 - (k == 1) * 3, 6, 0, 2 * math.pi)
        c.set_source_rgba(*COMB, a); c.fill()
        c.move_to(14, -4); c.line_to(29, 1); c.line_to(14, 6); c.close_path()
        c.set_source_rgba(*LEGC, a); c.fill_preserve(); outline(c, 1.8, a)
        c.save(); c.translate(12, 12); c.scale(0.7, 1); c.arc(0, 0, 5, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(*COMB, a); c.fill()
        er = 3.5 + 3 * eyes
        c.arc(5, -4, er, 0, 2 * math.pi); c.set_source_rgba(0.03, 0.03, 0.04, a); c.fill()
        c.arc(6, -5, er * 0.35, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a); c.fill()
        c.restore()
    else:
        c.save(); c.translate(0, -50); c.scale(1, 0.95); c.arc(0, 0, 36, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(*HEN, a); c.fill_preserve(); outline(c, 2.8, a)
        for sd in (-1, 1):
            c.save(); c.translate(sd * 30, -44); c.rotate(sd * 0.3); c.scale(0.5, 1); c.arc(0, 0, 18, 0, 2 * math.pi); c.restore()
            c.set_source_rgba(*HEN_D, a); c.fill_preserve(); outline(c, 2, a)
        c.arc(0, -92, 20, 0, 2 * math.pi); c.set_source_rgba(*HEN, a); c.fill_preserve(); outline(c, 2.6, a)
        for k in range(3):
            c.arc(-7 + k * 7, -114 - (k == 1) * 3, 6, 0, 2 * math.pi)
        c.set_source_rgba(*COMB, a); c.fill()
        c.move_to(-7, -88); c.line_to(7, -88); c.line_to(0, -76); c.close_path()
        c.set_source_rgba(*LEGC, a); c.fill_preserve(); outline(c, 1.8, a)
        er = 4.5 + 3.5 * eyes
        for sd in (-1, 1):
            c.arc(sd * 9, -96, er, 0, 2 * math.pi); c.set_source_rgba(0.03, 0.03, 0.04, a); c.fill()
            c.arc(sd * 9 + 1, -97, er * 0.35, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a); c.fill()
    c.restore()


def fox(c, x, y, s=1.0, face=1, a=1.0, T=0.0, walk=0.0, paw=0.0, nod=0.0, ph=0.0):
    """grey fox, side view, (x, y) = feet. paw: front paw reaching forward"""
    if a <= 0.01:
        return
    c.new_path(); c.save(); c.translate(x, y); c.scale(s * face, s)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.translate(0, -abs(math.sin(T * 9 + ph)) * 4 * walk)
    # tail
    sw = math.sin(T * 2.5 + ph) * 0.12
    c.save(); c.translate(-52, -58); c.rotate(-0.35 + sw)
    c.move_to(0, -10); c.curve_to(-40, -30, -100, -20, -118, 4); c.curve_to(-96, 22, -40, 22, 0, 10); c.close_path()
    c.set_source_rgba(*FOX, a); c.fill_preserve(); outline(c, 2.6, a)
    c.move_to(-96, -14); c.curve_to(-106, -8, -114, -2, -118, 4); c.curve_to(-110, 12, -100, 15, -92, 14); c.close_path()
    c.set_source_rgba(0.92, 0.92, 0.9, a); c.fill()
    c.restore()

    def leg(lx, phs, reach=0.0):
        sw_ = math.sin(T * 9 + phs + ph) * 12 * walk
        kx, ky = lx + sw_ * 0.5 + 30 * reach, -26 - 22 * reach
        fx, fy = lx + sw_ + 56 * reach, -2 - 40 * reach
        for pas in (0, 1):
            c.move_to(lx, -50); c.line_to(kx, ky); c.line_to(fx, fy)
            c.set_source_rgba(*(OUT if pas == 0 else FOX_D), a); c.set_line_width(12 if pas == 0 else 7); c.stroke()
    leg(-34, math.pi); leg(36, 0)
    c.save(); c.translate(0, -62); c.scale(1, 0.48); c.arc(0, 0, 60, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(*FOX, a); c.fill_preserve(); outline(c, 2.8, a)
    leg(-22, 0); leg(48, math.pi, paw)
    # head
    c.save(); c.translate(58, -86); c.rotate(nod)
    c.move_to(-22, -8); c.line_to(-14, -46); c.line_to(2, -16); c.close_path()
    c.set_source_rgba(*FOX_D, a); c.fill_preserve(); outline(c, 2.2, a)
    c.move_to(-4, -12); c.line_to(8, -44); c.line_to(16, -10); c.close_path()
    c.set_source_rgba(*FOX, a); c.fill_preserve(); outline(c, 2.2, a)
    c.move_to(-26, 4); c.curve_to(-24, -20, 10, -22, 22, -6); c.line_to(52, 6); c.curve_to(30, 18, -10, 24, -26, 4)
    c.close_path(); c.set_source_rgba(*FOX, a); c.fill_preserve(); outline(c, 2.6, a)
    c.move_to(-14, 10); c.curve_to(8, 18, 30, 14, 52, 6); c.curve_to(30, 22, 0, 26, -14, 10); c.close_path()
    c.set_source_rgba(0.92, 0.92, 0.9, a); c.fill()
    c.arc(52, 5, 5, 0, 2 * math.pi); c.set_source_rgba(0.05, 0.05, 0.06, a); c.fill()
    c.save(); c.translate(8, -4); c.scale(1, 0.55); c.arc(0, 0, 5, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(*GOLD, a); c.fill_preserve(); c.set_source_rgba(0.02, 0.02, 0.03, a); c.set_line_width(1.5); c.stroke()
    c.restore()
    c.restore()


def fox_sleeping(c, x, y, s=1.0, a=1.0, T=0.0):
    c.new_path(); c.save(); c.translate(x, y); c.scale(s, s * (1 + 0.03 * math.sin(T * 2)))
    c.save(); c.scale(1, 0.6); c.arc(0, -40, 60, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(*FOX, a); c.fill_preserve(); outline(c, 2.4, a)
    c.move_to(-60, -20); c.curve_to(-40, 10, 40, 10, 66, -14); c.set_source_rgba(0.92, 0.92, 0.9, a); c.set_line_width(12); c.stroke()
    c.arc(40, -40, 22, 0, 2 * math.pi); c.set_source_rgba(*FOX, a); c.fill_preserve(); outline(c, 2.2, a)
    c.move_to(30, -42); c.line_to(42, -40); c.set_source_rgba(0.05, 0.05, 0.06, a); c.set_line_width(2.5); c.stroke()
    c.restore()


def feather(c, x, y, s=1.0, rot=0.0, a=1.0):
    if a <= 0.01:
        return
    c.new_path(); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.move_to(0, -22); c.curve_to(12, -12, 10, 12, 0, 22); c.curve_to(-10, 12, -12, -12, 0, -22); c.close_path()
    c.set_source_rgba(*HEN, a); c.fill_preserve(); outline(c, 1.8, a)
    c.move_to(0, -18); c.line_to(0, 28); outline(c, 1.6, a)
    c.restore()


def flight(c, f, t0, t1, x0, y0, x1, y1, i=0):
    q = seg(f, t0, t1)
    if q <= 0 or q >= 1:
        return
    k = E(q)
    feather(c, C.lerp(x0, x1, k) + math.sin(q * 9 + i) * 14, C.lerp(y0, y1, k) - 70 * math.sin(math.pi * q),
            0.9, math.sin(q * 7 + i) * 0.8, 1.0)


# ------------------------------------------------------------------ the snowy yard
GR = 1250
PLAT = 1100


def step_top(k):
    return 438 + 36 * k, GR - 30 * (k + 1)


def snowfall(c, T, a, seed=4):
    if a <= 0.01:
        return
    rnd = random.Random(seed)
    for i in range(90):
        x0, sp, ph, r = rnd.random() * 1600 - 300, 40 + rnd.random() * 50, rnd.random() * 10, 1.6 + rnd.random() * 2.6
        y = 600 + ((T * sp + ph * 160) % 760)
        c.arc(x0 + math.sin(T + ph) * 20, y, r, 0, 2 * math.pi); c.set_source_rgba(0.9, 0.93, 1.0, 0.55 * a); c.fill()


def yard(c, snow, T, dy=0):
    c.new_path()
    g = cairo.LinearGradient(0, GR + dy, 0, GR + dy + 500)
    col = tuple(C.lerp(v0, v1, snow) for v0, v1 in zip((0.10, 0.10, 0.09), SNOW))
    g.add_color_stop_rgb(0, *col); g.add_color_stop_rgb(1, *(v * 0.5 for v in col))
    c.set_source(g); c.rectangle(-2000, GR + dy, 5000, 2000); c.fill()
    c.move_to(-2000, GR + dy); c.line_to(3000, GR + dy); outline(c, 2.5, 0.7)
    for x, h in ((-150, 90), (60, 70), (1080, 80)):   # fence posts far away
        c.rectangle(x, GR + dy - h, 16, h); c.set_source_rgb(0.12, 0.11, 0.1); c.fill_preserve(); outline(c, 1.6, 0.4)
    c.move_to(-300, GR + dy - 60); c.line_to(1300, GR + dy - 60); outline(c, 2, 0.3)


def coop(c, lit, snow, T, dy=0, door=1.0, sleeper=0.0, steps=True):
    c.new_path(); c.save(); c.translate(0, dy)
    for sx in (630, 925):   # stilts
        c.rectangle(sx - 8, PLAT, 16, GR - PLAT); c.set_source_rgb(*WOODC); c.fill_preserve(); outline(c, 2, 0.7)
    c.rectangle(600, PLAT, 350, 14); c.set_source_rgb(0.2, 0.16, 0.13); c.fill_preserve(); outline(c, 2.4)
    if steps:
        for k in range(5):
            x, y = step_top(k)
            c.rectangle(x - 18, y, 36, GR - y); c.set_source_rgb(0.18, 0.15, 0.12); c.fill_preserve(); outline(c, 2, 0.8)
    c.rectangle(660, 900, 280, PLAT - 900); c.set_source_rgb(0.15, 0.125, 0.11); c.fill_preserve(); outline(c, 2.8)
    for k in range(1, 5):
        c.move_to(660, 900 + k * 40); c.line_to(940, 900 + k * 40); c.set_source_rgba(0, 0, 0, 0.35); c.set_line_width(2); c.stroke()
    c.move_to(640, 905); c.line_to(800, 800); c.line_to(960, 905); c.close_path()
    c.set_source_rgb(0.22, 0.12, 0.10); c.fill_preserve(); outline(c, 2.8)
    if snow > 0:
        c.move_to(636, 908); c.line_to(800, 798); c.line_to(964, 908); c.line_to(952, 900); c.line_to(800, 812); c.line_to(648, 900)
        c.close_path(); c.set_source_rgba(0.9, 0.93, 1.0, 0.85 * snow); c.fill()
    # door (dark opening), warm when lit
    c.rectangle(684, 1000, 70, 100)
    if lit > 0:
        g = cairo.LinearGradient(0, 1000, 0, 1100)
        g.add_color_stop_rgba(0, *WARM, 0.25 + 0.5 * lit); g.add_color_stop_rgba(1, *WARM, 0.15 + 0.35 * lit)
        c.set_source(g)
    else:
        c.set_source_rgb(0.03, 0.03, 0.035)
    c.fill_preserve(); outline(c, 2.4)
    if door < 1:   # closing door leaf
        c.rectangle(684, 1000, 70 * (1 - door), 100); c.set_source_rgb(0.24, 0.19, 0.15); c.fill_preserve(); outline(c, 2)
    # window
    c.rectangle(820, 945, 84, 64)
    if lit > 0:
        g = cairo.RadialGradient(862, 977, 4, 862, 977, 160)
        g.add_color_stop_rgba(0, *WARM, 0.35 * lit); g.add_color_stop_rgba(1, *WARM, 0)
        c.save(); c.set_source(g); c.arc(862, 977, 160, 0, 2 * math.pi); c.fill(); c.restore()
        c.rectangle(820, 945, 84, 64); c.set_source_rgba(*WARM, 0.25 + 0.6 * lit)
    else:
        c.set_source_rgb(0.04, 0.045, 0.055)
    c.fill_preserve(); outline(c, 2.4)
    if sleeper > 0:
        c.save(); c.rectangle(820, 945, 84, 64); c.clip()
        fox_sleeping(c, 860, 1012, 0.62, sleeper, T); c.restore()
        for k in range(3):   # Zzz
            q = (T * 0.5 + k / 3) % 1.0
            text(c, "z", 910 + 26 * q + k * 4, 940 - 70 * q, 22 + 10 * q, OUT, sleeper * (1 - q) * 0.9, shadow=False)
    c.move_to(862, 945); c.line_to(862, 1009); c.move_to(820, 977); c.line_to(904, 977); outline(c, 2)
    c.restore()


def counter(c, n, x, y, a, Lx):
    if a > 0.01:
        feather(c, x - 98, y - 20, 1.2, 0.5, a)
        text(c, f"{Lx['feathers']}: {n}", x + 10, y, 40, OUT, a, font="Anton", bold=False)


def ask_steps(c, f, T, Lx, a):
    """the side on staircase of asks: every block only a little taller than the last"""
    if a <= 0.01:
        return
    c.new_path(); c.set_source_rgba(0.02, 0.025, 0.035, 0.72 * a); c.rectangle(-2000, -2000, 5000, 5000); c.fill()
    xs = [190, 365, 540, 715, 890]
    hs = [60, 95, 130, 165, 200]
    for k, (x, h) in enumerate(zip(xs, hs)):
        q = E(seg(f, 0.05 + k * 0.12, 0.15 + k * 0.12))
        if q <= 0:
            continue
        top = GR - h * q
        col = HERO if k == 4 else (0.16, 0.17, 0.2)
        c.new_path(); rr(c, x - 78, top, 156, GR - top, 8); c.set_source_rgba(*col, a); c.fill_preserve(); outline(c, 2.4, a)
        lab = Lx["steps"][k]
        c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(26)
        lines_ = [lab] if (c.text_extents(lab)[4] < 146 or " " not in lab) else lab.split(" ", 1)
        fs = 26
        while fs > 16:
            c.set_font_size(fs)
            if max(c.text_extents(l_)[4] for l_ in lines_) < 146:
                break
            fs -= 1
        for j_, l_ in enumerate(lines_):
            text(c, l_, x, top + 36 + j_ * (fs + 6), fs, OUT if k == 4 else HERO, a * q, shadow=False)
        if k > 0 and q > 0.9:   # dashed line from the last top: only a little higher
            pt = GR - hs[k - 1]
            c.new_path(); c.set_dash([8, 8]); c.move_to(xs[k - 1] + 78, pt); c.line_to(x - 78, pt); outline(c, 2.4, 0.7 * a); c.set_dash([])
            c.move_to(x - 90, pt - 4); c.line_to(x - 90, top + 6); c.set_source_rgba(*GOLD, a); c.set_line_width(4); c.stroke()
    # the fox hops from top to top
    k = min(4, int(max(0.0, f - 0.05) / 0.12))
    fr = seg((f - 0.05) % 0.12 / 0.12, 0.6, 1.0) if k < 4 else 0
    k0 = k
    x0, y0 = xs[k0], GR - hs[k0]
    if k0 < 4 and fr > 0:
        x1, y1 = xs[k0 + 1], GR - hs[k0 + 1]
        q = E(fr); xx = C.lerp(x0, x1, q); yy = C.lerp(y0, y1, q) - 60 * math.sin(math.pi * q)
    else:
        xx, yy = x0, y0
    if f > 0.08:
        fox(c, xx, yy, 0.62, 1, a, T, walk=0.0 if fr == 0 else 0.5)


def draw_animal(c, b, f, T, D):
    Lx = L()
    c.new_path()
    snow = 1.0 if b in (0, 5, 8) else 0.0
    if b == 1:
        snow = 1 - E(seg(f, 0.2, 0.85))
    if b == 5:
        snow = E(seg(f, 0.0, 0.3))
    yard(c, snow, T)
    lit, sleeper, door = 0.0, 0.0, 1.0
    if b == 0 or b == 8:
        lit, sleeper = 1.0, 1.0
    elif b == 1:
        lit = sleeper = 1 - E(seg(f, 0.2, 0.7))
    elif b == 5:
        lit = E(seg(f, 0.35, 0.55)); sleeper = E(seg(f, 0.5, 0.65))
    coop(c, lit, snow, T, 0, door, sleeper)
    if b == 0:
        hen(c, 420, GR, 0.9, 1, 1.0, T, shiver=1.0, fluff=1.0, eyes=0.3)
        flight(c, f, 0.1, 0.75, 520, 820, 450, 1180)
        if f >= 0.75:
            feather(c, 470, GR - 6, 0.9, 1.4, 1.0)
    elif b == 1:
        hen(c, C.lerp(420, 640, E(seg(f, 0.25, 0.85))), C.lerp(GR, PLAT, E(seg(f, 0.25, 0.85))), 0.9, 1, 1.0, T, walk=0.6 if 0.25 < f < 0.85 else 0)
        for k in range(2):
            ax = 470 + k * 52
            a_ = 0.85 * (0.6 + 0.4 * math.sin(T * 8)) * seg(f, 0.05, 0.15) * (1 - seg(f, 0.85, 1))
            c.new_path(); c.move_to(ax + 40, 840); c.line_to(ax, 870); c.line_to(ax + 40, 900); c.close_path()
            c.set_source_rgba(1, 1, 1, a_); c.fill()
    elif b == 2:
        nod = 0.35 * math.sin(math.pi * seg(f, 0.55, 0.7) * 2) if 0.55 < f < 0.75 else 0.0
        hen(c, 640, PLAT, 0.9, -1, 1.0, T, nod=nod, peck=E(seg(f, 0.72, 0.8)) * (1 - E(seg(f, 0.8, 0.88))) * 0.0)
        fx_ = C.lerp(80, 360, E(seg(f, 0.0, 0.28)))
        fox(c, fx_, GR, 0.8, 1, 1.0, T, walk=1.0 if f < 0.28 else 0.0, nod=-0.25 if f > 0.3 else 0.0)
        bubble(c, Lx["one"], 380, 1000, E(seg(f, 0.28, 0.4)) * (1 - E(seg(f, 0.62, 0.7))), 28, GOLD, False, (400, 1150))
        flight(c, f, 0.72, 0.95, 640, 1050, 410, 1170)
        counter(c, 1, 560, 880, E(seg(f, 0.9, 0.98)), Lx)
    elif b == 3:
        hx = 640 if f < 0.4 else C.lerp(640, 840, E(seg(f, 0.4, 0.55)))
        hen(c, hx, PLAT, 0.9, -1 if f < 0.42 else 1, 1.0, T, walk=1.0 if 0.4 < f < 0.55 else 0.0)
        for i in range(3):
            flight(c, f, 0.04 + i * 0.08, 0.24 + i * 0.08, 640, 1050, 380, 1170, i)
        n = 1 + sum(1 for i in range(3) if f > 0.24 + i * 0.08)
        counter(c, n, 560, 880, 1.0 - E(seg(f, 0.4, 0.48)), Lx)
        if f < 0.42:
            fox(c, 360, GR, 0.8, 1, 1.0, T)
        else:
            pts = [(360, GR)] + [step_top(i) for i in range(5)] + [(640, PLAT), (690, PLAT)]
            q = E(seg(f, 0.42, 0.74)) * (len(pts) - 1)
            i0 = min(len(pts) - 2, int(q)); fr = q - i0
            xx = C.lerp(pts[i0][0], pts[i0 + 1][0], fr); yy = C.lerp(pts[i0][1], pts[i0 + 1][1], fr) - 14 * math.sin(math.pi * fr) * (i0 < 5)
            paw = E(seg(f, 0.74, 0.84))
            fox(c, xx, yy, 0.8, 1, 1.0, T, walk=1.0 if 0.42 < f < 0.74 else 0.0, paw=paw)
            bubble(c, Lx["paws"], 560, 960, E(seg(f, 0.6, 0.7)), 28, GOLD, False, (640, 1030))
    elif b == 4:
        hen(c, 840, PLAT, 0.9, -1, 1.0, T)
        fox(c, 690, PLAT, 0.8, 1, 1.0, T, paw=1.0)
        ask_steps(c, f, T, Lx, E(seg(f, 0.0, 0.08)))
    elif b == 5:
        if f < 0.4:
            fox(c, C.lerp(690, 760, E(seg(f, 0.05, 0.35))), PLAT, 0.8, 1, 1 - E(seg(f, 0.25, 0.4)), T, walk=1.0)
        q = E(seg(f, 0.4, 0.85))
        if q <= 0:
            hen(c, 840, PLAT, 0.9, -1, 1.0, T)
        else:
            k = 5.2 * q
            if k < 1:
                xx, yy = C.lerp(840, 600, E(k)), PLAT
            else:
                kk = 5 - (k - 1) * 5 / 4.2
                i0 = max(0, min(4, int(kk)))
                xx, yy = step_top(i0)
                if q >= 1:
                    xx, yy = 430, GR
            hen(c, xx if q < 1 else C.lerp(430, 420, 1), yy, 0.9, -1 if q < 1 else 1, 1.0, T, walk=1.0 if q < 1 else 0,
                shiver=E(seg(f, 0.85, 0.95)), fluff=E(seg(f, 0.85, 0.95)))
    elif b == 8:
        hen(c, 420, GR, 1.3, 1, 1.0, T, shiver=0.5, fluff=1.0, front=1.0 if f > 0.12 else 0.0, eyes=E(seg(f, 0.15, 0.5)))
    snowfall(c, T, snow)


# ------------------------------------------------------------------ the human allegory
FL = 1300
BW, BH = 130, 52


def person(c, x, y, col, pose, face=1, a=1.0, glow=0.0, s=0.8):
    c.new_path()
    C.draw_fig(c, C.Fig(x, y, s, col, face, alpha=a), pose, glow=glow)


def yes_block(c, x, row, label, a, dy=0.0):
    if a <= 0.01:
        return
    y = FL - (row + 1) * BH + dy
    c.new_path(); rr(c, x - BW / 2, y, BW, BH - 4, 8); c.set_source_rgba(0.16, 0.17, 0.2, a); c.fill_preserve(); outline(c, 2.4, a)
    text(c, label, x, y + BH / 2 + 9, 26, HERO, a, shadow=False)


def calendar(c, filled, a=1.0):
    x0, y0, cw, ch = 640, 960, 34, 28
    c.new_path(); rr(c, x0 - 14, y0 - 44, 7 * cw + 28, 4 * ch + 60, 8); c.set_source_rgba(0.85, 0.85, 0.82, a); c.fill_preserve(); outline(c, 2.4, a)
    c.rectangle(x0 - 14, y0 - 44, 7 * cw + 28, 30); c.set_source_rgba(*RED, a); c.fill()
    for r in range(4):
        for k in range(7):
            x, y = x0 + k * cw, y0 + r * ch
            c.rectangle(x + 2, y + 2, cw - 4, ch - 4)
            idx = r * 2 + (k - 5) if k >= 5 else -1
            on = idx >= 0 and idx < len(filled) and filled[idx] > 0
            c.set_source_rgba(*(HERO if on else (0.7, 0.7, 0.68)), (filled[idx] if on else 1.0) * a); c.fill()
    return x0 + 3.5 * cw, y0 + 2 * ch


def draw_human(c, b, f, T, D, Lx):
    c.new_path()
    yd = 1.0 if b == 12 else (E(seg(f, 0.05, 0.5)) if b == 11 else 0.0)
    if yd < 1:
        c.set_source_rgba(0.05, 0.055, 0.065, 1 - yd); c.rectangle(-2000, FL, 5000, 2000); c.fill()
        c.move_to(-2000, FL); c.line_to(3000, FL); outline(c, 2.5, 0.6 * (1 - yd))
    if yd > 0:
        c.save(); c.push_group()
        yard(c, 1.0, T, dy=FL - GR)
        coop(c, 1.0, 1.0, T, dy=FL - GR, sleeper=1.0 if b == 11 else 1 - E(seg(f, 0.3, 0.45)))
        c.pop_group_to_source(); c.paint_with_alpha(yd); c.restore()
    if b == 7:
        person(c, 760, FL, GREY, C.POSES["reach"], -1)
        for i in range(3):
            q = seg(f, 0.05 + i * 0.12, 0.15 + i * 0.12)
            dy = -260 * (1 - E(q))
            yes_block(c, 560, i, Lx["yes"], 1.0 if q > 0 else 0.0, dy)
        person(c, 400, FL, HERO, C.POSES["sad"] if f > 0.4 else C.POSES["stand"], 1)
        n = sum(1 for i in range(3) if f > 0.15 + i * 0.12)
        sz = 44 - 7 * n
        bubble(c, Lx["no"], 400, 1020, 1.0 - 0.15 * n, sz, RED, False, (410, FL - 190))
        k = E(seg(f, 0.55, 0.68))
        c.new_path(); rr(c, 250, 866, 620, 86, 20); c.set_source_rgba(0.05, 0.055, 0.065, 0.92 * k); c.fill_preserve(); outline(c, 2.5, k)
        fs = 34
        c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
        while fs > 20:
            c.set_font_size(fs)
            if c.text_extents(Lx["why"])[4] < 580:
                break
            fs -= 1
        text(c, Lx["why"], 560, 922 - (34 - fs) * 0.35, fs, OUT, k, shadow=False)
    if b in (9, 10):
        if b == 9:
            filled = [E(seg(f, 0.62, 0.72))]
        else:
            filled = [1.0] + [E(seg(f, 0.04 + 0.07 * i, 0.1 + 0.07 * i)) for i in range(7)]
        cx_, cy_ = calendar(c, filled)
        if b == 9:
            person(c, 300, FL, HERO, C.POSES["stand"], 1)
            person(c, 440, FL, GREY, C.POSES["point"] if f < 0.55 else C.POSES["stand"], -1)
            bubble(c, Lx["shift"], 400, 1000, E(seg(f, 0.05, 0.15)), 28, GOLD, False, (430, FL - 190))
            if 0.5 < f < 0.75:   # a small nod
                c.new_path(); c.move_to(470, 1080); c.line_to(470, 1080)
        else:
            q = E(seg(f, 0.3, 0.8))
            person(c, C.lerp(440, 1180, q), FL, GREY, C.walk_pose(T * 1.6) if 0.3 < f < 0.8 else C.POSES["stand"], 1)
            person(c, 300, FL, HERO, C.POSES["sad"] if f > 0.4 else C.POSES["stand"], 1)
            k = E(seg(f, 0.68, 0.78))
            if k > 0:
                c.save(); c.translate(cx_, cy_); c.rotate(-0.12); s_ = 1 + 0.3 * (1 - k); c.scale(s_, s_)
                c.select_font_face("Anton", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(44)
                w = c.text_extents(Lx["job"])[4] + 36
                c.new_path(); rr(c, -w / 2, -40, w, 76, 10); c.set_source_rgba(0.05, 0.055, 0.065, 0.92 * k); c.fill_preserve()
                c.set_source_rgba(*RED, k); c.set_line_width(5); c.stroke()
                text(c, Lx["job"], 0, 16, 44, RED, k, font="Anton", bold=False, shadow=False)
                c.restore()
    if b == 11:
        hen(c, 330, FL, 0.75, 1, yd, T, shiver=1.0, fluff=1.0)
        p = dict(C.POSES["sad"])
        person(c, 430 + math.sin(T * 40) * 2, FL, HERO, p, 1)
        bubble(c, Lx["nice"], 530, 1000, E(seg(f, 0.45, 0.58)), 26, GOLD, False, (440, FL - 190))
    if b == 12:
        kq = E(seg(f, 0.02, 0.1)) * (1 - E(seg(f, 0.4, 0.48)))
        # the asker comes back out and waits below; this time the answer is no
        q = E(seg(f, 0.3, 0.5))
        person(c, C.lerp(720, 330, q), FL if q > 0.6 else C.lerp(PLAT + 50, FL, q / 0.6), GREY,
               C.walk_pose(T * 1.6) if 0.3 < f < 0.5 else C.POSES["reach"], -1, E(seg(f, 0.28, 0.33)))
        hen(c, 560, FL, 0.75, 1, 1.0, T, shiver=1 - E(seg(f, 0.6, 0.8)))
        if f < 0.45:
            hx, hy, pose, face = 450, FL, C.POSES["sad"], 1
        elif f < 0.7:
            k = 5 * E(seg(f, 0.45, 0.7))
            i0 = min(4, int(k)); x_, y_ = step_top(i0)
            hx, hy, pose, face = x_, y_ + FL - GR, C.walk_pose(T * 1.6), 1
        else:
            hx, hy, pose, face = 700, PLAT + FL - GR, C.POSES["push"], -1
        glow = E(seg(f, 0.72, 0.85)) * 0.35
        person(c, hx, hy, HERO, pose, face, 1.0, glow)
        if f > 0.72:
            bubble(c, Lx["no"] + ".", 580, 930, E(seg(f, 0.72, 0.8)), 36, HERO, False, (690, PLAT + FL - GR - 190))
        if kq > 0:
            c.new_path(); rr(c, 220, 850, 760, 180, 24); c.set_source_rgba(0.05, 0.055, 0.065, 0.95 * kq); c.fill_preserve(); outline(c, 3, kq)
            text(c, Lx["ask1"], 600, 925, 42, OUT, kq, shadow=False)
            text(c, Lx["ask2"], 600, 990, 50, HERO, kq, shadow=False)
    if yd > 0:
        snowfall(c, T, yd)


def emblem(c, a):
    hen(c, 540, 1660, 1.8, 1, a / 0.18 * 0.22)


import fable as _fable
_fable.PHRASE_FROM = 6
_fable.GAP = 0.18

if __name__ == "__main__":
    run("fox", EN, HI, TXT, CAM, draw_animal, draw_human, emblem)

"""Dark Truth story 3: the lamb in the river and the watching flock = the bystander effect.
python3 fables/sheep.py <en|hi> out.mp4        python3 fables/sheep.py still <lang> sheet.png T1 T2 ..."""
import math
from common import F, C, E, seg, text, outline, rr, OUT, HERO, GREY, run, bubble, phone, hand_pos, cairo

WOOL = (0.80, 0.80, 0.77)
WOOL_D = (0.62, 0.62, 0.60)
FACE = (0.13, 0.12, 0.13)
WATER = (0.05, 0.09, 0.13)

EN = ["A lamb fell into the river. Fifty sheep stood on the bank and watched.",
      "Save this. You will understand why at the end.",
      "Every sheep saw her. Every sheep heard her cry.",
      "Each one looked at the others, and thought, somebody else will help.",
      "So nobody moved. Fifty sheep, and not one step.",
      "Alone, any one of them would have run to help. Together, none of them did.",
      "Psychologists have a name for this. The bystander effect.",
      "The more people who see a problem, the less each one feels it is theirs to fix.",
      "You think I am talking about sheep.",
      "Someone in the group chat asks for help. Twenty people read it. Nobody replies.",
      "Everyone thinks, someone closer will answer. Someone better.",
      "Look closer. It is the same river bank. We are the flock, just holding phones.",
      "Do not wait for somebody else. Be the one who moves. Send this to the friend who always shows up."]
HI = ["Ek memna nadi mein gir gaya. Kinaare par pachaas bhedein khadi dekhti rahin.",
      "Ise save kar lo. Aakhir mein samajh aayega kyun.",
      "Har bhed ne use dekha. Har bhed ne uski pukaar suni.",
      "Har ek ne baaki sab ki taraf dekha, aur socha, koi aur madad kar dega.",
      "To koi nahi hila. Pachaas bhedein, aur ek bhi kadam nahi.",
      "Akeli hoti, to koi bhi bhed bachaane daud padti. Saath mein, kisi ne kuch nahi kiya.",
      "Psychology mein ise kehte hain, bystander effect.",
      "Jitne zyada log ek problem dekhte hain, utna hi kam har ek ko lagta hai ki ye uski zimmedaari hai.",
      "Tumhe lag raha hai main bhedon ki baat kar raha hoon.",
      "Group chat mein koi madad maangta hai. Bees log padhte hain. Koi reply nahi karta.",
      "Sab sochte hain, koi kareeb waala jawab de dega. Koi behtar.",
      "Dhyaan se dekho. Ye wahi nadi ka kinaara hai. Hum wahi jhund hain, bas haath mein phone hai.",
      "Kisi aur ka intezaar mat karo. Wo bano jo pehla kadam uthata hai. Ye us dost ko bhejo jo hamesha saath khada hota hai."]
TXT = {
    "en": dict(hook1="50 SHEEP WATCHED.", hook2="NOT ONE HELPED.", lid="en", save="SAVE THIS", send="SEND IT TO A FRIEND", pre="PSYCHOLOGISTS CALL IT", t1="BYSTANDER",
               t2="EFFECT", end1="SEND THIS TO THE FRIEND", end2="WHO ALWAYS SHOWS UP", els="SOMEONE ELSE WILL HELP",
               zero="50 SHEEP. 0 STEPS.", feel="EACH ONE FEELS RESPONSIBLE", gc="GROUP CHAT",
               msg="Can anyone help me today?", seen="Seen by", rep="0 replies", closer="SOMEONE CLOSER WILL",
               better="SOMEONE BETTER WILL", help="HELP?", prob="PROBLEM"),
    "hi": dict(hook1="50 BHEDEIN DEKHTI RAHIN.", hook2="EK NE BHI MADAD NAHI KI.", lid="hi", save="SAVE KARO", send="DOST KO BHEJO", pre="PSYCHOLOGY MEIN ISE KEHTE HAIN", t1="BYSTANDER",
               t2="EFFECT", end1="US DOST KO BHEJO JO", end2="HAMESHA SAATH KHADA HOTA HAI", els="KOI AUR MADAD KAR DEGA",
               zero="50 BHEDEIN. 0 KADAM.", feel="HAR EK KI ZIMMEDAARI", gc="GROUP CHAT",
               msg="Koi aaj meri madad kar sakta hai?", seen="Seen by", rep="0 replies", closer="KOI KAREEB WAALA",
               better="KOI BEHTAR", help="MADAD?", prob="PROBLEM"),
}
CAM = {0: ("pier", 1.9, 620, 1210, 1.25, 560, 1130), 1: ("pier", 1.8, 610, 1200), 2: ("pier", 1.35, 560, 1150),
       3: ("pier", 1.35, 560, 1080), 4: ("pier", 1.15, 560, 1120), 5: ("pier", 1.4, 580, 1150),
       6: ("title", 1, 540, 960), 7: ("stairs", 1.4, 540, 1180), 8: ("pier", 2.6, 500, 1080),
       9: ("stairs", 1.4, 540, 1180), 10: ("stairs", 1.4, 540, 1180), 11: ("stairs", 1.4, 540, 1180, 1.2, 540, 1440),
       12: ("stairs", 1.2, 540, 1440, 1.25, 600, 1460)}


def L():
    return TXT[F.LID[0]]


# ------------------------------------------------------------------ sheep
def sheep(c, x, y, s=1.0, face=1, hd=1.0, down=0.0, eyes=0.0, a=1.0, run=0.0, T=0.0):
    """side view, (x, y) = feet. hd: head 1 forward .. 0 facing you .. -1 looking back. down: head lowered"""
    if a <= 0.01:
        return
    c.save(); c.translate(x, y); c.scale(s * face, s)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i, lx in enumerate((-32, -16, 18, 34)):
        sw = math.sin(T * 14 + i * 1.6) * 10 * run
        for pas in (0, 1):
            c.move_to(lx, -40); c.line_to(lx + sw, 0)
            c.set_source_rgba(*((OUT) if pas == 0 else FACE), a); c.set_line_width(10 if pas == 0 else 6); c.stroke()
    # wool: a ring of puffs
    pts = [(math.cos(t) * 52, -62 + math.sin(t) * 30) for t in [k * math.pi / 5 for k in range(10)]]
    for pas in (0, 1):
        for px, py in pts:
            c.arc(px, py, 21 + (pas == 0) * 2.5, 0, 2 * math.pi)
            if pas == 0:
                c.set_source_rgba(*OUT, a); c.fill()
            else:
                c.set_source_rgba(*WOOL, a); c.fill()
    c.save(); c.translate(0, -62); c.scale(1, 0.62); c.arc(0, 0, 54, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(*WOOL, a); c.fill()
    for px, py in pts[1:4]:
        c.arc(px * 0.6, py * 0.6 - 25, 9, 0.5, 2.6); c.set_source_rgba(*WOOL_D, a); c.set_line_width(2.5); c.stroke()
    # head
    hx = 52 * hd
    hy = -84 + 34 * down
    wid = 0.65 + 0.35 * abs(hd)
    c.save(); c.translate(hx, hy); c.rotate(0.5 * hd + 0.4 * down * (1 if hd >= 0 else -1))
    c.save(); c.scale(wid, 1.0)
    c.arc(0, 0, 0, 0, 0)
    c.restore()
    c.save(); c.scale(1.0 * wid + 0.15, 0.78); c.arc(0, 0, 26, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(*FACE, a); c.fill_preserve(); outline(c, 2.6, a)
    # ears
    for sd in (-1, 1):
        if abs(hd) > 0.4 and sd * hd > 0:
            continue
        c.save(); c.translate(-8 * (1 if hd >= 0 else -1) + sd * 18 * (1 - abs(hd)), -14); c.rotate(sd * 0.9 - 0.6 * hd)
        c.scale(1, 0.45); c.arc(0, -12, 13, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(*FACE, a); c.fill_preserve(); outline(c, 2, a)
    # eyes
    er = 4.5 + 4 * eyes
    for sd in ((-1, 1) if abs(hd) < 0.4 else (1,)):
        ex = (6 * (1 if hd >= 0 else -1) if abs(hd) >= 0.4 else sd * 10)
        c.arc(ex, -4, er, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a); c.fill()
        c.arc(ex + 1.5 * (1 if hd >= 0 else -1), -3 + 2 * down, er * 0.5, 0, 2 * math.pi); c.set_source_rgba(0.02, 0.02, 0.03, a); c.fill()
    c.restore()
    c.restore()


BANK, WS = 1150, 1262        # bank top (sheep feet), water surface
BACK = [(-560 + i * 125, 1118, 0.5, 1 if i % 3 else -1) for i in range(18)]
FRONT = [(-480 + i * 140, BANK, 0.66, 1 if i % 4 != 1 else -1) for i in range(16)]
HOME = 7                       # FRONT[7] is the sheep at the centre (x 500)


def bank(c):
    c.set_source_rgb(0.07, 0.085, 0.07); c.rectangle(-2000, BANK - 30, 5000, WS - BANK + 30); c.fill()
    c.move_to(-2000, BANK - 30); c.line_to(3000, BANK - 30); outline(c, 2.5, 0.55)
    for i in range(70):  # grass tufts
        x = -1500 + i * 60 + (i * 37) % 23
        c.move_to(x, BANK - 30); c.line_to(x - 6, BANK - 44); c.move_to(x, BANK - 30); c.line_to(x + 5, BANK - 46)
        c.set_source_rgba(0.45, 0.6, 0.45, 0.5); c.set_line_width(2); c.stroke()
    c.set_source_rgb(0.16, 0.12, 0.09); c.rectangle(-2000, BANK + 20, 5000, WS - BANK - 20); c.fill()
    c.move_to(-2000, BANK + 20); c.line_to(3000, BANK + 20); outline(c, 2.5, 0.7)


def water(c, top=WS, a=1.0, T=0.0, front=False):
    c.set_source_rgba(*WATER, (0.82 if front else 1.0) * a); c.rectangle(-2000, top, 5000, 2000); c.fill()
    for i in range(16):
        y = top + 14 + i * 40
        off = (T * 40 * (1 + i % 3) + i * 97) % 260
        c.set_dash([90, 170], -off); c.move_to(-1500, y); c.line_to(2600, y)
        c.set_source_rgba(0.55, 0.7, 0.85, (0.16 if i == 0 else 0.07) * a); c.set_line_width(3); c.stroke()
    c.set_dash([])
    c.move_to(-2000, top); c.line_to(3000, top); outline(c, 2.5, 0.6 * a)


def lamb_pos(b, f, T):
    if b == 0:
        q = E(seg(f, 0.04, 0.3))
        return C.lerp(620, 600, q), C.lerp(BANK, WS + 32, q) - 90 * math.sin(math.pi * q), q
    x = 600
    if b == 4:
        x = 600 + 60 * E(f)
    elif b >= 5:
        x = 660
    return x, WS + 32 + math.sin(T * 3) * 6, 1.0


def splash(c, x, y, k):
    if k <= 0 or k >= 1:
        return
    for i in range(3):
        r = 30 + 120 * k + i * 30
        c.save(); c.translate(x, y); c.scale(1, 0.22); c.arc(0, 0, r, 0, 2 * math.pi); c.restore()
        outline(c, 3, (1 - k) * 0.7)
    for i in range(7):
        an = math.pi + (i + 0.5) * math.pi / 7
        d = 40 + 140 * k
        c.arc(x + math.cos(an) * d, y + math.sin(an) * d * 0.9 + 160 * k * k, 6, 0, 2 * math.pi)
        c.set_source_rgba(0.7, 0.85, 1.0, 1 - k); c.fill()


def cry(c, x, y, f0, T, a=1.0):
    for i in range(3):
        k = ((T * 0.9 + i / 3) % 1.0)
        c.arc(x, y, 30 + 140 * k, -1.2, -0.2); c.set_source_rgba(1, 0.85, 0.6, (1 - k) * 0.8 * a); c.set_line_width(4); c.stroke()
        c.arc(x, y, 30 + 140 * k, math.pi + 0.2, math.pi + 1.2); c.stroke()


def draw_animal(c, b, f, T, D):
    Lx = L()
    bank(c)
    lx, ly, fallq = lamb_pos(b, f, T)
    # flock
    alone = 0.0
    if b == 5:
        alone = E(seg(f, 0.05, 0.2)) * (1 - E(seg(f, 0.55, 0.7)))
    for i, (x, y, s, fc) in enumerate(BACK):
        sheep(c, x, y, s, fc, hd=0.9, down=0.25 if b >= 2 else 0.0, a=0.55 * (1 - alone))
    for i, (x, y, s, fc) in enumerate(FRONT):
        hd, down, eyes, run_ = 0.9, 0.0, 0.0, 0.0
        sx, sy = x, y
        if b >= 2 and b != 3:
            down = 0.55; hd = 0.6 if fc > 0 else -0.2
        if b == 2:
            eyes = E(seg(f, 0.1 + 0.03 * (i % 5), 0.25 + 0.03 * (i % 5)))
        if b == 3:
            hd = math.sin(T * 2.6 + i * 1.3) * (0.4 + 0.6 * seg(f, 0.0, 0.2))
            hd = max(-1, min(1, hd * 1.6))
        a = 1.0
        if b == 5 and i != HOME:
            a = 1 - alone
        if b == 5 and i == HOME:
            q = E(seg(f, 0.15, 0.4)) * (1 - E(seg(f, 0.6, 0.85)))
            sx = C.lerp(x, 600, q)
            run_ = 1.0 if 0.15 < f < 0.4 or 0.6 < f < 0.85 else 0.0
            fc = 1 if f < 0.5 else -1 if 0.6 < f < 0.85 else 1
            down = 0.2 + 0.6 * q; hd = 0.9
        if b == 8 and i == HOME:
            hd, down, eyes = 0.0, 0.0, E(seg(f, 0.1, 0.5))
        sheep(c, sx, sy, s, fc, hd, down, eyes, a, run_, T)
        if b == 2 and abs(x - 540) < 330:
            k = seg(f, 0.08 + 0.04 * (i % 5), 0.2 + 0.04 * (i % 5))
            text(c, "!", x, y - 160, 46, (1, 0.8, 0.45), k * (1 - seg(f, 0.5, 0.6)))
    # the lamb
    water(c, WS, 1.0, T)
    sheep(c, lx, ly, 0.6, -1, hd=0.6, down=-0.3, eyes=0.6, run=1.0, T=T)
    c.save(); c.rectangle(-2000, WS, 5000, 2000); c.clip()
    water(c, WS, 1.0, T, front=True)
    c.restore()
    if b == 0:
        splash(c, lx, WS, seg(f, 0.28, 0.6))
    if b in (1, 2) or (b == 0 and f > 0.35):
        cry(c, lx - 30, ly - 60, 0, T, 1.0 if b != 2 else seg(f, 0.45, 0.55))
    if b == 3:
        for j, (bx, by) in enumerate(((330, 920), (560, 800), (790, 920))):
            k = E(seg(f, 0.5 + 0.08 * j, 0.62 + 0.08 * j))
            bubble(c, Lx["els"], bx, by, k, 22, OUT, True, (bx + (40 if j != 1 else -30), BANK - 150))
    if b == 4:
        k = E(seg(f, 0.45, 0.6))
        text(c, Lx["zero"], 560, 880, 52, (0.95, 0.4, 0.4), k, font="Anton", bold=False)


# ------------------------------------------------------------------ the human allegory
G = 1400
ROW = [200, 310, 420, 540, 660, 770, 880]
HERO_I = 3
BANK_FACE = 1450


def person(c, x, y, col, pose, face=1, a=1.0, glow=0.0, ph=True, s=0.7):
    f = C.Fig(x, y, s, col, face, alpha=a)
    C.draw_fig(c, f, pose, glow=glow)
    if ph and pose is C.POSES["phone"]:
        hx, hy = hand_pos(f, pose)
        phone(c, hx, hy - 4, 1.1, a)


def chat_card(c, f, Lx, a, seen, reps):
    if a <= 0.01:
        return
    x0, y0, w, h = 190, 890, 700, 300
    rr(c, x0, y0, w, h, 26); c.set_source_rgba(0.06, 0.07, 0.085, 0.95 * a); c.fill_preserve(); outline(c, 2.5, a)
    c.rectangle(x0 + 2, y0 + 66, w - 4, 1.5); c.set_source_rgba(1, 1, 1, 0.15 * a); c.fill()
    text(c, Lx["gc"] + " (20)", x0 + 36, y0 + 46, 28, (0.7, 0.75, 0.82), a, anchor="l", shadow=False)
    # message bubble
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(32)
    mw = c.text_extents(Lx["msg"])[4] + 50
    mk = E(seg(f, 0.05, 0.2))
    rr(c, x0 + 36, y0 + 96, mw, 70, 22); c.set_source_rgba(*HERO, 0.9 * a * mk); c.fill()
    text(c, Lx["msg"], x0 + 61, y0 + 142, 32, (1, 1, 1), a * mk, anchor="l", shadow=False)
    text(c, f'{Lx["seen"]} {seen}', x0 + 36, y0 + 216, 30, (0.6, 0.85, 1.0), a * seg(f, 0.3, 0.4), anchor="l", shadow=False)
    text(c, Lx["rep"], x0 + w - 36, y0 + 216, 30, (0.95, 0.4, 0.4), a * reps, anchor="r", shadow=False)
    c.set_line_width(3)
    for k in range(3):  # typing dots that never come
        c.arc(x0 + 60 + k * 26, y0 + 266, 6, 0, 2 * math.pi)
        c.set_source_rgba(1, 1, 1, a * 0.25 * (0.5 + 0.5 * math.sin(f * 20 + k))); c.fill()


def meter(c, n, a, Lx):
    if a <= 0.01:
        return
    text(c, Lx["feel"], 540, 990, 34, OUT, a)
    rr(c, 240, 1010, 600, 44, 22); c.set_source_rgba(0.06, 0.07, 0.085, 0.95 * a); c.fill_preserve(); outline(c, 2.5, a)
    w = 592 / max(1, n)
    rr(c, 244, 1014, w, 36, 18); c.set_source_rgba(*HERO, a); c.fill()
    text(c, f"{round(100 / max(1, n))}%", 540, 1112, 46, HERO, a, font="Anton", bold=False)


def draw_human(c, b, f, T, D, Lx):
    river = 0.0
    if b == 11:
        river = E(seg(f, 0.05, 0.45))
    elif b == 12:
        river = 1.0
    # ground / bank
    c.set_source_rgb(0.05, 0.055, 0.065); c.rectangle(-2000, G, 5000, 2000); c.fill()
    if river > 0:
        c.save(); c.push_group()
        c.set_source_rgb(0.07, 0.085, 0.07); c.rectangle(-2000, G, 5000, BANK_FACE - G); c.fill()
        c.set_source_rgb(0.16, 0.12, 0.09); c.rectangle(-2000, G + 40, 5000, BANK_FACE - G - 40); c.fill()
        water(c, BANK_FACE, 1.0, T)
        c.pop_group_to_source(); c.paint_with_alpha(river); c.restore()
        for x in range(-300, 1500, 150):   # the flock behind us
            sheep(c, x + 60, G - 16, 0.5, 1, hd=0.6, down=0.4, a=0.35 * river)
    c.move_to(-2000, G); c.line_to(3000, G); outline(c, 2.5, 0.6)
    if b == 7:
        order = [2, 4, 1, 5, 0, 6]
        n = 1 + int(min(5.999, seg(f, 0.08, 0.7) * 6))
        k = E(seg(f, 0.0, 0.12))
        c.arc(540, G - 70, 50, 0, 2 * math.pi); c.set_source_rgba(0.85, 0.3, 0.3, k); c.fill_preserve(); outline(c, 3, k)
        text(c, "!", 540, G - 48, 64, OUT, k, font="Anton", bold=False)
        text(c, Lx["prob"], 540, G + 46, 26, (0.95, 0.5, 0.5), k)
        for j in range(n):
            i = order[j]
            x = ROW[i]
            ap = E(seg(f, 0.08 + j * 0.1, 0.14 + j * 0.1)) if j else k
            person(c, x, G, GREY, C.POSES["stand"], 1 if x < 540 else -1, ap)
        meter(c, n, k, Lx)
        return
    # the row of phone people
    for i, x in enumerate(ROW):
        col = HERO if i == HERO_I else GREY
        pose = C.POSES["phone"]
        fc = 1 if i % 2 else -1
        px, py, glow = x, G, 0.0
        if b == 10 and i in (1, 3, 5):
            pose = C.POSES["shrug"]
        if b == 12 and i == HERO_I:
            if f < 0.1:
                pose = C.POSES["phone"]
            elif f < 0.4:
                q = E(seg(f, 0.1, 0.4)); px = C.lerp(x, 600, q); py = G; pose = C.walk_pose(T * 1.6); fc = 1
            else:
                px, py, fc = 600, G, 1
                pose = C.POSES["reach"] if f < 0.75 else C.POSES["cheer"]
                glow = E(seg(f, 0.72, 0.85)) * 0.7
        if b == 12 and i == HERO_I:
            continue   # drawn after the river so it stands in front
        person(c, px, py, col, pose, fc)
    if b == 9:
        seen = int(20 * E(seg(f, 0.35, 0.65)))
        chat_card(c, f, Lx, 1.0, seen, E(seg(f, 0.78, 0.88)))
    if b == 10:
        for j, i in enumerate((1, 3, 5)):
            s = Lx["closer"] if j != 1 else Lx["better"]
            by = 1040 if j != 1 else 1120
            bubble(c, s, ROW[i] + (30 if j == 0 else -30 if j == 2 else 0), by, E(seg(f, 0.1 + 0.25 * j, 0.22 + 0.25 * j)),
                   20, OUT, True, (ROW[i], G - 175))
    if river > 0:
        # the one who asked, in the water
        if b == 12:
            q = E(seg(f, 0.5, 0.75))
            ax, ay = C.lerp(720, 760, q), C.lerp(1560, G + 30, q)
            apose = C.POSES["panic"] if q < 0.3 else C.POSES["stand"] if q < 1 else C.POSES["cheer"]
        else:
            ax, ay, apose = 720, 1560 + math.sin(T * 3) * 6, C.POSES["panic"]
        person(c, ax, ay, (0.58, 0.62, 0.70), apose, -1, river, ph=False)
        c.save(); c.rectangle(-2000, BANK_FACE, 5000, 2000); c.clip()
        water(c, BANK_FACE, river, T, front=True)
        c.restore()
        if b == 11 or (b == 12 and f < 0.5):
            bubble(c, Lx["help"], ax - 150, ay - 110, river * (1 - seg(f, 0.4, 0.5) if b == 12 else river), 30, (1, 0.8, 0.55),
                   False, (ax - 40, ay - 110))
    if b == 12:
        f2 = f
        hx = C.lerp(ROW[HERO_I], 640, E(seg(f2, 0.1, 0.4)))
        hy = C.lerp(G, G + 30, E(seg(f2, 0.1, 0.4)))
        pose = C.POSES["phone"] if f2 < 0.1 else C.walk_pose(T * 1.6) if f2 < 0.4 else C.POSES["reach"] if f2 < 0.75 else C.POSES["cheer"]
        if 0.4 <= f2 < 0.75:   # reaching hand pulls them out
            fig = C.Fig(hx, hy, 0.7, HERO, 1)
            hpx, hpy = hand_pos(fig, pose)
            q = E(seg(f2, 0.5, 0.75))
            tx, ty = C.lerp(720, 760, q) - 20, C.lerp(1560, G + 30, q) - 150
            F.arm(c, hpx, hpy, tx, ty, HERO)
        person(c, hx, hy, HERO, pose, 1, 1.0, glow=E(seg(f2, 0.72, 0.85)) * 0.7, ph=False)


def emblem(c, a):
    sheep(c, 540, 1560, 1.4, 1, hd=0.9, a=a / 0.18 * 0.22)


if __name__ == "__main__":
    run("sheep", EN, HI, TXT, CAM, draw_animal, draw_human, emblem)

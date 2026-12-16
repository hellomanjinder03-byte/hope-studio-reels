"""Dark Truth story 2: the bird in the open cage = learned helplessness.
python3 fables/bird.py <en|hi> out.mp4        python3 fables/bird.py still <lang> sheet.png T1 T2 ..."""
import math
from common import F, C, E, seg, text, outline, rr, OUT, HERO, GREY, run, bubble, cairo

BIRD = (0.86, 0.62, 0.30)
BIRD_D = (0.62, 0.40, 0.18)

EN = ["A bird lived in a cage for years. One morning, the door was left wide open.",
      "Save this. You will understand why at the end.",
      "When she was young, she flew at the bars every day. And every day, she hit them.",
      "So one day, she stopped trying. She just sat on her perch.",
      "Now the door is open. The sky is right there. And she does not move.",
      "Nothing holds her anymore. Only the memory of the bars.",
      "Psychologists have a name for this. Learned helplessness.",
      "When you fail enough times, you stop trying. Even after the door opens.",
      "You think I am talking about birds.",
      "You tried the gym. A business. A new skill. And every time, you hit a wall.",
      "So now you tell yourself, that is just not for people like me.",
      "Look closer. You are sitting in the same cage. And the door is open.",
      "The bars are long gone. Only the memory stays. Send this to someone who stopped trying too soon."]
HI = ["Ek chidiya saalon se pinjre mein rehti thi. Ek subah, pinjre ka darwaza khula reh gaya.",
      "Ise save kar lo. Aakhir mein samajh aayega kyun.",
      "Jab wo chhoti thi, wo roz salaakhon ki taraf udti thi. Aur roz, unse takra jaati thi.",
      "To ek din, usne koshish karna chhod diya. Bas apni daal par baith gayi.",
      "Ab darwaza khula hai. Aasmaan saamne hai. Aur wo hilti tak nahi.",
      "Ab use kuch nahi rok raha. Bas salaakhon ki yaad.",
      "Psychology mein ise kehte hain, learned helplessness.",
      "Jab tum baar baar haarte ho, to koshish karna chhod dete ho. Darwaza khulne ke baad bhi.",
      "Tumhe lag raha hai main chidiya ki baat kar raha hoon.",
      "Tumne gym try kiya. Business. Nayi skill. Aur har baar, deewar se takra gaye.",
      "To ab tum khud se kehte ho, ye mere jaise logon ke liye nahi hai.",
      "Dhyaan se dekho. Tum bhi usi pinjre mein baithe ho. Aur darwaza khula hai.",
      "Salaakhein kab ki ja chuki hain. Bas yaad bachi hai. Ye usko bhejo jisne bahut jaldi haar maan li."]
TXT = {
    "en": dict(hook1="THE DOOR WAS OPEN.", hook2="IT NEVER FLEW.", lid="en", save="SAVE THIS", send="SEND IT TO A FRIEND", pre="PSYCHOLOGISTS CALL IT", t1="LEARNED",
               t2="HELPLESSNESS", end1="SEND THIS TO SOMEONE", end2="WHO STOPPED TRYING TOO SOON", gym="GYM",
               biz="BUSINESS", skill="NEW SKILL", nfp="NOT FOR PEOPLE LIKE ME", mem="ONLY A MEMORY"),
    "hi": dict(hook1="DARWAAZA KHULA THA.", hook2="PHIR BHI NAHI UDA.", lid="hi", save="SAVE KARO", send="DOST KO BHEJO", pre="PSYCHOLOGY MEIN ISE KEHTE HAIN", t1="LEARNED",
               t2="HELPLESSNESS", end1="USKO BHEJO JISNE", end2="BAHUT JALDI HAAR MAAN LI", gym="GYM",
               biz="BUSINESS", skill="NAYI SKILL", nfp="YE MERE LIYE NAHI HAI", mem="BAS EK YAAD"),
}
CAM = {0: ("pier", 1.2, 540, 1000, 1.45, 540, 990), 1: ("pier", 1.5, 540, 990), 2: ("pier", 1.5, 560, 990),
       3: ("pier", 1.55, 520, 990), 4: ("pier", 1.3, 620, 1000), 5: ("pier", 1.55, 520, 990),
       6: ("title", 1, 540, 960), 7: ("stairs", 1.35, 420, 1230), 8: ("pier", 2.1, 500, 990),
       9: ("stairs", 1.15, 520, 1110), 10: ("stairs", 1.45, 430, 1190), 11: ("stairs", .95, 500, 1120, .72, 560, 1120),
       12: ("stairs", .72, 560, 1120, .85, 700, 1020)}


def L():
    return TXT[F.LID[0]]


# ------------------------------------------------------------------ the bird
def bird(c, x, y, s=1.0, face=1, flap=0.0, head=0.0, fly=False, eyes=0.0, a=1.0, ang=0.0):
    """side view, (x, y) = feet on the perch. flap 0 folded .. 1 wing up, head 0 up .. 1 drooped"""
    if a <= 0.01:
        return
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s * face, s)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    if not fly:
        for dx in (-6, 6):
            c.move_to(dx, -10); c.line_to(dx, 0); c.line_to(dx + 7, 2)
            c.set_source_rgba(*OUT, a); c.set_line_width(3); c.stroke()
    # tail
    c.move_to(-26, -30); c.line_to(-64, -12 - 10 * head); c.line_to(-58, -4 - 8 * head); c.line_to(-22, -20); c.close_path()
    c.set_source_rgba(*BIRD_D, a); c.fill_preserve(); outline(c, 2.4, a)
    # body
    c.save(); c.translate(0, -30); c.rotate(0.15 * head); c.scale(1.0, 0.78); c.arc(0, 0, 34, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(*BIRD, a); c.fill_preserve(); outline(c, 2.8, a)
    # head
    hx, hy = 26 + 6 * head, -58 + 22 * head
    c.arc(hx, hy, 18, 0, 2 * math.pi); c.set_source_rgba(*BIRD, a); c.fill_preserve(); outline(c, 2.8, a)
    c.save(); c.translate(hx, hy); c.rotate(0.6 * head)
    c.move_to(15, -6); c.line_to(31, 0); c.line_to(15, 5); c.close_path()
    c.set_source_rgba(0.95, 0.75, 0.35, a); c.fill_preserve(); outline(c, 2, a)
    er = 4.5 + 3 * eyes
    c.arc(6 + 2 * eyes, -4, er, 0, 2 * math.pi); c.set_source_rgba(0.04, 0.04, 0.05, a); c.fill()
    c.arc(7.5 + 2 * eyes, -6, 1.6 + eyes * 0.8, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a); c.fill()
    if head > 0.5:   # heavy eyelid
        c.move_to(0, -7); c.line_to(13, -6); c.set_source_rgba(*BIRD_D, a * (head - 0.5) * 2); c.set_line_width(3); c.stroke()
    c.restore()
    # wing (hinged at the shoulder)
    c.save(); c.translate(4, -38); c.rotate(-1.9 * flap + 0.25 * head)
    c.move_to(0, 0); c.curve_to(-8, -6, -40, -4, -44, 10); c.curve_to(-30, 18, -8, 16, 0, 0); c.close_path()
    c.set_source_rgba(*BIRD_D, a); c.fill_preserve(); outline(c, 2.2, a)
    c.restore()
    c.restore()


# ------------------------------------------------------------------ the cage
CX, CB, CT, CD, CW = 540, 1230, 900, 790, 200      # centre x, base y, wall top, dome top, half width
DX0, DX1, DY0 = CX + 50, CX + 160, 1020             # door (front, right of centre)
PERCH = (CX - 150, CX + 70, 1095)
SIT = (CX - 50, 1095)


def dome_y(x, cx=CX, cw=CW, ct=CT, cd=CD):
    u = max(-1.0, min(1.0, (x - cx) / cw))
    return ct - (ct - cd) * math.sqrt(max(0.0, 1 - u * u))


def cage(c, a=1.0, door=0.0, flash=0.0, dash=False, hook=True):
    """door 0 closed .. 1 wide open (swung out to the right)"""
    if a <= 0.01:
        return
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    if dash:
        c.set_dash([10, 12])
    lw = 3.0
    # back ring + floor tray
    for k in range(11):
        x = CX - CW + k * 40
        if DX0 - 2 < x < DX1 + 2:
            c.move_to(x, DY0); c.line_to(x, dome_y(x))
        else:
            c.move_to(x, CB); c.line_to(x, dome_y(x))
        c.set_source_rgba(*OUT, a * (0.85 + 0.15 * flash)); c.set_line_width(lw + 2 * flash); c.stroke()
    c.save(); c.translate(CX, CT); c.scale(1, 0.1); c.arc(0, 0, CW, 0, 2 * math.pi); c.restore(); outline(c, 2.4, a * 0.7)
    c.save(); c.translate(CX, CB); c.scale(1, 0.1); c.arc(0, 0, CW, 0, 2 * math.pi); c.restore(); outline(c, lw, a)
    if hook:
        c.move_to(CX, CD); c.line_to(CX, CD - 50); outline(c, 3, a)
        c.arc(CX, CD - 64, 14, 0, 2 * math.pi); outline(c, 3, a)
    c.set_dash([])
    if not dash:
        rr(c, CX - CW - 14, CB, 2 * CW + 28, 22, 6); c.set_source_rgba(0.2, 0.17, 0.14, a); c.fill_preserve(); outline(c, 2.4, a)
    # door: hinged at DX1, swings toward the viewer and to the right
    th = door * 2.3
    w = (DX1 - DX0) * math.cos(th)
    dy = math.sin(th) * 14
    fx = DX1 - w
    c.move_to(DX1, DY0); c.line_to(fx, DY0 - dy); c.line_to(fx, CB + dy); c.line_to(DX1, CB); c.close_path()
    c.set_source_rgba(0.4, 0.45, 0.5, 0.12 * a); c.fill_preserve(); outline(c, lw, a)
    for k in (1, 2):
        u = k / 3
        c.move_to(DX1 - w * u, DY0 - dy * u); c.line_to(DX1 - w * u, CB + dy * u); outline(c, 2.6, a)
    if door > 0.05:  # little latch
        c.arc(fx, (DY0 + CB) / 2, 5, 0, 2 * math.pi); outline(c, 2.4, a)


def perch(c, a=1.0):
    c.move_to(PERCH[0], PERCH[2]); c.line_to(PERCH[1], PERCH[2])
    c.set_source_rgba(*OUT, a); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.move_to(PERCH[0], PERCH[2]); c.line_to(PERCH[1], PERCH[2])
    c.set_source_rgba(0.38, 0.26, 0.16, a); c.set_line_width(7); c.stroke()


def table(c):
    c.set_source_rgb(0.05, 0.055, 0.065); c.rectangle(-1500, 1560, 4000, 900); c.fill()
    c.move_to(-1500, 1560); c.line_to(2500, 1560); outline(c, 2.5, 0.5)
    rr(c, 250, 1252, 580, 30, 6); c.set_source_rgb(0.24, 0.18, 0.13); c.fill_preserve(); outline(c, 3)
    for x in (285, 765):
        c.rectangle(x, 1282, 30, 278); c.set_source_rgb(0.17, 0.13, 0.10); c.fill_preserve(); outline(c, 2.5)


def burst(c, x, y, k, a=1.0):
    if k <= 0 or k >= 1:
        return
    for i in range(8):
        an = i * math.pi / 4 + 0.3
        r0, r1 = 14 + 30 * k, 30 + 46 * k
        c.move_to(x + math.cos(an) * r0, y + math.sin(an) * r0); c.line_to(x + math.cos(an) * r1, y + math.sin(an) * r1)
        c.set_source_rgba(1, 0.85, 0.5, a * (1 - k)); c.set_line_width(4); c.stroke()
    for i in range(3):  # loose feathers
        fx, fy = x - 20 - 30 * i * k, y + 60 * k * (1 + i * 0.6)
        c.save(); c.translate(fx, fy); c.rotate(math.sin(k * 6 + i) * 0.8); c.scale(1, 0.4)
        c.arc(0, 0, 9, 0, 2 * math.pi); c.restore(); c.set_source_rgba(*BIRD, (1 - k) * a); c.fill()


def flight(f, x0, y0, x1, y1):
    """one attempt: fly from the perch to the bars (0..0.55), hit, fall back (0.55..1). returns x, y, flap, ang, hit"""
    if f < 0.55:
        q = E(f / 0.55)
        return C.lerp(x0, x1, q), C.lerp(y0, y1, q) - 60 * math.sin(math.pi * q), 0.5 + 0.5 * math.sin(f * 60), -0.25, -1
    q = E((f - 0.55) / 0.45)
    return C.lerp(x1, x0, q), C.lerp(y1, y0, q) + 30 * math.sin(math.pi * q), 0.3, 0.5 * (1 - q), (f - 0.55) / 0.3


def draw_animal(c, b, f, T, D):
    table(c)
    if b == 2 or (b == 3 and f < 1):   # flashback: warm haze
        tint = 1.0 if b == 2 else 1 - E(seg(f, 0.72, 1.0))
        c.save(); c.identity_matrix()
        c.set_source_rgba(0.45, 0.32, 0.18, 0.18 * tint); c.paint(); c.restore()
    door = 0.0
    if b == 0:
        door = E(seg(f, 0.58, 0.82))
    elif b in (1, 5, 8):
        door = 1.0
    elif b == 4:
        door = E(seg(f, 0.04, 0.28))
    cage_a = 1.0
    if b == 5:
        cage_a = 1 - 0.85 * E(seg(f, 0.08, 0.42))
    flash = 0.0
    # light through the open door (the sky is right there)
    if b == 4:
        k = E(seg(f, 0.3, 0.6))
        g = cairo.LinearGradient(DX1, 0, DX1 + 400, 0)
        g.add_color_stop_rgba(0, 0.95, 0.9, 0.7, 0.0); g.add_color_stop_rgba(1, 0.95, 0.9, 0.7, 0.16 * k)
        c.move_to(DX0, DY0); c.line_to(DX1 + 500, DY0 - 360); c.line_to(DX1 + 500, CB + 60); c.line_to(DX0, CB); c.close_path()
        c.set_source(g); c.fill()
    perch(c)
    sx, sy = SIT
    if b == 2:
        n = 3
        q = seg(f, 0.04, 0.97) * n
        i = min(int(q), n - 1)
        fr = q - i
        tx = CX + CW - 52 if i != 1 else CX - CW + 52
        ty = 960 + 40 * i
        x, y, fl, an, hit = flight(fr, sx, sy - 30, tx, ty)
        face = 1 if tx > sx else -1
        if 0 <= hit < 1:
            flash = 1 - hit
        cage(c, cage_a, door, flash)
        bird(c, x, y + 30, 0.8, face if hit < 0 else -face, fl, 0, True, 0, 1, an * face)
        if 0 <= hit < 1:
            burst(c, tx + 34 * face, ty - 10, hit)
        return
    cage(c, cage_a, door, flash, hook=b != 8)
    if b == 3:
        q = E(seg(f, 0.0, 0.25))
        x, y = C.lerp(CX + 90, sx, q), C.lerp(980, sy, q)
        hd = E(seg(f, 0.35, 0.75))
        bird(c, x, y, 0.8 + 0.2 * seg(f, 0.6, 1.0), 1, 0.6 * (1 - q) * (0.5 + 0.5 * math.sin(T * 30)), hd, q < 0.95)
        return
    hd = {0: 0.75, 1: 0.8, 4: 0.85, 5: 0.9, 8: 0.25}.get(b, 0.8)
    look = 0.0
    if b == 4:   # glances at the door, then back down: she does not move
        look = E(seg(f, 0.32, 0.45)) * (1 - E(seg(f, 0.62, 0.75)))
        hd = 0.85 - 0.6 * look
        k = seg(f, 0.35, 0.6)
        if k > 0:   # the path to the sky, dashed
            c.set_dash([14, 14]); c.move_to(sx + 40, sy - 50)
            c.curve_to(CX + 80, 1000, DX1 + 40, 980, DX1 + 260, 760)
            c.set_source_rgba(0.95, 0.9, 0.7, 0.7 * k * (1 - seg(f, 0.85, 1.0))); c.set_line_width(4); c.stroke(); c.set_dash([])
    bird(c, sx, sy, 1.0, 1, 0, hd, False, eyes=E(seg(f, 0.1, 0.4)) if b == 8 else 0.0)
    if b == 5:   # the memory of the bars: a ghost cage around her only
        k = E(seg(f, 0.45, 0.75))
        if k > 0:
            c.save(); c.translate(sx, sy); c.scale(k, k)
            c.set_dash([8, 9])
            for i in range(7):
                x = -84 + i * 28
                c.move_to(x, 8); c.line_to(x, -100 - 40 * math.sqrt(max(0, 1 - (x / 90) ** 2)))
            c.set_source_rgba(0.85, 0.88, 1.0, 0.65); c.set_line_width(3); c.stroke()
            c.save(); c.translate(0, -100); c.scale(1, 0.45); c.arc(0, 0, 90, math.pi, 2 * math.pi); c.restore(); c.stroke()
            c.set_dash([]); c.restore()
            text(c, L()["mem"], sx, sy + 120, 30, (0.85, 0.88, 1.0), seg(f, 0.6, 0.75))


# ------------------------------------------------------------------ the human allegory
def wall(c, k, a=1.0, hit=0.0):
    if a <= 0.01:
        return
    x = 150 + 100 * k
    yb = F.G0 - 75 * k
    c.rectangle(x - 6, yb - 190, 12, 190)
    col = (1.0, 0.45, 0.4) if hit > 0 else (0.7, 0.85, 1.0)
    c.set_source_rgba(*col, (0.18 + 0.5 * hit) * a); c.fill_preserve()
    c.set_source_rgba(*col, (0.45 + 0.5 * hit) * a); c.set_line_width(2); c.stroke()
    for i in range(3):
        y = yb - 170 + i * 50
        c.move_to(x - 2, y); c.line_to(x + 2, y + 40); c.set_source_rgba(1, 1, 1, 0.3 * a); c.set_line_width(2); c.stroke()


def attempt(fr, x0, y0, xw):
    """walk from the step centre to the wall, bump, recoil. returns x, y, pose, rot, hit"""
    if fr < 0.45:
        q = E(fr / 0.45)
        return C.lerp(x0, xw - 22, q), y0, C.walk_pose(fr * 30), 0, 0.0
    q = E(seg(fr, 0.45, 0.85))
    hit = max(0.0, 1 - (fr - 0.45) / 0.3)
    return C.lerp(xw - 22, x0 - 20, q), y0 - 24 * math.sin(math.pi * q), C.POSES["fall"] if q < 0.7 else C.POSES["stand"], -20 * math.sin(math.pi * q), hit


def big_cage(c, a, ghost=0.0):
    """the giant cage around the staircase (twist)"""
    if a <= 0.01:
        return
    cx, cb, ct, cd, cw = 560, F.G0 + 20, 860, 680, 590
    dx0, dx1, dy0 = 860, 1060, 1110
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    if ghost:
        c.set_dash([16, 18])
    for k in range(16):
        x = cx - cw + 10 + k * 78
        top = dome_y(x, cx, cw, ct, cd)
        if dx0 - 5 < x < dx1 + 5:
            c.move_to(x, dy0); c.line_to(x, top)
        else:
            c.move_to(x, cb); c.line_to(x, top)
        c.set_source_rgba(*OUT, a * 0.85); c.set_line_width(6); c.stroke()
    c.save(); c.translate(cx, ct); c.scale(1, 0.08); c.arc(0, 0, cw, 0, 2 * math.pi); c.restore(); outline(c, 4, a * 0.6)
    c.save(); c.translate(cx, cb); c.scale(1, 0.06); c.arc(0, 0, cw, 0, 2 * math.pi); c.restore(); outline(c, 5, a)
    c.set_dash([])
    # open door, swung out
    w = (dx1 - dx0) * math.cos(2.3)
    c.move_to(dx1, dy0); c.line_to(dx1 - w, dy0 - 26); c.line_to(dx1 - w, cb + 26); c.line_to(dx1, cb); c.close_path()
    outline(c, 5, a * (1 - ghost))
    g = cairo.LinearGradient(dx0, 0, dx1 + 200, 0)
    g.add_color_stop_rgba(0, 0.95, 0.9, 0.7, 0); g.add_color_stop_rgba(1, 0.95, 0.9, 0.7, 0.18 * a)
    c.rectangle(dx0, dy0, dx1 - dx0 + 200, cb - dy0); c.set_source(g); c.fill()


def draw_human(c, b, f, T, D, Lx):
    x2, y2 = F.step_top(2)
    hx, hy, pose, rot, face, glow = x2, y2, C.POSES["stand"], 0, 1, 0.0
    walls, hits = 0.0, 0.0
    if b == 7:
        walls = 1 - E(seg(f, 0.72, 0.92))
        if f < 0.5:
            fr = (f / 0.5 * 2) % 1.0
            hx, hy, pose, rot, hits = attempt(fr, x2, y2, 450)
        elif f < 0.62:
            pose = C.POSES["sad"]
        else:
            pose = C.POSES["sit"]
    elif b == 9:
        walls = 1.0
        rng = ((0.03, 0.3), (0.3, 0.57), (0.57, 0.92))
        for a0, a1 in rng:
            if a0 <= f < a1:
                hx, hy, pose, rot, hits = attempt(seg(f, a0, a1), x2, y2, 450)
        if f >= 0.92:
            pose = C.POSES["sad"]
    elif b == 10:
        walls = 0.5
        pose = C.POSES["sit"]
    elif b == 11:
        pose = C.POSES["sit"]
    elif b == 12:
        if f < 0.3:
            pose = C.POSES["sit"] if f < 0.18 else C.POSES["stand"]
        elif f < 0.7:
            k = 2 + 5 * E(seg(f, 0.3, 0.7))
            i = int(min(k, 6.999)); fr = k - i
            (xa, ya), (xb, yb) = F.step_top(i), F.step_top(min(i + 1, 7))
            hx, hy = C.lerp(xa, xb, E(fr)), C.lerp(ya, yb, E(fr)) - 18 * math.sin(math.pi * fr)
            pose = C.walk_pose(T * 1.8)
        else:
            hx, hy = F.step_top(7); pose = C.POSES["cheer"]; glow = E(seg(f, 0.7, 0.85)) * 0.7
    F.spot(c, hx, hy, 1.0)
    if b in (11, 12):
        a = E(seg(f, 0.05, 0.45)) if b == 11 else 1.0
        if b == 12:
            a = 1 - 0.75 * E(seg(f, 0.02, 0.3))
    F.stairs(c, inside=False)
    wall(c, 3, walls, hits)
    sitting = pose is C.POSES["sit"]
    C.draw_fig(c, C.Fig(hx + (10 if sitting else 0), hy, 0.62, HERO, face, rot=rot), pose, glow=glow)
    if b == 9:
        for j, kind in enumerate(("gym", "biz", "book")):
            x, y = F.step_top(3 + j)
            a = seg(f, 0.06 + j * 0.27, 0.16 + j * 0.27)
            F.icon(c, kind, x + 70, y - 170 - 30 * j, a)
            text(c, [Lx["gym"], Lx["biz"], Lx["skill"]][j], x + 70, y - 114 - 30 * j, 22, HERO, a)
    if b == 10:
        bubble(c, Lx["nfp"], hx + 70, hy - 210, E(seg(f, 0.2, 0.35)), 26, OUT, True, (hx + 20, hy - 120))
    if b in (11, 12):
        a = E(seg(f, 0.05, 0.45)) if b == 11 else 1.0
        if b == 12:
            k = E(seg(f, 0.02, 0.3))
            big_cage(c, 1 - k)
            big_cage(c, 0.5 * k, ghost=1.0)
        else:
            big_cage(c, a)


def emblem(c, a):
    c.save(); c.translate(0, 260); c.translate(540, 1200); c.scale(0.7, 0.7); c.translate(-CX, -CB)
    cage(c, a / 0.18 * 0.22, 0.0)
    c.restore()


if __name__ == "__main__":
    run("bird", EN, HI, TXT, CAM, draw_animal, draw_human, emblem)

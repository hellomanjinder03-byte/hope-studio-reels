"""Remake of @xeno.explained Dg_uhUPpg_6 (4.7M views): the perfectionist kneels in his metal frame levelling ONE rung;
the action taker climbs a rough wooden ladder, hammering each rung in as he goes. A rung breaks, he falls, gets up,
fixes it (the fixed rung comes back gold and stronger), climbs, a rung breaks again high up, he hangs on, fixes it,
reaches the light at the top and climbs out. Camera comes back down: the perfectionist stacks a second level on his
one rung, it is still not perfect, he sits down. Our differences: black stage with a navy haze, a gold light at the
top, the hook question, and the final words FIX IT ON THE WAY UP."""
import math
import numpy as np
from ms import stick, glow, label, seg, ease, eout, eob, clamp, lerp, GOLD, WHITE, GREY, text
import arena as A

T = 16.0
GY = 1330                     # ground
RL, RR, CX = 600, 780, 690    # ladder rails, centre
N = 16
HOOK_END = 2.6


def RUNG(i):
    return GY - 100 - i * 118


HY = RUNG(N - 1) - 125        # the light hatch at the top
WOOD = (0.62, 0.48, 0.32); WOOD_D = (0.42, 0.31, 0.2)
ALU = (0.72, 0.74, 0.78); RED = (0.86, 0.2, 0.18); GREEN = (0.35, 0.9, 0.45)
BREAKS = {2: (1.6, 3.7), 8: (7.4, 8.5)}     # rung: (breaks at, comes back gold at)


def f_of(t):
    """climber's rung index (feet)"""
    if t < 1.6: return 1.25 * t
    if t < 2.9: return 0.0
    if t < 3.3: return ease(seg(t, 2.9, 3.3))
    if t < 3.8: return 1.0
    if t < 7.4: return 1 + 7 * seg(t, 3.8, 7.4)
    if t < 7.9: return 8.0
    if t < 8.2: return 8 + ease(seg(t, 7.9, 8.2))
    if t < 8.6: return 9.0
    if t < 10.5: return 9 + 6 * seg(t, 8.6, 10.5)
    return 15 + 1.8 * ease(seg(t, 10.5, 11.4))


BUILT = {}
for i in range(N):
    BUILT[i] = -1.0 if i <= 2 else next((k / 100 for k in range(0, 1200) if f_of(k / 100) + 2.2 >= i), 99)


def feet_hip(t):
    f = f_of(t); n = math.floor(f); fr = f - n
    sr = ease(clamp(fr * 2)); sl = ease(clamp(fr * 2 - 1))
    yR = lerp(RUNG(n), RUNG(n + 1), sr) - 22 * math.sin(math.pi * sr)
    yL = lerp(RUNG(n), RUNG(n + 1), sl) - 22 * math.sin(math.pi * sl)
    return (CX - 28, yL - 9), (CX + 28, yR - 9), max(yL, yR) - 9 - 80


def cam_target(t):
    if t < 1.6 or (2.0 <= t < 3.8):
        hip = feet_hip(t)[2] if t < 1.6 or t >= 2.9 else GY - 80
    else:
        hip = feet_hip(min(t, 11.0))[2]
    return max(HY + 330, min(1097, hip + 60))


CAMS = {}
def cam(t):
    """(cx, cy, zoom) of the world point at the centre of the screen"""
    k = round(t * 30)
    if k not in CAMS:
        ts = [max(0, k / 30 - j * 0.05) for j in range(14)]
        cy = sum(cam_target(min(x, 11.6)) for x in ts) / len(ts)
        e = ease(seg(t, 11.7, 13.0))
        CAMS[k] = (lerp(490, 330, e), lerp(cy, 1165, e), lerp(1.5, 2.0, e))
    return CAMS[k]


def rung(c, i, t, gold=False, s=1.0):
    y = RUNG(i); rot = ((i * 37) % 7 - 3) * 0.008
    s = max(0.02, s); c.save(); c.translate(CX, y); c.rotate(rot); c.scale(s, s)
    if gold:
        glow(c, 0, 0, 120, GOLD, 0.28)
        A.rr(c, -102, -11, 204, 22, 6); c.set_source_rgb(*GOLD); c.fill()
        c.set_source_rgb(1, 0.93, 0.6); c.rectangle(-96, -8, 192, 5); c.fill()
        for k in range(3):   # bands where it was bound back together
            c.set_source_rgb(0.7, 0.5, 0.12); c.rectangle(-62 + k * 55, -11, 8, 22); c.fill()
    else:
        A.rr(c, -102, -9, 204, 18, 5); c.set_source_rgb(*WOOD); c.fill()
        c.set_source_rgb(*WOOD_D); c.set_line_width(2); c.move_to(-90, 2); c.line_to(60, 3); c.stroke()
    for x in (-90, 90):
        c.set_source_rgb(0.25, 0.25, 0.28); c.arc(x, 0, 4, 0, 2 * math.pi); c.fill()
    c.restore()


def ladder(c, t):
    for x in (RL, RR):
        c.set_source_rgb(*WOOD_D); c.rectangle(x - 9, HY, 18, GY - HY); c.fill()
        c.set_source_rgb(*WOOD); c.rectangle(x - 7, HY, 12, GY - HY); c.fill()
        for k in range(0, int(GY - HY), 140):   # knots
            c.set_source_rgb(*WOOD_D); c.move_to(x - 7, HY + k + 40); c.line_to(x - 14, HY + k + 30); c.set_line_width(3); c.stroke()
    for i in range(N):
        tb = BUILT[i]
        if t < tb: continue
        s = eob(seg(t, tb, tb + 0.18)) if tb > 0 else 1.0
        if i in BREAKS:
            b0, b1 = BREAKS[i]
            if b0 <= t < b1:
                k = seg(t, b0, b0 + 0.9)
                if k < 1:   # two halves spin and fall, splinters
                    for side in (-1, 1):
                        c.save(); c.translate(CX + side * (50 + 120 * k), min(GY - 10, RUNG(i) + 900 * k * k)); c.rotate(side * 3 * k)
                        A.rr(c, -50, -9, 100, 18, 5); c.set_source_rgba(*WOOD, 1 - k * 0.5); c.fill(); c.restore()
                    for j in range(8):
                        a = j * 0.8; r = 30 + 160 * k
                        c.set_source_rgba(*WOOD, 1 - k); c.rectangle(CX + math.cos(a) * r, min(GY - 6, RUNG(i) + math.sin(a) * r * 0.6 + 300 * k * k), 10, 4); c.fill()
                continue
            if t >= b1:
                g = 1 - seg(t, b1, b1 + 0.6)
                if g > 0: glow(c, CX, RUNG(i), 220, GOLD, 0.6 * g)
                rung(c, i, t, True, eob(seg(t, b1, b1 + 0.2)))
                continue
        rung(c, i, t, False, s)


def hatch(c, t):
    warm = ease(seg(t, 10.7, 11.6))
    glow(c, CX, HY + 40, 330, (1.0, 0.86, 0.55), 0.35 + 0.35 * warm)
    # light falling down the ladder
    g = __import__("cairocffi").LinearGradient(0, HY, 0, HY + 700)
    g.add_color_stop_rgba(0, 1, 0.85, 0.5, 0.25 + 0.3 * warm); g.add_color_stop_rgba(1, 1, 0.85, 0.5, 0)
    c.set_source(g); c.move_to(RL - 20, HY + 20); c.line_to(RR + 20, HY + 20); c.line_to(RR + 90, HY + 700); c.line_to(RL - 90, HY + 700); c.close_path(); c.fill()


def lid(c, t):
    c.set_source_rgb(0.9, 0.9, 0.92); c.move_to(RL - 60, HY - 10); c.line_to(RR + 60, HY - 10); c.line_to(RR + 30, HY - 50); c.line_to(RL - 30, HY - 50); c.close_path(); c.fill()
    c.set_source_rgb(1, 0.95, 0.8); c.rectangle(RL - 20, HY - 10, RR - RL + 40, 14); c.fill()


def frame(c):
    for x in (210, 390):
        c.set_source_rgb(0.45, 0.47, 0.52); c.rectangle(x - 10, GY - 760, 20, 760); c.fill()
        c.set_source_rgb(*ALU); c.rectangle(x - 7, GY - 760, 10, 760); c.fill()
        for k in range(12):
            c.set_source_rgb(0.4, 0.42, 0.46); c.arc(x, GY - 740 + k * 62, 2.5, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(0.5, 0.52, 0.56); c.rectangle(190, GY - 8, 220, 10); c.fill()


def level(c, x, y, w, tilt, bub, alarm=0.0):
    c.save(); c.translate(x, y); c.rotate(tilt)
    A.rr(c, -w / 2, -14, w, 28, 5); c.set_source_rgb(*RED); c.fill()
    A.rr(c, -26, -8, 52, 16, 8); c.set_source_rgb(0.12, 0.12, 0.14); c.fill()
    A.rr(c, -22, -5, 44, 10, 5); c.set_source_rgb(*GREEN); c.fill()
    c.set_source_rgb(1, 1, 1); c.arc(clamp(bub, -1, 1) * 15, 0, 4, 0, 2 * math.pi); c.fill()
    c.restore()
    if alarm > 0:
        for j in (-1, 0, 1):
            c.set_source_rgba(1, 0.3, 0.25, alarm); c.set_line_width(5)
            c.move_to(x + j * 22, y - 30); c.line_to(x + j * 30, y - 52); c.stroke()


def perfectionist(c, t):
    bar_tilt = 0.035 * math.sin(t * 1.4) if t < 12.8 else 0.0
    by = GY - 130
    c.save(); c.translate(300, by); c.rotate(bar_tilt)
    A.rr(c, -92, -8, 184, 16, 4); c.set_source_rgb(0.5, 0.52, 0.56); c.fill(); c.set_source_rgb(*ALU); c.rectangle(-90, -6, 180, 6); c.fill()
    c.restore()
    if t < 12.8:
        # kneels under his one rung, nudging the level a hair left and right
        nud = math.sin(t * 2.2) * 6
        level(c, 300 + nud, by - 22, 150, bar_tilt, -bar_tilt * 25)
        hip = (300, GY - 58); sh = (300 + math.sin(t * 1.1) * 3, GY - 128)
        J = stick(c, hip, sh, ((250 + nud, by - 26), (350 + nud, by - 26)), ((262, GY - 4), (352, GY - 4)), 1.0, WHITE, lbend=(1, -1))
        hd = J["head"]; tilt_eye = math.sin(t * 1.4) * 4
        c.set_source_rgb(0.05, 0.05, 0.07); c.arc(hd[0] - 6, hd[1] - 2 + tilt_eye * 0.3, 2.6, 0, 6.3); c.arc(hd[0] + 6, hd[1] - 2 - tilt_eye * 0.3, 2.6, 0, 6.3); c.fill()
        return hd
    # ending: picks up a second level, stacks it, still not perfect, sits down
    level(c, 300, by - 22, 150, 0, 0)
    k_up = ease(seg(t, 12.9, 13.5)); k_on = ease(seg(t, 13.5, 13.9))
    alarm = seg(t, 14.0, 14.2) * (1 - seg(t, 15.4, 15.8)) * (0.6 + 0.4 * math.sin(t * 20))
    if t < 13.9:
        lx, ly = lerp(lerp(150, 250, k_up), 300, k_on), lerp(lerp(GY - 14, by - 120, k_up), by - 50, k_on)
    else:
        lx, ly = 300, by - 50
    level(c, lx, ly, 150, lerp(0.6, 0, k_up) if t < 13.9 else 0.02, 0.9 if t > 14.0 else 0, alarm)
    sit = ease(seg(t, 14.8, 15.5))
    if t < 13.9:
        hip = (195, lerp(GY - 58, GY - 88, k_up)); sh = (lerp(180, 205, k_up), hip[1] - 72)
        hands = ((lx - 70, ly + 4), (lx - 40, ly + 4))
    elif t < 14.8:
        hip = (195, GY - 88); sh = (198, GY - 160)
        sway = math.sin(t * 9) * 4
        hands = ((182 + sway, GY - 196), (216 + sway, GY - 196))   # hands on his head
    else:
        hip = (lerp(195, 150, sit), lerp(GY - 88, GY - 22, sit)); sh = (lerp(198, 112, sit), lerp(GY - 160, GY - 85, sit) + math.sin(t * 3) * 3)
        hands = ((lerp(182, 95, sit), lerp(GY - 196, GY - 10, sit)), (lerp(216, 175, sit), lerp(GY - 196, GY - 30, sit)))
    feet = ((lerp(165, 225, sit), GY - 4), (lerp(235, 245, sit), GY - 4))
    J = stick(c, hip, sh, hands, feet, 1.0, WHITE, lbend=(1, -1) if sit < 0.5 else (-1, -1))
    hd = J["head"]
    c.set_source_rgb(0.05, 0.05, 0.07); c.arc(hd[0] - 6, hd[1] - 2, 2.6, 0, 6.3); c.arc(hd[0] + 6, hd[1] - 2, 2.6, 0, 6.3); c.fill()
    return hd


def hammer(c, x, y, ang):
    c.save(); c.translate(x, y); c.rotate(ang)
    c.set_source_rgb(0.55, 0.4, 0.25); c.set_line_width(6); c.move_to(0, 6); c.line_to(0, -38); c.stroke()
    A.rr(c, -14, -48, 28, 12, 3); c.set_source_rgb(0.75, 0.77, 0.8); c.fill()
    c.restore()


def climber(c, t):
    a = 1 - seg(t, 11.0, 11.35)
    if a <= 0: return None
    swing = math.sin(t * 13)
    if 1.6 <= t < 2.9:
        # the fall, the floor, getting up
        kf = seg(t, 1.6, 2.0); ku = ease(seg(t, 2.4, 2.9))
        y0 = feet_hip(1.59)[2]
        hy = lerp(y0, GY - 22, kf * kf) if t < 2.4 else lerp(GY - 22, GY - 80, ku)
        rot = lerp(0, -1.45, eout(kf)) * (1 - ku)
        hx = lerp(CX, CX - 30, kf) * (1 - ku) + CX * ku
        c.save(); c.translate(hx, hy); c.rotate(rot)
        tw = math.sin(t * 30) * 4 * (2.0 < t < 2.3)
        fl = math.sin(t * 25) * 25 * (t < 2.0)
        J = stick(c, (0, 0), (0, -72), ((-40 + fl, -150), (45 - fl, -140 + tw)), ((-22, 84), (26, 84 + tw)), 1.0, WHITE, a=a)
        hammer(c, 45 - fl, -140 + tw, 0.4)
        c.restore()
        hd = (hx + math.sin(rot) * 100, hy - math.cos(rot) * 100)
        return hd
    fL, fR, hipy = feet_hip(t)
    hang = 0.0
    if 7.4 <= t < 8.2:     # the rung breaks under him: he hangs on with one hand
        hang = math.sin(math.pi * seg(t, 7.4, 8.2)); kick = math.sin(t * 18) * 30 * hang
        fL = (CX - 20 + kick, fL[1] + 70 * hang); fR = (CX + 20 - kick, fR[1] + 80 * hang); hipy += 60 * hang
    hip = (CX, hipy); sh = (CX + 2, hipy - 74)
    n = math.floor(f_of(t))
    hl = (CX - 48, RUNG(n + 2) - 4 if hang < 0.1 else sh[1] - 120)
    hammering = (2.9 <= t < 3.8) or (8.2 <= t < 8.6) or t < 1.6 or (3.8 <= t < 7.4) or (8.6 <= t < 10.5)
    if 3.3 <= t < 3.8:
        tgt = (CX + 60, RUNG(2) - 10)
    elif 8.2 <= t < 8.6:
        tgt = (CX + 62, RUNG(9) + 50)
    else:
        tgt = (CX + 58, RUNG(n + 3) + 10)
    sw = (0.5 + 0.5 * swing) if hammering and t < 10.5 else 0.3
    hr = (tgt[0] + 10 * sw, tgt[1] - 34 * sw)
    if hang > 0.1: hr = (sh[0] + 50, sh[1] - 10)
    # bundle of planks on his back
    c.save(); c.translate(CX - 8, hipy - 40); c.rotate(-0.25)
    for k in range(3):
        A.rr(c, -14 + k * 6, -50, 12, 92, 3); c.set_source_rgba(*(WOOD if k % 2 == 0 else WOOD_D), a); c.fill()
    c.set_source_rgba(0.3, 0.3, 0.33, a); c.rectangle(-16, -10, 36, 6); c.fill()
    c.restore()
    J = stick(c, hip, sh, (hl, hr), (fL, fR), 1.0, WHITE, a=a, lbend=(1, -1))
    hr = J["hands"][1]
    hammer(c, hr[0], hr[1], lerp(1.2, 0.1, sw) if hammering else 0.6)
    hd = J["head"]
    c.set_source_rgba(0.05, 0.05, 0.07, a); c.arc(hd[0] - 6, hd[1] - 2, 2.6, 0, 6.3); c.arc(hd[0] + 6, hd[1] - 2, 2.6, 0, 6.3); c.fill()
    c.set_line_width(2.5); c.arc(hd[0], hd[1] + 5, 6, 0.3, math.pi - 0.3); c.stroke()
    return hd


def tag(c, s, x, y, a=1.0):
    from arena import font
    font(c, 17, "bold"); w = c.text_extents(s)[4] + 18
    A.rr(c, x - w / 2, y - 17, w, 24, 8); c.set_source_rgba(0.03, 0.04, 0.07, 0.85 * a); c.fill()
    label(c, s, x, y, 17, (0.85, 0.87, 0.93), a)


def card(c, s, a):
    from arena import font
    font(c, 66, "anton"); w = c.text_extents(s)[4] + 60
    A.rr(c, 540 - w / 2, 262, w, 96, 20); c.set_source_rgba(0.02, 0.02, 0.04, 0.85 * a); c.fill()


def draw(c, t):
    import cairocffi as cairo
    g = cairo.LinearGradient(0, 0, 0, 1920); g.add_color_stop_rgb(0, 0.04, 0.05, 0.09); g.add_color_stop_rgb(0.7, 0.07, 0.09, 0.15); g.add_color_stop_rgb(1, 0.02, 0.02, 0.03)
    c.set_source(g); c.paint()
    for i in range(40):    # drifting dust
        x = (i * 173 + t * (8 + i % 5)) % 1080; y = (i * 311 - t * (14 + i % 7) * 2) % 1920
        c.set_source_rgba(0.7, 0.75, 0.9, 0.12 + 0.08 * (i % 3)); c.arc(x, y, 1.6 + (i % 3), 0, 6.3); c.fill()
    cx, cy, z = cam(t)
    c.save(); c.translate(540, 960); c.scale(z, z); c.translate(-cx, -cy)
    # floor
    c.set_source_rgb(0.05, 0.06, 0.09); c.rectangle(-400, GY, 1900, 900); c.fill()
    c.set_source_rgba(0.5, 0.6, 0.9, 0.18); c.rectangle(-400, GY, 1900, 3); c.fill()
    hatch(c, t)
    frame(c)
    ph = perfectionist(c, t)
    ladder(c, t)
    c.save(); c.rectangle(-500, HY + 4, 2200, 3000); c.clip()
    ch = climber(c, t)
    c.restore()
    lid(c, t)
    if ph and (ph[1] - 48 - cy) * z + 960 < 1370: tag(c, "PERFECTIONIST", max(150, ph[0]), ph[1] - 48)
    if ch and t < 10.9:
        tag(c, "ACTION TAKER", ch[0], ch[1] - 48, 1 - seg(t, 10.6, 10.9))
    c.restore()
    # hook, then the final words
    if t < HOOK_END:
        a = 1 - seg(t, HOOK_END - 0.3, HOOK_END)
        card(c, "WHO CLIMBS OUT FIRST?", a); text(c, "WHO CLIMBS OUT FIRST?", 540, 330, 66, WHITE, a, "anton")
    msg = "FIX IT ON THE WAY UP."
    n = int(len(msg) * seg(t, 10.9, 11.9))
    if n:
        card(c, msg, seg(t, 10.9, 11.1)); text(c, msg[:n], 540, 330, 66, WHITE, 1, "anton")


EP = {"seconds": T, "draw": draw, "music": "m02_lofi_focus.mp3", "music_vol": 0.5, "mark": "",
      "sfx": [(BUILT[i], "dig", 0.22) for i in range(3, N) if BUILT[i] < 11]
             + [(1.6, "crack", 0.5), (2.0, "stomp", 0.45), (3.7, "coin", 0.45), (7.4, "crack", 0.5), (8.5, "coin", 0.45),
                (10.8, "whoosh", 0.35), (14.0, "coin", 0.25), (15.0, "sigh", 0.5)]}

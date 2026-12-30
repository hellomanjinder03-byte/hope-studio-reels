"""Remake of @lafangatoonsx DguQzjAzRB9 (37 s, 111K shares, 546K likes, 11.6M views) DISCIPLINE DOESN'T NEGOTIATE.
Original beats (frame sheet studied 31 Dec): dark curtain stage, a long grey staircase rising to the upper right.
DISCIPLINE (orange body, yellow head) climbs steadily; DISTRACTION (grey purple) walks backwards a few steps above him
and keeps casting purple magic: a party door (he walks past), a TV 'NEXT EPISODE' with a chair (kicked to bits), two
figures who grab his arms and pull back for seconds (he spins free with a white burst and they fly off), a game screen
(passed), a burger and soda (punched, splat), FEAR and DOUBT, two ghost figures who hold him and pull his leg (he
blasts through), a 777 slot machine (knocked over), a table of bottles (smashed), a bed with zzz (passed), then at the
top DISTRACTION himself grabs him and is shoved down the stairs; DISCIPLINE walks into a bright light on the landing
and turns white. Wordless, name tags only.
Our version (money temptations from the topic row, small changes only): the door is a SALE 70% OFF shop door, the TV
says NEXT EPISODE, the two grabbers are BUY NOW and PAY LATER (no dancers), the screen is NEW PHONE EMI, the burger is
a DELIVERY bag, FEAR and DOUBT stay, 777 stays, the bottles become a 100x COIN sign, the bed is SNOOZE; a SAVED
counter climbs $50 with every step; end card DISCIPLINE DOESN'T NEGOTIATE. Example numbers. 37 s."""
import math
import numpy as np
import cairocffi as cairo
from ms import stick, glow, coin, seg, ease, eout, eob, clamp, lerp, GOLD, WHITE, text
import arena as A

T = 37.0
SW, SH = 58.0, 34.0              # stair tread width and rise
CX, CY = 330.0, 1180.0           # where the hero's stair point sits on screen
S = 1.45
ORANGE = (1.0, 0.55, 0.15); YEL = (1.0, 0.86, 0.2); DGREY = (0.52, 0.5, 0.62); PURP = (0.62, 0.36, 1.0)
MAG = (0.92, 0.38, 0.68); GHOST = (0.55, 0.45, 0.95); INK = (0.06, 0.06, 0.08); RED = (0.9, 0.2, 0.22)
RATE = 1.3
ZOOM = 1.4

# temptations: kind, label, spawn, hit, hero act, fate
EV = [("door", "SALE 70% OFF", -1.0, 2.6, "wave", "stay"),
      ("tv", "NEXT EPISODE", 3.1, 4.7, "kick", "break"),
      ("phone", "NEW PHONE EMI", 12.9, 14.2, "swat", "topple"),
      ("bag", "DELIVERY", 15.0, 16.7, "punch", "break"),
      ("slot", "777", 24.2, 25.8, "shove", "topple"),
      ("x100", "100x COIN", 26.9, 28.4, "punch", "break"),
      ("bed", "SNOOZE", 29.3, 30.8, "wave", "stay")]
GRAB = (6.4, 7.0, 11.7)          # appear, hold starts, spin free
FEAR = (18.4, 19.0, 23.3)
FINAL = (32.3, 33.9)             # distraction grabs, shoved
HOLDS = [(GRAB[1], GRAB[2] + 0.25), (FEAR[1], FEAR[2] + 0.2), (FINAL[0], FINAL[1] + 0.35)] + \
        [(h - 0.3, h + 0.3) for _, _, _, h, a, _ in EV if a in ("kick", "punch", "shove")]


def n_raw(t):
    held = 0.0
    for a, b in HOLDS:
        held += clamp(t - a, 0, b - a)
    return RATE * (t - held)


NTOP = int(round(n_raw(FINAL[0]))) + 1


def nstep(t):
    n = n_raw(t)
    # tug backwards a little while held
    for a, b in (GRAB[1:], FEAR[1:]):
        if a <= t < b:
            n -= 0.35 * abs(math.sin((t - a) * 2.6)) * seg(t, a, a + 0.4)
    return min(n, NTOP + 6)


def cam(t):
    n = min(n_raw(t), NTOP - 0.6)
    return CX - n * SW, CY + n * SH


def tread_y(x):
    k = math.floor(x / SW)
    if k >= NTOP:
        k = NTOP
    return -k * SH


def slope_y(x):
    return -min(x / SW - 0.5, NTOP) * SH


# ---------------------------------------------------------------- set
def curtain(c, t, ox):
    g = cairo.LinearGradient(0, 0, 0, 1920)
    g.add_color_stop_rgb(0, 0.07, 0.08, 0.1); g.add_color_stop_rgb(1, 0.02, 0.02, 0.03)
    c.set_source(g); c.paint()
    off = (ox * 0.08) % 90
    for i in range(-1, 14):
        x = i * 90 + off
        g = cairo.LinearGradient(x, 0, x + 90, 0)
        g.add_color_stop_rgba(0, 0, 0, 0, 0.35); g.add_color_stop_rgba(0.5, 1, 1, 1, 0.03); g.add_color_stop_rgba(1, 0, 0, 0, 0.35)
        c.set_source(g); c.rectangle(x, 0, 90, 1920); c.fill()


def stairs(c, t, ox, oy):
    k0 = int(math.floor((-ox - 200) / SW)); k1 = int(math.ceil((1200 - ox) / SW))
    # dark mass under the stairs
    c.move_to(k0 * SW + ox, -k0 * SH + oy)
    for k in range(k0, min(k1, NTOP) + 1):
        c.line_to(k * SW + ox, -k * SH + oy); c.line_to((k + 1) * SW + ox, -k * SH + oy)
    c.line_to(1300, -NTOP * SH + oy); c.line_to(1300, 2200); c.line_to(k0 * SW + ox, 2200); c.close_path()
    g = cairo.LinearGradient(0, oy - 600, 0, oy + 700)
    g.add_color_stop_rgb(0, 0.13, 0.14, 0.16); g.add_color_stop_rgb(1, 0.04, 0.04, 0.05)
    c.set_source(g); c.fill()
    for k in range(k0, min(k1, NTOP)):
        x0, y = k * SW + ox, -k * SH + oy
        # riser and tread top, a little 3D
        c.rectangle(x0, y, 6, SH); c.set_source_rgba(0.42, 0.43, 0.47, 1); c.fill()
        c.move_to(x0, y); c.line_to(x0 + SW, y); c.line_to(x0 + SW + 22, y - 16); c.line_to(x0 + 22, y - 16); c.close_path()
        c.set_source_rgba(0.68, 0.69, 0.73, 1); c.fill()
        c.move_to(x0 + 22, y - 16); c.line_to(x0 + 22, y - 16 - SH); c.set_source_rgba(0.3, 0.31, 0.35, 1); c.set_line_width(2); c.stroke()
    # landing
    lx, ly = NTOP * SW + ox, -NTOP * SH + oy
    c.move_to(lx, ly); c.line_to(1300, ly); c.line_to(1300, ly - 16); c.line_to(lx + 22, ly - 16); c.close_path()
    c.set_source_rgba(0.72, 0.73, 0.77, 1); c.fill()


def light(c, t, ox, oy):
    lx, ly = (NTOP + 4) * SW + ox, -NTOP * SH + oy
    k = 0.45 + 0.55 * ease(seg(t, FINAL[1], T - 1.2))
    g = cairo.LinearGradient(lx - 160, 0, lx + 160, 0)
    for s_, a in ((0, 0), (0.5, 0.55 * k), (1, 0)):
        g.add_color_stop_rgba(s_, 1, 0.97, 0.88, a)
    c.set_source(g); c.move_to(lx - 70, -100); c.line_to(lx + 70, -100); c.line_to(lx + 190, ly); c.line_to(lx - 190, ly); c.close_path(); c.fill()
    glow(c, lx, ly - 10, 260, (1, 0.96, 0.85), 0.45 * k)


# ---------------------------------------------------------------- figures
def climb(nw, ox, oy, face=1, s=S, ph_off=0.0, lean=0.12):
    """pose for a figure whose stair point is step nw (world), drawn with camera offset"""
    x = nw * SW + SW * 0.5
    ph = nw * math.pi + ph_off
    A_ = SW * 0.55
    feet = []
    for sgn in (1, -1):
        fx = x + face * sgn * A_ * math.sin(ph) * 0.9
        lift = 16 * max(0, sgn * math.cos(ph))
        plant = clamp(1 - 2 * max(0, sgn * math.cos(ph)))
        fy = lerp(slope_y(fx) - lift, tread_y(fx) - 16 * 0.3, plant)
        feet.append((fx + ox, fy + oy))
    hy = slope_y(x) - 86 * s + 3 * abs(math.sin(ph)) + oy
    hip = (x + ox, hy)
    sh = (hip[0] + face * math.sin(lean) * 96 * s, hip[1] - math.cos(lean) * 96 * s)
    sw = math.sin(ph) * 22
    hands = [(sh[0] + face * (-14 - sw) * s, sh[1] + 60 * s), (sh[0] + face * (14 + sw) * s, sh[1] + 60 * s)]
    return {"hip": hip, "sh": sh, "hL": hands[0], "hR": hands[1], "fL": feet[0], "fR": feet[1]}


def draw_fig(c, p, face=1, s=S, col=WHITE, a=1.0, head=None, rot=0.0, pivot=None):
    if rot:
        px, py = pivot or p["hip"]
        cr, sr = math.cos(rot), math.sin(rot)
        p = {k: (px + (v[0] - px) * cr - (v[1] - py) * sr, py + (v[0] - px) * sr + (v[1] - py) * cr) for k, v in p.items()}
    lb = (-1, -1) if face > 0 else (1, 1)
    ab = (1, -1) if face > 0 else (-1, 1)
    cf = None
    if head:
        shy = p["sh"][1]
        cf = lambda x, y: head if y < shy - 8 else col
    return stick(c, p["hip"], p["sh"], (p["hL"], p["hR"]), (p["fL"], p["fR"]), s, col, colfn=cf, a=a, lbend=lb, abend=ab)


def tag(c, s, x, y, a=1.0, size=24):
    text(c, s, x, y, size, WHITE, 0.9 * a, "bold")


def pulse(t, h, w=0.25):
    return math.sin(math.pi * seg(t, h - w, h + w))


def hero_pose(t, ox, oy):
    n = nstep(t)
    p = climb(n, ox, oy)
    hip, sh = p["hip"], p["sh"]
    for kind, lab, sp, h, act, fate in EV:
        k = pulse(t, h, 0.3)
        if k <= 0:
            continue
        if act == "kick":
            p["fR"] = (lerp(p["fR"][0], hip[0] + 140, k), lerp(p["fR"][1], hip[1] - 20, k))
            p["sh"] = (sh[0] - 22 * k, sh[1] + 6 * k)
        elif act == "punch":
            p["hR"] = (lerp(p["hR"][0], sh[0] + 150, k), lerp(p["hR"][1], sh[1] + 10, k))
            p["sh"] = (sh[0] + 14 * k, sh[1])
        elif act == "shove":
            for key, dy in (("hL", 0), ("hR", 24)):
                p[key] = (lerp(p[key][0], sh[0] + 140, k), lerp(p[key][1], sh[1] + dy, k))
        elif act in ("wave", "swat"):
            w = math.sin((t - h) * 16) if act == "wave" else -0.6 + 1.2 * seg(t, h - 0.2, h + 0.15)
            p["hR"] = (lerp(p["hR"][0], sh[0] + 50 + 30 * w, k), lerp(p["hR"][1], sh[1] - 60 + 10 * abs(w), k))
    # grabbed: leans forward, arms pulled back
    for a0, a1, b1, deep in ((GRAB[1] - 0.3, GRAB[1], GRAB[2], 1), (FEAR[1] - 0.3, FEAR[1], FEAR[2], 0)):
        k = ease(seg(t, a0, a1)) * (1 - ease(seg(t, b1 - 0.05, b1 + 0.2)))
        if k > 0:
            str_ = math.sin(t * 9) * 6
            p["sh"] = (lerp(p["sh"][0], hip[0] + 55, k) + str_, lerp(p["sh"][1], hip[1] - 82 * S, k))
            if deep:
                p["hL"] = (lerp(p["hL"][0], hip[0] - 100, k), lerp(p["hL"][1], hip[1] - 70, k))
                p["hR"] = (lerp(p["hR"][0], hip[0] - 80, k), lerp(p["hR"][1], hip[1] - 20, k))
            else:
                p["hR"] = (lerp(p["hR"][0], p["sh"][0] + 70, k), lerp(p["hR"][1], p["sh"][1] + 20, k))
                p["fL"] = (lerp(p["fL"][0], hip[0] - 70, k), lerp(p["fL"][1], hip[1] + 100, k))
    # final shove
    k = pulse(t, FINAL[1], 0.3)
    if t >= FINAL[0]:
        g = ease(seg(t, FINAL[0], FINAL[0] + 0.3)) * (1 - ease(seg(t, FINAL[1] - 0.2, FINAL[1])))
        p["sh"] = (p["sh"][0] - 16 * g + 10 * math.sin(t * 11) * g, p["sh"][1])
        for key, dy in (("hL", 0), ("hR", 22)):
            p[key] = (lerp(p[key][0], p["sh"][0] + 125, k), lerp(p[key][1], p["sh"][1] + dy, k))
    return p


def hero(c, t, ox, oy):
    p = hero_pose(t, ox, oy)
    rot = 0.0
    k = seg(t, GRAB[2], GRAB[2] + 0.45)
    if 0 < k < 1:
        rot = 2 * math.pi * ease(k)
    wh = ease(seg(t, 35.2, 36.4))
    col = tuple(lerp(a, b, wh) for a, b in zip(ORANGE, WHITE)); hd = tuple(lerp(a, b, wh) for a, b in zip(YEL, WHITE))
    a = 1 - 0.85 * ease(seg(t, 36.0, 36.9))
    j = draw_fig(c, p, 1, S, col, a, head=hd, rot=rot, pivot=(p["hip"][0], p["hip"][1] - 40))
    tag(c, "DISCIPLINE", j["head"][0], j["head"][1] - 42, a * (1 - seg(t, 34.6, 35.0)))
    return p


def hero_end_offset(t):
    """after the shove he climbs the last steps and walks on into the light (world x added)"""
    return 0.0


def dist_step(t):
    n = n_raw(t)
    return min(n + 6.2, NTOP + 0.4)


def distraction(c, t, ox, oy):
    if t >= FINAL[1] + 1.4:
        return
    nd = dist_step(t)
    p = climb(nd, ox, oy, face=-1, lean=0.05)
    sh = p["sh"]
    # casting before each spawn
    casts = [sp for _, _, sp, _, _, _ in EV if sp > 0] + [GRAB[0], FEAR[0]]
    for sp in casts:
        k = math.sin(math.pi * seg(t, sp - 0.75, sp + 0.1))
        if k > 0:
            p["hR"] = (lerp(p["hR"][0], sh[0] - 110, k), lerp(p["hR"][1], sh[1] - 30, k))
            glow(c, p["hR"][0], p["hR"][1], 70, PURP, 0.6 * k)
    rot = 0.0; piv = None
    if t >= FINAL[0] - 0.4:
        # steps down to him and grabs his shoulders
        hp = hero_pose(t, ox, oy)
        g = ease(seg(t, FINAL[0] - 0.4, FINAL[0]))
        for key in ("hL", "hR"):
            p[key] = (lerp(p[key][0], hp["sh"][0] + 30, g), lerp(p[key][1], hp["sh"][1] + (10 if key == "hL" else 30), g))
        p["sh"] = (p["sh"][0] - 20 * g + 8 * math.sin(t * 13) * g, p["sh"][1])
        k = seg(t, FINAL[1], FINAL[1] + 1.4)
        if k > 0:
            # thrown: flies back over him and tumbles down the stairs
            dx, dy = -900 * k, -260 * math.sin(math.pi * min(1, k * 1.4)) + 900 * k * k
            p = {kk: (v[0] + dx, v[1] + dy) for kk, v in p.items()}
            rot = -5 * k; piv = p["hip"]
    j = draw_fig(c, p, -1, S * 1.02, DGREY, 1, rot=rot, pivot=piv)
    if t < FINAL[0] - 0.5:
        tag(c, "DISTRACTION", j["head"][0], j["head"][1] - 42)
    return p


def grabbers(c, t, ox, oy, names, win, cols, behind, a_fn):
    t0, t1, t2 = win
    if t < t0 or t > t2 + 1.2:
        return
    hp = hero_pose(t, ox, oy)
    n = nstep(t)
    for i, (nm, col, off) in enumerate(zip(names, cols, behind)):
        face = 1 if off < 0 else -1
        p = climb(n + off, ox, oy, face=face, lean=-0.25 * face if t > t1 else 0.05, ph_off=1.0)
        appear = eob(seg(t, t0 + 0.1 * i, t0 + 0.5 + 0.1 * i))
        g = ease(seg(t, t0 + 0.4, t1))
        tug = math.sin(t * 2.6 + i) * 8
        if off < 0:      # pulls an arm back
            key = "hL" if i == 0 else "hR"
            for hk in ("hL", "hR"):
                p[hk] = (lerp(p[hk][0], hp[key][0] - 8 + tug, g), lerp(p[hk][1], hp[key][1] + (hk == "hR") * 10, g))
            if i == 1 and nm == "DOUBT":
                for hk in ("hL", "hR"):
                    p[hk] = (lerp(p[hk][0], hp["fL"][0], g), lerp(p[hk][1], hp["fL"][1] - 30, g))
        else:            # pushes his chest
            for hk in ("hL", "hR"):
                p[hk] = (lerp(p[hk][0], hp["sh"][0] + 26, g), lerp(p[hk][1], hp["sh"][1] + 30 + (hk == "hR") * 20, g))
        a = a_fn(t, appear)
        rot = 0.0; piv = None
        k = seg(t, t2, t2 + 1.1)
        if k > 0:
            if nm in ("FEAR", "DOUBT"):
                a *= 1 - k
            else:
                dx, dy = -620 * k - 200 * i * k, 700 * k * k - 160 * math.sin(math.pi * k)
                p = {kk: (v[0] + dx, v[1] + dy) for kk, v in p.items()}
                rot = -4 * k * (1 if i else -1); piv = p["hip"]
                a *= 1 - seg(k, 0.6, 1)
        if a <= 0.01:
            continue
        if nm in ("FEAR", "DOUBT"):
            glow(c, p["sh"][0], p["sh"][1], 120, GHOST, 0.25 * a)
        j = draw_fig(c, p, face, S, col, a, rot=rot, pivot=piv)
        if k < 0.2:
            tag(c, nm, j["head"][0], j["head"][1] - (70 if nm == "FEAR" else 40), a)


def smoke(c, t, t0, x, y, col=PURP, r=120):
    k = seg(t, t0 - 0.05, t0 + 0.6)
    if 0 < k < 1:
        rnd = np.random.RandomState(int(t0 * 100) % 1000)
        for _ in range(16):
            ang, sp = rnd.uniform(0, 2 * math.pi), rnd.uniform(0.3, 1)
            glow(c, x + math.cos(ang) * r * sp * eout(k), y + math.sin(ang) * r * sp * eout(k) * 0.7, 46, col, 0.35 * (1 - k))


def burst(c, t, t0, x, y, col=WHITE, r=260):
    k = seg(t, t0, t0 + 0.55)
    if 0 < k < 1:
        c.arc(x, y, 30 + r * eout(k), 0, 2 * math.pi); c.set_source_rgba(*col, 0.7 * (1 - k)); c.set_line_width(5); c.stroke()
        rnd = np.random.RandomState(int(t0 * 37) % 999)
        for _ in range(22):
            ang, sp = rnd.uniform(0, 2 * math.pi), rnd.uniform(0.5, 1.2)
            c.move_to(x + math.cos(ang) * r * 0.4 * sp * k, y + math.sin(ang) * r * 0.4 * sp * k)
            c.line_to(x + math.cos(ang) * r * sp * eout(k), y + math.sin(ang) * r * sp * eout(k))
            c.set_source_rgba(*col, 0.8 * (1 - k)); c.set_line_width(3); c.stroke()


def orb(c, t, sp, src, dst):
    k = seg(t, sp - 0.45, sp)
    if 0 < k < 1:
        x, y = lerp(src[0], dst[0], ease(k)), lerp(src[1], dst[1], ease(k)) - 90 * math.sin(math.pi * k)
        for i in range(6):
            kk = max(0, k - i * 0.04)
            xx, yy = lerp(src[0], dst[0], ease(kk)), lerp(src[1], dst[1], ease(kk)) - 90 * math.sin(math.pi * kk)
            glow(c, xx, yy, 40 - i * 4, PURP, 0.5 - i * 0.07)
        c.arc(x, y, 10, 0, 2 * math.pi); c.set_source_rgba(1, 0.9, 1, 0.95); c.fill()


# ---------------------------------------------------------------- temptations (drawn at base centre, y up negative)
def sign(c, s, x, y, size=24, bg=(0.1, 0.1, 0.12), fg=WHITE, a=1.0):
    A.font(c, size, "bold"); w = c.text_extents(s)[4] + 24
    A.rr(c, x - w / 2, y - size - 8, w, size + 20, 10); c.set_source_rgba(*bg, a); c.fill()
    text(c, s, x, y, size, fg, a, "bold")


def obj_draw(c, kind, lab, t, a):
    if kind == "door":
        c.rectangle(-70, -230, 140, 230); c.set_source_rgba(0.3, 0.18, 0.1, a); c.fill()
        c.rectangle(-58, -218, 116, 218); g = cairo.LinearGradient(0, -218, 0, 0)
        g.add_color_stop_rgba(0, 1, 0.4, 0.75, 0.95 * a); g.add_color_stop_rgba(1, 0.55, 0.2, 0.9, 0.95 * a); c.set_source(g); c.fill()
        for i in range(3):     # shoppers dancing inside
            bx = -32 + i * 32; by = -40 - 6 * abs(math.sin(t * 7 + i))
            c.set_source_rgba(1, 0.85, 0.3, a); c.set_line_width(5)
            c.move_to(bx, by); c.line_to(bx, by - 50); c.stroke(); c.arc(bx, by - 62, 10, 0, 2 * math.pi); c.fill()
        c.move_to(-58, -218); c.line_to(-120, -200); c.line_to(-120, -10); c.line_to(-58, 0); c.close_path()
        c.set_source_rgba(0.42, 0.26, 0.14, a); c.fill()
        sign(c, lab, 0, -246, 24, (0.9, 0.15, 0.35), WHITE, a)
    elif kind == "tv":
        A.rr(c, -50, -70, 100, 70, 14); c.set_source_rgba(0.35, 0.22, 0.14, a); c.fill()      # chair
        A.rr(c, -80, -210, 160, 100, 8); c.set_source_rgba(0.12, 0.12, 0.16, a); c.fill()
        A.rr(c, -72, -202, 144, 84, 6); c.set_source_rgba(0.25, 0.3, 0.75, a); c.fill()
        c.move_to(-10, -176); c.line_to(14, -160); c.line_to(-10, -144); c.close_path(); c.set_source_rgba(1, 1, 1, a); c.fill()
        c.move_to(0, -110); c.line_to(0, -70); c.set_source_rgba(0.2, 0.2, 0.24, a); c.set_line_width(6); c.stroke()
        sign(c, lab, 0, -226, 22, (0.15, 0.15, 0.2), WHITE, a)
    elif kind == "phone":
        A.rr(c, -46, -200, 92, 170, 16); c.set_source_rgba(0.85, 0.86, 0.9, a); c.fill()
        A.rr(c, -38, -190, 76, 150, 10); g = cairo.LinearGradient(0, -190, 0, -40)
        g.add_color_stop_rgba(0, 0.2, 0.8, 0.9, a); g.add_color_stop_rgba(1, 0.6, 0.3, 1, a); c.set_source(g); c.fill()
        text(c, "$49", 0, -112, 30, WHITE, a, "bold"); text(c, "/mo", 0, -80, 20, WHITE, a, "bold")
        c.move_to(0, -30); c.line_to(0, 0); c.set_source_rgba(0.5, 0.5, 0.55, a); c.set_line_width(5); c.stroke()
        sign(c, lab, 0, -216, 22, (0.15, 0.15, 0.2), WHITE, a)
    elif kind == "bag":
        c.move_to(-58, -110); c.line_to(58, -110); c.line_to(48, 0); c.line_to(-48, 0); c.close_path()
        c.set_source_rgba(0.95, 0.55, 0.2, a); c.fill()
        c.arc(0, -110, 30, math.pi, 2 * math.pi); c.set_source_rgba(0.7, 0.35, 0.1, a); c.set_line_width(7); c.stroke()
        text(c, "$25", 0, -46, 34, WHITE, a, "bold")
        sign(c, lab, 0, -160, 22, (0.15, 0.15, 0.2), WHITE, a)
    elif kind == "slot":
        A.rr(c, -70, -230, 140, 230, 14); c.set_source_rgba(0.78, 0.12, 0.14, a); c.fill()
        A.rr(c, -54, -190, 108, 60, 8); c.set_source_rgba(1, 0.96, 0.85, a); c.fill()
        text(c, "777", 0, -146, 40, RED, a, "anton")
        c.move_to(70, -170); c.line_to(96, -170); c.line_to(96, -230); c.set_source_rgba(0.75, 0.75, 0.8, a); c.set_line_width(6); c.stroke()
        c.arc(96, -238, 12, 0, 2 * math.pi); c.set_source_rgba(1, 0.3, 0.3, a); c.fill()
        text(c, "JACKPOT", 0, -60, 24, YEL, a * (0.6 + 0.4 * math.sin(t * 9)), "bold")
    elif kind == "x100":
        c.move_to(0, 0); c.line_to(0, -100); c.set_source_rgba(0.5, 0.5, 0.55, a); c.set_line_width(6); c.stroke()
        A.rr(c, -90, -210, 180, 120, 12); c.set_source_rgba(0.08, 0.1, 0.12, a); c.fill()
        c.move_to(-74, -160);
        for i, v in enumerate((0.1, 0.15, 0.12, 0.3, 0.28, 0.6, 0.95)):
            c.line_to(-74 + i * 24, -110 - v * 84)
        c.set_source_rgba(0.25, 1, 0.5, a); c.set_line_width(5); c.stroke()
        coin(c, 52, -180, 18, a, 0.3)
        sign(c, lab, 0, -226, 22, (0.15, 0.15, 0.2), WHITE, a)
    elif kind == "bed":
        A.rr(c, -110, -60, 220, 50, 10); c.set_source_rgba(0.35, 0.22, 0.14, a); c.fill()
        A.rr(c, -110, -110, 30, 110, 8); c.fill()
        A.rr(c, -80, -86, 190, 32, 12); c.set_source_rgba(0.3, 0.45, 0.9, a); c.fill()
        A.rr(c, -78, -104, 50, 26, 10); c.set_source_rgba(0.95, 0.95, 0.97, a); c.fill()
        for i in range(3):
            q = (t * 0.8 + i * 0.33) % 1
            text(c, "z", 30 + i * 18 + q * 20, -120 - q * 70 - i * 8, 26 + 6 * i, WHITE, a * (1 - q), "bold")
        sign(c, lab, 0, -150, 22, (0.15, 0.15, 0.2), WHITE, a)


def obj_world(h):
    n = n_raw(h)
    return n + 2.0


def temptations(c, t, ox, oy, src):
    for kind, lab, sp, h, act, fate in EV:
        if t < sp - 0.5:
            continue
        nw = obj_world(h)
        if kind in ("door", "bed"):
            nw = n_raw(h) + (0.2 if kind == "door" else 1.0)           # he walks past these, so they sit right where he is
        x = nw * SW + SW * 0.5 + ox + 10; y = tread_y(nw * SW + SW * 0.5) + oy - 16 * 0.5
        if sp > 0 and src is not None:
            orb(c, t, sp, (src["hR"][0], src["hR"][1]), (x, y - 100))
        if t < sp:
            continue
        ap = eob(seg(t, sp, sp + 0.35)) if sp > 0 else 1
        if x < -300 or x > 1400:
            continue
        a = 1.0; rot = 0.0; dx = dy = 0.0
        if fate == "topple":
            k = seg(t, h, h + 1.3)
            rot = -1.6 * ease(min(1, k * 2)) - 3 * max(0, k - 0.5); dx = -300 * k * k * 2; dy = 520 * k * k
            a = 1 - seg(k, 0.6, 1)
        elif fate == "stay":
            a = 1 - seg(t, h + 3.0, h + 3.6) * 0.5
        if fate == "break" and t >= h:
            k = seg(t, h, h + 1.0)
            if k >= 1:
                continue
            for side in (-1, 1):
                c.save(); c.translate(x + side * 160 * k, y - 300 * k + 900 * k * k * 0.6); c.rotate(side * 2.5 * k); c.scale(0.85, 0.85)
                c.rectangle(-200 if side < 0 else 0, -400, 200, 420); c.clip()
                obj_draw(c, kind, lab, t, 1 - k); c.restore()
            continue
        if a <= 0.01:
            continue
        c.save(); c.translate(x + dx, y + dy); c.rotate(rot); c.scale(max(ap, 0.02) * 0.85, max(ap, 0.02) * 0.85)
        obj_draw(c, kind, lab, t, a); c.restore()
        if sp > 0:
            smoke(c, t, sp, x, y - 100)


# ---------------------------------------------------------------- hud
def counter(c, t):
    n = max(0, int(math.floor(n_raw(t) + 0.0001)))
    n = min(n, NTOP)
    v = n * 50
    pop = 1 - seg((n_raw(t) % 1), 0, 0.25) if n_raw(t) < NTOP else 0
    sc = 1 + 0.12 * pop
    text(c, "SAVED", 540, 262, 28, (0.7, 0.72, 0.78), 1, "bold")
    c.save(); c.translate(540, 330); c.scale(sc, sc)
    glow(c, 0, -20, 150, GOLD, 0.18)
    text(c, f"${v:,}", 0, 0, 72, GOLD, 1, "anton")
    c.restore()


def endcard(c, t):
    k = seg(t, 35.0, 35.5)
    if k > 0:
        A.font(c, 48, "bold")
        for i, s in enumerate(("DISCIPLINE", "DOESN'T NEGOTIATE.")):
            text(c, s, 540, 560 + i * 66, 52, WHITE if i == 0 else GOLD, ease(seg(t, 35.0 + 0.25 * i, 35.5 + 0.25 * i)), "bold")


def draw(c, t):
    ox, oy = cam(t)
    # after the shove he walks onto the landing and into the light (camera stays)
    curtain(c, t, ox)
    z = 1.0 + 0.02 * math.sin(t * 0.4)
    shake = 0.0
    for h in [h for _, _, _, h, a, f in EV if f == "break"] + [GRAB[2], FEAR[2], FINAL[1]]:
        shake += 8 * math.sin(t * 70) * (1 - seg(t, h, h + 0.3)) if t >= h else 0
    c.save(); c.translate(370 + shake, 1235); c.scale(z * ZOOM, z * ZOOM); c.translate(-CX, -CY)
    light(c, t, ox, oy)
    stairs(c, t, ox, oy)
    src = None
    dp = distraction(c, t, ox, oy) if True else None
    temptations(c, t, ox, oy, dp)
    grabbers(c, t, ox, oy, ("BUY NOW", "PAY LATER"), GRAB, (MAG, (0.8, 0.45, 0.95)), (-0.9, -2.0),
             lambda tt, ap: min(1, ap))
    grabbers(c, t, ox, oy, ("FEAR", "DOUBT"), FEAR, (GHOST, GHOST), (1.25, -1.0), lambda tt, ap: 0.8 * min(1, ap))
    hp = hero(c, t, ox, oy)
    for (nm, win) in (("g", GRAB), ("f", FEAR)):
        smoke(c, t, win[0], hp["hip"][0] - 60, hp["hip"][1] - 60, PURP if nm == "g" else GHOST, 160)
    burst(c, t, GRAB[2] + 0.2, hp["hip"][0], hp["hip"][1] - 60)
    burst(c, t, FEAR[2], hp["hip"][0], hp["hip"][1] - 60, GHOST, 300)
    for _, _, _, h, a, f in EV:
        if f == "break":
            burst(c, t, h, hp["sh"][0] + 110, hp["sh"][1] + 20, WHITE, 180)
    burst(c, t, FINAL[1], hp["sh"][0] + 80, hp["sh"][1], WHITE, 200)
    c.restore()
    counter(c, t)
    endcard(c, t)


def _patch_hero_walk():
    """after the final shove: climb the last step and walk into the light"""
    global n_raw
    base = n_raw

    def nr(t):
        v = base(t)
        if t > FINAL[1] + 0.35:
            v = min(v, NTOP + 5.5)
        return v
    n_raw = nr


_patch_hero_walk()

SFX = [(0.05, "whoosh", 0.03)]
for kind, lab, sp, h, act, fate in EV:
    if sp > 0:
        SFX.append((sp - 0.45, "whoosh", 0.04))
    SFX.append((h, {"break": "crash", "topple": "stomp", "stay": "whoosh"}[fate], 0.05 if fate != "stay" else 0.025))
    SFX.append((h + 0.1, "coin", 0.03))
SFX += [(GRAB[0] - 0.45, "whoosh", 0.04), (GRAB[2], "whoosh", 0.06), (GRAB[2] + 0.25, "crack", 0.05),
        (FEAR[0] - 0.45, "whoosh", 0.04), (FEAR[2], "crash", 0.05), (FINAL[0], "stomp", 0.04), (FINAL[1], "crash", 0.06),
        (35.0, "coins_pour", 0.05)]
EP = {"seconds": T, "draw": draw, "music": "m03_upbeat_tech.mp3", "music_vol": 0.45, "mark": "", "sfx": SFX}

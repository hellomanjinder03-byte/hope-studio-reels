"""Remake of @innertune.affirmations De9JGxhx12J (57 s, 117,759 shares / 604K likes, 7.2M views) THE CROOKED CIRCLE.
Original beats (frame sheet + transcript studied 29 Dec): near black stage, thin glowing lines, word by word captions.
1 a pen draws a shaky circle, label HUMAN. 2 it shrinks left, a perfect blue circle appears right, COMPUTER, ERROR 0.
3 copies fill a grid, counter 9 then 929,296 then 1,000,000 identical copies. 4 back to the human circle, zoomed:
'crooked because your hand shook' (deviation ticks), 'lopsided because you were thinking about something else'
(cross axes with two radii), 'doesn't close because you rushed the ending' (zoom on the gap, 26 PX). 5 eight
different human circles orbit it: 'nobody else on earth would draw this exact circle'. 6 the pen redraws: 'not even
you if you tried again'. 7 a head and shoulders bust, the head is the circle; 'we're valuable because we're not
perfect', the head fills with gold scribbles 'someone was actually there'. 8 a blue twin bust: 'a machine can copy
what you make' (COPY 1:1), 'it can't copy why'. 9 'perfect is replaceable. you're not.' end on the gold circle + CTA.
Our version (small changes, money twist): the circle is a coin a human carves vs a coin a machine stamps; the copies
are worth less each ($0.01); the hand carved one gets a 1 OF 1 tag and a SOLD stamp; captions only, no voice, 30 s;
end line 'They can copy your work. They can't copy you.' + 'Build the thing only you can build.'"""
import math
import numpy as np
from ms import glow, seg, ease, eout, eob, clamp, lerp, GOLD, WHITE, text, rr

T = 30.0
BG = (0.075, 0.075, 0.085)
INK = (0.93, 0.89, 0.80)
BLUE = (0.45, 0.68, 1.0)
ORANGE = (1.0, 0.62, 0.25)
DIM = (0.55, 0.56, 0.6)
CX, CY = 540.0, 640.0


def wob(th, seed, lop=1.0):
    """radius factor of a hand drawn circle at angle th"""
    r = 1 + 0.022 * math.sin(3 * th + seed) + 0.014 * math.sin(7 * th + 2 * seed) + 0.009 * math.sin(13 * th + seed * 3)
    r += 0.045 * lop * math.cos(th - 0.6 - seed * 0.2)
    return r


TH0 = -math.pi / 2 + 0.16          # starts just right of the top, goes clockwise, leaves a gap


def hand_coin(c, x, y, R, k=1.0, seed=1.0, col=INK, a=1.0, lw=3.0, inner=True, end_drift=0.05):
    """the hand carved coin: shaky outline drawn up to fraction k, gap at the top; returns the pen point"""
    n = 180
    span = 2 * math.pi - 0.32
    pts = []
    for i in range(int(n * k) + 1):
        u = i / n
        th = TH0 + span * u
        rf = wob(th, seed) + end_drift * u ** 3
        pts.append((x + math.cos(th) * R * rf, y + math.sin(th) * R * rf))
    if len(pts) < 2:
        return pts[0] if pts else (x, y)
    for w, al in ((lw * 4, 0.12), (lw, 1.0)):
        c.set_source_rgba(*col, al * a); c.set_line_width(w)
        c.move_to(*pts[0])
        for p in pts[1:]:
            c.line_to(*p)
        c.stroke()
    if inner and k >= 1:
        ia = a * 0.55
        c.set_source_rgba(*col, ia); c.set_line_width(lw * 0.7)
        for i in range(n + 1):
            th = 2 * math.pi * i / n
            rf = 0.76 * wob(th, seed + 1.7, 0.5)
            p = (x + math.cos(th) * R * rf, y + math.sin(th) * R * rf)
            (c.move_to if i == 0 else c.line_to)(*p)
        c.stroke()
        text(c, "$", x + R * 0.03, y + R * 0.22, R * 0.62, col, ia, "bold")
    return pts[-1]


def machine_coin(c, x, y, R, a=1.0, lw=3.0, cross=False):
    for w, al in ((lw * 4, 0.12), (lw, 1.0)):
        c.set_source_rgba(*BLUE, al * a); c.set_line_width(w)
        c.arc(x, y, R, 0, 2 * math.pi); c.stroke()
    c.set_source_rgba(*BLUE, 0.55 * a); c.set_line_width(lw * 0.7); c.arc(x, y, R * 0.76, 0, 2 * math.pi); c.stroke()
    text(c, "$", x, y + R * 0.22, R * 0.62, BLUE, 0.55 * a, "bold")
    if cross:
        c.set_source_rgba(*BLUE, 0.35 * a); c.set_line_width(1.5)
        c.move_to(x - R * 1.15, y); c.line_to(x + R * 1.15, y); c.move_to(x, y - R * 1.15); c.line_to(x, y + R * 1.15); c.stroke()


def pen(c, p, a=1.0, ang=0.55):
    if a <= 0:
        return
    glow(c, p[0], p[1], 40, (1.0, 0.95, 0.8), 0.5 * a)
    L = 230
    tail = (p[0] + math.sin(ang) * L, p[1] - math.cos(ang) * L)
    c.set_source_rgba(*INK, 0.9 * a); c.set_line_width(9); c.set_line_cap(1)
    c.move_to(p[0] + math.sin(ang) * 26, p[1] - math.cos(ang) * 26); c.line_to(*tail); c.stroke()
    c.set_line_width(3); c.move_to(*p); c.line_to(p[0] + math.sin(ang) * 26, p[1] - math.cos(ang) * 26); c.stroke()
    c.arc(p[0], p[1], 4, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a); c.fill()


def mono(c, s, x, y, size=24, col=DIM, a=1.0, anchor="c"):
    text(c, s, x, y, size, col, a, "bold", anchor)


CAPS = [  # (start, end, line1, line2)
    (0.2, 3.1, "Ask a human", "to carve a coin."),
    (3.3, 6.3, "Ask a machine.", "Perfect. Every time."),
    (6.5, 8.6, "Same coin.", "A million times over."),
    (8.7, 9.8, "So each one", "is worth less."),
    (10.0, 12.3, "But look at this one.", "Crooked. The hand shook."),
    (12.4, 14.6, "Lopsided.", "The mind wandered."),
    (14.7, 16.8, "It doesn't close.", "You rushed the end."),
    (17.0, 19.6, "Nobody else on earth", "would carve this exact coin."),
    (19.8, 22.0, "Not even you,", "if you tried again."),
    (22.2, 24.0, "A machine can copy", "what you make."),
    (24.1, 25.8, "It can't copy", "who made it."),
    (26.0, 30.0, "Perfect is replaceable.", "Build what only you can build."),
]


def captions(c, t):
    for a0, a1, l1, l2 in CAPS:
        if a0 - 0.01 <= t < a1:
            k = ease(seg(t, a0, a0 + 0.3)) * (1 - ease(seg(t, a1 - 0.25, a1))) if a1 < T else ease(seg(t, a0, a0 + 0.3))
            dy = 14 * (1 - eout(seg(t, a0, a0 + 0.35)))
            text(c, l1, 540, 1150 + dy, 48, WHITE, k, "bold", maxw=840)
            text(c, l2, 540, 1215 + dy, 48, (0.78, 0.79, 0.83), k, "bold", maxw=840)


def dust(c, t):
    rnd = np.random.RandomState(4)
    for i in range(40):
        x = (rnd.uniform(0, 1080) + t * rnd.uniform(4, 14)) % 1080
        y = (rnd.uniform(200, 1100) - t * rnd.uniform(3, 9)) % 900 + 200
        c.arc(x, y, rnd.uniform(1, 2.2), 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.08 + 0.05 * math.sin(t + i)); c.fill()


def grid_count(t):
    k = seg(t, 7.0, 8.8)
    return int(round(9 * (1_000_000 / 9) ** ease(k)))


def draw(c, t):
    c.set_source_rgb(*BG); c.paint()
    dust(c, t)
    c.save()
    z = 1 + 0.03 * math.sin(t * 0.9)
    c.translate(540, 640); c.scale(z, z); c.rotate(0.012 * math.sin(t * 0.6)); c.translate(-540, -640)
    # ---------------- 1 the human carves a coin (0 - 3.2), then slides left
    if t < 9.9:
        k = ease(seg(t, 0.0, 2.4))
        mv = ease(seg(t, 3.0, 3.8))
        hx, hy, hR = lerp(CX, 300, mv), CY, lerp(250, 120, mv)
        fade = 1 - ease(seg(t, 6.2, 6.6))
        p = hand_coin(c, hx, hy, hR, k, 1.0, a=fade, inner=t > 2.5)
        if t < 2.5:
            pen(c, p, 1 - seg(t, 2.3, 2.6), 0.5 + 0.1 * math.sin(t * 3))
        elif t >= 2.4:
            ia = ease(seg(t, 2.4, 2.9))
            if ia < 1:
                glow(c, hx, hy, hR * 1.3, GOLD, 0.2 * (1 - ia))
        mono(c, "HUMAN", hx, hy + hR + 55, 26, DIM, ease(seg(t, 1.6, 2.2)) * fade)
        # ---------------- 2 the machine stamps one (3.3 - 6.4)
        if t >= 3.3:
            mx, my, mR = 780, CY, 120
            STAMPS = [3.5, 4.5, 5.15, 5.8]
            s0 = max([x for x in STAMPS if x <= t], default=3.5)
            dur = 0.9 if s0 == 3.5 else 0.6
            press = seg(t, s0, s0 + dur)
            py = lerp(250, my - mR - 10, eout(seg(press, 0, 0.5))) if press < 0.55 else lerp(my - mR - 10, 250, ease(seg(press, 0.6, 1)))
            for x in STAMPS[1:]:
                fk = seg(t, x + 0.3, x + 0.7)
                if 0 < fk < 1:
                    glow(c, mx, my, 240, BLUE, 0.45 * (1 - fk))
            ma = 1 - ease(seg(t, 6.0, 6.4))
            if t < 6.4:
                c.set_source_rgba(*BLUE, 0.6 * (1 - seg(t, 6.0, 6.4))); c.set_line_width(4)
                rr(c, mx - 135, py - 60, 270, 60, 8); c.stroke()
                c.move_to(mx, py - 60); c.line_to(mx, 140); c.stroke()
            if t >= 3.9:
                k2 = eob(seg(t, 3.9, 4.25))
                machine_coin(c, mx, my, mR * k2, ma, cross=t > 4.6)
                if t > 4.6:
                    sx_ = mx - mR + 2 * mR * ((t - 4.6) * 0.8 % 1)
                    hh = math.sqrt(max(0, mR * mR - (sx_ - mx) ** 2))
                    c.set_source_rgba(*BLUE, 0.9 * ma); c.set_line_width(3); c.move_to(sx_, my - hh); c.line_to(sx_, my + hh); c.stroke()
                    glow(c, sx_, my, 60, BLUE, 0.25 * ma)
                glow(c, mx, my, 220, BLUE, 0.35 * (1 - seg(t, 3.9, 4.6)))
            mono(c, "MACHINE", mx, my + mR + 55, 26, DIM, ease(seg(t, 4.2, 4.6)) * ma)
            mono(c, "ERROR 0", mx, my + mR + 92, 24, BLUE, ease(seg(t, 4.8, 5.2)) * ma)
        # ---------------- 3 copies (6.4 - 9.8)
        if t >= 6.3:
            n_side = 3 if t < 7.0 else int(lerp(3, 30, ease(seg(t, 7.0, 8.8))))
            gw = lerp(360, 700, ease(seg(t, 6.4, 8.8)))
            gx, gy = lerp(780, 540, ease(seg(t, 6.6, 7.4))), lerp(CY, 600, ease(seg(t, 6.6, 7.4)))
            step = gw / n_side; r = step * 0.38
            appear = seg(t, 6.3, 6.9)
            ga = 1 - ease(seg(t, 9.5, 9.95))
            for i in range(n_side):
                for j in range(n_side):
                    idx = i * n_side + j
                    if n_side == 3 and idx / 9 > appear:
                        continue
                    x = gx - gw / 2 + step * (j + 0.5); y = gy - gw / 2 + step * (i + 0.5)
                    c.set_source_rgba(*BLUE, 0.75 * ga); c.set_line_width(max(0.8, min(3.0, r / 10)))
                    c.arc(x, y, r, 0, 2 * math.pi); c.stroke()
            mono(c, f"{grid_count(t):,}", gx, gy + gw / 2 + 70, 54, WHITE, ease(seg(t, 6.6, 7.0)) * ga)
            mono(c, "IDENTICAL COPIES", gx, gy + gw / 2 + 112, 22, DIM, ease(seg(t, 6.6, 7.0)) * ga)
            if t >= 8.7:
                k3 = eob(seg(t, 8.7, 9.05)) * ga
                c.save(); c.translate(540, 600); c.scale(max(0.01, k3), max(0.01, k3))
                c.set_source_rgba(0.06, 0.06, 0.08, 0.92); rr(c, -230, -48, 460, 96, 20); c.fill()
                c.set_source_rgba(*BLUE, 1); c.set_line_width(3); rr(c, -230, -48, 460, 96, 20); c.stroke()
                text(c, "WORTH $0.01 EACH", 0, 14, 40, BLUE, 1, "bold")
                c.restore()
    # ---------------- 4 zoom on the human coin: three flaws (9.9 - 16.9)
    if 9.8 <= t < 17.0:
        ka = ease(seg(t, 9.8, 10.4)) * (1 - ease(seg(t, 16.7, 17.0)))
        R = lerp(160, 260, eout(seg(t, 9.8, 10.6)))
        zg = ease(seg(t, 14.7, 15.6))       # zoom towards the gap
        c.save()
        c.rectangle(0, 160, 1080, 900); c.clip()
        c.translate(CX, lerp(CY, 470, zg)); s = lerp(1.0, 1.7, zg); c.scale(s, s)
        c.translate(-CX, -lerp(CY, CY - R * 0.95, zg))
        # faint perfect reference circle
        c.set_source_rgba(*BLUE, 0.28 * ka); c.set_line_width(2); c.set_dash([8, 10])
        c.arc(CX, CY, R, 0, 2 * math.pi); c.stroke(); c.set_dash([])
        hand_coin(c, CX, CY, R, 1.0, 1.0, a=ka, lw=3.5)
        # crooked: deviation ticks
        dk = ease(seg(t, 10.4, 11.4)) * (1 - ease(seg(t, 12.2, 12.6)))
        if dk > 0:
            for i in range(72):
                th = 2 * math.pi * i / 72
                if abs(((th - TH0 + math.pi) % (2 * math.pi)) - math.pi) < 0.2:
                    continue
                if i / 72 > dk:
                    break
                d = (wob(th, 1.0) - 1) * R * (1 + 0.5 * math.sin(t * 5 + i * 0.7))
                x0, y0 = CX + math.cos(th) * R, CY + math.sin(th) * R
                x1, y1 = CX + math.cos(th) * (R + d * 2.2), CY + math.sin(th) * (R + d * 2.2)
                c.set_source_rgba(*ORANGE, 0.85 * ka); c.set_line_width(2.5); c.move_to(x0, y0); c.line_to(x1, y1); c.stroke()
            mono(c, "DEVIATION +/- 4%", CX, CY - R - 70, 26, ORANGE, dk * ka)
            ia = t * 4.2
            glow(c, CX + math.cos(ia) * R * wob(ia, 1.0), CY + math.sin(ia) * R * wob(ia, 1.0), 110, ORANGE, 0.55 * dk * ka)
        # lopsided: two radii
        lk = ease(seg(t, 12.4, 13.0)) * (1 - ease(seg(t, 14.4, 14.8)))
        if lk > 0:
            c.set_source_rgba(*ORANGE, 0.8 * lk * ka); c.set_line_width(2)
            ra = R * wob(0.0, 1.0); rb = R * wob(math.pi / 2, 1.0)
            c.new_path(); c.move_to(CX, CY); c.line_to(CX + ra * ease(seg(t, 12.4, 12.9)), CY); c.stroke()
            c.set_source_rgba(*ORANGE, 0.8 * lk * ka); c.set_line_width(2)
            c.new_path(); c.move_to(CX, CY); c.line_to(CX, CY + rb * ease(seg(t, 12.6, 13.1))); c.stroke()
            sa = 0.4 + (t - 12.6) * 2.4
            rs = R * wob(sa, 1.0)
            if t > 13.1:
                c.set_source_rgba(1, 1, 1, 0.8 * lk * ka); c.set_line_width(2)
                c.new_path(); c.move_to(CX, CY); c.line_to(CX + math.cos(sa) * rs, CY + math.sin(sa) * rs); c.stroke()
                c.arc(CX + math.cos(sa) * rs, CY + math.sin(sa) * rs, 7, 0, 2 * math.pi); c.fill()
                mono(c, f"{rs:.0f}", CX + math.cos(sa) * (rs + 40), CY + math.sin(sa) * (rs + 40) + 8, 24, WHITE, lk * ka)
            c.set_source_rgba(*ORANGE, 0.8 * lk * ka); c.arc(CX, CY, 6, 0, 2 * math.pi); c.fill()
            mono(c, f"R {ra:.0f}", CX + ra / 2, CY - 18, 26, ORANGE, lk * ka)
            mono(c, f"R {rb:.0f}", CX + 16, CY + rb / 2, 26, ORANGE, lk * ka, "l")
        # the gap
        gk = ease(seg(t, 15.3, 15.8))
        if gk > 0:
            th1 = TH0 + 2 * math.pi - 0.32
            pa = (CX + math.cos(TH0) * R * wob(TH0, 1.0), CY + math.sin(TH0) * R * wob(TH0, 1.0))
            pb = (CX + math.cos(th1) * R * (wob(th1, 1.0) + 0.05), CY + math.sin(th1) * R * (wob(th1, 1.0) + 0.05))
            c.set_source_rgba(*ORANGE, gk * ka); c.set_line_width(1.5)
            c.move_to(pb[0], pb[1] - 18); c.line_to(pb[0], pb[1] - 30); c.line_to(pa[0], pb[1] - 30); c.line_to(pa[0], pa[1] - 18); c.stroke()
            mono(c, "GAP 26 PX", (pa[0] + pb[0]) / 2, pb[1] - 44, 15, ORANGE, gk * ka)
            glow(c, (pa[0] + pb[0]) / 2, (pa[1] + pb[1]) / 2, 40 * (1 + 0.2 * math.sin(t * 6)), ORANGE, 0.35 * gk * ka)
        c.restore()
        if zg > 0:
            import cairocffi as cairo
            g = cairo.LinearGradient(0, 880, 0, 1062); g.add_color_stop_rgba(0, *BG, 0); g.add_color_stop_rgba(1, *BG, zg)
            c.set_source(g); c.rectangle(0, 880, 1080, 190); c.fill()
    # ---------------- 5 nobody else (17.0 - 19.7): eight different hand coins orbit
    if 16.9 <= t < 22.1:
        ka = ease(seg(t, 16.9, 17.4))
        R = lerp(260, 130, ease(seg(t, 16.9, 17.6))) if t < 19.7 else lerp(130, 230, ease(seg(t, 19.7, 20.3)))
        out = 1 - ease(seg(t, 21.8, 22.1))
        hand_coin(c, CX, CY, R, 1.0, 1.0, a=ka * out, lw=3.2)
        if t < 19.9:
            oa = 1 - ease(seg(t, 19.5, 19.9))
            c.set_source_rgba(*INK, 0.12 * oa); c.set_line_width(1.5); c.arc(CX, CY, 300, 0, 2 * math.pi); c.stroke()
            for i in range(8):
                ap = eob(seg(t, 17.3 + i * 0.18, 17.7 + i * 0.18))
                if ap <= 0:
                    continue
                ang = 2 * math.pi * i / 8 + t * 0.25
                x, y = CX + math.cos(ang) * 300, CY + math.sin(ang) * 300
                hand_coin(c, x, y, 52 * ap, 1.0, 2.3 + i * 1.37, a=oa * ka, lw=2.2, inner=False, end_drift=0.04 + 0.03 * (i % 3))
        # ---------------- 6 not even you (19.8 - 22.1): the pen tries again
        if t >= 20.2:
            k = ease(seg(t, 20.2, 21.6))
            p = hand_coin(c, CX + 8, CY + 6, 228, k, 4.1, col=(0.7, 0.72, 0.78), a=0.8 * out, lw=2.5, inner=False, end_drift=0.09)
            pen(c, p, (1 - seg(t, 21.5, 21.8)) * out, 0.5)
            mono(c, "ATTEMPT 2: NO MATCH", CX, CY + 330, 26, ORANGE, ease(seg(t, 21.0, 21.4)) * out)
    # ---------------- 7 copy what you make (22.1 - 26.0): two busts
    if t >= 22.0:
        ka = ease(seg(t, 22.0, 22.5))
        mv = ease(seg(t, 25.9, 26.8))
        lx = lerp(330, 540, mv); hr = lerp(95, 130, mv)
        def bust(x, hy, r, col, a, hand=True, seed=1.0):
            sh_y = hy + r + 70
            c.set_source_rgba(*col, 0.85 * a); c.set_line_width(3)
            c.move_to(x - r * 0.35, hy + r * 0.95); c.curve_to(x - r * 0.35, sh_y, x - r * 0.4, sh_y, x - r * 1.6, sh_y + 30)
            c.curve_to(x - r * 1.9, sh_y + 45, x - r * 1.95, sh_y + 90, x - r * 1.95, sh_y + 170)
            c.move_to(x + r * 0.35, hy + r * 0.95); c.curve_to(x + r * 0.35, sh_y, x + r * 0.4, sh_y, x + r * 1.6, sh_y + 30)
            c.curve_to(x + r * 1.9, sh_y + 45, x + r * 1.95, sh_y + 90, x + r * 1.95, sh_y + 170); c.stroke()
            if hand:
                hand_coin(c, x, hy, r, 1.0, seed, col=col, a=a, lw=3.0)
            else:
                machine_coin(c, x, hy, r, a)
        hy = 560 + 8 * math.sin(t * 1.3) * seg(t, 25.5, 26.5)
        # gold scribble inside the human head (someone was actually there)
        sk = ease(seg(t, 24.1, 25.6))
        if sk > 0:
            glow(c, lx, hy, hr * 1.8, GOLD, 0.3 * sk)
            c.set_source_rgba(*GOLD, 0.8 * sk); c.set_line_width(1.6)
            n = int(160 * sk)
            for i in range(n):
                th = i * 0.55 + t * 0.5; rr_ = hr * 0.8 * (0.2 + 0.8 * ((i * 37) % 100) / 100)
                p = (lx + math.cos(th) * rr_ * (1 + 0.1 * math.sin(i)), hy + math.sin(th) * rr_)
                (c.move_to if i == 0 else c.line_to)(*p)
            c.stroke()
        bust(lx, hy, hr, GOLD if t > 24.1 else INK, ka)
        tag = "1 OF 1"
        mono(c, tag, lx, hy + hr + 300 if mv < 1 else hy + hr + 300, 30, GOLD, ease(seg(t, 24.3, 24.7)) * (1 - ease(seg(t, 26.0, 26.4))))
        # the machine twin: copies stack behind it
        ra = ka * (1 - ease(seg(t, 25.8, 26.4)))
        if ra > 0:
            cp = int(lerp(1, 6, ease(seg(t, 22.6, 23.8))))
            for j in range(cp - 1, -1, -1):
                bust(750 + j * 9, hy - j * 9, 95, BLUE, ra * (1 if j == 0 else 0.25), hand=False)
            mono(c, f"COPY 1:1  x{[1, 10, 100, 1000, 10000, 100000][cp - 1]:,}", 750, hy + 395, 26, BLUE, ra * ease(seg(t, 22.5, 22.9)))
        # ---------------- 8 end: SOLD + the ask (26.0 - 30)
        if t >= 26.6:
            k = eob(seg(t, 26.6, 27.0))
            c.save(); c.translate(lx + hr * 1.25, hy - hr * 0.95); c.rotate(-0.22); c.scale(max(0.01, k), max(0.01, k))
            c.set_source_rgba(0.08, 0.07, 0.04, 0.95); rr(c, -95, -38, 190, 76, 10); c.fill()
            c.set_source_rgba(*GOLD, 1); c.set_line_width(4); rr(c, -95, -38, 190, 76, 10); c.stroke()
            text(c, "SOLD", 0, 16, 44, GOLD, 1, "bold")
            c.restore()
            glow(c, lx, hy, 260 * (1 + 0.15 * math.sin(t * 3)), GOLD, 0.22 * k)
            for q in range(10):
                u = ((t - 26.6) * 0.35 + q / 10) % 1
                ang = q * 2.4
                c.arc(lx + math.cos(ang) * (hr + 30 + 160 * u), hy + math.sin(ang) * (hr + 30 + 160 * u), 3, 0, 2 * math.pi)
                c.set_source_rgba(*GOLD, 0.7 * (1 - u) * k); c.fill()
        if t >= 27.6:
            pa = ease(seg(t, 27.6, 28.0))
            c.set_source_rgba(1, 1, 1, 0.95 * pa); rr(c, 290, 1290, 500, 70, 35); c.fill()
            text(c, "SEND THIS TO A MAKER", 540, 1336, 30, (0.08, 0.08, 0.1), pa, "bold")
    c.restore()
    captions(c, t)


EP = {"seconds": T, "draw": draw, "music": "m05_ambient_piano.mp3", "music_vol": 0.55, "mark": "",
      "sfx": [(0.1, "whoosh", 0.05), (4.0, "stomp", 0.10), (6.5, "coins_pour", 0.06), (8.75, "coin", 0.06),
              (9.9, "whoosh", 0.06), (15.3, "whoosh", 0.05), (17.3, "coin", 0.04), (20.2, "whoosh", 0.04),
              (22.6, "coin", 0.04), (26.6, "register", 0.09)]}

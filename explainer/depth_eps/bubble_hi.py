"""XAU Explained Hindi: remake of @wot.daily DhA4Fy9l9it ("Everyone laughed when he didn't buy", the bubble).
Same script structure, our own words and characters (Aman behind the rope, stick traders on a glass price tower,
Bear at the crash), 3D camera, ElevenLabs SFX."""
import math, random
import numpy as np
import cairocffi as cairo
import depth3d as D

clamp, ease, eout, eob, seg, rr, text, font, pill = D.clamp, D.ease, D.eout, D.eob, D.seg, D.rr, D.text, D.font, D.pill
GOLD, UP, DN, WHITE, MUTED, INK = D.GOLD, D.UP, D.DN, D.WHITE, D.MUTED, D.INK
BH = 1.02           # block pitch
AMAN = (-4.2, 0, 2.6)
FIELD = (15.0, 0, -9.0)

CAP = [
    "Sab hanse, jab Aman ne nahi khareeda.",
    "Pehle buyer ne ek share ke das dollar diye. Agle ne bees. Phir tees.",
    "Kisi ne nahi poochha, iski asli keemat kya hai.",
    "Har koi bas isliye khareed raha tha, kyunki agla aur zyada dega.",
    "Aur price? Bas woh, jo aakhri buyer ne diya.",
    "Phir sabse upar wala bechne mudta hai. Par khareedne wala koi nahi bacha.",
    "Toh price tab tak girta hai, jab tak koi khareedne ko taiyaar na ho. Yahi hai bubble.",
    "Par dhyan do: top pe koi ghanti nahi bajti. Chaalees bade boom mein, lagbhag aadhe crash hue.",
    "Aur jisne nahi khareeda, woh baaki ki tezi chook gaya. Save karo, dost ko share karo.",
]


def orbit(a, r, y, c=(0, 5, 0)):
    return (c[0] + r * math.sin(a), y, c[2] + r * math.cos(a))


def cam(b, f, w):
    L = D.lerp3
    if b == 0:
        a = 0.32 + 0.22 * ease(f)
        return orbit(a, 15 - 2 * ease(f), 3.4), (-2.3, 4.0, 1.0), 58
    if b == 1:
        k = ease(f); return L((5.4, 1.8, 9.6), (4.4, 2.8, 8.4), k), L((0.3, 1.3, 0), (0.3, 2.2, 0), k), 50
    if b == 2:
        k = ease(f); return L((4.2, 3.0, 8.2), (4.4, 6.2, 8.8), k), L((0, 3.0, 0), (0, 6.0, 0), k), 50
    if b == 3:
        a = 0.55 + 0.5 * ease(f); return orbit(a, 9.5, 7.0, (0.6, 6, 0)), (0.6, 6.2, 0), 52
    if b == 4:
        k = ease(f); return L((0.2, 8.4, 6.6), (-0.4, 8.2, 5.2), k), (-1.6, 8.0, 0.4), 46
    if b == 5:
        k = ease(seg(f, 0.3, 0.85))
        return L((3.2, 11.8, 5.2), (5.0, 9.0, 8.5), k), L((0.8, 10.3, 0), (1.8, 2.5, 1.6), k), 50
    if b == 6:
        k = ease(f); return L((7, 5.2, 13), (5.6, 4.0, 10.5), k), (-0.6, 3.2, 0.5), 54
    if b == 7:
        k = ease(seg(f, w("chaalees") - 0.08, w("chaalees") + 0.1))
        p = L((2.2, 9.6, 6.2), (FIELD[0] + 1, 14.0, FIELD[2] + 13), k)
        t = L((0, 10.0, 0), (FIELD[0], 1.8, FIELD[2]), k)
        return p, t, 50 + 4 * k
    k = ease(f)
    return L((0.2, 2.4, 9.0), (-1.4, 2.0, 7.6), k), L((-3.4, 1.3, 2.4), (-3.9, 1.2, 2.5), k), 46


def appear_times(x):
    return [x.wat(1, "buyer"), x.wat(1, "bees"), x.wat(1, "tees"), x.at(2, 0.12), x.at(2, 0.32), x.at(2, 0.52),
            x.at(3, 0.18), x.at(3, 0.48), x.at(5, 0.02), x.at(5, 0.12)]


def fall_times(x):
    return {i: x.at(6, 0.06 + (9 - i) * 0.075) for i in range(4, 10)}


def bell(c, sx, sy, s, k, T, crossed=0.0):
    if k <= 0:
        return
    c.save(); c.translate(sx, sy); c.scale(s * eob(k), s * eob(k)); c.rotate(0.05 * math.sin(T * 2))
    c.set_source_rgba(0.5, 0.4, 0.2, 1); c.set_line_width(5); c.move_to(0, -150); c.line_to(0, -95); c.stroke()
    c.move_to(-70, 40); c.curve_to(-70, -40, -45, -95, 0, -95); c.curve_to(45, -95, 70, -40, 70, 40); c.line_to(85, 55); c.line_to(-85, 55); c.close_path()
    g = cairo.LinearGradient(-80, 0, 80, 0); g.add_color_stop_rgb(0, 0.7, 0.48, 0.1); g.add_color_stop_rgb(0.4, 1.0, 0.86, 0.4); g.add_color_stop_rgb(1, 0.6, 0.4, 0.08)
    c.set_source(g); c.fill()
    c.arc(0, 66, 14, 0, 2 * math.pi); c.set_source_rgb(0.6, 0.42, 0.1); c.fill()
    if crossed > 0:
        q = eout(crossed); c.set_line_width(16); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.set_source_rgba(*DN, 1)
        c.move_to(-110, -120); c.line_to(-110 + 220 * q, -120 + 220 * q); c.stroke()
        if q > 0.5:
            q2 = (q - 0.5) * 2; c.move_to(110, -120); c.line_to(110 - 220 * q2, -120 + 220 * q2); c.stroke()
    c.restore()


def card(c, lines, y, k, cols=None, size=64, bg=(0.02, 0.02, 0.05)):
    if k <= 0:
        return
    sc = eob(k)
    font(c, size, "anton"); w = max(c.text_extents(l)[4] for l in lines) + 70
    h = len(lines) * size * 1.25 + 40
    c.save(); c.translate(540, y); c.scale(sc, sc)
    rr(c, -w / 2, -h / 2, w, h, 26); c.set_source_rgba(*bg, 0.92 * min(1, k)); c.fill_preserve()
    c.set_source_rgba(*GOLD, 0.8 * min(1, k)); c.set_line_width(3); c.stroke()
    for i, l in enumerate(lines):
        col = (cols or [WHITE] * 9)[i]
        text(c, l, 0, -h / 2 + 20 + size * 1.25 * (i + 0.5) + size * 0.36, size, col, min(1, k), "anton")
    c.restore()


def hud_price(c, val, col, sub="PRICE", a=1.0):
    rr(c, 60, 210, 330, 128, 22); c.set_source_rgba(0.02, 0.02, 0.05, 0.85 * a); c.fill_preserve()
    c.set_source_rgba(*col, 0.85 * a); c.set_line_width(3); c.stroke()
    text(c, sub, 225, 252, 26, MUTED, a)
    text(c, f"${val:,.0f}", 225, 318, 62, col, a, "anton")


def scene(x):
    T, b, f, ws = x.T, x.b, x.f, x.ws
    apt = appear_times(x); fts = fall_times(x)
    crashed = b >= 6
    rng = random.Random(4)
    # -------- price tower
    top_price = 0
    for i in range(10):
        t0 = apt[i]
        if b == 0:
            k = 1.0
        else:
            k = clamp((T - t0) / 0.45) if T >= t0 else 0
        if k <= 0:
            continue
        yy = i * BH + 4.0 * (1 - eob(k))
        col = UP; a = 1.0; xx = 0.0; zz = 0.0
        if (b == 0 or T >= t0) and not (crashed and b > 0 and i in fts and T >= fts[i] + 0.15):
            top_price = max(top_price, 10 * (i + 1))
        if crashed and b > 0:
            if i in fts:
                q = clamp((T - fts[i]) / 0.9)
                col = D.mix(UP, DN, clamp((T - fts[i] + 0.25) / 0.25))
                if q > 0:
                    side = 1 if i % 2 else -1
                    xx = side * 3.5 * q; yy = yy - (yy + 0.5) * q * q; zz = 1.5 * q
                    a = 1 - clamp((q - 0.7) / 0.3)
                    if a <= 0.02:
                        continue
            else:
                col = D.mix(UP, DN, 0.85 * clamp((T - x.at(6, 0.5)) / 0.4))
        x.box(x=xx, y=yy, z=zz, w=2.0, h=1.0, d=2.0, col=col, a=a, label=f"${10 * (i + 1)}", glow=0.6)
        # ledge + buyer standing on it
        if not (crashed and b > 0 and i in fts and T > fts[i]):
            x.box(x=1.6, y=i * BH - 0.05, z=0.25, w=1.1, h=0.07, d=1.3, col=(0.55, 0.45, 0.2), glass=False, reflect=False)
            pose = "stand"
            if b == 0:
                pose = "point" if i % 3 == 0 else "laugh"
            elif T - t0 < 0.6:
                pose = "climb"
            elif b == 3:
                pose = "point"
            elif b == 5 and i == 9:
                pose = "sell"
            elif b >= 6:
                pose = "panic" if b == 6 else "stand"
            elif b in (1, 2):
                pose = "cheer" if T - t0 < 1.6 else "stand"
            x.fig((1.6, i * BH + 0.02, 0.3), 0.8, col=UP if not crashed else D.mix(UP, DN, 0.6), face=-1 if b == 0 else 1, pose=pose, ph=i * 0.37)
            if b in (1, 2) and T - t0 < 2.2:
                kk = clamp((T - t0 - 0.3) / 0.3)
                x.sign((1.5, i * BH + 1.2, 0.5), lambda c, sx, sy, s, kk=kk, i=i: pill(c, f"PAID ${10 * (i + 1)}", sx, sy, kk, GOLD, INK, int(30 * s), 14))
    x.top_price = top_price
    # -------- Aman behind the velvet rope
    x.box(x=-4.2, y=0, z=2.6, w=0.9, h=0.55, d=0.7, col=(0.45, 0.30, 0.15), glass=False)  # crate
    for px_ in (-3.0, -5.4):
        x.box(x=px_, y=0, z=3.6, w=0.12, h=0.9, d=0.12, col=GOLD, glass=False)
    def rope(c, sx, sy, s):
        p0, p1 = x.cam.proj((-3.0, 0.82, 3.6)), x.cam.proj((-5.4, 0.82, 3.6))
        if p0 and p1:
            mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2 + 30 * s
            c.move_to(p0[0], p0[1]); c.curve_to(mx, my, mx, my, p1[0], p1[1]); c.set_source_rgba(0.75, 0.08, 0.15, 1); c.set_line_width(max(3, 9 * s)); c.stroke()
    x.sign((-4.2, 0.8, 3.6), rope)
    ax = (-4.2, 0.55, 2.6)
    aexpr = "happy"
    if b == 0:
        aexpr = "confused"
    elif b >= 6 and b < 8:
        aexpr = "proud"
    elif b == 8:
        aexpr = "worried" if f > 0.05 else "proud"
    x.fig(ax, 1.25, who="aman", pose="idle", expr=aexpr)
    if b in (0, 8):
        x.sign((-3.9, 2.35, 2.8), lambda c, sx, sy, s: pill(c, "NAHI KHAREEDA", sx, sy, 1.0, (0.35, 0.55, 1.0), WHITE, int(30 * s), 14))
    # laughing crowd at the base in the hook
    if b == 0:
        for j in range(5):
            x.fig((-0.5 + j * 0.7, 0, 2.6 + (j % 2) * 0.5), 0.85, col=UP, face=-1, pose="laugh" if j % 2 else "point", ph=j * 0.5)
    # -------- beat overlays
    if b == 2:
        k1 = seg(f, 0.15, 0.3); k2 = seg(f, ws("nahi"), ws("nahi") + 0.1)
        x.hud(lambda c: (pill(c, "ASLI KEEMAT?", 540, 450, k1, WHITE, INK, 52, 24),
                         pill(c, "KISI NE NAHI POOCHHA", 540, 560, k2, DN, WHITE, 42, 20)))
    if b == 3:
        def arrows(c, sx, sy, s):
            kk = seg(f, 0.1, 0.8)
            for i in range(7):
                p0 = x.cam.proj((2.25, i * BH + 0.6, 0.3)); p1 = x.cam.proj((2.25, (i + 1) * BH + 0.4, 0.3))
                ki = clamp(kk * 7 - i)
                if p0 and p1 and ki > 0 and x.T > apt[i + 1]:
                    ex = p0[0] + (p1[0] - p0[0]) * ki; ey = p0[1] + (p1[1] - p0[1]) * ki
                    c.set_dash([10, 8]); c.move_to(p0[0] + 26, p0[1]); c.curve_to(p0[0] + 70, p0[1], ex + 70, ey, ex + 26, ey)
                    c.set_source_rgba(*GOLD, 0.95); c.set_line_width(4); c.stroke(); c.set_dash([])
                    c.move_to(ex + 26, ey); c.line_to(ex + 42, ey - 10); c.line_to(ex + 42, ey + 10); c.close_path(); c.fill()
            pill(c, "AGLA ZYADA DEGA", 540, 450, seg(f, ws("agla") - 0.05, ws("agla") + 0.08), GOLD, INK, 48, 22)
        x.sign((3.2, 7.6, 0.3), arrows)
    if b == 4:
        k1 = seg(f, 0.05, 0.18); k2 = seg(f, ws("jo"), ws("jo") + 0.1)
        def hang(c, sx, sy, s):
            if k1 <= 0:
                return
            sw = 0.06 * math.sin(x.T * 1.7)
            c.save(); c.translate(sx, sy - 160 * s); c.rotate(sw); c.scale(s, s)
            c.set_source_rgba(0.6, 0.6, 0.65, 1); c.set_line_width(3)
            c.move_to(-120, 0); c.line_to(-120, -260); c.move_to(120, 0); c.line_to(120, -260); c.stroke()
            rr(c, -230, 0, 460, 230 * eob(k1), 18); c.set_source_rgba(0.96, 0.94, 0.88, 1); c.fill()
            if k1 > 0.6:
                text(c, "LAST PRICE", 0, 52, 36, (0.3, 0.3, 0.35))
                text(c, "$80", 0, 140, 92, (0.08, 0.5, 0.3), 1, "anton")
                if k2 > 0:
                    text(c, "JO AAKHRI BUYER NE DIYA", 0, 200, 26, (0.75, 0.2, 0.2), k2)
            c.restore()
        x.sign((-1.7, 8.0, 0.4), hang)
    if b == 5:
        kq = seg(f, ws("koi") - 0.05, ws("koi") + 0.08)
        x.sign((1.4, 10.3, 1.6), lambda c, sx, sy, s: pill(c, "FOR SALE: $100", sx, sy, seg(f, ws("bechne") - 0.05, ws("bechne") + 0.1), DN, WHITE, int(34 * s), 18))
        for px_ in (3.2, 6.2):
            x.box(x=px_, y=0, z=2.2, w=0.1, h=0.8, d=0.1, col=GOLD, glass=False)
        x.hud(lambda c: pill(c, "BUYERS IN LINE: 0", 540, 450, kq, WHITE, DN, 46, 22))
    if b == 6:
        x.flash = max(0, 1 - f * 6) + max(0, 1 - abs(f - ws("bubble")) * 14) * 0.8
        x.shake = 1.0 * clamp(1 - abs(f - 0.3) * 2.5)
        if f > 0.45:
            x.fig((0.4, 0, 2.7), 0.85, col=(0.4, 0.6, 1.0), pose="walk", ph=0.2)
            x.sign((0.4, 1.25, 2.7), lambda c, sx, sy, s: pill(c, "BUYER @ $40", sx, sy, seg(f, 0.55, 0.65), (0.4, 0.6, 1.0), WHITE, int(30 * s), 14))
        x.fig((-1.8, 0, 2.0), 1.3, who="bear", pose="slam", expr="angry", face=1)
    if b == 7:
        kb = 1 - seg(f, ws("chaalees") - 0.05, ws("chaalees") + 0.05)
        x.sign((0, 10.4, 0), lambda c, sx, sy, s: (bell(c, sx, sy, s * 0.9, kb * seg(f, 0.03, 0.12), x.T, seg(f, ws("ghanti"), ws("ghanti") + 0.12)),
                                                  pill(c, "KOI GHANTI NAHI", sx, sy + 140 * s, kb * seg(f, ws("ghanti"), ws("ghanti") + 0.1), DN, WHITE, int(34 * s), 16)))
    if b >= 7:
        kf = seg(x.T, x.wat(7, "chaalees") - 0.3, x.wat(7, "chaalees") + 1.4)
        tcr = x.wat(7, "crash")
        rnd = random.Random(11)
        reds = set(rnd.sample(range(40), 20))
        for i in range(40):
            cx = FIELD[0] + (i % 5 - 2) * 1.7; cz = FIELD[2] + (i // 5 - 3.5) * 1.7
            hh = 1.2 + rnd.random() * 3.2
            ki = clamp(kf * 1.6 - (i / 40) * 0.6)
            h = hh * eout(ki); col = UP
            if i in reds:
                q = clamp((x.T - tcr - (i % 7) * 0.05) / 0.5)
                h = h * (1 - 0.82 * eout(q)); col = D.mix(UP, DN, clamp(q * 3))
            elif b == 8:
                h = h * (1 + 0.35 * ease(f))
            if h > 0.02:
                x.box(x=cx, y=0, z=cz, w=1.0, h=h, d=1.0, col=col, glow=0.3, reflect=False)
    # -------- HUD
    def hud(c):
        if b in (1, 2, 3, 4, 5, 6):
            val = x.top_price
            hud_price(c, val, DN if b == 6 else UP, "PRICE" if b != 6 else "PRICE FALLING")
            text(c, "Sirf education ke liye", 225, 368, 20, MUTED, 0.8)
        if b == 6:
            k = seg(f, ws("bubble"), ws("bubble") + 0.08)
            if k > 0:
                c.save(); c.translate(540, 760); c.rotate(-0.08); c.scale(eob(k), eob(k))
                rr(c, -260, -80, 520, 160, 20); c.set_source_rgba(*DN, 0.95); c.fill()
                c.set_source_rgba(1, 1, 1, 0.9); c.set_line_width(5); rr(c, -248, -68, 496, 136, 14); c.stroke()
                text(c, "BUBBLE", 0, 42, 120, WHITE, 1, "anton"); c.restore()
        if b == 7:
            k1 = seg(f, ws("chaalees") + 0.05, ws("chaalees") + 0.15); k2 = seg(f, ws("crash"), ws("crash") + 0.1)
            if k1 > 0:
                pill(c, "40 BADE BOOM", 300, 270, k1, UP, INK, 40, 22)
                pill(c, "~20 CRASH", 760, 270, k2, DN, WHITE, 40, 22)
                text(c, "Study: Greenwood, Shleifer & You (2019)", 540, 360, 22, MUTED, k1)
        if b == 8:
            k1 = seg(f, 0.04, 0.14) * (1 - seg(f, ws("save") - 0.06, ws("save")))
            card(c, ["BAAKI 20 AUR UPAR GAYE", "TOP KOI NAHI JAANTA"], 330, k1, [UP, GOLD], 56)
            ks = seg(f, ws("save") - 0.02, ws("save") + 0.08)
            if ks > 0:
                card(c, ["SAVE + SHARE"], 1100, ks, [GOLD], 96)
    x.hud(hud)


EP = {
    "voice": "bubble_hi",
    "cap": CAP,
    "hook": ["$10 SE $100... PHIR 0 BUYERS", "KAUN SAHI THA?"],
    "cam": cam,
    "scene": scene,
    "music": "m01_tense_cinematic.mp3",
    "sfx": [(0, 0.0, "thunder", 0.8), (0, 0.15, "laugh", 0.7),
            (1, 0.0, "whoosh", 0.6), (1, "buyer", "coin", 0.8), (1, "bees", "coin", 0.8), (1, "tees", "coin", 0.8),
            (2, 0.1, "coin", 0.5), (2, 0.3, "coin", 0.5), (2, 0.5, "coin", 0.5),
            (3, 0.0, "whoosh", 0.5), (3, 0.16, "stomp", 0.5), (3, 0.46, "stomp", 0.5),
            (4, 0.0, "whoosh", 0.5), (5, 0.0, "coin", 0.5), (5, 0.1, "coin", 0.5),
            (6, 0.0, "thunder", 0.9), (6, 0.08, "crash", 0.9), (6, "bubble", "crash", 0.7),
            (7, "chaalees", "whoosh", 0.6), (7, "crash", "crash", 0.6), (8, 0.0, "whoosh", 0.4), (8, "save", "coin", 0.7)],
}

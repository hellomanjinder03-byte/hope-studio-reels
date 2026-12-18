"""THE SMARTEST SCAM: remake of @investinganimations DgYHdh0oNOO (722K views, 13.7K shares) with our own characters and wording.
Math: 1,024 people, half told green, half red; the wrong half drops each day; 1024 / 2^10 = 1 man left after 10 days.
NOVA is a made up ticker. No real people."""
import math
from mk import *

LINES = ["This might be the smartest scam ever. A stranger sent him fifty thousand dollars, for a few text messages.",
         "Day one. Matt texts 1,024 people about one stock.",
         "Half are told it closes green. Half are told red.",
         "It closes red. The green half never hears from him again.",
         "Next day, he splits the 512 who are left. Same trick.",
         "Every day, the wrong half disappears. After ten days, one man is left.",
         "To him, Matt has been right ten times in a row. So when Matt asks for fifty grand for the next tip, he pays.",
         "Matt never predicted a thing. He just made sure someone always saw him being right. Send this to the friend who trusts every tip."]

MATT = {"top": hexc("#2A2A30"), "hoodie": False, "lapels": True, "shirt": hexc("#3A3F4E"), "chain": True, "hair": "slick", "hair_col": hexc("#1A1416"), "shades": True}
DAVE = {"top": hexc("#5E7FA8"), "hoodie": False, "shirt": hexc("#DCE3EC"), "hair": "short", "hair_col": hexc("#8A8A8A"), "glasses": True}


def cam(c, lt, d, z0=1.0, z1=1.07, cx=540, cy=900):
    k = ease(lt / max(d, 0.1)); z = lerp(z0, z1, k); c.translate(cx, cy); c.scale(z, z); c.translate(-cx, -cy)


def desk(c, x, y, w, lamp=False, laptop=False, g=0):
    rrect(c, x - w / 2, y - 210, w, 30, 6); c.set_source_rgb(*hexc("#5A4330")); c.fill()
    vgrad(c, x - w / 2 + 20, y - 182, w - 40, 182, hexc("#3E2E22"), hexc("#21180F"))
    c.set_source_rgba(*GOLD, 0.25); c.rectangle(x - w / 2, y - 211, w, 3); c.fill()
    if laptop:
        c.save(); c.translate(x, y - 212)
        c.move_to(-120, 0); c.line_to(-104, -150); c.line_to(104, -150); c.line_to(120, 0); c.close_path(); c.set_source_rgb(*hexc("#3A3D46")); c.fill()
        c.arc(0, -78, 14, 0, 2 * math.pi); c.set_source_rgba(*PAPER, 0.35); c.fill()
        glow(c, 0, -170, 220, hexc("#9FB6E8"), 0.25 + 0.05 * math.sin(g * 3))
        c.restore()
    if lamp:
        lx = x + w / 2 - 70
        c.set_source_rgb(*BRONZE); c.rectangle(lx - 4, y - 360, 8, 150); c.fill()
        c.move_to(lx - 50, y - 350); c.line_to(lx + 50, y - 350); c.line_to(lx + 30, y - 400); c.line_to(lx - 30, y - 400); c.close_path(); c.set_source_rgb(*GOLD); c.fill()
        glow(c, lx, y - 330, 260, GOLD, 0.35)


def home(c, g, dim=1.0):
    vgrad(c, 0, 0, W, H, lerp3(NIGHT, NAVY, 0.2), BASE)
    window(c, 140, 360, 800, 640, g, dim)
    floor(c, 1290)


def office(c, g, dim=1.0):
    vgrad(c, 0, 0, W, H, hexc("#141420"), BASE)
    window(c, 90, 330, 900, 700, g, 0.55 * dim)
    c.set_source_rgba(*BASE, 0.35); c.paint()
    floor(c, 1290)


# ---------- the 1,024 grid: bit k of a square's index = what it was told on day k+1 (0 green, 1 red). Red is always right. ----------
def sq_xy(i):
    x = y = 0
    for b in range(5):
        x = x * 2 + ((i >> (2 * b)) & 1); y = y * 2 + ((i >> (2 * b + 1)) & 1)
    return x, y


SQ = [sq_xy(i) for i in range(1024)]


def grid(c, cx, cy, cell, done, colour_day, fade, a=1.0, hero=0.0):
    """done = days already resolved; colour_day = day whose message is shown (or -1); fade 0..1 = wrong half leaving"""
    def ctr(n):
        pts = [SQ[i] for i in range(1024) if all((i >> d_) & 1 for d_ in range(n))]
        x_a, x_b = min(p[0] for p in pts), max(p[0] for p in pts) + 1; y_a, y_b = min(p[1] for p in pts), max(p[1] for p in pts) + 1
        return (x_a + x_b) / 2, (y_a + y_b) / 2, min(150, 520 / max(x_b - x_a, y_b - y_a))
    ax, ay, zc = ctr(done)
    if colour_day == done and fade > 0:
        bx, by, zb = ctr(done + 1); f = ease(seg(fade, 0.5, 1.0)); ax, ay, zc = lerp(ax, bx, f), lerp(ay, by, f), lerp(zc, zb, f)
    if cell is None: cell = zc
    x0, y0 = cx - ax * cell, cy - ay * cell
    c.save(); c.rectangle(0, 505, W, 720); c.clip()
    for i, (gx, gy) in enumerate(SQ):
        alive = all((i >> d_) & 1 for d_ in range(done))
        if not alive: continue
        col, al = PAPER, 0.85
        if colour_day >= 0:
            bit = (i >> colour_day) & 1
            col = RED if bit else LIME
            if not bit: al *= (1 - fade)
        if al <= 0.01: continue
        if i == 1023 and hero > 0: col = lerp3(col, GOLD, hero)
        px, py = x0 + gx * cell, y0 + gy * cell
        if px < -cell or px > W or py < -cell or py > H: continue
        if cell >= 26:   # big enough: draw a little person
            c.arc(px + cell / 2, py + cell * 0.3, cell * 0.17, 0, 2 * math.pi); c.set_source_rgba(*col, al * a); c.fill()
            rrect(c, px + cell * 0.22, py + cell * 0.52, cell * 0.56, cell * 0.4, cell * 0.2); c.fill()
        else:
            s_ = cell * 0.78
            rrect(c, px + (cell - s_) / 2, py + (cell - s_) / 2, s_, s_, s_ * 0.22)
            c.set_source_rgba(*col, al * a); c.fill()
    c.restore()
    if hero > 0:
        gx, gy = SQ[1023]; glow(c, x0 + gx * cell + cell / 2, y0 + gy * cell + cell / 2, 160 * hero, GOLD, 0.5 * hero)


def big_count(c, n, sub, lt, col=PAPER):
    k = eout(seg(lt, 0, 0.35))
    text(c, f"{n:,}", 540, 420, 150, col, k)
    text(c, sub, 540, 470, 32, SAGE, k, BODY, True, track=3)


# ---------------- scenes ----------------
def s0(c, lt, d, g):
    # HOOK: buzz -> texts pop in every 0.45 s -> SENT $50,000 slams in -> cash flies out of the phone
    tS = d - 2.4
    z = punch(lt, (tS, tS + 0.5), 0.07); sx, sy = shake(lt, tS, tS + 0.45, 12)
    c.save(); apply_punch(c, z, 540, 900, sx, sy)
    c.save(); cam(c, lt, d, 1.0, 1.1, 540, 1050)
    home(c, g)
    shock = ease(seg(lt, tS, tS + 0.3))
    person(c, 330, 1290, 1.2, dict(DAVE, arm_r=-0.6 + 0.9 * shock, fore_r=2.2 - 1.2 * shock, phone=shock < 0.5, look=0.4 + 0.2 * math.sin(g * 2), smile=0.6 - 0.9 * shock,
                                   blink=1.0 if (g % 2.4) < 0.1 else 0))
    desk(c, 370, 1290, 560, lamp=True)
    c.restore()
    c.restore()
    headline(c, "THE SMARTEST", "SCAM EVER", RED, lt)
    msgs = ["NOVA goes UP tomorrow", "Told you. DOWN next", "Right again", "5 for 5", "Ready to invest?"]
    k = back(seg(lt, 0.2, 0.6))
    def scr(c, x, y, w, h, a):
        vgrad(c, x, y, w, h, hexc("#10121C"), hexc("#090A10"))
        if lt < tS:
            text(c, "MATT  TRADING DESK", x + w / 2, y + 70, 20, SAGE, a, BODY, True, track=2)
            n = int(clamp((lt - 0.6) / 0.42, 0, len(msgs)))
            shown = msgs[:n + 1] if lt > 0.6 else []
            for j, m in enumerate(shown[-5:]):
                pk = eout(seg(lt, 0.6 + (msgs.index(m)) * 0.42, 0.85 + msgs.index(m) * 0.42))
                yy = y + 120 + j * 88 + 20 * (1 - pk)
                font(c, BODY, 27, True); tw = min(w - 60, c.text_extents(m)[4])
                rrect(c, x + 18, yy, tw + 34, 70, 24); c.set_source_rgba(*(LIME if j == len(shown[-5:]) - 1 else hexc("#2A3144")), (0.35 if j == len(shown[-5:]) - 1 else 1) * a * pk); c.fill()
                text(c, m, x + 35, yy + 45, 27, PAPER, a * pk, BODY, True, align="l")
        else:
            kk = back(seg(lt, tS, tS + 0.35))
            c.save(); c.translate(x + w / 2, y + 220); c.scale(max(kk, 0.02), max(kk, 0.02))
            c.arc(0, 0, 60, 0, 2 * math.pi); c.set_source_rgba(*LIME, a); c.fill()
            c.set_source_rgba(*BASE, a); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.move_to(-26, 0); c.line_to(-6, 22); c.line_to(28, -22); c.stroke(); c.restore()
            text(c, "SENT", x + w / 2, y + 350, 40, SAGE, a, BODY, True, track=3)
            text(c, "$50,000", x + w / 2, y + 440, 80, PAPER, a)
            text(c, "to Matt", x + w / 2, y + 490, 24, SAGE, a, BODY, True)
    rings(c, 760, 900, lt, 0.0, 0.6, RED)
    burst(c, lt, tS + 0.15, 760, 900, 22, 8, "bill", spread=900, up=1300)
    phone(c, 760, 1240 - 360 * k, 400, clamp(k), scr, 0.04 * math.sin(lt * 5))
    flash(c, lt, tS, RED, 0.25)


def s1(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.05, 540, 1100)
    office(c, g)
    spotlight(c, 360, 0, 1290, 120, 440, g, 0.14, PAPER)
    person(c, 360, 1290, 1.25, dict(MATT, arm_r=-0.9, fore_r=1.4, arm_l=0.9, fore_l=-1.4, look=0.5, smile=0.5))
    desk(c, 400, 1290, 640, laptop=True, g=g)
    c.restore()
    k = eout(seg(lt, 0.8, 1.6))
    n = int(lerp(1, 1024, ease(seg(lt, 0.8, 2.6))))
    c.save(); c.rectangle(0, 0, W, H); c.clip()
    grid(c, 770, 760, lerp(3, 7.5, k), 0, -1, 0, k)
    c.restore()
    big_count(c, n, "PEOPLE · ONE TEXT EACH", lt)


def s2(c, lt, d, g):
    backdrop(c, g)
    k = ease(seg(lt, 0, 0.5)); cell = lerp(8, 16.25, k)
    cf = ease(seg(lt, 0.3, 0.9))
    grid(c, 540, 790, cell, 0, 0 if cf > 0 else -1, 0)
    if cf > 0:
        c.set_source_rgba(*BASE, 0);
    text(c, "GREEN", 540 - 8 * cell, 400, 90, LIME, cf)
    text(c, "RED", 540 + 8 * cell, 400, 90, RED, cf)
    text(c, "↑ TOMORROW", 540 - 8 * cell, 460, 28, LIME, cf, BODY, True, track=2)
    text(c, "↓ TOMORROW", 540 + 8 * cell, 460, 28, RED, cf, BODY, True, track=2)
    tag(c, "DAY 1", 540, 250, PAPER)


def backdrop(c, g):
    vgrad(c, 0, 0, W, H, hexc("#141420"), BASE)
    window(c, 90, 330, 900, 900, g, 0.35); c.set_source_rgba(*BASE, 0.62); c.paint()
    spotlight(c, 540, 0, 1300, 200, 900, g, 0.08, PAPER)


def ticker(c, x, y, lt, t0, pct, a=1.0):
    k = back(seg(lt, t0, t0 + 0.45)); a = a * clamp(seg(lt, t0, t0 + 0.3))
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(max(k, 0.02), max(k, 0.02))
    card(c, -250, -90, 500, 180, pct, "NOVA  ·  CLOSED", RED, a, 100)
    c.restore()


def s3(c, lt, d, g):
    backdrop(c, g)
    fade = ease(seg(lt, 0.9, 2.2))
    grid(c, 540, 790, None, 0, 0, fade)
    ticker(c, 540, 1130, lt, 0.0, "−2.1%")
    if lt > 1.8:
        k = eout(seg(lt, 1.8, 2.3)); text(c, "NEVER HEARS FROM MATT AGAIN", 540, 420, 40, SAGE, k, BODY, True, track=3)
    tag(c, "DAY 1", 540, 250, PAPER)


def s4(c, lt, d, g):
    backdrop(c, g)
    cf = ease(seg(lt, 0.6, 1.2)); fade = ease(seg(lt, 2.4, 3.6))
    grid(c, 540, 790, None, 1, 1 if cf > 0 else -1, fade)
    n = 512 if lt < 2.6 else 256
    big_count(c, n, "STILL ON MATT'S LIST", lt if lt < 2.6 else lt - 2.6, PAPER)
    tag(c, "DAY 2", 540, 250, PAPER)


def s5(c, lt, d, g):
    backdrop(c, g)
    days = 8; per = (d - 1.2) / days
    step = min(days - 1, int(lt / per)); u = (lt - step * per) / per
    day = 2 + step                      # resolving day index (0 based bit)
    if lt < days * per:
        grid(c, 540, 790, None, day, day, ease(seg(u, 0.35, 0.9)))
        left = 1024 >> (day + (1 if u > 0.6 else 0))
        hero = 0
    else:
        hero = ease(seg(lt, days * per, days * per + 0.6))
        grid(c, 540, 790, None, 10, -1, 0, 1.0, hero)
        left = 1
    text(c, f"{left:,}", 540, 420, 150, GOLD if left == 1 else PAPER, 1)
    text(c, "MAN LEFT" if left == 1 else "STILL ON MATT'S LIST", 540, 470, 32, SAGE, 1, BODY, True, track=3)
    tag(c, f"DAY {min(10, day + 1)}", 540, 250, GOLD if left == 1 else PAPER)


def s6(c, lt, d, g):
    vgrad(c, 0, 0, W, H, lerp3(NIGHT, NAVY, 0.2), BASE)
    window(c, 140, 360, 800, 640, g, 0.4); c.set_source_rgba(*BASE, 0.55); c.paint()
    def scr(c, x0, y0, w0, h0, a):
        sc = w0 / 470; c.save(); c.translate(x0, y0); c.scale(sc, sc); w = 470
        vgrad(c, 0, 0, w, h0 / sc, hexc("#10121C"), hexc("#090A10"))
        c.arc(70, 110, 30, 0, 2 * math.pi); c.set_source_rgba(*GOLD, a); c.fill(); text(c, "M", 70, 124, 36, BASE, a)
        text(c, "Matt · Trading Desk", 120, 104, 28, PAPER, a, BODY, True, align="l"); text(c, "VIP", 120, 136, 22, GOLD, a, BODY, True, align="l")
        c.set_source_rgba(*PAPER, 0.08 * a); c.rectangle(0, 170, w, 2); c.fill()
        # ten calls, ticking in
        n = int(lerp(0, 10, ease(seg(lt, 0.2, 2.4))))
        for i in range(10):
            yy = 196 + i * 50; on = i < n
            rrect(c, 24, yy, 360, 42, 14); c.set_source_rgba(*PAPER, (0.09 if on else 0.03) * a); c.fill()
            text(c, f"Day {i + 1}: NOVA closes red", 42, yy + 30, 24, PAPER, a * (1 if on else 0.3), BODY, True, align="l")
            if on: text(c, "✓", 420, yy + 32, 32, LIME, a, BODY, True)
        k1 = eout(seg(lt, 2.8, 3.2))
        if k1 > 0:
            rrect(c, 24, 718, 380, 104, 20); c.set_source_rgba(*NAVY, a * k1); c.fill()
            text(c, "10 for 10.", 46, 760, 32, PAPER, a * k1, BODY, True, align="l")
            text(c, "Next tip: $50,000.", 46, 802, 32, GOLD, a * k1, BODY, True, align="l")
        k2 = eout(seg(lt, 4.4, 4.8))
        if k2 > 0:
            rrect(c, w - 230, 850, 206, 66, 20); c.set_source_rgba(*GOLD, a * k2); c.fill()
            text(c, "Sent ✓", w - 127, 894, 32, BASE, a * k2, BODY, True)
        c.restore()
    k = eout(seg(lt, 0, 0.4))
    phone(c, 540, 740 + 60 * (1 - k), 500, k, scr)


def s7(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.05, 1.0, 540, 1050)
    office(c, g, 0.6)
    spotlight(c, 540, 0, 1290, 150, 560, g, 0.2)
    person(c, 540, 1290, 1.3, dict(MATT, arm_r=0.5, fore_r=-0.9, arm_l=-0.4, fore_l=0.8, smile=0.9, look=0.0))
    c.restore()
    headline(c, "HE NEVER", "PREDICTED A THING", GOLD, lt)
    if lt > 3.6:
        k = eout(seg(lt, 3.6, 4.1)); tag(c, "HE JUST NEEDED ONE PERSON WATCHING", 540, 500, PAPER, k)
    if lt > d - 2.4:
        k = back(seg(lt, d - 2.4, d - 1.9)); a = clamp(seg(lt, d - 2.4, d - 2.1))
        c.save(); c.translate(540, 1110); c.scale(max(k, 0.02), max(k, 0.02))
        glow(c, 0, 0, 360, GOLD, 0.15 * a)
        rrect(c, -280, -64, 560, 128, 64); c.set_source_rgba(*GOLD, a); c.fill()
        text(c, "SAVE + SHARE", 0, 22, 60, BASE, a)
        c.restore()


def sfx(starts, durs):
    return [(s - 0.22, "whoosh", -24) for s in starts[1:]]


EP = {"voice": "scam", "lines": LINES, "tempo": 1.05, "lead": 0.25, "gap": 0.2, "tail": 1.2,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m01_tense_cinematic.mp3", "music_vol": 0.16, "sfx": sfx,
      "keys": ("scam", "matt", "green", "red", "trick", "disappears", "one", "pays", "predicted", "right")}

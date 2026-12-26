"""WHAT IF one dollar landed in your account every second, even while you sleep? Our own maths (27 Dec 2026), no news facts.
60 x 60 x 24 = 86,400 seconds a day -> $86,400 a day.  x 7 = $604,800 a week.  x 365 = $31,536,000 a year ("over 31 million").
$1,000,000,000 / 31,536,000 = 31.71 years ("almost 32 years").  $1,000,000,000,000 / 31,536,000 = 31,710 years ("about 31,700").
Twist (the old 'bank of time' idea, our own wording): the account is wiped every midnight = the 86,400 seconds everyone gets each day.
Our own character, no real people, no logos."""
import math, random
from mk import *

LINES = ["What if one dollar landed in your account every second... even while you sleep?",
         "That's 86,400 dollars every single day.",
         "604,800 dollars a week. Over 31 million dollars a year.",
         "So how long until you're a billionaire? Almost 32 years. Without spending a cent.",
         "And one trillion dollars? About 31,700 years.",
         "Now the twist. Every midnight, whatever you didn't use is wiped out. Nothing carries over.",
         "You already have this account. It pays you 86,400 seconds a day, and it wipes out every night.",
         "Money can grow while you sleep. Time can't. So what will you spend today's seconds on? Send this to a friend."]

PER_YEAR = 86400 * 365


def cam(c, lt, d, z0=1.0, z1=1.07, cx=540, cy=900):
    k = ease(lt / max(d, 0.1)); z = lerp(z0, z1, k); c.translate(cx, cy); c.scale(z, z); c.translate(-cx, -cy)


def room(c, g, dim=1.0):
    vgrad(c, 0, 0, W, H, lerp3(NIGHT, NAVY, 0.25), BASE)
    window(c, 120, 330, 840, 760, g, dim)
    floor(c, 1290)
    c.set_source_rgba(*BRONZE, 0.25 * dim); c.rectangle(0, 1270, W, 6); c.fill()


def bed(c, x, y, a=1.0):
    rrect(c, x - 260, y - 150, 520, 150, 18); c.set_source_rgba(*hexc("#3A3346"), a); c.fill()
    rrect(c, x - 280, y - 260, 40, 260, 10); c.set_source_rgba(*hexc("#5A4330"), a); c.fill()
    rrect(c, x - 230, y - 200, 150, 60, 26); c.set_source_rgba(*PAPER, 0.9 * a); c.fill()
    rrect(c, x - 120, y - 190, 380, 70, 30); c.set_source_rgba(*NAVY, a); c.fill()


def jar(c, x, y, fill, a=1.0, label="BALANCE"):
    """glass jar, bottom at y, fill 0..1 of gold coins"""
    w, h = 300, 380
    c.save()
    rrect(c, x - w / 2, y - h, w, h, 40); c.set_source_rgba(*PAPER, 0.06 * a); c.fill()
    c.save(); rrect(c, x - w / 2, y - h, w, h, 40); c.clip()
    fh = h * clamp(fill)
    vgrad(c, x - w / 2, y - fh, w, fh, GOLD, BRONZE, a, a)
    r = random.Random(3)
    for i in range(int(60 * clamp(fill))):
        cx_, cy_ = x - w / 2 + r.uniform(20, w - 20), y - r.uniform(10, max(12, fh - 10))
        c.arc(cx_, cy_, 16, 0, 6.2832); c.set_source_rgba(*lerp3(GOLD, PAPER, 0.25), 0.5 * a); c.set_line_width(2); c.stroke()
    c.restore()
    rrect(c, x - w / 2, y - h, w, h, 40); c.set_source_rgba(*PAPER, 0.45 * a); c.set_line_width(4); c.stroke()
    rrect(c, x - w / 2 - 14, y - h - 30, w + 28, 40, 12); c.set_source_rgba(*BRONZE, a); c.fill()
    c.set_source_rgba(1, 1, 1, 0.12 * a); c.rectangle(x - w / 2 + 24, y - h + 30, 18, h - 70); c.fill()
    c.restore()


def bignum(c, s, y, col, a, size=150):
    glow(c, 540, y - size * 0.35, 380, col, 0.10 * a)
    text(c, s, 540, y, size, col, a)


def pill(c, s, lt, t0, y=1110, col=GOLD, w=640):
    k = back(seg(lt, t0, t0 + 0.5)); a = clamp(seg(lt, t0, t0 + 0.3))
    if a <= 0: return
    c.save(); c.translate(540, y); c.scale(max(k, 0.02), max(k, 0.02))
    glow(c, 0, 0, 360, col, 0.15 * a)
    rrect(c, -w / 2, -64, w, 128, 64); c.set_source_rgba(*col, a); c.fill()
    text(c, s, 0, 22, 58, BASE, a)
    c.restore()


# ---------------- scenes ----------------
def s0(c, lt, d, g):
    # HOOK: coins drop into the jar every 0.3 s, +$1 notifications stack on the phone, balance rolls, then the lights go down: still paying
    hits = [0.3 + 0.3 * k for k in range(int(d / 0.3))]
    z = punch(lt, hits[::3], 0.035, 0.25); sx, sy = shake(lt, 0.3, 0.6, 8)
    night = ease(seg(lt, d - 1.6, d - 1.0))
    c.save(); apply_punch(c, z, 540, 900, sx, sy)
    c.save(); cam(c, lt, d, 1.0, 1.08, 540, 1000)
    room(c, g, lerp(1.0, 0.45, night))
    spotlight(c, 330, 0, 1290, 140, 480, g, 0.2 * (1 - 0.6 * night))
    if night < 0.5:
        person(c, 300, 1290, 1.15, {"phone": True, "arm_r": -0.35, "fore_r": 1.9, "arm_l": 0.12, "fore_l": -0.1,
                                     "look": 0.3, "blink": 1.0 if (g % 2.3) < 0.1 else 0, "smile": 0.4 + 0.5 * seg(lt, 0.3, 1.5)})
    else:
        bed(c, 330, 1290)
        c.save(); c.translate(150, 1075); c.rotate(-1.35); c.scale(0.55, 0.55)
        c.arc(0, 0, 50, 0, 6.2832); c.set_source_rgb(*SKIN); c.fill()
        c.move_to(-54, -4); c.curve_to(-62, -56, -20, -78, 14, -70); c.curve_to(48, -66, 64, -34, 52, -2); c.close_path(); c.set_source_rgb(*HAIR); c.fill()
        c.restore()
        for k in range(3):   # zzz
            u = ((lt * 0.8 + k / 3) % 1)
            text(c, "Z", 200 + 60 * u + 20 * k, 1000 - 160 * u, 40 + 20 * k, PAPER, (1 - u) * 0.8)
        glow(c, 860, 470, 110, PAPER, 0.3 * night); c.arc(860, 470, 40, 0, 6.2832); c.set_source_rgba(*PAPER, night); c.fill()
        c.arc(878, 456, 36, 0, 6.2832); c.set_source_rgba(*NAVY, night); c.fill()
    n = sum(1 for h in hits if lt >= h)
    jar(c, 760, 1260, 0.1 + 0.8 * clamp(n / len(hits)))
    for h in hits:          # coins falling into the jar
        u = (lt - h + 0.3) / 0.3
        if 0 <= u <= 1: coin(c, 760 + 30 * math.sin(h * 7), lerp(520, 900, u * u), lt * 9 + h, 1.1)
    c.restore()
    rings(c, 760, 860, lt, 0.0, 0.6)
    c.restore()
    headline(c, "WHAT IF YOU GOT", "$1 EVERY SECOND?", GOLD, lt)
    tag(c, "BALANCE  $" + f"{n:,}", 760, 600, GOLD)
    if night > 0: tag(c, "STILL PAYING WHILE YOU SLEEP", 540, 1170, PAPER, night)
    for j in range(3):       # stacked +$1 notifications
        if n - j <= 0: continue
        k = eout(seg(lt, hits[n - 1], hits[n - 1] + 0.2)) if j == 0 else 1.0
        y = 640 - j * 70 + 20 * (1 - k)
        rrect(c, 200 - 150, y - 46, 330, 64, 20); c.set_source_rgba(*NIGHT, 0.92 * (1 - 0.3 * j) * (1 - night)); c.fill()
        text(c, "+$1.00 RECEIVED", 215, y - 4, 26, LIME, (1 - 0.3 * j) * (1 - night), BODY, True)


def s1(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.05)
    room(c, g, 0.5)
    c.restore()
    c.set_source_rgba(*BASE, 0.5); c.paint()
    u = ease(seg(lt, 0.2, d - 0.6))
    clock(c, 540, 760, 170, u * 86400, eout(seg(lt, 0, 0.35)))
    # sweeping day arc around the clock
    c.set_source_rgba(*GOLD, 0.8); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_sub_path(); c.arc(540, 760, 225, -math.pi / 2, -math.pi / 2 + 2 * math.pi * u + 0.001); c.stroke()
    tag(c, f"SECONDS  {int(u * 86400):,}", 540, 470, SAGE)
    bignum(c, "$" + f"{int(u * 86400):,}", 1130, GOLD, 1, 140)
    k = eout(seg(lt, d - 0.8, d - 0.4)); text(c, "EVERY SINGLE DAY", 540, 1195, 40, PAPER, k, BODY, True, track=4)


def s2(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.05)
    room(c, g, 0.45)
    c.restore()
    c.set_source_rgba(*BASE, 0.55); c.paint()
    rows = [("$86,400", "A DAY", 0.0, SAGE), ("$604,800", "A WEEK", 0.3, PAPER), ("$31,536,000", "A YEAR", 2.0, GOLD)]
    for i, (big, sub, t0, col) in enumerate(rows):
        k = back(seg(lt, t0, t0 + 0.45)); a = clamp(seg(lt, t0, t0 + 0.3))
        if a <= 0: continue
        y = 410 + i * 225
        c.save(); c.translate(540 + 300 * (1 - k), y)
        card(c, -400, -95, 800, 190, big, sub, col, a, 104 if i < 2 else 96)
        c.restore()
    # calendar pages flipping beside the counter
    n = int(seg(lt, 0.3, d - 0.3) * 365)
    k = eout(seg(lt, 0.3, 0.7))
    rrect(c, 400, 1000, 280, 190, 18); c.set_source_rgba(*PAPER, 0.95 * k); c.fill()
    rrect(c, 400, 1000, 280, 54, 18); c.set_source_rgba(*RED, k); c.fill()
    text(c, "DAY", 540, 1040, 32, PAPER, k, BODY, True, track=3)
    text(c, f"{max(1, n)}", 540, 1160, 96, BASE, k)


def s3(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.06)
    room(c, g, 0.45)
    c.restore()
    c.set_source_rgba(*BASE, 0.5); c.paint()
    headline(c, None, "$1 BILLION", GOLD, lt, y=230)
    u = ease(seg(lt, 0.8, d - 1.4))
    yrs = 31.71 * u
    # cash tower growing beside a target line
    top_y, bot_y = 520, 1200
    k = eout(seg(lt, 0, 0.4))
    c.set_source_rgba(*GOLD, 0.8 * k); c.set_line_width(4); c.set_dash([16, 12]); c.move_to(160, top_y); c.line_to(700, top_y); c.stroke(); c.set_dash([])
    text(c, "$1,000,000,000", 430, top_y - 18, 34, GOLD, k, BODY, True)
    n = int(u * 34)
    for i in range(n):
        yy = bot_y - (i + 1) * 20
        rrect(c, 250, yy, 360, 18, 4); c.set_source_rgba(*hexc("#7FA86A"), 1); c.fill()
        c.set_source_rgba(*hexc("#3E5E34"), 1); c.rectangle(410, yy, 40, 18); c.fill()
    if 0 < u < 1: coin(c, 430, lerp(400, bot_y - n * 20, (lt * 3) % 1), lt * 8, 1.0)
    # year counter on the right
    text(c, f"{yrs:.1f}" if u < 1 else "31.7", 800, 820, 150, PAPER if u < 1 else GOLD, k)
    text(c, "YEARS", 800, 880, 40, SAGE, k, BODY, True, track=4)
    if lt > d - 1.6: tag(c, "WITHOUT SPENDING A CENT", 540, 1260 - 60, PAPER, eout(seg(lt, d - 1.6, d - 1.2)))


def s4(c, lt, d, g):
    vgrad(c, 0, 0, W, H, hexc("#141420"), BASE)
    window(c, 90, 330, 900, 900, g, 0.3); c.set_source_rgba(*BASE, 0.65); c.paint()
    headline(c, None, "$1 TRILLION", RED, lt, y=230)
    # 1,000 squares: each one is a billion, about 32 years
    u = ease(seg(lt, 0.5, d - 0.8)); n = int(1 + 999 * u)
    cols, sz = 40, 19
    x0, y0 = 540 - cols * sz / 2, 470
    for i in range(1000):
        r_, q = divmod(i, cols)
        on = i < n
        c.set_source_rgba(*(GOLD if i == 0 else (PAPER if on else lerp3(NAVY, SAGE, 0.25))), 1.0 if i == 0 else (0.85 if on else 0.9))
        c.rectangle(x0 + q * sz, y0 + r_ * sz, sz - 4, sz - 4); c.fill()
    k = eout(seg(lt, 0.2, 0.5))
    tag(c, "EACH SQUARE = $1 BILLION = 32 YEARS", 540, 990, SAGE, k)
    text(c, f"{int(n * 31.71):,}", 540, 1150, 130, RED if u >= 1 else PAPER, k)
    text(c, "YEARS", 540, 1205, 36, SAGE, k, BODY, True, track=4)


def s5(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.06)
    room(c, g, 0.4)
    c.restore()
    c.set_source_rgba(*BASE, 0.45); c.paint()
    tw = 1.6          # midnight strikes
    secs = 23 * 3600 + 59 * 60 + 50 + min(lt, tw) * 6.25
    clock(c, 540, 600, 150, secs, eout(seg(lt, 0, 0.35)))
    wipe = ease(seg(lt, tw, tw + 0.8))
    bal = 86400 * (1 - wipe)
    jar(c, 540, 1200, 0.85 * (1 - wipe), 1.0)
    burst(c, lt, tw, 540, 900, 18, 5, "bill", spread=700, up=1100)
    tag(c, f"BALANCE  ${bal:,.0f}", 540, 330, RED if wipe > 0 else GOLD)
    if wipe > 0.6:
        k = back(seg(lt, tw + 0.6, tw + 1.0)); a = clamp(seg(lt, tw + 0.6, tw + 0.8))
        c.save(); c.translate(540, 920); c.rotate(-0.08); c.scale(max(k, 0.02), max(k, 0.02))
        rrect(c, -330, -70, 660, 140, 22); c.set_source_rgba(*WINE, 0.4 * a); c.fill_preserve(); c.set_source_rgba(*RED, a); c.set_line_width(6); c.stroke()
        text(c, "WIPED AT MIDNIGHT", 0, 24, 64, RED, a)
        c.restore()
    if lt > d - 1.8: tag(c, "NOTHING CARRIES OVER", 540, 1260 - 40, PAPER, eout(seg(lt, d - 1.8, d - 1.4)))
    flash(c, lt, tw, RED, 0.3)


def s6(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.05)
    room(c, g, 0.5)
    c.restore()
    c.set_source_rgba(*BASE, 0.4); c.paint()
    left = 86400 - int(lt * 1800)
    def scr(c, x0, y0, w0, h0, a):
        sc = w0 / 470; c.save(); c.translate(x0, y0); c.scale(sc, sc); w = 470
        vgrad(c, 0, 0, w, h0 / sc, hexc("#10121C"), hexc("#090A10"))
        text(c, "TIME ACCOUNT", w / 2, 150, 30, SAGE, a, BODY, True, track=4)
        text(c, f"{left:,}", w / 2, 290, 104, GOLD, a)
        text(c, "SECONDS LEFT TODAY", w / 2, 350, 26, PAPER, 0.8 * a, BODY, True, track=2)
        frac = left / 86400
        rrect(c, 50, 400, w - 100, 30, 15); c.set_source_rgba(*PAPER, 0.12 * a); c.fill()
        rrect(c, 50, 400, (w - 100) * frac, 30, 15); c.set_source_rgba(*GOLD, a); c.fill()
        for i, (nm, col, t0) in enumerate([("PAID DAILY", LIME, 1.2), ("WIPED NIGHTLY", RED, d - 2.6)]):
            ka = eout(seg(lt, t0, t0 + 0.4))
            rrect(c, 40, 490 + i * 120, w - 80, 96, 20); c.set_source_rgba(*PAPER, 0.07 * a * ka); c.fill()
            text(c, nm, w / 2, 552 + i * 120, 40, col, a * ka)
        c.restore()
    k = eout(seg(lt, 0, 0.45))
    phone(c, 540, 760 + 90 * (1 - k), 420, k, scr, 0.03 * math.sin(lt * 2))
    tag(c, "EVERYONE GETS THE SAME 86,400", 540, 1230 - 20, PAPER, eout(seg(lt, 0.6, 1.0)))


def plant(c, x, y, grow, g):
    c.set_source_rgba(*BRONZE, 1); c.move_to(x - 70, y - 90); c.line_to(x + 70, y - 90); c.line_to(x + 50, y); c.line_to(x - 50, y); c.close_path(); c.fill()
    h = 260 * grow
    c.set_source_rgba(*LIME, 1); c.set_line_width(8); c.move_to(x, y - 90); c.curve_to(x - 20, y - 90 - h * 0.4, x + 20, y - 90 - h * 0.7, x, y - 90 - h); c.stroke()
    for i in range(int(grow * 5)):
        yy = y - 120 - i * 50; sx = 1 if i % 2 else -1
        coin(c, x + sx * 46, yy, 0.2 * math.sin(g * 3 + i), 0.9)


def hourglass(c, x, y, u, g):
    c.save(); c.translate(x, y)
    c.set_source_rgba(*BRONZE, 1); c.rectangle(-90, -280, 180, 18); c.fill(); c.rectangle(-90, 0, 180, 18); c.fill()
    c.move_to(-70, -262); c.line_to(70, -262); c.line_to(8, -131); c.line_to(70, 0); c.line_to(-70, 0); c.line_to(-8, -131); c.close_path()
    c.set_source_rgba(*PAPER, 0.08); c.fill_preserve(); c.set_source_rgba(*PAPER, 0.5); c.set_line_width(3); c.stroke()
    top = 1 - u
    c.move_to(-70 * top, -131 - 120 * top); c.line_to(70 * top, -131 - 120 * top); c.line_to(6, -136); c.line_to(-6, -136); c.close_path(); c.set_source_rgba(*RED, 0.9); c.fill()
    c.move_to(-70, 0); c.line_to(70, 0); c.line_to(70 * (1 - u * 0.8), -110 * u); c.line_to(-70 * (1 - u * 0.8), -110 * u); c.close_path(); c.fill()
    c.set_line_width(3); c.move_to(0, -131); c.line_to(0, -10); c.set_source_rgba(*RED, 0.7 + 0.3 * math.sin(g * 20)); c.stroke()
    c.restore()


def s7(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.05, 1.0, 540, 1000)
    room(c, g, 0.7)
    spotlight(c, 540, 0, 1290, 160, 520, g, 0.16)
    person(c, 540, 1290, 1.2, {"phone": False, "arm_r": 0.6 + 0.1 * math.sin(g * 2), "fore_r": -0.6, "arm_l": -0.6 - 0.1 * math.sin(g * 2), "fore_l": 0.6,
                                "look": 0.4 * math.sin(g * 0.9), "blink": 1.0 if (g % 2.7) < 0.12 else 0, "smile": 0.5})
    c.restore()
    k1 = eout(seg(lt, 0.1, 0.5)); k2 = eout(seg(lt, 1.2, 1.6))
    if k1 > 0:
        plant(c, 210, 1180, ease(seg(lt, 0.2, 1.4)) * k1, g)
        tag(c, "MONEY GROWS", 210, 760, LIME, k1)
    if k2 > 0:
        hourglass(c, 860, 1160, ease(seg(lt, 1.2, d)), g)
        tag(c, "TIME DOESN'T", 820, 760, RED, k2)
    t3 = 2.4
    headline(c, "WHAT WILL YOU SPEND", "TODAY'S SECONDS ON?", GOLD, lt - t3 if lt > t3 else -1, y=300)
    pill(c, "SEND TO A FRIEND", lt, d - 2.6, 530, GOLD, 620)


def sfx(starts, durs):
    out = [(s - 0.22, "whoosh", -24) for s in starts[1:]]
    out += [(starts[5] + 1.6, "crash", -20), (starts[2] + 2.0, "register", -24), (starts[7] + durs[7] - 2.6, "coin", -22)]
    return out


EP = {"voice": "persecond", "lines": LINES, "tempo": 1.05, "lead": 0.25, "gap": 0.2, "tail": 1.2,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m06_news_pulse.mp3", "music_vol": 0.16, "sfx": sfx,
      "keys": ("dollar", "second", "sleep", "day", "week", "year", "billionaire", "trillion", "twist", "midnight", "wiped", "seconds", "time", "grow")}

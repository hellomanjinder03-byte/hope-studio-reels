"""WHAT IF your parents saved $100 a month for you until 18, then stopped. Idea from @deadliftdividends (1.3M views, 16K shares).
Math (8% a year, monthly): $100 x 216 months = $21,600 in -> $48,009 at 18 -> untouched to 65 = $2,036,326.
Start at 30 instead, $100 a month to 65 (420 months, $42,000 in) -> $229,388. 8% is below the S&P 500 long run ~10% (not guaranteed)."""
import math
from mk import *
from mk_eps.trillion import cam, room

LINES = ["What if your parents put away one hundred dollars a month for you, from the day you were born?",
         "Not a fortune. Just one hundred dollars a month, invested, until you turn eighteen.",
         "That's twenty one thousand six hundred dollars put in. At a cautious eight percent a year, it grows to about forty eight thousand.",
         "Then they stop. Forever. Nobody adds another cent.",
         "And you just leave it alone. Age thirty. Age forty. Age fifty.",
         "By sixty five, that money is worth over two million dollars.",
         "Now start at thirty instead. Same hundred a month, all the way to sixty five. You put in twice as much, and end with about two hundred thirty thousand.",
         "Time mattered more than the money. Send this to someone who just became a parent."]

R = 0.08 / 12


def val_saving(m):            # value after m months of $100 deposits
    return 100 * ((1 + R) ** m - 1) / R


def val_at_age(age):          # birth plan
    if age <= 18: return val_saving(age * 12)
    return val_saving(216) * (1 + R) ** ((age - 18) * 12)


def jar(c, x, y, w, h, fill, a=1.0, col=GOLD, label=None):
    """glass jar, base centre (x, y); fill 0..1 of gold coins"""
    glow(c, x, y - h / 2, w * 1.1, col, 0.12 * a * (0.3 + fill))
    fh = (h - 30) * clamp(fill)
    if fh > 0:
        c.save(); rrect(c, x - w / 2 + 10, y - h + 30, w - 20, h - 40, 26); c.clip()
        vgrad(c, x - w / 2, y - 10 - fh, w, fh, hexc("#F3D48A"), BRONZE, a, a)
        for k in range(int(fh / 22)):
            yy = y - 10 - fh + 11 + k * 22
            c.set_source_rgba(*hexc("#6E5530"), 0.35 * a); c.set_line_width(2); c.move_to(x - w / 2, yy); c.line_to(x + w / 2, yy); c.stroke()
        c.restore()
    rrect(c, x - w / 2, y - h, w, h, 34); c.set_source_rgba(*PAPER, 0.08 * a); c.fill_preserve(); c.set_source_rgba(*PAPER, 0.55 * a); c.set_line_width(4); c.stroke()
    rrect(c, x - w / 2 - 8, y - h - 26, w + 16, 30, 10); c.set_source_rgba(*BRONZE, a); c.fill()
    c.set_source_rgba(1, 1, 1, 0.18 * a); c.set_line_width(8); c.move_to(x - w / 2 + 22, y - h + 40); c.line_to(x - w / 2 + 22, y - 40); c.stroke()
    if label: text(c, label, x, y + 60, 30, SAGE, a, BODY, True, track=3)


def money_big(c, v, y, col=PAPER, a=1.0, size=130):
    text(c, "${:,.0f}".format(v), 540, y, size, col, a)


def s0(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.0, 1.07, 540, 1000)
    room(c, g)
    spotlight(c, 540, 0, 1290, 160, 600, g, 0.2)
    # nursery: crib silhouette + jar on a shelf
    c.set_source_rgb(*hexc("#5A4330")); rrect(c, 160, 1100, 400, 24, 6); c.fill()
    for i in range(9): c.rectangle(175 + i * 46, 980, 10, 120); c.fill()
    rrect(c, 160, 970, 400, 20, 6); c.fill()
    c.rectangle(170, 1120, 16, 170); c.fill(); c.rectangle(534, 1120, 16, 170); c.fill()
    glow(c, 360, 1050, 160, PAPER, 0.15)
    rrect(c, 640, 1080, 300, 22, 6); c.set_source_rgb(*hexc("#5A4330")); c.fill()
    jar(c, 790, 1080, 180, 260, 0.08 + 0.05 * ease(seg(lt, 1, 4)))
    c.restore()
    headline(c, "WHAT IF YOUR PARENTS", "SAVED $100 A MONTH?", GOLD, lt)
    if lt > 2.4:
        k = eout(seg(lt, 2.4, 2.9)); tag(c, "FROM THE DAY YOU WERE BORN", 540, 470 + 12 * (1 - k), PAPER, k)


def age_scene(c, lt, d, g, a0, a1, jar_max):
    vgrad(c, 0, 0, W, H, hexc("#141420"), BASE)
    window(c, 90, 330, 900, 900, g, 0.35); c.set_source_rgba(*BASE, 0.6); c.paint()
    spotlight(c, 540, 0, 1240, 160, 640, g, 0.12)
    age = lerp(a0, a1, ease(seg(lt, 0.2, d - 0.2)))
    v = val_at_age(age)
    tag(c, f"AGE {int(age)}", 540, 260, PAPER)
    jar(c, 540, 1180, 340, 520, v / jar_max)
    # falling coins while saving
    if age < 18:
        for i in range(4):
            u = ((g * 1.3 + i / 4) % 1)
            y = lerp(520, 1150 - 500 * v / jar_max, u)
            coin_(c, 540 + (i - 1.5) * 40, y, 1 - u * 0.3)
    return age, v


def coin_(c, x, y, a=1.0):
    c.arc(x, y, 22, 0, 2 * math.pi); c.set_source_rgba(*BRONZE, a); c.fill()
    c.arc(x, y, 17, 0, 2 * math.pi); c.set_source_rgba(*GOLD, a); c.fill()


def s1(c, lt, d, g):
    age, v = age_scene(c, lt, d, g, 0, 9, 50000)
    text(c, "$100 EVERY MONTH", 540, 420, 64, GOLD, eout(seg(lt, 0.2, 0.6)))


def s2(c, lt, d, g):
    age, v = age_scene(c, lt, d, g, 9, 18, 50000)
    k = eout(seg(lt, 0.2, 0.6))
    text(c, "PUT IN  ${:,.0f}".format(100 * int(age * 12)), 540, 410, 48, SAGE, k, BODY, True, track=2)
    money_big(c, v, 540, GOLD, 1.0, 120)


def s3(c, lt, d, g):
    vgrad(c, 0, 0, W, H, hexc("#1C1219"), BASE)
    window(c, 90, 330, 900, 900, g, 0.25); c.set_source_rgba(*BASE, 0.65); c.paint()
    jar(c, 540, 1180, 340, 520, val_at_age(18) / 50000)
    k = back(seg(lt, 0.2, 0.7)); a = clamp(seg(lt, 0.2, 0.5))
    c.save(); c.translate(540, 420); c.scale(max(k, 0.02), max(k, 0.02))
    text(c, "THEY STOP.", 0, 0, 120, RED, a); c.restore()
    text(c, "NO MORE DEPOSITS. EVER.", 540, 500, 36, PAPER, eout(seg(lt, 0.8, 1.2)), BODY, True, track=3)
    tag(c, "AGE 18", 540, 260, PAPER)


def tower(c, v, vmax, x=540, base=1200, w=300, a=1.0):
    h = 620 * clamp(v / vmax) ** 0.5
    glow(c, x, base - h / 2, w * 1.2, GOLD, 0.15 * a)
    for k in range(int(h / 24)):
        y = base - k * 24
        rrect(c, x - w / 2 + (k % 2) * 6, y - 22, w, 22, 11)
        c.set_source_rgba(*lerp3(GOLD, BRONZE, (k % 3) / 3), a); c.fill()
    return base - h


def s4(c, lt, d, g):
    vgrad(c, 0, 0, W, H, hexc("#141420"), BASE)
    window(c, 90, 330, 900, 900, g, 0.3); c.set_source_rgba(*BASE, 0.6); c.paint()
    age = lerp(18, 50, ease(seg(lt, 0.2, d - 0.1)))
    v = val_at_age(age)
    tag(c, f"AGE {int(age)}", 540, 260, PAPER)
    top = tower(c, v, 2.1e6)
    money_big(c, v, 420, GOLD, 1.0, 120)
    text(c, "NOBODY ADDS A CENT", 540, 490, 32, SAGE, 1, BODY, True, track=3)


def s5(c, lt, d, g):
    vgrad(c, 0, 0, W, H, hexc("#14160F"), BASE)
    age = lerp(50, 65, ease(seg(lt, 0.0, d * 0.6)))
    v = val_at_age(age)
    tag(c, f"AGE {int(age)}", 540, 260, GOLD if age >= 64.9 else PAPER)
    tower(c, v, 2.1e6)
    glow(c, 540, 400, 420, GOLD, 0.2 * seg(lt, d * 0.5, d))
    money_big(c, v, 420, GOLD, 1.0, 130)


def s6(c, lt, d, g):
    vgrad(c, 0, 0, W, H, hexc("#141420"), BASE)
    headline(c, "START AT 30", "INSTEAD?", RED, lt, y=200)
    p = ease(seg(lt, 0.5, d * 0.8))
    for x, lab, put, fin, col in ((300, "FROM BIRTH", "$21,600 IN", 2036326, GOLD), (780, "FROM AGE 30", "$42,000 IN", 229388, RED)):
        v = fin * p
        h = 620 * clamp(v / 2.1e6) ** 0.5
        glow(c, x, 1180 - h / 2, 220, col, 0.12)
        for k in range(int(h / 22)):
            rrect(c, x - 110 + (k % 2) * 5, 1180 - k * 22 - 20, 220, 20, 10); c.set_source_rgba(*lerp3(col, BASE, (k % 3) / 6), 1); c.fill()
        text(c, lab, x, 470, 34, PAPER, 1, BODY, True, track=2)
        text(c, put, x, 515, 28, SAGE, 1, BODY, True, track=2)
        text(c, "${:,.0f}".format(v), x, 1170 - h - 30 if h > 0 else 1150, 64, col, 1)


def s7(c, lt, d, g):
    c.save(); cam(c, lt, d, 1.06, 1.0, 540, 1000)
    room(c, g)
    spotlight(c, 540, 0, 1290, 160, 560, g, 0.2)
    person(c, 540, 1290, 1.33, {"arm_r": -0.15, "fore_r": 0.2, "smile": 0.7, "blink": 1.0 if (g % 2.7) < 0.12 else 0})
    c.restore()
    headline(c, "TIME BEATS", "MONEY", GOLD, lt)
    if lt > 2.0:
        k = back(seg(lt, 2.0, 2.5)); a = clamp(seg(lt, 2.0, 2.3))
        c.save(); c.translate(540, 1110); c.scale(max(k, 0.02), max(k, 0.02)); glow(c, 0, 0, 360, GOLD, 0.15 * a)
        rrect(c, -280, -64, 560, 128, 64); c.set_source_rgba(*GOLD, a); c.fill(); text(c, "SAVE + SHARE", 0, 22, 60, BASE, a); c.restore()


def sfx(starts, durs):
    return [(s - 0.22, "whoosh", -24) for s in starts[1:]]


EP = {"voice": "hundred", "lines": LINES, "tempo": 1.05, "lead": 0.2, "gap": 0.16, "tail": 1.0,
      "scenes": [s0, s1, s2, s3, s4, s5, s6, s7], "music": "m05_ambient_piano.mp3", "music_vol": 0.16, "sfx": sfx,
      "keys": ("parents", "hundred", "eighteen", "stop", "forever", "million", "thirty", "twice", "time", "parent")}

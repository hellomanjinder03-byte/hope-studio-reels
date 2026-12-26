"""Remake of @neuronvisuals DeuTJURxZbj (13.6 s, 139K shares, 870K likes, 19M views) SAME DEADLINE. SAME GRADE. DIFFERENT MONTH.
Original beats (frame sheet 27 Dec): black stage, two white stick figures at desks, front on, PROCRASTINATOR (left) and
PLANNER (right), title SAME DEADLINE. A tear off calendar over the procrastinator: 30 DAYS LEFT, pages fly off 28, 25, 23,
20, 18, 14, 8, 3, 2; a window over the planner goes day and night. The procrastinator scrolls his phone (blue glow) while a
grey cloud appears at 23 and grows; the planner works at his desk and from 8 days leans back, hands behind his head.
1 DAY LEFT (red): '!', the cloud rains, the procrastinator works in a panic, a paper stack grows. DUE TODAY: both stamp and
hold up an A+, the planner looks over '?', the procrastinator throws his arm up, then collapses face down; SAME GRADE.,
DIFFERENT MONTH.; the calendar flips back to 30 DAYS LEFT, he picks up the phone again and the cloud comes back (loop).
Our version (small changes only): the deadline is RENT $1,200; the planner drops coins into a jar a little at a time and
is done by 8 days left; the procrastinator's jar sits at $0 until the last night, then he scrambles it together in the
rain. DUE: both jars empty into the bill and both stamp PAID. Titles: SAME RENT. / BOTH PAID. / DIFFERENT MONTH."""
import math
import cairocffi as cairo
from ms import stick, glow, coin, seg, ease, eout, eob, clamp, lerp, GOLD, WHITE, text
import arena as A

T = 13.5
RED = (1.0, 0.3, 0.32); GREEN = (0.35, 0.85, 0.5); BLUE = (0.45, 0.7, 1.0); DIM = (0.7, 0.72, 0.78)
S = 1.9
PX, QX = 300, 780              # procrastinator, planner
DESK = 1000                    # desk top y
PAGES = [(0, 30), (0.6, 28), (1.2, 25), (1.8, 23), (2.4, 20), (3.0, 18), (3.6, 14), (4.4, 8), (5.2, 3), (5.8, 2), (6.4, 1), (8.0, 0), (11.4, 30)]
DUE, RESET = 8.0, 11.4
STAMP = 8.45


def days_left(t):
    return [d for t0, d in PAGES if t >= t0][-1]


def page_time(t):
    return [t0 for t0, d in PAGES if t >= t0][-1]


def prev_days(t):
    i = [k for k, (t0, d) in enumerate(PAGES) if t >= t0][-1]
    return PAGES[i - 1][1] if i else None


# ---------- props ----------
def calendar(c, x, y, t):
    d = days_left(t); t0 = page_time(t); pd = prev_days(t)

    def page(dd, a=1.0):
        red = dd <= 1
        A.rr(c, -78, -10, 156, 140, 10); c.set_source_rgba(*((0.85, 0.15, 0.18) if red else (0.95, 0.95, 0.96)), a); c.fill()
        ink = (1, 1, 1) if red else (0.06, 0.06, 0.08)
        if dd == 0:
            text(c, "DUE", 0, 78, 64, ink, a, "anton"); text(c, "TODAY", 0, 112, 20, ink, a, "bold")
        else:
            text(c, str(dd), 0, 82, 74, ink, a, "anton"); text(c, "DAY LEFT" if dd == 1 else "DAYS LEFT", 0, 114, 18, ink, a, "bold")
    c.save(); c.translate(x, y)
    c.set_source_rgb(0.2, 0.2, 0.23); A.rr(c, -84, -16, 168, 152, 12); c.fill()
    page(d)
    k = (t - t0) / 0.35
    if pd is not None and 0 <= k < 1:
        c.save(); c.translate(40 + 110 * k, 60 * k + 200 * k * k); c.rotate(1.1 * k); page(pd, (1 - k) ** 2); c.restore()
    for rx in (-40, 40):
        c.set_source_rgb(0.5, 0.5, 0.55); A.rr(c, rx - 5, -26, 10, 22, 4); c.fill()
    c.restore()


def window(c, x, y, t):
    day = 0.5 + 0.5 * math.cos(t * 2 * math.pi / 1.6) if t < DUE else 1.0
    if RESET < t: day = 0.5 + 0.5 * math.cos((t - RESET) * 2 * math.pi / 1.6)
    if 4.4 < t < DUE: warm = ease(seg(t, 4.4, 4.9))
    else: warm = 0.0
    sky = (lerp(0.04, 0.55, day), lerp(0.05, 0.7, day), lerp(0.12, 0.95, day))
    sky = (lerp(sky[0], 0.95, warm * 0.5), lerp(sky[1], 0.75, warm * 0.4), lerp(sky[2], 0.6, warm * 0.4))
    c.set_source_rgb(0.18, 0.18, 0.2); A.rr(c, x - 86, y - 6, 172, 158, 6); c.fill()
    c.set_source_rgb(*sky); c.rectangle(x - 76, y + 4, 152, 138); c.fill()
    if day < 0.45:
        c.set_source_rgba(1, 1, 1, 1 - day * 2); c.arc(x + 40, y + 34, 9, 0, 6.3); c.fill()
    glow(c, x, y + 70, 150, sky, 0.25 + 0.2 * day)
    c.set_source_rgb(0.18, 0.18, 0.2); c.rectangle(x - 4, y + 4, 8, 138); c.fill(); c.rectangle(x - 76, y + 69, 152, 7); c.fill()


def desk(c, x):
    c.set_source_rgb(0.24, 0.24, 0.27); c.move_to(x - 175, DESK); c.line_to(x + 175, DESK); c.line_to(x + 160, DESK - 22); c.line_to(x - 160, DESK - 22); c.close_path(); c.fill()
    c.set_source_rgb(0.17, 0.17, 0.19); c.rectangle(x - 175, DESK, 350, 170); c.fill()
    c.set_source_rgb(0.12, 0.12, 0.14); c.rectangle(x - 170, DESK + 170, 22, 70); c.fill(); c.rectangle(x + 148, DESK + 170, 22, 70); c.fill()


def jar(c, x, amount, t, label=True):
    y = DESK - 22
    c.set_source_rgba(0.75, 0.85, 0.95, 0.22); A.rr(c, x - 34, y - 96, 68, 96, 10); c.fill()
    c.set_source_rgba(0.75, 0.85, 0.95, 0.6); c.set_line_width(3); A.rr(c, x - 34, y - 96, 68, 96, 10); c.stroke()
    n = int(round(16 * amount / 1200))
    for i in range(n):
        coin(c, x - 18 + (i % 3) * 18, y - 10 - (i // 3) * 15, 9, 1, 1.2)
    if label:
        text(c, f"${int(round(amount)):,}", x, y - 112, 30, GOLD if amount > 0 else DIM, 1, "anton")


def bill(c, x, y, rot=0.0, paid=0.0, a=1.0, sc=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc)
    c.set_source_rgba(0.96, 0.96, 0.94, a); c.rectangle(-46, -60, 92, 120); c.fill()
    text(c, "RENT", 0, -28, 20, (0.1, 0.1, 0.12), a, "bold")
    text(c, "$1,200", 0, 2, 20, (0.1, 0.1, 0.12), a, "bold")
    if paid > 0:
        c.save(); c.translate(0, 34); c.rotate(-0.25); c.scale(1 + 0.6 * (1 - eout(paid)), 1 + 0.6 * (1 - eout(paid)))
        c.set_source_rgba(*GREEN, a * min(1, paid * 2)); c.set_line_width(3); A.rr(c, -38, -16, 76, 32, 4); c.stroke()
        text(c, "PAID", 0, 10, 24, GREEN, a * min(1, paid * 2), "anton"); c.restore()
    c.restore()


def cloud(c, x, y, k, t, rain=0.0):
    if k <= 0: return
    r = lerp(20, 70, k)
    for dx, dy, rr_ in ((-1.0, 0.2, 0.8), (-0.3, -0.25, 1.0), (0.5, -0.05, 0.9), (1.1, 0.25, 0.7), (0.1, 0.35, 0.85)):
        c.arc(x + dx * r + 4 * math.sin(t * 2 + dx), y + dy * r, rr_ * r, 0, 6.3)
        c.set_source_rgba(0.38, 0.39, 0.44, min(1, k * 3)); c.fill()
    if rain > 0:
        c.set_source_rgba(0.6, 0.7, 0.85, 0.7 * rain); c.set_line_width(3)
        for i in range(12):
            xx = x - 1.2 * r + (i * 37) % int(2.4 * r); yy = (t * 700 + i * 41) % 140
            c.move_to(xx, y + 0.5 * r + yy); c.line_to(xx - 3, y + 0.5 * r + yy + 16); c.stroke()


# ---------- people (front on, seated: hips and legs behind the desk) ----------
def sit(c, x, sh, hands, col=WHITE, abend=(1, -1)):
    hip = (x, DESK + 40)
    feet = [(x - 26, DESK + 232), (x + 26, DESK + 232)]
    return stick(c, hip, sh, hands, feet, s=S, col=col, abend=abend, lbend=(1, -1))


def procrastinator(c, t):
    x = PX; head_y = None
    if t < 6.5:                       # phone
        bob = 2 * math.sin(t * 3)
        sh = (x, 850 + bob)
        hx = 3 * math.sin(t * 14) * (1 if int(t * 2) % 2 else 0)
        J = sit(c, x, sh, [(x - 18 + hx, 915), (x + 18, 915)])
        hd = J["head"]
        glow(c, hd[0], hd[1] + 10, 90, BLUE, 0.45)
        c.set_source_rgb(0.08, 0.08, 0.1); A.rr(c, x - 20, 868, 40, 60, 5); c.fill()
        c.set_source_rgba(*BLUE, 0.5); A.rr(c, x - 17, 871, 34, 54, 4); c.fill()
        return J
    if t < DUE:                       # panic: hands race between the jar and the desk
        sh = (x + 6 * math.sin(t * 20), 850)
        w = math.sin(t * 22)
        J = sit(c, x, sh, [(x - 120 + 30 * w, DESK - 40), (x + 60 - 30 * w, DESK - 26)])
        hd = J["head"]
        for i in range(2):   # sweat
            k = ((t * 2.2 + i * 0.5) % 1)
            c.set_source_rgba(0.6, 0.8, 1, 1 - k); c.arc(hd[0] + (34 if i else -34), hd[1] - 10 + 40 * k, 5, 0, 6.3); c.fill()
        return J
    if t < 9.9:                       # stamp, then arm up with the bill
        k1 = ease(seg(t, DUE + 0.1, STAMP)); up = math.sin(math.pi * seg(t, DUE + 0.1, STAMP)) * 60
        hand = (x + 40, DESK - 30 - up) if t < STAMP + 0.15 else L2((x + 40, DESK - 30), (x + 100, 780), ease(seg(t, 8.8, 9.15)))
        J = sit(c, x, (x, 850), [(x - 50, DESK - 24), hand])
        return J
    k = ease(seg(t, 9.9, 10.3))       # collapse face down on the desk
    sh = (x, lerp(850, DESK + 26, k))
    J = sit(c, x, sh, [L2((x - 50, DESK - 24), (x - 125, DESK - 14), k), L2((x + 100, 780), (x + 125, DESK - 14), k)])
    return J


def L2(p, q, k):
    return (lerp(p[0], q[0], k), lerp(p[1], q[1], k))


def planner(c, t, drops):
    x = QX
    if t < 4.6 or t > RESET + 0.45:  # a coin into the jar after every page (and again next month)
        r = 0.0
        for td in drops:
            r = max(r, math.sin(math.pi * seg(t, td, td + 0.45)))
        hand = L2((x + 30, DESK - 28), (x + 110, DESK - 140), r)
        J = sit(c, x, (x, 850), [(x - 40 + 6 * math.sin(t * 9), DESK - 26), hand])
        return J
    if t < DUE:                      # leans back, hands behind his head
        k = ease(seg(t, 4.6, 5.0))
        sh = (x - 8 * k, 850 + 6 * k + 2 * math.sin(t * 2))
        hd = (sh[0], sh[1] - 28 * S)
        J = sit(c, x, sh, [L2((x - 40, DESK - 26), (hd[0] - 26, hd[1] + 6), k), L2((x + 30, DESK - 28), (hd[0] + 26, hd[1] + 6), k)], abend=(-1, 1))
        return J
    if t < 9.6:                      # stamp, hold up the bill, looks over: ?
        k = ease(seg(t, 4.0 + DUE - 4.0, DUE + 0.3))
        up = math.sin(math.pi * seg(t, DUE + 0.1, STAMP)) * 60
        hand = (x - 30, DESK - 30 - up) if t < STAMP + 0.15 else L2((x - 30, DESK - 30), (x - 90, 770), ease(seg(t, 8.8, 9.15)))
        J = sit(c, x, (x, 850), [hand, (x + 40, DESK - 26)])
        return J
    k = ease(seg(t, 9.6, 10.0)); s2 = ease(seg(t, RESET, RESET + 0.4))
    sh = (x, 850)
    hd = (x, 850 - 28 * S)
    a = L2((x - 90, 770), (x - 120, 800 + 6 * math.sin(t * 3)), k); b = L2((x + 40, DESK - 26), (x + 120, 800 + 6 * math.sin(t * 3 + 1)), k)
    a = L2(a, (x - 40, DESK - 26), s2); b = L2(b, (x + 30, DESK - 28), s2)
    J = sit(c, x, sh, [a, b])
    return J


def draw(c, t):
    c.set_source_rgb(0.02, 0.02, 0.025); c.paint()
    # titles
    for i, (s_, t0, col) in enumerate((("SAME RENT.", 0, WHITE), ("BOTH PAID.", 8.7, GREEN), ("DIFFERENT MONTH.", 10.3, GOLD))):
        a = ease(seg(t, t0, t0 + 0.35)) if t0 else 1
        if a > 0:
            text(c, s_, 540, 262 + i * 58 - 8 * (1 - a), 50, col, a, "anton")
    text(c, "PROCRASTINATOR", PX, 470, 30, DIM, 1, "bold")
    text(c, "PLANNER", QX, 470, 30, DIM, 1, "bold")
    calendar(c, PX, 520, t)
    window(c, QX, 506, t)
    # cloud: grows from 23 days left, rains on the last day, comes back after the reset
    ck = ease(seg(t, 1.8, 6.0)) * (1 - ease(seg(t, 9.0, 9.6))) + 0.5 * ease(seg(t, 12.4, 13.2))
    cloud(c, PX + 10, 735, ck, t, ease(seg(t, 6.4, 6.7)) * (1 - seg(t, 7.9, 8.2)))
    # jars
    drops = [t0 + 0.05 for t0, d in PAGES[1:8]] + [RESET + 0.7, RESET + 1.5]
    pq = 1200 * clamp(sum(1 for td in drops[:7] if t > td + 0.35) / 7)
    pp = 1200 * ease(seg(t, 6.6, 7.85))
    pay = ease(seg(t, DUE + 0.05, STAMP - 0.05))
    if t >= DUE: pq = pp = 1200 * (1 - pay)
    if t > RESET: pq, pp = 40 * sum(1 for td in drops[7:] if t > td + 0.35), 0
    # people behind desks
    procrastinator(c, t)
    planner(c, t, drops)
    desk(c, PX); desk(c, QX)
    if t > 9.9:   # face down on the desk top
        c.save(); c.rectangle(0, 0, 1080, DESK - 6); c.clip(); procrastinator(c, t); c.restore()
    if t > 12.1:  # still face down, the phone lights up again under his hand
        k = ease(seg(t, 12.1, 12.4))
        glow(c, PX + 110, DESK - 30, 110, BLUE, 0.5 * k)
        c.set_source_rgba(*BLUE, k); A.rr(c, PX + 92, DESK - 22, 40, 14, 3); c.fill()
    jar(c, PX - 115, pp, t); jar(c, QX + 115, pq, t)
    # bills: on the desk, stamped, then held up
    for x, hx, top in ((PX, PX + 100, 792), (QX, QX - 90, 785)):
        if t < STAMP + 0.15 or t > RESET + 0.4:
            bill(c, x + (20 if x == PX else -10), DESK - 34, 0, 0, 1, 0.7)
        if STAMP - 0.05 < t <= RESET + 0.4:
            k = ease(seg(t, 8.8, 9.15))
            if x == PX and t > 9.9:
                k = 1 - ease(seg(t, 9.9, 10.3))
                hx2, hy2 = lerp(PX + 125, PX + 100, k), lerp(DESK - 50, 722, k)
            else:
                hx2, hy2 = lerp(x + (20 if x == PX else -10), hx, k), lerp(DESK - 34, top - 70, k)
            if x == QX and t > 9.6:
                hx2, hy2 = lerp(hx2, QX - 140, ease(seg(t, 9.6, 10.0))), lerp(hy2, 740, ease(seg(t, 9.6, 10.0)))
            rk = 1 - ease(seg(t, RESET, RESET + 0.4))
            bill(c, hx2, hy2, 0, seg(t, STAMP, STAMP + 0.25), rk, lerp(0.7, 1.0, k))
    # coins flying from both jars into the bills when they pay
    if DUE < t < STAMP:
        for jx, bx in ((PX - 115, PX + 20), (QX + 115, QX - 10)):
            for i in range(5):
                k = clamp((t - DUE - i * 0.06) / 0.3)
                if 0 < k < 1:
                    coin(c, lerp(jx, bx, k), DESK - 60 - 120 * math.sin(math.pi * k), 10, 1, t * 9)
    # '!' and '?'
    if 6.4 < t < 7.3:
        text(c, "!", PX + 70, 790 - 10 * eob(seg(t, 6.4, 6.6)), 70, RED, 1 - seg(t, 7.1, 7.3), "anton")
    if 9.15 < t < 10.4:
        text(c, "?", QX + 80, 760 - 10 * eob(seg(t, 9.15, 9.35)), 64, WHITE, 1 - seg(t, 10.2, 10.4), "anton")
    if t > T - 0.35:
        c.set_source_rgba(0.02, 0.02, 0.025, 0.7 * seg(t, T - 0.35, T)); c.paint()


SFX = [(t0, "whoosh", 0.04) for t0, d in PAGES[1:]] + [(t0 + 0.4, "coin", 0.07) for t0, d in PAGES[1:8]]
SFX += [(6.4, "thunder", 0.09), (6.7, "coins_pour", 0.1), (DUE + 0.1, "coins_pour", 0.12), (STAMP, "stomp", 0.16),
        (STAMP + 0.1, "register", 0.1), (9.95, "sigh", 0.14)]
EP = {"seconds": T, "draw": draw, "music": "m02_lofi_focus.mp3", "music_vol": 0.45, "mark": "", "sfx": SFX}

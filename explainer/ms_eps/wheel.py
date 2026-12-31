"""Remake of @valueanimate DNnFrLLMSIZ (8 s loop, 88,743 shares / 928K likes, 30.2M views) THE SQUARE WHEEL.
Original beats (frame sheet studied 1 Jan 2027): black stage, three stacked lanes on thin glowing floor lines, a small
white label above each: TODAY, IN A MONTH, IN A YEAR. In every lane the same white stick figure in a helmet pedals a
bicycle on the right and pulls a heavy block on a rope behind him on the left. TODAY: a sharp square block that drags
and tips; IN A MONTH: the same block with rounded corners; IN A YEAR: a smooth round ball that rolls easily. The rider
pedals the whole time; nothing else happens. Message: a new habit drags like a square wheel and wears round as you
keep pulling. Loops.
Our version (small changes only): labels DAY 1 / DAY 30 / DAY 365, the block carries the money habit SAVE 10%,
Day 1 has sweat drops and sparks where the corner scrapes, a small speed counter under each lane (4, 11, 23 km/h),
the Day 365 ball gets a soft gold rim. Wordless, 10 s loop."""
import math
from ms import stick, glow, seg, ease, clamp, lerp, GOLD, WHITE, text, rr
import cairocffi as cairo

T = 10.0
FLOORS = [520.0, 900.0, 1280.0]
SC = 1.3
LABELS = ["DAY 1", "DAY 30", "DAY 365"]
SPEED = [4, 11, 23]
PED = [1.0, 1.6, 2.2]          # pedal revs per second (whole numbers over 10 s keep the loop seamless)
SCROLL = [55.0, 165.0, 330.0]  # floor ticks px/s (multiples of 11 so the 110 px ticks loop over 10 s)
CORNER = [0.08, 0.30, 0.5]     # corner radius as a share of the side
BX, RX = 300.0, 700.0          # block centre x, bike centre x
A = 112.0                      # block side
LINE = (0.88, 0.89, 0.93)


def floor(c, y, off):
    c.set_source_rgba(*LINE, 0.14); c.set_line_width(16); c.move_to(40, y); c.line_to(1040, y); c.stroke()
    c.set_source_rgba(*LINE, 0.9); c.set_line_width(3); c.move_to(40, y); c.line_to(1040, y); c.stroke()
    c.set_line_width(3)
    o = off % 110
    for i in range(-1, 11):
        x = i * 110 - o + 60
        if 40 < x < 1010:
            c.set_source_rgba(*LINE, 0.18); c.move_to(x, y + 16); c.line_to(x + 30, y + 16); c.stroke()


def wheel_(c, x, y, r, ang):
    c.set_source_rgba(*LINE, 1); c.set_line_width(4); c.arc(x, y, r, 0, 2 * math.pi); c.stroke()
    c.set_line_width(1.6)
    for i in range(8):
        a = ang + i * math.pi / 4
        c.move_to(x, y); c.line_to(x + math.cos(a) * r, y + math.sin(a) * r); c.stroke()


def bike(c, fy, t, lane):
    ph = 2 * math.pi * PED[lane] * t
    r = 34
    rear, front = (RX - 52, fy - r), (RX + 56, fy - r)
    wang = ph * 2.2
    wheel_(c, *rear, r, wang); wheel_(c, *front, r, wang)
    crank = (RX, fy - r)
    seat = (RX - 18, fy - 92)
    bar = (RX + 40, fy - 100)
    c.set_source_rgba(*LINE, 1); c.set_line_width(4)
    c.move_to(*rear); c.line_to(*crank); c.line_to(seat[0] + 4, seat[1] + 6); c.line_to(*rear); c.stroke()
    c.move_to(seat[0] + 4, seat[1] + 6); c.line_to(bar[0] - 6, bar[1] + 14); c.line_to(*crank); c.stroke()
    c.move_to(bar[0] - 6, bar[1] + 14); c.line_to(*front); c.stroke()
    c.move_to(bar[0] - 12, bar[1]); c.line_to(bar[0] + 6, bar[1] + 2); c.stroke()
    c.move_to(seat[0] - 10, seat[1]); c.line_to(seat[0] + 12, seat[1]); c.stroke()
    # rider: strain = lean forward, bob, slower legs
    strain = [1.0, 0.5, 0.0][lane]
    bob = (3 + 4 * strain) * abs(math.sin(ph))
    hip = (seat[0] - 2, seat[1] - 4 + bob * 0.4)
    lean = lerp(0.30, 0.78, strain) + 0.05 * strain * math.sin(ph * 2)
    sh = (hip[0] + math.sin(lean) * 64, hip[1] - math.cos(lean) * 64 + bob * 0.5)
    pr = 17
    pL = (crank[0] + math.cos(ph) * pr, crank[1] + math.sin(ph) * pr)
    pR = (crank[0] - math.cos(ph) * pr, crank[1] - math.sin(ph) * pr)
    hand = (bar[0] - 4, bar[1] + 2)
    # far leg first (dimmer), then the body
    J = stick(c, hip, sh, [hand, (hand[0] - 3, hand[1] + 3)], [pR, pL], 0.82, WHITE, abend=(-1, -1), lbend=(-1, -1), headr=20)
    hd = J["head"]
    # helmet
    c.set_source_rgba(0.05, 0.05, 0.07, 1); c.arc(hd[0], hd[1], 17.5, math.pi * 1.05, math.pi * 1.95); c.close_path(); c.fill()
    c.set_source_rgba(*LINE, 1); c.set_line_width(3); c.arc(hd[0], hd[1], 17.5, math.pi * 1.05, math.pi * 1.95); c.stroke()
    return (seat[0] - 30, seat[1] + 18), hd, ph


def sweat(c, hd, t, lane):
    n = [6, 2, 0][lane]
    for i in range(n):
        per = 0.9
        k = ((t + i * per / n) % per) / per
        x = hd[0] - 10 - 70 * k
        y = hd[1] + 4 - 14 * math.sin(math.pi * k) + 70 * k * k
        a = 1 - k
        c.save(); c.translate(x, y); c.scale(0.7, 1.0)
        c.arc(0, 0, 6, 0, 2 * math.pi); c.set_source_rgba(0.55, 0.8, 1.0, 0.85 * a); c.fill(); c.restore()


def block(c, fy, t, lane, ph):
    cr = CORNER[lane] * A
    if lane == 2:
        ang = -(SCROLL[lane] * t) / (A / 2) * 0.62   # rolls with the floor
        cx, cy = BX, fy - A / 2
    else:
        # drag with a snag: the rear corner catches, the block tips up on it, then drops flat
        per = [1.25, 0.625][lane]
        k = (t % per) / per
        tip = math.sin(math.pi * seg(k, 0.1, 0.75)) * [0.32, 0.18][lane]
        if k > 0.75:
            tip = -0.04 * math.sin(math.pi * seg(k, 0.75, 1.0)) * [1, 0.5][lane]
        ang = -tip
        # pivot on the bottom left (rear) corner
        piv = (BX - A / 2, fy)
        ox, oy = A / 2, -A / 2
        cx = piv[0] + ox * math.cos(ang) - oy * math.sin(ang)
        cy = piv[1] + ox * math.sin(ang) + oy * math.cos(ang)
        cy = min(cy, fy - A / 2 + 4)
    c.save(); c.translate(cx, cy); c.rotate(ang)
    if lane == 2:
        glow(c, 0, 0, A * 0.95, GOLD, 0.16)
    c.set_line_width(4)
    rr(c, -A / 2, -A / 2, A, A, cr)
    g = cairo.LinearGradient(0, -A / 2, 0, A / 2)
    g.add_color_stop_rgba(0, 0.30, 0.31, 0.34, 1); g.add_color_stop_rgba(1, 0.12, 0.12, 0.14, 1)
    c.set_source(g); c.fill_preserve()
    c.set_source_rgba(*(GOLD if lane == 2 else LINE), 1); c.stroke()
    text(c, "SAVE", 0, -4, 24, GOLD, 1, "bold")
    text(c, "10%", 0, 26, 28, GOLD, 1, "bold")
    c.restore()
    # attachment point on the block's front face (world)
    fx = cx + math.cos(ang) * (A / 2 - 6)
    fyy = cy + math.sin(ang) * (A / 2 - 6)
    if lane == 2:
        fx, fyy = cx + A / 2 - 2, cy
    return (fx, fyy), ang


def sparks(c, fy, t, lane):
    if lane == 2:
        return
    n = [10, 4][lane]
    for i in range(n):
        per = 0.45
        k = ((t * 1.0 + i * per / n) % per) / per
        x0 = BX - A / 2 + 6
        x = x0 - 90 * k * (0.6 + 0.4 * ((i * 37) % 5) / 5)
        y = fy - 4 - 50 * math.sin(math.pi * k * 0.8) * (0.5 + ((i * 13) % 7) / 10)
        c.set_source_rgba(1.0, 0.75, 0.3, (1 - k) * (0.9 if lane == 0 else 0.6))
        c.set_line_width(3); c.move_to(x, y); c.line_to(x + 10, y + 3); c.stroke()


def lane_(c, t, lane):
    fy = FLOORS[lane]
    off = SCROLL[lane] * t
    c.save(); c.translate(540, fy); c.scale(SC, SC); c.translate(-540, -fy)
    text(c, LABELS[lane], BX, fy - 196, 38, WHITE, 1, "bold")
    floor(c, fy, off)
    seat, hd, ph = bike(c, fy, t, lane)
    att, ang = block(c, fy, t, lane, ph)
    # rope: taut on day 1 (slight shake), loose on day 365
    sag = [2 + 2 * math.sin(t * 30), 8, 12][lane]
    mx, my = (att[0] + seat[0]) / 2, max(att[1], seat[1]) + sag
    c.set_source_rgba(*LINE, 0.95); c.set_line_width(3)
    c.move_to(*att); c.curve_to(mx, my, mx, my, *seat); c.stroke()
    sparks(c, fy, t, lane)
    sweat(c, hd, t, lane)
    v = SPEED[lane] + (0.6 * math.sin(t * 5 + lane) if lane < 2 else 0.3 * math.sin(t * 3))
    col = [(1.0, 0.45, 0.4), (0.95, 0.8, 0.5), GOLD][lane]
    text(c, "SPEED", RX - 8, fy - 196, 24, (0.58, 0.6, 0.65), 1, "bold", "r")
    text(c, f"{round(v):d} km/h", RX + 8, fy - 196, 30, col, 1, "bold", "l")
    c.restore()


def draw(c, t):
    for lane in range(3):
        lane_(c, t, lane)


EP = {"seconds": T, "draw": draw, "music": "m05_ambient_piano.mp3", "music_vol": 0.5, "mark": "",
      "sfx": [(i * 1.25 + 0.95, "stomp", 0.035) for i in range(8)] + [(0.2, "pedal", 0.06), (5.2, "pedal", 0.06)]}

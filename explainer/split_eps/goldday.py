"""Gold's day in Dubai time, a time map (remake of @trading_with_gs Ddcx7Bkv4F_, 13,980 shares / 14,578 likes, 539K
views, Hindi original, 27.5 s: one 'best time to trade' table filled in line by line, India time). The Hindi page used
the same reference for its world clock (sona24_hi, 25 Dec); the English page never posted it. Same structure: the hook
promise (when gold moves), the times filled in one by one, then the save frame. Ours: one 24 hour strip in Dubai time
with a cursor that walks the day while a live gold chart draws under it, five numbered stops, a habit not rule beat
and the summer shift, then a recap card held for the save.
Times (winter, Dubai = UTC+4, checked 27 Dec 2026): Tokyo 09:00 JST = 04:00; London 08:00 GMT = 12:00; LBMA Gold Price
auctions 10:30 and 15:00 London (LBMA / ICE Benchmark Administration) = 14:30 and 19:00; US data 08:30 ET = 17:30; NYSE
open 09:30 ET = 18:30; London close 16:30 GMT = 20:30. US clocks change 14 Mar 2027, UK 28 Mar 2027: both one hour
earlier in Dubai from then (Tokyo has no daylight saving). Example chart, not live data. Brian calm."""
import math
from split import series, candles, text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import zone, save_box, Y, badge

CAP = {"en": [
 "Gold trades all day, but it really moves at five times. Here they are, in Dubai time.",
 "4 AM, Tokyo opens. Asia is quieter, so price often builds a range... a box.",
 "12 noon, London opens, and price often breaks out of that box.",
 "2:30 and 7 PM: London sets the official gold price. Big orders gather around those times.",
 "5:30, US news lands. Jobs and inflation numbers can make gold jump in seconds.",
 "6:30, New York stocks open while London is still trading. That overlap is usually the busiest stretch of the day.",
 "These are habits, not rules. And from late March, London and New York move one hour earlier.",
 "Save this time map, and send it to the friend who trades gold after work."]}

BLUE = (0.35, 0.62, 1.0)
SX0, SX1, SY = 100, 900, 612          # the 24 hour strip
R = (100, 780, 900, 1240)             # the chart
# the day's path (hour, level): flat night, Asia box, London breakout, auctions, news spike, busy overlap, quiet close
PATH = [(0, .40), (4, .40), (5, .46), (7, .38), (9, .45), (11, .39), (12, .42), (13.5, .58), (14.5, .52), (15, .60),
        (17, .55), (17.5, .56), (17.75, .80), (18.25, .66), (18.75, .74), (19.25, .62), (20, .76), (20.5, .70),
        (22, .73), (24, .71)]
N = 96
DATA = series([(h / 24, v) for h, v in PATH], N, 2712, .012)
STOPS = [(4, "TOKYO", WHITE), (12, "LONDON", BLUE), (14.5, "AUCTION", GOLD), (17.5, "US NEWS", DN),
         (18.5, "NY OPEN", UP), (19, "AUCTION", GOLD)]


def hx(h, shift=0.0): return SX0 + (h % 24) / 24 * (SX1 - SX0) - shift * (SX1 - SX0) / 24


def hm(h):
    hh = int(h) % 24; mm = int(round((h % 1) * 60)) % 60
    return f"{hh:02d}:{mm:02d}"


def strip(c, k, cur, lit, T, shift=0.0):
    """24 hour bar with tick labels, the stop markers (lit: how many shown) and the cursor"""
    if k <= 0: return
    rr(c, SX0 - 10, SY - 16, (SX1 - SX0 + 20) * eout(k), 32, 16); c.set_source_rgba(.12, .13, .18, .95); c.fill()
    for h in range(0, 25, 3):
        text(c, f"{h:02d}", hx(h) if h < 24 else SX1, SY + 52, 22, MUTED, k, "bold")
    # daylight glow between London open and London close
    c.rectangle(hx(12), SY - 16, (hx(20.5) - hx(12)) * eout(k), 32); c.set_source_rgba(*BLUE, .25 * k); c.fill()
    for i, (h, nm, col) in enumerate(STOPS):
        kk = clamp(lit - i)
        if kk <= 0: continue
        sh = 0 if nm == "TOKYO" else shift
        x = hx(h, sh); s = eob(kk) * (1 + .12 * math.sin(T * 5 + i))
        c.save(); c.translate(x, SY - 36); c.scale(s, s)
        c.move_to(-14, -18); c.line_to(14, -18); c.line_to(0, 6); c.close_path(); c.set_source_rgba(*col, 1); c.fill()
        c.restore()
    if cur is not None:
        x = hx(cur)
        c.set_source_rgba(*GOLD, k); c.set_line_width(4); c.move_to(x, SY - 22); c.line_to(x, SY + 22); c.stroke()
        c.arc(x, SY, 12, 0, 2 * math.pi); c.fill()
        c.set_source_rgba(*GOLD, .18 * k); c.set_line_width(2); c.set_dash([6, 8])
        c.move_to(x, SY + 70); c.line_to(x, R[3]); c.stroke(); c.set_dash([])
    text(c, "DUBAI TIME", SX0 - 8, SY - 62, 24, GOLD, k, "bold", "l")


def chart(c, cur, a=1.0):
    candles(c, R, DATA, clamp(cur / 24), a, (0.28, 0.9))


def clock(c, h, k, col=WHITE):
    if k <= 0: return
    rr(c, 100, 668, 250, 84, 18); c.set_source_rgba(.06, .07, .1, .95 * k); c.fill_preserve()
    c.set_source_rgba(*col, .8 * k); c.set_line_width(3); c.stroke()
    text(c, hm(h), 225, 732, 64, col, k, "anton")


def tag(c, s, k, col, x=640):
    pill(c, s, x, 712, k, col, INK if col in (GOLD, WHITE, UP) else WHITE, 30, 16)


def walk(x, h0, h1, a=0.0, b=0.6):
    """cursor hour for this beat: eases from h0 to h1 between beat fractions a and b"""
    return h0 + (h1 - h0) * ease(clamp((x.f - a) / (b - a)))


def b0(x):   # the whole day plays fast, the five times pop on the strip
    c = x.c; cur = 24 * clamp(.25 + x.f * 1.3)
    chart(c, cur); strip(c, 1, cur, 6 * clamp((x.f - x.ws("five")) * 4), x.T)
    clock(c, cur, 1)
    tag(c, "5 TIMES GOLD MOVES", x.k(x.ws("five"), .1), GOLD)


def b1(x):
    c = x.c; cur = walk(x, 3, 11.75, 0, .85)
    chart(c, cur); strip(c, 1, cur, 1, x.T); clock(c, max(4, cur) if x.f > .12 else cur, 1)
    tag(c, "TOKYO OPENS", x.k(x.ws("Tokyo"), .1), WHITE)
    kb = x.k(x.ws("box"), .25)
    if kb > 0:   # the Asian range box
        y0, y1 = Y(R, (.35 - .28) / .62), Y(R, (.50 - .28) / .62)
        w = (hx(12) - hx(4)) * eout(kb)
        c.rectangle(hx(4), y1, w, y0 - y1); c.set_source_rgba(*WHITE, .10); c.fill()
        c.rectangle(hx(4), y1, w, y0 - y1); c.set_source_rgba(*WHITE, .8); c.set_line_width(3); c.stroke()
        text(c, "ASIAN RANGE", hx(4) + 12, y1 - 14, 26, WHITE, kb, "bold", "l")


def asianbox(c, a=1.0):
    y0, y1 = Y(R, (.35 - .28) / .62), Y(R, (.50 - .28) / .62)
    c.rectangle(hx(4), y1, hx(12) - hx(4), y0 - y1); c.set_source_rgba(*WHITE, .08 * a); c.fill()
    c.rectangle(hx(4), y1, hx(12) - hx(4), y0 - y1); c.set_source_rgba(*WHITE, .6 * a); c.set_line_width(3); c.stroke()
    return y1


def b2(x):
    c = x.c; cur = walk(x, 11.75, 14, .05, .9)
    y1 = asianbox(c); chart(c, cur); strip(c, 1, cur, 2, x.T); clock(c, max(12, cur), 1, BLUE)
    tag(c, "LONDON OPENS", x.k(x.ws("London"), .1), BLUE)
    kb = x.k(x.ws("breaks"), .2)
    if kb > 0:   # breakout arrow over the box top
        ax = hx(13.4); c.set_source_rgba(*UP, kb); c.set_line_width(7); c.set_line_cap(1)
        c.move_to(ax, y1 + 10); c.line_to(ax, y1 - 90 * eout(kb)); c.stroke()
        c.move_to(ax - 22, y1 - 70 * eout(kb)); c.line_to(ax, y1 - 98 * eout(kb)); c.line_to(ax + 22, y1 - 70 * eout(kb)); c.stroke()
        pill(c, "BREAKOUT", ax + 40, y1 - 130, kb, UP, INK, 28, 14)


def b3(x):
    c = x.c; k2 = x.k(x.ws("7"), .2)
    cur = walk(x, 14, 14.5, 0, .2) if k2 <= 0 else 14.5 + 4.5 * ease(k2)
    asianbox(c, .5); chart(c, cur); strip(c, 1, cur, 3 + clamp(k2 * 3) * 3, x.T)
    clock(c, cur, 1, GOLD)
    tag(c, "OFFICIAL GOLD PRICE", x.k(x.ws("official"), .1), GOLD)
    for h, kk in ((14.5, x.k(.05, .15)), (19, k2)):
        if kk <= 0: continue   # pulsing ring on the chart at each auction
        r = 34 + 10 * math.sin(x.T * 6)
        c.set_source_rgba(*GOLD, .9 * kk); c.set_line_width(5); c.arc(hx(h), R[1] + 40, r * eob(kk), 0, 2 * math.pi); c.stroke()
        text(c, "AUCTION", hx(h), R[1] + 110, 24, GOLD, kk, "bold")
    pill(c, "BIG ORDERS GATHER", 540, 1180, x.k(x.ws("Big"), .1), (0.12, 0.13, 0.18), WHITE, 28, 14, False)


def b4(x):
    c = x.c; cur = walk(x, 17.3, 18.1, .2, .75)
    asianbox(c, .4); chart(c, cur); strip(c, 1, cur, 4, x.T); clock(c, max(17.5, cur), 1, DN)
    tag(c, "US NEWS", x.k(x.ws("news"), .1), DN)
    kj = x.k(x.ws("Jobs"), .1); ki = x.k(x.ws("inflation"), .1)
    pill(c, "JOBS", 470, 830, kj, (0.12, 0.13, 0.18), WHITE, 28, 14, False)
    pill(c, "INFLATION", 640, 830, ki, (0.12, 0.13, 0.18), WHITE, 28, 14, False)
    kp = x.k(x.ws("jump"), .1)
    if kp > 0:   # flash behind the spike candle
        import cairocffi as cairo
        gx = hx(17.8); g = cairo.RadialGradient(gx, Y(R, .75), 0, gx, Y(R, .75), 160)
        g.add_color_stop_rgba(0, *DN, .45 * kp * (.6 + .4 * math.sin(x.T * 12))); g.add_color_stop_rgba(1, *DN, 0); c.set_source(g); c.paint()
        pill(c, "IN SECONDS", gx - 260, Y(R, .62), kp, DN, WHITE, 28, 14)


def b5(x):
    c = x.c; cur = walk(x, 18.1, 21, .05, .9)
    ko = x.k(x.ws("overlap"), .3)
    if ko > 0:   # the London and New York overlap band
        c.rectangle(hx(18.5), R[1] + 60, (hx(20.5) - hx(18.5)) * eout(ko), R[3] - R[1] - 60)
        c.set_source_rgba(*UP, .12 + .05 * math.sin(x.T * 5)); c.fill()
        text(c, "OVERLAP", (hx(18.5) + hx(20.5)) / 2, R[1] + 96, 26, UP, ko, "bold")
        text(c, "18:30 TO 20:30", (hx(18.5) + hx(20.5)) / 2, R[3] + 34, 24, UP, ko, "bold")
    asianbox(c, .3); chart(c, cur); strip(c, 1, cur, 5, x.T); clock(c, max(18.5, cur) if x.f < .5 else 18.5, 1, UP)
    tag(c, "NEW YORK OPENS", x.k(x.ws("New"), .1), UP)
    pill(c, "BUSIEST STRETCH", 330, 900, x.k(x.ws("busiest"), .1), UP, INK, 28, 14)


def b6(x):
    c = x.c; ks = x.k(x.ws("March"), .35)
    chart(c, 24, .35); strip(c, 1, None, 6, x.T, shift=ease(ks))
    tag(c, "HABITS, NOT RULES", clamp(.4 + x.k(0, .1)), WHITE, 540)
    if ks > 0:
        pill(c, "FROM LATE MARCH: 1 HOUR EARLIER", 540, 840, ks, BLUE, WHITE, 30, 16)
        pill(c, "TOKYO STAYS 04:00", 540, 930, x.k(x.ws("earlier"), .1), (0.12, 0.13, 0.18), WHITE, 26, 12, False)


ROWS = [("04:00", "TOKYO OPENS: ASIAN BOX", WHITE), ("12:00", "LONDON OPENS: BREAKOUT", BLUE),
        ("14:30 + 19:00", "GOLD PRICE AUCTIONS", GOLD), ("17:30", "US NEWS", DN), ("18:30", "NY OPEN: BUSIEST", UP)]


def recap(c, k, T):
    rr(c, 90, 560, 830, 560, 26); c.set_source_rgba(.05, .06, .09, .97 * k); c.fill_preserve()
    c.set_source_rgba(*GOLD, .7 * k); c.set_line_width(3); c.stroke()
    text(c, "GOLD IN DUBAI TIME (WINTER)", 505, 618, 34, GOLD, k, "anton")
    for i, (t, s, col) in enumerate(ROWS):
        kk = clamp(k * 3 - i * .35); y = 700 + i * 82
        if kk <= 0: continue
        dx = 40 * (1 - eout(kk))
        text(c, t, 130 + dx, y, 40, col, kk, "anton", "l", maxw=270)
        text(c, s, 420 + dx, y, 32, WHITE, kk, "bold", "l", maxw=480)
    text(c, "Summer: London and New York 1 hour earlier", 505, 1090, 26, MUTED, k, "bold")


def b7(x):
    c = x.c; chart(c, 24, .2)
    recap(c, clamp(.6 + x.k(0, .1)), x.T)
    save_box(c, x.k(x.ws("Save"), .1), 1210)


EP = {"voice": {"en": "goldday_en"}, "cap": CAP, "hook": {"en": ["GOLD MOVES AT 5 TIMES", "HERE THEY ARE, DUBAI TIME"]},
      "foot": {"en": "Example chart, not live data. Education only, not financial advice."},
      "tempo": {"en": 1.1}, "gap": 0.22, "icons": False, "music": "m05_ambient_piano.mp3",
      "layout": ["gold"] * 8, "beats": [b0, b1, b2, b3, b4, b5, b6, b7], "alive": True,
      "glow": {"en": ((0.9, 0.65, 0.15), (0.35, 0.62, 1.0))}}

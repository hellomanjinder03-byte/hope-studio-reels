"""Greed vs discipline, same desk (remake of @bycoinvo DGvVQigyqbL, 72,798 shares / 713,958 likes, 17.96M views, a
wordless 7 s neon loop). Same structure: two identical stick traders at two desks, GREED and DISCIPLINE, profit counters
climbing in sync ($2,951, $6,221, $10,377, $10,545); DISCIPLINE stands up at his target and walks out, GREED stays,
slides to $7,850 and then to minus $2,487 and holds his head; DISCIPLINE's counter stays on the empty chair.
Ours: the payoff frame first (one kept $10,545, the other is negative), then the day replayed with a narrator (Brian,
calm), a live mini chart on each monitor, and a 3 rule save card (LEARNINGS 26 Dec: stories end on a save card).
Example numbers, not real accounts."""
import math
from split import text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import save_box
from ms import stick

CAP = {"en": [
 "Same trades, same skill. One kept $10,000, the other lost it all.",
 "Two traders, same desk, same start. Both at zero.",
 "Same entries, same exits. Profit climbs together, all the way to $10,000.",
 "Then one hits his daily target, the number where he stops, and walks away.",
 "The other stays for one more trade. $10,000 slips to $7,000.",
 "He forces bigger trades to win it back, and ends at minus $2,400.",
 "Three rules: set a daily target, cap your trades, and leave when you hit either.",
 "Save this, and send it to the friend who never logs off."]}

GF, DF = 870, 1235          # floor of the GREED row and the DISCIPLINE row
DESK = 250                  # desk centre x
CH = 420                    # chair x
GREY = (0.55, 0.57, 0.62)


def money(v):
    s = f"${abs(int(round(v))):,}"
    return s   # no minus sign on screen (no hyphen rule): a loss shows in red under "LOSS TODAY"


def path(vals, k):
    """value along a list of stops, k 0..1, with a small ease on each step"""
    n = len(vals) - 1; u = clamp(k) * n; i = min(n - 1, int(u)); f = ease(u - i)
    return vals[i] + (vals[i + 1] - vals[i]) * f


def desk(c, fl, T, trend, a=1.0, live=True):
    """desk, monitor with a live mini chart (trend: +1 green run, -1 red run), chair"""
    c.set_source_rgba(0.78, 0.8, 0.85, 0.9 * a); rr(c, DESK - 120, fl - 128, 240, 14, 4); c.fill()     # top
    rr(c, DESK - 40, fl - 116, 80, 116, 6); c.set_source_rgba(0.35, 0.37, 0.42, a); c.fill()           # pedestal
    c.rectangle(DESK - 4, fl - 160, 8, 34); c.set_source_rgba(0.6, 0.62, 0.68, a); c.fill()            # stand
    rr(c, DESK - 110, fl - 290, 160, 132, 10); c.set_source_rgba(0.12, 0.13, 0.17, a); c.fill_preserve()
    c.set_source_rgba(0.6, 0.62, 0.68, a); c.set_line_width(4); c.stroke()
    if live:   # little scrolling candles on the screen
        for i in range(7):
            ph = T * 2.2 + i * 0.9; up = (math.sin(ph * 1.7 + i) * 0.6 + trend * 0.7) > 0
            h = 14 + 16 * abs(math.sin(ph)); y0 = fl - 224 - trend * (i - 3) * 6 + 6 * math.sin(ph)
            c.set_source_rgba(*(UP if up else DN), 0.9 * a)
            c.rectangle(DESK - 96 + i * 21, y0 - h / 2, 11, h); c.fill()
    # chair
    c.set_source_rgba(0.85, 0.86, 0.9, 0.85 * a); c.set_line_width(7); c.set_line_cap(1)
    c.move_to(CH - 40, fl - 92); c.line_to(CH + 40, fl - 92); c.stroke()
    c.move_to(CH + 42, fl - 92); c.line_to(CH + 58, fl - 210); c.stroke()
    c.move_to(CH, fl - 92); c.line_to(CH, fl - 20); c.stroke()
    c.move_to(CH - 34, fl - 6); c.line_to(CH + 34, fl - 6); c.stroke()
    c.set_source_rgba(1, 1, 1, 0.25 * a); c.set_line_width(3); c.move_to(60, fl); c.line_to(900, fl); c.stroke()


def trader(c, fl, col, T, pose="type", walk=0.0, a=1.0):
    """pose type (hands on the keys), slump (hands on the head), stand + walk 0..1 (leaves to the right)"""
    if pose == "type":
        hip = (CH - 6, fl - 108); sh = (CH - 40, fl - 196)
        j = 5 * math.sin(T * 22); j2 = 5 * math.sin(T * 22 + 2)
        hands = ((DESK + 70 + j, fl - 140), (DESK + 92 + j2, fl - 142))
        feet = ((CH - 66, fl - 2), (CH - 52, fl - 2))
        stick(c, hip, sh, hands, feet, 1.35, col, a=a, abend=(-1, -1), lbend=(1, 1))
    elif pose == "slump":
        hip = (CH - 6, fl - 108); sh = (CH - 54, fl - 180); r = 3 * math.sin(T * 3)
        hands = ((CH - 88 + r, fl - 236), (CH - 64 - r, fl - 250))
        feet = ((CH - 66, fl - 2), (CH - 52, fl - 2))
        stick(c, hip, sh, hands, feet, 1.35, col, a=a, abend=(1, 1), lbend=(1, 1))
    else:
        rise = clamp(walk * 4); w = clamp(walk * 1.25 - 0.2)
        x = CH + 20 - 480 * w; st = math.sin(w * 30)
        hip = (x, fl - 108 - 18 * ease(rise)); sh = (x - 6 + 10 * (1 - rise), hip[1] - 96)
        hands = ((x - 26 + 16 * st, hip[1] + 10), (x + 26 - 16 * st, hip[1] + 10))
        feet = ((x - 30 * st, fl - 2), (x + 30 * st, fl - 2))
        stick(c, hip, sh, hands, feet, 1.35, col, a=a * (1 - clamp((w - 0.75) * 4)), abend=(1, -1), lbend=(-1, -1))


def counter(c, fl, v, col, a=1.0, pop=0.0):
    text(c, "LOSS TODAY" if v < -0.5 else "PROFIT TODAY", 660, fl - 230, 26, DN if v < -0.5 else MUTED, a, "bold")
    s = 1 + 0.18 * pop
    c.save(); c.translate(660, fl - 150); c.scale(s, s)
    text(c, money(v), 0, 0, 86, DN if v < 0 else col, a, "anton", maxw=420)
    c.restore()


def label(c, fl, s, col, a=1.0, T=0):
    g = 0.75 + 0.25 * math.sin(T * 2.5)
    text(c, s, DESK + 60, fl - 306, 40, col, a * g, "anton")


def clock(c, T, h, k=1.0):
    """a wall clock and the trading day time, h in hours"""
    if k <= 0: return
    cx, cy = 300, 440
    c.arc(cx, cy, 44, 0, 2 * math.pi); c.set_source_rgba(.06, .07, .1, .95 * k); c.fill_preserve(); c.set_source_rgba(*GOLD, k); c.set_line_width(4); c.stroke()
    for ang, L, w in (((h % 12) / 12 * 2 * math.pi, 24, 6), ((h % 1) * 2 * math.pi, 34, 4)):
        c.set_source_rgba(*WHITE, k); c.set_line_width(w); c.move_to(cx, cy); c.line_to(cx + L * math.sin(ang), cy - L * math.cos(ang)); c.stroke()
    hh, mm = int(h), int((h % 1) * 60)
    text(c, f"{hh:02d}:{mm:02d}", 370, 462, 64, WHITE, k, "anton", "l")
    text(c, "SAME DAY", 560, 462, 34, MUTED, k, "bold", "l")


def scene(x, gv, dv, gpose="type", dpose="type", dwalk=0.0, gtrend=1, dtrend=1, a=1.0, dlive=True):
    c, T = x.c, x.T
    hrs = {1: (9, 9.2), 2: (9.2, 13), 3: (13, 13.5), 4: (13.5, 15.5), 5: (15.5, 19)}
    if x.b in hrs:
        h0, h1 = hrs[x.b]; clock(c, T, h0 + (h1 - h0) * x.f, a)
    for fl, nm, col, v, pose, wk, tr, live in ((GF, "GREED", WHITE, gv, gpose, 0, gtrend, True),
                                             (DF, "DISCIPLINE", GOLD, dv, dpose, dwalk, dtrend, dlive)):
        desk(c, fl, T, tr, a, live)
        label(c, fl, nm, col, a, T)
        trader(c, fl, col, T, pose, wk, a)
        counter(c, fl, v, col, a)


def b0(x):   # payoff first: one kept the money, the other is red
    k = x.f
    gv = path([10545, 7850, -2487], clamp(k * 2.2))
    scene(x, gv, 10545, gpose="slump" if gv < 0 else "type", dpose="walk", dwalk=1.0, gtrend=-1, dlive=False)
    pill(x.c, "KEPT IT", 660, DF - 60, x.k(x.ws("kept"), .1), GOLD, INK, 30, 14)
    pill(x.c, "LOST IT ALL", 660, GF - 60, x.k(x.ws("lost"), .1), DN, WHITE, 30, 14)


def b1(x):
    scene(x, 0, 0)
    pill(x.c, "SAME DESK, SAME START", 680, 560, x.k(x.ws("same", 1), .1), GOLD, INK, 30, 14)


def b2(x):
    v = path([0, 2951, 6221, 6365, 10377], clamp(x.f * 1.15))
    scene(x, v, v)
    pill(x.c, "SAME ENTRIES, SAME EXITS", 680, 560, x.k(0, .1), (0.12, 0.13, 0.18), WHITE, 30, 14, False)


def b3(x):
    kw = x.k(x.ws("stops"), .5)
    scene(x, 10545, 10545, dpose="walk" if kw > 0 else "type", dwalk=kw, dlive=kw <= 0)
    kt = x.k(x.ws("target"), .1)
    if kt > 0:   # the daily target line flashes on his counter
        pill(x.c, "DAILY TARGET HIT", 660, DF - 60, kt, GOLD, INK, 30, 14)


def b4(x):
    gv = path([10545, 10545, 9120, 7850], clamp(x.f * 1.1))
    scene(x, gv, 10545, dpose="walk", dwalk=1.0, gtrend=-1, dlive=False)
    pill(x.c, "ONE MORE TRADE...", 660, GF - 60, x.k(x.ws("one"), .1), (0.12, 0.13, 0.18), WHITE, 30, 14, False)


def b5(x):
    gv = path([7850, 4100, 900, -2487], clamp(x.f * 1.1))
    kf = x.k(x.ws("ends"), .2)
    scene(x, gv, 10545, gpose="slump" if kf > 0 else "type", dpose="walk", dwalk=1.0, gtrend=-1, dlive=False)
    pill(x.c, "BIGGER TRADES", 660, GF - 60, x.k(x.ws("bigger"), .1), DN, WHITE, 30, 14)
    pill(x.c, "STILL $10,545", 660, DF - 60, x.k(x.ws("ends"), .1), GOLD, INK, 30, 14)


def rules(c, k, hi=(1, 1, 1)):
    rows = [("1", "SET A DAILY TARGET", GOLD), ("2", "CAP YOUR TRADES", WHITE), ("3", "HIT EITHER? LEAVE", UP)]
    for i, (n, s, col) in enumerate(rows):
        kk = clamp(hi[i]); y = 720 + i * 120
        if kk <= 0: continue
        dx = 80 * (1 - eout(kk))
        rr(c, 150 + dx, y - 48, 780, 96, 20); c.set_source_rgba(.08, .09, .13, .97 * kk); c.fill_preserve()
        c.set_source_rgba(*col, .7 * kk); c.set_line_width(3); c.stroke()
        text(c, n, 215 + dx, y + 20, 56, GOLD, kk, "anton")
        text(c, s, 280 + dx, y + 18, 50, col, kk, "anton", "l", maxw=620)


def b6(x):
    scene(x, -2487, 10545, gpose="slump", dpose="walk", dwalk=1.0, gtrend=-1, a=0.25, dlive=False)
    rules(x.c, 1, (x.k(x.ws("target"), .12), x.k(x.ws("cap"), .12), x.k(x.ws("leave"), .12)))
    pill(x.c, "3 RULES FROM HIS DESK", 540, 600, clamp(.5 + x.k(0, .1)), GOLD, INK, 32, 16)


def b7(x):
    scene(x, -2487, 10545, gpose="slump", dpose="walk", dwalk=1.0, gtrend=-1, a=0.18, dlive=False)
    rules(x.c, 1)
    save_box(x.c, x.k(x.ws("Save"), .1), 1130)


EP = {"voice": {"en": "greeddesk_en"}, "cap": CAP, "hook": {"en": ["SAME TRADES, SAME SKILL", "ONE KEPT $10,545"]},
      "foot": {"en": "Example numbers, not a real account. Education only, not financial advice."},
      "layout": ["gold"] * 8, "beats": [b0, b1, b2, b3, b4, b5, b6, b7], "music": "m05_ambient_piano.mp3", "alive": True,
      "icons": False, "glow": {"en": ((0.9, 0.9, 0.95), (1.0, 0.78, 0.25))}}

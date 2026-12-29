"""SMC shorthand you must know (remake of @jtradrfx DMsIYd8MG4X, 47,772 shares / 198K likes, 5.55M views: a wordless
still card listing 24 trading abbreviations that people save). Same promise (read the letters on any SMC chart), cut to
the 12 SMC letters a chart actually shows, and each one is ACTED OUT on one live gold chart as the voice names it, so the
last frame is a fully labelled chart (the save frame). Kept apart from words12 (beginner words). Example chart, Brian calm."""
import math
from split import text, pill, rr, clamp, ease, eout, eob, series, candles, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import save_box
from split_eps.scripts29 import SMC24

CAP = {"en": SMC24["cap"]}
R = (110, 635, 930, 1250)
P = [(0, .86), (.05, .70), (.09, .78), (.15, .52), (.19, .60), (.26, .25), (.31, .42), (.37, .25), (.41, .12), (.44, .30),
     (.50, .50), (.54, .40), (.60, .66), (.64, .57), (.70, .78), (.75, .87), (.79, .77), (.84, .87), (.90, .72), (.96, .66), (1, .70)]
DATA = series(P, 50, 11, .012)
TILES = ["BOS", "CHoCH", "EQH", "EQL", "BSL", "SSL", "LS", "OB", "FVG", "POI", "SL", "TP"]
BEAT = [1, 1, 2, 2, 3, 3, 4, 5, 5, 6, 6, 6]
BLUE = (0.35, 0.62, 1.0)
PURP = (0.72, 0.50, 1.0)


def X(u): return R[0] + u * (R[2] - R[0])
def Yv(v): return R[3] - v * (R[3] - R[1])


def kt(x, i):
    if x.b > BEAT[i]: return 1.0
    if x.b < BEAT[i]: return 0.0
    return x.k(x.ws(TILES[i]), .1)


def tiles(x):
    c = x.c; n = sum(1 for i in range(12) if kt(x, i) >= 1)
    for i, s in enumerate(TILES):
        cx, cy = 150 + 156 * (i % 6), 440 + 82 * (i // 6)
        ki = clamp(.6 + x.T * 3 - i * .08) if x.b == 0 else 1
        if ki <= 0: continue
        dk = kt(x, i); on = x.b == BEAT[i] and dk > 0
        s_ = eob(ki) * (1 + (.07 * math.sin(x.T * 7) if on else 0))
        c.save(); c.translate(cx, cy); c.scale(s_, s_)
        rr(c, -68, -32, 136, 64, 14)
        c.set_source_rgba(*((.18, .14, .04) if on else (.07, .08, .12)), .97); c.fill_preserve()
        c.set_source_rgba(*(GOLD if dk > 0 else (.3, .31, .38)), 1); c.set_line_width(4 if on else 2.5); c.stroke()
        text(c, s, 0, 12, 34, GOLD if on else (WHITE if dk >= 1 else MUTED), 1, "anton", maxw=120)
        c.restore()
    if x.b > 0:
        pill(c, f"{n} / 12", 540, 584, 1, (0.12, 0.13, 0.18), GOLD, 26, 12, False)


def lvl(c, v, u0, u1, col, k, dash=True, w=4):
    if k <= 0: return
    c.set_source_rgba(*col, .95); c.set_line_width(w)
    if dash: c.set_dash([14, 10])
    c.move_to(X(u0), Yv(v)); c.line_to(X(u0 + (u1 - u0) * eout(k)), Yv(v)); c.stroke(); c.set_dash([])


def tag(c, s, u, v, k, col, fg=INK):
    pill(c, s, X(u), Yv(v), k, col, fg, 26, 12)


def flags(c, us, v0, v1, col, k, T, pop=0.0):
    """little stop orders waiting beyond a level"""
    if k <= 0: return
    for j, u in enumerate(us):
        kk = clamp(k * len(us) - j * .7)
        if kk <= 0: continue
        v = v0 + (v1 - v0) * ((j * 37) % 10) / 10
        x, y = X(u), Yv(v) + 3 * math.sin(T * 5 + j)
        if pop > 0:   # popped: fly up and fade
            y -= 60 * pop; kk *= 1 - pop
        c.set_source_rgba(*col, kk); c.rectangle(x - 9, y - 7, 18, 14); c.fill()
        c.set_source_rgba(1, 1, 1, .8 * kk); c.set_line_width(2); c.move_to(x - 9, y - 7); c.line_to(x - 9, y + 16); c.stroke()


def box(c, u0, u1, v0, v1, col, k, T=0):
    if k <= 0: return
    w = (X(u1) - X(u0)) * eout(k)
    c.rectangle(X(u0), Yv(v1), w, Yv(v0) - Yv(v1)); c.set_source_rgba(*col, .22 + .06 * math.sin(T * 5)); c.fill()
    c.rectangle(X(u0), Yv(v1), w, Yv(v0) - Yv(v1)); c.set_source_rgba(*col, .95); c.set_line_width(3); c.stroke()


def chart(x, reveal=1.0, a=1.0):
    c = x.c
    rr(c, R[0] - 20, R[1] - 20, R[2] - R[0] + 40, R[3] - R[1] + 40, 24); c.set_source_rgba(.05, .06, .09, .85); c.fill_preserve()
    c.set_source_rgba(*GOLD, .35); c.set_line_width(2.5); c.stroke()
    candles(c, R, DATA, reveal, a, (0, 1))


def anns(x):
    """every label stays once it has been explained; the current beat draws its own in step with the voice"""
    c, T = x.c, x.T
    K = lambda i: kt(x, i)
    # 1 BOS and CHoCH
    lvl(c, .42, .31, .50, PURP, K(1)); tag(c, "CHoCH", .36, .55, K(1), PURP)
    lvl(c, .50, .50, .62, GOLD, K(0)); tag(c, "BOS", .52, .62, K(0), GOLD)
    # 2 equal highs and lows
    for (u, v, i) in ((.75, .87, 2), (.84, .87, 2), (.26, .25, 3), (.37, .25, 3)):
        if K(i) > 0:
            c.arc(X(u), Yv(v), (13 + 3 * math.sin(T * 6)) * eob(K(i)), 0, 2 * math.pi); c.set_source_rgba(*WHITE, .55); c.fill()
    lvl(c, .87, .73, .88, WHITE, K(2), True, 3); tag(c, "EQH", .955, .80, K(2), WHITE)
    lvl(c, .25, .24, .40, WHITE, K(3), True, 3); tag(c, "EQL", .14, .32, K(3), WHITE)
    # 3 liquidity: stops beyond the equal levels
    flags(c, [.73 + j * .017 for j in range(9)], .925, .955, UP, K(4), T)
    tag(c, "BSL", .62, .93, K(4), UP)
    pop = clamp((x.f - x.ws("grabs")) / .25) if x.b == 4 else (1.0 if x.b > 4 else 0.0)
    flags(c, [.23 + j * .018 for j in range(9)], .17, .21, DN, K(5), T, pop)
    tag(c, "SSL", .14, .14, K(5) * (1 - .6 * pop), DN, WHITE)
    # 4 the sweep
    ks = K(6)
    if ks > 0:
        c.set_source_rgba(*GOLD, 1); c.set_line_width(5)
        c.arc(X(.41), Yv(.13), 44 * eout(ks) + 3 * math.sin(T * 6), 0, 2 * math.pi); c.stroke()
        tag(c, "LS = SWEEP", .30, .05, ks, GOLD)
    # 5 order block and fair value gap
    box(c, .385, .44, .11, .25, BLUE, K(7), T); tag(c, "OB", .52, .17, K(7), BLUE)
    box(c, .445, .495, .33, .42, PURP, K(8), T); tag(c, "FVG", .58, .32, K(8), PURP)
    # 6 POI, SL, TP
    kp = K(9)
    if kp > 0:
        c.rectangle(X(.37), Yv(.44), (X(1) - X(.37)) * eout(kp), Yv(.10) - Yv(.44)); c.set_source_rgba(*GOLD, .07 + .04 * math.sin(T * 4)); c.fill()
        tag(c, "POI: WAIT HERE", .80, .30, kp, GOLD)
    lvl(c, .055, .30, 1, DN, K(10), False, 4); tag(c, "SL", .90, .055, K(10), DN, WHITE)
    lvl(c, .99, .55, 1, UP, K(11), False, 4); tag(c, "TP", .48, .99, K(11), UP)


def b0(x):
    tiles(x); chart(x, clamp(.35 + x.T / 3.2))


def mk(i):
    def b(x):
        tiles(x); chart(x); anns(x)
    return b


def b7(x):
    c = x.c; tiles(x); chart(x, 1, .5); anns(x)
    ks = x.k(x.ws("Save"), .1)
    pill(c, "LETTERS ARE NOT A SETUP", 540, 760, x.k(0, .1) * (1 - ks), (0.12, 0.13, 0.18), WHITE, 32, 14, False)
    save_box(c, ks, 930)


EP = {"voice": {"en": "smc24_en"}, "cap": CAP, "hook": {"en": ["12 SMC LETTERS", "READ ANY SMC CHART"]},
      "foot": {"en": "Example chart, not live data. Education only, not financial advice."},
      "tempo": {"en": 1.12}, "gap": 0.22, "icons": False, "music": "m08_deep_house_min.mp3",
      "layout": ["gold"] * 8, "beats": [b0] + [mk(i) for i in range(1, 7)] + [b7], "alive": True}

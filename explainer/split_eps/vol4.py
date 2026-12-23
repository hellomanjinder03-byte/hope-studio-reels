"""Volume + price, the 4 combos (remake of @thetraderkaushik DOoA4VnkZM-, 349,603 shares / 734,148 likes, 13.2M views).
Same structure: hook (master volume), what a volume bar really is (total trading, not buyers or sellers), interest,
then the 4 price and volume combos in order, the closing promise (we swap their 'guarantee' for an honest where it
fails beat), save + share. Our look: live gold chart on top, volume bars growing or shrinking underneath, a fuel
gauge that drains or fills with the volume, a 2x2 recap grid as the save frame."""
import math
from split import series, candles, text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import hero, badge, zone, note, save_box, Y

CAP = {"en": [
 "Gold is falling. Will it keep falling, or turn? The bars under the chart tell you.",
 "A volume bar is not buyers or sellers. It shows how much trading happened. Tall bar, lots of interest.",
 "One. Price falling, volume shrinking. Sellers are running out, so the drop can turn.",
 "Two. Price falling, volume growing. Sellers are serious, and the drop can keep going.",
 "Three. Price rising, volume growing. Buyers are serious, and the rise has fuel.",
 "Four. Price rising, volume shrinking. Buyers are getting tired, so the rise can turn.",
 "Where it fails: volume warns, it never promises. Wait for a key level and a candle that confirms.",
 "Save this, and send it to the friend who ignores the bars under the chart."]}

PR = (90, 640, 940, 1010)      # price panel
VR = (90, 1040, 940, 1250)     # volume panel
N = 16
BLUE = (0.35, 0.6, 1.0)


def vols(trend, seed):
    """volume heights 0..1: trend +1 growing, -1 shrinking"""
    out = []
    for i in range(N):
        u = i / (N - 1); base = 0.55 + 0.4 * trend * (u - 0.5)
        out.append(clamp(base + 0.12 * math.sin(i * 2.3 + seed)))
    return out


FALL = series([(0, .85), (.35, .62), (.5, .68), (1, .2)], N, 51, .035)
RISE = series([(0, .2), (.4, .5), (.55, .44), (1, .85)], N, 52, .035)
COMBOS = [  # (price data, volume trend, label, verdict, colour, gauge empties?)
    (FALL, -1, "PRICE DOWN + VOLUME DOWN", "SELLERS RUNNING OUT", UP, "turn"),
    (FALL, +1, "PRICE DOWN + VOLUME UP", "SELLERS SERIOUS", DN, "running"),
    (RISE, +1, "PRICE UP + VOLUME UP", "BUYERS SERIOUS", UP, "fuel"),
    (RISE, -1, "PRICE UP + VOLUME DOWN", "BUYERS TIRED", DN, "tired"),
]


def chart(c, data, vol, reveal, a=1.0, hl=None):
    pts = candles(c, PR, data, clamp(reveal), a, (0.0, 1.0))
    cw = (VR[2] - VR[0]) / len(data); shown = reveal * len(data)
    for i, v in enumerate(vol):
        k = clamp(shown - i)
        if k <= 0: break
        o, h, l, cl = data[i]; col = UP if cl >= o else DN
        hh = (VR[3] - VR[1]) * v * eout(k)
        x0 = VR[0] + i * cw + cw * 0.18
        rr(c, x0, VR[3] - hh, cw * 0.64, hh, 4); c.set_source_rgba(*col, 0.75 * a); c.fill()
    c.set_source_rgba(1, 1, 1, 0.25 * a); c.set_line_width(2); c.move_to(VR[0], VR[1] - 12); c.line_to(VR[2], VR[1] - 12); c.stroke()
    text(c, "VOLUME", VR[0] + 6, VR[1] + 22, 22, MUTED, a, "bold", "l")
    return pts


def trendline(c, vol, k, col):
    """a dashed line over the tops of the volume bars, drawn left to right"""
    if k <= 0: return
    cw = (VR[2] - VR[0]) / N
    y0 = VR[3] - (VR[3] - VR[1]) * (sum(vol[:3]) / 3); y1 = VR[3] - (VR[3] - VR[1]) * (sum(vol[-3:]) / 3)
    x0, x1 = VR[0] + cw, VR[2] - cw; e = eout(k)
    c.set_source_rgba(*col, 1); c.set_line_width(6); c.set_dash([16, 10])
    c.move_to(x0, y0 - 18); c.line_to(x0 + (x1 - x0) * e, y0 - 18 + (y1 - y0) * e); c.stroke(); c.set_dash([])


def gauge(c, x, y, lvl, k, col, label):
    """a fuel gauge: needle at lvl 0..1"""
    if k <= 0: return
    s = eob(k); c.save(); c.translate(x, y); c.scale(s, s)
    c.arc(0, 0, 78, math.pi, 2 * math.pi); c.set_source_rgba(0.08, 0.09, 0.13, 0.95); c.fill()
    c.set_line_width(12)
    c.arc(0, 0, 64, math.pi, math.pi * 1.33); c.set_source_rgba(*DN, 1); c.stroke()
    c.arc(0, 0, 64, math.pi * 1.67, math.pi * 2); c.set_source_rgba(*UP, 1); c.stroke()
    a = math.pi + math.pi * clamp(lvl)
    c.set_source_rgba(*WHITE, 1); c.set_line_width(6); c.move_to(0, 0); c.line_to(58 * math.cos(a), 58 * math.sin(a)); c.stroke()
    c.arc(0, 0, 9, 0, 2 * math.pi); c.fill()
    text(c, "E", -62, 26, 22, DN, 1, "anton"); text(c, "F", 62, 26, 22, UP, 1, "anton")
    c.restore()
    text(c, label, x, y + 52, 22, col, k, "bold")


def b0(x):
    c = x.c; vol = vols(+0.2, 1)
    chart(c, FALL, vol, clamp(0.45 + x.f * 1.5))
    k1 = x.k(x.ws("keep"), .1); k2 = x.k(x.ws("turn"), .1)
    pill(c, "KEEP FALLING?", 330, 575, k1, DN, WHITE, 32, 16)
    pill(c, "OR TURN?", 760, 575, k2, UP, INK, 32, 16)
    kb = x.k(x.ws("bars"), .1)
    if kb > 0:   # spotlight on the volume panel
        c.set_source_rgba(*GOLD, 0.9 * kb); c.set_line_width(5)
        rr(c, VR[0] - 14, VR[1] - 30, VR[2] - VR[0] + 28, VR[3] - VR[1] + 44, 18); c.stroke()
        note(c, "THE ANSWER IS DOWN HERE", 540, 990, 540, VR[1] - 30, kb, GOLD)


def b1(x):
    c = x.c; r = x.gold_r
    pill(c, "WHAT IS A VOLUME BAR?", 540, 575, x.k(0, .1), GOLD, INK, 34, 18)
    kg = clamp(.5 + x.k(0, .1))
    # two bars, red and green, the myth gets crossed out
    for i, (col, lab) in enumerate(((DN, "SELLERS?"), (UP, "BUYERS?"))):
        bx = 330 + i * 420; hh = 260 * eout(kg)
        rr(c, bx - 60, 940 - hh, 120, hh, 10); c.set_source_rgba(*col, 0.9); c.fill()
        text(c, lab, bx, 990, 34, col, kg, "anton")
    kx = x.k(x.ws("not") + .02, .1)
    if kx > 0:
        e = eout(kx); c.set_source_rgba(*WHITE, 1); c.set_line_width(12)
        c.move_to(230, 680); c.line_to(230 + 620 * e, 680 + 330 * e); c.stroke()
    kt = x.k(x.ws("how"), .1)
    pill(c, "HEIGHT = HOW MUCH TRADING HAPPENED", 540, 1050, kt, GOLD, INK, 30, 16)
    kl = x.k(x.ws("Tall"), .1)
    if kl > 0:   # a crowd of small dots pours into a tall bar
        hh = 140 * eout(kl)
        rr(c, 470, 1265 - hh, 140, hh, 10); c.set_source_rgba(*BLUE, 0.9); c.fill()
        for i in range(14):
            ph = (x.T * 1.6 + i / 14) % 1
            px = 200 + 680 * (i / 13); py = 1110 - 20 * math.sin(i)
            c.arc(px + (540 - px) * ph, py + (1200 - py) * ph, 9, 0, 2 * math.pi); c.set_source_rgba(*WHITE, kl * (1 - ph)); c.fill()
        pill(c, "LOTS OF INTEREST", 820, 1210, kl, BLUE, INK, 26, 12)


def combo(x, n):
    c = x.c; data, tr, lab, verdict, col, kind = COMBOS[n]; vol = vols(tr, n + 3)
    badge(c, n + 1, 150, 575, x.k(0, .1))
    pill(c, lab, 590, 575, x.k(0.02, .1), GOLD, INK, 30, 14)
    chart(c, data, vol, clamp(0.4 + x.f * 1.4))
    trendline(c, vol, x.k(0.35, .2), WHITE)
    lvl = sum(vol[-4:]) / 4 if x.f > 0.3 else 0.55
    lvl = 0.55 + (lvl - 0.55) * x.k(0.3, .4)
    up = data[-1][3] > data[0][3]
    gx, gy = (820, 700) if not up else (240, 700)
    gauge(c, gx, gy, lvl, x.k(0.3, .12), col, "VOLUME FUEL")
    kv = x.k(0.55, .1)
    pill(c, verdict, 540, 955, kv, col, INK if col == UP else WHITE, 34, 16)


def b2(x): combo(x, 0)
def b3(x): combo(x, 1)
def b4(x): combo(x, 2)
def b5(x): combo(x, 3)


def b6(x):
    c = x.c; r = PR
    pill(c, "VOLUME WARNS, NEVER PROMISES", 540, 575, x.k(0, .1), DN, WHITE, 32, 16)
    data = series([(0, .8), (.7, .3), (1, .26)], 12, 61, .015)
    vol = vols(-1, 9)[:12]
    x0, y0, x1, y1 = r
    pts = candles(c, (x0, y0, x0 + (x1 - x0) * 0.72, y1), data, clamp(0.4 + x.f * 1.6))
    cw = (x1 - x0) * 0.72 / 12
    for i, v in enumerate(vol):
        if i >= len(pts): break
        hh = (VR[3] - VR[1]) * v; o, h, l, cl = data[i]
        rr(c, x0 + i * cw + cw * .18, VR[3] - hh, cw * .64, hh, 4); c.set_source_rgba(*(UP if cl >= o else DN), .7); c.fill()
    kl = x.k(x.ws("key"), .12)
    zone(c, r, 0.14, 0.24, GOLD, kl, "KEY LEVEL", 0.0, 1, x.T)
    kc = x.k(x.ws("confirms") - .05, .2)
    hero(c, r, x0 + (x1 - x0) * 0.84, 0.24, 0.5, 0.16, 0.46, kc, 90, glow=kc)
    note(c, "CONFIRMING CANDLE", 520, Y(r, 0.62), x0 + (x1 - x0) * 0.84 - 50, Y(r, 0.42), x.k(x.ws("confirms"), .1), UP)


def b7(x):
    c = x.c
    k = clamp(.5 + x.k(0, .1))
    cells = [("PRICE DOWN", "VOL DOWN", "CAN TURN", UP), ("PRICE DOWN", "VOL UP", "MORE DOWN", DN),
             ("PRICE UP", "VOL UP", "MORE UP", UP), ("PRICE UP", "VOL DOWN", "CAN TURN", DN)]
    for i, (a, b, v, col) in enumerate(cells):
        kk = clamp(k * 1.4 - i * 0.12)
        if kk <= 0: continue
        cx = 300 + (i % 2) * 480; cy = 640 + (i // 2) * 200
        c.save(); c.translate(cx, cy); s = eob(kk); c.scale(s, s)
        rr(c, -220, -80, 440, 165, 20); c.set_source_rgba(0.08, 0.09, 0.13, .96); c.fill_preserve(); c.set_source_rgba(*col, 1); c.set_line_width(4); c.stroke()
        text(c, f"{a} + {b}", 0, -26, 28, WHITE, 1, "bold")
        text(c, v, 0, 46, 54, col, 1, "anton")
        c.restore()
    save_box(c, x.k(x.ws("Save") - .02, .12), 1120)


EP = {
    "voice": {"en": "vol4_en"},
    "cap": CAP,
    "hook": {"en": ["GOLD IS FALLING", "WILL IT TURN? CHECK THE VOLUME"]},
    "foot": {"en": "Example chart, not live data. Education only, not financial advice."},
    "layout": ["gold"] * 8,
    "beats": [b0, b1, b2, b3, b4, b5, b6, b7],
    "music": "m02_lofi_focus.mp3",
    "gap": 0.3,
    "alive": True,
}

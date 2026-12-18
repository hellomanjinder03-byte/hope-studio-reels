"""DXY part 2: zones that confirm each other (remake of @thetraderboy_back DeTS95DTEnT, 19,918 shares / 36,295 likes,
812K views; owner sent 18 Dec). Same structure: promise, open both charts, negative correlation, gold at a supply zone,
check DXY at a demand zone, not there = wait, both at zones = sell (confirmation), flip for buys, save + share."""
import math
from split import series, candles, text, pill, rr, clamp, ease, eout, eob, arrow, GOLD, UP, DN, WHITE, MUTED, INK
from split_eps.kit import zone, save_box, Y

CAP = {"en": [
 "When these two charts agree, gold gets much clearer. Open gold and the DXY side by side.",
 "They usually move in opposite directions. That's called negative correlation.",
 "Gold climbs into a supply zone, where sellers stepped in before, so price is expected to fall.",
 "Now check the DXY. Is the dollar near a demand zone, where buyers stepped in before?",
 "Not there yet? Wait. Don't rush.",
 "Dollar in demand, gold reacting from supply? That's your sell. Both charts confirm it.",
 "For buys, flip it. Save this, and share it with a friend who trades gold."]}

G0 = series([(0, .25), (.5, .5), (1, .72)], 26, 41)
D0 = series([(0, .75), (.5, .5), (1, .28)], 26, 42)
G_UPDN = series([(0, .25), (.5, .72), (1, .3)], 30, 43)
D_DNUP = series([(0, .75), (.5, .28), (1, .7)], 30, 44)
G_CLIMB = series([(0, .2), (.6, .55), (1, .74)], 22, 45, .014)
D_FALL = series([(0, .82), (.6, .45), (1, .26)], 22, 46, .014)
D_HALF = series([(0, .82), (1, .45)], 14, 47, .014)
G_REJ = G_CLIMB + series([(0, .76), (.15, .8), (1, .45)], 10, 48, .014)
D_BNC = D_FALL + series([(0, .24), (.15, .2), (1, .55)], 10, 49, .014)
G_FLIP = series([(0, .8), (.6, .3), (.75, .24), (1, .6)], 30, 50)
D_FLIP = series([(0, .2), (.6, .7), (.75, .76), (1, .4)], 30, 51)


def b0(x):
    candles(x.c, x.gold_r, G0, clamp(0.4 + x.f)); candles(x.c, x.dxy_r, D0, clamp(0.4 + x.f))


def b1(x):
    c = x.c; r = clamp(0.25 + x.f)
    candles(c, x.dxy_r, D_DNUP, r); candles(c, x.gold_r, G_UPDN, r)
    pill(c, "NEGATIVE CORRELATION", 540, 575, x.k(x.ws("negative") - .02), GOLD, INK, 34, 18)
    up1 = x.f < 0.5; k = x.k(.05)
    gx, dx = x.icons
    arrow(c, gx, 1130, up1, k, .8); arrow(c, min(dx, 860), 1130, not up1, k, .8)


def b2(x):
    c = x.c
    zone(c, x.gold_r, 0.70, 0.82, DN, x.k(x.ws("supply") - .05, .15), "SUPPLY ZONE", 0.0, 1, x.T)
    candles(c, x.gold_r, G_CLIMB, clamp(0.3 + x.f))
    pill(c, "SELLERS WAITING", 540, 575, x.k(x.ws("sellers") - .02), DN, WHITE, 34, 18)
    pill(c, "PRICE EXPECTED TO FALL", 540, 660, x.k(x.ws("expected") - .02), (0.10, 0.12, 0.18), WHITE, 28, 14, False)


def b3(x):
    c = x.c
    zone(c, x.dxy_r, 0.16, 0.28, UP, x.k(x.ws("demand") - .05, .15), "DEMAND ZONE", 0.0, 1, x.T)
    candles(c, x.dxy_r, D_FALL, clamp(0.3 + x.f))
    pill(c, "BUYERS WAITING", 540, 575, x.k(x.ws("buyers") - .02), UP, INK, 34, 18)


def hourglass(c, x, y, k, T):
    if k <= 0: return
    s = eob(k); c.save(); c.translate(x, y); c.scale(s, s); c.rotate(math.pi * clamp((T % 2) - 1.5) * 2 if (T % 2) > 1.5 else 0)
    c.set_source_rgba(*GOLD, 1); c.set_line_width(6)
    c.move_to(-45, -70); c.line_to(45, -70); c.line_to(-45, 70); c.line_to(45, 70); c.close_path(); c.stroke()
    u = (T % 2) / 2
    c.move_to(-35 * (1 - u), -62 + 60 * u); c.line_to(35 * (1 - u), -62 + 60 * u); c.line_to(0, 0); c.close_path(); c.fill()
    c.move_to(-35 * u, 62 - 50 * u); c.line_to(35 * u, 62 - 50 * u); c.line_to(40, 62); c.line_to(-40, 62); c.close_path(); c.fill()
    c.restore()


def b4(x):
    c = x.c
    zone(c, x.gold_r, 0.70, 0.82, DN, 1, "SUPPLY", 0.0, 0, x.T); candles(c, x.gold_r, G_CLIMB, 1)
    zone(c, x.dxy_r, 0.16, 0.28, UP, 1, "DEMAND", 0.0, 0, x.T); candles(c, x.dxy_r, D_HALF, 1)
    gap = x.k(.1, .15)
    if gap > 0:
        x0, y0, x1, y1 = x.dxy_r; xx = x1 - 40
        c.set_source_rgba(*WHITE, .8 * gap); c.set_line_width(3); c.set_dash([8, 6])
        c.move_to(xx, Y(x.dxy_r, 0.45)); c.line_to(xx, Y(x.dxy_r, 0.28)); c.stroke(); c.set_dash([])
        text(c, "NOT THERE YET", (x0 + x1) / 2, Y(x.dxy_r, 0.36), 24, WHITE, gap, "bold")
    pill(c, "WAIT", 540, 575, x.k(x.ws("wait") - .02), GOLD, INK, 48, 22)
    hourglass(c, 540, 900, x.k(x.ws("wait")), x.T)


def b5(x):
    c = x.c; n0 = len(G_CLIMB) / len(G_REJ); r = n0 + (1 - n0) * clamp((x.f - .05) / .6)
    kz = 1
    zone(c, x.gold_r, 0.70, 0.82, DN, kz, "SUPPLY", 0.0, 1, x.T); candles(c, x.gold_r, G_REJ, r)
    zone(c, x.dxy_r, 0.16, 0.28, UP, kz, "DEMAND", 0.0, 1, x.T); candles(c, x.dxy_r, D_BNC, r)
    ks = x.k(x.ws("sell") - .02)
    pill(c, "SELL GOLD", x.icons[0], 660, ks, DN, WHITE, 30, 16)
    pill(c, "DOLLAR UP", min(x.icons[1], 860), 660, ks, UP, INK, 30, 16)
    pill(c, "BOTH CONFIRM", 540, 575, x.k(x.ws("confirm") - .02), GOLD, INK, 36, 18)


def b6(x):
    c = x.c; ks = x.k(x.ws("save") - .02); a = 1 - .6 * ks
    zone(c, x.gold_r, 0.18, 0.30, UP, x.k(0, .1) * a, "DEMAND", 0.0, 1, x.T); candles(c, x.gold_r, G_FLIP, clamp(0.4 + x.f * 1.2), a)
    zone(c, x.dxy_r, 0.70, 0.82, DN, x.k(0, .1) * a, "SUPPLY", 0.0, 1, x.T); candles(c, x.dxy_r, D_FLIP, clamp(0.4 + x.f * 1.2), a)
    pill(c, "FLIP IT FOR BUYS", 540, 575, x.k(.02) * (1 - ks), UP, INK, 36, 18)
    save_box(c, ks)


EP = {
    "voice": {"en": "dxy2_en"},
    "cap": CAP,
    "hook": {"en": ["GOLD SUPPLY + DXY DEMAND", "WHEN TWO CHARTS AGREE"]},
    "foot": {"en": "Usual relationship, not a guarantee. Example charts, not live data. Education only."},
    "layout": ["split", "split", "gold", "dxy", "split", "split", "split"],
    "beats": [b0, b1, b2, b3, b4, b5, b6],
    "music": "m02_lofi_focus.mp3",
    "alive": True,
}

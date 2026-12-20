"""Drawing kit for the XAU Hindi builds on split.py (own look: warm saffron and teal on the dark stage, no XAU/DXY
header; 20 Dec 2026). Notice cards, gavel, bank, money bars, checklist rows, a phone alert, a series badge."""
import math
import cairocffi as cairo
from split import text, pill, rr, clamp, ease, eout, eob, GOLD, UP, DN, WHITE, MUTED, INK

SAFF = (1.0, 0.56, 0.16)
TEAL = (0.16, 0.78, 0.74)
CARD = (0.08, 0.09, 0.13)
PAPER = (0.95, 0.92, 0.84)


def fmt(n):
    """Indian digit grouping: 100000 -> 1,00,000"""
    s = str(int(round(n))); neg = s.startswith("-"); s = s.lstrip("-")
    if len(s) > 3:
        head, tail = s[:-3], s[-3:]
        parts = []
        while len(head) > 2:
            parts.insert(0, head[-2:]); head = head[:-2]
        if head: parts.insert(0, head)
        s = ",".join(parts + [tail])
    return ("-" if neg else "") + s


def header(c, s, k, T, col=SAFF, y=470):
    """the scene title at the top of the stage, with a slow shimmer"""
    if k <= 0: return
    pill(c, s, 540, y, k, col, INK, 40, 22)
    for i in range(3):   # three small sparks drifting along the title
        sx = 540 + 280 * math.sin(T * 1.3 + i * 2.1); sy = y - 50 + 8 * math.sin(T * 2 + i)
        c.arc(sx, sy, 4, 0, 2 * math.pi); c.set_source_rgba(*col, 0.7 * k); c.fill()


def gavel(c, x, y, k, s=1.0, hit=0.0):
    """a judge's hammer; hit 0..1 swings it down onto the block"""
    if k <= 0: return
    a = -0.9 + 0.9 * eout(hit) if hit > 0 else -0.9 + 0.15 * math.sin(k * 3)
    c.save(); c.translate(x, y); c.scale(s * eob(k), s * eob(k))
    rr(c, -70, 40, 140, 26, 8); c.set_source_rgba(0.45, 0.28, 0.14, 1); c.fill()          # block
    c.save(); c.translate(60, 30); c.rotate(a)
    rr(c, -150, -9, 150, 18, 8); c.set_source_rgba(0.62, 0.40, 0.20, 1); c.fill()        # handle
    rr(c, -190, -38, 60, 76, 12); c.set_source_rgba(0.50, 0.31, 0.15, 1); c.fill()      # head
    c.restore()
    if hit > 0.6:
        for i in range(6):
            ang = i * math.pi / 3 + 0.3; r0 = 70 + 50 * (hit - 0.6) / 0.4
            c.set_source_rgba(*GOLD, 1.2 - hit); c.set_line_width(5)
            c.move_to(-40 + r0 * math.cos(ang) * .5, 40 + r0 * math.sin(ang) * .4)
            c.line_to(-40 + (r0 + 25) * math.cos(ang) * .5, 40 + (r0 + 25) * math.sin(ang) * .4); c.stroke()
    c.restore()


def bank(c, x, y, k, s=1.0, col=WHITE):
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(s * eob(k), s * eob(k))
    c.set_source_rgba(*col, 0.95)
    c.move_to(-90, -40); c.line_to(0, -95); c.line_to(90, -40); c.close_path(); c.fill()
    for i in range(4):
        c.rectangle(-70 + i * 42, -30, 22, 80); c.fill()
    c.rectangle(-95, 55, 190, 16); c.fill()
    c.restore()


def bar_gold(c, x, y, s, a=1.0):
    """a small gold ingot"""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-58, 22); c.line_to(58, 22); c.line_to(40, -10); c.line_to(-40, -10); c.close_path()
    g = cairo.LinearGradient(-58, -10, 58, 22); g.add_color_stop_rgba(0, 1.0, 0.86, 0.42, a); g.add_color_stop_rgba(.5, .95, .70, .18, a); g.add_color_stop_rgba(1, .70, .46, .08, a)
    c.set_source(g); c.fill()
    c.move_to(-40, -10); c.line_to(40, -10); c.line_to(32, -22); c.line_to(-32, -22); c.close_path(); c.set_source_rgba(1, .93, .62, a); c.fill()
    c.restore()


def money_bar(c, x, base, w, h, col, label, value, k, top_label=True):
    """a vertical bar with its rupee value on top and a name under it"""
    if k <= 0: return
    hh = h * eout(k)
    rr(c, x - w / 2, base - hh, w, hh, 14); c.set_source_rgba(*col, 0.95); c.fill()
    if top_label:
        text(c, "Rs " + fmt(value), x, base - hh - 22, 40, col, clamp(k * 2), "anton")
    text(c, label, x, base + 44, 28, WHITE, clamp(k * 2), "bold")


def row(c, i, s, sub, k, done, y0=760, step=130):
    """one checklist row: number badge, title, small line, a tick when done"""
    if k <= 0: return
    y = y0 + i * step; dx = 60 * (1 - eout(k))
    rr(c, 130 + dx, y - 50, 820, 104, 20); c.set_source_rgba(*CARD, 0.96 * k); c.fill_preserve()
    c.set_source_rgba(*(TEAL if done > 0 else (0.3, 0.3, 0.36)), k); c.set_line_width(3); c.stroke()
    c.arc(200 + dx, y + 2, 34, 0, 2 * math.pi); c.set_source_rgba(*(TEAL if done > 0 else SAFF), k); c.fill()
    if done > 0:
        c.set_source_rgba(*INK, 1); c.set_line_width(8)
        c.move_to(184 + dx, y + 2); c.line_to(196 + dx, y + 16 * eout(done)); c.line_to(218 + dx, y - 14 * eout(done)); c.stroke()
    else:
        text(c, str(i + 1), 200 + dx, y + 18, 44, INK, k, "anton")
    text(c, s, 258 + dx, y + (2 if sub else 14), 36, WHITE, k, "anton", "l", maxw=660)
    if sub:
        text(c, sub, 258 + dx, y + 36, 24, MUTED, k, "bold", "l", maxw=660)


def phone(c, x, y, k, T, title, sub, col=DN):
    """a phone with an alert banner that shakes"""
    if k <= 0: return
    sh = 6 * math.sin(T * 40) * clamp(1.5 - k * 1.2) if k < 1 else 3 * math.sin(T * 30)
    c.save(); c.translate(x + sh, y); c.scale(eob(k), eob(k))
    rr(c, -230, -130, 460, 260, 34); c.set_source_rgba(0.12, 0.05, 0.07, 0.97); c.fill_preserve()
    c.set_source_rgba(*col, 0.95); c.set_line_width(5); c.stroke()
    c.arc(-150, -10, 42, 0, 2 * math.pi); c.set_source_rgba(*col, 1); c.fill()
    text(c, "!", -150, 14, 60, WHITE, 1, "anton")
    text(c, title, -90, 10, 56, WHITE, 1, "anton", "l")
    text(c, sub, 0, 92, 24, MUTED, 1, "bold")
    c.restore()


def notice(c, x, y, k, name, sub, hit=0.0):
    """a newspaper auction notice card"""
    if k <= 0: return
    dy = 80 * (1 - eout(k))
    c.save(); c.translate(x, y + dy); c.rotate(-0.02)
    rr(c, -380, -62, 760, 124, 12); c.set_source_rgba(*PAPER, k); c.fill()
    text(c, "GOLD AUCTION NOTICE", -350, -28, 20, (0.45, 0.4, 0.3), k, "bold", "l")
    text(c, name, -350, 22, 50, INK, k, "anton", "l")
    text(c, sub, -350, 50, 20, DN, k, "bold", "l")
    c.restore()
    gavel(c, x + 300, y + dy - 30, k, 0.55, hit)


def save_end(c, k, y=820, line=None, kl=0.0):
    from split_eps.kit import save_box
    save_box(c, k, y)
    if line: pill(c, line, 540, y + 170, kl, SAFF, INK, 32, 16)

"""Explainer lesson style (owner approved 15 Dec 2026, inspired by premium explainer reels, our own design).

Dark dramatic hook, then clean light "paper" scenes. No bottom captions: the spoken words appear at the top as a
kinetic line (words turn from grey to ink as they are spoken) above a big headline with one accent word.
Objects explain the idea: gold bar, coins, cards that slide in with counting numbers and dashed arrows, a chart
card with a measure box, an equation, a series bar, a rules card that lights up step by step.

Spec: {"format": "explain", "lang": "en", "path": [...optional candles...], "part": [1, 5],
       "beats": [{"vo", "cap", "theme": "dark"|"light", "head": "WHY DID I LOSE *$200*?",
                  "show": [component, ...], "hold"}],
       "foot": "Most brokers: 1 lot = 100 oz. Check yours."}
Components (dicts with "type"):
  big      {"text": "-$200", "col": "red"|"green"|"gold"|"ink", "count": true, "sub": "..."}
  goldbar  {"label": "XAUUSD", "badge": "1 LOT = 100 OZ"}
  coins    {"n": 10, "label": "..."}
  cards    {"rows": [["0.10 LOT", "$10"], ...], "left_icon": "up"|"down"|none, "title": "..."}
  chart    {"draw": name|index, "measure": {"from": name, "to": name, "text": "-$20.00", "col": "red"}}
  equation {"parts": ["$20 MOVE", "x $10", "= $200"], "col": "red"}
  series   {"part": 1, "of": 5, "label": "GOLD BASICS"}
  rules    {"title": "...", "items": [...]}
  save     {"text": "SAVE THIS", "sub": "Send it to a friend who trades too big"}
  aman     {"x": 870, "y": 1400, "s": 0.3, "pose": "idle"|"point"|"shrug"|"cheer"|"think"|"scratch", "expr": "happy"|"confused"|"worried"|"shocked"|"excited"|"proud"}
"""
import json, math
import cairocffi as cairo
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import goldreel as G
import story as S

W, H, FPS = G.W, G.H, G.FPS
PAPER = (244, 241, 234)
GRID = (232, 228, 219)
INK = (22, 22, 28)
GREY = (176, 174, 178)
RED = (226, 54, 72)
GREEN = (22, 170, 96)
BLUE = (37, 99, 235)
GOLD = (214, 160, 40)
WHITE = (255, 255, 255)
COLS = {"red": RED, "green": GREEN, "gold": GOLD, "ink": INK, "blue": BLUE}


DY = 170          # content block sits lower, right under the headline (owner: text was too high)
TOP_Y, HEAD_Y = 470, 640


def word_time(bt, key):
    """Beat-local time when a word containing `key` is spoken (case-insensitive), else None."""
    k = key.lower()
    for w, t in bt.get("_wt", []):
        if k in w:
            return t
    return None


def ease(x):
    return G.ease(max(0.0, min(1.0, x)))


def eob(x):
    return G.ease_out_back(max(0.0, min(1.0, x)))


def F(kind, size):
    return G.font(kind, size)


# ------------------------------------------------------------------ backgrounds
def bg_dark(ctx, t):
    ctx.set_source_rgb(0.02, 0.02, 0.03); ctx.paint()
    # the warm glow breathes and drifts, and dust floats up, so dark beats never sit still (16 Dec motion check)
    S.glow(ctx, 540 + 120 * math.sin(t * 0.5), 1500 - 80 * math.sin(t * 0.37), 700 + 60 * math.sin(t * 0.9), (190, 120, 40), 0.30)
    S.glow(ctx, 540 - 140 * math.sin(t * 0.43), 700, 500, (60, 50, 90), 0.12)
    for i in range(36):
        sp = 25 + (i * 37) % 50
        y = H - ((t * sp + i * 173) % (H + 80))
        x = (i * 211) % W + 26 * math.sin(t * 0.7 + i)
        ctx.arc(x, y, 2.2 + (i % 4), 0, 2 * math.pi)
        ctx.set_source_rgba(1.0, 0.78, 0.45, 0.20 + 0.18 * math.sin(t * 1.7 + i)); ctx.fill()


def bg_light(ctx, t):
    ctx.set_source_rgb(*[v / 255 for v in PAPER]); ctx.paint()
    ctx.set_source_rgb(*[v / 255 for v in GRID]); ctx.set_line_width(2)
    for x in range(0, W, 54):
        ctx.move_to(x, 0); ctx.line_to(x, H)
    for y in range(0, H, 54):
        ctx.move_to(0, y); ctx.line_to(W, y)
    ctx.stroke()
    S.glow(ctx, 540, 900, 700, (255, 255, 255), 0.55)


# ------------------------------------------------------------------ small drawing helpers (cairo)
def rr(ctx, x, y, w, h, r):
    S._rr(ctx, x, y, w, h, r)


def card(ctx, x, y, w, h, r=26, fill=WHITE, a=1.0):
    for k, al in ((14, 0.05), (8, 0.06), (3, 0.07)):
        rr(ctx, x, y + k, w, h, r); ctx.set_source_rgba(0, 0, 0, al * a); ctx.fill()
    rr(ctx, x, y, w, h, r); ctx.set_source_rgba(fill[0] / 255, fill[1] / 255, fill[2] / 255, a); ctx.fill()
    rr(ctx, x, y, w, h, r); ctx.set_source_rgba(0, 0, 0, 0.06 * a); ctx.set_line_width(2); ctx.stroke()


def gold_bar(ctx, cx, cy, s, t, a=1.0):
    """Isometric gold bar with a moving shine."""
    ctx.save(); ctx.translate(cx, cy + math.sin(t * 2) * 6); ctx.scale(s, s)
    # shadow
    ctx.save(); ctx.translate(0, 110); ctx.scale(1, 0.22); ctx.arc(0, 0, 200, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(0, 0, 0, 0.18 * a); ctx.fill()
    top = [(-150, -40), (60, -95), (190, -45), (-20, 10)]
    front = [(-150, -40), (-20, 10), (-20, 100), (-170, 45)]
    side = [(-20, 10), (190, -45), (205, 40), (-20, 100)]
    def poly(pts, c0, c1):
        ctx.move_to(*pts[0])
        for p in pts[1:]:
            ctx.line_to(*p)
        ctx.close_path()
        g = cairo.LinearGradient(pts[0][0], pts[0][1], pts[2][0], pts[2][1])
        g.add_color_stop_rgba(0, *[v / 255 for v in c0], a); g.add_color_stop_rgba(1, *[v / 255 for v in c1], a)
        ctx.set_source(g); ctx.fill_preserve()
        ctx.set_source_rgba(0.55, 0.36, 0.05, 0.6 * a); ctx.set_line_width(2.5); ctx.stroke()
    poly(front, (236, 178, 46), (196, 132, 20))
    poly(side, (214, 150, 30), (168, 108, 14))
    poly(top, (255, 226, 120), (238, 184, 60))
    # engraved plate on top
    ctx.move_to(-70, -40); ctx.line_to(55, -72); ctx.line_to(110, -46); ctx.line_to(-12, -14); ctx.close_path()
    ctx.set_source_rgba(0.75, 0.52, 0.12, 0.35 * a); ctx.fill()
    # shine sweep
    ph = (t * 0.6) % 2.2
    if ph < 1:
        ctx.save()
        ctx.move_to(*top[0])
        for p in top[1:]:
            ctx.line_to(*p)
        ctx.close_path(); ctx.clip()
        x0 = -200 + ph * 420
        ctx.move_to(x0, -120); ctx.line_to(x0 + 40, -120); ctx.line_to(x0 - 20, 40); ctx.line_to(x0 - 60, 40); ctx.close_path()
        ctx.set_source_rgba(1, 1, 1, 0.55 * a); ctx.fill()
        ctx.restore()
    ctx.restore()


def coin(ctx, cx, cy, r, a=1.0, flip=1.0):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(max(0.08, abs(flip)), 1)
    ctx.arc(0, 6, r, 0, 2 * math.pi); ctx.set_source_rgba(0, 0, 0, 0.18 * a); ctx.fill()
    g = cairo.RadialGradient(-r * 0.3, -r * 0.3, r * 0.1, 0, 0, r)
    g.add_color_stop_rgba(0, 1, 1, 1, a); g.add_color_stop_rgba(1, 0.82, 0.82, 0.84, a)
    ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_source(g); ctx.fill()
    ctx.arc(0, 0, r * 0.78, 0, 2 * math.pi); ctx.set_source_rgba(0.6, 0.6, 0.64, 0.5 * a); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()


def strait(ctx, e, c, t):
    """Schematic Strait of Hormuz: Iran above, Arabian side below, ships flowing from the Gulf (left) to the sea (right).
    c: {"fire": n ships on fire, "labels": [top, bottom, left, right]}"""
    a = min(1, e / 0.3)
    card(ctx, 60, 620, 960, 600, a=a)
    ctx.save(); rr(ctx, 60, 620, 960, 600, 26); ctx.clip()
    ctx.rectangle(60, 620, 960, 600); ctx.set_source_rgba(0.80, 0.89, 0.97, a); ctx.fill()
    land = (0.93, 0.89, 0.80, a)
    # north shore (Iran)
    ctx.move_to(60, 620); ctx.line_to(1020, 620); ctx.line_to(1020, 760)
    ctx.curve_to(860, 780, 720, 800, 600, 860); ctx.curve_to(520, 900, 420, 820, 300, 800)
    ctx.curve_to(200, 780, 120, 800, 60, 790); ctx.close_path(); ctx.set_source_rgba(*land); ctx.fill()
    # south shore (Musandam peninsula pointing up into the strait)
    ctx.move_to(60, 1220); ctx.line_to(60, 1060); ctx.curve_to(240, 1040, 420, 1060, 520, 1010)
    ctx.curve_to(560, 990, 580, 950, 610, 945); ctx.curve_to(650, 960, 660, 1020, 700, 1060)
    ctx.curve_to(800, 1110, 900, 1080, 1020, 1100); ctx.line_to(1020, 1220); ctx.close_path()
    ctx.set_source_rgba(*land); ctx.fill()
    # shipping lane
    ctx.set_source_rgba(0.2, 0.4, 0.8, 0.35 * a); ctx.set_line_width(4); ctx.set_dash([14, 12])
    ctx.move_to(80, 930); ctx.curve_to(400, 930, 520, 900, 600, 905); ctx.curve_to(700, 910, 820, 960, 1000, 960); ctx.stroke(); ctx.set_dash([])
    # ships
    n = 7; fire = c.get("fire", 0)
    for i in range(n):
        u = ((t * 0.06) + i / n) % 1.0
        if u < 0.5:
            x = 80 + u / 0.5 * 520; y = 930 - 30 * math.sin(u / 0.5 * math.pi / 2)
        else:
            x = 600 + (u - 0.5) / 0.5 * 400; y = 905 + 55 * ((u - 0.5) / 0.5)
        burning = i < fire and e > 1.0
        ctx.save(); ctx.translate(x, y)
        rr(ctx, -26, -9, 52, 18, 6); ctx.set_source_rgba(*((0.25, 0.25, 0.3) if not burning else (0.35, 0.2, 0.15)), a); ctx.fill()
        if burning:
            fl = 0.7 + 0.3 * math.sin(t * 12 + i)
            for k, (r_, col) in enumerate(((22 * fl, (1, 0.55, 0.1)), (13 * fl, (1, 0.85, 0.3)))):
                ctx.arc(0, -16 - k * 4, r_, 0, 2 * math.pi); ctx.set_source_rgba(*col, 0.85 * a); ctx.fill()
        ctx.restore()
    ctx.restore()


def dashed_arrow(ctx, x0, y0, x1, y1, prog, col=BLUE):
    if prog <= 0:
        return
    xm, ym = (x0 + x1) / 2, min(y0, y1) - 26
    n = 40
    pts = []
    for i in range(int(n * prog) + 1):
        u = i / n
        pts.append(((1 - u) ** 2 * x0 + 2 * (1 - u) * u * xm + u * u * x1, (1 - u) ** 2 * y0 + 2 * (1 - u) * u * ym + u * u * y1))
    ctx.set_source_rgb(*[v / 255 for v in col]); ctx.set_line_width(4); ctx.set_dash([10, 9])
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.stroke(); ctx.set_dash([])
    if prog >= 0.98:
        ax, ay = pts[-1]; bx, by = pts[-3]
        ang = math.atan2(ay - by, ax - bx)
        for da in (2.5, -2.5):
            ctx.move_to(ax, ay); ctx.line_to(ax + 18 * math.cos(ang + da), ay + 18 * math.sin(ang + da))
        ctx.set_line_width(4); ctx.stroke()


def tri(ctx, x, y, up, s=16):
    if up:
        ctx.move_to(x, y - s); ctx.line_to(x + s, y + s * 0.7); ctx.line_to(x - s, y + s * 0.7)
        ctx.set_source_rgb(*[v / 255 for v in GREEN])
    else:
        ctx.move_to(x, y + s); ctx.line_to(x + s, y - s * 0.7); ctx.line_to(x - s, y - s * 0.7)
        ctx.set_source_rgb(*[v / 255 for v in RED])
    ctx.close_path(); ctx.fill()


# ------------------------------------------------------------------ text helpers (PIL)
def txt(im, s, size, cx, cy, col, kind="black", alpha=1.0, anchor="mm", track=0):
    d = ImageDraw.Draw(im)
    f = F(kind, size)
    if alpha >= 0.999:
        d.text((cx, cy), s, font=f, fill=col + (255,), anchor=anchor)
        return
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(lay).text((cx, cy), s, font=f, fill=col + (int(255 * alpha),), anchor=anchor)
    im.alpha_composite(lay)


def rich_line(im, s, size, cx, cy, base, accent, kind="black", alpha=1.0):
    """'WHY DID I LOSE *$200*?' -> starred part in accent colour, centred."""
    parts, acc = [], False
    for chunk in s.split("*"):
        if chunk:
            parts.append((chunk, accent if acc else base))
        acc = not acc
    f = F(kind, size); d = ImageDraw.Draw(im)
    tw = sum(d.textlength(p, font=f) for p, _ in parts)
    while tw > 900 and size > 50:
        size -= 4; f = F(kind, size); tw = sum(d.textlength(p, font=f) for p, _ in parts)
    x = cx - tw / 2
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    for p, c in parts:
        dl.text((x, cy), p, font=f, fill=c + (int(255 * alpha),), anchor="lm"); x += d.textlength(p, font=f)
    im.alpha_composite(lay)


def wrap(words, f, maxw):
    d = ImageDraw.Draw(Image.new("RGBA", (4, 4)))
    lines, cur = [], []
    for w in words:
        if cur and d.textlength(" ".join(cur + [w]), font=f) > maxw:
            lines.append(cur); cur = [w]
        else:
            cur.append(w)
    if cur:
        lines.append(cur)
    return lines


# ------------------------------------------------------------------ components
class Ctx:
    pass


def comp_big(cx, im, c, lt, D, st, theme):
    a = eob(lt / 0.45)
    col = COLS.get(c.get("col", "red"), RED)
    s = c["text"]
    if c.get("count"):
        num = "".join(ch for ch in s if ch.isdigit() or ch == ".")
        try:
            v = float(num) * ease(lt / 0.9)
            s = s.replace(num, f"{v:,.0f}" if "." not in num else f"{v:,.2f}")
        except ValueError:
            pass
    lay = Image.new("RGBA", (W, 420), (0, 0, 0, 0))
    ImageDraw.Draw(lay).text((W / 2, 210), s, font=F("black", 230), fill=col + (255,), anchor="mm")
    if theme == "dark":
        glow = lay.filter(ImageFilter.GaussianBlur(26))
        lay = Image.alpha_composite(glow, lay)
    G.paste_center(im, lay, W / 2, 900, scale=0.6 + 0.4 * a, alpha=min(1, lt / 0.25))
    if c.get("sub"):
        txt(im, c["sub"], 44, 540, 1100, (230, 230, 232) if theme == "dark" else INK, "bold", alpha=ease((lt - 0.5) / 0.4))


def comp_goldbar(fr, im_after, c, lt, D, st, theme):
    pass


def draw_components(fr, beat, lt, D, prev_keys, theme):
    """Cairo pass then PIL pass. Returns PIL image."""
    ctx = fr.ctx
    shows = beat.get("show", [])
    # appear time per component: spread across the first 60% of the beat unless "at" is given
    times = []
    for i, c in enumerate(shows):
        key = json.dumps(c, sort_keys=True)
        wt = word_time(beat, c["on"]) if isinstance(c.get("on"), str) else None
        if key in prev_keys:
            times.append(-10.0)  # already on screen in the previous beat: no entrance
        elif c.get("full"):
            times.append(0.0)
        elif wt is not None:
            times.append(max(0.0, wt - 0.1))
        else:
            times.append(c.get("at", 0.15 + i * min(0.8, D * 0.5 / max(1, len(shows)))))
    # ---- cairo layer (content block shifted down by DY)
    ctx.save(); ctx.translate(0, DY)
    maps = {}
    for c, t0 in zip(shows, times):
        e = lt - t0
        if e < 0:
            continue
        ty = c["type"]
        if ty == "aman":
            # Aman reacts in a corner: {"type": "aman", "x": 870, "y": 1400, "s": 0.3, "pose": "idle", "expr": "happy"}
            k = eob(min(1, e / 0.45)) if e < 0.45 else 1.0
            S.aman(ctx, c.get("x", 870), c.get("y", 1400) + (1 - k) * 25, c.get("s", 0.3), c.get("pose", "idle"),
                   c.get("expr", "happy"), lt, blink_seed=0.9)
        elif ty == "goldbar":
            k = eob(e / 0.5)
            gold_bar(ctx, 540, 820 + (1 - k) * 160, 1.15 * (0.7 + 0.3 * k), lt, a=min(1, e / 0.25))
        elif ty == "coins":
            n = c.get("n", 10)
            for i in range(n):
                ei = e - i * 0.07
                if ei < 0:
                    continue
                r_, cc = divmod(i, 5)
                coin(ctx, 260 + cc * 140, 760 + r_ * 160 - (1 - eob(ei / 0.35)) * 60, 56, a=min(1, ei / 0.2), flip=math.cos(min(1, ei / 0.35) * math.pi * 2))
        elif ty == "cards":
            rows = c["rows"]
            y0 = 640 if not c.get("title") else 720
            for i, row in enumerate(rows):
                ei = e - i * 0.55
                if ei < 0:
                    continue
                k = eob(ei / 0.4)
                yy = y0 + i * 170
                card(ctx, 50 - (1 - k) * 300, yy, 385, 130, a=min(1, ei / 0.2))  # right edge kept clear of Instagram's buttons (owner, 16 Dec)
                if ei > 0.35:
                    dashed_arrow(ctx, 450, yy + 65, 555, yy + 65, ease((ei - 0.35) / 0.35))
                if ei > 0.6:
                    k2 = eob((ei - 0.6) / 0.35)
                    card(ctx, 565 + (1 - k2) * 80, yy, 365, 130, a=min(1, (ei - 0.6) / 0.2))
                icon = (rows[i][2] if len(rows[i]) > 2 else c.get("left_icon"))
                if icon and ei > 0.1:
                    tri(ctx, 50 - (1 - k) * 300 + 58, yy + 66, icon == "up")
        elif ty == "chart":
            card(ctx, 60, 600, 960, 640, a=min(1, e / 0.25))
        elif ty == "equation":
            card(ctx, 90, 640, 900, 120 + len(c["parts"]) * 150, a=min(1, e / 0.25))
        elif ty == "series":
            card(ctx, 90, 700, 900, 360, a=min(1, e / 0.25))
        elif ty == "strait":
            strait(ctx, e, c, lt)
        elif ty == "map":
            import worldmap as WM
            stt = []
            for j, st_ in enumerate(c.get("steps", [])):
                w_ = word_time(beat, st_["on"]) if st_.get("on") else None
                stt.append((w_ - t0 - 0.05) if w_ is not None else st_.get("at", 0.4 + j * 0.8))
            if c.get("full"):
                maps[id(c)] = (WM.draw_map(ctx, c, max(e, 0.0), stt, (0, -DY, W, H - DY), lt), stt)
            elif c.get("tall"):   # World Decoded detail maps: a bigger stage for the props (17 Dec 2026)
                card(ctx, 36, 560, 1008, 760, a=min(1, e / 0.25))
                maps[id(c)] = (WM.draw_map(ctx, c, e, stt, (36, 560, 1044, 1320), lt), stt)
            else:
                card(ctx, 60, 600, 960, 640, a=min(1, e / 0.25))
                maps[id(c)] = (WM.draw_map(ctx, c, e, stt, (60, 600, 1020, 1240), lt), stt)
        elif ty == "rules":
            pass
        elif ty == "save":
            card(ctx, 190, 760, 700, 300, r=40, a=min(1, e / 0.25))
    ctx.restore()
    base = fr.pil()
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))   # content layer, pasted DY lower at the end
    # ---- PIL layer (text, numbers, chart)
    for c, t0 in zip(shows, times):
        e = lt - t0
        if e < 0:
            continue
        ty = c["type"]
        if ty == "big":
            comp_big(None, im, c, e, D, None, theme)
        elif ty == "goldbar":
            k = eob(e / 0.5)
            if c.get("label"):
                lab = Image.new("RGBA", (300, 96), (0, 0, 0, 0)); d = ImageDraw.Draw(lab)
                d.rounded_rectangle([0, 0, 299, 95], radius=22, fill=WHITE + (255,), outline=(220, 214, 200, 255), width=3)
                d.text((150, 48), c["label"], font=F("anton", 56), fill=GOLD + (255,), anchor="mm")
                G.paste_center(im, lab, 540, 1010 + (1 - k) * 160, alpha=min(1, e / 0.3))
            if c.get("badge") and e > 0.6:
                b = S.pill_img(c["badge"], WHITE, INK, 44, 30)
                G.paste_center(im, b, 540, 1140, scale=eob((e - 0.6) / 0.35))
        elif ty == "coins":
            n = c.get("n", 10)
            for i in range(n):
                ei = e - i * 0.07
                if ei < 0.2:
                    continue
                r_, cc = divmod(i, 5)
                txt(im, c.get("sym", "¢"), 52, 260 + cc * 140, 760 + r_ * 160, (120, 120, 128), "black", alpha=min(1, (ei - 0.2) / 0.2))
            if c.get("label") and e > n * 0.07 + 0.3:
                G.paste_center(im, S.pill_img(c["label"], WHITE, INK, 44, 30), 540, 1110, scale=eob((e - n * 0.07 - 0.3) / 0.35))
        elif ty == "cards":
            rows = c["rows"]
            y0 = 640 if not c.get("title") else 720
            if c.get("title"):
                txt(im, c["title"], 34, 540, 660, (120, 118, 124), "bold", alpha=min(1, e / 0.3), track=0)
            for i, row in enumerate(rows):
                l, r = row[0], row[1]
                ei = e - i * 0.55
                if ei < 0:
                    continue
                k = eob(ei / 0.4)
                yy = y0 + i * 170
                lx = 50 - (1 - k) * 300
                off = 50 if (len(row) > 2 or c.get("left_icon")) else 0
                fs = 54
                while fs > 30 and ImageDraw.Draw(im).textlength(l, font=F("black", fs)) > 385 - 56 - off:
                    fs -= 2
                txt(im, l, fs, lx + 32 + off, yy + 66, INK, "black", alpha=min(1, ei / 0.2), anchor="lm")
                if ei > 0.6:
                    s = r
                    num = "".join(ch for ch in r if ch.isdigit() or ch == ".")
                    if num and ei < 1.3:
                        try:
                            v = float(num) * ease((ei - 0.6) / 0.6)
                            s = r.replace(num, (f"{v:,.2f}" if "." in num else f"{v:,.0f}"))
                        except ValueError:
                            pass
                    k2 = eob((ei - 0.6) / 0.35)
                    fs2 = 58  # shrink long values so they never run into the dashed arrow
                    while fs2 > 26 and ImageDraw.Draw(im).textlength(r, font=F("black", fs2)) > 300:
                        fs2 -= 2
                    txt(im, s, fs2, 565 + (1 - k2) * 80 + 335, yy + 66, (RED if r.startswith("-") else GREEN if r.startswith("+") else BLUE), "black", alpha=min(1, (ei - 0.6) / 0.2), anchor="rm")
        elif ty == "chart":
            st = beat["_chart"]
            ch, meta, candles = st["chart"], st["meta"], st["candles"]
            d = ImageDraw.Draw(im)
            txt(im, "XAUUSD  ·  15 MIN", 26, 100, 640, (130, 128, 134), "bold", anchor="lm")
            for g in range(4):
                yy = ch.y0 + (ch.y1 - ch.y0) * g / 3
                d.line([(ch.x0, yy), (ch.x1, yy)], fill=(238, 236, 232, 255), width=2)
            dr = c.get("draw")
            k1 = (meta[dr] + 1) if isinstance(dr, str) else (dr or len(candles))
            k0 = beat.get("_k0", 0)
            k = k0 + (k1 - k0) * ease(e / max(0.4, D * 0.5))
            ch.draw(d, k, grid=False)
            # levels: a solid labelled line at a price ({"at": 103.0, "label": "CEILING", "col": "red"})
            for li, lv in enumerate(c.get("levels", [])):
                el = e - 0.2 - li * 0.3
                if el < 0:
                    continue
                pr = meta[lv["at"]] if isinstance(lv["at"], str) else float(lv["at"])
                ly = ch.y(pr)
                col = COLS.get(lv.get("col", "red"), RED)
                pl = ease(el / 0.5)
                dl_ = ImageDraw.Draw(im)
                dl_.line([(ch.x0, ly), (ch.x0 + (ch.x1 - ch.x0) * pl, ly)], fill=col + (235,), width=6)
                if lv.get("label") and el > 0.3:
                    lx_ = ch.x0 + (ch.x1 - ch.x0) * lv["x"] if "x" in lv else ch.x0 + 150
                    ly_ = ly - 46 if ly - 46 > ch.y0 + 70 else ly + 46  # keep clear of the chart header
                    G.paste_center(im, S.pill_img(lv["label"], WHITE, col, 32, 22), lx_, ly_, scale=eob((el - 0.3) / 0.3))
            mk = c.get("mark")
            if mk and e > 0.6:
                i_ = meta[mk["at"]]
                cx_, cy_ = ch.x(i_), ch.y(candles[i_][2] if mk.get("low", True) else candles[i_][1])
                col = COLS.get(mk.get("col", "green"), GREEN)
                r_ = 34 + 6 * math.sin((e - 0.6) * 6)
                dm = ImageDraw.Draw(im)
                dm.ellipse([cx_ - r_, cy_ - r_, cx_ + r_, cy_ + r_], outline=col + (255,), width=6)
                if mk.get("label"):
                    # owner, 16 Dec: a label must NEVER cover the candle it points at. Put it in empty chart space
                    # (no candle under it) and draw an arrow to the circle.
                    pill = S.pill_img(mk["label"], WHITE, col, 32, 22)
                    pw, ph = pill.size
                    nvis = min(len(candles), int(k) + 1)
                    def _clear(bx, by):
                        x0_, x1_, y0_, y1_ = bx - pw / 2 - 12, bx + pw / 2 + 12, by - ph / 2 - 12, by + ph / 2 + 12
                        if x0_ < ch.x0 or x1_ > ch.x1 or y0_ < ch.y0 + 40 or y1_ > ch.y1:
                            return False
                        if abs(bx - cx_) < r_ + pw / 2 and abs(by - cy_) < r_ + ph / 2:
                            return False
                        for j_ in range(nvis):
                            xj = ch.x(j_)
                            if x0_ - 10 < xj < x1_ + 10 and not (ch.y(candles[j_][2]) < y0_ or ch.y(candles[j_][1]) > y1_):
                                return False
                        return True
                    best, bd = None, 1e18
                    for by in range(int(ch.y0 + 40 + ph / 2 + 12), int(ch.y1 - ph / 2 - 12), 16):
                        for bx in range(int(ch.x0 + pw / 2 + 12), int(ch.x1 - pw / 2 - 12), 16):
                            dd_ = (bx - cx_) ** 2 + (by - cy_) ** 2
                            if dd_ < bd and dd_ > (r_ + 40) ** 2 and _clear(bx, by):
                                best, bd = (bx, by), dd_
                    if best is None:
                        best = (min(ch.x1 - pw / 2 - 10, max(ch.x0 + pw / 2 + 10, cx_ - 220)), ch.y1 - ph / 2 - 14)
                    bx, by = best
                    sc_ = eob((e - 0.6) / 0.3)
                    if sc_ > 0.3:
                        ex = min(max(cx_, bx - pw / 2), bx + pw / 2); ey = min(max(cy_, by - ph / 2), by + ph / 2)
                        L_ = max(1.0, math.hypot(cx_ - ex, cy_ - ey))
                        dm.line([(ex, ey), (cx_ - (cx_ - ex) / L_ * r_, cy_ - (cy_ - ey) / L_ * r_)], fill=col + (255,), width=5)
                    G.paste_center(im, pill, bx, by, scale=sc_)
            # order pools: glowing dots stacked just above a high or below a low ("these are the stop losses")
            for pi, pool in enumerate(c.get("pools", [])):
                ep = e - 0.4 - pi * 0.6
                if ep < 0:
                    continue
                py = ch.y(meta[pool["at"]] if isinstance(pool["at"], str) else float(pool["at"]))
                up = pool.get("side", "below") == "above"
                col = GREEN if up else RED
                n = int(18 * ease(ep / 0.9))
                lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
                import random as _r
                rg = _r.Random(pi * 13 + 5)
                for j in range(n):
                    x = ch.x0 + 40 + rg.random() * (ch.x1 - ch.x0 - 80)
                    y = py + (-1 if up else 1) * (18 + rg.random() * 46)
                    dl.ellipse([x - 9, y - 9, x + 9, y + 9], fill=col + (170,))
                glowl = lay.filter(ImageFilter.GaussianBlur(7)); im.alpha_composite(glowl); im.alpha_composite(lay)
                dd = ImageDraw.Draw(im)
                xx = ch.x0
                while xx < ch.x1:
                    dd.line([(xx, py), (min(xx + 18, ch.x1), py)], fill=col + (255,), width=3); xx += 30
                if pool.get("label") and ep > 0.5:
                    G.paste_center(im, S.pill_img(pool["label"], WHITE, col, 30, 20), ch.x1 - 170, py + (-1 if up else 1) * 96, scale=eob((ep - 0.5) / 0.3))
            m = c.get("measure")
            if m and e > D * 0.35:
                em = e - D * 0.35
                i0, i1 = meta[m["from"]], meta[m["to"]]
                xa, xb = ch.x(i0), ch.x(i1)
                ya, yb = ch.y(candles[i0][3]), ch.y(candles[i1][3])
                p = ease(em / 0.9)
                ybp = ya + (yb - ya) * p; xbp = xa + (xb - xa) * p
                col = COLS.get(m.get("col", "red"), RED)
                lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
                dl.rectangle([min(xa, xbp), min(ya, ybp), max(xa, xbp), max(ya, ybp)], fill=col + (46,), outline=col + (220,), width=3)
                im.alpha_composite(lay)
                txtv = m["text"]
                num = "".join(ch_ for ch_ in txtv if ch_.isdigit() or ch_ == ".")
                if num:
                    v = float(num) * p
                    txtv = txtv.replace(num, f"{v:,.2f}" if "." in num else f"{v:,.0f}")
                G.paste_center(im, S.pill_img(txtv, WHITE, col, 40, 26), (xa + xbp) / 2, min(ya, ybp) - 50)
        elif ty == "equation":
            parts = c["parts"]
            col = COLS.get(c.get("col", "red"), RED)
            ons = c.get("on_each") or []
            for i, p in enumerate(parts):
                wt_ = word_time(beat, ons[i]) if i < len(ons) else None
                ei = (lt - wt_ + 0.05) if wt_ is not None else (e - 0.2 - i * 0.7)
                if ei < 0:
                    continue
                last = i == len(parts) - 1
                k = eob(ei / 0.35)
                ti = G.text_img([(p, col if last else INK)], F("black", 92 if last else 72), shadow=False)
                fit = min(1.0, 860 / max(1, ti.width))
                G.paste_center(im, ti, 540, 760 + i * 150, scale=(0.6 + 0.4 * k) * fit, alpha=min(1, ei / 0.2))
        elif ty == "series":
            n, of = c.get("part", 1), c.get("of", 5)
            d = ImageDraw.Draw(im)
            txt(im, c.get("label", "GOLD BASICS"), 34, 540, 770, (120, 118, 124), "bold", alpha=min(1, e / 0.3))
            x0, x1, y = 170, 910, 900
            d.line([(x0, y), (x1, y)], fill=(225, 222, 216, 255), width=8)
            prog = (n - 1 + ease(e / 1.0)) / (of - 1) if of > 1 else 1
            d.line([(x0, y), (x0 + (x1 - x0) * min(1, prog), y)], fill=BLUE + (255,), width=8)
            for i in range(of):
                x = x0 + (x1 - x0) * i / (of - 1)
                on = i < n
                rr_ = 26 if i == n - 1 else 16
                d.ellipse([x - rr_, y - rr_, x + rr_, y + rr_], fill=(BLUE if on else (225, 222, 216)) + (255,), outline=WHITE + (255,), width=5)
                txt(im, f"PART {i + 1}", 24, x, y + 58, INK if i == n - 1 else (150, 148, 152), "bold")
            if e > 0.8:
                G.paste_center(im, S.pill_img("TODAY", WHITE, BLUE, 30, 20), x0 + (x1 - x0) * (n - 1) / (of - 1), y - 70, scale=eob((e - 0.8) / 0.3))
            if e > 1.4 and n < of:
                G.paste_center(im, S.pill_img("NEXT: FOLLOW", WHITE, INK, 30, 20), min(800, x0 + (x1 - x0) * n / (of - 1) + 40), y + 125, scale=eob((e - 1.4) / 0.3))
        elif ty == "strait":
            labs = c.get("labels", ["IRAN", "OMAN", "PERSIAN GULF", "TO THE WORLD"])
            for (lb, x, y, col) in ((labs[0], 300, 700, (120, 100, 70)), (labs[1], 820, 1160, (120, 100, 70)),
                                    (labs[2], 210, 980, (40, 80, 150)), (labs[3], 880, 1010, (40, 80, 150))):
                txt(im, lb, 30, x, y, col, "black", alpha=min(1, e / 0.4))
            if c.get("tag") and e > 1.0:
                G.paste_center(im, S.pill_img(c["tag"], WHITE, RED, 34, 24), 600, 1170 - 330, scale=eob((e - 1.0) / 0.35))
        elif ty == "rules":
            items = c["items"]; nn = len(items)
            Dn = max(0.5, D - 0.8)
            k = sum(1 for i in range(nn) if lt >= 0.35 + Dn * (0.1 + 0.85 * i / nn))
            cardim = light_rules(c["title"], items, k if lt < Dn + 0.5 else None)
            G.paste_center(im, cardim, 540, 900 + (1 - eob(e / 0.45)) * 160, alpha=min(1, e / 0.25))
        elif ty == "map" and id(c) in maps:
            import worldmap as WM
            P, stt = maps[id(c)]
            def _t(im_, s_, size, x, y, col, a):
                lay2 = Image.new("RGBA", im_.size, (0, 0, 0, 0)); d2 = ImageDraw.Draw(lay2)
                f2 = F("black", size)
                if c.get("dark"):
                    d2.text((x, y), s_, font=f2, fill=WHITE + (int(255 * a),), anchor="mm", stroke_width=5, stroke_fill=(0, 0, 0, int(200 * a)))
                else:
                    d2.text((x, y), s_, font=f2, fill=WHITE + (int(230 * a),), anchor="mm", stroke_width=5, stroke_fill=WHITE + (int(200 * a),))
                    d2.text((x, y), s_, font=f2, fill=col + (int(255 * a),), anchor="mm")
                im_.alpha_composite(lay2)
            def _p(im_, s_, col, x, y, sc):
                G.paste_center(im_, S.pill_img(s_, WHITE, col, 32, 22), x, y, scale=max(0.01, sc))
            WM.map_labels(im, c, e, stt, P, _t, _p)
        elif ty == "save":
            k = eob(e / 0.4)
            # fit everything inside the 700 px card (190..890): 620 px usable
            _md = ImageDraw.Draw(im)
            _t = c.get("text", "SAVE THIS"); _fs = 96
            while _fs > 56 and _md.textlength(_t, font=F("black", _fs)) > 620:
                _fs -= 4
            txt(im, _t, _fs, 540, 870, INK, "black", alpha=min(1, e / 0.25))
            if c.get("sub"):
                _s = c["sub"]; _ss = 38
                while _ss > 30 and _md.textlength(_s, font=F("bold", _ss)) > 620:
                    _ss -= 2
                if _md.textlength(_s, font=F("bold", _ss)) > 620:
                    _ln = wrap(_s.split(), F("bold", _ss), 620)
                    for _i, _l in enumerate(_ln[:2]):
                        txt(im, _l if isinstance(_l, str) else " ".join(_l), _ss, 540, 962 + _i * (_ss + 8), (110, 108, 116), "bold", alpha=ease((e - 0.4) / 0.3))
                else:
                    txt(im, _s, _ss, 540, 980, (110, 108, 116), "bold", alpha=ease((e - 0.4) / 0.3))
    base.alpha_composite(im.crop((0, 0, W, H - DY)), (0, DY))
    return base


def light_rules(title, items, shown=None, w=940):
    fi = F("bold", 46); ft = F("black", 50); fn = F("black", 38)
    lines = [wrap(it.split(), fi, w - 200) for it in items]
    h = 150 + sum(len(l) * 60 + 34 for l in lines) + 20
    im = Image.new("RGBA", (w + 30, h + 30), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([12, 22, w + 12, h + 22], radius=34, fill=(0, 0, 0, 40))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w, h], radius=34, fill=WHITE + (255,))
    d.text((60, 70), title, font=ft, fill=INK + (255,), anchor="lm")
    y = 150
    for n, wl in enumerate(lines, 1):
        on = shown is None or n <= shown
        cur = shown is not None and n == shown
        a = 255 if on else 70
        d.ellipse([60, y, 124, y + 64], fill=(BLUE if on else (210, 208, 212)) + (255,))
        d.text((92, y + 32), str(n), font=fn, fill=WHITE + (255,), anchor="mm")
        for j, ln in enumerate(wl):
            d.text((154, y + 32 + j * 60), " ".join(ln), font=fi, fill=(BLUE if cur else INK) + (a,), anchor="lm")
        y += len(wl) * 60 + 34
    return im


# ------------------------------------------------------------------ kinetic top text
def top_text(im, beat, lt, words_t, theme):
    """Small kinetic line (spoken words go grey -> ink) and the big headline below it."""
    dark = theme == "dark"
    ink = (245, 245, 247) if dark else INK
    grey = (95, 95, 102) if dark else GREY
    # current chunk of up to 7 words
    chunk = None
    for ch in words_t:
        if ch["s"] - 0.05 <= lt < ch["e"] + 0.15:
            chunk = ch
    if chunk is None and words_t:
        chunk = words_t[0] if lt < words_t[0]["s"] else words_t[-1]
    f = F("bold", 44)
    if chunk:
        lines = wrap(chunk["w"], f, 900)
        y = TOP_Y
        idx = 0
        d = ImageDraw.Draw(im)
        for ln in lines:
            tw = d.textlength(" ".join(ln), font=f)
            x = 540 - tw / 2
            for w in ln:
                spoken = lt >= chunk["ts"][idx]
                d.text((x, y), w, font=f, fill=(ink if spoken else grey) + (255,), anchor="lm")
                x += d.textlength(w + " ", font=f); idx += 1
            y += 56
    head = beat.get("head")
    if head:
        a = ease(lt / 0.3)
        rich_line(im, head, 92, 540, HEAD_Y, ink, RED if beat.get("accent", "red") == "red" else COLS[beat["accent"]], "black", alpha=a)


# ------------------------------------------------------------------ main
def render_explain(spec, voice):
    beats = spec["beats"]
    spans, t = [], 0.25
    for bt, (_, _, dur, cap) in zip(beats, voice):
        d = dur + bt.get("hold", 0.3)
        spans.append([t if spans else 0.0, t + d, bt, dur, cap]); t += d
    total = t + 0.4
    # word timings per beat (chunks of up to 7 words), relative to beat start
    for sp in spans:
        s0, e0, bt, dur, cap = sp
        voice_start = 0.25 if s0 == 0.0 else 0.0
        words = [w for w in (cap or bt["vo"]).replace("*", "").split() if w]
        wts = [len(w) + 2 for w in words]; tot = sum(wts) or 1
        tt = voice_start + 0.05; ts = []
        for wt in wts:
            ts.append(tt); tt += dur * wt / tot
        chunks = []
        for i in range(0, len(words), 7):
            cw = words[i:i + 7]; cts = ts[i:i + 7]
            chunks.append({"w": cw, "ts": cts, "s": cts[0], "e": (ts[i + 7] if i + 7 < len(ts) else voice_start + dur)})
        bt["_words"] = chunks
        bt["_wt"] = [(w.lower().strip(".,?!'\"").replace("\u2019", ""), tt_) for w, tt_ in zip(words, ts)]
    if spec.get("path"):
        candles, meta = G.path_candles(spec["path"], spec.get("seed", 4))
        ch = G.Chart(candles, (110, 690, 970, 1200))
        k = 0
        for _, _, bt, _, _ in spans:
            if any(c["type"] == "chart" for c in bt.get("show", [])):
                bt["_chart"] = {"chart": ch, "meta": meta, "candles": candles}
                bt["_k0"] = k
                dr = next(c for c in bt["show"] if c["type"] == "chart").get("draw")
                k = (meta[dr] + 1) if isinstance(dr, str) else (dr or len(candles))
    if spec.get("path"):
        hcands, hmeta = G.path_candles(spec["path"], spec.get("seed", 4))
        for _, _, bt, _, _ in spans:
            if bt.get("hook", {}).get("style") == "chartplay":
                bt["_hc"] = {"candles": hcands, "meta": hmeta}
    fr = S.Frame()
    prev = {}
    keys = []
    for i, sp in enumerate(spans):
        keys.append(set(json.dumps(c, sort_keys=True) for c in sp[2].get("show", [])))

    def frame(tt):
        idx = next((i for i, sp in enumerate(spans) if tt < sp[1]), len(spans) - 1)
        s0, e0, bt, dur, cap = spans[idx]
        lt = tt - s0
        theme = bt.get("theme", "light")
        if bt.get("hook"):
            import hooks
            im = hooks.draw(bt, lt, e0 - s0)
            handle = spec.get("handle") or G.HANDLES.get(spec.get("lang", "en"), "")
            txt(im, handle, 24, 540, 1612, (120, 120, 126), "bold", alpha=0.7)
            return im
        (bg_dark if theme == "dark" else bg_light)(fr.ctx, tt)
        prev_keys = keys[idx - 1] if idx > 0 and spans[idx - 1][2].get("theme", "light") == theme else set()
        im = draw_components(fr, bt, lt, e0 - s0, prev_keys, theme)
        # slow push in on the content so no scene ever sits still (owner: more animation)
        # linear (not eased) so the move never stops before the cut; dark beats push a bit harder (16 Dec motion check)
        z = 1 + (0.06 if theme == "dark" else 0.04) * min(1.0, lt / max(0.5, e0 - s0))
        if z > 1.001:
            zw, zh = int(W * z), int(H * z)
            big_ = im.resize((zw, zh), Image.BILINEAR)
            im = big_.crop(((zw - W) // 2, (zh - H) // 2 + int(40 * (z - 1)), (zw - W) // 2 + W, (zh - H) // 2 + int(40 * (z - 1)) + H))
        top_text(im, bt, lt, bt["_words"], theme)
        if spec.get("foot") and theme == "light":
            txt(im, spec["foot"], 26, 540, 1452, (140, 138, 144), "bold")
        # dark -> light: paper wipes up from the bottom
        if idx > 0 and spans[idx - 1][2].get("theme", "light") != theme and lt < 0.35:
            p = ease(lt / 0.35)
            prev_im = Image.new("RGBA", (W, H), (5, 5, 8, 255) if theme == "light" else PAPER + (255,))
            cut = int(H * (1 - p))
            im.paste(prev_im.crop((0, 0, W, cut)), (0, 0))
        handle = spec.get("handle") or G.HANDLES.get(spec.get("lang", "en"), "")
        txt(im, handle, 24, 540, 1612, (150, 148, 152) if theme == "light" else (120, 120, 126), "bold", alpha=0.7)
        return im

    ticks = [sp[0] for sp in spans[1:]]
    return frame, total, ticks

"""Shared helpers for Dark Truth fable stories built on top of fable.py (the engine).
A story module sets its lines, labels, cameras and draw functions, then calls run(); fable.render does the rest
(captions, cards, audio, music)."""
import math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import fable as F          # noqa: E402
import crowd as C          # noqa: E402
import cairocffi as cairo  # noqa: E402

E, seg, text, outline, rr = C.ease, F.seg, F.text, F.outline, F.rr
OUT, HERO, GREY = F.OUT, F.HERO, F.GREY

C.POSES.setdefault("sit", dict(torso=-100, head=30, uaL=40, foL=-15, uaR=35, foR=-20, thL=-25, shL=100, thR=-15, shR=95))
C.POSES.setdefault("phone", dict(torso=-90, head=25, uaL=105, foL=95, uaR=60, foR=-60, thL=98, shL=92, thR=82, shR=88))
C.POSES.setdefault("reach", dict(torso=-55, head=15, uaL=100, foL=90, uaR=10, foR=20, thL=120, shL=100, thR=70, shR=95))


def hand_pos(f, pose):
    """front hand of a crowd.Fig (same maths as crowd._draw_fig)"""
    s, fc = f.s, f.face
    TH, SH, TOR, UA, FO = 44 * s, 44 * s, 68 * s, 34 * s, 32 * s
    lf = C._pt(0, 0, pose["thL"], TH, fc); lf = C._pt(*lf, pose["shL"], SH, fc)
    rf = C._pt(0, 0, pose["thR"], TH, fc); rf = C._pt(*rf, pose["shR"], SH, fc)
    hx, hy = f.x - (lf[0] + rf[0]) / 2, f.y - max(lf[1], rf[1])
    sh = C._pt(hx, hy, pose["torso"], TOR * 0.86, fc)
    e = C._pt(*sh, pose["uaR"], UA, fc)
    return C._pt(*e, pose["foR"], FO, fc)


def phone(c, x, y, s=1.0, a=1.0, glow=1.0):
    if a <= 0.01:
        return
    if glow > 0:
        g = cairo.RadialGradient(x, y, 2, x, y, 60 * s)
        g.add_color_stop_rgba(0, 0.6, 0.8, 1.0, 0.35 * a * glow); g.add_color_stop_rgba(1, 0.6, 0.8, 1.0, 0)
        c.set_source(g); c.arc(x, y, 60 * s, 0, 2 * math.pi); c.fill()
    rr(c, x - 8 * s, y - 14 * s, 16 * s, 26 * s, 3 * s)
    c.set_source_rgba(0.55, 0.75, 0.95, a); c.fill_preserve(); outline(c, 1.8, a)


def bubble(c, s, x, y, a, size=26, col=OUT, think=True, tail=None):
    """rounded speech or thought bubble centred on (x, y); text always inside"""
    if a <= 0.01:
        return
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(size)
    w = c.text_extents(s)[4] + size * 1.4
    h = size * 2.0
    rr(c, x - w / 2, y - h / 2, w, h, h / 2)
    c.set_source_rgba(0.05, 0.055, 0.065, 0.92 * a); c.fill_preserve(); outline(c, 2.2, a)
    if tail:
        tx, ty = tail
        if think:
            for k, r in ((0.35, 7), (0.7, 4.5)):
                c.arc(C.lerp(x, tx, k), C.lerp(y + h / 2 + 4, ty, k), r, 0, 2 * math.pi)
                c.set_source_rgba(0.05, 0.055, 0.065, 0.92 * a); c.fill_preserve(); outline(c, 1.8, a)
        else:
            c.move_to(x - 12, y + h / 2 - 1); c.line_to(tx, ty); c.line_to(x + 12, y + h / 2 - 1)
            c.set_source_rgba(0.05, 0.055, 0.065, 0.92 * a); c.fill_preserve(); outline(c, 1.8, a)
    text(c, s, x, y + size * 0.36, size, col, a, shadow=False)


def fit_text(c, s, x, y, size, maxw, col, a, font="Anton"):
    c.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    while size > 40:
        c.set_font_size(size)
        if c.text_extents(s)[4] <= maxw:
            break
        size -= 6
    text(c, s, x, y, size, col, a, font=font, bold=False)


def title_card(c, f, L, emblem=None):
    c.set_source_rgb(0.035, 0.038, 0.045); c.paint()
    if emblem:
        emblem(c, 0.18 * E(seg(f, 0, 0.4)))
    a = E(seg(f, 0.0, 0.18))
    text(c, L["pre"], 540, 780, 34, (0.65, 0.67, 0.7), a, bold=False)
    F.embers(c, F._T[0], 0.8)
    s = 1.08 - 0.08 * f   # continuous slow pull back across the whole title beat, never still
    a2 = E(seg(f, 0.15, 0.35))
    c.save(); c.translate(540, 960); c.scale(s, s); c.translate(-540, -960)
    fit_text(c, L["t1"], 540, 935, 150, 940, OUT, a2)
    fit_text(c, L["t2"], 540, 1085, 150, 940, HERO, a2)
    c.restore()


def run(story, en, hi, txt, cam, draw_animal, draw_human, emblem=None):
    F.EN = en
    F.CAP = {"en": None, "hi": hi}
    F.TXT = txt
    F.CAM = cam
    F.draw_pier = draw_animal
    F.draw_stairs = draw_human
    F.draw_title = lambda c, f, L: title_card(c, f, L, emblem)
    if len(sys.argv) >= 3 and sys.argv[1] == "still":   # still <lang> <png> T1 T2 ...
        import numpy as np
        from PIL import Image
        lang, png = sys.argv[2], sys.argv[3]
        ts = [float(t) for t in sys.argv[4:]]
        frames, starts, ds = F.render(story, lang, None, still=ts)
        ims = [Image.fromarray(fr[:, :, [2, 1, 0]]).resize((360, 640)) for fr in frames]
        cols = 4
        sheet = Image.new("RGB", (360 * cols, 640 * ((len(ims) + cols - 1) // cols)))
        for i, im in enumerate(ims):
            sheet.paste(im, ((i % cols) * 360, (i // cols) * 640))
        sheet.save(png)
        print("starts", [round(s, 2) for s in starts])
        return
    F.render(story, sys.argv[1], sys.argv[2])

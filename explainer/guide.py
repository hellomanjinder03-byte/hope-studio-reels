"""Free cheat sheet guides for XAU reels (owner, 18 Dec 2026: every XAU reel ends 'comment <WORD> for the free guide' + SHARE).
One page per reel, its own keyword. Usage: python3 guide.py <name> [en|hi]  ->  guides/out/<name>_<lang>.pdf and .png
Spec lives in guides/<name>.py as SPEC = {lang: {...}} and optional draw(c, x, y, w, h, lang) for the diagram."""
import sys, os, importlib.util, cairocffi as cairo

W, H = 1080, 1527           # A4 ratio, PDF points
BG, CARD, GOLD, WHITE, MUTED, UP, DN = (0.06, 0.06, 0.07), (0.11, 0.11, 0.13), (0.96, 0.74, 0.25), (0.97, 0.97, 0.97), (0.62, 0.62, 0.66), (0.20, 0.80, 0.50), (0.93, 0.30, 0.30)
F_HEAD, F_BODY = "Anton", "Inter"


def rrect(c, x, y, w, h, r):
    c.new_sub_path(); c.arc(x + w - r, y + r, r, -1.5708, 0); c.arc(x + w - r, y + h - r, r, 0, 1.5708)
    c.arc(x + r, y + h - r, r, 1.5708, 3.1416); c.arc(x + r, y + r, r, 3.1416, 4.7124); c.close_path()


def font(c, name, size, bold=False):
    c.select_font_face(name, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size)


def wrap(c, s, maxw):
    lines, cur = [], ""
    for w in s.split():
        t = (cur + " " + w).strip()
        if c.text_extents(t)[4] > maxw and cur: lines.append(cur); cur = w
        else: cur = t
    return lines + ([cur] if cur else [])


def para(c, s, x, y, maxw, size, col, bold=False, lh=1.35):
    font(c, F_BODY, size, bold); c.set_source_rgb(*col)
    for ln in wrap(c, s, maxw):
        c.move_to(x, y + size); c.show_text(ln); y += size * lh
    return y


def page(c, spec, diagram, lang):
    c.set_source_rgb(*BG); c.paint()
    # header
    font(c, F_BODY, 26, True); c.set_source_rgb(*GOLD); c.move_to(70, 90); c.show_text(spec["handle"])
    font(c, F_BODY, 22); c.set_source_rgb(*MUTED); t = spec["tag"]; c.move_to(W - 70 - c.text_extents(t)[4], 90); c.show_text(t)
    font(c, F_HEAD, 70); c.set_source_rgb(*WHITE)
    y = 130
    for ln in wrap(c, spec["title"], W - 140):
        c.move_to(70, y + 70); c.show_text(ln); y += 80
    y = para(c, spec["sub"], 70, y + 18, W - 140, 25, MUTED) + 20
    # diagram card
    if diagram:
        rrect(c, 70, y, W - 140, 240, 28); c.set_source_rgb(*CARD); c.fill()
        c.save(); diagram(c, 70, y, W - 140, 240, lang); c.restore(); y += 264
    # steps
    for i, (head, body) in enumerate(spec["steps"]):
        c.set_source_rgb(*GOLD); c.arc(100, y + 26, 26, 0, 6.2832); c.fill()
        font(c, F_HEAD, 30); c.set_source_rgb(*BG); s = str(i + 1); e = c.text_extents(s); c.move_to(100 - e[4] / 2, y + 38); c.show_text(s)
        yy = para(c, head, 150, y, W - 220, 28, WHITE, True, 1.2)
        y = para(c, body, 150, yy + 2, W - 220, 23, MUTED, lh=1.3) + 16
    # mistake box
    m = spec.get("mistake")
    if m:
        font(c, F_BODY, 26); n = len(wrap(c, m[1], W - 220)); h = 70 + n * 35
        rrect(c, 70, y, W - 140, h, 22); c.set_source_rgba(*DN, 0.14); c.fill()
        para(c, m[0], 100, y + 18, W - 200, 28, DN, True)
        para(c, m[1], 100, y + 56, W - 200, 26, WHITE)
        y += h + 24
    # footer
    font(c, F_BODY, 22); c.set_source_rgb(*MUTED)
    for i, ln in enumerate(wrap(c, spec["foot"], W - 140)):
        c.move_to(70, H - 70 - (len(wrap(c, spec["foot"], W - 140)) - 1 - i) * 30); c.show_text(ln)
    return y


def build(name, lang="en"):
    here = os.path.dirname(os.path.abspath(__file__))
    sp = importlib.util.spec_from_file_location(name, os.path.join(here, "guides", name + ".py")); mod = importlib.util.module_from_spec(sp); sp.loader.exec_module(mod)
    spec = mod.SPEC[lang]; diagram = getattr(mod, "draw", None)
    out = os.path.join(here, "guides", "out"); os.makedirs(out, exist_ok=True)
    pdf = os.path.join(out, f"{name}_{lang}.pdf"); png = os.path.join(out, f"{name}_{lang}.png")
    s = cairo.PDFSurface(pdf, W, H); c = cairo.Context(s); end = page(c, spec, diagram, lang); s.finish()
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s); page(c, spec, diagram, lang); s.write_to_png(png)
    if end > H - 110: print(f"WARN content runs into footer (y={end:.0f})")
    print(pdf); print(png)


if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "en")

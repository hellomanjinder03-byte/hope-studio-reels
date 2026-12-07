"""Explainer carousel renderer for Brit Explained, Emirates Explained,
Deutschland Erklaert and Kiwi Explained.

Usage (inside a sandbox with internet):
    python3 render.py spec.json out_dir
Downloads fonts (Anton, Inter) from GitHub on first run, downloads the photo
from spec["photo_url"], and writes out_dir/slide_1.jpg ... slide_N.jpg
(1080x1350, 4:5).

Spec fields:
  page        uk | uae | de | nz
  head        cover headline, *stars* mark accent words
  slides      list of [title, [paragraphs]]  (a paragraph starting "• " is a bullet card)
  stats       optional {"1": ["£2,166", "a year for a typical home"]}  (key = slide index, 1 = first inner slide)
  src         source line for the last slide
  photo_url   direct image URL (reuse licensed)
  photo_credit  e.g. "Photo: Jane Doe, CC BY 2.0, via Wikimedia Commons" (several photos: join with "; ")
  photo_focus   optional 0..1, vertical crop position of the cover photo (0 = keep the top, 0.5 = centre).
                Use about 0.2 to 0.35 when faces are in the upper part so heads are never cut off.
  slide_photos  passed to Renderer (not JSON): {"2": (PIL image, focus)} puts a real photo panel at the top
                of that inner slide (key = inner slide number, 1 = first inner slide). Use for faces and
                real scenes of the story.
"""
import io, json, os, sys
import requests
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

W, H = 1080, 1350
UA = {"User-Agent": "ExplainerPagesBot/1.0 (bymanjinder.com)"}
FONT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
FONTS = {
    "Anton.ttf": "https://github.com/google/fonts/raw/main/ofl/anton/Anton-Regular.ttf",
    "Inter.ttf": "https://github.com/google/fonts/raw/main/ofl/inter/Inter%5Bopsz,wght%5D.ttf",
}
BRANDS = {
    "uk": {"name": "BRIT EXPLAINED", "handle": "@britexplained", "acc": (47, 128, 255), "lang": "en"},
    "uae": {"name": "EMIRATES EXPLAINED", "handle": "@emiratesexplained", "acc": (245, 183, 0), "lang": "en"},
    "de": {"name": "DEUTSCHLAND ERKLÄRT", "handle": "@deutschlanderklaert", "acc": (255, 212, 0), "lang": "de"},
    "nz": {"name": "KIWI EXPLAINED", "handle": "@kiwiexplained", "acc": (0, 194, 168), "lang": "en"},
}


def ensure_fonts():
    os.makedirs(FONT_DIR, exist_ok=True)
    for name, url in FONTS.items():
        p = os.path.join(FONT_DIR, name)
        if not os.path.exists(p) or os.path.getsize(p) < 10000:
            r = requests.get(url, timeout=60)
            r.raise_for_status()
            open(p, "wb").write(r.content)


def anton(s):
    return ImageFont.truetype(os.path.join(FONT_DIR, "Anton.ttf"), s)


def inter(s, wt="Bold"):
    f = ImageFont.truetype(os.path.join(FONT_DIR, "Inter.ttf"), s)
    try:
        f.set_variation_by_name(wt)
    except Exception:
        pass
    return f


def cover_crop(im, w, h, fy=0.5):
    r = max(w / im.width, h / im.height)
    im = im.resize((int(im.width * r + 1), int(im.height * r + 1)), Image.LANCZOS)
    x = (im.width - w) // 2
    y = int((im.height - h) * max(0.0, min(1.0, fy)))
    return im.crop((x, y, x + w, y + h))


def tokens(head):
    out, acc = [], False
    for part in head.split("*"):
        for wd in part.split():
            out.append((wd.upper(), acc))
        acc = not acc
    return out


def wrap_tokens(toks, font, maxw, d):
    lines = [[]]
    for t in toks:
        trial = " ".join(x[0] for x in lines[-1] + [t])
        if lines[-1] and d.textlength(trial, font=font) > maxw:
            lines.append([t])
        else:
            lines[-1].append(t)
    return lines


def wrap_text(text, font, maxw, d):
    lines = [""]
    for w_ in text.split():
        t = (lines[-1] + " " + w_).strip()
        if d.textlength(t, font=font) > maxw and lines[-1]:
            lines.append(w_)
        else:
            lines[-1] = t
    return lines


def pill(d, x, y, text, acc, size=30):
    f = anton(size)
    tw = d.textlength(text, font=f)
    box = (x, y, x + tw + 44, y + size + 26)
    d.rounded_rectangle(box, radius=(size + 26) // 2, fill=(10, 12, 18))
    d.rounded_rectangle(box, radius=(size + 26) // 2, outline=acc, width=3)
    d.text((x + 22, y + 10), text, font=f, fill=(255, 255, 255))


def overlay_rr(im, box, radius, fill):
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(ov).rounded_rectangle(box, radius=radius, fill=fill)
    return Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")


class Renderer:
    def __init__(self, spec, photo, slide_photos=None):
        self.s = spec
        self.br = BRANDS[spec["page"]]
        self.photo = photo
        self.focus = float(spec.get("photo_focus", 0.5))
        self.slide_photos = {str(k): v for k, v in (slide_photos or {}).items()}
        self._bg = None

    # ---------- cover ----------
    def cover(self):
        br = self.br
        im = cover_crop(self.photo, W, H, self.focus)
        grad = Image.new("L", (1, H))
        for y in range(H):
            grad.putpixel((0, y), 0 if y < 420 else int(min(1, (y - 420) / 650) ** 1.2 * 240))
        black = Image.new("RGB", (W, H), (5, 6, 10))
        im = Image.composite(black, im, grad.resize((W, H)))
        top = Image.new("L", (1, H))
        for y in range(H):
            top.putpixel((0, y), int(max(0, 1 - y / 260) * 140))
        im = Image.composite(black, im, top.resize((W, H)))
        d = ImageDraw.Draw(im)
        pill(d, 48, 48, br["name"], br["acc"])
        toks = tokens(self.s["head"])
        for size in range(132, 60, -4):
            f = anton(size)
            lines = wrap_tokens(toks, f, W - 110, d)
            if len(lines) <= 5:
                break
        lh = int(size * 1.12)
        swipe_y = H - 92
        y = swipe_y - 40 - lh * len(lines)
        for ln in lines:
            lw = d.textlength(" ".join(t[0] for t in ln), font=f)
            x = (W - lw) / 2
            for wd, acc in ln:
                d.text((x, y), wd, font=f, fill=br["acc"] if acc else (255, 255, 255))
                x += d.textlength(wd + " ", font=f)
            y += lh
        sw = "WISCHEN FÜR DETAILS  ›" if br["lang"] == "de" else "SWIPE FOR DETAILS  ›"
        fs = inter(26, "Bold")
        d.text(((W - d.textlength(sw, font=fs)) / 2, swipe_y), sw, font=fs, fill=(220, 220, 225))
        return im

    # ---------- shared ----------
    def bg(self):
        if self._bg is None:
            br = self.br
            im = cover_crop(self.photo, W, H).filter(ImageFilter.GaussianBlur(38))
            im = Image.blend(im, Image.new("RGB", (W, H), (8, 10, 15)), 0.80)
            glow = Image.new("L", (W, H), 0)
            ImageDraw.Draw(glow).ellipse((W - 520, -380, W + 380, 520), fill=120)
            glow = glow.filter(ImageFilter.GaussianBlur(160)).point(lambda v: int(v * 0.45))
            im = Image.composite(Image.new("RGB", (W, H), br["acc"]), im, glow)
            self._bg = im
        return self._bg.copy()

    def header(self, im, idx, total):
        br = self.br
        d = ImageDraw.Draw(im)
        pill(d, 64, 56, br["name"], br["acc"], 26)
        x = W - 64 - total * 30
        for n in range(1, total + 1):
            cx = x + (n - 1) * 30 + 10
            if n == idx:
                d.rounded_rectangle((cx - 10, 74, cx + 22, 90), radius=8, fill=br["acc"])
            else:
                d.ellipse((cx - 6, 76, cx + 6, 88), fill=(90, 94, 108))
        return d

    # ---------- inner slide ----------
    def slide(self, i, total, title, paras):
        br = self.br
        im = self.bg()
        d = self.header(im, i, total)
        x, maxw = 84, W - 168
        stat = (self.s.get("stats") or {}).get(str(i - 1))
        pic = self.slide_photos.get(str(i - 1))
        top = 200
        if pic:
            pim, pf = pic if isinstance(pic, tuple) else (pic, 0.35)
            ph = 540
            panel = cover_crop(pim, W - 128, ph, pf)
            g = Image.new("L", (1, ph))
            for yy in range(ph):
                g.putpixel((0, yy), int(max(0, (yy - ph * 0.6) / (ph * 0.4)) * 150))
            panel = Image.composite(Image.new("RGB", panel.size, (8, 10, 15)), panel, g.resize(panel.size))
            m = Image.new("L", panel.size, 0)
            ImageDraw.Draw(m).rounded_rectangle((0, 0, panel.width - 1, ph - 1), radius=30, fill=255)
            im.paste(panel, (64, 130), m)
            d = ImageDraw.Draw(im)
            top = 130 + ph + 44

        def layout(tsize, ssize, bsize):
            ft = anton(tsize)
            tl = wrap_text(title.upper(), ft, maxw, d)
            fb = inter(bsize, "Medium")
            items = []
            for p in paras:
                b = p.startswith("• ")
                txt = p[2:] if b else p
                items.append((b, wrap_text(txt, fb, maxw - (84 if b else 0), d)))
            lh = int(bsize * 1.34)
            h = len(tl) * int(tsize * 1.1) + int(tsize * 0.42) + 46
            if stat:
                h += int(ssize * 1.18) + int(bsize * 1.4) + 40
            for b, ls in items:
                h += (len(ls) * lh + (56 if b else 26)) + (22 if b else 0)
            return ft, tl, fb, items, lh, h

        avail = H - top - 150
        for tsize, ssize, bsize in [(92, 230, 50), (86, 210, 46), (80, 190, 43), (74, 170, 40), (68, 150, 37),
                                    (64, 130, 34), (58, 112, 31), (54, 100, 29)]:
            ft, tl, fb, items, lh, h = layout(tsize, ssize, bsize)
            if h < avail:
                break
        y = top + (avail - h) // 2 if not pic else top
        for ln in tl:
            d.text((x, y), ln, font=ft, fill=(255, 255, 255))
            y += int(tsize * 1.1)
        y += int(tsize * 0.42)
        d.rounded_rectangle((x, y, x + 110, y + 10), radius=5, fill=br["acc"])
        y += 10 + 36
        if stat:
            fs = anton(ssize)
            d.text((x - 6, y - int(ssize * 0.12)), stat[0], font=fs, fill=br["acc"])
            y += int(ssize * 1.18)
            d.text((x, y), stat[1], font=inter(bsize, "SemiBold"), fill=(200, 202, 212))
            y += int(bsize * 1.4) + 40
        for b, ls in items:
            if b:
                ch = len(ls) * lh + 56
                im = overlay_rr(im, (x, y, W - 84, y + ch), 26, (255, 255, 255, 22))
                d = ImageDraw.Draw(im)
                d.rounded_rectangle((x, y, x + 8, y + ch), radius=4, fill=br["acc"])
                cy = y + 28 + int(lh * 0.5) - int(fb.size * 0.15)
                d.ellipse((x + 34, cy - 9, x + 52, cy + 9), fill=br["acc"])
                yy = y + 28
                for ln in ls:
                    d.text((x + 84, yy), ln, font=fb, fill=(245, 245, 250))
                    yy += lh
                y += ch + 22
            else:
                for ln in ls:
                    d.text((x, y), ln, font=fb, fill=(235, 236, 242))
                    y += lh
                y += 26
        d = self.header(im, i, total)
        t = "WEITER  ›" if br["lang"] == "de" else "SWIPE  ›"
        f = inter(26, "Bold")
        d.text((W - 72 - d.textlength(t, font=f), H - 86), t, font=f, fill=br["acc"])
        return im

    # ---------- last slide ----------
    def cta(self, i, total):
        br = self.br
        de = br["lang"] == "de"
        im = self.bg()
        d = self.header(im, i, total)
        x, maxw = 84, W - 168
        toks = tokens("*Schick das* jemandem, der es *wissen muss*" if de else "*Send this* to someone who *needs to see it*")
        f = anton(124)
        y = 210
        for ln in wrap_tokens(toks, f, maxw, d):
            xx = x
            for wd, acc in ln:
                d.text((xx, y), wd, font=f, fill=br["acc"] if acc else (255, 255, 255))
                xx += d.textlength(wd + " ", font=f)
            y += 140
        y += 40
        bw = (maxw - 48) // 3
        labels = [("TEILEN", "SHARE"), ("SPEICHERN", "SAVE"), ("FOLGEN", "FOLLOW")]
        for n, (lde, len_) in enumerate(labels):
            bx = x + n * (bw + 24)
            im = overlay_rr(im, (bx, y, bx + bw, y + 170), 28, (255, 255, 255, 24))
            d = ImageDraw.Draw(im)
            cx, cy, s, col = bx + bw // 2, y + 62, 30, br["acc"]
            if n == 0:
                d.polygon([(cx - s, cy), (cx + s, cy - s * 0.8), (cx + s * 0.3, cy + s), (cx, cy + s * 0.2)], outline=col, width=5)
            elif n == 1:
                d.line([(cx - s * .6, cy - s), (cx + s * .6, cy - s), (cx + s * .6, cy + s), (cx, cy + s * .45), (cx - s * .6, cy + s), (cx - s * .6, cy - s)], fill=col, width=6, joint="curve")
            else:
                d.ellipse((cx - s, cy - s, cx + s, cy + s), outline=col, width=5)
                d.line((cx - s * .5, cy, cx + s * .5, cy), fill=col, width=5)
                d.line((cx, cy - s * .5, cx, cy + s * .5), fill=col, width=5)
            fl = inter(30, "Bold")
            t = lde if de else len_
            d.text((bx + (bw - d.textlength(t, font=fl)) / 2, y + 112), t, font=fl, fill=(245, 245, 250))
        y += 170 + 48
        fh = anton(60)
        hw = d.textlength(br["handle"], font=fh)
        d.rounded_rectangle((x, y, x + hw + 60, y + 96), radius=48, fill=br["acc"])
        d.text((x + 30, y + 10), br["handle"], font=fh, fill=(10, 12, 18))
        y = H - 278
        im = overlay_rr(im, (x, y, W - 84, y + 150), 22, (0, 0, 0, 110))
        d = ImageDraw.Draw(im)
        d.text((x + 30, y + 24), "QUELLE" if de else "SOURCE", font=inter(24, "Bold"), fill=br["acc"])
        yy = y + 60
        fs = inter(30, "Regular")
        for ln in wrap_text(self.s["src"], fs, maxw - 60, d)[:2]:
            d.text((x + 30, yy), ln, font=fs, fill=(215, 216, 224))
            yy += 38
        cr = self.s.get("photo_credit", "")
        if any(ord(c) > 0x24F for c in cr):
            cr = "Foto: Wikimedia Commons" if de else "Photo: Wikimedia Commons"
        fc = inter(22, "Regular")
        if cr:
            lines = wrap_text(cr, fc, maxw, d)[:2]
            for n, ln in enumerate(lines):
                d.text((x, H - 72 - 28 * (len(lines) - 1 - n)), ln, font=fc, fill=(130, 132, 144))
        self.header(im, i, total)
        return im

    def render(self, out_dir):
        os.makedirs(out_dir, exist_ok=True)
        sl = self.s["slides"]
        total = len(sl) + 2
        imgs = [self.cover()] + [self.slide(i + 2, total, t, p) for i, (t, p) in enumerate(sl)] + [self.cta(total, total)]
        paths = []
        for n, im in enumerate(imgs, 1):
            p = os.path.join(out_dir, f"slide_{n}.jpg")
            im.save(p, quality=92)
            paths.append(p)
        return paths


def load_photo(url):
    r = requests.get(url, headers=UA, timeout=60)
    r.raise_for_status()
    return ImageOps.exif_transpose(Image.open(io.BytesIO(r.content))).convert("RGB")


def render_spec(spec, out_dir, photo=None):
    ensure_fonts()
    if photo is None:
        photo = load_photo(spec["photo_url"])
    return Renderer(spec, photo).render(out_dir)


if __name__ == "__main__":
    spec = json.load(open(sys.argv[1]))
    print(render_spec(spec, sys.argv[2]))

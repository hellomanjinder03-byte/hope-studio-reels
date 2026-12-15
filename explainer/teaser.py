"""Story teaser: the owner asked (15 Dec 2026) that a Story NEVER shows the full reel, so viewers have to visit
the page to see it. This cuts the opening hook and ends on a card that sends people to the page.

python3 explainer/teaser.py <reel.mp4> [en|hi|de]   ->  writes <reel>_story.mp4 next to it

Length: about 45% of the reel, between 6 and 12 seconds, so the payoff is never in the Story.
The last 2.5 s fade into a dark card: WATCH THE FULL VIDEO / Tap our name above.
"""
import os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
TEXT = {"en": ("WATCH THE FULL VIDEO", "Tap our name above", "The answer is on our page"),
        "hi": ("POORI VIDEO DEKHO", "Upar page ke naam par tap karo", "Answer hamare page par hai"),
        "de": ("GANZES VIDEO ANSEHEN", "Oben auf unseren Namen tippen", "Die Antwort steht auf unserer Seite")}


def _ff():
    for c in ("ffmpeg",):
        try:
            subprocess.run([c, "-version"], capture_output=True, check=True)
            return c
        except Exception:
            pass
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()


def _dur(ff, path):
    r = subprocess.run([ff, "-i", path], capture_output=True, text=True).stderr
    h, m, s = r.split("Duration: ")[1].split(",")[0].split(":")
    return int(h) * 3600 + int(m) * 60 + float(s)


def _fit(draw, text, path, size, maxw):
    while size > 30:
        f = ImageFont.truetype(path, size)
        if draw.textlength(text, font=f) <= maxw:
            return f
        size -= 4
    return ImageFont.truetype(path, size)


def card(lang, out_png, W=1080, H=1920):
    big, small, line3 = TEXT.get(lang, TEXT["en"])
    im = Image.new("RGBA", (W, H), (8, 9, 14, 215))
    d = ImageDraw.Draw(im)
    anton = os.path.join(HERE, "fonts", "Anton.ttf")
    inter = os.path.join(HERE, "fonts", "Inter.ttf")
    # arrow pointing up to the page name in the Story header
    cx, ay = W // 2, 640
    d.polygon([(cx, ay - 120), (cx - 90, ay), (cx - 32, ay), (cx - 32, ay + 110), (cx + 32, ay + 110),
               (cx + 32, ay), (cx + 90, ay)], fill=(245, 196, 66, 255))
    f1 = _fit(d, big, anton, 130, W - 140)
    d.text((W / 2, 900), big, font=f1, fill=(255, 255, 255, 255), anchor="mm")
    f2 = _fit(d, small, inter, 60, W - 160)
    d.text((W / 2, 1040), small, font=f2, fill=(245, 196, 66, 255), anchor="mm")
    f3 = _fit(d, line3, inter, 48, W - 160)
    d.text((W / 2, 1130), line3, font=f3, fill=(210, 210, 220, 255), anchor="mm")
    im.save(out_png)


def make_teaser(src, lang="en", dst=None):
    ff = _ff()
    dst = dst or src[:-4] + "_story.mp4"
    total = _dur(ff, src)
    L = round(min(12.0, max(6.0, total * 0.45)), 2)
    if L >= total - 2:          # very short reel: still hold back the ending
        L = round(max(4.0, total * 0.5), 2)
    png = os.path.join(tempfile.mkdtemp(), "card.png")
    card(lang, png)
    st = L - 2.5
    subprocess.run([ff, "-y", "-loglevel", "error", "-i", src, "-loop", "1", "-t", str(L), "-i", png,
                    "-filter_complex",
                    f"[1:v]format=rgba,fade=t=in:st={st}:d=0.5:alpha=1[c];[0:v][c]overlay=0:0:shortest=1,format=yuv420p[v];"
                    f"[0:a]afade=t=out:st={st}:d=2.5[a]",
                    "-map", "[v]", "-map", "[a]", "-t", str(L), "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                    "-c:a", "aac", "-movflags", "+faststart", dst], check=True, timeout=300)
    print("STORY TEASER", dst, L, "s of", round(total, 1))
    return dst


if __name__ == "__main__":
    make_teaser(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "en")

"""PAPER: editorial explainer style (warm paper background, mono section labels, numbered reason badges, karaoke
headline top left, simple line icons), modelled on the structure and feel of the share winners from
@tradewith_gopal (owner 17 Dec 2026 13:08: remake topics with the most shares, keep the script structure, keep
visuals slightly similar, characters different). Our own character: Aman, small, bottom right, reacting.
Episodes: paper_eps/<id>.py with EP = {"beats": [...], "en": {...}, "hi": {...}} like arena.
python3 paper.py <ep> <lang> out.mp4 | python3 paper.py <ep> <lang> still out.jpg t1 t2 ..."""
import importlib, math, os, random, subprocess, sys, tempfile, zlib
import numpy as np
import cairocffi as cairo

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import story as ST
import newsreel
from arena import clamp, ease, eout, eob, seg, rr, font, word_times, voice_files

W, H, FPS = 1080, 1920, 30
PAPER = (0.925, 0.905, 0.865)
INK = (0.10, 0.10, 0.12)
GREY = (0.62, 0.60, 0.57)
HL = (0.86, 0.98, 0.30)       # marker highlight
RED = (0.86, 0.17, 0.27)
GREEN = (0.10, 0.62, 0.36)
GOLD = (0.84, 0.66, 0.22)
NAVY = (0.16, 0.30, 0.82)
LM = 80                        # left margin


def text(c, s, x, y, size, col=INK, a=1.0, kind="bold", anchor="l", maxw=None):
    font(c, size, kind)
    if maxw:
        while c.text_extents(s)[4] > maxw and size > 12:
            size -= 2; font(c, size, kind)
    e = c.text_extents(s)
    dx = {"c": -e[4] / 2 - e[0], "l": -e[0], "r": -e[4] - e[0]}[anchor]
    c.move_to(x + dx, y); c.set_source_rgba(*col[:3], a); c.show_text(s); c.new_path()
    return e[4]


def mono(c, s, x, y, size=22, col=INK, a=1.0, anchor="l"):
    c.select_font_face("DejaVu Sans Mono", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size)
    e = c.text_extents(s)
    dx = {"c": -e[4] / 2, "l": 0, "r": -e[4]}[anchor]
    c.move_to(x + dx, y); c.set_source_rgba(*col, a); c.show_text(s); c.new_path()
    return e[4]


def chip(c, s, x, y, k, bg=HL, fg=INK, size=24, border=True, anchor="c"):
    """a mono label in a rounded box, pops in"""
    if k <= 0:
        return 0
    c.select_font_face("DejaVu Sans Mono", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    tw = c.text_extents(s)[4]; w, h = tw + 32, size * 1.7
    cx = x if anchor == "c" else x + w / 2
    sc = eob(k)
    c.save(); c.translate(cx, y); c.scale(sc, sc)
    rr(c, -w / 2 + 4, -h / 2 + 5, w, h, 10); c.set_source_rgba(*INK, 0.9 * min(1, k)); c.fill()   # offset shadow
    rr(c, -w / 2, -h / 2, w, h, 10); c.set_source_rgba(*bg, min(1, k)); c.fill_preserve()
    if border:
        c.set_source_rgba(*INK, min(1, k)); c.set_line_width(3); c.stroke()
    c.new_path(); c.move_to(-tw / 2, size * 0.36); c.set_source_rgba(*fg, min(1, k)); c.show_text(s); c.new_path()
    c.restore()
    return w


def badge(c, n, x, y, k, size=86):
    if k <= 0:
        return
    sc = eob(k)
    c.save(); c.translate(x, y); c.scale(sc, sc)
    rr(c, -size / 2, -size / 2, size, size, 14); c.set_source_rgba(*INK, min(1, k)); c.fill()
    c.select_font_face("DejaVu Sans Mono", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size * 0.62)
    e = c.text_extents(str(n)); c.move_to(-e[4] / 2 - e[0], size * 0.22); c.set_source_rgba(*HL, min(1, k)); c.show_text(str(n)); c.new_path()
    c.restore()


def card(c, x, y, w, h, k, fill=(1, 1, 1), shadow=True):
    if k <= 0:
        return
    a = min(1, k)
    if shadow:
        rr(c, x + 6, y + 8, w, h, 14); c.set_source_rgba(*INK, 0.85 * a); c.fill()
    rr(c, x, y, w, h, 14); c.set_source_rgba(*fill, a); c.fill_preserve()
    c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke()


def stroke_line(c, pts, k, col=INK, lw=4, dash=None):
    if k <= 0:
        return
    segs = [math.dist(p, q) for p, q in zip(pts, pts[1:])]; tot = sum(segs) * k
    if dash:
        c.set_dash(dash)
    c.move_to(*pts[0])
    for (p, q), d in zip(zip(pts, pts[1:]), segs):
        if tot <= 0:
            break
        t = min(1, tot / d); c.line_to(p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t); tot -= d
    c.set_source_rgb(*col); c.set_line_width(lw); c.stroke(); c.set_dash([])


def make_bg():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    c.set_source_rgb(*PAPER); c.paint()
    rnd = random.Random(3)
    for i in range(5000):   # paper grain
        c.rectangle(rnd.uniform(0, W), rnd.uniform(0, H), 2, 2); c.set_source_rgba(0, 0, 0, rnd.uniform(0.01, 0.035)); c.fill()
    vg = cairo.RadialGradient(540, 960, 600, 540, 960, 1300)
    vg.add_color_stop_rgba(0, 0, 0, 0, 0); vg.add_color_stop_rgba(1, 0.3, 0.2, 0.1, 0.12)
    c.set_source(vg); c.paint()
    s.flush()
    return s


class Ctx:
    pass


AX, AY, AS = 930, 1545, 0.42   # Aman bottom right (inside the frame, left of the IG buttons column bottom)


def render(ep_id, lang, out, still=None):
    EP = importlib.import_module(f"paper_eps.{ep_id}").EP
    L = EP[lang]; beats = EP["beats"]
    fs, ds = voice_files(EP.get("voice", ep_id), lang)
    assert len(ds) == len(beats), (len(ds), len(beats))
    gap = EP.get("gap", 0.5)
    starts, tt = [], 0.2
    for d in ds:
        starts.append(tt); tt += d + gap
    total = tt + 0.6
    caps = L["cap"]
    words = [word_times(l, d) for l, d in zip(caps, ds)]
    BG = make_bg()
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)

    def draw_at(T):
        b = max(0, sum(1 for s in starts if s <= T) - 1)
        tl = T - starts[b]; D = ds[b] + gap
        f = clamp(tl / D)

        def ws(word, default=0.3, nth=0):
            word = L.get("w", {}).get(word, word)
            seen = 0
            for t0, w in words[b]:
                if w.lower().strip(".,?!:…").startswith(word.lower()):
                    if seen == nth:
                        return t0 / D
                    seen += 1
            return default
        x = Ctx(); x.c, x.T, x.f, x.tl, x.D, x.b, x.ws, x.L, x.lang = c, T, f, tl, D, b, ws, L, lang
        x.hide_aman = False
        x.aman = ["idle", "happy"]; x.after = []
        c.set_source_surface(BG, 0, 0); c.paint()
        # section label (mono, top left) with a tick
        sec = L["sec"][b]
        c.rectangle(LM, 232, 5, 34); c.set_source_rgb(*INK); c.fill()
        mono(c, sec, LM + 20, 258, 24, INK)
        # headline: karaoke, spoken words dark, upcoming grey, key words on a marker
        cur = -1
        for i, (t0, w) in enumerate(words[b]):
            if tl >= t0:
                cur = i
        font(c, 50, "bold")
        xx, yy, lh = LM, 345, 66
        keys = set(k.lower() for k in L.get("keys", {}).get(b, []))
        for i, (t0, w) in enumerate(words[b]):
            ww = c.text_extents(w + " ")[4]
            if xx + c.text_extents(w)[4] > W - LM:
                xx = LM; yy += lh
            on = i <= cur
            if on and w.lower().strip(".,?!:") in keys:
                rr(c, xx - 6, yy - 44, c.text_extents(w)[4] + 12, 58, 6); c.set_source_rgba(*HL, 1); c.fill()
                font(c, 50, "bold")
            c.move_to(xx, yy); c.set_source_rgba(*(INK if on else GREY), 1); c.show_text(w); c.new_path()
            xx += ww
        x.top = yy + 60   # content starts below the headline
        # gentle camera drift on the content area
        c.save()
        z = 1.13 + 0.025 * ease(f)
        c.translate(540, 600); c.scale(z, z); c.translate(-540 + 6 * math.sin(T * 0.7), -600 + 7 * math.sin(T * 1.1))
        beats[b](x)
        c.restore()
        # running red timeline (like an editorial video scrubber)
        prog = T / max(1e-6, total)
        c.move_to(0, 1480); c.line_to(W * prog, 1480); c.set_source_rgb(*RED); c.set_line_width(4); c.stroke()
        c.arc(W * prog, 1480, 9, 0, 2 * math.pi); c.fill()
        c.move_to(LM - 20 + (T * 60) % 40, 300); c.new_path()
        # Aman reacting
        if not x.hide_aman:
            ST.aman(c, AX, AY, AS, pose=x.aman[0], expr=x.aman[1], t=T)
        if not x.hide_aman:
          rr(c, AX - 24, AY - 330 * AS + 30 * AS, 48, 36 * AS * 2, 4); c.set_source_rgba(0.96, 0.95, 0.92, 1); c.fill()
          text(c, "AMAN", AX, AY - 330 * AS + 74 * AS, 16, (0.78, 0.55, 0.08), 1, "bold", "c")
        for fn in x.after:
            fn()
        # progress dots for the numbered reasons (bottom left), like a slide tracker
        n = L.get("dots", 0)
        if n:
            cur_r = L.get("dotmap", {}).get(b, 0)
            for i in range(n):
                cx = LM + 18 + i * 44
                c.arc(cx, 1440, 16, 0, 2 * math.pi)
                c.set_source_rgb(*(HL if i + 1 <= cur_r else PAPER)); c.fill_preserve()
                c.set_source_rgb(*INK); c.set_line_width(2.5); c.stroke()
                mono(c, str(i + 1), cx, 1448, 18, INK, 1, "c")
            mono(c, L.get("dotlabel", ""), LM + n * 44 + 14, 1448, 18, INK, 0.7)
        surf.flush()
        return np.ndarray((H, W, 4), np.uint8, buffer=surf.get_data())

    if still is not None:
        return [draw_at(T).copy() for T in still]
    tmp = tempfile.mkdtemp(); vid = f"{tmp}/v.mp4"; FF = newsreel.ffmpeg()
    pr = subprocess.Popen([FF, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
                           "-pix_fmt", "yuv420p", vid], stdin=subprocess.PIPE)
    for fi in range(int(total * FPS)):
        pr.stdin.write(draw_at(fi / FPS).tobytes())
    pr.stdin.close(); pr.wait()
    import soundfile as sf
    sr = 44100; mix = np.zeros(int(total * sr) + sr)
    for s0, fp in zip(starts, fs):
        w = f"{tmp}/a.wav"
        subprocess.run([FF, "-y", "-loglevel", "error", "-i", fp, "-ar", str(sr), "-ac", "1", w])
        a, _ = sf.read(w, dtype="float32"); i0 = int(s0 * sr); mix[i0:i0 + len(a)] += a[: len(mix) - i0]
    vp = f"{tmp}/voice.wav"; sf.write(vp, mix[: int(total * sr)] / max(1e-6, np.abs(mix).max()) * 0.95, sr)
    mdir = os.path.join(HERE, "media", "music"); tracks = sorted(x for x in os.listdir(mdir) if x.endswith(".mp3"))
    trk = os.path.join(mdir, EP.get("music") or tracks[zlib.crc32((ep_id + lang).encode()) % len(tracks)])
    subprocess.run([FF, "-y", "-loglevel", "error", "-i", vid, "-i", vp, "-stream_loop", "-1", "-i", trk, "-filter_complex",
                    f"[1:a]aresample=44100,asplit=2[v][sc];[2:a]aresample=44100,volume=0.13,afade=t=out:st={total - 1:.2f}:d=1[m0];"
                    f"[m0][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[m];"
                    f"[v][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{total:.2f}",
                    "-movflags", "+faststart", out], check=True)
    print("REEL", out, round(total, 1), "s, music", os.path.basename(trk))


if __name__ == "__main__":
    ep, lang = sys.argv[1], sys.argv[2]
    if sys.argv[3] == "still":
        import cv2
        Ts = [float(v) for v in sys.argv[5:]]
        ims = render(ep, lang, None, still=Ts)
        cv2.imwrite(sys.argv[4], np.hstack([cv2.resize(i[..., :3], (432, 768)) for i in ims]))
    else:
        render(ep, lang, sys.argv[3])

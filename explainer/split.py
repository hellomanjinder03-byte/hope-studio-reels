"""SPLIT: gold vs DXY split screen engine (remake style of @trading.playbook.official Dfme1S_A4j8, owner queued 17 Dec).
Black stage, gold bar and dollar icons on top, two live candle charts side by side (or one full width), one label at a
time, karaoke caption. Episode in split_eps/<id>.py with EP = {"voice": {"en": prefix, "hi": prefix}, "cap": {...},
"hook": {...}, "beats": [fn(x) ...], "labels": {...}}.
python3 split.py <ep> <en|hi> out.mp4   |   python3 split.py <ep> <lang> still out.jpg t1 t2 ...
"""
import importlib, math, os, random, subprocess, sys, tempfile
import numpy as np
import cairocffi as cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import arena as A, depth3d as D3, newsreel

W, H, FPS = 1080, 1920, 30
clamp, ease, eout, eob, seg, rr, text, font, pill = A.clamp, A.ease, A.eout, A.eob, A.seg, A.rr, A.text, A.font, A.pill
GOLD, UP, DN, WHITE, MUTED, INK = A.GOLD, A.UP, A.DN, A.WHITE, A.MUTED, A.INK
TOP, BOT = 590, 1270          # chart area
GAP = 0.35


def series(path, n, seed, noise=0.018):
    """deterministic candles following a piecewise linear path [(u, y)...], y 0..1"""
    rnd = random.Random(seed); out = []; prev = None
    for i in range(n):
        u = i / max(1, n - 1)
        for j in range(len(path) - 1):
            if path[j][0] <= u <= path[j + 1][0]:
                k = (u - path[j][0]) / max(1e-6, path[j + 1][0] - path[j][0]); y = path[j][1] + (path[j + 1][1] - path[j][1]) * k; break
        else:
            y = path[-1][1]
        y += rnd.uniform(-noise, noise)
        o = prev if prev is not None else y - rnd.uniform(-noise, noise)
        c = y; hi = max(o, c) + rnd.uniform(0.004, noise); lo = min(o, c) - rnd.uniform(0.004, noise)
        out.append((o, hi, lo, c)); prev = c
    return out


def candles(c, rect, data, reveal, a=1.0, scale=(0.0, 1.0)):
    x0, y0, x1, y1 = rect; n = len(data)
    if n == 0:
        return []
    cw = (x1 - x0) / n; lo_, hi_ = scale
    Y = lambda v: y1 - (v - lo_) / (hi_ - lo_) * (y1 - y0)
    shown = reveal * n; pts = []
    for i, (o, hi, lo, cl) in enumerate(data):
        k = clamp(shown - i)
        if k <= 0:
            break
        cx = x0 + (i + 0.5) * cw; col = UP if cl >= o else DN
        cl2 = o + (cl - o) * k
        c.set_source_rgba(*col, a); c.set_line_width(max(1.5, cw * 0.12))
        c.move_to(cx, Y(hi if k >= 1 else max(o, cl2))); c.line_to(cx, Y(lo if k >= 1 else min(o, cl2))); c.stroke()
        top, bot = Y(max(o, cl2)), Y(min(o, cl2))
        c.rectangle(cx - cw * 0.34, top, cw * 0.68, max(2, bot - top)); c.fill()
        pts.append((cx, Y(cl2), Y(hi), Y(lo)))
    return pts


def gold_icon(c, x, y, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for dy, dx in ((18, -10), (0, 10)):
        c.move_to(-58 + dx, 22 + dy); c.line_to(58 + dx, 22 + dy); c.line_to(40 + dx, -10 + dy); c.line_to(-40 + dx, -10 + dy); c.close_path()
        g = cairo.LinearGradient(-58, -10, 58, 22); g.add_color_stop_rgba(0, 1.0, 0.86, 0.42, a); g.add_color_stop_rgba(0.5, 0.95, 0.70, 0.18, a); g.add_color_stop_rgba(1, 0.70, 0.46, 0.08, a)
        c.set_source(g); c.fill()
        c.move_to(-40 + dx, -10 + dy); c.line_to(40 + dx, -10 + dy); c.line_to(32 + dx, -22 + dy); c.line_to(-32 + dx, -22 + dy); c.close_path()
        c.set_source_rgba(1, 0.93, 0.62, a); c.fill()
    c.restore()


def dollar_icon(c, x, y, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(-0.18)
    for k in range(3):
        rr(c, -62 + k * 6, -30 - k * 10, 124, 62, 8); c.set_source_rgba(0.13 + 0.06 * k, 0.62 + 0.06 * k, 0.33 + 0.04 * k, a); c.fill()
    rr(c, -50, -42, 100, 38, 6); c.set_source_rgba(1, 1, 1, 0.18 * a); c.set_line_width(2); c.stroke()
    c.arc(-38 + 12, -42, 15, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.9 * a); c.fill()
    text(c, "$", -26, -34, 22, (0.13, 0.55, 0.3), a, "anton")
    c.restore()


def circle(c, x, y, r, k):
    if k <= 0:
        return
    c.set_source_rgba(*DN, 0.95); c.set_line_width(7)
    c.arc(x, y, r, -math.pi / 2, -math.pi / 2 + 2 * math.pi * eout(k)); c.stroke()


def arrow(c, x, y, up, k, size=1.0):
    if k <= 0:
        return
    col = UP if up else DN; s = size * eob(k)
    c.save(); c.translate(x, y); c.scale(s, s if up else -s)
    c.move_to(-18, 50); c.line_to(18, 50); c.line_to(18, 0); c.line_to(42, 0); c.line_to(0, -55); c.line_to(-42, 0); c.line_to(-18, 0); c.close_path()
    c.set_source_rgba(*col, min(1, k)); c.fill(); c.restore()


class X:
    pass


def render(ep, lang, out, still=None):
    EP = importlib.import_module(f"split_eps.{ep}").EP
    fs, ds = D3._voices(EP["voice"][lang])
    tempo = EP.get("tempo", {}).get(lang, 1.0)   # optional speed up of the read (keeps a reel under 45 s without re voicing)
    gap = EP.get("gap", GAP)
    ds = [d / tempo for d in ds]
    caps = EP["cap"][lang]; assert len(caps) == len(ds)
    starts, t = [], 0.3
    for d in ds:
        starts.append(t); t += d + gap
    total = t + 0.6
    words = [A.word_times(l, d) for l, d in zip(caps, ds)]
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    bg = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); b2 = cairo.Context(bg)
    b2.set_source_rgb(0.025, 0.028, 0.045); b2.paint()
    glow = EP.get("glow", {}).get(lang, ((0.9, 0.65, 0.15), (0.1, 0.7, 0.4)))
    for gx, col in ((270, glow[0]), (810, glow[1])):
        g = cairo.RadialGradient(gx, 900, 0, gx, 900, 520); g.add_color_stop_rgba(0, *col, 0.10); g.add_color_stop_rgba(1, *col, 0)
        b2.set_source(g); b2.paint()

    def frame(T):
        b = max(0, sum(1 for s in starts if s <= T) - 1); D = ds[b] + gap; tl = T - starts[b]; f = clamp(tl / D)
        x = X(); x.T, x.b, x.f, x.c, x.lang, x.EP = T, b, f, c, lang, EP
        x.ws = lambda w, nth=0: D3._wfrac(words[b], D, w, nth)
        x.k = lambda a, d=0.08: clamp((f - a) / d)
        # layout: split amount s (0 = gold only, 0.5 = split, 1 = dxy only), eased from the previous beat
        mode = {"gold": 0.0, "split": 0.5, "dxy": 1.0}
        m1 = mode[EP["layout"][b](x) if callable(EP["layout"][b]) else EP["layout"][b]]
        m0 = mode[EP["layout"][b - 1](x) if b and callable(EP["layout"][b - 1]) else (EP["layout"][b - 1] if b else EP["layout"][0])] if b else m1
        s = m0 + (m1 - m0) * ease(clamp(tl / 0.45))
        x.s = s
        # panel rects: gold panel ends at divider, dxy starts there
        div = 60 + (1 - s) * 960 if s >= 0.5 else 60 + (1 - s) * 960
        div = 1020 - s * 960
        x.gold_r = (60 - s * 0 - max(0, s - 0.5) * 2 * 1000, TOP, div - 30 - max(0, s - 0.5) * 2 * 1000, BOT)
        x.dxy_r = (div + 30 + max(0, 0.5 - s) * 2 * 1000, TOP, 1020 + max(0, 0.5 - s) * 2 * 1000, BOT)
        c.set_source_surface(bg, 0, 0); c.paint()
        # icons and names (follow their panel)
        gxc = (x.gold_r[0] + x.gold_r[2]) / 2; dxc = (x.dxy_r[0] + x.dxy_r[2]) / 2
        if EP.get("icons", True):   # an episode may draw its own header instead (Hindi builds, 20 Dec)
            gold_icon(c, gxc, 430, 0.9); text(c, "XAU/USD", gxc, 510, 34, WHITE, 1, "anton")
            dollar_icon(c, dxc, 430, 0.9); text(c, "DXY", dxc, 510, 34, WHITE, 1, "anton")
        if 0.05 < s < 0.95:
            c.set_source_rgba(1, 1, 1, 0.85); c.set_line_width(3); c.move_to(div, 540); c.line_to(div, BOT + 20); c.stroke()
        x.icons = (gxc, dxc)
        alive = EP.get("alive", False)
        if alive:   # constant motion: scrolling chart grid, a scanning price line, a slow breathing zoom on the beat
            off = (T * 40) % 80
            c.set_source_rgba(1, 1, 1, 0.045); c.set_line_width(1.5)
            for gxl in range(-1, 15):
                xx = gxl * 80 - off; c.move_to(xx, TOP - 20); c.line_to(xx, BOT); c.stroke()
            for gyl in range(9):
                yy = TOP + gyl * 85; c.move_to(0, yy); c.line_to(W, yy); c.stroke()
            sy = TOP + (BOT - TOP) * (0.5 + 0.45 * math.sin(T * 0.9))
            g = cairo.LinearGradient(0, sy - 30, 0, sy + 30); g.add_color_stop_rgba(0, *GOLD, 0); g.add_color_stop_rgba(.5, *GOLD, .07); g.add_color_stop_rgba(1, *GOLD, 0)
            c.set_source(g); c.rectangle(0, sy - 30, W, 60); c.fill()
            z = 1 + 0.025 * math.sin(T * 1.3) + 0.03 * ease(f)
            c.save(); c.translate(540, 930 + 8 * math.sin(T * 0.8)); c.scale(z, z); c.translate(-540, -930)
        EP["beats"][b](x)
        if alive:
            c.restore()
        text(c, EP["foot"][lang], 540, BOT + 42, 20, MUTED, 0.85)
        # hook (payoff on frame 1)
        if b == 0:
            for i, (ln, col) in enumerate(zip(EP["hook"][lang], (WHITE, GOLD))):
                sz = 70; font(c, sz, "anton")
                while c.text_extents(ln)[4] > 940:
                    sz -= 4; font(c, sz, "anton")
                w = c.text_extents(ln)[4]
                rr(c, 540 - w / 2 - 24, 200 + i * 92, w + 48, 82, 16); c.set_source_rgba(0.02, 0.02, 0.04, 0.9); c.fill_preserve()
                c.set_source_rgba(*GOLD, 0.6); c.set_line_width(2.5); c.stroke()
                text(c, ln, 540, 264 + i * 92, sz, col, 1, "anton")
        # karaoke caption
        cur = 0
        for i, (t0, w) in enumerate(words[b]):
            if tl >= t0:
                cur = i
        if tl < ds[b] + 0.15:
            s0 = (cur // 4) * 4; chunk = words[b][s0:s0 + 4]
            sz = 54; font(c, sz, "bold"); full = " ".join(w for _, w in chunk)
            while c.text_extents(full)[4] > 820:
                sz -= 2; font(c, sz, "bold")
            tw = c.text_extents(full)[4]; y = 1385
            rr(c, 540 - tw / 2 - 26, y - sz - 6, tw + 52, sz + 34, 22); c.set_source_rgba(0.02, 0.02, 0.05, 0.9); c.fill()
            xx = 540 - tw / 2
            for i, (t0, w) in enumerate(chunk):
                ww = c.text_extents(w + " ")[4]
                c.move_to(xx, y); c.set_source_rgba(*(GOLD if s0 + i == cur else WHITE), 1); c.show_text(w); c.new_path(); xx += ww
        surf.flush()
        return np.ndarray((H, W, 4), np.uint8, buffer=surf.get_data())

    if still is not None:
        return [frame(T).copy() for T in still]
    FF = newsreel.ffmpeg(); tmp = tempfile.mkdtemp()
    import soundfile as sf
    sr = 44100; n = int(total * sr) + sr

    def load(p):
        w = f"{tmp}/a.wav"; af = ["-af", f"atempo={tempo}"] if tempo != 1.0 else []
        subprocess.run([FF, "-y", "-loglevel", "error", "-i", p] + af + ["-ar", str(sr), "-ac", "1", w], check=True)
        return sf.read(w, dtype="float32")[0]
    voice = np.zeros(n, np.float32)
    for s0, fp in zip(starts, fs):
        a = load(fp); i0 = int(s0 * sr); voice[i0:i0 + len(a)] += a[: n - i0]
    voice = voice / max(1e-6, np.abs(voice).max()) * 0.95
    sf.write(f"{tmp}/v.wav", voice[: int(total * sr)], sr)
    mus = EP.get("music")
    if not mus:   # a different library track per reel (crc of the voice prefix), like the other engines
        import zlib
        lib = sorted(f for f in os.listdir(os.path.join(HERE, "media", "music")) if f.endswith(".mp3"))
        mus = lib[zlib.crc32(EP["voice"][lang].encode()) % len(lib)]
    trk = os.path.join(HERE, "media", "music", mus)
    pr = subprocess.Popen([FF, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-i", f"{tmp}/v.wav", "-stream_loop", "-1", "-i", trk, "-filter_complex",
                           f"[1:a]aresample=44100,asplit=2[v][sc];[2:a]aresample=44100,volume=0.12,afade=t=out:st={total - 1:.2f}:d=1[m0];"
                           "[m0][sc]sidechaincompress=threshold=0.02:ratio=8:attack=20:release=350[m];[v][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]",
                           "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "192k", "-t", f"{total:.2f}", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for fi in range(int(total * FPS)):
        pr.stdin.write(frame(fi / FPS).tobytes())
    pr.stdin.close(); pr.wait(); print("REEL", out, round(total, 1), "s")


if __name__ == "__main__":
    ep, lang = sys.argv[1], sys.argv[2]
    if sys.argv[3] == "still":
        import cv2
        ims = render(ep, lang, None, [float(v) for v in sys.argv[5:]])
        cv2.imwrite(sys.argv[4], np.hstack([cv2.resize(i[..., :3], (360, 640)) for i in ims]))
    else:
        render(ep, lang, sys.argv[3])

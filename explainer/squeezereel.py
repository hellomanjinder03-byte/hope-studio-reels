"""Crowd story reel: short squeeze (owner, 16 Dec 2026, remake of the @wot.daily style, our own design).
Price is a gold ball on a staircase of price bars. Buyers push it up from the left, sellers push it down from the right.
python3 squeezereel.py en out.mp4"""
import math, os, subprocess, sys, tempfile, zlib
import numpy as np
import cairocffi as cairo
import crowd as C
import newsreel

FPS = 30
HERE = os.path.dirname(os.path.abspath(__file__))
HANDLE = {"en": "@xauexplained", "hi": "@xauexplainedhindi"}
L = {
    "en": dict(hurry="IN A HURRY (LOTS)", buy="TO BUY", sell="TO SELL", owed="SHORTS STILL TO BUY BACK",
               whale="THE WHALE  100 LOTS", short1="SHORT =", short2="SOLD FIRST, MUST BUY BACK", bet="THE BET: PRICE FALLS",
               owes="OWES", getout="HAS TO GET OUT", buyback="BUYS BACK", squeeze="SHORT SQUEEZE", fails="WHERE IT FAILS",
               nobody="NOBODY LEFT TO BUY", newsell="NEW SELLERS", follow1="Follow", follow2="for the", follow3="next one",
               save="SAVE THIS", send="SEND IT TO A FRIEND", fight="EVERY PRICE IS A FIGHT", losses="SELLERS' LOSS",
               note="Illustration, not live data. Education only."),
    "hi": dict(hurry="JALDI MEIN (LOTS)", buy="BUY", sell="SELL", owed="SHORTS JO ABHI BUY KARENGE",
               whale="WHALE  100 LOTS", short1="SHORT =", short2="PEHLE SELL, BAAD MEIN BUY", bet="UMEED: PRICE GIREGA",
               owes="BAAKI", getout="NIKALNA PADEGA", buyback="WAPAS BUY", squeeze="SHORT SQUEEZE", fails="KAB FAIL HOTA HAI",
               nobody="AB KOI BUYER NAHI", newsell="NAYE SELLERS", follow1="Follow", follow2="karo agle", follow3="ke liye",
               save="SAVE KARO", send="DOST KO BHEJO", fight="HAR PRICE EK LADAAI", losses="SELLERS KA LOSS",
               note="Sirf illustration, live data nahi. Sirf education."),
}
BW, RISE = 100, 52
P = (0.05, 0.07, 0.1)


def E(x):
    return C.ease(x)


def seg(f, a, b):
    return max(0.0, min(1.0, (f - a) / max(1e-6, b - a)))


def X(p):
    return 540 + (p - 100) * BW


def Y(p):
    return 1250 - (p - 100) * RISE


def price(b, f):
    if b == 0:
        return 100 + 0.5 * math.sin(f * 9)
    if b == 1:
        return C.lerp(100, 101.5, E(f))
    if b == 2:
        return C.lerp(101.5, 102, E(seg(f, 0, 0.3))) if f < 0.3 else C.lerp(102, 90, E(seg(f, 0.35, 0.95)))
    if b == 3:
        return 90.0
    if b == 4:
        return C.lerp(90, 103, E(seg(f, 0.05, 0.95)))
    if b == 5:
        return C.lerp(103, 116, seg(f, 0.0, 0.9) ** 1.4)
    if b == 6:
        return 116.0
    if b == 7:
        return C.lerp(116, 104, E(seg(f, 0.45, 0.95)))
    return C.lerp(104, 100, E(seg(f, 0, 0.6)))


def hud(b, f):
    """lots in a hurry to buy, to sell, shorts still to buy back"""
    k = [(10, 10, None), (30, 20, None), (30, 160, None), (30, 160, 160), (120, 160, 150), (290, 160, 0),
         (290, 160, 0), (290, 300, 0), (10, 10, None)]
    a = k[b - 1] if b else k[0]
    z = k[b]
    q = E(seg(f, 0.1, 0.9))
    if b == 2:  # sellers pile in, then the whale
        sell = C.lerp(20, 60, E(seg(f, 0.0, 0.3))) + 100 * E(seg(f, 0.32, 0.45))
        return 30, sell, None
    own = None if z[2] is None else (z[2] if a[2] is None else C.lerp(a[2], z[2], q))
    return C.lerp(a[0], z[0], q), C.lerp(a[1], z[1], q), own


def draw_ball(c, p, alpha=1.0):
    x, y = X(p), Y(p) - 48
    g = cairo.RadialGradient(x - 16, y - 18, 6, x, y, 52)
    g.add_color_stop_rgba(0, 1.0, 0.93, 0.6, alpha); g.add_color_stop_rgba(0.6, *C.GOLD, alpha); g.add_color_stop_rgba(1, *C.GOLD_D, alpha)
    c.set_source(g); c.arc(x, y, 48, 0, 2 * math.pi); c.fill()
    c.set_source_rgba(0.55, 0.38, 0.05, 0.6 * alpha); c.set_line_width(3)
    rot = p * 1.2
    for k in range(3):
        a = rot + k * 2.1
        c.move_to(x + math.cos(a) * 12, y + math.sin(a) * 12); c.line_to(x + math.cos(a) * 44, y + math.sin(a) * 44); c.stroke()
    # price tag on a string
    tag = f"{4000 + (p - 100) * 10:,.0f}"
    c.set_source_rgba(1, 1, 1, 0.6 * alpha); c.set_line_width(2)
    c.move_to(x, y - 48); c.line_to(x - 30, y - 150); c.stroke()
    C.label(c, "PRICE " + tag, x - 30, y - 150, C.GOLD, 34, alpha, anchor="c", font="DejaVu Sans", bg=P)


def draw_stairs(c, p, p0):
    for k in range(78, 126):
        x0 = X(k) - BW / 2 + 4
        top = Y(k)
        col = (0.22, 0.26, 0.34)
        lo, hi = min(p0, p), max(p0, p)
        if lo - 0.5 <= k <= hi + 0.5 and abs(p - p0) > 0.6:
            col = C.GREEN if p > p0 else C.RED
        g = cairo.LinearGradient(0, top, 0, top + 900)
        g.add_color_stop_rgba(0, *col, 0.95); g.add_color_stop_rgba(1, *col, 0.05)
        c.set_source(g); c.rectangle(x0, top, BW - 8, 900); c.fill()
        c.set_source_rgba(1, 1, 1, 0.35); c.rectangle(x0, top, BW - 8, 4); c.fill()
        C.label(c, str(4000 + (k - 100) * 10), x0 + (BW - 8) / 2, top + 40, (0.85, 0.88, 0.95), 18, 0.55, anchor="c", font="DejaVu Sans")


def on_step(pp):
    return Y(round(pp)) - 2


def draw_scene(c, b, f, t, lang, p, p0):
    L_ = L[lang]
    C.background(c)
    draw_stairs(c, p, p0)
    moving_up = b in (4, 5) or (b == 1)
    # ---- buyers (left of the ball, pushing right/up); sellers who bought back take the front spots
    nb = [1, 3, 3, 3, 3 + int(6 * E(seg(f, 0, 0.8))), 9, 9, 9, 3][b]
    done = 0.0
    if b == 4:
        done = E(seg(f, 0.7, 0.9))
    elif b == 5:
        done = 1 + 4 * seg(f, 0.05, 0.6)
    elif b == 6:
        done = 5
    for j in range(nb):
        pj = p - 0.95 - (j + done) * 0.85
        push = b in (0, 1, 4, 5) or (b == 2 and f < 0.3)
        pose = C.blend("push", "push", 0) if push else C.POSES["stand"]
        if push:
            pose = C.blend("push", "run2" if (int(t * 6) + j) % 2 else "run1", 0.25)
        if b == 2 and f >= 0.35:
            pose = C.blend("push", "fall", E(seg(f, 0.35, 0.6)) * 0.5)
        if b == 6:
            pose = C.blend("cheer", "holdup", 0.5 + 0.5 * math.sin(t * 4 + j))
        if b == 7:
            pose = C.POSES["shrug"]
        if j == 0 and push:
            pj = p - 0.75
        C.draw_fig(c, C.Fig(X(pj), on_step(pj), 0.95, C.GREEN, 1), pose)
    # ---- sellers (right of the ball, pushing left/down); during the squeeze they flip one by one
    sellers = [1, 2, 5, 5, 5, 5, 5, 5, 0][b]
    if b == 2:
        sellers = 2 + int(3 * E(seg(f, 0.0, 0.3)))
    flipped = 0
    if b == 4:
        flipped = 1 if f > 0.7 else 0
    if b >= 5:
        flipped = 1 + int(4 * seg(f, 0.05, 0.6)) if b == 5 else 5
    for j in range(sellers):
        if j < flipped and b <= 6:  # bought back: now behind the ball, green, pushing up
            q = 1.0 if (b > 5 or (b == 5 and j > 0 and f > 0.05 + 0.6 * j / 4 + 0.08) or (b == 5 and j == 0) or (b == 4)) else 0.0
            if b == 4:
                q = E(seg(f, 0.7, 0.9))
            pj = C.lerp(p + 0.95 + j * 0.85, p - 0.8 - j * 0.85, q)
            jac = tuple(C.lerp(C.RED[k], C.GREEN[k], q) for k in range(3))
            C.draw_fig(c, C.Fig(X(pj), on_step(pj), 0.95, jac, 1 if q > 0.5 else -1, mood="worried"),
                       C.blend("push", "run1" if (int(t * 6) + j) % 2 else "run2", 0.3))
            if b == 4 and 0.45 < f:
                C.label(c, L_["getout"] if f < 0.75 else L_["buyback"], X(pj), on_step(pj) - 330, C.RED if f < 0.75 else C.GREEN, 26,
                        1.0, anchor="c", font="DejaVu Sans", bg=P)
            continue
        pj = p + 0.95 + j * 0.85
        push = b == 2 or (b == 0)
        pose = C.blend("push", "run1" if (int(t * 6) + j) % 2 else "run2", 0.25) if push else C.POSES["push"]
        mood = "angry" if b < 4 else "worried"
        if b in (3,):
            pose = C.POSES["stand"]; mood = "calm"
        if b == 4:
            pose = C.blend("push", "panic", E(seg(f, 0.2, 0.5)))
        if b == 7:
            continue
        C.draw_fig(c, C.Fig(X(pj), on_step(pj), 0.95, C.RED, -1, mood=mood, ticket=b == 3), pose)
        if b == 3 and f > 0.55 and j == 4:
            C.label(c, f"{L_['owes']} 10 x 6", X(pj) + 40, on_step(pj) - 330, C.RED, 26, min(1, (f - 0.55) * 5), anchor="c", font="DejaVu Sans", bg=P)
    # ---- the whale
    if 2 <= b <= 6:
        wq = E(seg(f, 0.3, 0.45)) if b == 2 else 1.0
        flip = E(seg(f, 0.7, 0.9)) if b == 5 else (1.0 if b == 6 else 0.0)
        pw = C.lerp(p + 2.2 + 5 * (1 - wq), p - 2.6, flip)
        jac = tuple(C.lerp(C.RED[k], C.GREEN[k], flip) for k in range(3))
        face = -1 if flip < 0.5 else 1
        pose = C.POSES["push"] if b in (2, 5) else C.blend("stand", "point", 0.3)
        if b == 4:
            pose = C.blend("stand", "panic", E(seg(f, 0.6, 0.9)))
        C.draw_fig(c, C.Fig(X(pw), on_step(pw), 2.3, jac, face, mood="angry" if b < 4 else "worried", hat=True, alpha=wq), pose)
        if b == 2 and f > 0.35:
            C.label(c, L_["whale"], X(pw), on_step(pw) - 640, C.RED, 30, 1.0, anchor="c", font="DejaVu Sans", bg=P)
        if b == 3 and f > 0.6:
            C.label(c, f"{L_['owes']} 100", X(pw), on_step(pw) - 640, C.RED, 30, 1.0, anchor="c", font="DejaVu Sans", bg=P)
        if b == 5 and f > 0.72:
            C.label(c, L_["buyback"] + "  100", X(pw), on_step(pw) - 640, C.GREEN, 30, 1.0, anchor="c", font="DejaVu Sans", bg=P)
    # ---- new sellers in the "where it fails" beat
    if b == 7:
        for j in range(4):
            q = E(seg(f, 0.15, 0.5))
            pj = p + 0.95 + j * 0.85 + 6 * (1 - q)
            C.draw_fig(c, C.Fig(X(pj), on_step(pj), 0.95, C.RED, -1, mood="angry"),
                       C.blend("push", "run1" if (int(t * 6) + j) % 2 else "run2", 0.3))
        if f > 0.3:
            C.label(c, L_["newsell"], X(p + 2.5), on_step(p + 2.5) - 330, C.RED, 28, 1.0, anchor="c", font="DejaVu Sans", bg=P)
    draw_ball(c, p)


def camera(b, f, p):
    fx, fy = X(p) + 40, Y(p) - 160
    if b == 0:
        return 1.25, fx, fy
    if b == 3:
        q = E(seg(f, 0, 0.25)); return C.lerp(1.0, 0.85, q), fx + 60 * q, fy - 140 * q
    if b == 6:
        q = E(seg(f, 0, 0.4)); return C.lerp(1.0, 0.72, q), fx - 250 * q, fy + 200 * q
    return 1.0, fx, fy


def voice_durs(lang):
    fs = [os.path.join(HERE, "media", "gold_voice", f"crowd_squeeze_{lang}_{i}.mp3") for i in range(9)]
    ds = []
    for f in fs:
        out = subprocess.run([newsreel.ffmpeg(), "-i", f], capture_output=True, text=True).stderr
        hms = out.split("Duration: ")[1].split(",")[0].split(":")
        ds.append(float(hms[0]) * 3600 + float(hms[1]) * 60 + float(hms[2]))
    return fs, ds


def render(lang, out, still=None):
    fs, ds = voice_durs(lang)
    gap = 0.3
    starts, tt = [], 0.25
    for d in ds:
        starts.append(tt); tt += d + gap
    total = tt + 0.6
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, C.W, C.H)
    cx = cairo.Context(surf)
    L_ = L[lang]
    pstart = [price(b, 0.0) for b in range(9)]

    def draw_at(T):
        b = max(0, sum(1 for s in starts if s <= T) - 1)
        D = ds[b] + gap
        f = max(0.0, min(1.0, (T - starts[b]) / D))
        p = price(b, f)
        z, fx, fy = camera(b, f, p)
        cx.save(); cx.translate(540, 1020); cx.scale(z, z); cx.translate(-fx, -fy)
        draw_scene(cx, b, f, T, lang, p, pstart[b])
        cx.restore()
        if b == 7:
            surf.flush()
            arr = np.ndarray((C.H, C.W, 4), np.uint8, buffer=surf.get_data())
            g = arr[..., :3].mean(axis=2)
            for ch in range(3):
                arr[..., ch] = (arr[..., ch] * 0.45 + g * 0.55).astype(np.uint8)
            surf.mark_dirty()
        # scoreboard
        buy, sell, owed = hud(b, f)
        h = 200 if owed is not None else 150
        cx.set_source_rgba(0.03, 0.04, 0.07, 0.92); C._rr(cx, 30, 150, 470, h, 18); cx.fill()
        cx.set_source_rgba(1, 1, 1, 0.25); cx.set_line_width(2); C._rr(cx, 30, 150, 470, h, 18); cx.stroke()
        C.label(cx, L_["hurry"], 265, 185, (0.8, 0.82, 0.88), 22, 1.0, anchor="c", font="DejaVu Sans")
        C.label(cx, L_["buy"], 140, 218, C.GREEN, 18, 1.0, anchor="c", font="DejaVu Sans")
        C.label(cx, L_["sell"], 390, 218, C.RED, 18, 1.0, anchor="c", font="DejaVu Sans")
        C.label(cx, f"{buy:,.0f}", 140, 280, C.GREEN, 58, 1.0, anchor="c", font="DejaVu Sans")
        C.label(cx, "vs", 265, 272, (0.7, 0.72, 0.78), 26, 1.0, anchor="c", font="DejaVu Sans")
        C.label(cx, f"{sell:,.0f}", 390, 280, C.RED, 58, 1.0, anchor="c", font="DejaVu Sans")
        if owed is not None:
            C.label(cx, f"{L_['owed']}  {owed:,.0f}", 265, 330, (0.95, 0.95, 0.98), 20, 1.0, anchor="c", font="DejaVu Sans")
        # beat titles (top right / middle, clear of the board)
        a = min(1.0, f * D / 0.3)
        if b == 0:
            C.label(cx, L_["fight"], 540, 470, C.WHITE, 44, a, anchor="c", bg=P)
        if b == 1:
            C.label(cx, L_["save"], 540, 470, C.GOLD, 56, a, anchor="c", bg=P)
            C.label(cx, L_["send"], 540, 545, C.WHITE, 32, min(1, (f * D - 0.4) / 0.3), anchor="c")
        if b == 3:
            C.label(cx, L_["short1"], 540, 470, C.RED, 60, a, anchor="c", bg=P)
            C.label(cx, L_["short2"], 540, 550, C.WHITE, 34, min(1, (f - 0.2) * 5), anchor="c")
        if b == 6:
            cx.save(); cx.translate(540, 520); cx.rotate(math.radians(-8))
            s_ = C.eob(seg(f, 0.2, 0.5))
            if s_ > 0:
                cx.scale(s_, s_)
                C.label(cx, L_["squeeze"], 0, 0, C.RED, 76, 1.0, anchor="c", font="DejaVu Sans", bg=(1, 1, 1))
            cx.restore()
        if b == 7:
            C.label(cx, L_["fails"], 540, 470, C.RED, 56, a, anchor="c", bg=P)
            if f > 0.3:
                C.label(cx, L_["nobody"], 540, 550, C.WHITE, 34, min(1, (f - 0.3) * 5), anchor="c")
        if b == 8:
            C.label(cx, L_["follow1"] + " " + L_["follow2"], 540, 470, C.WHITE, 56, a, anchor="c", font="DejaVu Sans")
            C.label(cx, L_["follow3"], 540, 545, C.GREEN, 56, a, anchor="c", font="DejaVu Sans")
        C.label(cx, L_["note"], 540, 1840, (0.7, 0.72, 0.78), 22, 1.0, anchor="c", font="DejaVu Sans", bold=False)
        C.label(cx, HANDLE[lang], 540, 1878, (0.85, 0.86, 0.9), 24, 1.0, anchor="c", font="DejaVu Sans")
        surf.flush()
        return np.ndarray((C.H, C.W, 4), np.uint8, buffer=surf.get_data())

    if still is not None:
        return [draw_at(T).copy() for T in still], starts, ds
    tmp = tempfile.mkdtemp()
    vid = f"{tmp}/v.mp4"
    FF = newsreel.ffmpeg()
    pr = subprocess.Popen([FF, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{C.W}x{C.H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                           "-pix_fmt", "yuv420p", vid], stdin=subprocess.PIPE)
    for fi in range(int(total * FPS)):
        pr.stdin.write(draw_at(fi / FPS).tobytes())
    pr.stdin.close(); pr.wait()
    import soundfile as sf
    sr = 44100
    mix = np.zeros(int(total * sr) + sr)
    for s0, fpath in zip(starts, fs):
        w = f"{tmp}/a.wav"
        subprocess.run([FF, "-y", "-loglevel", "error", "-i", fpath, "-ar", str(sr), "-ac", "1", w])
        a, _ = sf.read(w, dtype="float32")
        i0 = int(s0 * sr); mix[i0:i0 + len(a)] += a[: len(mix) - i0]
    vp = f"{tmp}/voice.wav"; sf.write(vp, mix[: int(total * sr)] / max(1e-6, np.abs(mix).max()) * 0.95, sr)
    mdir = os.path.join(HERE, "media", "music")
    lib = sorted(x for x in os.listdir(mdir) if x.endswith(".mp3"))
    trk = os.path.join(mdir, lib[zlib.crc32(b"crowd_squeeze") % len(lib)])
    subprocess.run([FF, "-y", "-loglevel", "error", "-i", vid, "-i", vp, "-stream_loop", "-1", "-i", trk, "-filter_complex",
                    f"[1:a]aresample=44100,asplit=2[v][sc];[2:a]aresample=44100,volume=0.16,afade=t=out:st={total - 1:.2f}:d=1[m0];"
                    f"[m0][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[m];"
                    f"[v][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{total:.2f}",
                    "-movflags", "+faststart", out], check=True)
    print("REEL", out, round(total, 1), "s, music", os.path.basename(trk))
    import teaser
    print(teaser.make_teaser(out, lang))


if __name__ == "__main__":
    render(sys.argv[1], sys.argv[2])

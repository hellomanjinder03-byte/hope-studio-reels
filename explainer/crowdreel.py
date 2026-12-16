"""Crowd story reel v2: ceiling to floor, acted out line by line like the @wot.daily reference
(owner, 16 Dec 2026: "the movements must follow the explanation"). Our own design: gold coin head = price.
python3 crowdreel.py ceiling en out.mp4"""
import math, os, subprocess, sys, tempfile, zlib
import numpy as np
import cairocffi as cairo
import crowd as C
import goldreel as G
import newsreel

FPS = 30
HERE = os.path.dirname(os.path.abspath(__file__))
HANDLE = {"en": "@xauexplained", "hi": "@xauexplainedhindi"}
L = {
    "en": dict(res="RESISTANCE", sup="SUPPORT", sellers="SELLERS", buyers="BUYERS", price="PRICE", buyback="BUY BACK",
               missed="MISSED THE MOVE", whatif="WHAT IF", failed="BREAKOUT FAILED", save="SAVE THIS",
               send="SEND IT TO A FRIEND", end1="YESTERDAY'S CEILING,", end2="TODAY'S FLOOR.", losing="SELLERS LOSING",
               note="Illustration, not live data. Education only."),
    "hi": dict(res="RESISTANCE", sup="SUPPORT", sellers="SELLERS", buyers="BUYERS", price="PRICE", buyback="WAPAS BUY",
               missed="MOVE MISS HUA", whatif="AGAR", failed="BREAKOUT FAIL", save="SAVE KARO",
               send="DOST KO BHEJO", end1="KAL KI CEILING,", end2="AAJ KA FLOOR.", losing="SELLERS LOSS MEIN",
               note="Sirf illustration, live data nahi. Sirf education."),
}
BEAM, GROUND = 1000, 1420          # bar height and the floor below (the crowd there can hold the bar up)
LEDGE_X1, BEAM_X0, BEAM_X1 = 400, 360, 690
WALL_X0 = 690                     # rock wall between the story and the chart
HX = 600                          # hero's lane
PATH = [{"start": 100}, {"n": 4, "to": 102.9, "noise": 0.15}, {"n": 3, "to": 101.4, "noise": 0.12},
        {"n": 3, "to": 102.95, "noise": 0.12}, {"n": 2, "to": 101.9, "noise": 0.1}, {"n": 2, "to": 102.6, "noise": 0.1},
        {"n": 5, "to": 105.3, "noise": 0.12, "name": "brk"}, {"n": 4, "to": 105.6, "noise": 0.12},
        {"n": 4, "to": 103.15, "noise": 0.1, "name": "retest"}, {"n": 4, "to": 104.6, "noise": 0.12},
        {"n": 4, "to": 107.0, "noise": 0.15, "name": "end"}]
KEND = [5, 8, 14, 19, 21, 23, 31, 31, 35]
LEVEL = 103.0
P = (0.05, 0.07, 0.1)


def E(x):
    return C.ease(x)


def seg(f, a, b):
    return max(0.0, min(1.0, (f - a) / max(1e-6, b - a)))


def hero(b, f, t):
    """hero (price) state: x, feet y, pose, mood, rotation"""
    top_y = BEAM + 330
    if b == 0:  # jumps, bonks the bar, drops back
        if f < 0.25:
            return HX, GROUND, C.blend("stand", "crouch", seg(f, 0.05, 0.25)), "angry", 0
        if f < 0.5:
            q = E(seg(f, 0.25, 0.5)); return HX, C.lerp(GROUND, top_y, q), C.blend("crouch", "jump", q), "angry", 0
        q = E(seg(f, 0.5, 0.85)); return HX, C.lerp(top_y, GROUND, q), C.blend("jump", "stand", q), "worried", 0
    if b == 1:
        return HX, GROUND, C.blend("stand", "shrug", 0.5 + 0.5 * math.sin(t * 3)), "worried", 0
    if b == 2:  # two more tries, a seller shoves him back down each time
        for a0, a1, a2 in ((0.0, 0.18, 0.36), (0.40, 0.58, 0.76)):
            if a0 <= f < a1:
                q = E(seg(f, a0, a1)); return HX, C.lerp(GROUND, top_y, q), C.blend("crouch", "jump", q), "angry", 0
            if a1 <= f < a2:
                q = E(seg(f, a1, a2)); return HX, C.lerp(top_y, GROUND, q), C.blend("fall", "stand", q), "worried", (1 - q) * -25
        return HX, GROUND, C.blend("stand", "crouch", seg(f, 0.8, 1)), "angry", 0
    if b == 3:  # buyers launch him up through the bar
        if f < 0.4:
            return HX, GROUND, C.blend("stand", "crouch", seg(f, 0.2, 0.4)), "calm", 0
        q = E(seg(f, 0.4, 0.85)); y = C.lerp(GROUND, 700, q)
        return C.lerp(HX, HX + 40, q), y, C.blend("jump", "climb", q), "calm", 360 * q
    if b in (4, 5):  # clinging to the wall above, climbing higher
        y = C.lerp(700, 640, f) if b == 4 else C.lerp(640, 600, f)
        return HX + 40, y, C.POSES["climb"] if int(t * 4) % 2 else C.blend("climb", "jump", 0.3), "calm", 0
    if b == 6:  # drops back to test the bar, lands, it holds
        if f < 0.33:
            q = E(seg(f, 0, 0.33)); return HX + 40, C.lerp(600, BEAM - 11, q), C.blend("climb", "jump", q), "worried", 0
        return HX + 40, BEAM - 11, C.blend("crouch", "cheer", E(seg(f, 0.4, 0.7))), "calm", 0
    if b == 7:  # what if: the bar breaks and he falls through
        if f < 0.3:
            return HX + 40, BEAM - 11, C.POSES["stand"], "worried", 0
        q = E(seg(f, 0.3, 0.6)); return HX + 40, C.lerp(BEAM - 11, GROUND, q), C.POSES["fall"], "worried", -40 * q
    q = E(seg(f, 0.15, 0.9))  # end: from the floor up to the next ceiling
    return HX + 40, C.lerp(BEAM - 11, 820, q), C.blend("stand", "climb", min(1, q * 3)), "calm", 0


def camera(b, f):
    if b == 0:
        return (C.lerp(1.6, 1.5, f), 470, 1130)
    if b == 1:
        q = E(f); return (C.lerp(1.5, 1.0, q), C.lerp(470, 540, q), C.lerp(1130, 960, q))
    if b == 4:
        q = E(seg(f, 0.0, 0.2)) - E(seg(f, 0.85, 1.0))
        return (C.lerp(1.0, 1.5, q), C.lerp(540, 300, q), C.lerp(960, 950, q))
    if b == 8:
        q = E(seg(f, 0.3, 1.0)); return (C.lerp(1.0, 0.94, q), 540, C.lerp(960, 920, q))
    return (1.0, 540, 960)


def sparks(c, x, y, q):
    if 0 < q < 1:
        c.set_source_rgba(*C.GOLD, 1 - q); c.set_line_width(6)
        for a_ in range(0, 360, 30):
            r0, r1 = 20 + q * 50, 60 + q * 90
            c.move_to(x + math.cos(math.radians(a_)) * r0, y + math.sin(math.radians(a_)) * r0)
            c.line_to(x + math.cos(math.radians(a_)) * r1, y + math.sin(math.radians(a_)) * r1); c.stroke()


def draw_stage(c, b, f, t, lang):
    L_ = L[lang]
    whatif = b == 7
    sup = (b >= 6 and not whatif)
    C.background(c)
    C.ledge(c, -60, WALL_X0, GROUND, depth=1000)
    C.ledge(c, -60, LEDGE_X1, BEAM, depth=GROUND - BEAM + 10)
    c.set_source_rgb(0.08, 0.09, 0.13); c.rectangle(WALL_X0, -600, 90, 3000); c.fill()
    c.set_source_rgba(0.85, 0.88, 0.95, 0.55); c.set_line_width(3)
    c.move_to(WALL_X0, -600)
    for k, yy in enumerate(range(-600, 2400, 26)):
        c.line_to(WALL_X0 + (7 if k % 2 else -6), yy)
    c.stroke()
    # the bar
    bend = 18 * math.exp(-(f - 0.33) * 12) * math.sin((f - 0.33) * 40) if (b == 6 and f > 0.33) else 0.0
    if whatif and f > 0.3:
        q = E(seg(f, 0.3, 0.55)); mid = (BEAM_X0 + BEAM_X1) / 2
        for side in (-1, 1):
            c.save(); c.translate(mid, BEAM); c.rotate(math.radians(side * 35 * q))
            x0, x1 = (BEAM_X0 - mid, -4) if side < 0 else (4, BEAM_X1 - mid)
            C.beam(c, x0, x1, 0, col=C.STEEL); c.restore()
    else:
        c.save(); c.translate(0, bend)
        C.beam(c, BEAM_X0, BEAM_X1, BEAM, col=C.GREEN if sup else C.STEEL, glow=1.0 if sup else 0.0)
        c.restore()
    if b == 8:
        C.beam(c, BEAM_X0 + 80, BEAM_X1, 560, col=C.STEEL, alpha=E(seg(f, 0.2, 0.5)))
    if b == 0:
        sparks(c, HX, BEAM + 14, seg(f, 0.48, 0.75))
    if b == 2:
        sparks(c, HX, BEAM + 14, seg(f, 0.16, 0.34)); sparks(c, HX, BEAM + 14, seg(f, 0.56, 0.74))
    if b == 3:
        sparks(c, HX + 20, BEAM, seg(f, 0.55, 0.8))
    # gold trail = the price line, drawn by the hero's head
    if b <= 5:
        trail = []
        for bb in range(0, min(b, 3) + 1):
            for k in range(25):
                ff = k / 24 if bb < b else f * k / 24
                if bb == 3:
                    ff = min(ff, 0.6)
                x, y, _, _, _ = hero(bb, ff, t)
                trail.append((x, y - 280))
        trail = trail[-170:]
        c.set_source_rgba(*C.GOLD, 0.8 * (1 - seg(f, 0, 1) if b == 5 else 1)); c.set_line_width(5); c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.move_to(*trail[0])
        for p_ in trail[1:]:
            c.line_to(*p_)
        c.stroke()
    # sellers on the cliff with sell slips; 3 flip green and step onto the bar, 1 stays (greyed)
    for j, x in enumerate([60, 150, 240, 330]):
        jac, mood, pose, y, alpha, ticket = C.RED, "angry", C.POSES["ticket"], BEAM - 11, 1.0, True
        if b in (0, 1):
            pose = C.blend("ticket", "point", 0.5 + 0.5 * math.sin(t * 4 + j))
        if b == 2:
            if j == 3:
                x = C.lerp(330, 520, E(seg(f, 0.0, 0.12)))
                push = max(seg(f, 0.14, 0.22) - seg(f, 0.3, 0.38), seg(f, 0.54, 0.62) - seg(f, 0.7, 0.78))
                pose = C.blend("ticket", "pushdn", push)
            else:
                pose = C.blend("ticket", "point", 0.5 + 0.5 * math.sin(t * 5 + j))
        if b == 3:
            if j == 3:
                x = 520
            pose = C.blend("ticket", "panic", E(seg(f, 0.55, 0.8))); mood = "worried"
        if b >= 4:
            stays = j == 0
            q = E(seg(f, 0.45, 0.9)) if b == 4 else 1.0
            if b == 4 and f < 0.45:
                pose, mood = C.blend("panic", "panic", 0), "worried"
                y = BEAM - 11 - 10 * abs(math.sin(t * 9 + j))
            elif stays:
                jac, alpha, mood, ticket, pose = C.RED, 0.4, "worried", False, C.POSES["sad"]
            else:
                jac = tuple(C.lerp(C.RED[k], C.GREEN[k], min(1, q * 2.5)) for k in range(3))
                ticket, mood = False, "calm"
                x = C.lerp(520 if j == 3 else x, [0, 420, 500, 575][j], q)
                pose = C.walk_pose(t * 10 + j) if q < 0.98 else C.blend("holdup", "cheer", 0.5 + 0.5 * math.sin(t * 4 + j))
        if whatif and f > 0.3 and j != 0:
            y = C.lerp(BEAM - 11, GROUND, E(seg(f, 0.3, 0.6))); pose, mood = C.POSES["fall"], "worried"
        C.draw_fig(c, C.Fig(x, y, 1.3, jac, 1, mood=mood, alpha=alpha, ticket=ticket), pose)
    # buyers run in on the floor, launch the hero, then hold the bar up from below
    if b >= 3:
        for j, x in enumerate([410, 505, 600]):
            if b == 3:
                q = E(seg(f, 0.0, 0.35)); xx = C.lerp(-120 - j * 90, x, q)
                if q < 0.98:
                    pose = C.run_pose(t * 12 + j)
                else:
                    pose = C.blend("crouch", "holdup", E(seg(f, 0.38, 0.5)))
            else:
                xx = x
                pose = C.POSES["holdup"] if b in (6, 8) else C.blend("stand", "cheer", 0.5 + 0.5 * math.sin(t * 3 + j))
                if whatif:
                    pose = C.POSES["holdup"] if f < 0.3 else C.POSES["fall"]
            C.draw_fig(c, C.Fig(xx, GROUND, 1.3 if b == 3 else 1.52, C.GREEN, 1), pose)
    # latecomers run along the cliff (missed the move)
    if b >= 5:
        for j in range(2):
            q = 1.0 if b > 5 else E(seg(f, 0.0, 0.8))
            x = C.lerp(-160 - j * 110, 160 + j * 90, q)
            pose = C.run_pose(t * 12 + j) if q < 0.98 else C.blend("holdup", "cheer", 0.5 + 0.5 * math.sin(t * 4 + j + 2))
            y = BEAM - 11
            if whatif and f > 0.3:
                y = C.lerp(BEAM - 11, GROUND, E(seg(f, 0.3, 0.6))); pose = C.POSES["fall"]
            C.draw_fig(c, C.Fig(x, y, 1.3, C.GREEN, 1), pose)
    x, y, pose, mood, rot = hero(b, f, t)
    C.draw_fig(c, C.Fig(x, y, 1.4, face=-1, hero=True, mood=mood, rot=rot), pose, glow=0.5)
    if b < 3:
        C.label(c, L_["price"], x - 80, y - 200, C.GOLD, 32, 1.0, anchor="r")


def voice_durs(lang):
    fs = [os.path.join(HERE, "media", "gold_voice", f"crowd_ceiling_{lang}_{i}.mp3") for i in range(9)]
    ds = []
    for f in fs:
        out = subprocess.run([newsreel.ffmpeg(), "-i", f], capture_output=True, text=True).stderr
        hms = out.split("Duration: ")[1].split(",")[0].split(":")
        ds.append(float(hms[0]) * 3600 + float(hms[1]) * 60 + float(hms[2]))
    return fs, ds


def render(lang, out, still=None):
    candles, meta = G.path_candles(PATH, seed=5)
    st = C.Strip(candles, x0=800, x1=1055, y0=0, y1=0, lo=99.0, hi=108.0)
    st.win = 12
    def wy(p):
        return BEAM - (p - LEVEL) / 4.0 * 400.0 if p >= LEVEL else GROUND - (p - 100.0) / 3.0 * (GROUND - BEAM)
    fs, ds = voice_durs(lang)
    gap = 0.3
    starts, tt = [], 0.25
    for d in ds:
        starts.append(tt); tt += d + gap
    total = tt + 0.6
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, C.W, C.H)
    cx = cairo.Context(surf)
    L_ = L[lang]

    def draw_at(T):
        b = max(0, sum(1 for s in starts if s <= T) - 1)
        D = ds[b] + gap
        f = max(0.0, min(1.0, (T - starts[b]) / D))
        kk = C.lerp(KEND[b - 1] if b else 0.0, KEND[b], E(seg(f, 0.0, 0.85)))
        z, fx, fy = camera(b, f)
        cx.save(); cx.translate(540, 960); cx.scale(z, z); cx.translate(-fx, -fy)
        draw_stage(cx, b, f, T, lang)
        cx.restore()
        st.y = lambda p: 960 + (wy(p) - fy) * z
        st.draw(cx, kk)
        sup = b >= 6 and b != 7
        lc = C.GREEN if sup else C.RED
        cx.set_source_rgba(*lc, 0.95); cx.set_line_width(4)
        cx.move_to(790, st.y(LEVEL)); cx.line_to(1066, st.y(LEVEL)); cx.stroke()
        C.label(cx, L_["sup"] if sup else L_["res"], 1060, st.y(LEVEL) + 40, lc, 24, 1.0, anchor="r")
        if b == 7 and f > 0.35:
            q = seg(f, 0.35, 0.7)
            for k in range(3):
                if q > k / 3:
                    cx.set_source_rgba(*C.RED, 0.95); cx.rectangle(990 + k * 22, st.y(LEVEL) - 20 + k * 45, 15, 60); cx.fill()
        if b == 7:  # grey "what if" world (labels stay in colour)
            surf.flush()
            arr = np.ndarray((C.H, C.W, 4), np.uint8, buffer=surf.get_data())
            g = arr[..., :3].mean(axis=2)
            for ch in range(3):
                arr[..., ch] = (arr[..., ch] * 0.15 + g * 0.85).astype(np.uint8)
            surf.mark_dirty()
        a = min(1.0, f * D / 0.3)
        if b == 0:
            C.label(cx, "CEILING  >  FLOOR", 400, 1540, C.WHITE, 50, a, anchor="c", bg=P)
        if b == 1:
            C.label(cx, L_["save"], 400, 1540, C.GOLD, 56, a, anchor="c", bg=P)
            C.label(cx, L_["send"], 400, 1620, C.WHITE, 34, min(1, (f * D - 0.4) / 0.3), anchor="c")
        if b == 2:
            C.label(cx, L_["sellers"], 40, 330, C.RED, 40, a, bg=P)
            if f > 0.6:
                C.label(cx, L_["res"], 40, 410, C.RED, 46, min(1, (f - 0.6) * 6), bg=P)
        if b == 3:
            C.label(cx, L_["buyers"], 40, 330, C.GREEN, 40, a, bg=P)
        if b == 4:
            C.label(cx, L_["losing"] if f < 0.45 else L_["buyback"], 40, 330, C.RED if f < 0.45 else C.GREEN, 46, 1.0, bg=P)
        if b == 5:
            C.label(cx, L_["missed"], 40, 330, C.GREEN, 46, a, bg=P)
        if b == 6 and f > 0.55:
            C.label(cx, L_["sup"], 40, 330, C.GREEN, 56, min(1, (f - 0.55) * 6), bg=P)
        if b == 7:
            C.label(cx, L_["whatif"], 40, 330, C.WHITE, 46, a)
            if f > 0.55:
                C.label(cx, L_["failed"], 40, 410, C.RED, 46, min(1, (f - 0.55) * 6), bg=P)
        if b == 8:
            C.label(cx, L_["end1"], 40, 320, C.WHITE, 38, a)
            C.label(cx, L_["end2"], 40, 390, C.GREEN, 52, min(1, (f * D - 0.5) / 0.3))
        C.label(cx, L_["note"], 390, 1840, (0.7, 0.72, 0.78), 22, 1.0, anchor="c", font="DejaVu Sans", bold=False)
        C.label(cx, HANDLE[lang], 390, 1878, (0.85, 0.86, 0.9), 24, 1.0, anchor="c", font="DejaVu Sans")
        surf.flush()
        return np.ndarray((C.H, C.W, 4), np.uint8, buffer=surf.get_data())

    if still is not None:
        return [(draw_at(T).copy()) for T in still], starts, ds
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
    trk = os.path.join(mdir, lib[zlib.crc32(b"crowd_ceiling") % len(lib)])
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
    render(sys.argv[2], sys.argv[3])

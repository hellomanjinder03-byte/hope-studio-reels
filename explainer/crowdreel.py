"""Crowd story reel: ceiling to floor (owner, 16 Dec 2026, remake of the @wot.daily style with our own design).
python3 crowdreel.py ceiling en out.mp4
The coin head "price" climbs a ladder whose height follows the candle strip on the right."""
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
               send="SEND IT TO A FRIEND", end1="YESTERDAY'S CEILING,", end2="TODAY'S FLOOR.",
               note="Illustration, not live data. Education only."),
    "hi": dict(res="RESISTANCE", sup="SUPPORT", sellers="SELLERS", buyers="BUYERS", price="PRICE", buyback="WAPAS BUY",
               missed="MOVE MISS HUA", whatif="AGAR", failed="BREAKOUT FAIL", save="SAVE KARO",
               send="DOST KO BHEJO", end1="KAL KI CEILING,", end2="AAJ KA FLOOR.",
               note="Sirf illustration, live data nahi. Sirf education."),
}

GROUND, BEAM, LADX = 1500, 900, 640
PATH = [{"start": 100}, {"n": 4, "to": 102.9, "noise": 0.15}, {"n": 3, "to": 101.4, "noise": 0.12},
        {"n": 3, "to": 102.95, "noise": 0.12}, {"n": 2, "to": 101.9, "noise": 0.1}, {"n": 2, "to": 102.6, "noise": 0.1},
        {"n": 5, "to": 105.3, "noise": 0.12, "name": "brk"}, {"n": 4, "to": 105.6, "noise": 0.12},
        {"n": 4, "to": 103.15, "noise": 0.1, "name": "retest"}, {"n": 4, "to": 104.6, "noise": 0.12},
        {"n": 4, "to": 107.0, "noise": 0.15, "name": "end"}]
# candles shown by the END of each beat (9 beats)
KEND = [8, 10, 14, 19, 21, 23, 31, 31, 35]
LEVEL = 103.0


def hero_y(p, broken):
    if not broken:
        return GROUND - (min(p, LEVEL) - 100.0) / 3.0 * 300.0
    return BEAM - max(0.0, p - LEVEL) / 4.0 * 330.0


def voice_durs(lang):
    fs = [os.path.join(HERE, "media", "gold_voice", f"crowd_ceiling_{lang}_{i}.mp3") for i in range(9)]
    ds = []
    for f in fs:
        out = subprocess.run([newsreel.ffmpeg(), "-i", f], capture_output=True, text=True).stderr
        hms = out.split("Duration: ")[1].split(",")[0].split(":")
        ds.append(float(hms[0]) * 3600 + float(hms[1]) * 60 + float(hms[2]))
    return fs, ds


def frame(c, lang, b, lt, D, kk, st, candles, brk_i, T):
    t = T
    L_ = L[lang]
    whatif = b == 7
    C.background(c, 0.75 if whatif else 1.0)
    # candles visible and current price
    i_cur = max(0, min(len(candles) - 1, int(math.ceil(kk)) - 1))
    o, hh, ll, cl = candles[i_cur]
    f = kk - int(kk)
    p = o + (cl - o) * (f if int(kk) == i_cur else 1.0)
    broken = kk > brk_i + 0.2
    # ground and the sellers' shelf (the beam rests on it)
    C.ledge(c, -10, 760, GROUND, depth=500)
    # ladder
    c.set_source_rgba(0.55, 0.45, 0.30, 0.9); c.set_line_width(7)
    for x in (LADX - 36, LADX + 36):
        c.move_to(x, GROUND); c.line_to(x, 330); c.stroke()
    c.set_line_width(5)
    for y in range(GROUND - 40, 340, -60):
        c.move_to(LADX - 36, y); c.line_to(LADX + 36, y); c.stroke()
    # beam colour: red while resistance, green once it holds as support
    sup = b >= 6 and not whatif
    bcol = C.GREEN if sup else C.STEEL
    crack = 1.0 if (whatif and lt > D * 0.45) else 0.0
    C.beam(c, 30, 720, BEAM, col=bcol, glow=1.0 if sup else 0.0, crack=crack)
    # chart strip (level line at the beam's height)
    st.draw(c, kk)
    lc = C.GREEN if sup else C.RED
    c.set_source_rgba(*lc, 0.95); c.set_line_width(4)
    c.move_to(720, BEAM); c.line_to(1066, BEAM); c.stroke()
    C.label(c, L_["sup"] if sup else L_["res"], 60, BEAM + 62, lc, 34, bg=(0.05, 0.07, 0.1))
    # --- sellers on the beam: angry red, later flip to green and buy back
    sellers_x = [70, 175, 280, 385]
    flip = 0.0 if b < 4 else (ease_t(lt / max(0.6, D * 0.5)) if b == 4 else 1.0)
    for j, x in enumerate(sellers_x):
        jac = tuple(C.lerp(C.RED[q], C.GREEN[q], flip) for q in range(3))
        if b <= 2:
            bump = abs(math.sin(t * 5 + j)) if (b == 2 or (b == 0 and lt > D * 0.4)) else 0.0
            pose = C.blend("point", "pushdn", bump) if j % 2 else C.blend("pushdn", "point", bump)
            mood = "angry"
        elif b == 3:
            pose = C.blend("pushdn", "shrug", C.ease(lt / 0.6)); mood = "worried"
        elif whatif and lt > D * 0.45:
            pose = C.blend("cheer", "fall", C.ease((lt - D * 0.45) / 0.5)); mood = "worried"
        else:
            pose = C.blend("holdup", "cheer", 0.5 + 0.5 * math.sin(t * 4 + j)); mood = "calm"
        yy = BEAM - 11
        if whatif and lt > D * 0.45:
            yy += C.ease((lt - D * 0.45) / 0.7) * 520
        C.draw_fig(c, C.Fig(x, yy, 1.3, jac, 1, mood=mood), pose)
    # --- buyers on the ground push from below (beats 0 to 3)
    if b <= 3:
        for j, x in enumerate([120, 250, 380, 510][: 2 + min(b, 2)]):
            pose = C.blend("push", "holdup", 0.5 + 0.5 * math.sin(t * 6 + j)) if b == 3 else C.POSES["stand"]
            C.draw_fig(c, C.Fig(x, GROUND, 1.3, C.GREEN, 1), pose)
    # --- latecomers run in along the beam (missed the move)
    if b >= 5:
        e = 1.0 if b > 5 else C.ease(lt / max(0.8, D * 0.7))
        for j in range(3):
            x = C.lerp(-120 - j * 110, 470 + j * 75, e)
            yy = BEAM - 11
            if whatif and lt > D * 0.45:
                yy += C.ease((lt - D * 0.45) / 0.7) * 520
            pose = C.run_pose(t * 12 + j) if (b == 5 and e < 0.98) else C.blend("holdup", "cheer", 0.5 + 0.5 * math.sin(t * 4 + j + 2))
            C.draw_fig(c, C.Fig(x, yy, 1.2, C.GREEN, 1), pose)
    # --- the hero (price) on the ladder
    hy = hero_y(p, broken)
    if whatif and lt > D * 0.45:
        hy = C.lerp(BEAM, GROUND, C.ease((lt - D * 0.45) / 0.6))
    if not broken:
        top = hy - 300
        if top <= BEAM + 20:
            pose, mood = C.POSES["holdup"], "angry"
        else:
            pose, mood = C.blend("climb", "stand", 0.5 + 0.5 * math.sin(t * 7)), "calm"
    else:
        pose, mood = (C.blend("stand", "cheer", 0.5 + 0.5 * math.sin(t * 3)), "calm")
        if whatif and lt > D * 0.45:
            pose, mood = C.POSES["fall"], "worried"
    C.draw_fig(c, C.Fig(LADX, hy, 1.4, face=-1, hero=True, mood=mood), pose, glow=0.6)
    # smash burst at the breakout
    if b == 3 and broken:
        q = (kk - brk_i - 0.2)
        if 0 < q < 2.5:
            c.set_source_rgba(*C.GOLD, max(0, 0.9 - q / 2.5)); c.set_line_width(6)
            for a in range(0, 360, 30):
                r0, r1 = 40 + q * 40, 90 + q * 70
                c.move_to(LADX + math.cos(math.radians(a)) * r0, BEAM + math.sin(math.radians(a)) * r0)
                c.line_to(LADX + math.cos(math.radians(a)) * r1, BEAM + math.sin(math.radians(a)) * r1); c.stroke()
    # --- labels per beat
    a = min(1.0, lt / 0.3)
    if b == 2:
        C.label(c, L_["sellers"], 60, BEAM - 345, C.RED, 34, a)
    if b in (0, 2) and not broken:
        C.label(c, L_["price"], LADX - 60, hy - 150, C.GOLD, 32, a, anchor="r")
    if b == 3:
        C.label(c, L_["buyers"], 60, GROUND + 70, C.GREEN, 34, a)
    if b == 4:
        C.label(c, L_["buyback"], 60, 520, C.GREEN, 44, a, bg=(0.05, 0.07, 0.1))
    if b == 5:
        C.label(c, L_["missed"], 60, 520, C.GREEN, 44, a, bg=(0.05, 0.07, 0.1))
    if b == 6:
        C.label(c, L_["sup"], 60, 520, C.GREEN, 54, a, bg=(0.05, 0.07, 0.1))
    if whatif:
        C.label(c, L_["whatif"], 60, 440, C.WHITE, 44, a)
        if lt > D * 0.5:
            C.label(c, L_["failed"], 60, 520, C.RED, 46, min(1, (lt - D * 0.5) / 0.3), bg=(0.05, 0.07, 0.1))
    if b == 1:
        C.label(c, L_["save"], 360, 400, C.GOLD, 56, a, anchor="c", bg=(0.05, 0.07, 0.1))
        C.label(c, L_["send"], 360, 480, C.WHITE, 34, min(1, (lt - 0.4) / 0.3), anchor="c")
    if b == 8:
        C.label(c, L_["end1"], 40, 400, C.WHITE, 36, a)
        C.label(c, L_["end2"], 40, 470, C.GREEN, 50, min(1, (lt - 0.5) / 0.3))
    if b == 0:
        C.label(c, "CEILING  >  FLOOR", 360, 430, C.WHITE, 50, a, anchor="c", bg=(0.05, 0.07, 0.1))
    # footer
    C.label(c, L_["note"], 380, 1830, (0.7, 0.72, 0.78), 22, 1.0, anchor="c", font="DejaVu Sans", bold=False)
    C.label(c, HANDLE[lang], 380, 1870, (0.85, 0.86, 0.9), 24, 1.0, anchor="c", font="DejaVu Sans")


def ease_t(x):
    return C.ease(x)


def render(lang, out):
    candles, meta = G.path_candles(PATH, seed=5)
    brk_i = next(i for i, k in enumerate(candles) if k[3] > LEVEL + 0.3)
    st = C.Strip(candles, x0=760, x1=1050, y0=0, y1=0, lo=99.0, hi=108.0)
    st.win = 12
    # align the strip so LEVEL sits exactly at the beam height and price 100 at the ground
    st.y = lambda p: BEAM - (p - LEVEL) / 4.0 * 330.0 if p >= LEVEL else GROUND - (p - 100.0) / 3.0 * (GROUND - BEAM)
    fs, ds = voice_durs(lang)
    gap = 0.35
    starts, tt = [], 0.4
    for d in ds:
        starts.append(tt); tt += d + gap
    total = tt + 0.8
    tmp = tempfile.mkdtemp()
    vid = f"{tmp}/v.mp4"
    FF = newsreel.ffmpeg()
    pr = subprocess.Popen([FF, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{C.W}x{C.H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                           "-pix_fmt", "yuv420p", vid], stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, C.W, C.H)
    cx = cairo.Context(surf)
    nfr = int(total * FPS)
    for fi in range(nfr):
        T = fi / FPS
        b = max(0, sum(1 for s in starts if s <= T) - 1)
        D = ds[b] + gap
        lt = T - starts[b]
        k0 = KEND[b - 1] if b > 0 else 0.0
        k1 = KEND[b]
        kk = C.lerp(k0, k1, C.ease(lt / max(0.6, D * 0.85))) if T >= starts[0] else 0.0
        kk = max(kk, 0.0)
        frame(cx, lang, b, lt, D, kk, st, candles, brk_i, T)
        surf.flush()
        pr.stdin.write(bytes(surf.get_data()))
    pr.stdin.close(); pr.wait()
    # voice track
    import soundfile as sf
    sr = 44100
    mix = np.zeros(int(total * sr) + sr)
    for s0, f in zip(starts, fs):
        w = f"{tmp}/a.wav"
        subprocess.run([FF, "-y", "-loglevel", "error", "-i", f, "-ar", str(sr), "-ac", "1", w])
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
    sys.path.insert(0, HERE)
    import teaser
    print(teaser.make_teaser(out, lang))


if __name__ == "__main__":
    render(sys.argv[2], sys.argv[3])

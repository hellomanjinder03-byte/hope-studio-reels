"""MS: wordless stick figure money stories for the new money story page (owner, 17 Dec 2026). Style of the most viewed
reels on @xeno.explained, @pathlightvisuals and @finance.arc01: black stage, white stick people, gold coins, one idea,
almost no text, music plus sound effects, loopable.
Episode file ms_eps/<id>.py defines EP = {"seconds", "draw": fn(c, t), "sfx": [(t, name, gain)], "music": file}.
python3 ms.py <ep> out.mp4  |  python3 ms.py <ep> still out.jpg t1 t2 ...
"""
import importlib, math, os, subprocess, sys, tempfile
import numpy as np
import cairocffi as cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import arena as A, newsreel

W, H, FPS = 1080, 1920, 30
clamp, ease, eout, eob, rr, text, font = A.clamp, A.ease, A.eout, A.eob, A.rr, A.text, A.font
GOLD = (1.0, 0.78, 0.25); WHITE = (0.96, 0.96, 0.97); GREY = (0.55, 0.57, 0.62)


def lerp(a, b, k):
    return a + (b - a) * k


def seg(t, a, b):
    return clamp((t - a) / max(1e-6, b - a))


def limb(c, x, y, a1, l1, a2, l2, w):
    """two bone limb from (x, y): angles in radians from straight down, positive = forward (to +x)"""
    x1, y1 = x + math.sin(a1) * l1, y + math.cos(a1) * l1
    x2, y2 = x1 + math.sin(a1 + a2) * l2, y1 + math.cos(a1 + a2) * l2
    c.move_to(x, y); c.line_to(x1, y1); c.line_to(x2, y2)
    return x2, y2


def person(c, x, y, s=1.0, P=None, col=WHITE, tie=None, face=1, a=1.0, glow=None):
    """stick person standing with hips at (x, y). P: lean, head, armL/armR (shoulder, elbow), legL/legR (hip, knee)."""
    P = P or {}
    lean = P.get("lean", 0.0)
    c.save(); c.translate(x, y); c.scale(face * s, s)
    if glow:
        g = cairo.RadialGradient(0, -60, 0, 0, -60, 150); g.add_color_stop_rgba(0, *glow, 0.35 * a); g.add_color_stop_rgba(1, *glow, 0)
        c.set_source(g); c.arc(0, -60, 150, 0, 2 * math.pi); c.fill()
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    sh = (math.sin(lean) * 70, -math.cos(lean) * 70)   # shoulder point
    for pass_ in (0, 1):
        c.set_source_rgba(*((0.05, 0.05, 0.07) if pass_ == 0 else col), a)
        w = 15 if pass_ == 0 else 10
        c.set_line_width(w)
        for leg in ("legL", "legR"):
            h, k = P.get(leg, (0.1 if leg == "legL" else -0.1, 0.0)); limb(c, 0, 0, h, 42, k, 42, w); c.stroke()
        c.move_to(0, 0); c.line_to(*sh); c.stroke()
    bel = P.get("belly", 0)
    if bel:
        mx, my = sh[0] * 0.42 + math.cos(lean) * bel * 0.45, sh[1] * 0.42 + math.sin(lean) * bel * 0.45
        c.save(); c.translate(mx, my); c.rotate(lean); c.scale(1.0, 1.3)
        c.arc(0, 0, bel + 3, 0, 2 * math.pi); c.set_source_rgba(0.05, 0.05, 0.07, a); c.fill()
        c.arc(0, 0, bel, 0, 2 * math.pi); c.set_source_rgba(*col, a); c.fill()
        c.restore()
    for pass_ in (0, 1):
        c.set_source_rgba(*((0.05, 0.05, 0.07) if pass_ == 0 else col), a)
        w = 15 if pass_ == 0 else 10
        c.set_line_width(w)
        for arm in ("armL", "armR"):
            sA, eA = P.get(arm, (0.25 if arm == "armR" else -0.25, 0.3)); limb(c, sh[0], sh[1], sA + lean, 32, eA, 30, w); c.stroke()
    hx, hy = sh[0] + math.sin(lean + P.get("head", 0)) * 26, sh[1] - math.cos(lean + P.get("head", 0)) * 26
    c.arc(hx, hy, 21, 0, 2 * math.pi); c.set_source_rgba(0.05, 0.05, 0.07, a); c.fill()
    c.arc(hx, hy, 18, 0, 2 * math.pi); c.set_source_rgba(*col, a); c.fill()
    if tie:
        c.move_to(sh[0] * 0.9, sh[1] * 0.9 + 4); c.line_to(sh[0] * 0.55 + 5, sh[1] * 0.55); c.line_to(sh[0] * 0.55 - 5, sh[1] * 0.55); c.close_path()
        c.set_source_rgba(*tie, a); c.fill()
    c.restore()
    return (x + face * s * hx, y + s * hy)


def ik(a, b, L1, L2, bend=1):
    """two bone IK: joint between a and b (bones L1, L2), bend = +1 / -1 picks the side. Clamps if out of reach."""
    dx, dy = b[0] - a[0], b[1] - a[1]; d = math.hypot(dx, dy) or 1e-6
    if d >= L1 + L2 - 0.5:
        k = (L1 + L2 - 0.5) / d; b = (a[0] + dx * k, a[1] + dy * k); d = L1 + L2 - 0.5
    d = max(d, abs(L1 - L2) + 0.5)
    base = math.atan2(dy, dx); ang = math.acos(clamp((L1 * L1 + d * d - L2 * L2) / (2 * L1 * d), -1, 1))
    j = (a[0] + math.cos(base + bend * ang) * L1, a[1] + math.sin(base + bend * ang) * L1)
    return j, b


def stick(c, hip, sh, hands, feet, s=1.0, col=WHITE, colfn=None, a=1.0, abend=(1, -1), lbend=(-1, 1), headr=19):
    """joint driven stick person: hip, shoulder, hands (L, R) and feet (L, R) are targets in canvas space.
    colfn(x, y) -> rgb overrides col per point (strain creeping up the body). Returns joint dict."""
    ua, fa, th, sn = 34 * s, 32 * s, 44 * s, 44 * s
    segs = []; hands_out = []
    for i, h in enumerate(hands):
        e, h2 = ik(sh, h, ua, fa, abend[i]); segs += [(sh, e), (e, h2)]; hands_out.append(h2)
    knees = []
    for i, f in enumerate(feet):
        k, f2 = ik(hip, f, th, sn, lbend[i]); segs += [(hip, k), (k, f2)]; knees.append(k)
    segs.append((hip, sh))
    ux, uy = sh[0] - hip[0], sh[1] - hip[1]; L = math.hypot(ux, uy) or 1
    head = (sh[0] + ux / L * 28 * s, sh[1] + uy / L * 28 * s)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for pass_ in (0, 1):
        c.set_line_width((15 if pass_ == 0 else 10) * s)
        for p, q in segs:
            n = 6 if (colfn and pass_) else 1
            for j in range(n):
                p0 = (lerp(p[0], q[0], j / n), lerp(p[1], q[1], j / n)); p1 = (lerp(p[0], q[0], (j + 1) / n), lerp(p[1], q[1], (j + 1) / n))
                cc = (0.05, 0.05, 0.07) if pass_ == 0 else (colfn((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2) if colfn else col)
                c.set_source_rgba(*cc, a); c.move_to(*p0); c.line_to(*p1); c.stroke()
    c.arc(head[0], head[1], (headr + 3) * s, 0, 2 * math.pi); c.set_source_rgba(0.05, 0.05, 0.07, a); c.fill()
    c.arc(head[0], head[1], headr * s, 0, 2 * math.pi); c.set_source_rgba(*(colfn(*head) if colfn else col), a); c.fill()
    return {"head": head, "knees": knees, "hands": hands_out, "feet": feet, "hip": hip, "sh": sh}


def coin(c, x, y, r=10, a=1.0, spin=0.0):
    sx = max(0.15, abs(math.cos(spin)))
    c.save(); c.translate(x, y); c.scale(sx, 1)
    c.arc(0, 0, r, 0, 2 * math.pi); c.set_source_rgba(0.75, 0.52, 0.08, a); c.fill()
    c.arc(0, 0, r * 0.78, 0, 2 * math.pi); c.set_source_rgba(*GOLD, a); c.fill()
    c.restore()


def glow(c, x, y, r, col=GOLD, a=0.4):
    g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0)
    c.set_source(g); c.arc(x, y, r, 0, 2 * math.pi); c.fill()


def pile(c, x, y, w, h, seed=1, a=1.0):
    """heap of coins, base centre (x, y)"""
    rnd = np.random.RandomState(seed)
    glow(c, x, y - h * 0.4, w * 0.9, GOLD, 0.25 * a)
    n = int(w * h / 90)
    pts = []
    for _ in range(n):
        u = rnd.uniform(-1, 1); top = h * (1 - u * u)
        pts.append((x + u * w / 2, y - rnd.uniform(0, top)))
    for px, py in sorted(pts, key=lambda p: p[1]):
        coin(c, px, py, 9, a, rnd.uniform(0, 3))


def label(c, s, x, y, size=26, col=GREY, a=1.0):
    font(c, size, "bold"); e = c.text_extents(s)
    c.move_to(x - e[4] / 2, y); c.set_source_rgba(*col, a); c.show_text(s); c.new_path()


def render(ep, out, still=None):
    EP = importlib.import_module(f"ms_eps.{ep}").EP
    total = EP["seconds"]
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)

    def frame(t):
        c.set_source_rgb(0.02, 0.02, 0.025); c.paint()
        EP["draw"](c, t)
        if EP.get("mark"):
            label(c, EP["mark"], 540, 1560, 20, (0.35, 0.36, 0.4))
        surf.flush()
        return np.ndarray((H, W, 4), np.uint8, buffer=surf.get_data())
    if still is not None:
        return [frame(t).copy() for t in still]
    FF = newsreel.ffmpeg(); tmp = tempfile.mkdtemp()
    import soundfile as sf
    sr = 44100; n = int(total * sr) + sr

    def load(p):
        w = f"{tmp}/a.wav"; subprocess.run([FF, "-y", "-loglevel", "error", "-i", p, "-ar", str(sr), "-ac", "1", w], check=True)
        return sf.read(w, dtype="float32")[0]
    fx = np.zeros(n, np.float32)
    for at, name, g in EP.get("sfx", []):
        a = load(os.path.join(HERE, "media", "sfx", f"{name}.mp3")); a = a / max(1e-6, np.abs(a).max())
        i0 = int(at * sr); fx[i0:i0 + len(a)] += g * a[: max(0, n - i0)]
    sf.write(f"{tmp}/fx.wav", np.clip(fx[: int(total * sr)], -1, 1), sr)
    trk = os.path.join(HERE, "media", "music", EP.get("music", "m05_ambient_piano.mp3"))
    pr = subprocess.Popen([FF, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-i", f"{tmp}/fx.wav", "-stream_loop", "-1", "-i", trk, "-filter_complex",
                           f"[2:a]aresample=44100,volume={EP.get('music_vol', 0.5)},afade=t=in:d=0.4,afade=t=out:st={total - 0.8:.2f}:d=0.8[m];"
                           "[1:a]aresample=44100,volume=0.8[f];[m][f]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]",
                           "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "192k", "-t", f"{total:.2f}", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for fi in range(int(total * FPS)):
        pr.stdin.write(frame(fi / FPS).tobytes())
    pr.stdin.close(); pr.wait(); print("REEL", out, total, "s")


if __name__ == "__main__":
    ep = sys.argv[1]
    if sys.argv[2] == "still":
        import cv2
        ims = render(ep, None, [float(v) for v in sys.argv[4:]])
        cv2.imwrite(sys.argv[3], np.hstack([cv2.resize(i[..., :3], (360, 640)) for i in ims]))
    else:
        render(ep, sys.argv[2])

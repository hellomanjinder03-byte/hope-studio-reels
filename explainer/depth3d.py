"""DEPTH 3D: a small pseudo 3D engine for the XAU Explained Hindi page (owner, 17 Dec 2026: "use 3D animations,
3D effects and all that, camera movements, everything", inspired by @wot.daily).

Real perspective camera (position, look target, field of view) moving through a 3D world: shaded glass boxes with
labels on their faces, a stormy city skyline with lit windows, a wet ground that reflects the boxes, fog by depth,
rain, lightning, and characters (stick traders, Aman, Bull, Bear) standing in the world at the right size for their
distance. ElevenLabs sound effects (media/sfx/*.mp3) are mixed under the voice.

Episode file depth_eps/<id>.py defines EP with:
  "voice": voice file prefix (media/gold_voice/<voice>_<i>.mp3), "cap": Roman caption lines, "hook": two lines,
  "cam": fn(b, f, x) -> (pos, target, fov_deg), "scene": fn(x) that adds objects with x.box / x.fig / x.sign / x.hud,
  "sfx": [(beat, word_or_frac, name, gain), ...], "music": track file.
python3 depth3d.py <ep> out.mp4   |   python3 depth3d.py <ep> still out.jpg t1 t2 ...
"""
import importlib, math, os, random, subprocess, sys, tempfile
import numpy as np
import cairocffi as cairo

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import story as ST
import arena as A
import newsreel

W, H, FPS = 1080, 1920, 30
CY = 900
FOG = (0.06, 0.08, 0.14)
LIGHT = np.array([-0.45, 0.8, 0.55]); LIGHT = LIGHT / np.linalg.norm(LIGHT)
clamp, ease, eout, eob, seg, rr, text, font, pill = A.clamp, A.ease, A.eout, A.eob, A.seg, A.rr, A.text, A.font, A.pill
GOLD, UP, DN, WHITE, MUTED, INK = A.GOLD, A.UP, A.DN, A.WHITE, A.MUTED, A.INK


def mix(a, b, k):
    return tuple(a[i] + (b[i] - a[i]) * k for i in range(3))


def lerp3(a, b, k):
    return np.array(a, float) + (np.array(b, float) - np.array(a, float)) * k


class Cam:
    def __init__(self, pos, tgt, fov):
        self.pos = np.array(pos, float); tgt = np.array(tgt, float)
        f = tgt - self.pos; self.fwd = f / np.linalg.norm(f)
        r = np.cross(self.fwd, [0, 1, 0]); self.right = r / np.linalg.norm(r)
        self.up = np.cross(self.right, self.fwd)
        self.foc = (H / 2) / math.tan(math.radians(fov) / 2)

    def depth(self, p):
        return float(np.dot(np.asarray(p, float) - self.pos, self.fwd))

    def proj(self, p):
        d = np.asarray(p, float) - self.pos
        z = float(np.dot(d, self.fwd))
        if z < 0.15:
            return None
        return (W / 2 + float(np.dot(d, self.right)) * self.foc / z, CY - float(np.dot(d, self.up)) * self.foc / z, z)

    def px(self, size, z):
        return size * self.foc / z


FACES = [((0, 0, 1), (0, 1, 2, 3)), ((0, 0, -1), (5, 4, 7, 6)), ((1, 0, 0), (1, 5, 6, 2)),
         ((-1, 0, 0), (4, 0, 3, 7)), ((0, 1, 0), (3, 2, 6, 7)), ((0, -1, 0), (4, 5, 1, 0))]


def box_corners(x, y, z, w, h, d):
    x0, x1, z0, z1 = x - w / 2, x + w / 2, z - d / 2, z + d / 2
    # 0..3 front (z1): bl, br, tr, tl ; 4..7 back (z0)
    return [(x0, y, z1), (x1, y, z1), (x1, y + h, z1), (x0, y + h, z1),
            (x0, y, z0), (x1, y, z0), (x1, y + h, z0), (x0, y + h, z0)]


def draw_box(c, cam, b, mirror=False):
    x, y, z, w, h, d = b["x"], b["y"], b["z"], b["w"], b["h"], b["d"]
    if h <= 0.001:
        return
    if mirror:
        y = -y - h
    cs = box_corners(x, y, z, w, h, d)
    P = [cam.proj(p) for p in cs]
    if any(p is None for p in P):
        return
    col = b.get("col", UP); a = b.get("a", 1.0) * (0.22 if mirror else 1.0)
    zc = cam.depth((x, y + h / 2, z))
    fog = clamp((zc - b.get("fog0", 14)) / b.get("fogr", 45))
    glass = b.get("glass", True)
    for n, idx in FACES:
        fc = np.mean([cs[i] for i in idx], axis=0)
        if np.dot(np.array(n, float), cam.pos - fc) <= 0:
            continue
        sh = 0.42 + 0.58 * max(0.0, float(np.dot(n, LIGHT)))
        fcol = mix(tuple(v * sh for v in col), FOG, fog)
        c.move_to(*P[idx[0]][:2])
        for i in idx[1:]:
            c.line_to(*P[i][:2])
        c.close_path()
        if glass:
            p0, p1 = P[idx[0]], P[idx[2]]
            g = cairo.LinearGradient(p0[0], p1[1], p1[0], p0[1])
            g.add_color_stop_rgba(0, *mix(fcol, (0, 0, 0), 0.35), 0.86 * a)
            g.add_color_stop_rgba(1, *mix(fcol, (1, 1, 1), 0.18), 0.92 * a)
            c.set_source(g)
        else:
            c.set_source_rgba(*fcol, a)
        c.fill_preserve()
        ec = mix(mix(col, (1, 1, 1), 0.55), FOG, fog)
        c.set_source_rgba(*ec, (0.75 if glass else 0.18) * a); c.set_line_width(max(1.0, 2.2 * cam.foc / zc / 900)); c.stroke()
        if n == (0, 0, 1) and b.get("label") and not mirror:
            tl, tr, bl = P[3], P[2], P[0]
            c.save()
            c.transform(cairo.Matrix(tr[0] - tl[0], tr[1] - tl[1], bl[0] - tl[0], bl[1] - tl[1], tl[0], tl[1]))
            c.scale(1 / 100.0, 1 / 100.0 * w / h)
            hh = 100 * h / w
            font(c, 46 if len(b["label"]) < 5 else 34, "anton")
            e = c.text_extents(b["label"])
            c.move_to(50 - e[4] / 2 - e[0], hh / 2 + e[3] / 2 - 4)
            c.set_source_rgba(1, 1, 1, 0.95 * a * (1 - fog)); c.show_text(b["label"]); c.new_path()
            c.restore()
    if b.get("glow") and not mirror:
        p = cam.proj((x, y + h / 2, z))
        if p:
            r = cam.px(max(w, h) * 1.1, p[2])
            g = cairo.RadialGradient(p[0], p[1], 0, p[0], p[1], r)
            g.add_color_stop_rgba(0, *col, 0.22 * b["glow"] * a); g.add_color_stop_rgba(1, *col, 0)
            c.set_source(g); c.arc(p[0], p[1], r, 0, 2 * math.pi); c.fill()


# ------------------------------------------------------------------ characters
def stick(c, sx, sy, px, T, pose="stand", col=UP, face=1, a=1.0, ph=0.0, head=(0.97, 0.86, 0.72)):
    """stick trader standing with feet at (sx, sy), px tall"""
    if px < 4:
        return
    u = px / 100.0
    lw = max(1.5, 5.5 * u)
    bob = 0.0; lean = 0.0
    al = (-0.35, 0.9); ar = (0.35, 0.9)  # arm angle (from down), elbow bend
    ll, lr = 0.12, -0.12
    t = T * 6 + ph * 7
    if pose == "laugh":
        bob = abs(math.sin(t * 1.3)) * 4 * u; lean = -0.12 + 0.06 * math.sin(t * 1.3)
        al, ar = (-2.4, 0.4), (0.4, 1.6)
    elif pose == "point":
        ar = (-1.75 * face, 0.0); al = (0.3, 1.4); lean = 0.05
        bob = abs(math.sin(t * 1.3)) * 3 * u
    elif pose == "climb":
        s = math.sin(t)
        al, ar = (-2.6 + 0.4 * s, 0.3), (2.6 + 0.4 * s, 0.3)
        ll, lr = 0.35 * s, -0.35 * s
    elif pose == "cheer":
        al, ar = (-2.7, 0.2), (2.7, 0.2); bob = abs(math.sin(t)) * 6 * u
    elif pose == "sell":
        al, ar = (-1.9, 0.6), (1.9, 0.6)
    elif pose == "panic":
        al, ar = (-2.6 + 0.5 * math.sin(t * 2), 0.2), (2.6 + 0.5 * math.cos(t * 2), 0.2); lean = 0.15 * math.sin(t)
    elif pose == "walk":
        s = math.sin(t); ll, lr = 0.4 * s, -0.4 * s; al, ar = (-0.4 * s, 0.4), (0.4 * s, 0.4)
    c.save(); c.translate(sx, sy - bob); c.rotate(lean * face)
    # shadow
    c.save(); c.scale(1, 0.22); c.arc(0, bob / 0.22, 22 * u, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(0, 0, 0, 0.35 * a); c.fill()
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    hip = (0, -44 * u); neck = (0, -78 * u)
    c.set_source_rgba(0.1, 0.1, 0.14, a); c.set_line_width(lw)
    for ang in (ll, lr):
        c.move_to(*hip); c.line_to(math.sin(ang) * 44 * u, 0); c.stroke()
    # torso (shirt)
    c.set_source_rgba(*col, a); c.set_line_width(lw * 3.0)
    c.move_to(*hip); c.line_to(*neck); c.stroke()
    c.set_line_width(lw * 1.3)
    for (ang, bend), sgn in ((al, -1), (ar, 1)):
        sh = (sgn * 6 * u, neck[1] + 6 * u)
        el = (sh[0] + math.sin(ang) * 20 * u, sh[1] + math.cos(ang) * 20 * u)
        hd = (el[0] + math.sin(ang + bend * sgn) * 20 * u, el[1] + math.cos(ang + bend * sgn) * 20 * u)
        c.move_to(*sh); c.line_to(*el); c.line_to(*hd); c.stroke()
    c.arc(0, neck[1] - 13 * u, 13 * u, 0, 2 * math.pi); c.set_source_rgba(*head, a); c.fill()
    if pose == "laugh":
        c.arc(4 * u * face, neck[1] - 10 * u, 4.5 * u, 0, math.pi); c.set_source_rgba(0.2, 0.05, 0.05, a); c.fill()
    c.restore()


class Ctx:
    pass


def caption_words(line, dur):
    return A.word_times(line, dur)


def render(ep_id, out, still=None):
    EP = importlib.import_module(f"depth_eps.{ep_id}").EP
    fs, ds = A.voice_files(EP["voice"], "hi") if False else _voices(EP["voice"])
    caps = EP["cap"]
    assert len(ds) == len(caps), (len(ds), len(caps))
    gap = EP.get("gap", 0.45)
    starts, tt = [], 0.3
    for d in ds:
        starts.append(tt); tt += d + gap
    total = tt + 0.7
    words = [caption_words(l, d) for l, d in zip(caps, ds)]
    rnd = random.Random(7)
    city = []
    for i in range(70):
        xx = rnd.uniform(-70, 70); zz = rnd.uniform(-75, -22); hh = rnd.uniform(5, 26) * (1.3 if abs(xx) > 18 else 1)
        ww = rnd.uniform(3, 7); win = [(rnd.random(), rnd.random()) for _ in range(rnd.randint(8, 22))]
        city.append(dict(x=xx, y=0, z=zz, w=ww, h=hh, d=ww, col=(0.10, 0.12, 0.20), glass=False, fog0=10, fogr=60, win=win))
    rain = [(rnd.uniform(0, W + 400), rnd.uniform(0, H), rnd.uniform(0.6, 1.0)) for _ in range(170)]
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    sky = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); sc = cairo.Context(sky)
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, 0.015, 0.02, 0.05); g.add_color_stop_rgb(0.42, 0.06, 0.08, 0.15); g.add_color_stop_rgb(0.6, 0.11, 0.13, 0.22)
    g.add_color_stop_rgb(1, 0.03, 0.035, 0.06); sc.set_source(g); sc.paint()
    random.seed(3)
    for _ in range(9):   # clouds
        cx, cyy, r = random.uniform(-100, W + 100), random.uniform(80, 700), random.uniform(160, 380)
        rg = cairo.RadialGradient(cx, cyy, 0, cx, cyy, r); rg.add_color_stop_rgba(0, 0.25, 0.28, 0.38, 0.16); rg.add_color_stop_rgba(1, 0.25, 0.28, 0.38, 0)
        sc.set_source(rg); sc.arc(cx, cyy, r, 0, 2 * math.pi); sc.fill()

    def _W(bb):
        return lambda wd, nth=0: _wfrac(words[bb], ds[bb] + gap, wd, nth)

    def cam_at(T):
        b = max(0, sum(1 for s in starts if s <= T) - 1)
        D = ds[b] + gap
        f = clamp((T - starts[b]) / D)
        p, t, fov = EP["cam"](b, f, _W(b))
        if b > 0:
            k = ease(clamp((T - starts[b]) / 0.7))
            if k < 1:
                p0, t0, fv0 = EP["cam"](b - 1, 1.0, _W(b - 1))
                p, t, fov = lerp3(p0, p, k), lerp3(t0, t, k), fv0 + (fov - fv0) * k
        sh = getattr(EP, "shake", None)
        return np.array(p, float), np.array(t, float), fov

    def draw_at(T):
        b = max(0, sum(1 for s in starts if s <= T) - 1)
        tl = T - starts[b]; D = ds[b] + gap; f = clamp(tl / D)

        def ws(word, default=0.3, nth=0):
            seen = 0
            for t0, w in words[b]:
                if w.lower().strip(".,?!:").startswith(word.lower()):
                    if seen == nth:
                        return t0 / D
                    seen += 1
            return default
        x = Ctx(); x.T, x.b, x.f, x.tl, x.D, x.ws, x.c = T, b, f, tl, D, ws, c
        x.boxes, x.figs, x.signs, x.huds, x.after, x.flash, x.shake = [], [], [], [], [], 0.0, 0.0
        x.at = lambda bb, fr: starts[bb] + fr * (ds[bb] + gap)
        x.wat = lambda bb, wd, nth=0: x.at(bb, _wfrac(words[bb], ds[bb] + gap, wd, nth))
        x.box = lambda **kw: x.boxes.append(kw)
        x.fig = lambda p, hgt, **kw: x.figs.append((p, hgt, kw))
        x.sign = lambda p, fn: x.signs.append((p, fn))
        x.hud = lambda fn: x.huds.append(fn)
        EP["scene"](x)
        pos, tgt, fov = cam_at(T)
        if x.shake:
            pos = pos + np.array([math.sin(T * 47) * 0.12, math.cos(T * 39) * 0.1, 0]) * x.shake
        pos = pos + np.array([math.sin(T * 0.5) * 0.08, math.sin(T * 0.7) * 0.05, 0])
        cam = Cam(pos, tgt, fov); x.cam = cam
        c.set_source_surface(sky, 0, 0); c.paint()
        # lightning
        if x.flash > 0:
            c.set_source_rgba(0.75, 0.8, 1.0, 0.35 * x.flash); c.paint()
            rr2 = random.Random(int(T * 3)); bx = rr2.uniform(150, 900); by = 60
            c.move_to(bx, by)
            for _ in range(9):
                bx += rr2.uniform(-60, 60); by += rr2.uniform(40, 80); c.line_to(bx, by)
            c.set_source_rgba(0.9, 0.93, 1, 0.9 * x.flash); c.set_line_width(4); c.stroke()
        # city skyline (far), drawn far to near
        for cb in sorted(city, key=lambda q: -cam.depth((q["x"], q["h"] / 2, q["z"]))):
            draw_box(c, cam, cb)
            fp = [cam.proj((cb["x"] - cb["w"] / 2 + u * cb["w"], cb["y"] + 1 + v * (cb["h"] - 2), cb["z"] + cb["d"] / 2)) for u, v in cb["win"]]
            for q in fp:
                if q and q[2] > 1:
                    s2 = max(1.2, cam.px(0.45, q[2]))
                    fk = clamp((q[2] - 10) / 60)
                    c.rectangle(q[0] - s2 / 2, q[1] - s2 / 2, s2, s2 * 1.3); c.set_source_rgba(1.0, 0.82, 0.45, 0.75 * (1 - 0.6 * fk)); c.fill()
        # reflections of the near boxes in the wet ground
        for bb in x.boxes:
            if bb.get("reflect", True):
                draw_box(c, cam, bb, mirror=True)
        # wet ground plane
        quad = [cam.proj(p) for p in ((-90, 0, 30), (90, 0, 30), (90, 0, -80), (-90, 0, -80))]
        gq = []
        for p0, p1 in ((((-90, 0, 30)), ((-90, 0, -80))), (((90, 0, 30)), ((90, 0, -80)))):
            pass
        near = [cam.proj(p) for p in ((-60, 0, cam.pos[2] - 0.5), (60, 0, cam.pos[2] - 0.5))]
        farp = [cam.proj(p) for p in ((-90, 0, -80), (90, 0, -80))]
        if all(farp):
            hy = min(farp[0][1], farp[1][1])
            g2 = cairo.LinearGradient(0, hy, 0, H)
            g2.add_color_stop_rgba(0, 0.08, 0.10, 0.17, 0.55); g2.add_color_stop_rgba(0.3, 0.03, 0.04, 0.07, 0.72); g2.add_color_stop_rgba(1, 0.01, 0.01, 0.02, 0.86)
            c.rectangle(0, hy, W, H - hy); c.set_source(g2); c.fill()
            # ground grid lines for depth
            c.set_line_width(1.2)
            for zz in range(-60, 20, 3):
                p0, p1 = cam.proj((-40, 0, zz)), cam.proj((40, 0, zz))
                if p0 and p1:
                    c.move_to(p0[0], p0[1]); c.line_to(p1[0], p1[1])
                    c.set_source_rgba(0.5, 0.6, 0.9, 0.05 * (1 - clamp((p0[2] - 5) / 50))); c.stroke()
        # near objects, painter's order
        items = []
        for bb in x.boxes:
            items.append((cam.depth((bb["x"], bb["y"] + bb["h"] / 2, bb["z"])), "b", bb))
        for p, hgt, kw in x.figs:
            items.append((cam.depth(p) - 0.01, "f", (p, hgt, kw)))
        for p, fn in x.signs:
            items.append((cam.depth(p) - 0.5, "s", (p, fn)))
        for z, kind, it in sorted(items, key=lambda q: -q[0]):
            if kind == "b":
                draw_box(c, cam, it)
            elif kind == "f":
                p, hgt, kw = it; q = cam.proj(p)
                if q:
                    pxh = cam.px(hgt, q[2]); who = kw.pop("who", "stick")
                    if who == "stick":
                        stick(c, q[0], q[1], pxh, T, **kw)
                    elif who == "aman":
                        A.aman(c, q[0], q[1], pxh / 380.0, T, kw.get("pose", "idle"), kw.get("expr", "happy"))
                    else:
                        A.beast(c, q[0], q[1], pxh / 470.0, T, who, kw.get("pose", "idle"), kw.get("expr", "happy"), (T * 0.9) % 1, face=kw.get("face", 1))
            else:
                p, fn = it; q = cam.proj(p)
                if q:
                    fn(c, q[0], q[1], clamp(cam.px(1.0, q[2]) / 120.0, 0.35, 1.6))
        # rain
        c.set_line_width(1.6)
        for rx, ry, sp in rain:
            yy = (ry + T * 1500 * sp) % (H + 100) - 50; xx = (rx - T * 300 * sp) % (W + 400) - 200
            c.move_to(xx, yy); c.line_to(xx - 9 * sp, yy + 34 * sp)
        c.set_source_rgba(0.75, 0.82, 1.0, 0.18); c.stroke()
        # vignette
        vg = cairo.RadialGradient(540, 900, 300, 540, 960, 1250); vg.add_color_stop_rgba(0, 0, 0, 0, 0); vg.add_color_stop_rgba(1, 0, 0, 0, 0.7)
        c.set_source(vg); c.paint()
        for fn in x.huds:
            fn(c)
        # hook (payoff on frame 1)
        if b <= 1 and EP.get("hook"):
            ha = 1.0 if b == 0 else 1 - ease(seg(f, 0.0, 0.12))
            if ha > 0:
                for k2, (ln, col) in enumerate(zip(EP["hook"], (WHITE, GOLD))):
                    sz = 86; font(c, sz, "anton")
                    while c.text_extents(ln)[4] > 900:
                        sz -= 4; font(c, sz, "anton")
                    w = c.text_extents(ln)[4]
                    rr(c, 540 - w / 2 - 24, 214 + k2 * 110, w + 48, 100, 18); c.set_source_rgba(0.02, 0.02, 0.05, 0.88 * ha); c.fill_preserve()
                    c.set_source_rgba(*GOLD, 0.6 * ha); c.set_line_width(2.5); c.stroke()
                    text(c, ln, 540, 296 + k2 * 110, sz, col, ha, "anton")
        # caption: 4 words, current word gold, lower third inside the safe area
        cur = 0
        for i, (t0, w) in enumerate(words[b]):
            if tl >= t0:
                cur = i
        if tl < ds[b] + 0.15:
            s0 = (cur // 4) * 4; chunk = words[b][s0:s0 + 4]
            sz = 50; font(c, sz, "bold"); full = " ".join(w for _, w in chunk)
            while c.text_extents(full)[4] > 780:
                sz -= 2; font(c, sz, "bold")
            tw = c.text_extents(full)[4]; y = 1300
            rr(c, 540 - tw / 2 - 26, y - sz - 6, tw + 52, sz + 34, 22); c.set_source_rgba(0.02, 0.02, 0.05, 0.84); c.fill_preserve()
            c.set_source_rgba(1, 1, 1, 0.12); c.set_line_width(2); c.stroke()
            xx = 540 - tw / 2
            for i, (t0, w) in enumerate(chunk):
                ww = c.text_extents(w + " ")[4]
                c.move_to(xx, y); c.set_source_rgba(*(GOLD if s0 + i == cur else WHITE), 1); c.show_text(w); c.new_path(); xx += ww
        for fn in x.after:
            fn(c)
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
    sr = 44100; n = int(total * sr) + sr

    def load(p):
        w = f"{tmp}/a.wav"
        subprocess.run([FF, "-y", "-loglevel", "error", "-i", p, "-ar", str(sr), "-ac", "1", w], check=True)
        return sf.read(w, dtype="float32")[0]
    voice = np.zeros(n, np.float32)
    for s0, fp in zip(starts, fs):
        a = load(fp); i0 = int(s0 * sr); voice[i0:i0 + len(a)] += a[: n - i0]
    voice = voice / max(1e-6, np.abs(voice).max()) * 0.95
    fx = np.zeros(n, np.float32)
    for bb, wd, name, gain in EP.get("sfx", []):
        D = ds[bb] + gap
        if isinstance(wd, str):
            fr = None; seen = 0
            for t0, w in words[bb]:
                if w.lower().strip(".,?!:").startswith(wd.lower()):
                    fr = t0 / D; break
            fr = 0.0 if fr is None else fr
        else:
            fr = wd
        a = load(os.path.join(HERE, "media", "sfx", f"{name}.mp3")); a = a / max(1e-6, np.abs(a).max())
        i0 = int((starts[bb] + fr * D) * sr); fx[i0:i0 + len(a)] += gain * a[: max(0, n - i0)]
    vp = f"{tmp}/voice.wav"; sf.write(vp, voice[: int(total * sr)], sr)
    xp = f"{tmp}/fx.wav"; sf.write(xp, np.clip(fx[: int(total * sr)], -1, 1), sr)
    trk = os.path.join(HERE, "media", "music", EP.get("music", "m01_tense_cinematic.mp3"))
    subprocess.run([FF, "-y", "-loglevel", "error", "-i", vid, "-i", vp, "-stream_loop", "-1", "-i", trk, "-i", xp, "-filter_complex",
                    f"[1:a]aresample=44100,asplit=2[v][sc];[2:a]aresample=44100,volume=0.13,afade=t=out:st={total - 1:.2f}:d=1[m0];"
                    f"[m0][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[m];[3:a]aresample=44100,volume=0.55[f];"
                    f"[v][m][f]amix=inputs=3:duration=first:normalize=0,alimiter=limit=0.95[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{total:.2f}",
                    "-movflags", "+faststart", out], check=True)
    print("REEL", out, round(total, 1), "s")


def _wfrac(wl, D, wd, nth=0, default=0.3):
    seen = 0
    for t0, w in wl:
        if w.lower().strip(".,?!:").startswith(wd.lower()):
            if seen == nth:
                return t0 / D
            seen += 1
    return default


def _voices(prefix):
    fs, ds = [], []
    i = 0
    while True:
        p = os.path.join(HERE, "media", "gold_voice", f"{prefix}_{i}.mp3")
        if not os.path.exists(p):
            break
        o = subprocess.run([newsreel.ffmpeg(), "-i", p], capture_output=True, text=True).stderr
        hms = o.split("Duration: ")[1].split(",")[0].split(":")
        fs.append(p); ds.append(float(hms[0]) * 3600 + float(hms[1]) * 60 + float(hms[2])); i += 1
    return fs, ds


if __name__ == "__main__":
    ep = sys.argv[1]
    if sys.argv[2] == "still":
        import cv2
        Ts = [float(v) for v in sys.argv[4:]]
        ims = render(ep, None, still=Ts)
        cv2.imwrite(sys.argv[3], np.hstack([cv2.resize(i[..., :3], (432, 768)) for i in ims]))
    else:
        render(ep, sys.argv[2])

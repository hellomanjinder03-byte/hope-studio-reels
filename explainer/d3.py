"""Bridge between the 3D Dubai world (dxb3d/, three.js in headless Chrome) and the mk.py reel runner.

python3 d3.py <ep> [stills t1,t2,..]   renders the 3D background frames for mk_eps/<ep>.py into /tmp/<ep>_bg
Scenes then call bg(c, g, glass=[...]) to paint the graded 3D frame (glass rects are frosted behind cards),
anc(g, key) for a projected 3D anchor, and gcard(...) for premium glass cards."""
import importlib, json, math, os, subprocess, sys, glob
import numpy as np, cv2
import cairocffi as cairo

HERE = os.path.dirname(os.path.abspath(__file__))
W, H, FPS = 1080, 1920, 30
_EP = {"id": None}
ENV = dict(os.environ, WORLD=os.environ.get("WORLD", "world2.js"))
_cache = {}
_anch = {}


def timing(ep):
    EP = importlib.import_module(f"mk_eps.{ep}").EP
    tempo, lead, gap, tail = EP.get("tempo", 1.0), EP.get("lead", 0.25), EP.get("gap", 0.2), EP.get("tail", 1.2)
    durs = []
    for i in range(len(EP["lines"])):
        p = os.path.join(HERE, "media", "gold_voice", f"{EP['voice']}_{i}.mp3")
        durs.append(float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p])) / tempo)
    starts = []; t = lead
    for d in durs: starts.append(t); t += d + gap
    return {"starts": starts, "durs": durs, "total": t - gap + tail}


def foot(ep):
    """real footage segments of an episode: EP['foot'](timing) -> [(t0, t1, file, ss, mode, cx, zoom)]"""
    EP = importlib.import_module(f"mk_eps.{ep}").EP
    f = EP.get("foot")
    return f(timing(ep)) if f else []


def render(ep, which="all", parts=2):
    tm = timing(ep); json.dump(tm, open(f"/tmp/{ep}_timing.json", "w"))
    env = dict(ENV, SKIP=json.dumps([[a, b] for (a, b, *_r) in foot(ep)]))
    out = f"/tmp/{ep}_bg"; os.makedirs(out, exist_ok=True)
    js = os.path.join(HERE, "dxb3d", "render.mjs")
    if which != "all":
        subprocess.run(["node", js, ep, out, which], check=True, cwd=os.path.join(HERE, "dxb3d"), env=env); return out
    ps = [subprocess.Popen(["node", js, ep, out, "all", "1", f"{k}/{parts}"], cwd=os.path.join(HERE, "dxb3d"), env=env) for k in range(parts)]
    for p in ps: p.wait()
    return out


def _load(ep):
    if _EP["id"] == ep: return
    _EP["id"] = ep; _cache.clear(); _anch.clear()
    for f in glob.glob(f"/tmp/{ep}_bg/anchors_*.json"):
        for k, v in json.load(open(f)).items(): _anch[int(k)] = v


_vig = None
def grade(img):
    """premium finish: gentle bloom on highlights, warm-cool split tone, vignette, fine grain"""
    global _vig
    f = img.astype(np.float32) / 255
    hi = np.clip(f - 0.72, 0, 1); small = cv2.resize(hi, (W // 8, H // 8), interpolation=cv2.INTER_AREA)
    bloom = cv2.resize(cv2.GaussianBlur(small, (0, 0), 6), (W, H)); f = f + bloom * 0.55
    lum = f.mean(axis=2, keepdims=True)
    f = f + (lum - 0.5) * np.array([0.03, 0.01, -0.03], np.float32)          # warm highlights, cool shadows (BGR)
    f = lum + (f - lum) * 1.12
    f = (f - 0.5) * 1.06 + 0.5
    if _vig is None:
        yy, xx = np.mgrid[0:H, 0:W]; r = np.sqrt(((xx - W / 2) / (W * 0.75)) ** 2 + ((yy - H * 0.45) / (H * 0.7)) ** 2)
        _vig = (1 - 0.28 * np.clip(r, 0, 1) ** 2.2)[..., None].astype(np.float32)
    f = f * _vig
    return np.clip(f * 255, 0, 255).astype(np.uint8)


MIX = os.environ.get("MIXKIT", "/home/claude/mixkit")
_FT = {"ep": None, "segs": [], "caps": {}}
_GRAD = None


def _full(img, cx=0.5, z=1.0):
    h, w = img.shape[:2]; cw = int(h * W / H / z); ch = int(h / z)
    x0 = int((w - cw) * cx); y0 = (h - ch) // 2
    out = cv2.resize(img[y0:y0 + ch, x0:x0 + cw], (W, H), interpolation=cv2.INTER_LANCZOS4)
    bl = cv2.GaussianBlur(out, (0, 0), 2.0); return cv2.addWeighted(out, 1.45, bl, -0.45, 0)


def _framed(img, cx=0.5, z=1.0, top=540, pw=1000, ph=820):
    small = cv2.resize(img, (W // 8, int(W // 8 * img.shape[0] / img.shape[1])))
    bg = cv2.resize(cv2.GaussianBlur(cv2.resize(small, (W // 6, H // 6)), (0, 0), 5), (W, H)); bg = (bg * 0.42).astype(np.uint8)
    h, w = img.shape[:2]; ch = int(h / z); cw = int(ch * pw / ph); x0 = int((w - cw) * cx); y0 = (h - ch) // 2
    p = cv2.resize(img[y0:y0 + ch, x0:x0 + cw], (pw, ph), interpolation=cv2.INTER_LANCZOS4)
    m = np.zeros((ph, pw), np.uint8); r = 30
    cv2.rectangle(m, (r, 0), (pw - r, ph), 255, -1); cv2.rectangle(m, (0, r), (pw, ph - r), 255, -1)
    for q in ((r, r), (pw - r, r), (r, ph - r), (pw - r, ph - r)): cv2.circle(m, q, r, 255, -1, cv2.LINE_AA)
    x = (W - pw) // 2; a = (m / 255.0)[..., None]; roi = bg[top:top + ph, x:x + pw]
    bg[top:top + ph, x:x + pw] = (p * a + roi * (1 - a)).astype(np.uint8)
    cv2.rectangle(bg, (x - 1, top - 1), (x + pw, top + ph), (92, 182, 226), 1, cv2.LINE_AA)
    return bg


def in_foot(ep, g):
    if _FT["ep"] != ep: _FT.update(ep=ep, segs=foot(ep), caps={})
    return any(a - 1e-6 <= g < b for (a, b, *_r) in _FT["segs"])


def foot_img(ep, g):
    if _FT["ep"] != ep:
        _FT.update(ep=ep, segs=foot(ep), caps={})
    for k, (t0, t1, f, ss, mode, cx, zoom) in enumerate(_FT["segs"]):
        if t0 - 1e-6 <= g < t1:
            u = (g - t0) / max(0.01, t1 - t0)
            cap = _FT["caps"].get(k)
            if cap is None:
                v = cv2.VideoCapture(os.path.join(MIX, f)); fps = v.get(cv2.CAP_PROP_FPS) or 30; n = v.get(cv2.CAP_PROP_FRAME_COUNT)
                cap = _FT["caps"][k] = {"v": v, "fps": fps, "n": n, "pos": -1, "img": None}
            want = int((ss + (g - t0)) * cap["fps"]) % max(1, int(cap["n"]) - 1)
            if want < cap["pos"] or want - cap["pos"] > 90:
                cap["v"].set(cv2.CAP_PROP_POS_FRAMES, want); cap["pos"] = want - 1
            while cap["pos"] < want:
                ok, im = cap["v"].read()
                if not ok: break
                cap["pos"] += 1; cap["img"] = im
            z = 1.0 + (zoom or 0.0) * u
            out = (_full if mode == "full" else _framed)(cap["img"], cx, z)
            global _GRAD
            if _GRAD is None:
                y = np.linspace(0, 1, H, dtype=np.float32)
                gr = 0.9 - 0.42 * np.clip(1 - y / 0.36, 0, 1) ** 1.4 - 0.38 * np.clip((y - 0.64) / 0.36, 0, 1) ** 1.6
                _GRAD = gr[:, None, None]
            return (out.astype(np.float32) * _GRAD).astype(np.uint8)
    return None


def frame_img(ep, g):
    fi = foot_img(ep, g)
    if fi is not None: return fi
    _load(ep); i = int(round(g * FPS))
    files = sorted(glob.glob(f"/tmp/{ep}_bg/*.jpg"))
    if i in _cache: return _cache[i]
    p = f"/tmp/{ep}_bg/{i:05d}.jpg"
    if not os.path.exists(p):
        # nearest available frame (stills mode)
        idx = [int(os.path.basename(x)[:5]) for x in files]
        i2 = min(idx, key=lambda k: abs(k - i)); p = f"/tmp/{ep}_bg/{i2:05d}.jpg"
    img = cv2.imread(p)
    if img.shape[1] != W: img = cv2.resize(img, (W, H), interpolation=cv2.INTER_CUBIC)
    img = grade(img)
    if len(_cache) > 6: _cache.clear()
    _cache[i] = img
    return img


def anc(ep, g, key, default=(540, 900)):
    _load(ep); i = int(round(g * FPS))
    a = _anch.get(i)
    if a is None and _anch:
        i = min(_anch, key=lambda k: abs(k - i)); a = _anch[i]
    v = (a or {}).get(key)
    if not v or v[2] < 0: return default
    return v[0], v[1]


def bg(ep, c, g, glass=()):
    img = frame_img(ep, g)
    if glass:
        img = img.copy(); bl = cv2.GaussianBlur(cv2.resize(img, (W // 4, H // 4)), (0, 0), 5); bl = cv2.resize(bl, (W, H))
        mask = np.zeros((H, W), np.float32)
        for (x, y, w, h, a) in glass:
            if a <= 0: continue
            cv2.rectangle(mask, (int(x), int(y)), (int(x + w), int(y + h)), float(min(1, a)), -1)
        mask = cv2.GaussianBlur(mask, (0, 0), 2)[..., None]
        img = (img * (1 - mask) + bl * mask).astype(np.uint8)
    bgra = np.dstack([img, np.full((H, W), 255, np.uint8)])
    surf = cairo.ImageSurface.create_for_data(memoryview(np.ascontiguousarray(bgra).reshape(-1)), cairo.FORMAT_RGB24, W, H, W * 4)
    c.save(); c.identity_matrix(); c.set_source_surface(surf, 0, 0); c.paint(); c.restore()


if __name__ == "__main__":
    sys.path.insert(0, HERE)
    ep = sys.argv[1]
    if len(sys.argv) > 3 and sys.argv[2] == "stills": render(ep, sys.argv[3])
    else: render(ep)

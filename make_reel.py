"""Build one Hope Studio reel (1080x1920, voiceover included) from a JSON spec.

Usage: python3 make_reel.py specs/<file>.json reels/<file>.mp4

Spec format (see specs/example.json):
{
  "series": "Instagram update",          # badge text
  "voice": "am_michael",                 # Kokoro voice
  "scenes": [
    {"type": "title", "kicker": "...", "lines": ["..",".."], "hl": [1], "sub": "...", "vo": "..."},
    {"type": "point", "num": "01", "label": "...", "lines": [..], "hl": [..], "body": "...", "vo": "..."},
    {"type": "hook", "n": 1, "parts": [{"t":"text"},{"t":"blank","b":1}], "example": "...", "vo": "..."},
    {"type": "end", "lines": [..], "hl": [..], "cta": "...", "small": "...", "vo": "..."}
  ]
}
Scene length follows the voiceover line (min 3.2s), so voice and visuals stay in sync.
"""
import json, os, sys, subprocess, asyncio, shutil, urllib.request
import numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.expanduser("~/.cache/hope-reels")
MODEL_URL = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/"
FPS = 30

def ensure_models():
    os.makedirs(CACHE, exist_ok=True)
    for f in ("kokoro-v1.0.onnx", "voices-v1.0.bin"):
        p = os.path.join(CACHE, f)
        if not os.path.exists(p) or os.path.getsize(p) < 1_000_000:
            subprocess.run(["curl", "-sSL", "-o", p, MODEL_URL + f], check=True)
    return os.path.join(CACHE, "kokoro-v1.0.onnx"), os.path.join(CACHE, "voices-v1.0.bin")

DEFAULT_VOICE = "bm_george:0.5+bm_fable:0.5"

def voice_style(k, v):
    """'bm_george' or a blend like 'bm_george:0.5+bm_fable:0.5'."""
    if "+" not in v and ":" not in v:
        return v
    st = None
    for part in v.split("+"):
        name, w = (part.split(":") + ["1"])[:2]
        x = k.get_voice_style(name) * float(w)
        st = x if st is None else st + x
    return st

def voice_lines(spec):
    from kokoro_onnx import Kokoro
    m, v = ensure_models()
    k = Kokoro(m, v)
    out = []
    for s in spec["scenes"]:
        if s.get("audio"):  # pre made voice file (e.g. Higgsfield Arthur)
            wav = os.path.join(CACHE, "ext.wav")
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", s["audio"], "-ac", "1", "-ar", "24000", wav], check=True)
            a, sr = sf.read(wav, dtype="float32"); out.append((a, sr)); continue
        a, sr = k.create(s["vo"], voice=voice_style(k, spec.get("voice", DEFAULT_VOICE)), speed=spec.get("speed", 1.08), lang=spec.get("lang", "en-us"))
        p = spec.get("pitch", 1.0)
        if p != 1.0:  # lower or raise pitch, keep speed
            raw = os.path.join(CACHE, "p_in.wav"); shifted = os.path.join(CACHE, "p_out.wav"); sf.write(raw, a, sr)
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-af", f"asetrate={int(sr*p)},aresample={sr},atempo={1/p:.4f}", shifted], check=True)
            a, sr = sf.read(shifted, dtype="float32")
        out.append((a.astype(np.float32), sr))
    return out

def scene_js(s, d):
    j = json.dumps
    t = s["type"]
    if t == "title":
        return f"titleScene({{d:{d},kicker:{j(s['kicker'])},lines:{j(s['lines'])},hl:{j(s.get('hl',[]))},sub:{j(s.get('sub',''))}}})"
    if t == "point":
        return f"pointScene({{d:{d},num:{j(s.get('num',''))},label:{j(s['label'])},lines:{j(s['lines'])},hl:{j(s.get('hl',[]))},body:{j(s['body'])}}})"
    if t == "hook":
        return f"(()=>{{const x=hookScene({s['n']},{j(s['parts'])},{j(s['example'])});x.d={d};return x}})()"
    if t == "end":
        return f"endScene({{d:{d},lines:{j(s['lines'])},hl:{j(s.get('hl',[]))},cta:{j(s['cta'])},small:{j(s.get('small',''))}}})"
    raise ValueError("unknown scene type " + t)

def chrome_path():
    for p in ("/usr/bin/google-chrome", "/usr/bin/chromium", "/usr/bin/chromium-browser"):
        if os.path.exists(p):
            return p
    return None

def word_times(spec, clips, durs, lead=0.15):
    """Approximate per word timing inside each voice clip, using speech start/end and word length."""
    caps, t = [], 0.0
    for s in spec["scenes"]: s["_W"] = []
    for s, (a, sr), d in zip(spec["scenes"], clips, durs):
        env = np.abs(a); thr = max(env.max() * 0.04, 1e-4)
        idx = np.where(env > thr)[0]
        s0 = idx[0] / sr if len(idx) else 0; s1 = idx[-1] / sr if len(idx) else len(a) / sr
        words = s["vo"].split()
        wts = [len(w.strip(".,!?:;'\"")) + 2 + (4 if w[-1] in ".,!?:;" else 0) for w in words]
        tot = sum(wts); x = t + lead + s0
        for w, wt in zip(words, wts):
            dur = (s1 - s0) * wt / tot
            caps.append({"w": w.replace('"', ''), "t0": round(x, 3), "t1": round(x + dur * 0.85, 3)})
            s["_W"].append({"w": w, "t": round(x - t, 3)}); x += dur
        t += d
    return caps

async def render2(spec, durs, out_mp4, caps):
    """Engine 2: motion graphics, visuals synced to voice, transitions. Returns sound effect cues."""
    from playwright.async_api import async_playwright
    scenes = []
    for s, d in zip(spec["scenes"], durs):
        o = {k: v for k, v in s.items() if not k.startswith("_") and k not in ("vo", "audio")}
        o["d"] = d; o["W"] = s.get("_W", []); scenes.append(o)
    js = "window.CAPS=%s;window.REEL=%s;" % (json.dumps(caps or []), json.dumps({"series": spec["series"], "theme": spec.get("theme", "bigdm"), "scenes": scenes}))
    tmpdir = os.path.join(CACHE, "render"); shutil.rmtree(tmpdir, ignore_errors=True); os.makedirs(tmpdir)
    async with async_playwright() as p:
        cp = chrome_path()
        b = await (p.chromium.launch(executable_path=cp) if cp else p.chromium.launch())
        pg = await b.new_page(viewport={"width": 1080, "height": 1920})
        await pg.goto("file://" + os.path.join(HERE, "engine", "engine2.html"))
        await pg.add_script_tag(content=js)
        await pg.evaluate("""Promise.all(['100px Anton','30px Sora','700 30px Sora','300 30px Sora','20px "JetBrains Mono"','40px Archivo','600 40px Archivo','800 100px "Bricolage Grotesque"'].map(f=>document.fonts.load(f)))""")
        sfx = await pg.evaluate("setup()")
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
                               "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-r", str(FPS), out_mp4], stdin=subprocess.PIPE)
        for si, d in enumerate(durs):
            for f in range(round(d * FPS)):
                await pg.evaluate(f"go({si},{f / FPS})")
                ff.stdin.write(await pg.screenshot(type="jpeg", quality=92))
        ff.stdin.close()
        if ff.wait() != 0:
            raise RuntimeError("ffmpeg failed")
        await b.close()
    return sfx

async def render3(spec, durs, out_mp4, caps, env):
    """Engine 3: demo style. Mascot host lip synced to the voice, formula hook, app demos."""
    from playwright.async_api import async_playwright
    scenes = []
    for s, d in zip(spec["scenes"], durs):
        o = {k: v for k, v in s.items() if not k.startswith("_") and k not in ("vo", "audio")}
        o["d"] = d; o["W"] = s.get("_W", []); scenes.append(o)
    js = "window.CAPS=%s;window.ENV=%s;window.REEL=%s;" % (json.dumps(caps or []), json.dumps(env), json.dumps({"scenes": scenes}))
    async with async_playwright() as p:
        cp = chrome_path()
        gl = ["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"]
        b = await (p.chromium.launch(executable_path=cp, args=gl) if cp else p.chromium.launch(args=gl))
        pg = await b.new_page(viewport={"width": 1080, "height": 1920})
        await pg.goto("file://" + os.path.join(HERE, "engine", "engine3.html"))
        await pg.add_script_tag(content=js)
        await pg.evaluate("""Promise.all(['40px Archivo','600 40px Archivo','700 40px Archivo','20px "JetBrains Mono"','800 100px "Bricolage Grotesque"'].map(f=>document.fonts.load(f)))""")
        await pg.evaluate("Promise.all([...document.images].map(i=>i.complete?1:new Promise(r=>{i.onload=i.onerror=r})))")
        sfx = await pg.evaluate("setup()")
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
                               "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-r", str(FPS), out_mp4], stdin=subprocess.PIPE)
        for si, d in enumerate(durs):
            for f in range(round(d * FPS)):
                await pg.evaluate(f"go({si},{f / FPS})")
                ff.stdin.write(await pg.screenshot(type="jpeg", quality=92))
        ff.stdin.close()
        if ff.wait() != 0:
            raise RuntimeError("ffmpeg failed")
        await b.close()
    return sfx

def mouth_env(track, sr):
    """Per frame mouth opening 0..1 from the voice loudness."""
    hop = sr // FPS; n = len(track) // hop
    e = np.array([np.sqrt(np.mean(track[i*hop:(i+1)*hop] ** 2)) for i in range(n)])
    if e.max() > 0: e = e / np.percentile(e[e > 0], 95)
    e = np.clip(e, 0, 1); out = []; v = 0.0
    for x in e:
        v = x if x > v else v * 0.55 + x * 0.45
        out.append(round(float(v if v > 0.08 else 0), 3))
    return out

def sfx_track(cues, total, sr):
    """Small synthesized sound effects (whoosh, pop, click, thud) placed at visual beats."""
    rng = np.random.default_rng(7); out = np.zeros(int((total + 1) * sr), dtype=np.float32)
    def env(n, a=0.01, r=None):
        e = np.ones(n); k = max(1, int(a * sr)); e[:k] = np.linspace(0, 1, k); return e
    def whoosh(L=0.38, lo=300, hi=3800, v=0.32):
        n = int(L * sr); x = rng.standard_normal(n); t = np.linspace(0, 1, n)
        fc = lo + (hi - lo) * np.sin(np.pi * t) ** 2; y = np.zeros(n); a = 0.0
        for i in range(n):  # one pole low pass with moving cutoff
            al = 1 - np.exp(-2 * np.pi * fc[i] / sr); a += al * (x[i] - a); y[i] = a
        return (y / (np.abs(y).max() + 1e-9) * np.sin(np.pi * t) ** 1.5 * v).astype(np.float32)
    def pop(v=0.28):
        n = int(0.09 * sr); t = np.arange(n) / sr; f = 1100 * np.exp(-t * 18) + 380
        return (np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-t * 38) * v).astype(np.float32)
    def click(v=0.22):
        n = int(0.03 * sr); t = np.arange(n) / sr
        return (rng.standard_normal(n) * np.exp(-t * 260) * v + np.sin(2 * np.pi * 2400 * t) * np.exp(-t * 200) * v * .6).astype(np.float32)
    def thud(v=0.55):
        n = int(0.32 * sr); t = np.arange(n) / sr; f = 140 * np.exp(-t * 9) + 45
        body = np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-t * 11)
        return ((body + rng.standard_normal(n) * np.exp(-t * 90) * .3) * v).astype(np.float32)
    bank = {"whoosh": whoosh(), "whoosh2": whoosh(0.3, 600, 5000, 0.2), "pop": pop(), "click": click(), "thud": thud()}
    for c in cues:
        snd = bank.get(c["k"]); st = int(max(0, c["t"]) * sr)
        if snd is None or st >= len(out): continue
        seg_ = snd[:len(out) - st]; out[st:st + len(seg_)] += seg_
    return out[:int(total * sr)]

async def render(spec, durs, out_mp4, caps=None):
    from playwright.async_api import async_playwright
    js = "window.CAPS=%s;" % json.dumps(caps or []) + "window.VIDEOS=window.VIDEOS||{};window.VIDEOS.custom={series:%s,scenes:[%s]};" % (
        json.dumps(spec["series"]), ",".join(scene_js(s, d) for s, d in zip(spec["scenes"], durs)))
    tmpdir = os.path.join(CACHE, "render"); shutil.rmtree(tmpdir, ignore_errors=True); os.makedirs(tmpdir)
    async with async_playwright() as p:
        cp = chrome_path()
        b = await (p.chromium.launch(executable_path=cp) if cp else p.chromium.launch())
        pg = await b.new_page(viewport={"width": 1080, "height": 1920})
        await pg.goto("file://" + os.path.join(HERE, "engine", "engine.html"))
        await pg.add_script_tag(content=js)
        await pg.evaluate("""Promise.all(['100px Anton','30px Sora','700 30px Sora','300 30px Sora','20px "JetBrains Mono"','40px Archivo','600 40px Archivo'].map(f=>document.fonts.load(f)))""")
        await pg.evaluate("setup('custom')")
        files = []
        for si, d in enumerate(durs):
            fin = os.path.join(tmpdir, f"s{si}.mp4"); tmp = fin + ".tmp.mp4"
            ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
                                   "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-r", str(FPS), tmp], stdin=subprocess.PIPE)
            for f in range(round(d * FPS)):
                await pg.evaluate(f"go({si},{f / FPS})")
                ff.stdin.write(await pg.screenshot(type="jpeg", quality=92))
            ff.stdin.close()
            if ff.wait() != 0:
                raise RuntimeError("ffmpeg failed on scene %d" % si)
            os.rename(tmp, fin); files.append(fin)
        await b.close()
    lst = os.path.join(tmpdir, "list.txt")
    open(lst, "w").write("".join(f"file '{f}'\n" for f in files))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", out_mp4], check=True)

def main(spec_path, out_path):
    spec = json.load(open(spec_path))
    clips = voice_lines(spec)
    v2 = spec.get("engine", 2) in (2, 3)
    gap = 0.3 if v2 else 0.45
    durs = [round(max(s.get("min", 2.4 if v2 else 3.2), len(a) / sr + gap), 2) for s, (a, sr) in zip(spec["scenes"], clips)]
    silent = os.path.join(CACHE, "silent.mp4")
    caps = word_times(spec, clips, durs) if spec.get("captions", True) else []
    sr = clips[0][1]; total = sum(durs)
    track = np.zeros(int((total + 0.5) * sr), dtype=np.float32); t = 0
    for (a, _), d in zip(clips, durs):
        st = int((t + 0.15) * sr); track[st:st + len(a)] += a[:len(track) - st]; t += d
    track = track[:int(total * sr)]
    if spec.get("engine") == 3:
        cues = asyncio.run(render3(spec, durs, silent, caps, mouth_env(track, sr)))
    else:
        cues = asyncio.run(render2(spec, durs, silent, caps)) if v2 else (asyncio.run(render(spec, durs, silent, caps)) or [])
    if cues and spec.get("sfx", True):
        track = track + sfx_track(cues, total, sr) * spec.get("sfx_volume", 1.0)
    wav = os.path.join(CACHE, "vo.wav"); sf.write(wav, track, sr)
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    music = spec.get("music", True)
    if music:
        import bgm, zlib
        mwav = os.path.join(CACHE, "bgm.wav")
        sf.write(mwav, bgm.make(total, spec.get("music_seed", zlib.crc32(os.path.basename(spec_path).encode()) % 1000), spec.get("music_style")), bgm.SR)
        vol = spec.get("music_volume", 0.16)
        fc = (f"[1:a]aresample=44100,aformat=channel_layouts=stereo,asplit=2[v1][v2];"
              f"[2:a]volume={vol}[m];[m][v2]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[md];"
              f"[v1][md]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", silent, "-i", wav, "-i", mwav, "-filter_complex", fc, "-map", "0:v", "-map", "[a]"]
    else:
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", silent, "-i", wav, "-map", "0:v", "-map", "1:a", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11"]
    subprocess.run(cmd + ["-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-shortest", "-movflags", "+faststart", out_path], check=True)
    print(json.dumps({"out": out_path, "seconds": round(total, 1), "scenes": durs}))

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "explainer"))
    import teaser
    teaser.make_teaser(os.path.abspath(sys.argv[2]), "en")  # Story teaser: commit <name>_story.mp4 too

"""News reels for the explainer pages (1080x1920, voiceover, captions, original music).

Runs in the Composio workbench. Each step fits in one cell (3 minute limit):
    tts_setup()                          # installs voice engines, downloads models into /tmp (redo after a reset)
    voice = make_voice(spec)             # writes scene wavs, returns timings
    mp4 = make_reel(spec, photos_list)   # renders the video with music
Spec:
{
 "page": "uk",
 "scenes": [
   {"photo": 0, "focus": 0.3, "head": "Big *hook* headline", "vo": "First voice line, the hook."},
   {"photo": 1, "focus": 0.35, "head": "Short point", "vo": "Second line."},
   ...
 ],
 "end_vo": "Follow for UK news explained every day."     (optional, default per page)
}
photos_list = list of PIL images (index used by scene "photo").
Headlines: max about 6 words, *stars* mark accent words. Voice lines: natural spoken sentences, 1 or 2 per scene.
"""
import os, sys, json, re, subprocess, time, random, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps

W, H, FPS = 1080, 1920, 30   # design size
DEFAULT_HOOK = "full"   # full screen photo opening (owner approved 12 Dec)
DEFAULT_END = False      # no end screen (hurts completion); follow prompt goes in the caption
RW, RH = 720, 1280           # output size (the workbench has 1 GB RAM; 1080p gets killed)
B = globals().get("B", "/tmp/explainer")  # set by pipeline.py
T = "/tmp/reel"
TTS = "/tmp/tts"
RAWBASE = "https://raw.githubusercontent.com/hellomanjinder03-byte/hope-studio-reels/main/"

VOICES = {  # kokoro voice (english pages) or piper model (german page)
    "uk": {"engine": "kokoro", "voice": "bm_george:0.5+bm_fable:0.5", "lang": "en-gb", "speed": 1.12},
    "nz": {"engine": "kokoro", "voice": "bm_lewis:0.5+bm_george:0.5", "lang": "en-gb", "speed": 1.12},
    "uae": {"engine": "kokoro", "voice": "bm_fable:0.6+bm_daniel:0.4", "lang": "en-gb", "speed": 1.1},
    "de": {"engine": "piper", "model": "de_DE-thorsten-high", "speed": 1.08},
}
END_VO = {
    "uk": "Follow Brit Explained for the UK, explained every day.",
    "nz": "Follow Kiwi Explained for New Zealand, explained every day.",
    "uae": "Follow Emirates Explained for the UAE, explained every day.",
    "de": "Folg Deutschland Erklärt für die Nachrichten, jeden Tag einfach erklärt.",
}
END_TXT = {
    "uk": ("SEND THIS", "to someone who needs to know"),
    "nz": ("SEND THIS", "to someone who needs to know"),
    "uae": ("SEND THIS", "to someone who needs to know"),
    "de": ("SCHICK DAS", "an jemanden, der es wissen muss"),
}


def sh(args, timeout=170):
    r = subprocess.run(args, capture_output=True, text=True, timeout=timeout)
    if r.returncode:
        raise RuntimeError(r.stderr[-1500:])
    return r


def ffmpeg():
    import shutil
    if shutil.which("ffmpeg"):
        return shutil.which("ffmpeg")
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()


HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else None


# ---------------------------------------------------------------- setup
def tts_setup(background=True):
    """pip installs + model downloads. Kokoro's big model downloads in the background; call tts_ready()."""
    import importlib
    need = [m for m in ("kokoro_onnx", "soundfile", "imageio_ffmpeg", "piper") if importlib.util.find_spec(m) is None]
    if need:
        subprocess.run([sys.executable, "-m", "pip", "install", "-q", "kokoro-onnx", "soundfile", "imageio-ffmpeg",
                        "piper-tts"], capture_output=True, timeout=170)
    os.makedirs(TTS, exist_ok=True); os.makedirs(T, exist_ok=True)
    files = {
        "voices-v1.0.bin": "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin",
        "de_DE-thorsten-high.onnx": "https://huggingface.co/rhasspy/piper-voices/resolve/main/de/de_DE/thorsten/high/de_DE-thorsten-high.onnx",
        "de_DE-thorsten-high.onnx.json": "https://huggingface.co/rhasspy/piper-voices/resolve/main/de/de_DE/thorsten/high/de_DE-thorsten-high.onnx.json",
        "kokoro-v1.0.int8.onnx": "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.int8.onnx",
    }
    script = "import requests,os\n"
    for f, u in files.items():
        p = f"{TTS}/{f}"
        if os.path.exists(p) and os.path.getsize(p) > 1000:
            continue
        script += (f"try:\n"
                   f"    with requests.get({u!r},stream=True,timeout=60) as r:\n"
                   f"        r.raise_for_status()\n"
                   f"        with open({p + '.part'!r},'wb') as o:\n"
                   f"            [o.write(c) for c in r.iter_content(1<<20)]\n"
                   f"    os.rename({p + '.part'!r},{p!r})\n"
                   f"except Exception as e:\n"
                   f"    print('download failed', {f!r}, str(e)[:200])\n")
    open("/tmp/tts_dl.py", "w").write(script)
    if background:
        subprocess.Popen([sys.executable, "/tmp/tts_dl.py"], stdout=open("/tmp/tts_dl.log", "w"),
                         stderr=subprocess.STDOUT, start_new_session=True)
    else:
        subprocess.run([sys.executable, "/tmp/tts_dl.py"], check=True, timeout=900)
    local_bgm = os.path.join(HERE, "..", "bgm.py") if HERE else None
    if local_bgm and os.path.exists(local_bgm):
        import shutil
        shutil.copy(local_bgm, f"{T}/bgm.py")
    else:
        import requests
        open(f"{T}/bgm.py", "w").write(requests.get(RAWBASE + "bgm.py", timeout=30).text)
    print("setup done" if not background else "setup started; check tts_ready()")


def tts_ready():
    ok = {f: os.path.exists(f"{TTS}/{f}") for f in
          ("voices-v1.0.bin", "kokoro-v1.0.int8.onnx", "de_DE-thorsten-high.onnx", "de_DE-thorsten-high.onnx.json")}
    print(ok, open("/tmp/tts_dl.log").read()[-300:] if os.path.exists("/tmp/tts_dl.log") else "")
    return all(ok.values())


# ---------------------------------------------------------------- voice
_K = None


def _kokoro():
    global _K
    if _K is None:
        from kokoro_onnx import Kokoro
        _K = Kokoro(f"{TTS}/kokoro-v1.0.int8.onnx", f"{TTS}/voices-v1.0.bin")
    return _K


def _blend(k, v):
    if "+" not in v and ":" not in v:
        return v
    st = None
    for part in v.split("+"):
        n, w = (part.split(":") + ["1"])[:2]
        x = k.get_voice_style(n) * float(w)
        st = x if st is None else st + x
    return st


def _say(page, text, out):
    import soundfile as sf
    cfg = VOICES[page]
    if cfg["engine"] == "kokoro":
        k = _kokoro()
        a, sr = k.create(text, voice=_blend(k, cfg["voice"]), speed=cfg["speed"], lang=cfg["lang"])
        sf.write(out, a, sr)
    else:
        import wave
        from piper import PiperVoice
        v = PiperVoice.load(f"{TTS}/{cfg['model']}.onnx")
        with wave.open(out, "wb") as wf:
            try:
                from piper import SynthesisConfig
                v.synthesize_wav(text, wf, syn_config=SynthesisConfig(length_scale=1 / cfg["speed"]))
            except ImportError:
                v.synthesize(text, wf, length_scale=1 / cfg["speed"])
    a, sr = sf.read(out, dtype="float32")
    if a.ndim > 1:
        a = a.mean(1)
    # trim silence at both ends, keep 60 ms
    idx = np.where(np.abs(a) > 0.01)[0]
    if len(idx):
        a = a[max(0, idx[0] - int(0.06 * sr)): idx[-1] + int(0.06 * sr)]
    sf.write(out, a, sr)
    return len(a) / sr


def make_voice(spec):
    """Runs the voice engine in a separate process so its memory is freed afterwards (workbench has 1 GB)."""
    import requests
    os.makedirs(T, exist_ok=True)
    json.dump(spec, open(f"{T}/spec.json", "w"), ensure_ascii=False)
    src = f"{T}/newsreel_src.py"
    if not os.path.exists(src):
        open(src, "w").write(requests.get(RAWBASE + "explainer/newsreel.py", timeout=30).text)
    r = subprocess.run([sys.executable, "-c",
                        f"import json;exec(open({src!r}).read());_make_voice_inproc(json.load(open({T + '/spec.json'!r})))"],
                       capture_output=True, text=True, timeout=170)
    print(r.stdout[-400:], r.stderr[-800:])
    return json.load(open(f"{T}/durs.json"))


def fetch_voice(base_url, n_lines):
    """Workbench side: download vo_0.wav .. vo_N.wav and durs.json made on the scheduled machine
    (voice_local.py) from GitHub, e.g. base_url = RAW_AT_SHA + "explainer/media/<id>/"."""
    import requests
    os.makedirs(T, exist_ok=True)
    for i in range(n_lines):
        r = requests.get(f"{base_url}vo_{i}.wav", timeout=60); r.raise_for_status()
        open(f"{T}/vo_{i}.wav", "wb").write(r.content)
    r = requests.get(f"{base_url}durs.json", timeout=30); r.raise_for_status()
    open(f"{T}/durs.json", "wb").write(r.content)
    d = json.load(open(f"{T}/durs.json"))
    print("voice ready", [round(x, 2) for x in d])
    return d


def _make_voice_inproc(spec):
    os.makedirs(T, exist_ok=True)
    lines = [s["vo"] for s in spec["scenes"]]
    if spec.get("end_screen", DEFAULT_END):
        lines.append(spec.get("end_vo") or END_VO[spec["page"]])
    durs = []
    for i, t in enumerate(lines):
        durs.append(_say(spec["page"], _clean(t), f"{T}/vo_{i}.wav"))
    json.dump(durs, open(f"{T}/durs.json", "w"))
    print("voice seconds:", [round(d, 2) for d in durs], "total", round(sum(durs), 1))
    return durs


def _clean(t):
    return re.sub(r"\s+", " ", t.replace("*", "")).strip()


# ---------------------------------------------------------------- drawing
def _font(name, size):
    from PIL import ImageFont
    import render  # explainer renderer provides the font files
    p = os.path.join(render.FONT_DIR, "Anton.ttf" if name == "anton" else "Inter.ttf")
    f = ImageFont.truetype(p, size)
    if name != "anton":
        try:
            f.set_variation_by_name({"black": "Black", "bold": "Bold", "semi": "SemiBold"}.get(name, "Bold"))
        except Exception:
            pass
    return f


def _acc(page):
    import render
    return render.BRANDS[page]["acc"], render.BRANDS[page]["name"]


def _fit_photo(im, focus=0.35, scale=1.12):
    w, h = int(W * scale), int(H * scale)
    r = max(w / im.width, h / im.height)
    im = im.resize((int(im.width * r + 1), int(im.height * r + 1)), Image.LANCZOS)
    x = (im.width - w) // 2
    y = int((im.height - h) * max(0, min(1, focus)))
    return im.crop((x, y, x + w, y + h))


def _photo_frame(im, focus):
    """Photo for a portrait reel. Wide photos get a blurred fill behind a sharp centred copy so faces stay whole."""
    if im.width / im.height > 0.9:
        bg = _fit_photo(im, 0.5).filter(ImageFilter.GaussianBlur(40))
        bg = Image.blend(bg, Image.new("RGB", bg.size, (0, 0, 0)), 0.35)
        fw = bg.width
        fh = int(fw * im.height / im.width)
        fh = min(fh, int(bg.height * 0.62))
        sharp = ImageOps.fit(im, (fw, fh), Image.LANCZOS, centering=(0.5, focus))
        bg.paste(sharp, (0, int(bg.height * 0.30)))
        return bg
    return _fit_photo(im, focus)


# Instagram Reels safe area on a 1080x1920 frame: the top ~250 px (Reels bar, camera), the bottom ~420 px
# (caption, username, audio) and the right ~150 px (like, comment, share buttons) are covered by the app.
SAFE_TOP, SAFE_BOTTOM, SAFE_LEFT, SAFE_RIGHT = 270, H - 440, 64, W - 170
SAFE_W = SAFE_RIGHT - SAFE_LEFT


def _head_tokens(head):
    toks = []
    for part in re.split(r"(\*[^*]+\*)", head.upper()):
        if not part:
            continue
        a = part.startswith("*")
        for w in part.strip("*").split():
            if toks and all(ch in "?!.,:;" for ch in w):
                toks[-1] = (toks[-1][0] + w, toks[-1][1])  # keep "?" on the word before it
            else:
                toks.append((w, a))
    return toks


def _overlay(page, head, idx, total):
    acc, name = _acc(page)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    # soft shade behind the headline and behind the captions
    for y in range(0, 900):
        a = int(190 * max(0.0, 1 - y / 900) ** 1.4)
        d.line([(0, y), (W, y)], fill=(0, 0, 0, a))
    for y in range(1000, H):
        a = int(200 * ((y - 1000) / (H - 1000)) ** 1.2)
        d.line([(0, y), (W, y)], fill=(0, 0, 0, a))
    # brand pill + live style tag
    f = _font("black", 30)
    tw = d.textlength(name, font=f)
    y0 = SAFE_TOP
    d.rounded_rectangle((SAFE_LEFT, y0, SAFE_LEFT + tw + 44, y0 + 56), radius=28, fill=acc)
    d.text((SAFE_LEFT + 22, y0 + 8), name, font=f, fill=(10, 12, 18))
    # headline: white words, accent words on a highlight box
    if head:
        toks = _head_tokens(head)
        for size in range(132, 64, -6):
            fh = _font("anton", size)
            sp = d.textlength(" ", font=fh)
            lines, cur, cw = [], [], 0
            for t in toks:
                ww = d.textlength(t[0], font=fh) + (30 if t[1] else 0)
                if cur and cw + sp + ww > SAFE_W:
                    lines.append(cur); cur, cw = [t], ww
                else:
                    cw = cw + (sp if cur else 0) + ww; cur.append(t)
            lines.append(cur)
            if len(lines) <= 3:
                break
        y = y0 + 96
        lh = int(size * 1.16)
        for ln in lines:
            x = SAFE_LEFT
            for w_, a in ln:
                tw_ = d.textlength(w_, font=fh)
                if a:
                    bb = d.textbbox((x + 15, y), w_, font=fh)
                    d.rounded_rectangle((x, bb[1] - 12, x + tw_ + 30, bb[3] + 14), radius=14, fill=acc)
                    d.text((x + 15, y), w_, font=fh, fill=(10, 12, 18))
                    x += tw_ + 30 + sp
                else:
                    d.text((x + 4, y + 5), w_, font=fh, fill=(0, 0, 0, 150))
                    d.text((x, y), w_, font=fh, fill=(255, 255, 255))
                    x += tw_ + sp
            y += lh
    return im


def _caption_png(text, page, path, active=None):
    """Caption chunk; the word at index `active` is drawn in the page colour (word by word highlight)."""
    acc, _ = _acc(page)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = _font("black", 76)
    words = text.split()
    sp = d.textlength(" ", font=f)
    lines, cur = [], []
    for i, w_ in enumerate(words):
        if cur and d.textlength(" ".join(words[j] for j in cur + [i]), font=f) > SAFE_W - 20:
            lines.append(cur); cur = [i]
        else:
            cur.append(i)
    lines.append(cur)
    lh = 96
    y = SAFE_BOTTOM - 130 - (len(lines) - 1) * lh
    cx = (SAFE_LEFT + SAFE_RIGHT) / 2
    for ln in lines:
        s = " ".join(words[j] for j in ln)
        x = cx - d.textlength(s, font=f) / 2
        for j in ln:
            col = acc if j == active else (255, 255, 255)
            d.text((x, y), words[j], font=f, fill=col, stroke_width=9, stroke_fill=(0, 0, 0))
            x += d.textlength(words[j], font=f) + sp
        y += lh
    im.save(path)


def _chunks(text, n=3):
    words = _clean(text).split()
    out, cur = [], []
    for w_ in words:
        cur.append(w_)
        if len(cur) >= n or re.search(r"[.,!?;:]$", w_):
            out.append(" ".join(cur)); cur = []
    if cur:
        out.append(" ".join(cur))
    return out


def _end_png(page, path):
    acc, name = _acc(page)
    big, small = END_TXT[page]
    import render
    handle = render.BRANDS[page]["handle"]
    im = Image.new("RGBA", (W, H), (0, 0, 0, 150))
    d = ImageDraw.Draw(im)
    f1, f2, f3 = _font("anton", 170), _font("black", 54), _font("anton", 90)
    cx = (SAFE_LEFT + SAFE_RIGHT) / 2
    d.text((cx - d.textlength(big, font=f1) / 2, 560), big, font=f1, fill=acc)
    tw = d.textlength(small, font=f2)
    d.text((cx - tw / 2, 780), small, font=f2, fill=(255, 255, 255))
    hw = d.textlength(handle, font=f3)
    d.rounded_rectangle((cx - hw / 2 - 40, 940, cx + hw / 2 + 40, 1070), radius=65, fill=acc)
    d.text((cx - hw / 2, 948), handle, font=f3, fill=(10, 12, 18))
    fl = _font("black", 46)
    t = "FOLGEN FÜR MEHR" if page == "de" else "FOLLOW FOR MORE"
    d.text((cx - d.textlength(t, font=fl) / 2, 1110), t, font=fl, fill=(235, 235, 240))
    im.save(path)


# ---------------------------------------------------------------- render
def make_reel(spec, photos, out=None, seed=None, budget=140, fresh=False):
    """photos: list of PIL images. Needs the voice files first. Returns the mp4 path, or None when the time
    budget ran out: then just call it again in the next cell (finished scenes are kept)."""
    import soundfile as sf
    FF = ffmpeg()
    t_start = time.time()
    if fresh:
        for f in os.listdir(T):
            if f.startswith("seg_"):
                os.remove(f"{T}/{f}")
    page = spec["page"]
    durs = json.load(open(f"{T}/durs.json"))
    scenes = spec["scenes"]
    total = len(scenes) + 1
    gap = 0.18
    seg_paths = []
    for i, sc in enumerate(scenes + [{"end": True}]):
        dur = durs[i] + gap + (0.6 if sc.get("end") else 0)
        dur = max(dur, 1.6)
        seg = f"{T}/seg_{i}.mp4"
        if os.path.exists(seg) and os.path.getsize(seg) > 1000:
            seg_paths.append((seg, dur)); continue
        if time.time() - t_start > budget:
            print(f"rendered {i} of {total} scenes, call make_reel again"); return None
        pi = sc.get("photo", 0) if not sc.get("end") else scenes[-1].get("photo", 0)
        base = _photo_frame(photos[pi], sc.get("focus", scenes[-1].get("focus", 0.35) if sc.get("end") else 0.35))
        if sc.get("end"):
            base = base.filter(ImageFilter.GaussianBlur(18))
        bp = f"{T}/bg_{i}.jpg"
        base.resize((int(RW * base.width / W), int(RH * base.height / H)), Image.LANCZOS).save(bp, quality=92)
        ov = f"{T}/ov_{i}.png"
        if sc.get("end"):
            _end_png(page, ov)
        else:
            _overlay(page, sc.get("head", ""), i, total).save(ov)
        Image.open(ov).resize((RW, RH), Image.LANCZOS).save(ov)
        # captions timed by characters
        cl = f"{T}/cap_{i}.txt"
        with open(cl, "w") as fcl:
            if sc.get("end"):
                blank = f"{T}/blank.png"; Image.new("RGBA", (RW, RH), (0, 0, 0, 0)).save(blank)
                fcl.write(f"file '{blank}'\nduration {dur:.3f}\nfile '{blank}'\n")
            else:
                ch = _chunks(sc["vo"])
                words_all = [w_ for c in ch for w_ in c.split()]
                tot = sum(len(w_) + 2 for w_ in words_all)
                usable = durs[i]
                last = None
                for j, c in enumerate(ch):
                    cw = c.split()
                    for k, w_ in enumerate(cw):
                        p = f"{T}/c_{i}_{j}_{k}.png"; _caption_png(c, page, p, active=k)
                        Image.open(p).resize((RW, RH), Image.LANCZOS).save(p)
                        dd = usable * (len(w_) + 2) / tot
                        if j == len(ch) - 1 and k == len(cw) - 1:
                            dd += gap
                        fcl.write(f"file '{p}'\nduration {dd:.3f}\n")
                        last = p
                fcl.write(f"file '{last}'\n")
        n = int(round(dur * FPS))
        zin = (i % 2 == 0)
        z = f"'min(1+0.10*on/{n},1.1)'" if zin else f"'max(1.1-0.10*on/{n},1.0)'"
        sh([FF, "-y", "-loglevel", "error", "-loop", "1", "-framerate", str(FPS), "-t", f"{dur:.3f}", "-i", bp,
            "-loop", "1", "-t", f"{dur:.3f}", "-i", ov, "-f", "concat", "-safe", "0", "-i", cl,
            "-filter_complex",
            f"[0:v]zoompan=z={z}:d=1:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s={RW}x{RH}:fps={FPS}[bg];"
            f"[bg][1:v]overlay[a];[2:v]format=rgba,fps={FPS}[c];[a][c]overlay=format=auto,format=yuv420p[v]",
            "-map", "[v]", "-frames:v", str(n), "-c:v", "libx264", "-preset", "veryfast", "-x264-params", "threads=2",
            "-crf", "19", seg])
        seg_paths.append((seg, dur))
    # audio: voice lines placed at scene starts + original music
    sr = 24000
    voice = np.zeros(int(sum(d for _, d in seg_paths) * sr) + sr)
    t0 = 0.0
    for i, (_, dur) in enumerate(seg_paths):
        a, r = sf.read(f"{T}/vo_{i}.wav", dtype="float32")
        if r != sr:
            a = np.interp(np.linspace(0, len(a), int(len(a) * sr / r), endpoint=False), np.arange(len(a)), a)
        s = int((t0 + 0.08) * sr)
        voice[s:s + len(a)] += a[: len(voice) - s]
        t0 += dur
    total_s = t0
    voice = voice[: int(total_s * sr)]
    vp = f"{T}/voice.wav"; sf.write(vp, voice / max(1e-6, np.abs(voice).max()) * 0.95, sr)
    sys.path.insert(0, T)
    import bgm
    import importlib; importlib.reload(bgm)
    mus = bgm.make(total_s + 1, seed if seed is not None else random.randint(0, 9999))
    mp = f"{T}/music.wav"; sf.write(mp, mus, bgm.SR)
    lst = f"{T}/segs.txt"
    open(lst, "w").write("".join(f"file '{p}'\n" for p, _ in seg_paths))
    out = out or f"{B}/reels_out/{page}_{int(time.time())}.mp4"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    sh([FF, "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-i", vp, "-i", mp,
        "-filter_complex",
        f"[2:a]volume=0.16,afade=t=out:st={total_s - 1.2:.2f}:d=1.2[m];[1:a]volume=1.0[v];"
        f"[v][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]",
        "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{total_s:.2f}",
        "-movflags", "+faststart", out])
    print("reel", out, round(total_s, 1), "s")
    return out


def frame_check(mp4, times=(0.5, 3, 8)):
    """Saves a contact sheet of frames to look at before posting; returns its path."""
    FF = ffmpeg()
    ims = []
    for t in times:
        p = f"{T}/chk_{t}.jpg"
        sh([FF, "-y", "-loglevel", "error", "-ss", str(t), "-i", mp4, "-frames:v", "1", p])
        ims.append(Image.open(p).resize((360, 640)))
    sheet = Image.new("RGB", (360 * len(ims), 640))
    for n, im in enumerate(ims):
        sheet.paste(im, (360 * n, 0))
    sp = f"{T}/sheet.jpg"; sheet.save(sp, quality=85)
    return sp


def publish_reel(page, caption, mp4):
    """Uploads and posts a reel on the page's own account (username checked). Returns permalink."""
    import contextlib, io as _io
    acc, igid, uname = ACC[page]  # noqa: F821 (from pipeline.py)
    info, e = _run("INSTAGRAM_GET_USER_INFO", {"ig_user_id": "me", "fields": "id,username"}, acc)  # noqa: F821
    if (info or {}).get("data", {}).get("username") != uname:
        return ("STOP wrong account", info, e)
    with contextlib.redirect_stdout(_io.StringIO()):
        r, e = upload_local_file(mp4)  # noqa: F821
    vf = {"name": os.path.basename(mp4), "mimetype": "video/mp4", "s3key": r["s3key"]}
    cont, e = _run("INSTAGRAM_POST_IG_USER_MEDIA", {"ig_user_id": AI_LABEL(igid), "media_type": "REELS", "video_file": vf,
                                                    "caption": caption, "share_to_feed": True, "thumb_offset": 400}, acc)  # noqa: F821
    if e:
        return ("ERR container", str(e)[:300])
    cid = (cont.get("data") or {}).get("id")
    json.dump({"page": page, "cid": cid, "caption": caption}, open(f"{B}/reel_pending.json", "w"))
    return ("CONTAINER", cid)


def finish_reel(page, cid, wait=150):
    """Waits for processing, then publishes. Call in its own cell; call again if it returns WAIT."""
    acc, igid, _ = ACC[page]  # noqa: F821
    t = time.time()
    while time.time() - t < wait:
        st, e = _run("INSTAGRAM_GET_IG_MEDIA", {"ig_media_id": str(cid), "fields": "status_code"}, acc)  # noqa: F821
        code = ((st or {}).get("data") or {}).get("status_code")
        if code == "FINISHED":
            pub, e = _run("INSTAGRAM_POST_IG_USER_MEDIA_PUBLISH", {"ig_user_id": igid, "creation_id": str(cid),  # noqa: F821
                                                                   "max_wait_seconds": 60}, acc)
            if e:
                return ("ERR publish, check recent_posts before retrying", str(e)[:300])
            mid = (pub.get("data") or {}).get("id")
            pl, e = _run("INSTAGRAM_GET_IG_MEDIA", {"ig_media_id": str(mid), "fields": "permalink"}, acc)  # noqa: F821
            return ("OK", mid, ((pl or {}).get("data") or {}).get("permalink"))
        if code == "ERROR":
            return ("ERROR processing", st)
        time.sleep(10)
    return ("WAIT", cid)


# ================================================================ v2: clean framed layout, smooth motion
# Rendered frame by frame in Python (sub pixel zoom, no jitter) and piped to ffmpeg. Needs a normal machine
# (the scheduled task's), not the 1 GB workbench.
CARD = (64, 760, W - 64, 1330)        # photo frame (x0, y0, x1, y1)
HEAD_Y = 360                           # headline top
CAP_Y = 1405                           # caption centre line (bottom safe edge is about 1480)


def _bg_layer(photo, page, card=True):
    acc, _ = _acc(page)
    base = Image.new("RGB", (W, H), (9, 11, 16))
    soft = ImageOps.fit(photo, (W // 8, H // 8), Image.LANCZOS).filter(ImageFilter.GaussianBlur(6)).resize((W, H), Image.LANCZOS)
    base = Image.blend(base, soft, 0.22)
    shade = Image.new("L", (W, H))
    sd = ImageDraw.Draw(shade)
    for y in range(H):
        sd.line([(0, y), (W, y)], fill=int(150 + 80 * abs(y - 1050) / 1050))
    base = Image.composite(Image.new("RGB", (W, H), (9, 11, 16)), base, shade)
    if not card:
        return base
    sh_ = Image.new("L", (W, H), 0)
    ImageDraw.Draw(sh_).rounded_rectangle((CARD[0] + 6, CARD[1] + 22, CARD[2] - 6, CARD[3] + 30), radius=56, fill=170)
    sh_ = sh_.filter(ImageFilter.GaussianBlur(26))
    base = Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), base, sh_)
    return base


def _text_layer(page, head):
    acc, name = _acc(page)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = _font("black", 28)
    tw = d.textlength(name, font=f)
    d.rounded_rectangle((SAFE_LEFT, SAFE_TOP, SAFE_LEFT + tw + 40, SAFE_TOP + 52), radius=26, fill=acc)
    d.text((SAFE_LEFT + 20, SAFE_TOP + 8), name, font=f, fill=(10, 12, 18))
    if head:
        words = [w for w, _ in _head_tokens(head)]
        maxw = SAFE_RIGHT - SAFE_LEFT
        for size in range(112, 60, -4):
            fh = _font("anton", size)
            lines, cur = [], []
            for w_ in words:
                if cur and d.textlength(" ".join(cur + [w_]), font=fh) > maxw:
                    lines.append(cur); cur = [w_]
                else:
                    cur.append(w_)
            lines.append(cur)
            lh = int(size * 1.12)
            if len(lines) <= 3 and HEAD_Y + lh * len(lines) + 30 < CARD[1]:
                break
        block = lh * len(lines)
        y = max(SAFE_TOP + 90, CARD[1] - 78 - block)
        for ln in lines:
            d.text((SAFE_LEFT, y), " ".join(ln), font=fh, fill=(255, 255, 255))
            y += lh
    return im


def _full_source(photo, focus, zoom_max=1.13):
    sw, sh_ = int(W * zoom_max) + 2, int(H * zoom_max) + 2
    return ImageOps.fit(photo, (sw, sh_), Image.LANCZOS, centering=(0.5, max(0, min(1, focus))))


def _full_frame(src, z):
    zmax = src.width / W
    s = zmax / z
    wx, wy = W * s, H * s
    x0, y0 = (src.width - wx) / 2, (src.height - wy) / 2
    return src.transform((W, H), Image.AFFINE, (wx / W, 0, x0, 0, wy / H, y0), resample=Image.BICUBIC)


def _hook_layer(page, head):
    """First scene: full screen photo, soft dark fade at top and bottom, brand tag, big centred headline
    in the lower safe area. No boxes, no highlights."""
    acc, name = _acc(page)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for y in range(0, 520):
        d.line([(0, y), (W, y)], fill=(0, 0, 0, int(150 * (1 - y / 520) ** 1.5)))
    for y in range(860, H):
        d.line([(0, y), (W, y)], fill=(0, 0, 0, int(250 * min(1.0, ((y - 860) / 380)) ** 1.3)))
    f = _font("black", 28)
    tw = d.textlength(name, font=f)
    d.rounded_rectangle((SAFE_LEFT, SAFE_TOP, SAFE_LEFT + tw + 40, SAFE_TOP + 52), radius=26, fill=acc)
    d.text((SAFE_LEFT + 20, SAFE_TOP + 8), name, font=f, fill=(10, 12, 18))
    if head:
        words = [w for w, _ in _head_tokens(head)]
        maxw = SAFE_RIGHT - SAFE_LEFT
        for size in range(128, 70, -4):
            fh = _font("anton", size)
            lines, cur = [], []
            for w_ in words:
                if cur and d.textlength(" ".join(cur + [w_]), font=fh) > maxw:
                    lines.append(cur); cur = [w_]
                else:
                    cur.append(w_)
            lines.append(cur)
            if len(lines) <= 2:
                break
        lh = int(size * 1.08)
        y = 1345 - lh * len(lines)
        for ln in lines:
            s = " ".join(ln)
            x = (W - d.textlength(s, font=fh)) / 2
            d.text((x + 3, y + 4), s, font=fh, fill=(0, 0, 0, 140))
            d.text((x, y), s, font=fh, fill=(255, 255, 255))
            y += lh
    return im


def _card_source(photo, focus, zoom_max=1.07):
    cw, ch = CARD[2] - CARD[0], CARD[3] - CARD[1]
    sw, sh_ = int(cw * zoom_max) + 2, int(ch * zoom_max) + 2
    return ImageOps.fit(photo, (sw, sh_), Image.LANCZOS, centering=(0.5, max(0, min(1, focus))))


def _card_frame(src, z):
    """Sub pixel zoom: crop a (cw/z x ch/z) window from the centre of src and scale it to the card size."""
    cw, ch = CARD[2] - CARD[0], CARD[3] - CARD[1]
    zmax = src.width / cw
    s = zmax / z
    wx, wy = cw * s, ch * s
    x0, y0 = (src.width - wx) / 2, (src.height - wy) / 2
    a = s * cw / cw
    return src.transform((cw, ch), Image.AFFINE, (wx / cw, 0, x0, 0, wy / ch, y0), resample=Image.BICUBIC)


_MASK = None


def _card_mask():
    global _MASK
    if _MASK is None:
        cw, ch = CARD[2] - CARD[0], CARD[3] - CARD[1]
        m = Image.new("L", (cw * 2, ch * 2), 0)
        ImageDraw.Draw(m).rounded_rectangle((0, 0, cw * 2 - 1, ch * 2 - 1), radius=56, fill=255)
        _MASK = m.resize((cw, ch), Image.LANCZOS)
    return _MASK


def _caption_layer(text, page):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    if not text:
        return im
    d = ImageDraw.Draw(im)
    f = _font("bold", 60)
    words = text.split()
    lines, cur = [], []
    for w_ in words:
        if cur and d.textlength(" ".join(cur + [w_]), font=f) > SAFE_RIGHT - SAFE_LEFT - 40:
            lines.append(cur); cur = [w_]
        else:
            cur.append(w_)
    lines.append(cur)
    lh = 74
    y = CAP_Y - lh * len(lines) / 2
    for ln in lines:
        s = " ".join(ln)
        x = (W - d.textlength(s, font=f)) / 2
        d.text((x + 2, y + 3), s, font=f, fill=(0, 0, 0, 170))
        d.text((x, y), s, font=f, fill=(255, 255, 255))
        y += lh
    return im


def _end_layer(page):
    acc, name = _acc(page)
    import render
    handle = render.BRANDS[page]["handle"]
    big, small = END_TXT[page]
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = _font("black", 28)
    tw = d.textlength(name, font=f)
    d.rounded_rectangle((SAFE_LEFT, SAFE_TOP, SAFE_LEFT + tw + 40, SAFE_TOP + 52), radius=26, fill=acc)
    d.text((SAFE_LEFT + 20, SAFE_TOP + 8), name, font=f, fill=(10, 12, 18))
    f1, f2, f3, f4 = _font("anton", 150), _font("bold", 50), _font("bold", 58), _font("bold", 40)
    cx = W / 2
    d.text((cx - d.textlength(big, font=f1) / 2, 640), big, font=f1, fill=(255, 255, 255))
    d.text((cx - d.textlength(small, font=f2) / 2, 840), small, font=f2, fill=(205, 208, 218))
    hw = d.textlength(handle, font=f3)
    d.rounded_rectangle((cx - hw / 2 - 44, 990, cx + hw / 2 + 44, 1100), radius=55, fill=acc)
    d.text((cx - hw / 2, 1010), handle, font=f3, fill=(10, 12, 18))
    t = "Folgen für mehr" if page == "de" else "Follow for more"
    d.text((cx - d.textlength(t, font=f4) / 2, 1140), t, font=f4, fill=(170, 174, 186))
    return im


def make_reel_v2(spec, photos, out, seed=None):
    """Clean framed reel at 1080x1920, 30 fps. Needs vo_N.wav + durs.json in T (voice step)."""
    import soundfile as sf
    FF = ffmpeg()
    page = spec["page"]
    durs = json.load(open(f"{T}/durs.json"))
    scenes = spec["scenes"]
    gap = 0.12
    plan = []  # (start, dur, scene)
    t0 = 0.0
    extra = [{"end": True}] if spec.get("end_screen", DEFAULT_END) else []
    for i, sc in enumerate(scenes + extra):
        dur = max(1.4, durs[i] + gap + (0.8 if sc.get("end") else 0) + (0.5 if i == len(scenes) - 1 and not extra else 0))
        plan.append((t0, dur, sc)); t0 += dur
    total_s = t0
    # per scene assets
    assets = []
    for i, (st, dur, sc) in enumerate(plan):
        if sc.get("end"):
            ph = photos[scenes[-1].get("photo", 0)]
            bg = _bg_layer(ph, page, card=False)
            assets.append({"bg": bg, "txt": _end_layer(page), "src": None, "caps": []})
            continue
        ph = photos[sc.get("photo", 0)]
        hook = (i == 0 and spec.get("hook_style", DEFAULT_HOOK) == "full")
        if hook:
            bg = Image.new("RGB", (W, H), (9, 11, 16))
            txt = _hook_layer(page, sc.get("head", ""))
            src = _full_source(ph, sc.get("focus", 0.35))
        else:
            bg = _bg_layer(ph, page)
            txt = _text_layer(page, sc.get("head", ""))
            src = _card_source(ph, sc.get("focus", 0.35))
        ch = _chunks(sc["vo"], n=4)
        tot = sum(len(c) + 3 for c in ch)
        caps, tt = [], st + 0.08
        for c in ch:
            d_ = durs[i] * (len(c) + 3) / tot
            caps.append((tt, tt + d_, _caption_layer(c, page))); tt += d_
        assets.append({"bg": bg, "txt": txt, "src": src, "caps": caps, "zin": i % 2 == 0, "full": hook})
    blank = Image.new("RGBA", (W, H), (0, 0, 0, 0))

    def frame(i, t):
        st, dur, sc = plan[i]
        a = assets[i]
        im = a["bg"].copy()
        if a["src"] is not None:
            p = min(1.0, max(0.0, (t - st) / dur))
            p = p * p * (3 - 2 * p)  # ease in out
            if a.get("full"):
                z = 1.12 - 0.12 * (1 - (1 - min(1.0, (t - st) / max(0.1, dur))) ** 3)  # quick punch in that settles
                im = _full_frame(a["src"], z)
            else:
                z = 1.0 + 0.06 * p if a["zin"] else 1.06 - 0.06 * p
                card = _card_frame(a["src"], z)
                im.paste(card, (CARD[0], CARD[1]), _card_mask())
        im = Image.alpha_composite(im.convert("RGBA"), a["txt"])
        cap = next((c for s, e, c in a["caps"] if s <= t < e), None)
        if cap is None and a["caps"] and t >= a["caps"][-1][0]:
            cap = a["caps"][-1][2]
        if cap is not None:
            im = Image.alpha_composite(im, cap)
        return im.convert("RGB")

    vid = f"{T}/video.mp4"
    p = subprocess.Popen([FF, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                          "-pix_fmt", "yuv420p", vid], stdin=subprocess.PIPE)
    nfr = int(round(total_s * FPS))
    fade = 7  # frames of cross fade between scenes
    for k in range(nfr):
        t = k / FPS
        i = max(j for j, (st, _, _) in enumerate(plan) if st <= t + 1e-9)
        im = frame(i, t)
        st = plan[i][0]
        kk = int(round((t - st) * FPS))
        if i > 0 and kk < fade:
            prev = frame(i - 1, st - 1e-3)
            im = Image.blend(prev, im, (kk + 1) / (fade + 1))
        p.stdin.write(im.tobytes())
    p.stdin.close(); p.wait()
    # audio
    sr = 24000
    voice = np.zeros(int(total_s * sr) + sr)
    for i, (st, dur, sc) in enumerate(plan):
        a_, r = sf.read(f"{T}/vo_{i}.wav", dtype="float32")
        if r != sr:
            a_ = np.interp(np.linspace(0, len(a_), int(len(a_) * sr / r), endpoint=False), np.arange(len(a_)), a_)
        s = int((st + 0.08) * sr)
        voice[s:s + len(a_)] += a_[: len(voice) - s]
    voice = voice[: int(total_s * sr)]
    vp = f"{T}/voice.wav"; sf.write(vp, voice / max(1e-6, np.abs(voice).max()) * 0.95, sr)
    sys.path.insert(0, T)
    import bgm, importlib
    importlib.reload(bgm)
    mus = bgm.make(total_s + 1, seed if seed is not None else random.randint(0, 9999))
    mp = f"{T}/music.wav"; sf.write(mp, mus, bgm.SR)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    sh([FF, "-y", "-loglevel", "error", "-i", vid, "-i", vp, "-i", mp, "-filter_complex",
        f"[2:a]volume=0.14,afade=t=out:st={total_s - 1.2:.2f}:d=1.2[m];[1:a]volume=1.0[v];"
        f"[v][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]",
        "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{total_s:.2f}",
        "-movflags", "+faststart", out], timeout=600)
    print("reel", out, round(total_s, 1), "s")
    return out

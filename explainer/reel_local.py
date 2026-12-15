"""Make a news reel on the scheduled task's own machine (8 GB RAM), not in the Composio workbench.

python3 explainer/reel_local.py specs/reel_spec.json explainer/reels/<page>/<file>.mp4

Spec = newsreel spec plus "photos": a list of photo candidates exactly as photos.find_photos returns them
(dicts with url, src, lic, by, title, landing). Scenes refer to them by index ("photo": 0).
Prints the photo credits (put them in the caption) and writes <file>_check.jpg with frames to look at.
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
os.environ.setdefault("PYTHONUNBUFFERED", "1")
import subprocess
need = []
for mod, pkg in (("kokoro_onnx", "kokoro-onnx"), ("soundfile", "soundfile"), ("piper", "piper-tts")):
    try:
        __import__(mod)
    except ImportError:
        need.append(pkg)
if need:
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "--break-system-packages"] + need, check=True)
import render, photos, newsreel
render.FONT_DIR = os.path.join(HERE, "fonts")

newsreel.RW, newsreel.RH = 1080, 1920   # full HD here (8 GB machine)
spec = json.load(open(sys.argv[1]))
out = os.path.abspath(sys.argv[2])
os.makedirs(os.path.dirname(out), exist_ok=True)
md0 = os.path.join(HERE, "media", spec.get("media_dir") or "_none_")
if os.path.exists(os.path.join(md0, "durs.json")):   # voice already made in the workbench (German)
    import shutil as _sh
    os.makedirs(newsreel.T, exist_ok=True)
    for f in os.listdir(md0):
        if f.startswith("vo_") or f == "durs.json":
            _sh.copy(os.path.join(md0, f), os.path.join(newsreel.T, f))
    newsreel.tts_setup(background=False)  # still needed for the music file
else:
    newsreel.tts_setup(background=False)
    newsreel._make_voice_inproc(spec)
lang = "de" if spec["page"] == "de" else "en"
ims, credits = [], []
media = spec.get("media_dir")  # photos saved by the workbench (pipeline.push_photos), after git pull
if media:
    from PIL import Image
    md = os.path.join(HERE, "media", media)
    n = len([f for f in os.listdir(md) if f.startswith("photo_")])
    ims = [Image.open(os.path.join(md, f"photo_{i}.jpg")).convert("RGB") for i in range(n)]
    credits = json.load(open(os.path.join(md, "credits.json")))
else:
    for c in spec["photos"]:
        im, cr = photos.fetch(c, lang)
        ims.append(im)
        credits.append(cr)
path = newsreel.make_reel_v2(spec, ims, out)
sheet = newsreel.frame_check(path, times=(0.6, 3.0, 6.5, 10.0))
import shutil
chk = out[:-4] + "_check.jpg"
shutil.copy(sheet, chk)
print("REEL", path)
import teaser
print("STORY", teaser.make_teaser(path, lang))  # commit this file too; Stories only ever get the teaser
print("CHECK", chk)
print("CREDITS", " | ".join(dict.fromkeys(credits)))

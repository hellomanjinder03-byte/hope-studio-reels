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

spec = json.load(open(sys.argv[1]))
out = os.path.abspath(sys.argv[2])
os.makedirs(os.path.dirname(out), exist_ok=True)
newsreel.tts_setup(background=False)
newsreel._make_voice_inproc(spec)
lang = "de" if spec["page"] == "de" else "en"
ims, credits = [], []
for c in spec["photos"]:
    im, cr = photos.fetch(c, lang)
    ims.append(im)
    credits.append(cr)
path = newsreel.make_reel(spec, ims, out=out)
sheet = newsreel.frame_check(path, times=(0.6, 3.0, 6.5, 10.0))
import shutil
chk = out[:-4] + "_check.jpg"
shutil.copy(sheet, chk)
print("REEL", path)
print("CHECK", chk)
print("CREDITS", " | ".join(dict.fromkeys(credits)))

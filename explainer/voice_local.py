"""Step 1 of a reel, on the scheduled task's own machine: make the voiceover files.

python3 explainer/voice_local.py <reel_spec.json> explainer/media/<id>/
Writes vo_0.wav ... vo_N.wav (one per scene plus the end line) and durs.json into the folder.
Commit and push the folder, then render the video in the Composio workbench with newsreel.fetch_voice().
English pages use Kokoro. German uses Piper (needs huggingface downloads); if that fails, make the
German voice in the workbench with newsreel.make_voice(spec) instead.
"""
import json, os, sys, shutil, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
need = []
for mod, pkg in (("kokoro_onnx", "kokoro-onnx"), ("soundfile", "soundfile"), ("piper", "piper-tts")):
    try:
        __import__(mod)
    except ImportError:
        need.append(pkg)
if need:
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "--break-system-packages"] + need, check=True)
import newsreel
spec = json.load(open(sys.argv[1]))
out = sys.argv[2]
os.makedirs(out, exist_ok=True)
newsreel.tts_setup(background=False)
d = newsreel._make_voice_inproc(spec) or json.load(open(f"{newsreel.T}/durs.json"))
n = len(spec["scenes"]) + 1
for i in range(n):
    shutil.copy(f"{newsreel.T}/vo_{i}.wav", os.path.join(out, f"vo_{i}.wav"))
shutil.copy(f"{newsreel.T}/durs.json", os.path.join(out, "durs.json"))
json.dump(spec, open(os.path.join(out, "spec.json"), "w"), ensure_ascii=False, indent=1)
print("VOICE", out, "lines", n)

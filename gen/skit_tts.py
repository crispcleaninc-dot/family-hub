#!/usr/bin/env python3
"""Generate TTS for a single skit shot using F5-TTS voice clone (Caleb) or XTTS (Mom)."""
import os, sys, json, time, shutil, subprocess
from gradio_client import Client, handle_file

HF = os.environ.get("HF_TOKEN")
SHOT = os.environ["SHOT"]  # e.g. "06"
os.makedirs("out", exist_ok=True)

manifest = json.load(open("in/skit.json"))
rec = next(r for r in manifest if r["id"] == SHOT)
who = rec["who"]; line = rec["line"]
ref = f"in/caleb_ref.wav" if who == "caleb" else "in/her.wav"
out_wav = f"out/{SHOT}_{who}.wav"

log = []
def L(s): log.append(s); print(s, flush=True); open(f"out/{SHOT}_tts.log","w").write("\n".join(log))

L(f"shot={SHOT} who={who} line={line!r}")

# Try F5-TTS first (best voice cloning) then XTTS
SPACES = [
    ("mrfakename/E2-F5-TTS", "/basic_tts", {"ref_audio_input": handle_file(ref), "ref_text_input": "", "gen_text_input": line}),
    ("SWivid/F5-TTS", "/basic_tts", {"ref_audio_input": handle_file(ref), "ref_text_input": "", "gen_text_input": line}),
    ("coqui/xtts", "/predict", {"text": line, "audio_file_pth": handle_file(ref), "language": "en"}),
]

ok = False
for sp, api, kw in SPACES:
    for att in range(2):
        try:
            L(f"try {sp}")
            c = Client(sp, hf_token=HF) if HF else Client(sp)
            r = c.predict(api_name=api, **kw)
            # r may be str path, tuple, or dict
            v = r[0] if isinstance(r,(list,tuple)) else r
            if isinstance(v, dict): v = v.get("value") or v.get("path") or v.get("audio")
            if isinstance(v, dict): v = v.get("path")
            shutil.copy(v, out_wav)
            # For caleb, drop pitch 2.5 semitones for depth
            if who == "caleb":
                tmp = out_wav + ".tmp.wav"
                subprocess.run(["sox", out_wav, tmp, "pitch", "-250"], check=False)
                if os.path.exists(tmp): shutil.move(tmp, out_wav)
            L(f"ok via {sp} -> {out_wav} ({os.path.getsize(out_wav)}B)")
            ok = True; break
        except Exception as e:
            L(f"fail {sp}: {str(e)[:300]}"); time.sleep(10)
    if ok: break

if not ok:
    L("ALL SPACES FAILED"); sys.exit(1)

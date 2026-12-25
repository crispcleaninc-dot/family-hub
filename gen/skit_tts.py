#!/usr/bin/env python3
"""Generate TTS for a batch of skit lines using F5-TTS locally (no Gradio Space).
Env: BATCH=06,07,08 (comma-sep shot IDs)"""
import json, os, subprocess, sys
from f5_tts.api import F5TTS

BATCH = os.environ.get("BATCH", "").strip()
WHO_FILTER = os.environ.get("WHO", "").strip()  # if "caleb"|"mom"|"charles", only generate that speaker
MANIFEST = os.environ.get("MANIFEST", "in/skit.json").strip()  # episode manifest path
if not BATCH:
    print("No BATCH set"); sys.exit(1)
ids = [x.strip() for x in BATCH.split(",") if x.strip()]

os.makedirs("out", exist_ok=True)
tts = F5TTS(model="F5TTS_v1_Base")
mdata = json.load(open(MANIFEST))
# support both shapes: list-of-records OR {"lines":[...]}
recs = mdata["lines"] if isinstance(mdata, dict) and "lines" in mdata else mdata
m = {r["id"]: r for r in recs}
print(f"manifest={MANIFEST} ({len(m)} lines)", flush=True)

# reference wav routing per speaker (Ep 2 adds charles)
REF_BY_WHO = {
    "caleb":   "in/caleb_ref.wav",
    "charles": "in/charles_ref.wav",
    "mom":     "in/her.wav",
}

CALEB_REF_TEXT = ""  # autotrancribed
MOM_REF_TEXT = ""    # autotrancribed

for sid in ids:
    if sid not in m:
        print(f"skip unknown {sid}"); continue
    rec = m[sid]
    who = rec["who"]; text = rec["line"]
    if WHO_FILTER and who != WHO_FILTER:
        print(f"skip {sid} (who={who}, filter={WHO_FILTER})"); continue
    ref = REF_BY_WHO.get(who, "in/her.wav")
    raw = f"out/{sid}_{who}_raw.wav"
    final = f"out/{sid}_{who}.wav"
    if os.path.exists(final) and os.path.getsize(final) > 1000:
        print(f"{sid} already exists, skip"); continue
    print(f"[{sid}/{who}] start: {text[:60]!r}", flush=True)
    try:
        # seed: derive numeric offset from sid (handles non-numeric like "28b")
        seed_off = sum(ord(c) * (i+1) for i, c in enumerate(sid))
        tts.infer(ref_file=ref, ref_text="", gen_text=text, speed=1.0,
                  nfe_step=48, cfg_strength=2.2, seed=1234 + seed_off,
                  remove_silence=False, file_wave=raw)
        # v6: removed pitch shift — rely on reference voice's natural depth,
        # and speed=1.0 (was 0.95) so Caleb isn't dragging
        os.rename(raw, final)
        print(f"{sid} ok ({os.path.getsize(final)}B)", flush=True)
    except Exception as e:
        print(f"{sid} FAIL: {e!s}", flush=True)

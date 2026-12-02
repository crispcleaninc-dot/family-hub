#!/usr/bin/env python3
"""Build podcast-style video for one skit shot: edit reference photo to podcast set, then S2V with audio."""
import os, sys, json, time, shutil
from gradio_client import Client, handle_file

HF = os.environ.get("HF_TOKEN")
SHOT = os.environ["SHOT"]
os.makedirs("out", exist_ok=True)
manifest = json.load(open("in/skit.json"))
rec = next(r for r in manifest if r["id"] == SHOT)
who = rec["who"]
ref_img = f"in/{who}.jpg"
aud = f"aud/{SHOT}_{who}.wav"
assert os.path.exists(aud), f"missing audio {aud}"
set_png = f"out/{SHOT}_set.png"
s2v_mp4 = f"out/{SHOT}_s2v.mp4"
log = []
def L(s): log.append(s); print(s, flush=True); open(f"out/{SHOT}_s2v.log","w").write("\n".join(log))

DESC = {
    "mom": "the same woman, same face, same curly hair, same patterned shirt, warm brown skin",
    "caleb": "the same teenage Black boy, same face, same locs, same grey zip hoodie",
}[who]
EDIT = (f"Show {DESC}, sitting at a modern podcast studio desk, turned slightly toward the camera, "
        "a black studio microphone on a boom arm in front, warm studio lighting, dark wood desk, "
        "blurred bookshelf and warm lamps background, medium shot waist up, hands on desk, "
        "photorealistic, natural skin texture")
MOT = ("the person is speaking on a podcast, talking naturally into the microphone, small natural head movements, "
       "expressive face, hands gesturing, blinking, realistic human motion, steady camera, cinematic lighting")
NEG = "static, frozen, slideshow, blurry, distorted face, extra fingers, extra limbs, text, watermark, cartoon, two people, duplicate"

def eps(c): return c.view_api(return_format="dict", print_info=False).get("named_endpoints", {})
def fill(params, m):
    kw = {}
    for p in params:
        n = p["parameter_name"]; ln = n.lower()
        for k, v in m:
            if k(ln): kw[n] = v; break
    return kw
def first(r):
    v = r[0] if isinstance(r,(list,tuple)) else r
    if isinstance(v, list): v = v[0]
    if isinstance(v, dict): v = v.get("video") or v.get("image") or v.get("path") or v.get("value") or v.get("url")
    if isinstance(v, dict): v = v.get("path")
    return v

# Step 1: generate podcast set photo
if not os.path.exists(set_png):
    img = None
    for sp in ["black-forest-labs/FLUX.1-Kontext-Dev", "Qwen/Qwen-Image-Edit-2509", "Qwen/Qwen-Image-Edit"]:
        if img: break
        for a in range(2):
            try:
                c = Client(sp, hf_token=HF) if HF else Client(sp)
                E = eps(c)
                name = next((k for k in E if k in ("/infer","/edit","/predict")), None) or next(iter(E))
                m = [
                    (lambda n: ("image" in n or n == "images") and "num" not in n, handle_file(ref_img)),
                    (lambda n: n == "prompt" or "instruction" in n, EDIT),
                    (lambda n: n == "seed", 42),
                    (lambda n: "randomize" in n, False),
                ]
                kw = fill(E[name]["parameters"], m)
                for p in E[name]["parameters"]:
                    if p.get("component") == "Gallery" and p["parameter_name"] in kw:
                        kw[p["parameter_name"]] = [handle_file(ref_img)]
                L(f"set call {sp} {name} {list(kw)}")
                f = first(c.predict(api_name=name, **kw))
                shutil.copy(f, set_png); img = set_png; L(f"set ok via {sp}"); break
            except Exception as e:
                L(f"set {sp} fail {str(e)[:260]}"); time.sleep(20)
    if not img: L("NO SET IMG — fallback to ref photo"); shutil.copy(ref_img, set_png)

# Step 2: Wan2.2-S2V (speech to video with lip sync)
for sp in ["Wan-AI/Wan2.2-S2V", "Wan-AI/Wan2.2-S2V-14B"]:
    try:
        c = Client(sp, hf_token=HF) if HF else Client(sp)
        E = eps(c)
        name = next(k for k in E if any("audio" in p["parameter_name"].lower() for p in E[k]["parameters"]))
        m = [
            (lambda n: "audio" in n, handle_file(aud)),
            (lambda n: "image" in n or "ref" in n, handle_file(set_png)),
            (lambda n: n == "prompt" or "text" in n, MOT),
            (lambda n: "negative" in n, NEG),
            (lambda n: "resolution" in n, "720p"),
        ]
        kw = fill(E[name]["parameters"], m)
        L(f"s2v call {sp} {name} {list(kw)}")
        v = first(c.predict(api_name=name, **kw))
        shutil.copy(v, s2v_mp4); L(f"s2v OK -> {s2v_mp4} ({os.path.getsize(s2v_mp4)}B)"); sys.exit(0)
    except Exception as e:
        L(f"s2v {sp} fail {str(e)[:260]}"); time.sleep(20)
L("S2V FAILED"); sys.exit(1)

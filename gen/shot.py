import json, os, time, shutil, traceback
from gradio_client import Client, handle_file
sid = os.environ['SID']; J = json.load(open('gen/jobs.json'))[sid]
STYLE = ", photorealistic cinematic film still, shot on 35mm, natural skin texture, realistic proportions, realistic hands, shallow depth of field, warm golden natural lighting, rich color grade, high detail, vertical portrait composition, no text, no watermark"
os.makedirs('out', exist_ok=True); log = []
img = None
for a in range(4):
    try:
        c = Client("black-forest-labs/FLUX.1-schnell")
        r = c.predict(prompt=J['img'] + STYLE, seed=J['seed'], randomize_seed=False, width=768, height=1344, num_inference_steps=4, api_name="/infer")
        f = r[0] if isinstance(r, (list, tuple)) else r
        img = f'out/{sid}.webp'; shutil.copy(f, img); log.append('img ok'); break
    except Exception as e: log.append('img ' + str(e)[:180]); time.sleep(30)
SPACES = ["zerogpu-aoti/wan2-2-fp8da-aoti-faster", "r3gm/wan2-2-fp8da-aoti-preview2", "zerogpu-aoti/wan2-2-fp8da-aoti", "linoyts/wan2-2-i2v-rCM", "KingNish/wan2-2-fast"]
NEG = "static, frozen, slideshow, blurry, distorted faces, extra limbs, extra fingers, text, watermark, logo, cartoon"
def call(c):
    api = c.view_api(return_format='dict', print_info=False); eps = api.get('named_endpoints', {})
    name = next((k for k in eps if 'generate' in k), None) or next(iter(eps)); kw = {}
    for p in eps[name]['parameters']:
        n = p['parameter_name']
        if n in ('input_image', 'image', 'start_image'): kw[n] = handle_file(img)
        elif n == 'prompt': kw[n] = J['mot']
        elif 'negative' in n: kw[n] = NEG
        elif n in ('duration_seconds', 'duration'): kw[n] = 5.0
        elif n == 'steps': kw[n] = 6
        elif n == 'randomize_seed': kw[n] = False
        elif n == 'seed': kw[n] = 4242
    r = c.predict(api_name=name, **kw); v = r[0] if isinstance(r, (list, tuple)) else r
    if isinstance(v, dict): v = v.get('video') or v.get('path') or v.get('value')
    return v
if img:
    done = False
    for sp in SPACES:
        if done: break
        for a in range(2):
            try:
                v = call(Client(sp)); shutil.copy(v, f'out/{sid}.mp4'); log.append('mot ok ' + sp); done = True; break
            except Exception as e: log.append(f'mot {sp} {str(e)[:180]}'); time.sleep(20)
open(f'out/{sid}.log', 'w').write('\n'.join(log)); print('\n'.join(log))

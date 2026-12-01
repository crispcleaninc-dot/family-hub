import os, time, shutil, json
from gradio_client import Client, handle_file
ep = os.environ['EP']; sid = os.environ['SID']
M = json.load(open(f'ep/{ep}/motion.json'))
SPACES = ["zerogpu-aoti/wan2-2-fp8da-aoti-faster", "r3gm/wan2-2-fp8da-aoti-preview2", "zerogpu-aoti/wan2-2-fp8da-aoti", "linoyts/wan2-2-i2v-rCM", "KingNish/wan2-2-fast"]
os.makedirs('out', exist_ok=True); log = []
NEG = "static, frozen, blurry, distorted faces, extra limbs, text, watermark, logo, cartoon"
src = f'img/{sid}.webp'
def call(c):
    api = c.view_api(return_format='dict', print_info=False)
    eps = api.get('named_endpoints', {})
    name = next((k for k in eps if 'generate' in k), None) or next(iter(eps))
    kw = {}
    for p in eps[name]['parameters']:
        n = p['parameter_name']
        if n in ('input_image', 'image', 'start_image'): kw[n] = handle_file(src)
        elif n == 'prompt': kw[n] = M[sid] + ", dark moody cinematic biblical film, realistic natural motion, ancient Israel, wide cinematic shot"
        elif 'negative' in n: kw[n] = NEG
        elif n in ('duration_seconds', 'duration'): kw[n] = 3.5
        elif n == 'steps': kw[n] = 6
        elif n == 'randomize_seed': kw[n] = False
        elif n == 'seed': kw[n] = 4242
    r = c.predict(api_name=name, **kw)
    v = r[0] if isinstance(r, (list, tuple)) else r
    if isinstance(v, dict): v = v.get('video') or v.get('path') or v.get('value')
    return v
if not os.path.exists(src): log.append('no image')
else:
    done = False
    for rnd in range(2):
        for sp in SPACES:
            if done: break
            try:
                v = call(Client(sp)); shutil.copy(v, f'out/{sid}.mp4'); log.append(f'ok via {sp}'); done = True
            except Exception as e:
                log.append(f'{sp} fail {str(e)[:200]}'); time.sleep(20)
        if done: break
        time.sleep(240)
open(f'out/log_mot_{sid}.txt', 'w').write('\n'.join(log)); print('\n'.join(log))

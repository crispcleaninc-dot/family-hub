import os, time, shutil, json
from gradio_client import Client, handle_file
WHO = os.environ['WHO']; os.makedirs('out', exist_ok=True); log = []
def L(s): log.append(s); print(s, flush=True); open(f'out/{WHO}.log','w').write('\n'.join(log))
DESC = {'mom': 'the same woman, same face, same curly hair, same patterned shirt',
        'caleb': 'the same teenage boy, same face, same locs, same grey zip hoodie'}[WHO]
EDIT = (f"Show {DESC}, sitting at a modern podcast studio desk, turned slightly toward the camera, "
        "a black studio microphone on a boom arm in front of them, warm soft studio lighting, dark wood desk, "
        "blurred bookshelf and warm lamps in the background, medium shot from the waist up, both hands visible on the desk, "
        "photorealistic, natural skin texture")
MOT = ("the person is talking on a podcast, speaking naturally into the microphone, small natural head movements, "
       "expressive face, hands gesturing as they make a point, slight lean forward, blinking, realistic human motion, steady camera")
NEG = "static, frozen, slideshow, blurry, distorted face, extra fingers, extra limbs, text, watermark, cartoon"
def eps(c): return c.view_api(return_format='dict', print_info=False).get('named_endpoints', {})
def fill(params, m):
    kw = {}
    for p in params:
        n = p['parameter_name']; ln = n.lower()
        for k, v in m:
            if k(ln): kw[n] = v; break
    return kw
def first(r):
    v = r[0] if isinstance(r, (list, tuple)) else r
    if isinstance(v, list): v = v[0]
    if isinstance(v, dict): v = v.get('video') or v.get('image') or v.get('path') or v.get('value') or v.get('url')
    if isinstance(v, dict): v = v.get('path')
    return v
img = None
for sp in ["black-forest-labs/FLUX.1-Kontext-Dev", "Qwen/Qwen-Image-Edit-2509", "Qwen/Qwen-Image-Edit"]:
    if img: break
    for a in range(2):
        try:
            c = Client(sp); E = eps(c)
            L(f'{sp} endpoints ' + json.dumps({k: [(p['parameter_name'], p.get('component')) for p in v['parameters']] for k, v in E.items()})[:900])
            name = next((k for k in E if k in ('/infer', '/edit', '/predict')), None) or next(iter(E))
            m = [(lambda n: ('image' in n or n == 'images') and 'num' not in n, handle_file(f'in/{WHO}.jpg')),
                 (lambda n: n == 'prompt' or 'instruction' in n, EDIT),
                 (lambda n: n == 'seed', 7), (lambda n: 'randomize' in n, False)]
            kw = fill(E[name]['parameters'], m)
            for p in E[name]['parameters']:
                if p.get('component') == 'Gallery' and p['parameter_name'] in kw: kw[p['parameter_name']] = [handle_file(f'in/{WHO}.jpg')]
            L(f'call {name} {list(kw)}')
            f = first(c.predict(api_name=name, **kw))
            img = f'out/{WHO}_set.png'; shutil.copy(f, img); L(f'set ok via {sp}'); break
        except Exception as e:
            L(f'set {sp} fail {str(e)[:300]}'); time.sleep(20)
if not img: raise SystemExit
aud = f'aud/{WHO}.wav' if os.path.exists(f'aud/{WHO}.wav') else None
if aud:
    for sp in ["Wan-AI/Wan2.2-S2V", "Wan-AI/Wan2.2-S2V-14B"]:
        try:
            c = Client(sp); E = eps(c)
            L(f'{sp} endpoints ' + json.dumps({k: [p['parameter_name'] for p in v['parameters']] for k, v in E.items()})[:900])
            name = next(k for k in E if any('audio' in p['parameter_name'].lower() for p in E[k]['parameters']))
            m = [(lambda n: 'audio' in n, handle_file(aud)), (lambda n: 'image' in n or 'ref' in n, handle_file(img)),
                 (lambda n: n == 'prompt' or 'text' in n, MOT), (lambda n: 'negative' in n, NEG)]
            kw = fill(E[name]['parameters'], m); L(f'call {name} {list(kw)}')
            v = first(c.predict(api_name=name, **kw)); shutil.copy(v, f'out/{WHO}_s2v.mp4'); L('s2v ok'); break
        except Exception as e: L(f's2v {sp} fail {str(e)[:300]}')
for sp in ["zerogpu-aoti/wan2-2-fp8da-aoti-faster", "r3gm/wan2-2-fp8da-aoti-preview2", "zerogpu-aoti/wan2-2-fp8da-aoti", "KingNish/wan2-2-fast"]:
    try:
        c = Client(sp); E = eps(c); name = next((k for k in E if 'generate' in k), None) or next(iter(E))
        m = [(lambda n: n in ('input_image', 'image', 'start_image'), handle_file(img)), (lambda n: n == 'prompt', MOT),
             (lambda n: 'negative' in n, NEG), (lambda n: n in ('duration_seconds', 'duration'), 5.0),
             (lambda n: n == 'steps', 6), (lambda n: n == 'randomize_seed', False), (lambda n: n == 'seed', 4242)]
        v = first(c.predict(api_name=name, **fill(E[name]['parameters'], m)))
        shutil.copy(v, f'out/{WHO}_i2v.mp4'); L('i2v ok ' + sp); break
    except Exception as e: L(f'i2v {sp} fail {str(e)[:200]}'); time.sleep(15)

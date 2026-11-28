import json, os, time, shutil
from gradio_client import Client
rid = os.environ['RID']; S = json.load(open('gen/shots.json'))[rid]
STYLE = ", photorealistic cinematic film still, shot on 35mm, natural skin texture, realistic proportions, realistic hands, shallow depth of field, warm golden natural lighting, rich color grade, high detail, vertical portrait composition, no text, no watermark"
os.makedirs('out', exist_ok=True); log = []; c = None
for a in range(5):
    try: c = Client("black-forest-labs/FLUX.1-schnell"); break
    except Exception as e: log.append('client ' + str(e)[:200]); time.sleep(30)
for k, p in enumerate(S):
    for a in range(4):
        try:
            r = c.predict(prompt=p + STYLE, seed=7700 + k, randomize_seed=False, width=768, height=1344, num_inference_steps=4, api_name="/infer")
            f = r[0] if isinstance(r, (list, tuple)) else r
            shutil.copy(f, f'out/{rid}_{k}.webp'); log.append(f'{rid}_{k} ok'); break
        except Exception as e:
            log.append(f'{rid}_{k} try{a} {str(e)[:200]}'); time.sleep(40)
open(f'out/{rid}_log.txt', 'w').write('\n'.join(log)); print('\n'.join(log))

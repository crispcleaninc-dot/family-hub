import os, time, shutil, json
ep = os.environ['EP']; sid = os.environ['SID']
SH = json.load(open(f'ep/{ep}/shots.json'))
from gradio_client import Client
os.makedirs('out', exist_ok=True); log = []; c = None
NEG = ", no text, no watermark, no logos"
for a in range(4):
    try: c = Client("black-forest-labs/FLUX.1-schnell"); break
    except Exception as e: log.append('client ' + str(e)[:150]); time.sleep(20)
p, w, h = SH[sid]
for a in range(4):
    try:
        r = c.predict(prompt=p + NEG, seed=int(os.environ.get("SEED","8101")) + a, randomize_seed=False, width=w, height=h, num_inference_steps=4, api_name="/infer")
        shutil.copy(r[0] if isinstance(r, (list, tuple)) else r, f'out/{sid}.webp'); log.append(sid + ' ok'); break
    except Exception as e: log.append(f'{sid} fail{a} {str(e)[:150]}'); time.sleep(40)
open(f'out/log_img_{sid}.txt', 'w').write('\n'.join(log)); print('\n'.join(log))

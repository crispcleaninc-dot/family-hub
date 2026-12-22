"""Make one reference picture for each new character (ep/refs_new.json {key: prompt}) with FLUX.1-schnell. Output out/<key>.webp."""
import os, time, shutil, json
from gradio_client import Client
J = json.load(open('ep/refs_new.json')); os.makedirs('out', exist_ok=True); log = []
for a in range(4):
    try: c = Client("black-forest-labs/FLUX.1-schnell"); break
    except Exception as e: log.append('client ' + str(e)[:150]); time.sleep(20)
for k, p in J.items():
    for a in range(8):
        if a == 4: time.sleep(420)
        try:
            r = c.predict(prompt=p, seed=5150 + a, randomize_seed=False, width=768, height=1024, num_inference_steps=4, api_name="/infer")
            shutil.copy(r[0] if isinstance(r, (list, tuple)) else r, f'out/{k}.webp'); log.append(k + ' ok'); break
        except Exception as e: log.append(f'{k} fail{a} {str(e)[:150]}'); time.sleep(30)
open('out/log_refs.txt', 'w').write('\n'.join(log)); print('\n'.join(log))

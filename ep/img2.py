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
for a in range(8):
    if c is None:
        try: c = Client("black-forest-labs/FLUX.1-schnell")
        except Exception as e: log.append('client ' + str(e)[:150]); time.sleep(60); continue
    try:
        r = c.predict(prompt=p + NEG, seed=int(os.environ.get('SEED','8101')) + a, randomize_seed=False, width=w, height=h, num_inference_steps=4, api_name="/infer")
        shutil.copy(r[0] if isinstance(r, (list, tuple)) else r, f'out/{sid}.webp'); log.append(sid + ' ok'); break
    except Exception as e: log.append(f'{sid} fail{a} {str(e)[:150]}'); time.sleep(90)
if False:
    import urllib.request, urllib.parse
    for a in range(5):
        try:
            u = 'https://image.pollinations.ai/prompt/' + urllib.parse.quote(p + NEG) + f'?width={w}&height={h}&seed={7301+a}&nologo=true&model=flux'
            data = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=180).read()
            if len(data) > 20000: open(f'out/{sid}.jpg', 'wb').write(data); log.append(sid + ' ok pollinations'); break
            log.append(f'{sid} poll small {len(data)}')
        except Exception as e: log.append(f'{sid} poll fail{a} {str(e)[:150]}'); time.sleep(30)
    if os.path.exists(f'out/{sid}.jpg'):
        from PIL import Image; Image.open(f'out/{sid}.jpg').convert('RGB').save(f'out/{sid}.webp', quality=92); os.remove(f'out/{sid}.jpg')
open(f'out/log_img_{sid}.txt', 'w').write('\n'.join(log)); print('\n'.join(log))

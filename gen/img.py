import os, time, shutil
from gradio_client import Client
P = {
 'a':'a confident young Black woman in a grey business suit and burgundy blouse kneeling in prayer beside a sofa in an elegant modern living room, warm morning light, eyes closed, hands folded, photorealistic, cinematic',
 'b':'a professional Black woman standing in a bright modern office holding a leather Bible to her chest, calm and confident, coworkers blurred in background, photorealistic, cinematic warm light',
 'c':'a Black woman at her office desk with eyes closed and hands folded in quiet prayer before starting work, laptop and coffee, city window, soft golden light, photorealistic',
 'd':'a Black businesswoman walking confidently through a glass office hallway carrying a burgundy handbag and a Bible, morning light, photorealistic, cinematic',
 'e':'close up of a Black woman praying with her forehead resting on folded hands over an open Bible on an office desk, warm lamp light, photorealistic, shallow depth of field',
 'f':'a Black woman in a professional suit smiling peacefully while shaking hands with her supervisor in a modern office, warm light, photorealistic',
}
NEG = ', no text, no letters, no watermark, natural hands'
c=None
for a in range(3):
    try: c = Client("black-forest-labs/FLUX.1-schnell"); break
    except Exception as e: time.sleep(20)
os.makedirs('out', exist_ok=True); log=[]
for k,p in P.items():
    for a in range(3):
        try:
            r=c.predict(prompt=p+NEG, seed=4100+a, randomize_seed=False, width=768, height=1344, num_inference_steps=4, api_name="/infer")
            shutil.copy(r[0] if isinstance(r,(list,tuple)) else r, f'out/{k}.webp'); log.append(k+' ok'); break
        except Exception as e: log.append(f'{k} fail {str(e)[:120]}'); time.sleep(30)
open('out/log.txt','w').write('\n'.join(log)); print('\n'.join(log))

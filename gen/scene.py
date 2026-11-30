import os, time, shutil
from gradio_client import Client
os.makedirs('out', exist_ok=True); log = []
P = ("Cinematic film still, wide two-shot at a home kitchen table at night, warm lamp light. "
     "On the left side of the table sits a Black woman in her early 40s with shoulder-length dark curly hair, "
     "wearing a colorful patterned button-up blouse, turned toward the right, looking at her son, one hand resting on an open Bible. "
     "On the right side sits her tall slim Black teenage son, about 16, with short dark twist locs, wearing a gray zip-up hoodie, "
     "turned toward the left, looking at his mother, a video game controller on the table near him. "
     "Both seated, upper bodies and arms visible, faces in three-quarter view, natural relaxed expressions, "
     "cozy family kitchen background with soft bokeh, realistic skin, 35mm photo, shallow depth of field. "
     "no text, no watermark, no logos")
c = None
for a in range(4):
    try: c = Client("black-forest-labs/FLUX.1-schnell"); break
    except Exception as e: log.append('client ' + str(e)[:150]); time.sleep(20)
n = 0
for seed in [5101, 5102, 5103, 5104, 5105, 5106]:
    for a in range(3):
        try:
            r = c.predict(prompt=P, seed=seed, randomize_seed=False, width=1344, height=768, num_inference_steps=4, api_name="/infer")
            shutil.copy(r[0] if isinstance(r, (list, tuple)) else r, f'out/scene_{seed}.webp'); log.append(f'{seed} ok'); n += 1; break
        except Exception as e: log.append(f'{seed} fail{a} {str(e)[:150]}'); time.sleep(30)
open('out/log_scene.txt', 'w').write('\n'.join(log)); print('\n'.join(log))

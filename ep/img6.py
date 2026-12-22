"""Week 6+ image job: draw a shot from the characters' reference pictures (ep/refs/<key>.webp) with FLUX.1 Kontext,
so every character keeps the same face in every shot. Falls back to plain FLUX.1-schnell text-to-image. Free Hugging Face Spaces only."""
import os, time, shutil, json
from PIL import Image, ImageFilter
ep = os.environ['EP']; sid = os.environ['SID']
SH = json.load(open(f'ep/{ep}/shots.json')); p, w, h, *rest = SH[sid]; refs = rest[0] if rest else []
os.makedirs('out', exist_ok=True); log = []
NEG = ", no text, no watermark, no logos"
from gradio_client import Client, handle_file
def save_cover(src):
    im = Image.open(src).convert('RGB'); r = max(w / im.width, h / im.height)
    im = im.resize((int(im.width * r) + 1, int(im.height * r) + 1), Image.LANCZOS)
    x = (im.width - w) // 2; y = (im.height - h) // 2; im.crop((x, y, x + w, y + h)).save(f'out/{sid}.webp', quality=92)
def canvas(keys):
    """reference people side by side on a canvas with the shot's aspect ratio, blurred surroundings"""
    ims = [Image.open(f'ep/refs/{k}.webp').convert('RGB') for k in keys]
    C = Image.new('RGB', (w, h), (40, 38, 44)); bg = ims[0].resize((w, h)).filter(ImageFilter.GaussianBlur(40)); C.paste(bg)
    slot = w // len(ims)
    for i, im in enumerate(ims):
        r = min(slot * 0.96 / im.width, h * 0.9 / im.height); im = im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)
        C.paste(im, (i * slot + (slot - im.width) // 2, h - im.height))
    C.save('ref_canvas.png'); return 'ref_canvas.png'
KSP = ["black-forest-labs/FLUX.1-Kontext-Dev", "zerogpu-aoti/FLUX.1-Kontext-Dev-fp8-dynamic"]
def kontext(src, prompt, seed):
    for sp in KSP:
        try:
            c = Client(sp); api = c.view_api(return_format='dict', print_info=False)['named_endpoints']
            name = next((k for k, v in api.items() if any(q['parameter_name'] in ('input_image', 'image') for q in v['parameters'])), None)
            if not name: log.append(f'{sp} no image endpoint'); continue
            kw = {}
            for q in api[name]['parameters']:
                n = q['parameter_name']
                if n in ('input_image', 'image'): kw[n] = handle_file(src)
                elif n == 'prompt': kw[n] = prompt
                elif n == 'seed': kw[n] = seed
                elif n == 'randomize_seed': kw[n] = False
                elif n == 'guidance_scale': kw[n] = 2.5
                elif n in ('steps', 'num_inference_steps'): kw[n] = 24
            r = c.predict(api_name=name, **kw); v = r[0] if isinstance(r, (list, tuple)) else r
            if isinstance(v, dict): v = v.get('path') or v.get('url') or v.get('value')
            save_cover(v); log.append(f'{sid} ok kontext {sp} refs={refs}'); return True
        except Exception as e: log.append(f'{sid} kontext {sp} fail {str(e)[:180]}'); time.sleep(15)
    return False
seed = int(os.environ.get('SEED', '2626'))
done = False
ROUNDS = int(os.environ.get('ROUNDS', '1'))
for rnd in range(ROUNDS):
  if done: break
  if rnd: log.append(f'round {rnd}: waiting for GPU quota'); time.sleep(420)
  if refs and all(os.path.exists(f'ep/refs/{k}.webp') for k in refs):
      who = 'this exact person' if len(refs) == 1 else 'these exact people (left to right as shown)'
      kp = (f"Keep the exact same face, skin tone, hairstyle, body and clothing of {who}. Create a brand new cinematic photograph of them in a new scene: "
            f"{p}. Replace the whole background. Natural lighting, photorealistic{NEG}")
      for a in range(2):
          if kontext(canvas(refs), kp, seed + a): done = True; break
          time.sleep(30)
  elif refs: log.append(f'missing refs {refs}')
  if not done and (not refs or rnd == ROUNDS - 1):  # keep the reference face unless this is the last chance
      for a in range(4):
          try: c = Client("black-forest-labs/FLUX.1-schnell"); break
          except Exception as e: log.append('client ' + str(e)[:150]); time.sleep(20)
      for a in range(3):
          try:
              r = c.predict(prompt=p + NEG, seed=seed + a, randomize_seed=False, width=w, height=h, num_inference_steps=4, api_name="/infer")
              save_cover(r[0] if isinstance(r, (list, tuple)) else r); log.append(sid + ' ok schnell' + (' (NO REF)' if refs else '')); done = True; break
          except Exception as e: log.append(f'{sid} fail{a} {str(e)[:150]}'); time.sleep(40)
open(f'out/log_img_{sid}.txt', 'w').write('\n'.join(log)); print('\n'.join(log))

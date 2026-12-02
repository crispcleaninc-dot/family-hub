import os, shutil, time, json
from gradio_client import Client, handle_file
k = os.environ['K']; img = 'av/face.jpg'; aud = f'av/a{k}.wav'; os.makedirs('out', exist_ok=True); log = []
P = "A Black woman with curly hair sits in her car and speaks warmly and earnestly to the camera, natural head movement, gentle expressions, blinking, realistic"
def lc(sp, ep):
    c = Client(sp); return c.predict(handle_file(img), handle_file(aud), P, '480p', 42, 'Clean speech (fast)', os.environ.get('ACC','DBCache faster'), api_name=ep)
def ft(sp):
    c = Client(sp); a = c.view_api(return_format='dict', print_info=False)['named_endpoints']['/generate_video']; kw = {}
    for p in a['parameters']:
        n = p['parameter_name']
        if 'image' in n: kw[n] = handle_file(img)
        elif 'audio' in n: kw[n] = handle_file(aud)
        elif 'prompt' in n: kw[n] = P
    return c.predict(api_name='/generate_video', **kw)
def lt(sp):
    c = Client(sp); return c.predict(handle_file(img), handle_file(aud), 15, 4, 3.0, 42, True, api_name='/generate')
def moda(sp):
    c = Client(sp); return c.predict(handle_file(img), handle_file(aud), 'None', 1.2, api_name='/generate_motion')
def omni(sp):
    c = Client(sp); 
    try: c.predict(api_name='/start_session')
    except Exception: pass
    return c.predict(handle_file(img), handle_file(aud), P, 12, api_name='/infer_scene')
TRY0 = [('victor/LongCat-Video-Avatar-1.5', lambda: lc('victor/LongCat-Video-Avatar-1.5', '/generate')),
       ('victor/LongCat-Video-Avatar-1.6', lambda: lc('victor/LongCat-Video-Avatar-1.6', '/generate')),
       ('acvlab/FantasyTalking', lambda: ft('acvlab/FantasyTalking')),
       ('alexnasa/OmniAvatar', lambda: omni('alexnasa/OmniAvatar')),
       ('hugging-apps/leaptalk-talking-head', lambda: lt('hugging-apps/leaptalk-talking-head')),
       ('multimodalart/MoDA-fast-talking-head', lambda: moda('multimodalart/MoDA-fast-talking-head'))]
TRY = [t for t in TRY0 if any(x in t[0] for x in ('leaptalk','MoDA'))]
ONLY = os.environ.get('ONLY')
for name, fn in TRY:
    if ONLY and ONLY not in name: continue
    done = False
    for a in range(2):
        try:
            r = fn(); v = r[0] if isinstance(r, (list, tuple)) else r
            if isinstance(v, dict): v = v.get('video') or v.get('path') or v.get('value')
            shutil.copy(v, f'out/raw{k}.mp4'); import subprocess as sp; r2 = sp.run(['ffmpeg','-v','error','-i',f'out/raw{k}.mp4','-an','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p',f'out/c{k}.mp4'],capture_output=True,text=True); log.append('ok ' + name + ' decode-errors:' + str(len(r2.stderr.splitlines()))); done = True; break
        except Exception as e: log.append(f'{name} {str(e)[:300]}'); time.sleep(25)
    if done: break
open(f'out/c{k}.log', 'w').write('\n'.join(log)); print('\n'.join(log))

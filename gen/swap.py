import glob, os, cv2, insightface, traceback
from insightface.app import FaceAnalysis
from huggingface_hub import hf_hub_download
log = []
app = FaceAnalysis(name='buffalo_l', providers=['CPUExecutionProvider']); app.prepare(ctx_id=-1, det_size=(640, 640))
mp = None
for repo, fn in [('ezioruan/inswapper_128.onnx', 'inswapper_128.onnx'), ('deepinsight/inswapper', 'inswapper_128.onnx'), ('Devia/inswapper', 'inswapper_128.onnx')]:
    try: mp = hf_hub_download(repo, fn); log.append('model ' + repo); break
    except Exception as e: log.append(f'nomodel {repo} {str(e)[:120]}')
sw = insightface.model_zoo.get_model(mp, providers=['CPUExecutionProvider'])
def face(p):
    f = app.get(cv2.imread(p)); f.sort(key=lambda x: -(x.bbox[2]-x.bbox[0])); return f[0]
mom, cal = face('in/mom.jpg'), face('in/caleb.jpg')
for p in sorted(glob.glob('out/scene_*.webp')):
    try:
        img = cv2.imread(p); fs = app.get(img); fs.sort(key=lambda x: x.bbox[0])
        log.append(f'{p} faces={len(fs)}')
        if len(fs) < 2: continue
        img = sw.get(img, fs[0], mom, paste_back=True)
        img = sw.get(img, fs[-1], cal, paste_back=True)
        cv2.imwrite(p.replace('.webp', '_swap.jpg'), img, [cv2.IMWRITE_JPEG_QUALITY, 94])
    except Exception: log.append(traceback.format_exc()[-400:])
open('out/log_swap.txt', 'w').write('\n'.join(log)); print('\n'.join(log))
